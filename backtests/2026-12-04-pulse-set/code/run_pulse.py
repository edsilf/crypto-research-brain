"""PULSE SET real-data driver. GUARDED (PREREG section 11 + Overseer 3 standing requirements, two-key logic ported from round2-2026-12/drafts/run_round2_v5.py).
Refuses unless ALL hold, checked BEFORE any price file is read:
 (1) PREREG-LOG has the pulse-set CODE LOCK row (containing the sha of prereg/CODE-HASHES.sha256);
 (2) BELOW that row: a CLEARED row whose description column names OVERSEER 3 (and not Lead Brain) and a SEPARATE CLEARED row whose description column names LEAD-BRAIN
     (and not Overseer), each containing "pulse-set clearance" and the PREREG sha256 first 12 hex; rows with "NOT CLEARED" are ignored; one combined row never counts;
 (3) every file in prereg/CODE-HASHES.sha256 matches on disk (code, PREREG, data manifest, cost CSV), and every parquet listed in MANIFEST-10y.tsv matches its sha;
 (4) TK runs only if data/taker/MANIFEST.tsv exists and its sha256 is in a PREREG-LOG row; else TK-4h/TK-1d = NOT MEASURED (Holm slot p = 1).
Usage: nice -n 19 python run_pulse.py train | holdout     (train first; holdout once; then slices are written after the holdout)."""
import sys, os, json, hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent; BASE = HERE.parent; LOG = BASE.parent / "PREREG-LOG.md"
HASHES = BASE / "prereg" / "CODE-HASHES.sha256"; PREREG = BASE / "PREREG.md"
SNAP = BASE.parent / "round2-2026-12" / "data-snapshot-10y"
WORKERS = 2

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def refuse(msg): sys.exit("REFUSED: " + msg + " No real-price outcome run is allowed. Nothing was read.")

def two_keys(log_text, prereg_sha, hashes_sha):
    """returns (ok, reason). Pure function of the log text (tested in selftest.py)."""
    rows = log_text.splitlines()
    lock = [i for i, r in enumerate(rows) if "PULSE-SET CODE LOCK" in r.upper() and hashes_sha in r]
    if not lock: return False, "no pulse-set CODE LOCK row with the CODE-HASHES sha"
    after = rows[lock[-1] + 1:]
    def col(r, k): c = r.split("|"); return c[k].upper() if len(c) > k else ""
    def cleared(r):
        u = r.upper(); return "CLEARED" in u and "NOT CLEARED" not in u and "PULSE-SET CLEARANCE" in u and prereg_sha[:12] in r
    o3 = [r for r in after if cleared(r) and "OVERSEER 3" in col(r, 2) and "LEAD-BRAIN" not in col(r, 2)]
    sar = [r for r in after if cleared(r) and "LEAD-BRAIN" in col(r, 2) and "OVERSEER" not in col(r, 2)]
    if not o3 or not sar: return False, f"two distinct CLEARED rows required after the CODE LOCK row: Overseer 3 found={bool(o3)}, Lead Brain found={bool(sar)}"
    return True, "ok"

def verify_hashes():
    if not HASHES.exists(): refuse("prereg/CODE-HASHES.sha256 missing.")
    bad = []
    for line in HASHES.read_text().splitlines():
        if not line.strip(): continue
        h, rel = line.split(None, 1); p = (BASE / rel.strip()).resolve()
        if not p.exists() or sha(p) != h: bad.append(rel.strip())
    man = SNAP / "MANIFEST-10y.tsv"
    for line in man.read_text().splitlines()[1:]:
        c = line.split("\t")
        if len(c) > 3 and (not (SNAP / c[2]).exists() or sha(SNAP / c[2]) != c[3]): bad.append(c[2])
    if bad: refuse(f"hash mismatch: {bad[:10]}")

def guard():
    log = LOG.read_text()
    if not HASHES.exists(): refuse("prereg/CODE-HASHES.sha256 missing.")
    ok, why = two_keys(log, sha(PREREG), sha(HASHES))
    if not ok: refuse(why)
    verify_hashes()
    tm = BASE / "data" / "taker" / "MANIFEST.tsv"
    return tm.exists() and sha(tm) in log

def _worker(args):
    name, block, taker_ok = args
    os.nice(0)
    import pulse_engine as P
    mkt = load_market(P, taker_ok); cost = P.PulseCost.from_csv(SNAP / "aux" / "kraken_touch_spread_2026-12-03.csv")
    r = P.run_variant(mkt, name, block, cost, draws=1000)
    return name, r

def load_market(P, taker_ok):
    import pandas as pd
    mkt = P.E.Market.from_snapshot(); mkt.taker = {}
    if taker_ok:
        for c in P.TK_COINS:
            f = BASE / "data" / "taker" / f"{c}-TKS1000.parquet"
            if f.exists(): mkt.taker[c] = pd.read_parquet(f)
    return mkt

def ser(r):
    out = {k: v for k, v in r.items() if k not in ("daily_returns", "trades", "fills")}
    return out

def main(block):
    taker_ok = guard()
    out_json = BASE / f"results-{block}.json"; lock = BASE / "results-holdout.LOCK"
    if block == "holdout":
        if lock.exists() or out_json.exists(): refuse("the holdout is single-run and has already been run.")
        if not (BASE / "results-train.json").exists(): refuse("the train run must be saved first.")
        lock.write_text("started")
    elif out_json.exists(): refuse("results-train.json exists; the train run is not repeated.")
    import multiprocessing as mp
    import pulse_engine as P
    with mp.get_context("fork").Pool(WORKERS) as pool:
        res = dict(pool.map(_worker, [(n, block, taker_ok) for n in P.VARS]))
    fam = P.family(res, block)
    (BASE / "results").mkdir(exist_ok=True)
    for n, r in res.items():
        for k in ("trades", "fills"):
            if isinstance(r.get(k), P.pd.DataFrame) and len(r[k]): r[k].to_csv(BASE / "results" / f"{block}-{n}-{k}.csv", index=False)
        if r.get("daily_returns") is not None: r["daily_returns"].to_csv(BASE / "results" / f"{block}-{n}-daily.csv")
    json.dump(dict(block=block, taker_measured=taker_ok, family=fam, variants={n: ser(r) for n, r in res.items()}), open(out_json, "w"), indent=1, default=str)
    if block == "holdout":
        mkt = load_market(P, taker_ok); cost = P.E.CostModel.from_csv(SNAP / "aux" / "kraken_touch_spread_2026-12-03.csv")
        json.dump(P.slices(mkt, cost), open(BASE / "results-slices.json", "w"), indent=1, default=str)

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("train", "holdout"): sys.exit("usage: run_pulse.py train|holdout")
    main(sys.argv[1])
