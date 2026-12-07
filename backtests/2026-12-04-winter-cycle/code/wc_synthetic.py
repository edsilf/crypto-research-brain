"""Synthetic markets for the WINTER-CYCLE self-test. NO real prices. Hourly Gaussian random walks on the real calendar (2017-01-01 07:00 UTC ..
END_EXCL) with an optional PLANTED deterministic cycle in log price: sum_i a_i cos(2 pi t / P_i + phase_i), P_i in days."""
import wc_common as WCC
import numpy as np, pandas as pd
C, E = WCC.C, WCC.E
HR = 3600; S0 = 1483228800

def make_coin(seed, sig_h=0.004, cycles=(), ts0=S0, ts1=None, vol_cycle=False):
    ts1 = ts1 or C.END_EXCL; g = np.random.default_rng(seed); ts = np.arange(ts0, ts1, HR, dtype=np.int64); n = len(ts)
    lc = np.log(30000.0) + np.cumsum(g.normal(0, sig_h, n)); td = (ts - ts0) / 86400.0
    for a, P, ph in cycles: lc = lc + a * np.cos(2 * np.pi * td / P + ph)
    c = np.exp(lc); o = np.concatenate([[c[0]], c[:-1]]); wick = np.abs(g.normal(0, sig_h * 0.6, (2, n)))
    h = np.maximum(o, c) * np.exp(wick[0]); l = np.minimum(o, c) * np.exp(-wick[1]); v = np.exp(g.normal(0, 0.3, n)) * 1000.0
    if vol_cycle and cycles: v = v * np.exp(0.8 * np.cos(2 * np.pi * td / cycles[0][1] + cycles[0][2]))
    h1 = pd.DataFrame(dict(ts=ts, o=o, h=h, l=l, c=c, v=v)); day = (h1.ts // 86400) * 86400; gg = h1.groupby(day)
    d1 = pd.DataFrame(dict(ts=gg.ts.first().index.values, o=gg.o.first().values, h=gg.h.max().values, l=gg.l.min().values, c=gg.c.last().values, v=gg.v.sum().values))
    return h1, d1

def make_market(seed, coins=("BTC", "ETH", "SOL", "AAA", "BBB", "CCC"), cycles=(), planted_coins=None, sig_h=0.004, vol_cycle=False):
    h1 = {}; d1 = {}
    for i, c in enumerate(coins):
        cy = cycles if (planted_coins is None or c in planted_coins) else ()
        cy = [(a, P, ph + 0.9 * i) for a, P, ph in cy]
        h1[c], d1[c] = make_coin(seed * 1000 + i, sig_h, cy, vol_cycle=vol_cycle)
    return E.Market(h1, d1)
