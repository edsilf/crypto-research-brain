"""Round 2 signal generation for the engine (W, F, P, S1) + veto flags. Frozen specs: variants/*.md, Amendments 1-2. Uses common_v2 and signals.py.
No outcome statistic is computed here; signals depend only on closed past bars."""
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv
from scipy.signal.windows import hann
import common_v2 as C, signals as S
from engine import Sig, Market, LIMIT_STOP_EXTRA

WARM = {"W": {"4h": 128, "1d": 128, "1w": 64}, "F": {"4h": 40, "1d": 40, "1w": 40}, "P": {"4h": 43, "1d": 31}}
PHI = S.PHI

def _common(mkt, coin, tf, kind):
    df = mkt.native(coin, tf); elig = C.eligible_from(df, WARM[kind][tf], tf)
    atr = C.atr_wilder(df.h.values, df.l.values, df.c.values, 14)
    return df, elig, atr

# ---------------- W ----------------
def phi_features(c, tf):
    """Per-bar spectral features (computed once; flags for any target ratio come from `phi_flags_from`). ratio[t] = k_high/k_low of the two strongest peaks (nan if < 2 peaks or window invalid); up[t] = sine forecast sum > 0. Same math as signals.phi_flags."""
    W, H = S.WIN[tf]; N = W - 1; K = (N - 1) // 2
    T = len(c); ratio = np.full(T, np.nan); up = np.zeros(T, bool)
    if T < W: return ratio, up
    lr = np.full(T, np.nan); lr[1:] = np.log(c[1:] / c[:-1])
    win = swv(lr, N); ok = ~np.isnan(win).any(axis=1)
    w = hann(N, sym=False); k = np.arange(1, K + 1)
    X = np.fft.rfft(np.nan_to_num(win) * w, axis=1)[:, 1:K + 1]; P = np.abs(X) ** 2
    q75 = np.percentile(P, 75, axis=1)
    left = np.concatenate([np.full((P.shape[0], 1), -np.inf), P[:, :-1]], axis=1); right = np.concatenate([P[:, 1:], np.full((P.shape[0], 1), -np.inf)], axis=1)
    peak = (P > left) & (P > right) & (P >= q75[:, None]); npk = peak.sum(axis=1)
    order = np.argsort(-np.where(peak, P, -np.inf), axis=1)[:, :2]
    k1 = k[order[:, 0]]; k2 = k[order[:, 1]]; r = np.maximum(k1, k2) / np.minimum(k1, k2)
    r = np.where(ok & (npk >= 2), r, np.nan)
    kstar = k[np.argmax(P, axis=1)]; theta = np.angle(X[np.arange(len(X)), kstar - 1]); j = np.arange(N, N + H)[None, :]
    Ssum = np.cos(2 * np.pi * kstar[:, None] * j / N + theta[:, None]).sum(axis=1)
    ratio[N - 1:] = r; up[N - 1:] = Ssum > 0
    return ratio, up

def phi_flags_from(ratio, up, tf, rho=PHI, tol=0.03):
    """declustered flag positions that are LONG (sine forecast up) for target ratio rho."""
    W, H = S.WIN[tf]
    with np.errstate(invalid="ignore"): f = np.flatnonzero(np.abs(ratio - rho) / rho <= tol)
    pos = S.decluster(f, H)
    return pos[up[pos]]

def w_features(mkt, tf):
    cache = mkt.__dict__.setdefault("_vcache", {}); key = ("W", tf)
    if key not in cache:
        d = {}
        for coin in mkt.coins:
            df, elig, atr = _common(mkt, coin, tf, "W"); ratio, up = phi_features(df.c.values, tf)
            d[coin] = (df, elig, atr, ratio, up)
        cache[key] = d
    return cache[key]

def w_signals(mkt, tf, rho=PHI, coins=None):
    out = []; feats = w_features(mkt, tf)
    for coin in (coins or mkt.coins):
        df, elig, atr, ratio, up = feats[coin]
        for p in phi_flags_from(ratio, up, tf, rho):
            if p < elig or np.isnan(atr[p]): continue
            out.append(Sig(coin, 1, int(df.index[p] + C.BAR[tf]), "market", atr=float(atr[p]), hold_s=C.MAXHOLD[tf] * C.BAR[tf], cooldown_s=C.COOLDOWN[tf] * C.BAR[tf], tag=f"W-{tf}"))
    return out

# ---------------- P ----------------
def p_features(mkt, tf):
    cache = mkt.__dict__.setdefault("_vcache", {}); key = ("P", tf)
    if key not in cache:
        d = {}
        for coin in mkt.coins:
            df, elig, atr = _common(mkt, coin, tf, "P")
            b, buy = S.pulse(df.o.values, df.h.values, df.l.values, df.c.values, df.v.values, tf)
            pos = S.decluster(np.flatnonzero(buy), S.PULSE_GAP[tf])
            d[coin] = (df, elig, atr, b, pos)
        cache[key] = d
    return cache[key]

def p_signals(mkt, tf, coins=None):
    out = []
    for coin, (df, elig, atr, b, pos) in p_features(mkt, tf).items():
        if coins and coin not in coins: continue
        for p in pos:
            if p < elig or np.isnan(atr[p]): continue
            out.append(Sig(coin, 1, int(df.index[p] + C.BAR[tf]), "market", atr=float(atr[p]), hold_s=C.MAXHOLD[tf] * C.BAR[tf], cooldown_s=C.COOLDOWN[tf] * C.BAR[tf], tag=f"P-{tf}"))
    return out

# ---------------- F ----------------
def f_setups(mkt, tf):
    """per coin: list of dict(conf, ia, ib, A, B, D, minlow) for confirmed up legs (before the level-crossed check, which depends on r)."""
    cache = mkt.__dict__.setdefault("_vcache", {}); key = ("F", tf)
    if key not in cache:
        d = {}
        for coin in mkt.coins:
            df = mkt.native(coin, tf); h, l, c = df.h.values, df.l.values, df.c.values
            atr = C.atr_wilder(h, l, c, 14); elig = C.eligible_from(df, WARM["F"][tf], tf)
            legs = []
            for conf, ia, A, ib, B in S.zigzag_up_setups(h, l, atr):
                if ia < elig or B <= A: continue
                ml = l[ib + 1:conf + 1].min() if conf >= ib + 1 else np.inf
                legs.append(dict(conf=conf, ia=ia, ib=ib, A=A, B=B, D=max(ib - ia, 1), minlow=ml))
            d[coin] = (df, elig, legs)
        cache[key] = d
    return cache[key]

def f_signals(mkt, tf, r_fn=None, coins=None, r_default=S.FIB_R):
    """limit orders for every eligible leg. r_fn(coin, leg_index) -> retracement r (placebo); default 0.618. Stop = B - (r + 0.188) x leg; target B."""
    out = []
    for coin, (df, elig, legs) in f_setups(mkt, tf).items():
        if coins and coin not in coins: continue
        for i, g in enumerate(legs):
            r = r_default if r_fn is None else r_fn(coin, i)
            leg = g["B"] - g["A"]; L = g["B"] - r * leg; Sx = g["B"] - (r + LIMIT_STOP_EXTRA) * leg
            if g["minlow"] <= L: continue                      # level already crossed before confirmation
            close_t = int(df.index[g["conf"]] + C.BAR[tf]); D = g["D"]
            out.append(Sig(coin, 1, close_t, "limit", L=L, S=Sx, T=g["B"], exp_t=close_t + max(3, 3 * D) * C.BAR[tf],
                           hold_s=min(3 * D, C.MAXHOLD[tf]) * C.BAR[tf], cooldown_s=C.COOLDOWN[tf] * C.BAR[tf], tag=f"F-{tf}", order=(g["conf"], i)))
    return out

# ---------------- S1 (registered trend_momentum v1; mirror of lookback.py s1_signals) ----------------
TM = dict(atr=14, donchian=48, ema=100, window=300)
def _lin_weights():
    n, k = TM["window"], 2 / (TM["ema"] + 1)
    w = np.zeros(n); w[:TM["ema"]] = 1 / TM["ema"]
    for j in range(TM["ema"], n): w *= (1 - k); w[j] += k
    a = TM["atr"]; m = n - 1; wa = np.zeros(m); wa[:a] = 1 / a
    for j in range(a, m): wa *= (a - 1) / a; wa[j] += 1 / a
    return w, wa

def s1_entry_list(mkt, coins=None):
    """dict coin -> {fill_time: (side_str, atr)} exactly as lookback.s1_signals defines it (signal bar i, key = ts[i] + 3600). Signals only."""
    w, wa = _lin_weights(); N = TM["window"]; out = {}
    for coin in (coins or mkt.coins):
        a_ = mkt.a[coin]; ts = a_["ts"]; h, l, c = a_["h"], a_["l"], a_["c"]; n = len(ts)
        if n < N + 1: out[coin] = {}; continue
        tr = np.maximum(h[1:] - l[1:], np.maximum(np.abs(h[1:] - c[:-1]), np.abs(l[1:] - c[:-1])))
        i = np.arange(N - 1, n - 1)
        contig = (ts[i] - ts[i - N + 1]) == (N - 1) * 3600
        E = swv(c, N) @ w                                    # row r covers bars r..r+N-1 -> bar i=r+N-1
        A = swv(tr, N - 1) @ wa                              # tr[r : r+N-1] ends at tr index r+N-2 = bar i-1+... (tr[k] belongs to bar k+1), matches tr[i-N+1:i]
        hmax = np.full(n, np.nan); lmin = np.full(n, np.nan)
        D = TM["donchian"]; hmax[D:] = swv(h, D)[:-1].max(axis=1); lmin[D:] = swv(l, D)[:-1].min(axis=1)
        e = E[:len(i)]; a = A[:len(i)]
        long_ = (c[i] > hmax[i]) & (c[i] > e); short_ = (c[i] < lmin[i]) & (c[i] < e)
        sel = contig & (long_ | short_) & (a > 0)
        d = {}
        for k in np.flatnonzero(sel):
            d[int(ts[i[k]]) + 3600] = ("long" if long_[k] else "short", float(a[k]))
        out[coin] = d
    return out

def s1_signals(mkt, coins=None, elig_from=None):
    """S1 Sig list: market at due time, stop 2 ATR, target 3 ATR, time stop 48 h, no cooldown, one position per coin (engine). Both sides."""
    sigs = []
    for coin, d in s1_entry_list(mkt, coins).items():
        for t, (side, a) in d.items():
            if elig_from is not None and t < elig_from: continue
            sigs.append(Sig(coin, 1 if side == "long" else -1, t, "market", atr=a, hold_s=48 * 3600, cooldown_s=0, tag="S1"))
    return sigs

# ---------------- veto ----------------
def burst4h(mkt):
    cache = mkt.__dict__.setdefault("_vcache", {}); key = "burst"
    if key not in cache:
        d = {}
        for coin in mkt.coins:
            df = mkt.native(coin, "4h"); b, _ = S.pulse(df.o.values, df.h.values, df.l.values, df.c.values, df.v.values, "4h"); d[coin] = (df.index.values, b)
        cache[key] = d
    return cache[key]

def vetoed(mkt, coin, T, shift_bars=0):
    """S1 decision at 1h-bar close T (= fill time). VETO if any of the 3 most recent CLOSED 4h bars (close <= T) is a BURST (either colour). shift_bars shifts the flag series (control)."""
    ts, b = burst4h(mkt)[coin]
    p = int(np.searchsorted(ts, T - C.BAR["4h"], side="right")) - 1 - shift_bars
    if p < 0: return False
    return bool(b[max(p - 2, 0):p + 1].any())
