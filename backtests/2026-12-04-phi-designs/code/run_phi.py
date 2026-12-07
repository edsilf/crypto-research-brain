"""PHI-DESIGNS REAL-DATA driver. GUARDED (PREREG sec 14). Refuses unless backtests/PREREG-LOG.md has, AFTER the phi-designs CODE LOCK row, two separate
clearance rows whose event column starts with "phi-designs clearance", contains "CLEARED" (not "NOT CLEARED"), names "Overseer 3" in one row and "Lead Brain"
in the other, and quotes the first 8 hex of BOTH the PREREG.md sha256 and the CODE-HASHES.sha256 sha256. It also re-verifies every locked code file,
the snapshot manifest and the round-2 dependencies before reading any price.
Usage (only after clearance):  nice -n 19 python run_phi.py train | holdout | final
- train: Block A, all 7 variants, controls, Holm / DSR / PBO; writes results-train.json (+ trades). Never re-run silently: refuses if it exists.
- holdout: Block B, ONCE (lock file + results-holdout.json); requires results-train.json.
- final: descriptive windows (10y / 2022-2027 / 2026), buy-and-hold, folds, verdicts -> results.json + results.md. Requires both blocks.
At most 2 worker processes (PREREG sec 15)."""
import sys, os, json, re, hashlib, time
from pathlib import Path
sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parent.parent; LOG = BASE.parent / "PREREG-LOG.md"
PREREG_SHA = "6ac2bd786b9905522b86499d9152dc0fd78e8e348bd177439142972590707c71"
WORKERS = 2
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

def guard_text(text, prereg_sha, codehash_sha):
    """pure check on PREREG-LOG text (two-key logic ported from round2-2026-12/drafts/run_round2_v5.py). Returns (ok, reason).
    Needs, AFTER the last phi-designs CODE LOCK row quoting the CODE-HASHES sha: (a) a CLEARED row whose event column starts with
    "phi-designs clearance" and names Lead Brain but not Overseer, and (b) a DIFFERENT such row naming Overseer 3 but not Lead Brain. Each must quote the
    first 8 hex of the PREREG sha and of the CODE-HASHES sha, and must not say NOT CLEARED. A combined row naming both satisfies neither key."""
    rows = [r for r in text.splitlines() if r.startswith("|")]
    lock_i = [i for i, r in enumerate(rows) if "phi-designs CODE LOCK" in r and codehash_sha[:8] in r]
    if not lock_i: return False, "no phi-designs CODE LOCK row with the CODE-HASHES sha"
    def col(r, k): c = r.split("|"); return c[k].strip().upper() if len(c) > k else ""
    def cleared(r):
        u = r.upper()
        return (col(r, 2).startswith("PHI-DESIGNS CLEARANCE") and "CLEARED" in u and "NOT CLEARED" not in u and "UNCLEARED" not in u
                and prereg_sha[:8] in r and codehash_sha[:8] in r)
    after = rows[lock_i[-1] + 1:]
    sar = [i for i, r in enumerate(after) if cleared(r) and "LEAD-BRAIN" in col(r, 2) and "OVERSEER" not in col(r, 2)]
    o3 = [i for i, r in enumerate(after) if cleared(r) and "OVERSEER 3" in col(r, 2) and "LEAD-BRAIN" not in col(r, 2)]
    if not sar or not o3 or set(sar) == set(o3):
        return False, f"two distinct CLEARED keys required after the CODE LOCK row: Lead Brain row found={bool(sar)}, Overseer 3 row found={bool(o3)}"
    return True, "both keys present (two distinct rows)"

def verify_files():
    ch = BASE / "CODE-HASHES.sha256"
    if not ch.exists(): sys.exit("REFUSED: CODE-HASHES.sha256 missing")
    bad = []
    for line in ch.read_text().splitlines():
        if not line.strip() or line.startswith("#"): continue
        h, f = line.split(None, 1); f = f.strip().lstrip("*")
        if sha(BASE / f) != h: bad.append(f)
    if sha(BASE / "PREREG.md") != PREREG_SHA: bad.append("PREREG.md")
    if bad: sys.exit(f"REFUSED: hash mismatch {bad}")
    import pandas as pd
    man = pd.read_csv(BASE / "data-snapshot" / "MANIFEST-10y.tsv", sep="\t")
    badd = [r.file for r in man.itertuples() if sha(BASE / "data-snapshot" / r.file) != r.sha256]
    if badd or sha(BASE / "data-snapshot" / "MANIFEST-10y.tsv") != "4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb": sys.exit(f"REFUSED: snapshot mismatch {badd[:5]}")
    return sha(ch)

def bus_check(text):
    """PREREG sec 12: the Binance.US fee file must exist at a registered path (byte-identical copies allowed), its full sha256 must appear in a PREREG-LOG row, and it must yield one
    unambiguous base taker value. Returns (ok, reason, path, sha)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent)); import phi_pipeline as PP
    f = PP.bus_fee_file()
    if f is None: return False, "BINANCEUS-FEES.md not found at any registered path", None, None
    if f == "AMBIGUOUS": return False, "BINANCEUS-FEES.md copies at the registered paths differ", None, None
    h = sha(f)
    if h not in text: return False, f"BINANCEUS-FEES.md sha {h[:8]} is not logged in PREREG-LOG", str(f), h
    if PP.parse_bus_taker(f.read_text()) is None: return False, "BINANCEUS-FEES.md has no single unambiguous base taker value", str(f), h
    return True, "ok", str(f), h

def guard():
    ch = verify_files(); text = LOG.read_text()
    ok, why = guard_text(text, PREREG_SHA, ch)
    if not ok: sys.exit(f"REFUSED: {why}. No real-price outcome run is allowed. No price was read.")
    ok, why, f, h = bus_check(text)
    if not ok: sys.exit(f"REFUSED: Binance.US sensitivity row: {why}. No price was read.")
    os.environ["PHI_BUS_FILE"] = f
    return ch

def _work(args):
    name, block, draws = args
    import phi_common as P, phi_pipeline as PP
    mkt = P.E.Market.from_snapshot(); cost = PP.load_cost(BASE / "data-snapshot" / "aux" / "kraken_touch_spread_2026-12-03.csv", Path(os.environ["PHI_BUS_FILE"]).read_text())
    t = time.time(); r = PP.run_variant(mkt, name, block, cost, draws=draws)
    out = BASE / "results" / name; out.mkdir(parents=True, exist_ok=True)
    r.pop("trades").to_csv(out / f"trades-{block}.csv", index=False); r.pop("fills").to_csv(out / f"fills-{block}.csv", index=False)
    r["daily_returns"].to_csv(out / f"equity_daily_returns-{block}.csv"); r["daily_returns"] = r["daily_returns"].to_dict()
    tr = __import__("pandas").read_csv(out / f"trades-{block}.csv"); r["per_coin"] = PP.per_coin(tr) if len(tr) else {}; r["folds"] = PP.folds(tr, block) if len(tr) else {}
    r["slices"] = PP.R4.slices(tr) if len(tr) else {}; r["wall_s"] = time.time() - t
    print(f"{name} {block} done {r['wall_s']:.0f}s", flush=True)
    return name, r

def run_block(block, draws=1000):
    import multiprocessing as mp, pandas as pd
    import phi_common as P, phi_pipeline as PP, phi_signals as X
    with mp.get_context("fork").Pool(WORKERS) as pool:
        res = dict(pool.map(_work, [(n, block, draws) for n in X.VARIANTS], chunksize=1))
    for n in res: res[n]["daily_returns"] = pd.Series(res[n]["daily_returns"])
    ss = PP.set_stats(res)
    for n in res: res[n]["daily_returns"] = None
    return dict(block=block, SPLIT=P.C.SPLIT, END_EXCL=P.C.END_EXCL, WINDOW_START=P.C.WINDOW_START, variants=res, set=ss)

def main(block):
    os.nice(max(0, 19 - os.nice(0)))
    ch = guard(); sys.path.insert(0, str(Path(__file__).resolve().parent))
    out = BASE / f"results-{block}.json"; lock = BASE / "results-holdout.LOCK"
    if block in ("train", "holdout") and out.exists(): sys.exit(f"REFUSED: {out.name} exists (single run).")
    if block == "holdout":
        if lock.exists(): sys.exit("REFUSED: the holdout is single-run and has already been started.")
        if not (BASE / "results-train.json").exists(): sys.exit("REFUSED: run train first.")
        lock.write_text(time.strftime("%Y-%m-%d %H:%M:%S %Z"))
    if block in ("train", "holdout"):
        r = run_block(block); r["code_hashes_sha"] = ch; r["prereg_sha"] = PREREG_SHA
        json.dump(r, open(out, "w"), indent=1, default=str); print("wrote", out); return
    if block == "final":
        import final_phi; final_phi.main(BASE, ch, PREREG_SHA)

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("train", "holdout", "final"): sys.exit("usage: run_phi.py train|holdout|final")
    main(sys.argv[1])
