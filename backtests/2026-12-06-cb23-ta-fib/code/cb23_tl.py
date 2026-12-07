"""CB-23 A1 trendline rules (PREREG-TL). Lines in y = log(price) or price. Pivots from cb23_ind.pivots, known at pivot index + k."""
import numpy as np
from numba import njit
from cb23_ind import pivots

@njit
def lines_2pt(y, piv, k, falling):
    """Line through the two most recent confirmed pivots (falling: later lower; rising: later higher).
    Per bar: j1, j2 (pivot indices) or -1; the last touch is j2."""
    n = len(y); J1 = np.full(n, -1); J2 = np.full(n, -1)
    a = -1; b = -1
    for t in range(n):
        p = t - k
        if p >= 0 and piv[p]:
            a = b; b = p
        if a >= 0:
            ok = (y[b] < y[a]) if falling else (y[b] > y[a])
            if ok: J1[t] = a; J2[t] = b
    return J1, J2

@njit
def lines_3t(y, piv, k, yc, atr, pa, tol, logs, falling, lookback=200, min_gap=3, span=15, maxviol=0.2):
    """3-touch line chosen at each pivot confirmation and held until the next one. Candidates: pairs of confirmed pivots
    j1 < j2 within lookback bars, falling (or rising); touches = confirmed pivots p >= j1 with |y[p]-line(p)| <= tol*atr_y,
    merged when within min_gap bars of the previous touch; need >= 3 touches; last touch - j1 >= span; at most maxviol of
    closes in [j1, last touch] beyond the line by more than tol*atr_y; no close beyond line + tol*atr_y from last touch + 1
    to t - 1. Choice: latest last touch, then more touches, then earliest j1. atr_y = atr / pa[j2] when logs (pa = price)."""
    n = len(y); J1 = np.full(n, -1); J2 = np.full(n, -1); LT = np.full(n, -1)
    P = np.zeros(n, np.int64); np_ = 0
    c1 = -1; c2 = -1; clt = -1
    sgn = 1.0 if falling else -1.0      # beyond = above for resistance (falling), below for support (rising)
    for t in range(n):
        p = t - k
        if p >= 0 and piv[p]:
            P[np_] = p; np_ += 1
            best_lt = -1; best_nt = 0; b1 = -1; b2 = -1
            for ia in range(np_):
                j1 = P[ia]
                if j1 < t - lookback: continue
                for ib in range(ia + 1, np_):
                    j2 = P[ib]
                    if falling and not (y[j2] < y[j1]): continue
                    if (not falling) and not (y[j2] > y[j1]): continue
                    sl = (y[j2] - y[j1]) / (j2 - j1)
                    ay = 1.0 / pa[j2] if logs else 1.0
                    nt = 0; last = -1000000
                    for ic in range(ia, np_):
                        q = P[ic]
                        if np.isnan(atr[q]): continue
                        if abs(y[q] - (y[j1] + sl * (q - j1))) <= tol * atr[q] * ay:
                            if q - last >= min_gap: nt += 1
                            last = q
                    if nt < 3 or last - j1 < span: continue
                    nv = 0
                    for q in range(j1, last + 1):
                        if np.isnan(atr[q]): continue
                        if sgn * (yc[q] - (y[j1] + sl * (q - j1))) > tol * atr[q] * ay: nv += 1
                    if nv > maxviol * (last - j1 + 1): continue
                    bad = False
                    for q in range(last + 1, t):
                        if np.isnan(atr[q]): continue
                        if sgn * (yc[q] - (y[j1] + sl * (q - j1))) > tol * atr[q] * ay: bad = True; break
                    if bad: continue
                    if (last > best_lt) or (last == best_lt and nt > best_nt):
                        best_lt = last; best_nt = nt; b1 = j1; b2 = j2
            c1 = b1; c2 = b2; clt = best_lt
        J1[t] = c1; J2[t] = c2; LT[t] = clt if c1 >= 0 else -1
    return J1, J2, LT

@njit
def break_signal(y, yc, atr, pa, J1, J2, LT, m, confirm, tolz, logs):
    """Upward break of a falling line. State resets when the line (j1, j2) changes. Closes after the last touch:
    close <= line + tolz*a: nothing (a pending confirmation fails -> line dead); close > line + max(m, tolz)*a: break close
    (confirm in a row -> signal, line used); in between -> line dead. At birth, any earlier close after the last touch above
    line + tolz*a -> dead."""
    n = len(yc); sig = np.zeros(n, np.bool_); anc = np.full(n, np.nan)
    cj1 = -2; cj2 = -2; dead = True; cnt = 0
    for t in range(n):
        j1 = J1[t]; j2 = J2[t]
        if j1 < 0 or np.isnan(atr[t]):
            cj1 = j1; cj2 = j2; dead = True; cnt = 0; continue
        sl = (y[j2] - y[j1]) / (j2 - j1); ay = 1.0 / pa[j2] if logs else 1.0
        if j1 != cj1 or j2 != cj2:
            cj1 = j1; cj2 = j2; dead = False; cnt = 0
            lt = LT[t] if LT[t] >= 0 else j2
            for q in range(lt + 1, t):
                if np.isnan(atr[q]): continue
                if yc[q] > y[j1] + sl * (q - j1) + tolz * atr[q] * ay: dead = True; break
        if dead: continue
        L = y[j1] + sl * (t - j1); a = atr[t] * ay
        if yc[t] <= L + tolz * a:
            if cnt > 0: dead = True
            continue
        if yc[t] > L + max(m, tolz) * a:
            cnt += 1
            if cnt >= confirm:
                sig[t] = True; anc[t] = j1; dead = True
        else:
            dead = True
    return sig, anc

@njit
def bounce_signal(y, yl, yc, o, c, atr, pa, J1, J2, tol, logs):
    """Bounce off a rising 3-touch support line: low within tol*a of the line (or below it), close above the line and above
    the open. Line dead after a close below the line by more than 0.5*a. Returns sig and the line value (y units) at t."""
    n = len(yc); sig = np.zeros(n, np.bool_); Lv = np.full(n, np.nan)
    cj1 = -2; cj2 = -2; dead = True
    for t in range(n):
        j1 = J1[t]; j2 = J2[t]
        if j1 < 0 or np.isnan(atr[t]):
            cj1 = j1; cj2 = j2; dead = True; continue
        sl = (y[j2] - y[j1]) / (j2 - j1); ay = 1.0 / pa[j2] if logs else 1.0
        if j1 != cj1 or j2 != cj2:
            cj1 = j1; cj2 = j2; dead = False
        if dead: continue
        L = y[j1] + sl * (t - j1); a = atr[t] * ay
        if yc[t] < L - 0.5 * a:
            dead = True; continue
        if yl[t] <= L + tol * a and yc[t] > L and c[t] > o[t]:
            sig[t] = True; Lv[t] = L
    return sig, Lv

@njit
def last_pivot_price(price, piv, k):
    n = len(price); out = np.full(n, np.nan); cur = np.nan
    for t in range(n):
        p = t - k
        if p >= 0 and piv[p]: cur = price[p]
        out[t] = cur
    return out

@njit
def low_line_exit(y, yc, piv, k):
    """Exit flag: close below the line through the last two confirmed pivot lows (any slope)."""
    n = len(yc); out = np.zeros(n, np.bool_); a = -1; b = -1
    for t in range(n):
        p = t - k
        if p >= 0 and piv[p]: a = b; b = p
        if a >= 0:
            L = y[a] + (y[b] - y[a]) / (b - a) * (t - a)
            out[t] = yc[t] < L
    return out
