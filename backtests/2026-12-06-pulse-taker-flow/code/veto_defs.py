"""Definitions copied VERBATIM from backtests/2026-12-03-pulse-veto-baseline/run_veto.py (sha256 of the source file in code/SOURCE-HASHES): build_configs, make_flag, matched_p, evaluate.
Only the header (paths, cost lines) is replaced: the net-return columns inside evaluate use the module global C (per-side cost), which the driver sets per pair to the KRAKEN pass/fail cost."""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats_utils import *
import pulse_engine as pe
B_DRAW = 2000; C = 0.0; PAIRS = ("XBTUSD", "ETHUSD"); QS = (0.90, 0.95, 0.99)
def build_configs(fl):
    cfgs = []  # (cond, params, stat array, side cond array, direction 'ge'|'le')
    for W in (30, 60, 300):
        f = fl.feat_counts(W); n_ok = f["all"] >= 5
        for q in QS:
            cfgs.append(("BUY_BURST", dict(W=W, q=q), f["ratio_buy"], n_ok & (f["buy_share"] >= 0.65), "ge"))
            cfgs.append(("SELL_BURST", dict(W=W, q=q), f["ratio_sell"], n_ok & ((1 - f["buy_share"]) >= 0.65), "ge"))
            cfgs.append(("ANY_BURST", dict(W=W, q=q), f["ratio_all"], np.ones(fl.n, bool), "ge"))
    for N in (50, 100, 200):
        cv = fl.feat_cv(N)
        for q in QS: cfgs.append(("CLOCKWORK", dict(N=N, q=q), cv, ~np.isnan(cv), "le"))
    for tau in (10, 30):
        h = fl.feat_hawkes(tau)
        for q in QS: cfgs.append(("HAWKES_INTENSITY", dict(tau=tau, q=q), h, np.ones(fl.n, bool), "ge"))
    for W in (60, 300):
        c = fl.feat_conc(W)
        for q in QS: cfgs.append(("CONCENTRATION", dict(W=W, q=q), c, ~np.isnan(c), "ge"))
    return cfgs

def make_flag(cfg, fit_mask):
    cond, p, stat, ok, direction = cfg; q = p["q"]
    v = stat[fit_mask & ok & ~np.isnan(stat)]
    thr = np.quantile(v, q) if direction == "ge" else np.quantile(v, 1 - q)
    flag = ok & ~np.isnan(stat) & ((stat >= thr) if direction == "ge" else (stat <= thr))
    return flag, float(thr)

def matched_p(fl, ev, pool_mask, key, outcome, worse="low", B=B_DRAW, seed=3):
    rng = np.random.default_rng(seed); keys = key[ev]; res = np.zeros(B); tot = len(ev)
    for k in np.unique(keys):
        pool = np.where(pool_mask & (key == k))[0]; m = int((keys == k).sum())
        if len(pool) == 0: return float("nan"), float("nan")
        vals = outcome[pool]; res += vals[rng.integers(0, len(pool), (B, m))].sum(axis=1)
    res /= tot; obs = float(np.nanmean(outcome[ev]))
    p = (1 + (res <= obs).sum()) / (B + 1) if worse == "low" else (1 + (res >= obs).sum()) / (B + 1)
    return float(p), float(res.mean())

def evaluate(fl, flag, seg_mask, vol_dec):
    n = fl.n; idx = np.where(flag & seg_mask)[0]; ev = pe.declust(idx, fl.D, 900)
    grid = np.where(seg_mask & ~flag & (np.arange(n) % 90 == 0))[0]
    mae5 = fl.out[300]["mae"]; rng5 = fl.out[300]["range"]
    r = dict(n_events=int(len(ev)), n_flag_decisions=int(len(idx)), flag_share=float((flag & seg_mask).sum() / max(1, seg_mask.sum())), n_grid=int(len(grid)))
    if len(ev) < 2: return r, ev, grid
    hour = fl.hour; volkey = hour * 100 + vol_dec
    out = {}
    for H in (300, 900):
        o = fl.out[H]
        net = net_multiple(o["ret"], C) - 1
        out[H] = dict(mae_flag=float(np.nanmean(o["mae"][ev])), mae_grid=float(np.nanmean(o["mae"][grid])), range_flag=float(np.nanmean(o["range"][ev])), range_grid=float(np.nanmean(o["range"][grid])),
                      netret_flag=float(np.nanmean(net[ev])), netret_grid=float(np.nanmean(net[grid])))
    r["h"] = out
    r["t_mae5"] = welch_t(mae5[ev], mae5[grid]); r["t_range5"] = welch_t(rng5[ev], rng5[grid])
    pm = seg_mask & ~flag
    r["p_mae5_hour"], r["mae5_hour_matched_mean"] = matched_p(fl, ev, pm, hour, mae5, "low")
    r["p_mae5_vol"], r["mae5_vol_matched_mean"] = matched_p(fl, ev, pm, volkey, mae5, "low")
    r["p_range5_hour"], _ = matched_p(fl, ev, pm, hour, rng5, "high")
    r["p_range5_vol"], _ = matched_p(fl, ev, pm, volkey, rng5, "high")
    return r, ev, grid

