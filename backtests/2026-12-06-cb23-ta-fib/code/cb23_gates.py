"""CB-23 four-gate chain for the pair case (DOW): the same logic, order and constants as hx_event.four_gates_event, but BTC and ETH bars (aligned) are permuted with the SAME
index pair. grid_net_fn(bars_c, bars_p, cs) -> K x N per-bar net of coin c. With a grid function that ignores bars_p the output is identical to four_gates_event (selftest)."""
import sys
sys.dont_write_bytecode = True
import numpy as np
import hx_event as E, hx_core as H

def four_gates_pair(grid_net_fn, names, d, p, cs, W=E.W_DEFAULT, B2=2000, B4=2000, seed=0, run_all=False, step=E.STEP):
    N = len(d["c"]); out = dict(N=N, W=W, B2=B2, B4=B4); rng = np.random.default_rng(seed); cs = float(cs); Wi = min(W, N)
    NK = grid_net_fn(d, p, cs); m = NK[:, :Wi].mean(axis=1); k = int(np.argmax(m)); best = float(m[k]); net = NK[k, :Wi]
    sh = H.sharpe_ann(net); pf = H.profit_factor(net)
    g1 = bool(best > 0 and sh is not None and E.G1_SH_LO <= sh <= E.G1_SH_HI and pf >= E.G1_PF)
    out["G1"] = dict(best=names[k], mean=best, sharpe=sh, pf=pf, passed=g1)
    if not g1 and not run_all: out["passed_all"] = False; out["stopped_at"] = "G1"; return out
    dW = E.slice_bars(d, 0, Wi); pW = E.slice_bars(p, 0, Wi); cnt = 0
    for _ in range(B2):
        pg, pi = E.make_perm(Wi, 0, rng)
        if grid_net_fn(E.apply_perm(dW, pg, pi, 0), E.apply_perm(pW, pg, pi, 0), cs).mean(axis=1).max() >= best: cnt += 1
    p2 = (1 + cnt) / (1 + B2); g2 = bool(p2 < E.P2); out["G2"] = dict(p=p2, passed=g2, B=B2)
    if not g2 and not run_all: out["passed_all"] = False; out["stopped_at"] = "G2"; return out
    if N < W + 365:
        out["G3"] = out["G4"] = dict(passed=None, note="not measured: history shorter than W + 365 bars"); out["passed_all"] = None; return out
    wf = E._walk_forward(NK, W, step); g3 = bool(wf["mean"] > 0 and wf["pf"] >= E.G3_PF)
    out["G3"] = dict(oos_mean=wf["mean"], oos_pf=wf["pf"], oos_bars=len(wf["net"]), passed=g3)
    if not g3 and not run_all: out["passed_all"] = False; out["stopped_at"] = "G3"; return out
    cnt = 0
    for _ in range(B4):
        pg, pi = E.make_perm(N, W, rng); w2 = E._walk_forward(grid_net_fn(E.apply_perm(d, pg, pi, W), E.apply_perm(p, pg, pi, W), cs), W, step)
        if w2["mean"] >= wf["mean"]: cnt += 1
    p4 = (1 + cnt) / (1 + B4); thr = E.P4_LONG if len(wf["net"]) >= 730 else E.P4_SHORT; g4 = bool(p4 < thr)
    out["G4"] = dict(p=p4, thr=thr, passed=g4, B=B4); out["passed_all"] = bool(g1 and g2 and g3 and g4); return out
