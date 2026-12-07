"""Synthetic hourly markets for the self-test (no real data). Regime-switching volatility schedule; edge=True plants calm-trend
continuation (drift in low-vol up segments) and ranging mean reversion (OU); edge=False uses the SAME volatility schedule with
driftless, unpredictable returns."""
import numpy as np
T0 = 1483228800 - 90 * 86400   # arbitrary hour-aligned start
def schedule(rng, n):
    seg = []; i = 0
    kinds = ["calm_up", "range", "normal", "nervous", "crash", "calm_up", "range", "normal"]
    while i < n:
        k = kinds[rng.integers(len(kinds))]
        L = int(rng.integers(40, 120)) if k == "crash" else int(rng.integers(150, 600))
        seg.append((k, i, min(n, i + L))); i += L
    return seg
def gen_coin(seed, n=30000, edge=True, start=T0, kappa=0.04, sub=4):
    """path simulated at 1/sub-hour steps; o/h/l/c of each hour come from that path (wicks are path-consistent)."""
    rng = np.random.default_rng(seed); m = n * sub; lp = np.zeros(m + 1); x = np.log(100.0); lp[0] = x; sq = np.sqrt(sub)
    k_i = 0
    for k, a, b in schedule(rng, n):
        level = x
        for jj in range(a * sub, b * sub):
            j = jj // sub - a
            if k == "calm_up": s, mu = 0.003, (0.0008 if edge else 0.0)
            elif k == "range": s, mu = 0.003, 0.0
            elif k == "normal": s, mu = 0.006, 0.0
            elif k == "nervous": s, mu = 0.003 + 0.009 * min(1.0, j / 48), 0.0
            else: s, mu = 0.015, (-0.003 if edge else 0.0)
            e = rng.standard_normal() * s / sq
            if k == "range" and edge: x = x + kappa / sub * (level - x) + e
            else: x = x + mu / sub + e
            lp[jj + 1] = x
    P = np.exp(lp); W = np.lib.stride_tricks.sliding_window_view(P, sub + 1)[::sub][:n]
    o = W[:, 0]; c = W[:, -1]; hi = W.max(axis=1); lo = W.min(axis=1)
    v = rng.lognormal(3, 0.5, n); ph = np.zeros(n, bool)
    ts = start + 3600 * np.arange(n, dtype=np.int64)
    return ts, o, hi, lo, c, v, ph
def market(seed, names=("AAA", "BBB", "CCC"), n=30000, edge=True, kappa=0.04):
    return {nm: gen_coin(seed * 100 + k, n, edge, kappa=kappa) for k, nm in enumerate(names)}
