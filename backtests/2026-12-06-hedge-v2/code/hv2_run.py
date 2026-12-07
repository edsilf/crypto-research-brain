"""GUARDED DRIVER for HEDGE v2. BACKTEST ONLY; never places an order. NOT EXECUTABLE BY the Owner, research only.
Usage (via run.sh, which calls ops/pretrain_clean.py first):  nice -n 19 python3 code/hv2_run.py <train|holdout> --review <sha prefix>
REFUSES unless: every file in CODE-HASHES.sha256 matches; the R1 and R2 prereg files match their logged sha; data/MANIFEST.sha256, the round-2 MANIFEST-10y and
data-meta/venues.json match; BINANCEUS-FEES.md sha is logged; and, after the HEDGE-V2 CODE LOCK row, PREREG-LOG has two DISTINCT CLEARED keys (O3, Lead Brain).
Holdout runs once (results/results-holdout.LOCK) and only after the train file exists. Workers: 2. The what-if (HV3) is produced inside the holdout run only."""
import os, sys, re, json, hashlib, time, traceback
from pathlib import Path
CODE = Path(__file__).resolve().parent; HV = CODE.parent; BT = HV.parent; LOG = BT / "PREREG-LOG.md"
sys.path.insert(0, str(CODE)); sys.dont_write_bytecode = True
import sf_params as P
import hv2_guard as GD
WORKERS = 2
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def check_manifest(man, base, label):
    bad = []
    for line in Path(man).read_text().splitlines():
        if not line.strip() or line.startswith("#"): continue
        h, f = line.split(None, 1); f = f.strip().lstrip("*")
        if not (base / f).exists() or sha(base / f) != h: bad.append(f)
    if bad: sys.exit(f"REFUSED: {label} mismatch {bad[:5]}")
def verify_files():
    ch = HV / "CODE-HASHES.sha256"
    if not ch.exists(): sys.exit("REFUSED: CODE-HASHES.sha256 missing (no CODE LOCK yet)")
    check_manifest(ch, HV, "code hash")
    man = HV / "data" / "MANIFEST.sha256"
    if not man.exists(): sys.exit("REFUSED: data/MANIFEST.sha256 missing")
    check_manifest(man, HV, "data")
    import pandas as pd
    snap = P.R2_SNAP
    if sha(snap / "MANIFEST-10y.tsv") != P.R2_MANIFEST_SHA: sys.exit("REFUSED: round-2 MANIFEST-10y.tsv sha mismatch")
    m = pd.read_csv(snap / "MANIFEST-10y.tsv", sep="\t")
    b2 = [r.file for r in m.itertuples() if not (snap / r.file).exists() or sha(snap / r.file) != r.sha256]
    if b2: sys.exit(f"REFUSED: snapshot mismatch {b2[:5]}")
    return sha(ch), sha(man), sha(HV / "PREREG-HEDGE-V2-R1.md"), sha(HV / "PREREG-HEDGE-V2-R2-VENUE.md")
def bus_check(text):
    f = BT / "_shared" / "fees" / "BINANCEUS-FEES.md"; h = sha(f)
    if not any("BINANCEUS-FEES" in r and h in r for r in text.splitlines() if r.startswith("|")): sys.exit(f"REFUSED: BINANCEUS-FEES.md sha {h} is not logged")
    m = re.search(r"BUS_BASE_TAKER_PCT:\s*([0-9.]+)%", f.read_text())
    if not m: sys.exit("REFUSED: BUS_BASE_TAKER_PCT not found")
    return float(m.group(1))
def venues_check(text):
    h = sha(HV / "data-meta" / "venues.json")
    if not any(h in r for r in text.splitlines() if r.startswith("|")): sys.exit("REFUSED: data-meta/venues.json sha is not logged")
def guard(review):
    ch, man, r1, r2 = verify_files(); text = LOG.read_text()
    ok, why = GD.guard_text(text, r1, r2, ch, review)
    if not ok: sys.exit(f"REFUSED: {why}. No real-price outcome run is allowed.")
    venues_check(text)
    return ch, man, r1, r2, bus_check(text), text
def blocks(stage): return (P.FW_START, P.SPLIT) if stage == "train" else (P.SPLIT, P.END_EXCL)

_G = {}
def work(v):
    import hv2_pipeline as HP
    a, b = _G["ab"]; hc, trend, meas, bus, hl = _G["d"]
    i = HP.FAMILY.index(v)
    ev = HP.evaluate_variant(v, hc, hl, meas, a, b, bus, P.B_CTRL, P.SEED0 + i * 101, trend)
    if _G["stage"] == "holdout": ev["whatif"] = HP.whatif(v, hc, meas, bus, P.END_EXCL)
    return v, ev

def main(stage, review):
    os.nice(max(0, 19 - os.nice(0)))
    ch, man, r1, r2, bus, text = guard(review)
    out = HV / "results"; out.mkdir(exist_ok=True)
    if stage == "holdout":
        lock = out / "results-holdout.LOCK"
        if not (out / "results-train.json").exists(): sys.exit("REFUSED: train results missing")
        if lock.exists(): sys.exit("REFUSED: holdout already run once (LOCK present)")
        lock.write_text(time.strftime("%Y-%m-%d %H:%M:%S %Z") + f" review {review}\n")
    import sf_env; sf_env.init()
    import hv2_pipeline as HP, hv2_engine as HE, pandas as pd
    n_trials, nrow = HP.dsr_n(text)
    hc, trend, meas = HP.load(); hl, _, _ = HP.load(fund="hl")
    _G.update(ab=blocks(stage), stage=stage, d=(hc, trend, meas, bus, hl))
    # warm the compiled kernel in the parent so forked workers inherit it
    v0 = HP.FAMILY[0]; HP.run_row(v0, hc, meas, blocks(stage)[0], blocks(stage)[0] + 30 * 86400, bus, light=True)
    import multiprocessing as mp
    with mp.get_context("fork").Pool(WORKERS) as pool: res = dict(pool.map(work, HP.FAMILY, chunksize=1))
    ss = HP.set_stats(res, n_trials)
    meta = dict(study="hedge-v2", stage=stage, block=blocks(stage), code_hashes_sha=ch, data_manifest_sha=man, prereg_r1_sha=r1, prereg_r2_sha=r2, base_prefix=GD.BASE_PREFIX,
                review=review, bus_pct=bus, dsr_n_trials=n_trials, dsr_n_source_row=nrow, finished=time.strftime("%Y-%m-%d %H:%M:%S %Z"),
                labels="NOT EXECUTABLE BY the Owner, research only; FUNDING paid-only (no funding received), OKX rates as proxy; rates of 2026-12-06 applied to 2022-2026 (assumption)")
    print("done", HP.write_results(out, stage, res, ss, meta))

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("train", "holdout"): sys.exit(__doc__)
    rv = a[a.index("--review") + 1] if "--review" in a and a.index("--review") + 1 < len(a) else None
    main(a[0], rv)
