"""Coverage + manifest for data-binance/ (AMENDMENT FC-1/FC-2). Metadata only: first/last timestamps, record counts, largest gap, block
coverage. No funding level, sign, mean or return is computed. Writes data-binance/COVERAGE-BN.md, coverage-bn.json, MANIFEST-binance.sha256."""
import sys, json, hashlib, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent)); sys.dont_write_bytecode = True
import sf_params as P, sf_env; sf_env.init()   # path wiring for round-2 `stats` (sf_stats import); no logic change
import fc_wide as W
H, D = P.H, P.D
def ts(t): return time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(int(t))) if t is not None else "-"

def block_flag(T, a, b, gapmax=24 * H):
    if len(T) == 0 or T[0] > b or T[-1] < a: return "no"
    seg = T[(T >= a) & (T < b)]
    ok_start = T[0] <= a + D; ok_end = T[-1] >= b - D; ok_gap = len(seg) < 2 or np.diff(seg).max() <= gapmax
    return "yes" if (ok_start and ok_end and ok_gap) else "partial"

def completeness(root, perp, spot):
    """listed-but-not-downloaded monthly files per series (from the _listing.json written by fetch_binance.py). Metadata only."""
    miss = {}; n = {}
    for nm, d in (("um-1h", root / "um-1h" / perp), ("funding", root / "funding" / perp), ("spot-1h", root / "spot-1h" / spot)):
        lst = d / "_listing.json"
        if not lst.exists(): miss[nm] = None; n[nm] = 0; continue
        keys = [Path(x["key"]).name for x in json.loads(lst.read_text())]
        miss[nm] = sorted(k for k in keys if not (d / k).exists()); n[nm] = len(keys)
    return miss, n

def main(root=None):
    root = Path(root or W.BN); mem = [l.split("\t") for l in (root / "universe" / "MEMBERS.txt").read_text().split("\n") if l.strip() and not l.startswith("#")]
    rows = []
    for perp, spot in mem:
        T, _ = W.load_bn_funding(perp, root); f = W.load_klines(root / "um-1h" / perp); s = W.load_klines(root / "spot-1h" / spot)
        rows.append(dict(perp=perp, spot=spot, n_funding=int(len(T)), first_funding=(int(T[0]) if len(T) else None), last_funding=(int(T[-1]) if len(T) else None),
                         max_gap_h=(float(np.diff(T).max() / H) if len(T) > 1 else None),
                         perp_1h_first=(int(f.ts.min()) if len(f) else None), perp_1h_n=int(len(f)), spot_1h_first=(int(s.ts.min()) if len(s) else None), spot_1h_n=int(len(s)),
                         blockA=block_flag(T, W.FW_START_BN, P.SPLIT), blockB=block_flag(T, P.SPLIT, W.END_EXCL_BN)))
        miss, nl = completeness(root, perp, spot)
        bad = [k for k, v in miss.items() if v is None or len(v) > 0]
        rows[-1].update(files_missing={k: (None if v is None else len(v)) for k, v in miss.items()}, files_listed=nl,
                        measured=("yes" if not bad else "NOT MEASURED (incomplete download: " + ", ".join(bad) + ")"))
    (root / "coverage-bn.json").write_text(json.dumps(rows, indent=0))
    L = ["# Binance Vision coverage (AMENDMENT FC-1/FC-2; metadata only, no funding statistic)", "",
         f"Written {time.strftime('%Y-%m-%d %H:%M %Z')} by code/coverage_bn.py. Window {ts(W.FW_START_BN)} .. {ts(P.SPLIT)} (Block A) .. {ts(W.END_EXCL_BN)} (Block B, excl).",
         "Block = 'yes' when funding starts by block start + 1 day, ends within 1 day of block end, and has no gap > 24 h inside; else 'partial'/'no'.", "",
         "| perp | spot | funding records | first funding | last funding | max gap h | perp 1h first | spot 1h first | Block A | Block B | download complete |", "|---|---|---:|---|---|---:|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['perp']} | {r['spot']} | {r['n_funding']} | {ts(r['first_funding'])} | {ts(r['last_funding'])} | {r['max_gap_h']} | {ts(r['perp_1h_first'])} | {ts(r['spot_1h_first'])} | {r['blockA']} | {r['blockB']} | {r['measured']} |")
    nm_ = [r for r in rows if r["measured"] != "yes"]
    L += ["", f"Download completeness: {len(rows) - len(nm_)} of {len(rows)} member coins have every listed monthly file; {len(nm_)} NOT MEASURED (listed files missing; a missing file is 'not measured', never filled)."]
    for r in nm_: L.append(f"- {r['perp']}: {r['measured']}; missing {r['files_missing']} of listed {r['files_listed']}")
    (root / "COVERAGE-BN.md").write_text("\n".join(L) + "\n")
    files = sorted(p for p in root.rglob("*") if p.is_file() and p.name not in ("MANIFEST-binance.sha256", "fetch-log.tsv"))
    with open(root / "MANIFEST-binance.sha256", "w") as fh:
        for p in files: fh.write(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(P.SET_DIR)}\n")
    print(len(rows), "coins;", len(files), "files in manifest")
if __name__ == "__main__": main()
