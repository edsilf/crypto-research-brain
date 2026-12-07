"""CB-23 event extension of the four-gate harness (PREREG-CB23-COMMON section 6, NOTE 3 C-o3). ADD-ONLY: lives in the study's code/ folder, imports the
harness v2 constants and statistics read-only (backtests/_harness is never edited). Pure functions on arrays; no data access.
 (a) event_bar_net / rows_net: per-bar net series from sim_market rows (marked at closes; entry bar from the fill price; exit bar to the exit price; cost cs per fill).
 (b) OHLCV bar permutation: gaps ln(o_t / c_{t-1}) permuted; the intra-bar tuple (ln h/o, ln l/o, ln c/o, volume) permuted as one unit; first bar fixed;
     make_perm / apply_perm let the SAME permutation index be applied to several aligned series (DOW).
 (c) four_gates_event: harness v2 constants (W 1,461, STEP 30, gate 1 net Sharpe in [0.5, 6.0] and PF >= 1.10, gate 2 whole grid re-run on every permutation,
     p < 0.01, gate 3 OOS net mean per bar > 0 and PF >= 1.05, gate 4 p < 0.05 when OOS < 730 bars else < 0.01). B2 and B4 are arguments (2,000 under NOTE 3).
Walk-forward simplification (disclosed): the chosen config's own per-bar net series is used inside each segment (costs at that config's own fills; no extra
switching cost), the same simplification as taking hold[t] of the chosen config in the v2 close-only engine minus its switching cost."""
import sys, math
sys.dont_write_bytecode = True
import numpy as np
from numba import njit
sys.path.insert(0, "<brain-root>/backtests/_harness")
import hx_core as H, hx_gates as G

STEP = G.STEP; W_DEFAULT = G.W_DEFAULT
G1_SH_LO, G1_SH_HI, G1_PF, G3_PF, P2, P4_SHORT, P4_LONG = G.G1_SH_LO, G.G1_SH_HI, G.G1_PF, G.G3_PF, G.P2, G.P4_SHORT, G.P4_LONG

# ------------------------------------------------------------------ (a) per-bar net from event rows
@njit(cache=False)
def event_bar_net(rows, c, n, cs):
    """rows: sim_market rows (sig_bar, entry_bar, exit_bar, entry_px, exit_px, reason, intrabar). Per-bar net returns (length n). Trade compounding equals
    (1-cs)^2 * exit/entry - 1 for complete trades; censored trades (exit_bar < 0) are marked to the last close with only the entry cost."""
    out = np.zeros(n)
    for r in range(rows.shape[0]):
        e = int(rows[r, 1]); xb = int(rows[r, 2]); ep = rows[r, 3]; xp = rows[r, 4]
        if e >= n: continue
        if xb < 0:                                   # censored: marked to the end
            for t in range(e, n):
                if t == e: out[t] = (c[t] / ep) * (1.0 - cs) - 1.0
                else: out[t] = c[t] / c[t - 1] - 1.0
            continue
        if xb >= n: xb = n - 1; xp = c[n - 1]
        if xb == e:
            out[e] = (xp / ep) * (1.0 - cs) * (1.0 - cs) - 1.0
            continue
        out[e] = (c[e] / ep) * (1.0 - cs) - 1.0
        for t in range(e + 1, xb):
            out[t] = c[t] / c[t - 1] - 1.0
        out[xb] = (xp / c[xb - 1]) * (1.0 - cs) - 1.0
    return out

def rows_net(rows, c, cs):
    rows = np.ascontiguousarray(np.asarray(rows, float).reshape(-1, 7))
    return event_bar_net(rows, np.ascontiguousarray(c, dtype=float), len(c), float(cs))

def trade_nets(rows, cs, a=0, b=None):
    """complete-trade net returns (1-cs)^2 * xp/ep - 1 and the fill (entry) bar index, for trades whose entry bar is in [a, b)"""
    rows = np.asarray(rows, float).reshape(-1, 7)
    if len(rows) == 0: return np.zeros(0), np.zeros(0, int)
    ok = rows[:, 2] >= 0
    if b is not None: ok &= rows[:, 1] < b
    ok &= rows[:, 1] >= a
    r = rows[ok]; return (1 - cs) ** 2 * r[:, 4] / r[:, 3] - 1.0, r[:, 1].astype(int)

# ------------------------------------------------------------------ bars helpers
_ARR = ("ts", "o", "h", "l", "c", "v", "ph")
def slice_bars(d, a, b):
    n = len(d["c"]); out = {}
    for k, v in d.items():
        out[k] = v[a:b] if (isinstance(v, np.ndarray) and len(v) == n) else v
    return out

# ------------------------------------------------------------------ (b) OHLCV permutation
def make_perm(n, start, rng):
    """index permutations for gaps (positions start..n-2, i.e. bars start+1..n-1) and for the intra-bar tuple (bars start+1..n-1). start = last fixed bar."""
    s = max(start, 0); pg = np.arange(n - 1); pi = np.arange(n)
    if n - 1 - s > 1:
        pg[s:] = s + rng.permutation(n - 1 - s)
        pi[s + 1:] = s + 1 + rng.permutation(n - 1 - s)
    return pg, pi

def apply_perm(d, pg, pi, start=0):
    """returns new bars with the same ts; bars <= start keep their real values (vectorised: log-close is a cumulative sum of permuted gap + close-in-bar terms)"""
    o = np.asarray(d["o"], float); h = np.asarray(d["h"], float); l = np.asarray(d["l"], float); c = np.asarray(d["c"], float); v = np.asarray(d["v"], float); n = len(c)
    s = max(start, 0); g = np.log(o[1:] / c[:-1]); a_h = np.log(h / o); a_l = np.log(l / o); a_c = np.log(c / o)
    o2 = o.copy(); h2 = h.copy(); l2 = l.copy(); c2 = c.copy(); v2 = v.copy()
    if n - 1 > s:
        ks = np.arange(s + 1, n); gg = g[pg[ks - 1]]; ac = a_c[pi[ks]]
        lc = np.log(c[s]) + np.cumsum(gg + ac); lo = np.concatenate([[np.log(c[s])], lc[:-1]]) + gg
        o2[ks] = np.exp(lo); c2[ks] = np.exp(lc); h2[ks] = np.exp(lo + a_h[pi[ks]]); l2[ks] = np.exp(lo + a_l[pi[ks]]); v2[ks] = v[pi[ks]]
    out = dict(d); out.update(o=o2, h=h2, l=l2, c=c2, v=v2); return out

def permute_ohlcv(d, rng, start=0):
    pg, pi = make_perm(len(d["c"]), start, rng); return apply_perm(d, pg, pi, start)

def block_resample_ohlcv(d, rng, block=20):
    """CH placebo: whole bars (gap and intra-bar tuple together) resampled in blocks of `block` bars with replacement; first bar fixed"""
    o = np.asarray(d["o"], float); n = len(o); c = np.asarray(d["c"], float)
    g = np.r_[0.0, np.log(o[1:] / c[:-1])]; a_h = np.log(d["h"] / o); a_l = np.log(d["l"] / o); a_c = np.log(c / o)
    idx = []
    while len(idx) < n:
        st = int(rng.integers(0, n - block + 1)); idx.extend(range(st, st + block))
    idx = np.array(idx[:n]); idx[0] = 0
    lc = np.log(o[0]) + np.cumsum(np.where(np.arange(n) == 0, 0.0, g[idx]) + a_c[idx]); lo = np.concatenate([[np.log(o[0])], lc[:-1]]) + np.where(np.arange(n) == 0, 0.0, g[idx])
    out = dict(d); out.update(o=np.exp(lo), h=np.exp(lo + a_h[idx]), l=np.exp(lo + a_l[idx]), c=np.exp(lc), v=np.asarray(d["v"], float)[idx]); return out

# ------------------------------------------------------------------ (c) grid evaluation and the four gates
def grid_net_event(grid_rows_fn, d, cs):
    """grid_rows_fn(d) -> list (one per config) of sim_market rows arrays. Returns the K x N per-bar net matrix."""
    c = np.ascontiguousarray(d["c"], dtype=float)
    return np.vstack([rows_net(r, c, cs) for r in grid_rows_fn(d)])

def _walk_forward(NK, W, step):
    K, N = NK.shape
    if N <= W: return None
    pref = np.concatenate([np.zeros((K, 1)), np.cumsum(NK, axis=1)], axis=1); oos = np.zeros(N); chosen = []
    s = W
    while s < N:
        e = min(s + step, N); k = int(np.argmax(pref[:, s] - pref[:, s - W])); oos[s:e] = NK[k, s:e]; chosen.append(k); s = e
    net = oos[W:]; return dict(net=net, mean=float(net.mean()), pf=H.profit_factor(net), chosen=chosen)

def four_gates_event(grid_net_fn, names, d, cs, W=W_DEFAULT, B2=2000, B4=2000, seed=0, run_all=False, step=STEP):
    """grid_net_fn(bars, cs) -> K x len(bars) per-bar net matrix (callers wrap grid_net_event). Same gate logic, order and constants as hx_gates.four_gates."""
    N = len(d["c"]); out = dict(N=N, W=W, B2=B2, B4=B4); rng = np.random.default_rng(seed); cs = float(cs); Wi = min(W, N)
    NK = grid_net_fn(d, cs); m = NK[:, :Wi].mean(axis=1); k = int(np.argmax(m)); best = float(m[k]); net = NK[k, :Wi]
    sh = H.sharpe_ann(net); pf = H.profit_factor(net)
    g1 = bool(best > 0 and sh is not None and G1_SH_LO <= sh <= G1_SH_HI and pf >= G1_PF)
    out["G1"] = dict(best=names[k], mean=best, sharpe=sh, pf=pf, passed=g1)
    if not g1 and not run_all: out["passed_all"] = False; out["stopped_at"] = "G1"; return out
    dW = slice_bars(d, 0, Wi); cnt = 0
    for _ in range(B2):
        d2 = permute_ohlcv(dW, rng, 0)
        if grid_net_fn(d2, cs).mean(axis=1).max() >= best: cnt += 1
    p2 = (1 + cnt) / (1 + B2); g2 = bool(p2 < P2); out["G2"] = dict(p=p2, passed=g2, B=B2)
    if not g2 and not run_all: out["passed_all"] = False; out["stopped_at"] = "G2"; return out
    if N < W + 365:
        out["G3"] = out["G4"] = dict(passed=None, note="not measured: history shorter than W + 365 bars"); out["passed_all"] = None; return out
    wf = _walk_forward(NK, W, step); g3 = bool(wf["mean"] > 0 and wf["pf"] >= G3_PF)
    out["G3"] = dict(oos_mean=wf["mean"], oos_pf=wf["pf"], oos_bars=len(wf["net"]), passed=g3)
    if not g3 and not run_all: out["passed_all"] = False; out["stopped_at"] = "G3"; return out
    cnt = 0
    for _ in range(B4):
        d2 = permute_ohlcv(d, rng, W); w2 = _walk_forward(grid_net_fn(d2, cs), W, step)
        if w2["mean"] >= wf["mean"]: cnt += 1
    p4 = (1 + cnt) / (1 + B4); thr = P4_LONG if len(wf["net"]) >= 730 else P4_SHORT; g4 = bool(p4 < thr)
    out["G4"] = dict(p=p4, thr=thr, passed=g4, B=B4); out["passed_all"] = bool(g1 and g2 and g3 and g4); return out
