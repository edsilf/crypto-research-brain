"""CROSS-CHECK vs OFFICIAL comparison. Run ONLY after the official file exists:
   python3 -B report/compare_to_official.py [official results-train.json] [cross-check results-crosscheck-train.json]
Default official = <brain-root>/backtests/2026-12-05-shorts-futures-set/results/FC/results-train.json (read-only).
Exact equality (no tolerance) for every field of 'variants' and 'set', recursively; floats compared with ==, NaN == NaN. 'meta' fields are listed
informationally (code_hashes_sha and finished are EXPECTED to differ). Also compares the per-variant trades CSVs byte-for-byte (sha256) and the
regime-split json (minus the STAMP key) when both exist. Prints every diff path with both values, then IDENTICAL / DIFFERENCES. Refuses if the official file is missing. Read-only."""
import sys, json, math, hashlib
from pathlib import Path
OFF = Path("<brain-root>/backtests/2026-12-05-shorts-futures-set/results/FC"); HERE = Path(__file__).resolve().parent.parent
off_p = Path(sys.argv[1]) if len(sys.argv) > 1 else OFF / "results-train.json"
cc_p = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE / "results-crosscheck-train.json"
for p in (off_p, cc_p):
    if not p.exists(): sys.exit(f"REFUSED: {p} does not exist yet (official FC train finishes later; do not compare before then)")
o = json.loads(off_p.read_text()); c = json.loads(cc_p.read_text()); diffs = []
def eq(a, b):
    if isinstance(a, float) and isinstance(b, float): return a == b or (math.isnan(a) and math.isnan(b))
    return a == b and type(a) == type(b) or (isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and a == b)
def walk(a, b, path):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b), key=str):
            if k not in a: diffs.append((f"{path}/{k}", "<missing in official>", repr(b[k])[:120]))
            elif k not in b: diffs.append((f"{path}/{k}", repr(a[k])[:120], "<missing in cross-check>"))
            else: walk(a[k], b[k], f"{path}/{k}")
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): diffs.append((path, f"len {len(a)}", f"len {len(b)}")); return
        for i, (x, y) in enumerate(zip(a, b)): walk(x, y, f"{path}[{i}]")
    elif not eq(a, b): diffs.append((path, repr(a)[:120], repr(b)[:120]))
for sec in ("variants", "set"): walk(o.get(sec), c.get(sec), sec)
n_main = len(diffs)
meta_diffs = []
for k in sorted(set(o["meta"]) | set(c["meta"])):
    if k == "crosscheck": continue
    if o["meta"].get(k) != c["meta"].get(k): meta_diffs.append((k, str(o["meta"].get(k))[:80], str(c["meta"].get(k))[:80]))
csv_diffs = []; n_csv = 0
for f in sorted(OFF.glob("trades-train-*.csv")) if OFF == off_p.parent else sorted(off_p.parent.glob("trades-train-*.csv")):
    g = cc_p.parent / "results" / "FC" / f.name; n_csv += 1
    if not g.exists(): csv_diffs.append((f.name, "present", "missing")); continue
    ha, hb = hashlib.sha256(f.read_bytes()).hexdigest(), hashlib.sha256(g.read_bytes()).hexdigest()
    if ha != hb: csv_diffs.append((f.name, ha[:12], hb[:12]))
rs_diff = None
a, b = off_p.parent / "regime-split-train.json", cc_p.parent / "results" / "FC" / "regime-split-train.json"
if a.exists() and b.exists():
    ja, jb = json.loads(a.read_text()), json.loads(b.read_text()); jb.pop("STAMP", None); ja.pop("STAMP", None); rs_diff = (ja == jb)
print(f"official: {off_p}\ncross-check: {cc_p}\n")
print(f"variants+set field diffs: {n_main}")
for p, x, y in diffs[:200]: print(f"  DIFF {p}: official={x} | crosscheck={y}")
print(f"trades CSV files compared: {n_csv}; byte-different: {len(csv_diffs)}")
for r in csv_diffs: print("  CSV DIFF", r)
print("regime-split-train.json (minus STAMP) equal:", rs_diff if rs_diff is not None else "not compared (file missing)")
print("meta differences (informational; code_hashes_sha and finished expected):")
for r in meta_diffs: print("  meta", r)
ok = n_main == 0 and not csv_diffs and rs_diff in (True, None)
print("\nRESULT:", "IDENTICAL (variants, set, trade CSVs" + (", regime split)" if rs_diff else ")") if ok else "DIFFERENCES FOUND (see above)")
sys.exit(0 if ok else 1)
