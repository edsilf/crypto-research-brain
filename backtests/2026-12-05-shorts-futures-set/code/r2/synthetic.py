"""Synthetic markets for the self-test. NO real prices. Random walks with optional planted structure. Built on the REAL calendar (2017-01-01 .. 2026-12-04 UTC) so block dates apply."""
import numpy as np, pandas as pd
import common_v2 as C
from engine import Market

S0 = 1483228800            # 2017-01-01 00:00 UTC (Amendment 3 window start)
S1_ = C.END_EXCL           # 2026-12-04 00:00 UTC
HR = 3600

def _frames(close_h, high_h, low_h, open_h, vol_h, ts):
    h1 = pd.DataFrame(dict(ts=ts, o=open_h, h=high_h, l=low_h, c=close_h, v=vol_h))
    day = (h1.ts // 86400) * 86400; g = h1.groupby(day)
    d1 = pd.DataFrame(dict(ts=g.ts.first().index.values, o=g.o.first().values, h=g.h.max().values, l=g.l.min().values, c=g.c.last().values, v=g.v.sum().values))
    return h1, d1

def make_coin(seed, sig_h=0.004, planted=None, ts0=S0, ts1=S1_):
    """planted: None | dict(kind='P', rate=..., drift_h=..., hours=...) | dict(kind='W', a1=, a2=, k1=5, k2=8) (4h-level two-sinusoid in returns, N=127)."""
    g = np.random.default_rng(seed); ts = np.arange(ts0, ts1, HR, dtype=np.int64); n = len(ts)
    r = g.normal(0, sig_h, n); vol = np.exp(g.normal(0, 0.3, n)) * 1000.0
    if planted:
        if planted["kind"] == "P":
            nb = n // 4; hit = np.flatnonzero(g.random(nb) < planted["rate"])
            hit = hit[hit > 60]
            for b in hit:
                i = b * 4; k = sig_h / 0.004; r[i:i + 4] = 0.009 * k + g.normal(0, 0.001 * k, 4)                     # large bullish 4h bar
                vol[i:i + 4] *= 6.0
                r[i + 4:i + 4 + planted["hours"]] += planted["drift_h"]
        elif planted["kind"] == "W":
            nb = n // 4; N = 127; tb = np.arange(nb)
            sig4 = planted["a1"] * np.cos(2 * np.pi * planted["k1"] * tb / N + 0.7) + planted["a2"] * np.cos(2 * np.pi * planted["k2"] * tb / N + 2.1)
            r[:nb * 4] += np.repeat(sig4 / 4.0, 4)
    lc = np.log(30000.0) + np.cumsum(r); c = np.exp(lc); o = np.concatenate([[c[0]], c[:-1]])
    wick = np.abs(g.normal(0, sig_h * 0.6, (2, n)))
    h = np.maximum(o, c) * np.exp(wick[0]); l = np.minimum(o, c) * np.exp(-wick[1])
    return _frames(c, h, l, o, vol, ts)

def make_market(seed, coins=("BTC", "ETH", "SOL", "APT", "ATOM", "FFF"), planted=None, planted_coins=None, sig_h=0.004, listing=None):
    """listing: dict coin -> first-bar epoch (a coin listed later has NO earlier bars: no back-fill)."""
    h1 = {}; d1 = {}; listing = listing or {}
    for i, c in enumerate(coins):
        pl = planted if (planted and (planted_coins is None or c in planted_coins)) else None
        h1[c], d1[c] = make_coin(seed * 1000 + i, sig_h, pl, ts0=listing.get(c, S0))
    return Market(h1, d1)

def crafted(bars: dict, ts0: int):
    """bars: coin -> list of (o,h,l,c) 1h bars from ts0. Returns Market with empty daily frames (engine-only tests)."""
    h1 = {}
    for coin, b in bars.items():
        a = np.array(b, float); ts = ts0 + HR * np.arange(len(a), dtype=np.int64)
        h1[coin] = pd.DataFrame(dict(ts=ts, o=a[:, 0], h=a[:, 1], l=a[:, 2], c=a[:, 3], v=np.full(len(a), 1000.0)))
    return Market(h1, {c: pd.DataFrame() for c in h1})
