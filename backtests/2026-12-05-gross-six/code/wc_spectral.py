"""WINTER-CYCLE spectral core (PREREG sec 4). SIGNAL SUPPORT ONLY: no return, P&L or outcome is read or computed here.
Rolling ("walking") FFT over windows that END at bar t and use bars t-W+1..t only (no centred window, no full-sample FFT).
Per window: y = log(close) (or log1p(volume)); OLS linear detrend over the window; periodic Hann taper for the power spectrum;
whitening by the Gaussian random-walk null mean g_W[k] (null_tables.json, synthetic only) and the window's own increment variance;
strong cycle = local peak of the whitened spectrum e_k at bin k >= 2 with e_k >= TAU; keep the top 3 strong peaks by tapered power;
rebuild = inverse DFT of the UNTAPERED detrended window restricted to the kept bins (Winter's filtered inverse FFT, overlaid in phase),
projected forward by its periodic extension n >= W."""
import json, math
from pathlib import Path
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv
from scipy.signal.windows import hann

TAU = math.log(100.0)        # STRONG-CYCLE THRESHOLD (frozen): e_k >= ln(100) = 4.605170185988092, the 99% point of the Exp(1) null of a whitened periodogram bin
KMIN = 2                     # bins k >= 2 only (period <= W/2); k = 1 (one cycle per window) is not a resolvable cycle
NKEEP = 3                    # Winter's first, second and third harmonics
TOL = 0.03                   # phi-ratio relative tolerance (round-2 W)
DOUBLINGS = (2.0, 4.0, 8.0)  # plain doublings never count as a phi pair
MOVE_MIN = math.log(1.03)    # FractalWave 2019 filter: projected move >= 3%
NULL_PATH = Path(__file__).resolve().parent / "null_tables.json"
_NULL = None
def null_g(W):
    global _NULL
    if _NULL is None: _NULL = json.loads(NULL_PATH.read_text())
    return np.asarray(_NULL["g"][str(W)], float)          # index 0 <-> k = 1

def _detrend_matrix(W):
    n = np.arange(W, dtype=float); A = np.vstack([np.ones(W), n]).T
    return np.eye(W) - A @ np.linalg.pinv(A)                # residual projector (symmetric)

def window_spectra(y, W, g=None, chunk=4000):
    """y: series (NaN = missing). Returns dict with, for every bar t (window t-W+1..t):
    valid[T], Pt[T,K] tapered power, e[T,K] whitened power, X[T,K] untapered DFT (k=1..K), K = (W-1)//2. Rows with t < W-1 or any NaN: valid False."""
    y = np.asarray(y, float); T = len(y); K = (W - 1) // 2
    out = dict(W=W, K=K, valid=np.zeros(T, bool), Pt=np.zeros((T, K)), e=np.zeros((T, K)), X=np.zeros((T, K), complex))
    if T < W: return out
    g = null_g(W) if g is None else g
    D = _detrend_matrix(W); w = hann(W, sym=False)
    for a in range(W - 1, T, chunk):
        b = min(T, a + chunk); Y = swv(y[a - W + 1:b], W)          # rows end at bars a..b-1
        ok = ~np.isnan(Y).any(axis=1); Yd = np.nan_to_num(Y) @ D
        inc = np.diff(np.nan_to_num(Y), axis=1); s2 = inc.var(axis=1, ddof=1)
        ok &= s2 > 0
        Ft = np.fft.rfft(Yd * w, axis=1)[:, 1:K + 1]; Pt = np.abs(Ft) ** 2
        Xu = np.fft.rfft(Yd, axis=1)[:, 1:K + 1]
        e = Pt / (np.where(s2 > 0, s2, np.nan)[:, None] * g[None, :K])
        out["valid"][a:b] = ok; out["Pt"][a:b] = np.where(ok[:, None], Pt, 0); out["e"][a:b] = np.where(ok[:, None], np.nan_to_num(e), 0); out["X"][a:b] = np.where(ok[:, None], Xu, 0)
    return out

def peaks(sp, strong=True):
    """kept[T, NKEEP]: bins (k, 1-based; 0 = none) of local peaks of e at k >= KMIN, strong (e >= TAU) if strong=True, sorted by tapered power desc."""
    e, Pt = sp["e"], sp["Pt"]; T, K = e.shape
    left = np.concatenate([np.full((T, 1), -np.inf), e[:, :-1]], axis=1); right = np.concatenate([e[:, 1:], np.full((T, 1), -np.inf)], axis=1)
    pk = (e > left) & (e > right); pk[:, :KMIN - 1] = False
    if strong: pk &= e >= TAU
    pk &= sp["valid"][:, None]
    score = np.where(pk, Pt, -np.inf); order = np.argsort(-score, axis=1, kind="stable")[:, :NKEEP]
    sel = np.take_along_axis(score, order, axis=1); kept = np.where(np.isfinite(sel), order + 1, 0)
    return kept

def amp_phase(sp, kept, delta=None):
    """amplitude A = 2|X_k|/W and phase theta = arg X_k (+ delta[k] for the random-phase surrogate) for the kept bins (0 where none)."""
    W = sp["W"]; T = len(kept); idx = np.clip(kept - 1, 0, None)
    X = np.take_along_axis(sp["X"], idx, axis=1); A = np.where(kept > 0, 2 * np.abs(X) / W, 0.0); th = np.angle(X)
    if delta is not None: th = th + np.where(kept > 0, delta[np.clip(kept, 0, len(delta) - 1)], 0.0)
    return A, th

def rebuilt(A, th, kept, W, n):
    """rebuilt wave value at window offsets n (array) for every bar: sum_k A cos(2 pi k n / W + theta). n = W-1 is bar t; n = W is one bar ahead."""
    n = np.asarray(n, float); k = kept.astype(float)
    return (A[:, :, None] * np.cos(2 * np.pi * k[:, :, None] * n[None, None, :] / W + th[:, :, None])).sum(axis=1)

def edge_slope(A, th, kept, W):
    r = rebuilt(A, th, kept, W, np.array([W - 1, W])); return r[:, 1] - r[:, 0]

def proj_rise(A, th, kept, W, hold):
    """max over n in [W, W-1+hold_t] of r(n) - r(W-1); hold per bar (int >= 1)."""
    H = int(max(1, np.max(hold))) if len(hold) else 1
    r = rebuilt(A, th, kept, W, np.arange(W - 1, W + H)); base = r[:, :1]; fut = r[:, 1:] - base
    mask = np.arange(1, H + 1)[None, :] <= np.asarray(hold)[:, None]
    return np.where(mask, fut, -np.inf).max(axis=1)

def ratio_match(x, q):
    with np.errstate(invalid="ignore", divide="ignore"):
        ok = np.abs(x - q) / q <= TOL
        for d in DOUBLINGS: ok &= ~(np.abs(x - d) / d <= TOL)
    return ok

def phi_pair(kept, q):
    """True where any pair of kept strong bins has frequency ratio k_hi/k_lo within TOL of q (plain doublings excluded)."""
    ok = np.zeros(len(kept), bool)
    for i in range(NKEEP):
        for j in range(i + 1, NKEEP):
            a, b = kept[:, i].astype(float), kept[:, j].astype(float); v = (a > 0) & (b > 0)
            r = np.where(v, np.maximum(a, b) / np.where(v, np.minimum(a, b), 1), np.nan); ok |= v & ratio_match(r, q)
    return ok

def swing_ratio(A, th, kept, W, rows):
    """Winter's 'golden ratio between amplitude peaks' on the rebuilt wave inside the window: the last three local extrema of r(n), n = 0..W-1,
    give swings h1, h2; returns max/min (NaN if fewer than 3 extrema). Computed only for the given rows (bars)."""
    out = np.full(len(kept), np.nan)
    if len(rows) == 0: return out
    r = rebuilt(A[rows], th[rows], kept[rows], W, np.arange(W)); d = np.diff(r, axis=1)
    ext = (d[:, :-1] * d[:, 1:]) < 0                                 # extremum at n = 1..W-2
    for ii, row in enumerate(rows):
        pos = np.flatnonzero(ext[ii]) + 1
        if len(pos) < 3: continue
        v = r[ii, pos[-3:]]; h1, h2 = abs(v[1] - v[0]), abs(v[2] - v[1])
        if min(h1, h2) > 0: out[row] = max(h1, h2) / min(h1, h2)
    return out

def hold_bars(kept0, W, frac):
    """exit after frac x dominant period P = W / k (bars), rounded half-up, at least 1 bar; 0 where no dominant cycle."""
    with np.errstate(divide="ignore", invalid="ignore"):
        h = np.floor(frac * W / np.where(kept0 > 0, kept0, 1) + 0.5).astype(int)
    return np.where(kept0 > 0, np.maximum(h, 1), 0)
