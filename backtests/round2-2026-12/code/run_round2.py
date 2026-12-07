"""Round 2 REAL-DATA driver. GUARDED: refuses to run unless PREREG-LOG.md has a row that contains the word CLEARED for the master sha, Amendment 2 and Amendment 3, AND a row that logs the ten-year re-snapshot manifest.
Usage (only after clearance): ROUND2_SNAP=<ten-year snapshot> ROUND2_END_EXCL=<frozen end> python run_round2.py train|holdout
The holdout runs ONCE (a lock file prevents a second run). Nothing in this file is executed by the self-test except the guard refusal."""
import sys, json, os, re
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent; LOG = BASE.parent / "PREREG-LOG.md"
NEED = {"master": "2041b0ebea1889325b2a6b0524a50523e643998a3abe40b01b2dbcaf9051739d", "amend2": "2349cf27249536d9446fd63cc115c271666921c11ce2e2e0e762f989790c95aa", "amend3": "b5739a106b202b6f9d6cffd9b5bebab197a32948d5861508c3f2c07fb2f69609"}

def guard():
    rows = LOG.read_text().splitlines()
    cleared = [r for r in rows if "CLEARED" in r and "NOT CLEARED" not in r.upper().replace("CLEARED BY", "CLEARED")]
    ok = {k: any(v[:8] in r for r in cleared) for k, v in NEED.items()}
    snap = any(("TEN-YEAR RE-SNAPSHOT" in r.upper() or "10-YEAR RE-SNAPSHOT" in r.upper()) and re.search(r"[0-9a-f]{64}", r) for r in rows)
    if not (all(ok.values()) and snap):
        sys.exit(f"REFUSED: PREREG-LOG has no CLEARED row for {[k for k, v in ok.items() if not v]} or no ten-year re-snapshot row (found={snap}). No real-price outcome run is allowed. Nothing was read.")

def main(block):
    guard()
    import numpy as np, pandas as pd
    import common_v2 as C, engine as E, pipeline as PL, stats as ST
    lock = BASE / f"results-{block}.LOCK"
    if block == "holdout" and (lock.exists() or (BASE / "results-holdout.json").exists()): sys.exit("REFUSED: the holdout is single-run and has already been run.")
    if block == "holdout" and not (BASE / "results-train.json").exists(): sys.exit("REFUSED: the train run must be saved first (master 4.9).")
    cost = E.CostModel.from_csv(BASE / "data-snapshot" / "aux" / "kraken_touch_spread_2026-12-03.csv") if (BASE / "data-snapshot" / "aux" / "kraken_touch_spread_2026-12-03.csv").exists() else E.CostModel.from_csv(sys.argv[2])
    mkt = E.Market.from_snapshot(); out = {"block": block, "END_EXCL": C.END_EXCL, "SPLIT": C.SPLIT, "variants": {}}
    if block == "holdout": lock.write_text("started")
    series = {}; pvals = {}
    for name in PL.VARS[:-1]:
        r = PL.run_variant(mkt, name, block, cost, draws=1000); series[name] = r.pop("daily_returns"); tr = r.pop("trades"); r["slices"] = PL.slices(tr)
        pvals[name] = r["ctrl_ps"]["primary_placebo"]; out["variants"][name] = r
    pv = PL.run_pveto_signal_level(mkt, block, cost); pvals["P-veto"] = pv["pf"]["p_perm"]; g = pv.pop("gated_trades"); out["variants"]["P-veto"] = pv
    rc = PL.run_pveto_rc(mkt, cost); out["pveto_rc"] = rc
    names = PL.VARS; adj = ST.holm([pvals[n] if out["variants"][n].get("rows", {"pf": {"n": 1}})["pf"]["n"] > 0 else 1.0 for n in names], 12)
    out["holm12"] = dict(zip(names, adj)); out["holm9_report_only"] = dict(zip(names, ST.holm([pvals[n] for n in names], 9)))
    json.dump(out, open(BASE / f"results-{block}.json", "w"), indent=1, default=str)

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("train", "holdout"): sys.exit("usage: run_round2.py train|holdout")
    main(sys.argv[1])
