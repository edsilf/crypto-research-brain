"""CB-23 fast grid evaluators for the synthetic controls (R3-E, R3b-E, R4-E): numba re-implementations of cb23_sets.ch_trades (break arm, 240 configs) and of the
random-entry grid, returning the K x N per-bar net matrix directly. Equality with the reference path (ch_trades + sim_market rows + rows_net) is checked in selftest_event.py."""
import sys, math
sys.dont_write_bytecode = True
import numpy as np
from numba import njit
import cb23_ind as I, cb23_sets as X, hx_event as E

def ch_break_cfgs():
    return [c for c in X.ch_grid() if c["arm"] == "break"]            # 240 configs, fixed order

_EXIT = {"mid": 0, "endpt": 1, "R3": 2}

@njit
def _grid_ch(o, h, l, c, atr, YC, MID, SD, AY, nkey, cfg_key, cfg_k, cfg_m, cfg_exit, cfg_stop, i0, cs):
    n = len(c); K = len(cfg_k); NK = np.zeros((K, n)); S = np.full(n, np.nan); T = np.full(n, np.nan)
    for q in range(K):
        kk = cfg_key[q]; yc = YC[kk]; mid = MID[kk]; sd = SD[kk]; ay = AY[kk]
        sig = np.zeros(n, np.bool_); x = np.zeros(n, np.bool_); sdv = np.zeros(n)
        for t in range(1, n):
            up_p = mid[t - 1] + cfg_k[q] * sd[t - 1]
            if yc[t] > up_p + cfg_m[q] * ay[t]: sig[t] = True
            ex = cfg_exit[q]
            if ex == 0:
                if yc[t] < mid[t]: x[t] = True
            elif ex == 1:
                if yc[t] < up_p and yc[t] < mid[t - 1]: x[t] = True
        if cfg_stop[q] == 1:
            for t in range(n): sdv[t] = 2.0 * atr[t]
        rm = 3.0 if cfg_exit[q] == 2 else 0.0
        rows = I.sim_market(o, h, l, c, sig, S, T, rm, 0, x, i0, 0.0, 0.0, sdv)
        NK[q] = E.event_bar_net(rows, c, n, cs)
    return NK

_KEYS = [(N, sc) for N in (20, 50, 100) for sc in ("arith", "log")]

def ch_break_net(d, cs, i0=0):
    """K x N per-bar net for the 240 CH-REG break configs, identical rows to cb23_sets.ch_trades."""
    o = np.ascontiguousarray(d["o"], float); h = np.ascontiguousarray(d["h"], float); l = np.ascontiguousarray(d["l"], float); c = np.ascontiguousarray(d["c"], float)
    n = len(c); atr = I.atr_wilder(h, l, c, 14); YC = np.zeros((6, n)); MID = np.zeros((6, n)); SDv = np.zeros((6, n)); AY = np.zeros((6, n))
    for i, (N, sc) in enumerate(_KEYS):
        yc, mid, sd = X.ch_bands(d, N, sc); YC[i] = yc; MID[i] = mid; SDv[i] = sd; AY[i] = atr / c if sc == "log" else atr
    cf = ch_break_cfgs()
    key = np.array([_KEYS.index((q["N"], q["scale"])) for q in cf]); k = np.array([q["k"] for q in cf], float); m = np.array([q["m"] for q in cf], float)
    ex = np.array([_EXIT[q["exit"]] for q in cf]); st = np.array([1 if q["stop"] == "2atr" else 0 for q in cf])
    return _grid_ch(o, h, l, c, atr, YC, MID, SDv, AY, 0, key, k, m, ex, st, int(i0), float(cs))

def ch_break_names(): return [str(sorted(q.items())) for q in ch_break_cfgs()]

# ---------------------------------------------------------------- random-entry grid (R3-E): 25 configs
RAND_PROBS = (0.005, 0.01, 0.02, 0.03, 0.05); RAND_SEEDS = 5

@njit
def _grid_rand(o, h, l, c, atr, SIG, i0, cs):
    n = len(c); K = SIG.shape[0]; NK = np.zeros((K, n)); S = np.full(n, np.nan); T = np.full(n, np.nan); x = np.zeros(n, np.bool_); sdv = 2.0 * atr
    for q in range(K):
        rows = I.sim_market(o, h, l, c, SIG[q], S, T, 3.0, 20, x, i0, 0.0, 0.0, sdv)
        NK[q] = E.event_bar_net(rows, c, n, cs)
    return NK

def make_random_sigs(n, trial_seed):
    """25 entry-signal vectors: entry probability {0.5,1,2,3,5}% x 5 seeds (seeded by trial and config; independent of prices)"""
    out = np.zeros((len(RAND_PROBS) * RAND_SEEDS, n), bool); q = 0
    for pi, p in enumerate(RAND_PROBS):
        for s in range(RAND_SEEDS):
            out[q] = np.random.default_rng([int(trial_seed), 7, pi, s]).random(n) < p; q += 1
    return out

def random_net_fn(sigs):
    def fn(d, cs):
        n = len(d["c"]); o = np.ascontiguousarray(d["o"], float); h = np.ascontiguousarray(d["h"], float); l = np.ascontiguousarray(d["l"], float); c = np.ascontiguousarray(d["c"], float)
        atr = I.atr_wilder(h, l, c, 14); return _grid_rand(o, h, l, c, atr, np.ascontiguousarray(sigs[:, :n]), 0, float(cs))
    return fn

def random_names(): return [f"rand p={p} seed={s}" for p in RAND_PROBS for s in range(RAND_SEEDS)]
