"""Null false-positive-rate check (synthetic only). For each variant listed, N independent NULL markets (patterns planted, NO drift); count how often
G5 (C1, C2, C3 all p <= 0.05) passes. Nominal for a single correlated control trio is about 5%. Also records observed mean minus mean of control means (bias check).
Usage: nice -n 19 python selftest_fpr.py VARIANT [N] [DRAWS] -> ../selftest-fpr-<VARIANT>.json"""
import sys, json, time
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import numpy as np
import selftest as T, pulse_engine as P
name = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 20; D = int(sys.argv[3]) if len(sys.argv) > 3 else 100
kind, tf = name.split("-"); rows = []; t0 = time.time()
for s in range(N):
    m = T.market(kind, 0.0, seed=1000 + s, tf=tf); r = P.run_variant(m, name, "train", T.COST, draws=D)
    cp = r["ctrl_ps"]; obs = r["rows"]["pf"]["mean"]; cm = r["ctrl_mean_of_means"]
    rows.append(dict(seed=1000 + s, n=r["rows"]["pf"]["n"], obs=obs, ctrl_means=cm, ps=cp, g5=all(v <= 0.05 for v in cp.values())))
    print(rows[-1], flush=True)
diff = [x["obs"] - np.mean(list(x["ctrl_means"].values())) for x in rows if x["obs"] is not None]
out = dict(variant=name, N=N, draws=D, g5_pass_count=sum(x["g5"] for x in rows), g5_rate=sum(x["g5"] for x in rows) / N,
           c1_le05=sum(x["ps"]["C1"] <= 0.05 for x in rows), mean_obs_minus_ctrl=float(np.mean(diff)), sd_obs_minus_ctrl=float(np.std(diff, ddof=1)), seconds=time.time() - t0, rows=rows)
json.dump(out, open(HERE.parent / f"selftest-fpr-{name}.json", "w"), indent=1, default=str)
print({k: v for k, v in out.items() if k != "rows"})
