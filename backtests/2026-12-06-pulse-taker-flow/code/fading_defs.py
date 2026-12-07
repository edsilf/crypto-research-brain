"""Definitions copied VERBATIM from backtests/2026-12-03-pulse-lengthening-gaps-fading/run_fading.py (sha256 of the source file in code/SOURCE-HASHES): legA_configs, mkflag, matched, ev_stats, simulate.
Only the header (paths, cost lines) is replaced: the net-return columns inside evaluate use the module global C (per-side cost), which the driver sets per pair to the KRAKEN pass/fail cost."""
import sys, os, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stats_utils import *
import pulse_engine as pe
B_DRAW = 2000; C = 0.0; PAIRS = ("XBTUSD", "ETHUSD")
def legA_configs(fl):
    cf = []
    for W in (300, 900):
        sl = fl.feat_gap_slope(W)
        for q in (0.80, 0.90, 0.95): cf.append(("FADE_SLOPE", dict(W=W, q=q), sl, "ge"))
        ew = fl.feat_ewma_fade(W)
        for x in (0.25, 0.50): cf.append(("FADE_EWMA", dict(W=W, x=x), ew, "x"))
    return cf
def mkflag(cfg, fit):
    cond, p, stat, d = cfg; ok = ~np.isnan(stat)
    if d == "ge": thr = np.quantile(stat[fit & ok], p["q"]); return ok & (stat >= thr), float(thr)
    return ok & (stat <= p["x"]), float(p["x"])
def matched(ev, pool_mask, key, outcome, B=B_DRAW, seed=5):
    rng = np.random.default_rng(seed); keys = key[ev]; res = np.zeros(B)
    for k in np.unique(keys):
        pool = np.where(pool_mask & (key == k))[0]; m = int((keys == k).sum())
        if len(pool) == 0: return float("nan"), float("nan")
        res += outcome[pool][rng.integers(0, len(pool), (B, m))].sum(axis=1)
    res /= len(ev); obs = float(np.nanmean(outcome[ev])); return float((1 + (res <= obs).sum()) / (B + 1)), float(res.mean())
def ev_stats(fl, flag, seg, cnt_dec):
    n = fl.n; idx = np.where(flag & seg)[0]; ev = pe.declust(idx, fl.D, 3600); grid = np.where(seg & ~flag & (np.arange(n) % 360 == 0))[0]
    r = dict(n_events=int(len(ev)), flag_share=float((flag & seg).sum() / max(1, seg.sum())))
    if len(ev) < 2: return r, ev
    pm = seg & ~flag; key = fl.hour * 100 + cnt_dec
    for H, nm in ((300, "5"), (900, "15"), (3600, "60")):
        o = fl.out[H]["ret"]; net = net_multiple(o, C) - 1
        r[f"ret{nm}_flag"] = float(np.nanmean(o[ev])); r[f"ret{nm}_grid"] = float(np.nanmean(o[grid])); r[f"t{nm}"] = welch_t(o[ev], o[grid])
        r[f"net{nm}_flag"] = float(np.nanmean(net[ev])); r[f"net{nm}_grid"] = float(np.nanmean(net[grid]))
        r[f"p{nm}_hour"], r[f"matched{nm}_hour"] = matched(ev, pm, fl.hour, o)
        r[f"p{nm}_count"], r[f"matched{nm}_count"] = matched(ev, pm, key, o)
    return r, ev

def simulate(rate, kind, jit, secs, seed):
    rng = np.random.default_rng(seed); n = int(rate * secs)
    if kind == "poisson": gaps = rng.exponential(1 / rate, n)
    else: gaps = (1 / rate) * (1 + rng.uniform(-jit, jit, n))
    t = 1.8e9 + np.cumsum(gaps); s = rng.choice([-1, 1], n); price = 50000 * np.exp(np.cumsum(rng.normal(0, 1e-5, n)))
    vol = rng.exponential(0.05, n) + 1e-4
    return pd.DataFrame({"t": t, "s": s, "vol": vol, "price": price})

