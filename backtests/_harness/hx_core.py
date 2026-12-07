"""HX core: causal rule generators, bar-level engine, per-trade extraction, cost rule. Pure numpy + numba. No data access.

Timing convention (no lookahead): a signal is computed from bars <= t (closes known at the close of bar t). The position implied by it is
held over bar t+1 and filled at the OPEN of bar t+1.  `hold[k]` = position held over interval k, k = 0..N-1, from price point P[k] to P[k+1],
where P[k] = open[k] for k < N and P[N] = close[N-1] (the last bar is marked at its close).  hold[k] depends only on closes with index <= k-1.
Net bar return = hold[k] * (P[k+1]/P[k] - 1) - c_side * |hold[k] - hold[k-1]|   (c_side = RT/2; proportional cost on the notional traded at the fill).
"""
import math
import numpy as np
from numba import njit

BARS_PER_YEAR = 365.0
FEE_TAKER_SIDE = 0.0080      # Kraken Pro entry-tier taker, COST-RULE-2026-12-03-2326
RT_FLOOR = 0.0070            # 0.70% round-trip floor


def rt_cost(meas_rt_bps=None):
    """Team pass/fail round trip (COST-RULE-2026-12-03-2326): max(2 x 0.80% taker + measured spread/slippage, 0.70%).
    meas_rt_bps None -> fee-only lower bound (0.016)."""
    return max(2 * FEE_TAKER_SIDE + (meas_rt_bps or 0.0) / 1e4, RT_FLOOR)


def c_side(rt, mult=1.0):
    return mult * rt / 2.0


# ----------------------------------------------------------------- price points
def price_points(o, c):
    """P[0..N] (N+1 points): open[0..N-1] then close[N-1]"""
    o = np.asarray(o, float); c = np.asarray(c, float)
    return np.concatenate([o, c[-1:]])


def bar_returns(o, c):
    P = price_points(o, c)
    return P[1:] / P[:-1] - 1.0


# ----------------------------------------------------------------- indicators / rules (all causal; return hold[] of length N)
@njit(cache=False)
def _ema(x, span):
    a = 2.0 / (span + 1.0); out = np.empty(len(x)); out[0] = x[0]
    for i in range(1, len(x)):
        out[i] = a * x[i] + (1.0 - a) * out[i - 1]
    return out


@njit(cache=False)
def hold_ema_cross(c, fast, slow, ls):
    """EMA(fast) vs EMA(slow) of closes. Signal at close t: long if ema_f>ema_s, short (ls) or flat if ema_f<ema_s, flat on equality or inside the slow warm-up
    (first `slow` closes). hold[t+1] = signal[t]."""
    n = len(c); ef = _ema(c, fast); es = _ema(c, slow); hold = np.zeros(n)
    for t in range(slow - 1, n - 1):
        if ef[t] > es[t]: hold[t + 1] = 1.0
        elif ef[t] < es[t]: hold[t + 1] = -1.0 if ls else 0.0
    return hold


@njit(cache=False)
def hold_donchian(c, n_lb, ls):
    """Close-based Donchian stop-and-reverse. Long when close[t] > max(close[t-n..t-1]); short (ls) / flat when close[t] < min(close[t-n..t-1]);
    otherwise keep the prior state. Needs n_lb prior closes. hold[t+1] = state[t]."""
    n = len(c); hold = np.zeros(n); state = 0.0
    for t in range(n_lb, n - 1):
        hi = c[t - n_lb]; lo = c[t - n_lb]
        for j in range(t - n_lb + 1, t):
            if c[j] > hi: hi = c[j]
            if c[j] < lo: lo = c[j]
        if c[t] > hi: state = 1.0
        elif c[t] < lo: state = -1.0 if ls else 0.0
        hold[t + 1] = state
    return hold


@njit(cache=False)
def hold_tsmom(c, lookback, vol_w, target_ann, cap, band, ls):
    """Time-series momentum with volatility targeting (Moskowitz, Ooi, Pedersen 2012 form). Signal sign(c[t]/c[t-lookback]-1);
    size = min(cap, target_ann / (stdev of the last vol_w daily log returns * sqrt(365))); target position p = sign * size (flat if sign<0 and not ls).
    Rebalance only if the sign changes or |p - current| >= band (notional); otherwise keep the current position. hold[t+1] = position[t]."""
    n = len(c); hold = np.zeros(n); cur = 0.0
    lr = np.zeros(n)
    for i in range(1, n): lr[i] = math.log(c[i] / c[i - 1])
    start = max(lookback, vol_w + 1)
    for t in range(start, n - 1):
        m = c[t] / c[t - lookback] - 1.0
        s = 1.0 if m > 0 else (-1.0 if m < 0 else 0.0)
        if s < 0 and not ls: s = 0.0
        mu = 0.0
        for j in range(t - vol_w + 1, t + 1): mu += lr[j]
        mu /= vol_w; var = 0.0
        for j in range(t - vol_w + 1, t + 1): var += (lr[j] - mu) ** 2
        var /= (vol_w - 1)
        sig = math.sqrt(var) * math.sqrt(365.0)
        size = cap if sig <= 0 else min(cap, target_ann / sig)
        p = s * size
        if (s == 0.0) or (cur == 0.0) or ((cur > 0) != (p > 0)) or abs(p - cur) >= band: cur = p
        hold[t + 1] = cur
    return hold


# ----------------------------------------------------------------- engine
@njit(cache=False)
def bar_net(hold, R, cs):
    """per-bar net returns; cs = cost per unit notional traded (RT/2 x multiplier). Position before the first bar = flat."""
    n = len(hold); out = np.empty(n); prev = 0.0
    for k in range(n):
        out[k] = hold[k] * R[k] - cs * abs(hold[k] - prev); prev = hold[k]
    return out


def bar_gross(hold, R):
    return np.asarray(hold) * np.asarray(R)


@njit(cache=False)
def _trades(hold, R, cs, a, b):
    """trade extraction over bars [a,b). A trade = a maximal run with the same sign (non-zero); flips close one and open the next at the same fill.
    cost split: exit leg cs*|old| goes to the closing trade, entry leg cs*|new| to the opening trade, a same-sign resize goes to the open trade.
    Trades still open at b are closed at b (flag open=1: right-censored, counted by the caller). Returns arrays entry_k, exit_k, side, gross, net, open."""
    maxn = (b - a) // 1 + 2
    ek = np.empty(maxn, np.int64); xk = np.empty(maxn, np.int64); sd = np.empty(maxn); g = np.empty(maxn); nt = np.empty(maxn); op = np.empty(maxn, np.int64)
    m = 0; prev = 0.0; active = False; eq_g = 1.0; eq_n = 1.0; e0 = 0; side = 0.0
    for k in range(a, b):
        h = hold[k]
        sgn = 1.0 if h > 0 else (-1.0 if h < 0 else 0.0)
        psg = 1.0 if prev > 0 else (-1.0 if prev < 0 else 0.0)
        if active and sgn != psg:      # close the open trade at this fill: exit cost on the old notional
            eq_n *= (1.0 - cs * abs(prev))
            ek[m] = e0; xk[m] = k; sd[m] = side; g[m] = eq_g - 1.0; nt[m] = eq_n - 1.0; op[m] = 0; m += 1
            active = False
        if sgn != 0.0 and not active and sgn != psg:   # open a trade
            active = True; eq_g = 1.0; eq_n = 1.0 - cs * abs(h); e0 = k; side = sgn
        elif active and sgn == psg and h != prev:       # same-sign resize inside the trade
            eq_n *= (1.0 - cs * abs(h - prev))
        if active:
            eq_g *= (1.0 + h * R[k]); eq_n *= (1.0 + h * R[k])
        prev = h
    if active:
        ek[m] = e0; xk[m] = b; sd[m] = side; g[m] = eq_g - 1.0; nt[m] = eq_n - 1.0; op[m] = 1; m += 1
    return ek[:m], xk[:m], sd[:m], g[:m], nt[:m], op[:m]


def trades(hold, R, cs, a=0, b=None):
    b = len(hold) if b is None else b
    ek, xk, sd, g, nt, op = _trades(np.asarray(hold, float), np.asarray(R, float), float(cs), int(a), int(b))
    return dict(entry=ek, exit=xk, side=sd, gross=g, net=nt, open=op)


# ----------------------------------------------------------------- summary statistics (per-bar series or trades)
def sharpe_ann(x):
    x = np.asarray(x, float)
    if len(x) < 3: return None
    sd = x.std(ddof=1)
    return float(x.mean() / sd * math.sqrt(BARS_PER_YEAR)) if sd > 0 else None


def profit_factor(x):
    x = np.asarray(x, float); up = x[x > 0].sum(); dn = -x[x < 0].sum()
    if dn == 0: return float("inf") if up > 0 else float("nan")
    return float(up / dn)


def max_drawdown(x):
    e = np.cumprod(1.0 + np.asarray(x, float)); pk = np.maximum.accumulate(np.concatenate([[1.0], e]))[1:]
    return float(((e - pk) / pk).min()) if len(e) else float("nan")


def total_return(x):
    return float(np.prod(1.0 + np.asarray(x, float)) - 1.0)


def tstat(x):
    x = np.asarray(x, float); n = len(x)
    if n < 3: return None
    sd = x.std(ddof=1)
    return float(x.mean() / (sd / math.sqrt(n))) if sd > 0 else None
