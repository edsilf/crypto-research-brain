"""HX four-gate permutation stack (after Timothy Masters, Permutation and Randomization Tests for Trading System Development, 2020, and neurotrader888/mcpt),
plus the team's circular-shift timing control. Single-series functions; pooled/multi-coin layer is hx_pool.py. No data access.

Gate 1  in-sample excellence: best grid config on the first W bars (net of cost): annualised net Sharpe in [G1_SH_LO, G1_SH_HI] and net PF >= G1_PF.
Gate 2  in-sample permutation: B2 permutations of the first W bars (gaps and intra-bar moves permuted independently, first bar fixed), the WHOLE grid
        re-optimised on each; p = (1 + #{perm best >= real best}) / (1 + B2); pass if p < 0.01.
Gate 3  walk-forward: rolling W-bar training window, re-optimise every STEP bars, trade the next STEP bars; OOS = bars W..L. Pass if OOS net mean > 0 and net PF >= G3_PF.
Gate 4  walk-forward permutation: permute only bars >= W (the data after the first training window), rerun the whole walk-forward, B4 permutations;
        p = (1 + #{perm OOS mean >= real OOS mean}) / (1 + B4); pass if p < 0.05 when OOS < 730 bars, p < 0.01 when OOS >= 730 bars.
Statistic everywhere: net mean per-bar return (after cost), selection and comparison on the same statistic.
"""
import math
import numpy as np
from numba import njit
import hx_core as H

G1_SH_LO, G1_SH_HI, G1_PF = 0.5, 6.0, 1.10
G3_PF = 1.05
STEP = 30
W_DEFAULT = 1461            # four years of daily bars
P2, P4_SHORT, P4_LONG = 0.01, 0.05, 0.01


# ----------------------------------------------------------------- grids
def make_grid(family):
    """frozen grids. each config = dict(fam, params tuple, ls, coord) ; coord = integer grid coordinates for plateau neighbourhoods"""
    g = []
    if family == "EMA":
        F = (10, 15, 20, 25, 30); S = (40, 50, 60, 80, 100)
        for ls in (False, True):
            for i, f in enumerate(F):
                for j, s in enumerate(S): g.append(dict(fam="EMA", p=(f, s), ls=ls, coord=(i, j), name=f"EMA{f}/{s}{'-LS' if ls else '-LF'}"))
    elif family == "DON":
        N = (12, 20, 30, 40, 55, 80, 120)
        for ls in (False, True):
            for i, n in enumerate(N): g.append(dict(fam="DON", p=(n,), ls=ls, coord=(i,), name=f"DON{n}{'-LS' if ls else '-LF'}"))
    elif family == "TSMOM":
        L = (30, 60, 90, 180, 365)
        for ls in (False, True):
            for i, l in enumerate(L): g.append(dict(fam="TSMOM", p=(l, 60, 0.40, 1.0, 0.10), ls=ls, coord=(i,), name=f"TSMOM{l}{'-LS' if ls else '-LF'}"))
    else: raise ValueError(family)
    return g


def holds_for(cfg, c):
    if cfg["fam"] == "EMA": return H.hold_ema_cross(c, cfg["p"][0], cfg["p"][1], cfg["ls"])
    if cfg["fam"] == "DON": return H.hold_donchian(c, cfg["p"][0], cfg["ls"])
    if cfg["fam"] == "TSMOM": return H.hold_tsmom(c, *cfg["p"], cfg["ls"])
    if cfg["fam"] == "RANDSIGN": return cfg["hold"][:len(c)]     # v2: slice to the series length (v1 returned the full path and read past the end of shorter permuted windows)
    raise ValueError(cfg["fam"])


def grid_holds(grid, c):
    return np.vstack([holds_for(g, c) for g in grid])


# ----------------------------------------------------------------- permutation of bars
def permute_bars(o, c, rng, start=0):
    """Masters-style bar permutation: gaps g_k = ln(O_k/C_{k-1}) and intra-bar moves i_k = ln(C_k/O_k) are permuted independently over indices > start
    (index `start` itself and everything before keep their real values). First bar fixed. Returns new (o, c)."""
    o = np.asarray(o, float); c = np.asarray(c, float); n = len(o)
    g = np.log(o[1:] / c[:-1]); i = np.log(c / o)       # g[k-1] belongs to bar k
    s = max(start, 0)
    gi = g.copy(); ii = i.copy()
    if n - 1 - s > 1:
        gi[s:] = rng.permutation(g[s:])        # bars s+1..n-1
        ii[s + 1:] = rng.permutation(i[s + 1:])
    o2 = np.empty(n); c2 = np.empty(n); o2[0] = o[0]; c2[0] = c[0]
    # keep bars <= s as real; rebuild from s onwards
    o2[: s + 1] = o[: s + 1]; c2[: s + 1] = c[: s + 1]
    for k in range(s + 1, n):
        o2[k] = c2[k - 1] * math.exp(gi[k - 1]); c2[k] = o2[k] * math.exp(ii[k])
    return o2, c2


# ----------------------------------------------------------------- grid evaluation (net per-bar returns for every config)
@njit(cache=False)
def _grid_net(HK, R, cs):
    K, N = HK.shape; out = np.empty((K, N))
    for k in range(K):
        prev = 0.0
        for t in range(N):
            h = HK[k, t]; out[k, t] = h * R[t] - cs * abs(h - prev); prev = h
    return out


def grid_net(grid, o, c, cs):
    HK = grid_holds(grid, c); R = H.bar_returns(o, c)
    return HK, R, _grid_net(HK, R, cs)


def best_in_window(NK, a, b):
    """argmax over configs of mean net per-bar return on [a,b). returns (k, mean)"""
    m = NK[:, a:b].mean(axis=1); k = int(np.argmax(m)); return k, float(m[k])


# ----------------------------------------------------------------- walk-forward
@njit(cache=False)
def _wf(HK, R, NK_cs_prefix, W, step, cs):
    """NK_cs_prefix: K x (N+1) prefix sums of per-config net bar returns. Returns OOS hold path (len N, zeros before W), chosen config per segment."""
    K, N = HK.shape; out = np.zeros(N); nseg = (N - W + step - 1) // step; chosen = np.empty(nseg, np.int64); sidx = 0
    s = W
    while s < N:
        e = min(s + step, N); bestk = 0; bestv = -1e300
        for k in range(K):
            v = NK_cs_prefix[k, s] - NK_cs_prefix[k, s - W]
            if v > bestv: bestv = v; bestk = k
        for t in range(s, e): out[t] = HK[bestk, t]
        chosen[sidx] = bestk; sidx += 1; s = e
    return out, chosen


def walk_forward(grid_or_HK, o, c, cs, W, step=STEP, HK=None, NK=None, R=None):
    """Rolling-window walk-forward. Returns dict(hold, net (OOS bars W..N), mean, pf, chosen). HK/NK/R may be passed to avoid recomputation."""
    if HK is None:
        HK, R, NK = grid_net(grid_or_HK, o, c, cs)
    N = HK.shape[1]
    if N <= W: return None
    pref = np.concatenate([np.zeros((NK.shape[0], 1)), np.cumsum(NK, axis=1)], axis=1)
    hold, chosen = _wf(HK, R, pref, W, step, cs)
    net = H.bar_net(hold, R, cs)[W:]
    return dict(hold=hold, net=net, mean=float(net.mean()), pf=H.profit_factor(net), chosen=chosen, R=R)


# ----------------------------------------------------------------- the four gates on one series
def four_gates(grid, o, c, cs, W=W_DEFAULT, B2=1000, B4=200, seed=0, run_all=False):
    """Run the gates in order, stopping at the first failure unless run_all. o, c = the series (development part of Block A). Returns dict with each
    gate's statistic, p and pass flag; 'passed_all'. Gates 3-4 need N >= W + 365 bars (else 'not measured: history too short')."""
    N = len(o); out = dict(N=N, W=W, B2=B2, B4=B4); rng = np.random.default_rng(seed)
    cs = float(cs)
    # ---- G1 + G2 on the first W bars
    Wi = min(W, N)
    HK, R, NK = grid_net(grid, o, c, cs)
    k, best = best_in_window(NK, 0, Wi); net = NK[k, :Wi]
    sh = H.sharpe_ann(net); pf = H.profit_factor(net)
    g1 = bool(best > 0 and sh is not None and G1_SH_LO <= sh <= G1_SH_HI and pf >= G1_PF)
    out["G1"] = dict(best=grid[k]["name"], mean=best, sharpe=sh, pf=pf, passed=g1)
    if not g1 and not run_all:
        out["passed_all"] = False; out["stopped_at"] = "G1"; return out
    cnt = 0
    for b in range(B2):
        o2, c2 = permute_bars(o[:Wi], c[:Wi], rng, 0)
        _, _, NK2 = grid_net(grid, o2, c2, cs)
        if NK2.mean(axis=1).max() >= best: cnt += 1
    p2 = (1 + cnt) / (1 + B2); g2 = bool(p2 < P2)
    out["G2"] = dict(p=p2, passed=g2, B=B2)
    if not g2 and not run_all:
        out["passed_all"] = False; out["stopped_at"] = "G2"; return out
    if N < W + 365:
        out["G3"] = out["G4"] = dict(passed=None, note="not measured: history shorter than W + 365 bars"); out["passed_all"] = None; return out
    wf = walk_forward(None, o, c, cs, W, HK=HK, NK=NK, R=R)
    g3 = bool(wf["mean"] > 0 and wf["pf"] >= G3_PF)
    out["G3"] = dict(oos_mean=wf["mean"], oos_pf=wf["pf"], oos_bars=len(wf["net"]), passed=g3)
    if not g3 and not run_all:
        out["passed_all"] = False; out["stopped_at"] = "G3"; return out
    cnt = 0
    for b in range(B4):
        o2, c2 = permute_bars(o, c, rng, W)
        HK2, R2, NK2 = grid_net(grid, o2, c2, cs)
        w2 = walk_forward(None, o2, c2, cs, W, HK=HK2, NK=NK2, R=R2)
        if w2["mean"] >= wf["mean"]: cnt += 1
    p4 = (1 + cnt) / (1 + B4); thr = P4_LONG if len(wf["net"]) >= 730 else P4_SHORT
    g4 = bool(p4 < thr)
    out["G4"] = dict(p=p4, thr=thr, passed=g4, B=B4)
    out["passed_all"] = bool(g1 and g2 and g3 and g4)
    return out


# ----------------------------------------------------------------- timing control (circular shift of the realised position path)
def circ_shift_p(hold, R, cs, a, b, n=200, seed=0, margin=30):
    """p = (1 + #{shifted-path mean net >= actual}) / (1 + n) over bars [a,b). The actual position path (same exposure, same number of flips) is rolled
    circularly inside the block by a random lag in [margin, b-a-margin]."""
    rng = np.random.default_rng(seed); seg = np.asarray(hold[a:b], float); Rb = np.asarray(R[a:b], float); L = len(seg)
    act = float(H.bar_net(seg, Rb, cs).mean())
    if L <= 2 * margin: return None
    cnt = 0
    for _ in range(n):
        lag = int(rng.integers(margin, L - margin + 1)); m = float(H.bar_net(np.roll(seg, lag), Rb, cs).mean())
        if m >= act: cnt += 1
    return (1 + cnt) / (1 + n)
