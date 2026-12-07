"""WINTER-CYCLE REAL-DATA driver. GUARDED (PREREG sec 13). BACKTEST ONLY.
Refuses unless backtests/PREREG-LOG.md has, AFTER the last "winter-cycle CODE LOCK" row that quotes the CODE-HASHES.sha256 sha256 (first 8 hex),
two DISTINCT rows whose event column starts with "winter-cycle clearance", contains "CLEARED" (not "NOT CLEARED"/"UNCLEARED"), quotes the
first 8 hex of PREREG.md's sha256 and the review sha prefix given by --review (>= 8 hex, the SAME prefix in both rows): one naming "Overseer 3"
and not "Lead Brain", the other naming "Lead Brain" and not "Overseer". A combined row naming both satisfies neither key. Two-key logic ported from
round2-2026-12/code/run_round2_v5.py (+ the after-lock ordering of 2026-12-04-phi-designs/code/run_phi.py).
Before any price is read it re-verifies every file in CODE-HASHES.sha256, PREREG.md, the 9 locked round-2 modules (via phi_common), every
parquet in the round-2 MANIFEST-10y.tsv and the manifest's own sha. If a BINANCEUS-FEES.md exists, its sha256 must appear in a PREREG-LOG row
containing "BINANCEUS-FEES" (else REFUSED); if it is absent or unparsable the Binance.US rows are "not measured".
Usage (only after clearance):  nice -n 19 python run_wc.py train|holdout|final --review <hex8+>"""
import sys, os, json, re, hashlib, time
from pathlib import Path
sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent; BASE = CODE.parent; LOG = BASE.parent / "PREREG-LOG.md"
PREREG_SHA = "1d6367e3036ce544c519634b41246e941fa338d326a04ad82d2560cd80ba0efa"
WORKERS = 2
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

def guard_text(text, prereg_sha, codehash_sha, review):
    """pure check on PREREG-LOG text. Returns (ok, reason)."""
    if not re.fullmatch(r"[0-9a-f]{8,64}", review or ""): return False, "--review <sha256 prefix, >= 8 lowercase hex> is required"
    rows = [r for r in text.splitlines() if r.startswith("|")]
    lock_i = [i for i, r in enumerate(rows) if "winter-cycle CODE LOCK" in r and codehash_sha[:8] in r]
    if not lock_i: return False, "no winter-cycle CODE LOCK row quoting the CODE-HASHES sha"
    def col(r, k): c = r.split("|"); return c[k].strip().upper() if len(c) > k else ""
    def cleared(r):
        u = r.upper(); ev = col(r, 2)
        return (ev.startswith("WINTER-CYCLE CLEARANCE") and "CLEARED" in ev and "NOT CLEARED" not in u and "UNCLEARED" not in u
                and prereg_sha[:8] in r and review in r)
    after = rows[lock_i[-1] + 1:]
    sar = [i for i, r in enumerate(after) if cleared(r) and "LEAD-BRAIN" in col(r, 2) and "OVERSEER" not in col(r, 2)]
    o3 = [i for i, r in enumerate(after) if cleared(r) and "OVERSEER 3" in col(r, 2) and "LEAD-BRAIN" not in col(r, 2)]
    if not sar or not o3 or set(sar) == set(o3):
        return False, f"two distinct CLEARED keys required after the CODE LOCK row: Lead Brain row found={bool(sar)}, Overseer 3 row found={bool(o3)}"
    return True, "both keys present (two distinct rows)"

def bus_check(text):
    """returns (bus_taker or None, info dict). REFUSES if a fee file exists but its sha is not logged."""
    import wc_common as W
    f = W.bus_fee_file()
    if f is None: return None, dict(status="not measured: BINANCEUS-FEES.md absent")
    if f == "AMBIGUOUS": sys.exit("REFUSED: BINANCEUS-FEES.md exists in both candidate locations")
    h = W.sha(f)
    if not any("BINANCEUS-FEES" in r and h in r for r in text.splitlines() if r.startswith("|")):
        sys.exit(f"REFUSED: {f} sha {h} is not logged in PREREG-LOG (row containing BINANCEUS-FEES and the full sha)")
    v, line = W.parse_bus_taker(f.read_text())
    return v, dict(status="measured" if v is not None else "not measured: " + line, file=str(f), sha=h, line=line, base_taker=v)

def verify_files():
    ch = BASE / "prereg" / "CODE-HASHES.sha256"
    if not ch.exists(): sys.exit("REFUSED: prereg/CODE-HASHES.sha256 missing")
    bad = []
    for line in ch.read_text().splitlines():
        if not line.strip() or line.startswith("#"): continue
        h, f = line.split(None, 1); f = f.strip().lstrip("*")
        if not (BASE / f).exists() or sha(BASE / f) != h: bad.append(f)
    if not (BASE / "PREREG.md").exists() or sha(BASE / "PREREG.md") != PREREG_SHA: bad.append("PREREG.md")
    if bad: sys.exit(f"REFUSED: hash mismatch {bad}")
    verify_manifest()
    return sha(ch)

def verify_manifest(snap=None, manifest_sha=None):
    """every parquet listed in MANIFEST-10y.tsv matches its sha256, and the manifest matches its logged sha (hash check only; no price is parsed)."""
    sys.path.insert(0, str(CODE)); import wc_common as W
    import pandas as pd
    snap = Path(snap or W.SNAP); manifest_sha = manifest_sha or W.MANIFEST_SHA
    if sha(snap / "MANIFEST-10y.tsv") != manifest_sha: sys.exit("REFUSED: MANIFEST-10y.tsv sha mismatch")
    man = pd.read_csv(snap / "MANIFEST-10y.tsv", sep="\t")
    badd = [r.file for r in man.itertuples() if not (snap / r.file).exists() or sha(snap / r.file) != r.sha256]
    if badd: sys.exit(f"REFUSED: snapshot mismatch {badd[:5]}")
    return len(man)

def guard(review):
    ch = verify_files(); text = LOG.read_text()
    ok, why = guard_text(text, PREREG_SHA, ch, review)
    if not ok: sys.exit(f"REFUSED: {why}. No real-price outcome run is allowed. No price was read.")
    bus, info = bus_check(text)
    return ch, bus, info

def _work(args):
    name, block, draws, bus = args
    import wc_common as W, wc_pipeline as PP
    mkt = W.E.Market.from_snapshot(); cost = W.WCCost.build(bus)
    t = time.time(); r = PP.run_variant(mkt, name, block, cost, draws=draws)
    out = BASE / "results" / name; out.mkdir(parents=True, exist_ok=True)
    r.pop("trades").to_csv(out / f"trades-{block}.csv", index=False); r.pop("fills").to_csv(out / f"fills-{block}.csv", index=False)
    r["daily_returns"].to_csv(out / f"equity_daily_returns-{block}.csv"); r["daily_returns"] = r["daily_returns"].to_dict()
    import pandas as pd
    tr = pd.read_csv(out / f"trades-{block}.csv") if (out / f"trades-{block}.csv").stat().st_size > 1 else pd.DataFrame()
    r["per_coin"] = PP.per_coin(tr) if len(tr) else {}; r["folds"] = PP.folds(tr, block) if len(tr) else {}
    r["slices"] = W.R4.slices(tr) if len(tr) else {}; r["wall_s"] = time.time() - t
    print(f"{name} {block} done {r['wall_s']:.0f}s", flush=True)
    return name, r

def run_block(block, bus, draws=1000):
    import multiprocessing as mp, pandas as pd
    import wc_common as W, wc_pipeline as PP, wc_signals as G
    with mp.get_context("fork").Pool(WORKERS) as pool:
        res = dict(pool.map(_work, [(n, block, draws, bus) for n in G.VARIANTS], chunksize=1))
    for n in res: res[n]["daily_returns"] = pd.Series(res[n]["daily_returns"])
    ss = PP.set_stats(res)
    for n in res: res[n]["daily_returns"] = None
    return dict(block=block, SPLIT=W.C.SPLIT, END_EXCL=W.C.END_EXCL, WINDOW_START=W.C.WINDOW_START, variants=res, set=ss)

def main(block, review):
    os.nice(max(0, 19 - os.nice(0)))
    ch, bus, info = guard(review)
    out = BASE / f"results-{block}.json"; lock = BASE / "results-holdout.LOCK"
    if block in ("train", "holdout") and out.exists(): sys.exit(f"REFUSED: {out.name} exists (single run).")
    if block == "holdout":
        if lock.exists(): sys.exit("REFUSED: the holdout is single-run and has already been started.")
        if not (BASE / "results-train.json").exists(): sys.exit("REFUSED: run train first.")
        lock.write_text(time.strftime("%Y-%m-%d %H:%M:%S %Z"))
    if block in ("train", "holdout"):
        r = run_block(block, bus); r.update(code_hashes_sha=ch, prereg_sha=PREREG_SHA, review=review, binance_us=info)
        json.dump(r, open(out, "w"), indent=1, default=str); print("wrote", out); return
    if block == "final":
        import final_wc; final_wc.main(BASE, ch, PREREG_SHA, bus, info)

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("train", "holdout", "final") or "--review" not in a: sys.exit("usage: run_wc.py train|holdout|final --review <hex8+>")
    i = a.index("--review"); main(a[0], a[i + 1] if i + 1 < len(a) else "")
