"""CB-23 indicators and the event simulator (causal; numba). Every value at index t uses bars <= t only.
Simulator conventions (PREREG-CB23-COMMON section 5): signal on the close of bar t, market fill at the open of t+1;
stop and target checked inside each bar at their level (an open beyond the level fills at the open); stop before target
when both are touched in one bar; signal exits and time exits fill at the next open; one position per coin."""
import numpy as np
from numba import njit

@njit
def atr_wilder(h, l, c, n=14):
    m = len(c); out = np.full(m, np.nan); tr = np.empty(m)
    tr[0] = h[0] - l[0]
    for i in range(1, m):
        tr[i] = max(h[i] - l[i], abs(h[i] - c[i-1]), abs(l[i] - c[i-1]))
    if m < n: return out
    s = 0.0
    for i in range(n): s += tr[i]
    out[n-1] = s / n
    for i in range(n, m): out[i] = (out[i-1] * (n - 1) + tr[i]) / n
    return out

@njit
def rsi_wilder(c, n=14):
    m = len(c); out = np.full(m, np.nan)
    if m <= n: return out
    g = 0.0; d = 0.0
    for i in range(1, n+1):
        x = c[i] - c[i-1]
        if x > 0: g += x
        else: d -= x
    g /= n; d /= n
    out[n] = 100.0 if d == 0 else 100.0 - 100.0 / (1.0 + g / d)
    for i in range(n+1, m):
        x = c[i] - c[i-1]
        gu = x if x > 0 else 0.0; dd = -x if x < 0 else 0.0
        g = (g * (n-1) + gu) / n; d = (d * (n-1) + dd) / n
        out[i] = 100.0 if d == 0 else 100.0 - 100.0 / (1.0 + g / d)
    return out

def sma(x, n):
    out = np.full(len(x), np.nan); cs = np.cumsum(np.insert(x, 0, 0.0))
    out[n-1:] = (cs[n:] - cs[:-n]) / n; return out

def ema(x, n):
    out = np.full(len(x), np.nan); a = 2.0 / (n + 1)
    if len(x) < n: return out
    out[n-1] = np.mean(x[:n])
    for i in range(n, len(x)): out[i] = a * x[i] + (1 - a) * out[i-1]
    return out

@njit
def pivots(x, k, high):
    """1 where bar i is a fractal pivot (high: strictly above the k later bars, >= the k earlier bars; ties -> earlier wins).
    Known only at the close of bar i+k."""
    m = len(x); out = np.zeros(m, np.bool_)
    for i in range(k, m - k):
        ok = True
        for j in range(i - k, i + k + 1):
            if j == i: continue
            if high:
                if (j < i and x[j] > x[i]) or (j > i and x[j] >= x[i]): ok = False; break
            else:
                if (j < i and x[j] < x[i]) or (j > i and x[j] <= x[i]): ok = False; break
        out[i] = ok
    return out

@njit
def zigzag_atr(h, l, atr, N):
    """VARIANT-F state machine (round 2, sha bec22fc4): ATR zigzag, threshold N x ATR_{t-1}. Returns arrays
    piv_hi_idx_at_conf / piv_lo_idx_at_conf: at confirmation bar t, the index of the confirmed swing (else -1)."""
    m = len(h); ch = np.full(m, -1); cl = np.full(m, -1)
    state = 0; rh = h[0]; rhi = 0; rl = l[0]; rli = 0
    for t in range(1, m):
        a = atr[t-1]
        if np.isnan(a):
            if h[t] > rh: rh = h[t]; rhi = t
            if l[t] < rl: rl = l[t]; rli = t
            continue
        if state == 0:
            up = h[t] - rl >= N * a; dn = rh - l[t] >= N * a
            if up and not dn:
                cl[t] = rli; state = 1; rh = h[t]; rhi = t
            elif dn and not up:
                ch[t] = rhi; state = -1; rl = l[t]; rli = t
            else:
                if h[t] > rh: rh = h[t]; rhi = t
                if l[t] < rl: rl = l[t]; rli = t
        elif state == 1:
            if h[t] > rh: rh = h[t]; rhi = t
            elif rh - l[t] >= N * a:
                ch[t] = rhi; state = -1; rl = l[t]; rli = t
        else:
            if l[t] < rl: rl = l[t]; rli = t
            elif h[t] - rl >= N * a:
                cl[t] = rli; state = 1; rh = h[t]; rhi = t
    return ch, cl

@njit
def sim_market(o, h, l, c, sig, S, T, rmult, tcap, xsig, i0, rr_lo, rr_hi, SD):
    """Market-entry event simulator. sig[t]: enter at o[t+1]. S[t]: stop price (nan none). T[t]: target price (nan none);
    rmult > 0 sets target = entry + rmult*(entry - stop) at the fill. tcap > 0: exit at the open after tcap bars held.
    xsig[t]: exit at o[t+1]. Only signals with t+1 >= i0 are taken. rr_lo > 0: skip if (T-entry)/(entry-S) not in [rr_lo, rr_hi].
    SD[t] > 0: stop = entry - SD[t] (distance set at the signal close, e.g. 2 x ATR14), overriding S. A fill at or below the stop is skipped. Returns rows (sig_bar, entry_bar, exit_bar, entry_px, exit_px, reason, intrabar);
    reason 1 stop, 2 target, 3 time, 4 signal exit, 9 censored (no exit before the data end; exit_bar -1)."""
    n = len(o); out = np.zeros((n, 7)); k = 0; i = max(i0 - 1, 0)
    while i < n - 1:
        if not sig[i]:
            i += 1; continue
        e = i + 1; ep = o[e]; s = S[i]
        if SD[i] > 0: s = ep - SD[i]
        if (not np.isnan(s)) and ep <= s:
            i += 1; continue
        if rmult > 0:
            tg = ep + rmult * (ep - s)
        else:
            tg = T[i]
        if rr_lo > 0:
            if np.isnan(tg) or np.isnan(s): i += 1; continue
            rr = (tg - ep) / (ep - s)
            if rr < rr_lo or rr > rr_hi: i += 1; continue
        j = e; xb = -1; xp = np.nan; rs = 9; ib = 0
        while j < n:
            if not np.isnan(s):
                if j > e and o[j] <= s: xb = j; xp = o[j]; rs = 1; ib = 0; break
                if l[j] <= s: xb = j; xp = s; rs = 1; ib = 1; break
            if not np.isnan(tg):
                if j > e and o[j] >= tg: xb = j; xp = o[j]; rs = 2; ib = 0; break
                if h[j] >= tg: xb = j; xp = tg; rs = 2; ib = 1; break
            if tcap > 0 and j - e + 1 >= tcap:
                if j + 1 < n: xb = j + 1; xp = o[j+1]; rs = 3
                break
            if xsig[j]:
                if j + 1 < n: xb = j + 1; xp = o[j+1]; rs = 4
                break
            j += 1
        out[k, 0] = i; out[k, 1] = e; out[k, 2] = xb; out[k, 3] = ep; out[k, 4] = xp; out[k, 5] = rs; out[k, 6] = ib; k += 1
        if xb < 0: break
        i = xb if ib == 1 else xb   # intrabar exit on bar j: a signal on close j may enter; open exit at j+1: next signal from close j+1
    return out[:k]
