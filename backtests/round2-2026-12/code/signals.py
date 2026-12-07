"""Round 2 signal generation per the frozen specs (variants/*.md). SIGNALS ONLY: nothing here reads or computes a return, P&L or outcome."""
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.signal.windows import hann
PHI = 1.6180339887
WIN = {"4h": (128, 12), "1d": (128, 10), "1w": (64, 4)}      # (W closes, H bars), variant file W
PULSE_L = {"4h": 42, "1d": 30}; VOL_MULT = 3.0; RNG_MULT = 2.0; PULSE_GAP = {"4h": 6, "1d": 3}
FIB_N = 3.0; FIB_R = 0.618; FIB_STOP_R = 0.806

def decluster(idx, gap):
    out, last = [], -10**9
    for i in idx:
        if i - last >= gap: out.append(i); last = i
    return np.array(out, dtype=int)

def phi_flags(c, tf, tol=0.03, target=PHI):
    """Return (flag_positions after declustering, long_mask for those) for close array c (NaN = missing bar). Spec: variant file W."""
    W, H = WIN[tf]; N = W - 1; K = (N - 1) // 2
    lr = np.full(len(c), np.nan); lr[1:] = np.log(c[1:] / c[:-1])
    if len(c) < W: return np.array([], int), np.array([], bool)
    win = sliding_window_view(lr, N)                    # window i covers returns i..i+N-1, ends at bar t = i+N-1
    ok = ~np.isnan(win).any(axis=1)
    w = hann(N, sym=False); k = np.arange(1, K + 1)
    X = np.fft.rfft(np.nan_to_num(win) * w, axis=1)[:, 1:K + 1]; P = np.abs(X) ** 2
    q75 = np.percentile(P, 75, axis=1)
    left = np.concatenate([np.full((P.shape[0], 1), -np.inf), P[:, :-1]], axis=1)
    right = np.concatenate([P[:, 1:], np.full((P.shape[0], 1), -np.inf)], axis=1)
    peak = (P > left) & (P > right) & (P >= q75[:, None])
    npk = peak.sum(axis=1); Pm = np.where(peak, P, -np.inf)
    order = np.argsort(-Pm, axis=1)[:, :2]
    k1 = k[order[:, 0]]; k2 = k[order[:, 1]]
    ratio = np.maximum(k1, k2) / np.minimum(k1, k2)
    flag = ok & (npk >= 2) & (np.abs(ratio - target) / target <= tol)
    kstar = k[np.argmax(P, axis=1)]; theta = np.angle(X[np.arange(len(X)), kstar - 1])
    j = np.arange(N, N + H)[None, :]
    S = np.cos(2 * np.pi * kstar[:, None] * j / N + theta[:, None]).sum(axis=1)
    pos = np.flatnonzero(flag) + N - 1                  # bar index t
    pos = decluster(pos, H)
    return pos, S[pos - (N - 1)] > 0

def pulse(o, h, l, c, v, tf):
    """BURST and PULSE-BUY masks (aligned to bars). Spec: variant file P."""
    L = PULSE_L[tf]; rng = h - l
    out_b = np.zeros(len(c), bool)
    if len(c) <= L: return out_b, out_b.copy()
    vw = sliding_window_view(v, L)[:-1]; rw = sliding_window_view(rng, L)[:-1]    # window i = bars i..i+L-1, applies to bar i+L
    okw = ~(np.isnan(vw).any(axis=1) | np.isnan(rw).any(axis=1))
    mv = np.median(np.nan_to_num(vw), axis=1); mr = np.median(np.nan_to_num(rw), axis=1)
    t = np.arange(L, len(c))
    with np.errstate(invalid="ignore", divide="ignore"):
        burst = okw & (mv > 0) & (mr > 0) & (v[t] / mv >= VOL_MULT) & (rng[t] / mr >= RNG_MULT)
    out_b[t] = burst & ~np.isnan(c[t])
    buy = out_b & (c > o)
    return out_b, buy

def zigzag_up_setups(h, l, atr, N=FIB_N):
    """ATR zigzag state machine (variant file F). Input arrays must be gap-free from the first valid bar (asserted by caller).
    Returns list of (conf_pos, a_pos, a_val, b_pos, b_val) for each confirmed swing HIGH B that follows a confirmed swing LOW A."""
    T = len(h); state = 0; runH = runL = np.nan; iH = iL = -1; lastLow = None; out = []
    for t in range(T):
        if np.isnan(h[t]) or np.isnan(l[t]): continue
        if t == 0 or np.isnan(atr[t - 1]):                       # ATR not available yet: only track extremes
            if np.isnan(runH) or h[t] > runH: runH, iH = h[t], t
            if np.isnan(runL) or l[t] < runL: runL, iL = l[t], t
            continue
        thr = N * atr[t - 1]                                        # ATR through bar t-1 only
        if state == 0:
            hi_ok = h[t] - runL >= thr; lo_ok = runH - l[t] >= thr
            if hi_ok and not lo_ok: state = 1; lastLow = (iL, runL); runH, iH = h[t], t
            elif lo_ok and not hi_ok: state = -1; runL, iL = l[t], t
            else:
                if h[t] > runH: runH, iH = h[t], t
                if l[t] < runL: runL, iL = l[t], t
        elif state == 1:
            if h[t] > runH: runH, iH = h[t], t                    # new extreme: no confirmation on this bar
            elif runH - l[t] >= thr:
                if lastLow is not None: out.append((t, lastLow[0], lastLow[1], iH, runH))
                state = -1; runL, iL = l[t], t
        else:
            if l[t] < runL: runL, iL = l[t], t
            elif h[t] - runL >= thr:
                lastLow = (iL, runL); state = 1; runH, iH = h[t], t
    return out
