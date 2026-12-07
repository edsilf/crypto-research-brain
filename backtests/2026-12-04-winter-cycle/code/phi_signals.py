"""PHI-DESIGNS signal generation (PREREG.md sections 4-7). SIGNALS ONLY: nothing here reads or computes a return, P&L or outcome.
Every feature at native bar t uses bars with index <= t only; a swing pivot is usable only from its confirmation bar's close.
Designs: PHI-TIME (time projections from a swing), PHI-SWING (phi ratio of consecutive legs, size and time), PHI-CONF (round-2 W phi-coherence +
0.618 / 1.618 Fib price levels), PHI-NEST (dominant cycles nested by phi powers across 4h, 1d, 1w with agreeing sine forecasts).
Every generator takes the ratio base q (q = PHI for the real rule; a non-phi q for the placebo) and, for PHI-CONF, the retracement r (0.618 real)."""
import phi_common as P
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv
from scipy.signal.windows import hann
C, E, S, V, R4 = P.C, P.E, P.S, P.V, P.R4

ZZ_N = 3.0            # ATR zigzag multiple (round-2 file F, def1 family, not tuned)
SEG_WARM = 40         # bars of warm-up per contiguous segment before a pivot counts (round-2 Amendment 4 sec 6.1)
TOL_RATIO = 0.03      # relative tolerance for ratio matches (round-2 file W)
TOL_TIME = 0.10       # relative tolerance for leg-duration ratios (integer bars) in PHI-SWING (PREREG 5)
TIME_TOL_MIN = 1.0    # PHI-TIME window half-width floor, bars (PREREG 4)
WARM = {"TIME": 40, "SWING": 40, "CONF": 128, "NEST": 128}
HBARS = {"4h": 12, "1d": 10, "1w": 4}                      # round-2 W forecast horizons; also the PHI-CONF lookback and PHI-NEST decluster gap

# ---------------- spectral features (round-2 W math, plus the dominant bin k*) ----------------
def spectral(c, tf):
    """ratio[t] (two strongest peaks k_high/k_low, NaN if invalid or < 2 peaks), up[t] (sine forecast > 0), kstar[t] (argmax bin, 0 if invalid), valid[t].
    Identical arithmetic to round-2 variants.phi_features (parity-tested), with k* returned."""
    W, H = S.WIN[tf]; N = W - 1; K = (N - 1) // 2; T = len(c)
    ratio = np.full(T, np.nan); up = np.zeros(T, bool); kst = np.zeros(T, int); valid = np.zeros(T, bool)
    if T < W: return ratio, up, kst, valid
    lr = np.full(T, np.nan); lr[1:] = np.log(c[1:] / c[:-1])
    win = swv(lr, N); ok = ~np.isnan(win).any(axis=1)
    w = hann(N, sym=False); k = np.arange(1, K + 1)
    X = np.fft.rfft(np.nan_to_num(win) * w, axis=1)[:, 1:K + 1]; Pw = np.abs(X) ** 2
    q75 = np.percentile(Pw, 75, axis=1)
    left = np.concatenate([np.full((Pw.shape[0], 1), -np.inf), Pw[:, :-1]], axis=1); right = np.concatenate([Pw[:, 1:], np.full((Pw.shape[0], 1), -np.inf)], axis=1)
    peak = (Pw > left) & (Pw > right) & (Pw >= q75[:, None]); npk = peak.sum(axis=1)
    order = np.argsort(-np.where(peak, Pw, -np.inf), axis=1)[:, :2]
    k1 = k[order[:, 0]]; k2 = k[order[:, 1]]; r = np.maximum(k1, k2) / np.minimum(k1, k2)
    r = np.where(ok & (npk >= 2), r, np.nan)
    ks = k[np.argmax(Pw, axis=1)]; theta = np.angle(X[np.arange(len(X)), ks - 1]); j = np.arange(N, N + H)[None, :]
    Ssum = np.cos(2 * np.pi * ks[:, None] * j / N + theta[:, None]).sum(axis=1)
    ratio[N - 1:] = r; up[N - 1:] = (Ssum > 0) & ok; kst[N - 1:] = np.where(ok, ks, 0); valid[N - 1:] = ok
    return ratio, up, kst, valid

# ---------------- ATR zigzag pivots (round-2 file F state machine, per contiguous segment) ----------------
def zigzag_pivots(h, l, atr, N=ZZ_N):
    """All confirmed pivots on a gap-free segment: list of (kind 'L'|'H', pivot_pos, value, conf_pos). Same state machine as round-2 signals.zigzag_up_setups
    (which records only up-legs); parity: up_setups(zigzag_pivots(...)) == zigzag_up_setups(...)."""
    T = len(h); state = 0; runH = runL = np.nan; iH = iL = -1; out = []
    for t in range(T):
        if np.isnan(h[t]) or np.isnan(l[t]): continue
        if t == 0 or np.isnan(atr[t - 1]):
            if np.isnan(runH) or h[t] > runH: runH, iH = h[t], t
            if np.isnan(runL) or l[t] < runL: runL, iL = l[t], t
            continue
        thr = N * atr[t - 1]
        if state == 0:
            hi_ok = h[t] - runL >= thr; lo_ok = runH - l[t] >= thr
            if hi_ok and not lo_ok: out.append(("L", iL, runL, t)); state = 1; runH, iH = h[t], t
            elif lo_ok and not hi_ok: out.append(("H", iH, runH, t)); state = -1; runL, iL = l[t], t
            else:
                if h[t] > runH: runH, iH = h[t], t
                if l[t] < runL: runL, iL = l[t], t
        elif state == 1:
            if h[t] > runH: runH, iH = h[t], t
            elif runH - l[t] >= thr: out.append(("H", iH, runH, t)); state = -1; runL, iL = l[t], t
        else:
            if l[t] < runL: runL, iL = l[t], t
            elif h[t] - runL >= thr: out.append(("L", iL, runL, t)); state = 1; runH, iH = h[t], t
    return out

def up_setups(piv):
    """(conf_H, iA, A, iB, B) for each confirmed high B preceded by a confirmed low A: the locked zigzag_up_setups output format."""
    out = []; last = None
    for kd, i, v, cf in piv:
        if kd == "L": last = (i, v)
        elif last is not None: out.append((cf, last[0], last[1], i, v))
    return out

def coin_swings(mkt, coin, tf, warm):
    """per contiguous segment of native bars: pivots with segment offsets applied. Returns (df, elig, atr, segs) with segs = list of (s0, s1, seg_elig, pivots)."""
    cache = mkt.__dict__.setdefault("_phicache", {}); key = ("ZZ", coin, tf, warm)
    if key in cache: return cache[key]
    df = mkt.native(coin, tf); h, l, c = df.h.values, df.l.values, df.c.values
    atr = C.atr_wilder(h, l, c, 14); elig = C.eligible_from(df, warm, tf); segs = []
    for s0, s1 in R4.segments(~np.isnan(c)):
        if s1 - s0 < SEG_WARM: continue
        se = max(elig, s0 + SEG_WARM - 1)
        piv = [(kd, i + s0, v, cf + s0) for kd, i, v, cf in zigzag_pivots(h[s0:s1], l[s0:s1], atr[s0:s1])]
        segs.append((int(s0), int(s1), int(se), piv))
    cache[key] = (df, elig, atr, segs); return cache[key]

def _sig(coin, tf, df, atr, p, tag):
    return E.Sig(coin, 1, int(df.index[p] + C.BAR[tf]), "market", atr=float(atr[p]), hold_s=C.MAXHOLD[tf] * C.BAR[tf], cooldown_s=C.COOLDOWN[tf] * C.BAR[tf], tag=tag)

# ---------------- PHI-TIME ----------------
def time_signal_pos(df, atr, segs, elig, q):
    mults = (1.0 / q, 1.0, q, q * q); l, c = df.l.values, df.c.values; out = []
    for s0, s1, se, piv in segs:
        for j, (kd, iB, vB, cB) in enumerate(piv):
            if kd != "H" or j == 0 or piv[j - 1][0] != "L": continue
            iA = piv[j - 1][1]
            if iA < se: continue
            D = iB - iA
            if D < 1: continue
            end = piv[j + 1][3] if j + 1 < len(piv) else s1           # setup ends when the next pivot (a low) is confirmed (exclusive)
            cen = [iB + f * D for f in mults]; tol = [max(TIME_TOL_MIN, TOL_RATIO * f * D) for f in mults]
            hi_t = int(np.floor(max(x + d for x, d in zip(cen, tol))))
            run_low = np.inf
            for t in range(iB + 1, min(end, hi_t + 1, s1)):
                run_low = min(run_low, l[t])
                if t < cB or t < max(elig, se): continue
                if not any(abs(t - x) <= d for x, d in zip(cen, tol)): continue
                lo2 = l[t] if t - 1 <= iB else min(l[t], l[t - 1])
                if lo2 <= run_low and c[t] > c[t - 1] and not np.isnan(atr[t]):
                    out.append(t); break                               # one entry per leg
    return sorted(set(out))

def time_signals(mkt, tf, q=P.PHI, coins=None, tag=None):
    out = []
    for coin in (coins or mkt.coins):
        df, elig, atr, segs = coin_swings(mkt, coin, tf, WARM["TIME"])
        for p in time_signal_pos(df, atr, segs, elig, q): out.append(_sig(coin, tf, df, atr, p, tag or f"PHI-TIME-{tf}"))
    return out

# ---------------- PHI-SWING ----------------
def swing_match(size, tim, q, need=("size", "time")):
    tg = (1.0 / q, q)
    ms = any(abs(size - g) / g <= TOL_RATIO for g in tg); mt = any(abs(tim - g) / g <= TOL_TIME for g in tg)
    return (ms or "size" not in need) and (mt or "time" not in need)

def swing_signal_pos(df, atr, segs, elig, q, need=("size", "time")):
    out = []
    for s0, s1, se, piv in segs:
        for j in range(2, len(piv)):
            (ka, iA, vA, _), (kb, iB, vB, _), (kc, iC, vC, cC) = piv[j - 2], piv[j - 1], piv[j]
            if (ka, kb, kc) != ("L", "H", "L") or iA < se or cC < elig: continue
            if vB - vA <= 0 or iB - iA < 1 or np.isnan(atr[cC]): continue
            size = (vB - vC) / (vB - vA); tim = (iC - iB) / (iB - iA)
            if swing_match(size, tim, q, need): out.append(cC)
    return sorted(set(out))

def swing_signals(mkt, tf, q=P.PHI, coins=None, need=("size", "time"), tag=None):
    out = []
    for coin in (coins or mkt.coins):
        df, elig, atr, segs = coin_swings(mkt, coin, tf, WARM["SWING"])
        for p in swing_signal_pos(df, atr, segs, elig, q, need): out.append(_sig(coin, tf, df, atr, p, tag or f"PHI-SWING-{tf}"))
    return out

# ---------------- PHI-CONF ----------------
def coin_spectral(mkt, coin, tf):
    cache = mkt.__dict__.setdefault("_phicache", {}); key = ("SP", coin, tf)
    if key not in cache: cache[key] = spectral(mkt.native(coin, tf).c.values, tf)
    return cache[key]

def phi_active(ratio, q, Hb):
    """bool[t]: ratio within TOL_RATIO of q at any bar t-Hb+1..t (undeclustered W condition; NaN never matches)."""
    with np.errstate(invalid="ignore"): m = np.abs(ratio - q) / q <= TOL_RATIO
    m = np.nan_to_num(m.astype(float)); cs = np.concatenate([[0.0], np.cumsum(m)])
    idx = np.arange(len(m)); lo = np.maximum(idx - Hb + 1, 0)
    return (cs[idx + 1] - cs[lo]) > 0

def conf_signal_pos(df, atr, segs, elig, ratio, q, r, tf, use_phi=True):
    l, c = df.l.values, df.c.values; act = phi_active(ratio, q, HBARS[tf]) if use_phi else np.ones(len(c), bool); out = []
    for s0, s1, se, piv in segs:
        legs = [(cf, iA, A, iB, B) for cf, iA, A, iB, B in up_setups(piv) if iA >= se and B > A]
        for k, (cB, iA, A, iB, B) in enumerate(legs):
            D = max(iB - iA, 1); leg = B - A
            last_t = min(cB + max(3, 3 * D), s1 - 1)
            if k + 1 < len(legs): last_t = min(last_t, legs[k + 1][0] - 1)
            pre_min = l[iB + 1:cB + 1].min() if cB >= iB + 1 else np.inf
            for lv in (B - r * leg, B - (1.0 + r) * leg):
                if lv <= 0 or pre_min <= lv: continue                  # level already crossed before confirmation (round-2 file F rule)
                for t in range(cB + 1, last_t + 1):
                    if l[t] <= lv:                                     # first touch decides this level
                        if c[t] > lv and t >= elig and act[t] and not np.isnan(atr[t]): out.append(t)
                        break
    return sorted(set(out))

def conf_signals(mkt, tf, q=P.PHI, r=0.618, coins=None, use_phi=True, tag=None):
    out = []
    for coin in (coins or mkt.coins):
        df, elig, atr, segs = coin_swings(mkt, coin, tf, WARM["CONF"]); ratio = coin_spectral(mkt, coin, tf)[0]
        for p in conf_signal_pos(df, atr, segs, elig, ratio, q, r, tf, use_phi): out.append(_sig(coin, tf, df, atr, p, tag or f"PHI-CONF-{tf}"))
    return out

# ---------------- PHI-NEST ----------------
NEST_TF = ("4h", "1d", "1w"); BAR_H = {"4h": 4, "1d": 24, "1w": 168}
def nest_features(mkt, coin):
    """Per 4h bar t: (up4, up1d, up1w, P4, P1d, P1w, valid) using for 1d / 1w the LATEST bar whose close <= the 4h bar's close (no lookahead)."""
    cache = mkt.__dict__.setdefault("_phicache", {}); key = ("NEST", coin)
    if key in cache: return cache[key]
    d4 = mkt.native(coin, "4h"); T4 = d4.index.values + C.BAR["4h"]; out = {}
    for tf in NEST_TF:
        df = mkt.native(coin, tf); _, up, ks, ok = coin_spectral(mkt, coin, tf); N = S.WIN[tf][0] - 1
        per = np.where(ks > 0, N / np.maximum(ks, 1) * BAR_H[tf], np.nan)
        if tf == "4h": out[tf] = (up, per, ok); continue
        close = df.index.values + C.BAR[tf]
        j = np.searchsorted(close, T4, side="right") - 1                 # latest bar with close <= T4
        okj = j >= 0; jj = np.where(okj, j, 0)
        out[tf] = (up[jj] & okj, np.where(okj, per[jj], np.nan), ok[jj] & okj)
    cache[key] = (d4, out); return cache[key]

def is_qpow(x, q, nmax=40):
    """True where x is within TOL_RATIO of q**n for some integer n >= 1."""
    x = np.asarray(x, float); res = np.zeros(len(x), bool)
    for n in range(1, nmax + 1):
        g = q ** n
        with np.errstate(invalid="ignore"): res |= np.abs(x - g) / g <= TOL_RATIO
    return res

def nest_signal_pos(mkt, coin, q, require_nest=True):
    d4, f = nest_features(mkt, coin); (u4, p4, v4), (ud, pd_, vd), (uw, pw, vw) = f["4h"], f["1d"], f["1w"]
    elig = C.eligible_from(d4, WARM["NEST"], "4h"); atr = coin_atr(mkt, coin, "4h")
    ok = v4 & vd & vw & u4 & ud & uw
    if require_nest:
        with np.errstate(invalid="ignore", divide="ignore"): ok &= is_qpow(pd_ / p4, q) & is_qpow(pw / pd_, q)
    pos = np.flatnonzero(ok); pos = pos[(pos >= elig) & ~np.isnan(atr[pos])] if len(pos) else pos
    return S.decluster(pos, HBARS["4h"]), d4, atr

def coin_atr(mkt, coin, tf):
    cache = mkt.__dict__.setdefault("_phicache", {}); key = ("ATR", coin, tf)
    if key not in cache:
        df = mkt.native(coin, tf); cache[key] = C.atr_wilder(df.h.values, df.l.values, df.c.values, 14)
    return cache[key]

def nest_signals(mkt, tf="4h", q=P.PHI, coins=None, require_nest=True, tag=None):
    assert tf == "4h"; out = []
    for coin in (coins or mkt.coins):
        pos, d4, atr = nest_signal_pos(mkt, coin, q, require_nest)
        for p in pos: out.append(_sig(coin, "4h", d4, atr, p, tag or "PHI-NEST-4h"))
    return out

# ---------------- registry (PREREG sec 3: m = 7) ----------------
VARIANTS = ["PHI-TIME-4h", "PHI-TIME-1d", "PHI-SWING-4h-ST", "PHI-SWING-4h-S", "PHI-SWING-4h-T", "PHI-CONF-4h", "PHI-NEST-4h"]
NEED = {"ST": ("size", "time"), "S": ("size",), "T": ("time",)}
def parse(name):
    parts = name.split("-"); return parts[1], parts[2], (parts[3] if len(parts) > 3 else "")
def signals_for(mkt, name, q=P.PHI, r=0.618, coins=None):
    d, tf, sub = parse(name)
    if d == "TIME": return time_signals(mkt, tf, q, coins, tag=name)
    if d == "SWING": return swing_signals(mkt, tf, q, coins, need=NEED[sub], tag=name)
    if d == "CONF": return conf_signals(mkt, tf, q, r, coins, tag=name)
    if d == "NEST": return nest_signals(mkt, tf, q, coins, tag=name)
    raise ValueError(name)

def eligible_positions(mkt, coin, name, block):
    """native-bar positions where the variant could signal (warm-up done, ATR valid; NEST: all three spectral windows valid) inside the block (signal-bar close rule)."""
    d, tf, _ = parse(name); df = mkt.native(coin, tf); atr = coin_atr(mkt, coin, tf)
    elig = C.eligible_from(df, WARM[d], tf); pos = C.block_slice(df, elig, block); pos = pos[~np.isnan(atr[pos])]
    if d == "NEST":
        _, f = nest_features(mkt, coin); v = f["4h"][2] & f["1d"][2] & f["1w"][2]; pos = pos[v[pos]]
    return df, atr, pos
