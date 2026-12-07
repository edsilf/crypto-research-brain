import sys, time, json
sys.dont_write_bytecode = True
sys.path.insert(0, "<brain-root>/backtests/_harness")
import numpy as np, hx_synth as S, hx_gates as G
fz = json.load(open("<brain-root>/backtests/_harness/tests/CONTROLS-FROZEN.json"))
cs = 0.01656828 / 2
grid = G.make_grid("EMA")
for kind, seed in (("planted", 900001), ("null", 900002)):
    rng = np.random.default_rng(seed)
    o, c = (S.planted_series(2556, rng, fz["S_MU"]) if kind == "planted" else S.null_series(2556, rng))
    for B2, B4 in ((1000, 200), (2000, 2000)):
        t = time.time(); r = G.four_gates(grid, o, c, cs, W=1461, B2=B2, B4=B4, seed=seed, run_all=False)
        print(kind, B2, B4, "stopped_at", r.get("stopped_at"), "passed_all", r.get("passed_all"), "seconds", round(time.time() - t, 1), flush=True)
