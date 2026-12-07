"""PULSE SET signal math (PREREG sections 3.1-3.4). Pure array functions. SIGNALS ONLY: nothing here reads or computes a return, P&L or outcome.
Every feature at bar t uses bars <= t (windows end at t-1, or at t-Q-1 for the QL baseline). Each function returns (flag, computable)."""
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv

L = {"4h": 42, "1d": 30}; Q = {"4h": 6, "1d": 5}; GAP = {"4h": 6, "1d": 3}
VS_VOL = 5.0; VS_HOLD = 0.5
QL_QV = 0.6; QL_QR = 0.75; QL_LV = 2.5; QL_LR = 1.5
DV_V = 1.0
TK_Z = 2.0
WARM = {"VS": {"4h": 43, "1d": 31}, "QL": {"4h": 49, "1d": 36}, "DV": {"4h": 43, "1d": 31}, "TK": {"4h": 43, "1d": 31}}

def trailing(x, n, lag, fn):
    """out[t] = fn(x[t-lag-n+1 .. t-lag]) (n values ending lag bars before t); NaN if any value is NaN or not enough history."""
    x = np.asarray(x, float); T = len(x); out = np.full(T, np.nan)
    if T < n + lag: return out
    w = swv(x, n); ok = ~np.isnan(w).any(axis=1)
    val = np.full(len(w), np.nan); val[ok] = fn(w[ok])
    t = np.arange(n - 1 + lag, T); out[t] = val[t - lag - n + 1]
    return out

med = lambda w: np.median(w, axis=1)
mx = lambda w: w.max(axis=1)
mn = lambda w: w.min(axis=1)
mean = lambda w: w.mean(axis=1)
sd1 = lambda w: w.std(axis=1, ddof=1)

def _nn(*a):
    m = np.ones(len(a[0]), bool)
    for x in a: m &= ~np.isnan(x)
    return m

def volspike(o, h, l, c, v, atr, tf):
    bv = trailing(v, L[tf], 1, med)
    cp = np.r_[np.nan, c[:-1]]; ap = np.r_[np.nan, atr[:-1]]
    comp = _nn(bv, cp, ap, c, v) & (np.nan_to_num(bv) > 0)
    with np.errstate(invalid="ignore"):
        f = comp & (v >= VS_VOL * bv) & (np.abs(c - cp) <= VS_HOLD * ap)
    return f, comp

def quietloud(o, h, l, c, v, tf):
    q, n = Q[tf], L[tf]; rng = h - l
    bv = trailing(v, n, q + 1, med); br = trailing(rng, n, q + 1, med)
    qv = trailing(v, q, 1, med); qr = trailing(rng, q, 1, med); qh = trailing(h, q, 1, mx)
    comp = _nn(bv, br, qv, qr, qh, o, c, v, rng) & (np.nan_to_num(bv) > 0) & (np.nan_to_num(br) > 0)
    with np.errstate(invalid="ignore"):
        quiet = (qv <= QL_QV * bv) & (qr <= QL_QR * br)
        loud = (v >= QL_LV * bv) & (rng >= QL_LR * br) & (c > o) & (c > qh)
    return comp & quiet & loud, comp

def diverge(o, h, l, c, v, tf):
    """sell volume = total candle volume of the new-low bar (LABELLED CANDLE PROXY). j* = lowest low in t-L..t-1, latest on ties."""
    n = L[tf]; T = len(l)
    bv = trailing(v, n, 1, med); lmin = trailing(l, n, 1, mn); vj = np.full(T, np.nan)
    if T > n:
        w = swv(l, n)[:-1]; ok = ~np.isnan(w).any(axis=1)          # w[i] = l[i..i+n-1] -> applies to bar t = i+n
        jrel = n - 1 - np.argmin(np.where(np.isnan(w), np.inf, w)[:, ::-1], axis=1)
        t = np.arange(n, T); j = t - n + jrel; vv = v[j]; vv[~ok] = np.nan; vj[t] = vv
    comp = _nn(bv, lmin, vj, l, v, c) & (np.nan_to_num(bv) > 0)
    with np.errstate(invalid="ignore"):
        f = comp & (l < lmin) & (v <= DV_V * bv) & (v < vj)
    return f, comp

def taker(tks, c, tf):
    """tks aligned to bars (NaN = invalid / missing sample). z vs the L prior values."""
    n = L[tf]; mu = trailing(tks, n, 1, mean); sd = trailing(tks, n, 1, sd1)
    comp = _nn(mu, sd, tks, c) & (np.nan_to_num(sd) > 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        z = (tks - mu) / sd
        f = comp & (z >= TK_Z) & (tks > 0)
    return f, comp, z

def decluster(idx, gap):
    out, last = [], -10**9
    for i in idx:
        if i - last >= gap: out.append(i); last = i
    return np.array(out, dtype=int)

def tks_1d_from_samples(B, buy, sell, valid, day_open):
    """TKS_day for each day open: 6 samples with B in {d+4h..d+24h}, all valid; else NaN."""
    s = {int(b): (bu, se, va) for b, bu, se, va in zip(B, buy, sell, valid)}; out = np.full(len(day_open), np.nan)
    for k, d in enumerate(np.asarray(day_open, np.int64)):
        xs = [s.get(int(d) + 14400 * j) for j in range(1, 7)]
        if any(x is None or not x[2] for x in xs): continue
        tb = sum(x[0] for x in xs); ts_ = sum(x[1] for x in xs)
        if tb + ts_ > 0: out[k] = (tb - ts_) / (tb + ts_)
    return out
