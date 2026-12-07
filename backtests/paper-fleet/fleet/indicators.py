import math

def ema(vals, n):
    if len(vals) < n:
        return [None] * len(vals)
    k = 2 / (n + 1); out = [None] * (n - 1)
    e = sum(vals[:n]) / n; out.append(e)
    for v in vals[n:]:
        e = v * k + e * (1 - k); out.append(e)
    return out

def atr(bars, n=14):
    """Wilder ATR of closed bars (ts,o,h,l,c,v); returns last value or None"""
    if len(bars) < n + 1:
        return None
    trs = []
    for i in range(1, len(bars)):
        h, l, pc = bars[i][2], bars[i][3], bars[i - 1][4]
        trs.append(max(h - l, abs(h - pc), abs(l - pc)))
    a = sum(trs[:n]) / n
    for t in trs[n:]:
        a = (a * (n - 1) + t) / n
    return a

def zigzag(h, l, X):
    """Causal zigzag copied from raw/research/batch-04-phi-test/phi_test.py (incl. its DEVIATION 2).
    returns pivots (idx_extreme, price, type +1 top / -1 bottom, confirm_idx)"""
    piv = []; n = len(h); trend = 0; hi = h[0]; hii = 0; lo = l[0]; loi = 0
    for t in range(1, n):
        if trend >= 0:
            if h[t] > hi: hi = h[t]; hii = t
            if l[t] <= hi * (1 - X) and hii < t:
                piv.append((hii, hi, +1, t)); trend = -1; lo = l[t]; loi = t; continue
        if trend <= 0:
            if l[t] < lo: lo = l[t]; loi = t
            if h[t] >= lo * (1 + X) and loi < t:
                piv.append((loi, lo, -1, t)); trend = 1; hi = h[t]; hii = t; continue
    out = []
    for p in piv:
        if out and out[-1][2] == p[2]:
            if (p[2] == 1 and p[1] > out[-1][1]) or (p[2] == -1 and p[1] < out[-1][1]): out[-1] = p
        else: out.append(p)
    return out

def mean_std(x):
    n = len(x)
    if n < 2:
        return None, None
    m = sum(x) / n
    v = sum((a - m) ** 2 for a in x) / (n - 1)
    return m, math.sqrt(v)

def ols_slope(xs, ys):
    n = len(xs)
    if n < 2: return None
    mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    if sxx == 0: return None
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
