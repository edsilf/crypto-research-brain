"""Sensitivity run for AMENDMENT-2026-12-03 (hashed before this run).
Drops flat zero-volume hourly bars and the partial 2026-12-04 daily bar.
Writes here only; does not touch frozen v2 results."""
import sys, time
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import phi_test_v2 as V

HERE = Path(__file__).resolve().parent
_orig_load = V.load

def load(pair, tf, src="coinbase"):
    d = _orig_load(pair, tf, src)
    dropped = 0
    if tf == "1h":
        flat = (d.volume == 0) & (d.high == d.low)
        dropped = int(flat.sum())
        d = d.loc[~flat].reset_index(drop=True)
    if tf == "1d":
        # drop partial last UTC day 2026-12-04
        last = pd.to_datetime(d.date, utc=True)
        drop = last.dt.strftime("%Y-%m-%d") == "2026-12-04"
        dropped = int(drop.sum())
        d = d.loc[~drop].reset_index(drop=True)
    d.attrs["amendment_dropped"] = dropped
    return d

V.load = load
V.HERE = HERE  # charts/results go here

if __name__ == "__main__":
    t0 = time.time()
    R = dict(amendment="AMENDMENT-2026-12-03-sol-placeholders-and-partial-bar.md", seed=V.SEED)
    holdp = {}
    for tf in ["1d", "1h"]:
        R.setdefault("coinbase", {})[tf] = {}
        for X in V.GRID[tf]:
            draws = V.NDRAW if abs(X - V.CANON[tf]) < 1e-12 else V.NDRAW_ROBUST
            print(f"AMEND CB {tf} X={X} draws={draws}", flush=True)
            R["coinbase"][tf][str(X)] = V.run_one(tf, X, "coinbase", draws)
            if abs(X - V.CANON[tf]) < 1e-12:
                h = R["coinbase"][tf][str(X)]["hold"]
                holdp[f"{tf}_T1"] = h["test1"]["p"]
                holdp[f"{tf}_T2"] = h["test2"]["p"]
                holdp[f"{tf}_T3"] = h["test3"]["p_neighbour"]
                holdp[f"{tf}_T4"] = h["test4_long"]["p_vs_placebo"]
    R["holm_adjusted_holdout"] = V.holm(holdp)
    R["raw_holdout_p"] = holdp
    import json
    json.dump(R, open(HERE / "results.json", "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    # short summary
    rows = []
    for tf, xd in R["coinbase"].items():
        for Xs, blk in xd.items():
            h = blk["hold"]
            t1, t4 = h["test1"], h["test4_long"]
            rows.append(dict(tf=tf, X=float(Xs), t1_rate=t1["fib_rate"], t1_null=t1["null_mean"], t1_p=t1["p"],
                             t4L_n=t4["n_trades"], t4L_gross=t4["gross_mean"],
                             t4L_net_0_12=t4.get("net_mean_binanceus_fees_plus_slip_0.12pct"),
                             t4L_p=t4["p_vs_placebo"], t3_p=h["test3"]["p_neighbour"], t3_diff=h["test3"]["diff"]))
    pd.DataFrame(rows).to_csv(HERE / "results_summary.csv", index=False)
    print("HOLM", R["holm_adjusted_holdout"])
    print("RAW", holdp)
    print(pd.DataFrame(rows).to_string(index=False))
    print("elapsed_s", round(time.time() - t0, 1))
