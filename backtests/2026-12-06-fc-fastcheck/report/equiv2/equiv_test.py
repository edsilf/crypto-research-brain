"""Synthetic-only: (1) mtm_daily_rows vs calling the pre-patch (running-sum) mtm_daily once per row must be BIT-IDENTICAL (np.array_equal).
(2) cached member_days vs the uncached list-comprehension must be BIT-IDENTICAL. No real market data is read."""
import sys, time, numpy as np, importlib.util
from pathlib import Path
HERE = Path(__file__).resolve().parent; CODE = HERE.parent.parent / "code"
sys.path.insert(0, str(CODE)); sys.dont_write_bytecode = True
import sf_env; sf_env.init()
import fc_engine as FC, pandas as pd
def load(n, f):
    sp = importlib.util.spec_from_file_location(n, f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
A = load("fp_before", HERE / "fc_pipeline_before_cache.py")   # running-sum mtm_daily (already bit-identical to locked funding walk)
B = load("fp_after", CODE / "fc_pipeline.py")
W0 = load("fw_before", HERE / "fc_wide_before_cache.py")
# import the patched module under its real name after path is set
import fc_wide as W1
H, D = FC.H, FC.D
rng = np.random.default_rng(7); n_eq = 0; n_cases = 0; ta = tb = 0.0
ROWS = ("PF", "PF_2X", "KRF", "BUS", "GROSS")
for trial in range(60):
    n = int(rng.integers(2000, 30000)); G = 1_577_836_800 + H * np.arange(n, dtype=np.int64)
    px = 10 ** rng.uniform(-4, 4) * np.exp(np.cumsum(rng.normal(0, 0.01, n))); fo = px.copy(); fo[rng.random(n) < 0.05] = np.nan; fo[: int(rng.integers(0, 60))] = np.nan
    step = int(rng.choice([1, 4, 8])); T = G[0] - 20 * H + H * np.arange(0, n + 40, step, dtype=np.int64); r = rng.normal(1e-4, 3e-4, len(T))
    pr = FC.Pair("X", G, px, px, px, px, fo, fo, fo, fo, T, r)
    days = FC.decision_days(int(G[0]) + 2 * D, int(G[-1]) - 2 * D)
    trades = []; t = int(days[0]) + int(rng.integers(0, 5)) * D
    while t < days[-1]:
        hold = int(rng.integers(1, 400)) * D + int(rng.integers(0, 24)) * H; e = min(t + hold, int(days[-1]) + H)
        tr = dict(entry_ts=t + H, exit_ts=e, S0=float(np.nan_to_num(px[(t + H - G[0]) // H], nan=1.0)), F0=float(rng.uniform(0.5, 2) * px[min((t + H - G[0]) // H, n - 1)]))
        for row in ROWS: tr[f"net_{row}"] = None if rng.random() < 0.1 else float(rng.normal(0, 0.02))
        trades.append(tr); t = e + int(rng.integers(0, 30)) * D + D
    rts = {row: (float(rng.uniform(0, 0.02)), float(rng.uniform(0, 0.02))) for row in ROWS}
    t0 = time.perf_counter(); xs = {row: A.mtm_daily(pr, trades, days, row, rts[row]) for row in ROWS}; ta += time.perf_counter() - t0
    t0 = time.perf_counter(); ys = B.mtm_daily_rows(pr, trades, days, rts); tb += time.perf_counter() - t0
    for row in ROWS:
        n_cases += 1; n_eq += int(np.array_equal(xs[row], ys[row]))
        # also: after-patch mtm_daily (delegates) equals before
        n_cases += 1; n_eq += int(np.array_equal(xs[row], B.mtm_daily(pr, trades, days, row, rts[row])))
print(f"mtm cases {n_cases}; bit-identical {n_eq}; before (5x solo) {ta:.2f} s; after (rows) {tb:.2f} s; speed-up x{ta / tb if tb else 0:.1f}")

# member_days cache
W1._MD_CACHE.clear()
rng2 = np.random.default_rng(11); md_eq = md_n = 0
for trial in range(40):
    a = 1577923200 + int(rng2.integers(0, 400)) * D; days = FC.decision_days(a, a + int(rng2.integers(200, 800)) * D)
    n_u = int(rng2.integers(5, 40)); perps = [f"P{i}USDT" for i in range(n_u)]
    months = sorted({W0.month_start(int(d)) for d in days[:: max(1, len(days)//20)]})
    universe = []
    for perp in perps:
        for R in months:
            if rng2.random() < 0.4: universe.append(dict(R=int(R), perp=perp, rank=1))
    for perp in perps + ["ABSENTUSDT"]:
        x = W0.member_days(universe, perp, days)
        y = W1.member_days(universe, perp, days)
        y2 = W1.member_days(universe, perp, days.copy())  # cache hit, different array object, same values
        md_n += 2; md_eq += int(np.array_equal(x, y)) + int(np.array_equal(x, y2))
print(f"member_days cases {md_n}; bit-identical {md_eq}; cache entries {len(W1._MD_CACHE)}")
ok = n_eq == n_cases and md_eq == md_n
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
