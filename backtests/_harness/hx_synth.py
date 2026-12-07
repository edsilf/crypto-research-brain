"""HX synthetic series for harness controls. Pure numpy. No real data."""
import numpy as np

def garch_returns(n, rng, sigma0=0.03, alpha=0.08, beta=0.90):
    """GARCH(1,1) daily returns, unconditional sd = sigma0 (crypto-like vol clustering)."""
    omega = sigma0 ** 2 * (1 - alpha - beta); v = sigma0 ** 2; r = np.empty(n)
    for t in range(n):
        r[t] = np.sqrt(v) * rng.standard_normal(); v = omega + alpha * r[t] ** 2 + beta * v
    return r

def ohlc_from_returns(r, rng, p0=100.0, gap_share=0.3):
    """split each daily log return into an overnight gap part and an intra-bar part (random split), returning open and close arrays"""
    n = len(r); w = rng.uniform(0, 2 * gap_share, n).clip(0, 1); g = r * w; i = r - g
    c = np.empty(n); o = np.empty(n); prev = p0
    for k in range(n):
        o[k] = prev * np.exp(g[k]); c[k] = o[k] * np.exp(i[k]); prev = c[k]
    return o, c

def null_series(n, rng, sigma0=0.03):
    return ohlc_from_returns(garch_returns(n, rng, sigma0), rng)

def planted_series(n, rng, s_mu, rho=0.97, sigma0=0.03):
    """planted persistent drift: mu_t = rho*mu_{t-1} + sqrt(1-rho^2)*s_mu*z_t (AR(1), stationary sd s_mu, per-day log-return units) added to GARCH noise"""
    z = rng.standard_normal(n); mu = np.empty(n); m = 0.0
    for t in range(n):
        m = rho * m + np.sqrt(1 - rho ** 2) * s_mu * z[t]; mu[t] = m
    return ohlc_from_returns(garch_returns(n, rng, sigma0) + mu, rng)

def randsign_grid(n, rng, K=25, flip_p=1 / 30.0):
    """negative-control grid: K random +-1 telegraph processes (mean hold 1/flip_p bars, EMA 20/50-like turnover), fixed before seeing the series"""
    grid = []
    for k in range(K):
        s = 1.0 if rng.random() < 0.5 else -1.0; h = np.empty(n)
        for t in range(n):
            if rng.random() < flip_p: s = -s
            h[t] = s
        h[:50] = 0.0
        grid.append(dict(fam="RANDSIGN", p=(k,), ls=True, coord=(k,), name=f"RS{k}", hold=h))
    return grid
