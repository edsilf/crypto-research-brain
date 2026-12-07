"""Synthetic-only test: locked fc_pipeline.mtm_daily vs runtime-fixed mtm_daily must be BIT-IDENTICAL (array_equal, not allclose). No real data is read."""
import sys, time, numpy as np, importlib.util
sys.path.insert(0, "../../code"); sys.dont_write_bytecode = True
import sf_env; sf_env.init()
import fc_engine as FC
def load(n, f):
    sp = importlib.util.spec_from_file_location(n, f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
A = load("fp_locked", "fc_pipeline_locked.py"); B = load("fp_fixed", "fc_pipeline_fixed.py"); H, D = FC.H, FC.D
rng = np.random.default_rng(7); n_eq = 0; n_cases = 0; ta = tb = 0.0
for trial in range(60):
    n = int(rng.integers(2000, 30000)); G = 1_577_836_800 + H * np.arange(n, dtype=np.int64)
    px = 10 ** rng.uniform(-4, 4) * np.exp(np.cumsum(rng.normal(0, 0.01, n))); fo = px.copy(); fo[rng.random(n) < 0.05] = np.nan; fo[: int(rng.integers(0, 60))] = np.nan
    step = int(rng.choice([1, 4, 8])); T = G[0] - 20 * H + H * np.arange(0, n + 40, step, dtype=np.int64); r = rng.normal(1e-4, 3e-4, len(T))
    pr = FC.Pair("X", G, px, px, px, px, fo, fo, fo, fo, T, r)
    days = FC.decision_days(int(G[0]) + 2 * D, int(G[-1]) - 2 * D)
    trades = []; t = int(days[0]) + int(rng.integers(0, 5)) * D
    while t < days[-1]:
        hold = int(rng.integers(1, 400)) * D + int(rng.integers(0, 24)) * H; e = min(t + hold, int(days[-1]) + H)
        trades.append(dict(entry_ts=t + H, exit_ts=e, S0=float(np.nan_to_num(px[(t + H - G[0]) // H], nan=1.0)), F0=float(rng.uniform(0.5, 2) * px[min((t + H - G[0]) // H, n - 1)]),
                           net_PF=float(rng.normal(0, 0.02)), net_GROSS=None if rng.random() < 0.1 else float(rng.normal(0, 0.02))))
        t = e + int(rng.integers(0, 30)) * D + D
    for row in ("PF", "GROSS"):
        rt = (float(rng.uniform(0, 0.02)), 0.007)
        t0 = time.perf_counter(); x = A.mtm_daily(pr, trades, days, row, rt); ta += time.perf_counter() - t0
        t0 = time.perf_counter(); y = B.mtm_daily(pr, trades, days, row, rt); tb += time.perf_counter() - t0
        n_cases += 1; n_eq += int(np.array_equal(x, y))
print(f"cases {n_cases}; bit-identical {n_eq}; locked {ta:.2f} s; fixed {tb:.2f} s; speed-up x{ta / tb:.1f}")
sys.exit(0 if n_eq == n_cases else 1)
