"""PREREG sections 4-5: regime measures, raw label, 3-bar hysteresis. Uses bars <= i only (rolling windows ending at i)."""
import numpy as np
UNKNOWN, CALM, RANGING, NERVOUS, FREEFALL = 0, 1, 2, 3, 4
NAMES = {0: "UNKNOWN", 1: "CALM", 2: "RANGING", 3: "NERVOUS", 4: "FREE FALL"}

def _contig_ok(ts, n):
    """ok[i] = bars i-n+1..i exist and are contiguous hours"""
    good = np.r_[False, np.diff(ts) == 3600]          # good[i]: bar i follows bar i-1 by one hour
    c = np.cumsum(~good)                               # count of breaks
    ok = np.zeros(len(ts), bool)
    if n <= 1: ok[:] = True; return ok
    idx = np.arange(len(ts)); j = idx - n + 1
    ok[j >= 0] = (c[idx[j >= 0]] - c[j[j >= 0]]) == 0
    return ok

def wilder_atr(h, l, c, n=14, ts=None):
    """Wilder ATR; restarts on every contiguous segment of hourly bars (no ATR across a gap)"""
    N = len(c); atr = np.full(N, np.nan)
    cuts = [0] + ([] if ts is None else list(np.where(np.diff(ts) != 3600)[0] + 1)) + [N]
    for a, b in zip(cuts[:-1], cuts[1:]):
        hh, ll, cc = h[a:b], l[a:b], c[a:b]
        tr = np.full(b - a, np.nan)
        tr[1:] = np.maximum(hh[1:] - ll[1:], np.maximum(np.abs(hh[1:] - cc[:-1]), np.abs(ll[1:] - cc[:-1])))
        if b - a > n:
            x = np.full(b - a, np.nan); x[n] = np.mean(tr[1:n + 1])
            for i in range(n + 1, b - a): x[i] = (x[i - 1] * (n - 1) + tr[i]) / n
            atr[a:b] = x
    return atr

def _roll(x, n, fn):
    out = np.full(len(x), np.nan)
    if len(x) >= n:
        w = np.lib.stride_tricks.sliding_window_view(x, n); out[n - 1:] = fn(w, axis=1)
    return out

def features(ts, o, h, l, c, P):
    n = len(c); lc = np.log(c)
    atr = wilder_atr(h, l, c, P["N_ATR"], ts); A = atr / c
    # trend slope T
    N = P["N_SLOPE"]; T = np.full(n, np.nan)
    if n >= N:
        x = np.arange(N, dtype=float); xc = x - x.mean(); sxx = (xc ** 2).sum()
        w = np.lib.stride_tricks.sliding_window_view(lc, N)
        b = (w @ xc) / sxx
        r = np.diff(lc); rw = np.lib.stride_tricks.sliding_window_view(r, N - 1)   # returns i-N+2..i for window ending i
        s = rw.std(axis=1, ddof=1)
        with np.errstate(divide="ignore", invalid="ignore"): T[N - 1:] = np.where(s > 0, b * np.sqrt(N) / s, np.nan)
    # ATR percentile
    M = P["N_PCT"]; Pc = np.full(n, np.nan)
    if n >= M:
        for a in range(M - 1, n, 4096):
            bnd = min(n, a + 4096); idx = np.arange(a, bnd)
            W = np.lib.stride_tricks.sliding_window_view(A, M)[idx - M + 1]      # A_{i-M+1..i}
            cur = W[:, -1:]; prev = W[:, :-1]
            with np.errstate(invalid="ignore"): cnt = (prev < cur).sum(axis=1)
            bad = np.isnan(W).any(axis=1)
            Pc[idx] = np.where(bad, np.nan, cnt / (M - 1))
    rho = np.full(n, np.nan); k = P["N_RISE"]
    with np.errstate(divide="ignore", invalid="ignore"): rho[k:] = np.where(A[:-k] > 0, A[k:] / A[:-k], np.nan)   # zero ATR -> undefined -> NaN (UNKNOWN)
    DD = c / _roll(h, P["N_DD"], np.max) - 1
    B = P["N_BAND"]; HH = _roll(h, B, np.max); LL = _roll(l, B, np.min)
    with np.errstate(divide="ignore", invalid="ignore"): BW = np.where(atr > 0, (HH - LL) / atr, np.nan)
    for arr, win in ((T, N), (Pc, M + P["N_ATR"]), (rho, k + P["N_ATR"] + 1), (DD, P["N_DD"]), (BW, max(B, P["N_ATR"] + 1))):
        arr[~_contig_ok(ts, win)] = np.nan
    return dict(atr=atr, A=A, T=T, P=Pc, rho=rho, DD=DD, BW=BW, HH=HH, LL=LL)

def raw_label(F, P):
    T, Pc, rho, DD, BW = F["T"], F["P"], F["rho"], F["DD"], F["BW"]
    n = len(T); lab = np.full(n, UNKNOWN, np.int8)
    nan = np.isnan(T) | np.isnan(Pc) | np.isnan(rho) | np.isnan(DD) | np.isnan(BW)
    with np.errstate(invalid="ignore"):
        ff = (Pc >= P["P_FF"]) & (DD <= P["DD_FF"])
        nv = rho >= P["RHO_NERV"]
        ca = (Pc <= P["P_LOW"]) & (np.abs(T) >= P["T_TREND"])
        ra = (Pc <= P["P_LOW"]) & (np.abs(T) <= P["T_FLAT"]) & (BW <= P["BW_MAX"])
    done = nan.copy()
    for mask, v in ((ff, FREEFALL), (nv, NERVOUS), (ca, CALM), (ra, RANGING)):
        m = mask & ~done; lab[m] = v; done |= mask
    return lab

def hysteresis(raw, k=3):
    out = np.empty(len(raw), np.int8); cur = UNKNOWN
    for i in range(len(raw)):
        if i >= k - 1 and all(raw[i - j] == raw[i] for j in range(k)): cur = raw[i]
        out[i] = cur
    return out

def regimes(ts, o, h, l, c, P):
    F = features(ts, o, h, l, c, P); raw = raw_label(F, P); conf = hysteresis(raw, P["HYST"])
    return F, raw, conf
