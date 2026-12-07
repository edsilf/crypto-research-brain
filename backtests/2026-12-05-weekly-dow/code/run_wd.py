"""WEEKLY-DOW REAL-DATA driver. GUARDED (PREREG sec 12). BACKTEST ONLY.
Refuses unless wd_guardlib.two_keys passes on backtests/PREREG-LOG.md: the latest 'weekly-dow CODE LOCK' row quotes the CODE-HASHES sha (first 8 hex); then
two DISTINCT rows AFTER the latest CODE LOCK / weekly-dow AMENDMENT row whose description names 'weekly-dow clearance' and the word CLEARED (no NOT CLEARED /
UNCLEARED anywhere in the row), each quoting the first 12 hex of PREREG.md's sha256 and the SAME review sha prefix (>= 8 hex, --review): one naming Overseer 3
and not Lead Brain, the other naming Lead Brain and not Overseer. Before any price is read it re-verifies every file in CODE-HASHES.sha256, PREREG.md, the locked
round-2 stats.py, the data manifest and all 7 data files, and the BINANCEUS-FEES sha (must be in a PREREG-LOG row naming BINANCEUS-FEES).
Usage (only after clearance):  nice -n 19 python3 -B code/run_wd.py train|holdout|final --review <hex8+> [--cum-trials N]   (N raise-only, >= 359)
 train   : Block A + pre2022_unseen; runs once; writes results/results-train.json, per-buy-block_A.csv, picks-train.json (chmod 444; its sha must be logged in
           PREREG-LOG before the holdout step).
 holdout : Block B + ten_year; refuses unless picks-train.json's sha is in a PREREG-LOG row and no results-holdout.LOCK exists; creates the LOCK first (once).
 final   : merges train + holdout, set statistics, results.json, results.md, regime charts."""
import sys, os, json, time, argparse
sys.dont_write_bytecode = True
from pathlib import Path
CODE = Path(__file__).resolve().parent; BASE = CODE.parent; LOG = BASE.parent / "PREREG-LOG.md"; sys.path.insert(0, str(CODE))
PREREG_SHA = "75b9a64bbdcbee35d81cf8dc858ee360a0100ac9e01cfb01c0d98ed9ca21d813"
import wd_common as W
sha = W.sha

def verify_files():
    ch = BASE / "prereg" / "CODE-HASHES.sha256"
    if not ch.exists(): sys.exit("REFUSED: prereg/CODE-HASHES.sha256 missing")
    bad = []
    for line in ch.read_text().splitlines():
        if not line.strip() or line.startswith("#"): continue
        h, f = line.split(None, 1); f = f.strip().lstrip("*")
        if not (BASE / f).exists() or sha(BASE / f) != h: bad.append(f)
    if not (BASE / "PREREG.md").exists() or sha(BASE / "PREREG.md") != PREREG_SHA: bad.append("PREREG.md")
    if (CODE / "__pycache__").exists(): bad.append("code/__pycache__ present")
    if bad: sys.exit(f"REFUSED: hash mismatch {bad}")
    W.verify_data(W.DATA_MANIFEST_SHA); return sha(ch)

def bus_check(text):
    f = W.BUS_FILE
    if not f.exists(): return None, dict(status="not measured: BINANCEUS-FEES.md absent")
    h = sha(f)
    if not any("BINANCEUS-FEES" in r and h in r for r in text.splitlines() if r.startswith("|")): sys.exit(f"REFUSED: {f} sha {h} is not logged in PREREG-LOG (row containing BINANCEUS-FEES and the full sha)")
    v, line = W.parse_bus_taker(f.read_text())
    return v, dict(status="measured" if v is not None else "not measured: " + line, file=str(f), sha=h, line=line, base_taker=v)

def guard(review):
    import wd_guardlib as GL
    ch = verify_files(); text = LOG.read_text(); ok, why = GL.two_keys(text, PREREG_SHA, ch, review)
    if not ok: sys.exit(f"REFUSED: {'; '.join(why)}. No real-price outcome run is allowed. No price was read.")
    bus, info = bus_check(text); return ch, bus, info, text

def run_windows(mk, windows, cost, n_cum, draws=1000, nboot=10000):
    import wd_pipeline as PP
    out = {}; pbs = []
    for w in windows:
        t = time.time(); res, pb = PP.run_window(mk, w, cost, draws=draws, nboot=nboot)
        res["runtime_s"] = round(time.time() - t, 1); out[w] = res
        if w in ("block_A", "block_B"): res["set"] = PP.block_set_stats(res, n_cum)
        if w in ("block_A", "block_B", "ten_year"): res["picks"] = PP.picks_from(res)
        if len(pb) and w in ("block_A", "block_B"): pbs.append((w, pb))
        print(f"{w} done {res['runtime_s']} s", flush=True)
    return out, pbs

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("step", choices=["train", "holdout", "final"]); ap.add_argument("--review", required=True); ap.add_argument("--cum-trials", type=int, default=W.N_CUM_MIN)
    a = ap.parse_args(); n_cum = a.cum_trials
    if n_cum < W.N_CUM_MIN: sys.exit(f"REFUSED: --cum-trials {n_cum} is below {W.N_CUM_MIN} (raise-only)")
    ch, bus, info, text = guard(a.review)
    import wd_pipeline as PP
    R = BASE / "results"; R.mkdir(exist_ok=True)
    meta = dict(prereg_sha=PREREG_SHA, code_hashes_sha=ch, review_prefix=a.review, n_cum=n_cum, bus=info, started=time.strftime("%Y-%m-%d %H:%M %Z"))
    if a.step == "train":
        if (R / "results-train.json").exists(): sys.exit("REFUSED: results-train.json exists (the train run is once)")
        mk = W.load_market(); cost = W.Cost.from_csv(W.DATA / "aux" / "kraken_touch_spread_2026-12-03.csv", bus)
        out, pbs = run_windows(mk, W.TRAIN_WINDOWS, cost, n_cum); out["meta"] = meta
        for w, pb in pbs: pb.to_csv(R / f"per-buy-{w}.csv", index=False)
        PP.jdump(out, R / "results-train.json"); PP.jdump(dict(picks_blockA=out["block_A"]["picks"], rule="PREREG sec 7", n_cum=n_cum), R / "picks-train.json")
        os.chmod(R / "picks-train.json", 0o444); os.chmod(R / "results-train.json", 0o444); print("picks-train.json sha", sha(R / "picks-train.json"), "results-train.json sha", sha(R / "results-train.json"))
    elif a.step == "holdout":
        if not (R / "results-train.json").exists() or not (R / "picks-train.json").exists(): sys.exit("REFUSED: run train first")
        if (R / "results-holdout.LOCK").exists(): sys.exit("REFUSED: results-holdout.LOCK exists (the holdout runs once)")
        ph = sha(R / "picks-train.json")
        if not any(ph in r for r in text.splitlines() if r.startswith("|") and "weekly-dow" in r): sys.exit("REFUSED: picks-train.json sha is not in a PREREG-LOG row naming weekly-dow; log it before the holdout")
        (R / "results-holdout.LOCK").write_text(f"holdout started {meta['started']} review {a.review} picks {ph}\n"); os.chmod(R / "results-holdout.LOCK", 0o444)
        mk = W.load_market(); cost = W.Cost.from_csv(W.DATA / "aux" / "kraken_touch_spread_2026-12-03.csv", bus)
        out, pbs = run_windows(mk, W.HOLDOUT_WINDOWS, cost, n_cum); out["meta"] = meta
        for w, pb in pbs: pb.to_csv(R / f"per-buy-{w}.csv", index=False)
        PP.jdump(out, R / "results-holdout.json"); os.chmod(R / "results-holdout.json", 0o444); print("results-holdout.json sha", sha(R / "results-holdout.json"))
    else:
        import final_wd as FW
        FW.main(BASE, n_cum, meta)

if __name__ == "__main__": main()
