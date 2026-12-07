"""Statistics shared by the three studies (wraps the locked round-2 stats.py copy). No data access."""
import math
import numpy as np
import stats as ST
import sf_params as P
L_DAYS = 7                      # cluster length for cluster-robust t (calendar weeks of entry time), all three studies

def summary(rets, entry_ts, equity):
    """rets: per-trade net returns; equity: daily equity array (start value first). -> dict of the house metrics."""
    x = np.asarray([v for v in rets if v is not None], float); e = np.asarray(equity, float)
    ct = ST.cluster_t(x, np.asarray(entry_ts)[:len(x)], L_DAYS) if len(x) else dict(t=None, mean=None, n=0, n_clusters=0)
    dr = np.diff(e) / e[:-1] if len(e) > 1 else np.array([])
    sh = float(dr.mean() / dr.std(ddof=1) * math.sqrt(365)) if len(dr) > 2 and dr.std(ddof=1) > 0 else None
    tt = float(x.mean() / (x.std(ddof=1) / math.sqrt(len(x)))) if len(x) > 2 and x.std(ddof=1) > 0 else None
    pk = np.maximum.accumulate(e) if len(e) else e
    return dict(n=int(len(x)), win_rate=(float((x > 0).mean()) if len(x) else None), mean=(float(x.mean()) if len(x) else None),
                total_return=(float(e[-1] / e[0] - 1) if len(e) > 1 else None), max_dd=(float(((e - pk) / pk).min()) if len(e) > 1 else None),
                sharpe_ann=sh, t_cluster=ct["t"], n_clusters=ct.get("n_clusters", 0), t_trade=tt, daily=dr)

def family_dsr_pbo(daily_by_variant, n_trials=P.N_TRIALS_CUM):
    """DSR per variant (n_trials = cumulative team count, var_sr across this family's daily Sharpes) and PBO (CSCV, S=16) over the family."""
    srs = {k: (v.mean() / v.std(ddof=1)) for k, v in daily_by_variant.items() if len(v) > 2 and v.std(ddof=1) > 0}
    var_sr = float(np.var(list(srs.values()), ddof=1)) if len(srs) > 1 else 0.0
    out = {k: ST.dsr(v, n_trials, var_sr) for k, v in daily_by_variant.items()}
    Lmin = min((len(v) for v in daily_by_variant.values()), default=0)
    pbo = None
    if Lmin >= 32 and len(daily_by_variant) >= 2:
        M = np.column_stack([v[-Lmin:] for v in daily_by_variant.values()]); pbo = ST.pbo_cscv(M, 16)
    return out, pbo, var_sr

def gate(n, t, mean_2x, p_holm, ctrl_ps, dsr_v, n_min, extra=None):
    g = {"G1_n": n >= n_min, "G2_t>3": (t is not None and t > 3), "G3_2x>0": (mean_2x is not None and mean_2x > 0),
         "G4_holm<=0.05": (p_holm is not None and p_holm <= 0.05), "G5_controls": bool(ctrl_ps) and all(p is not None and p <= 0.05 for p in ctrl_ps.values()),
         "G6_dsr>=0.95": (dsr_v is not None and dsr_v >= 0.95)}
    for k, v in (extra or {}).items(): g[k] = bool(v)
    g["passed"] = all(g.values()); return g

def buy_hold(series, a, b, rt):
    """equal-weight buy-and-hold baseline. series: {coin: (ts int64 sorted 1h open times, open prices)}; coins with no bar in [a, a + 7 days)
    are left out; each coin bought at its first open >= a (half RT cost), marked at each UTC-midnight open, sold at the last open < b (half RT).
    rt: {coin: round-trip cost}. -> dict(coins, total_return, max_dd, sharpe_ann)."""
    days = np.arange(int(np.ceil(a / 86400) * 86400), b, 86400, dtype=np.int64); cols = []; used = []
    for c, (ts, o) in series.items():
        ts = np.asarray(ts); o = np.asarray(o, float); i0 = np.searchsorted(ts, a)
        if i0 >= len(ts) or ts[i0] >= a + 7 * 86400: continue
        k = np.searchsorted(ts, days, side="right") - 1; k = np.clip(k, i0, len(ts) - 1)
        v = o[k] / o[i0] * (1 - rt.get(c, 0.0) / 2); v[-1] *= (1 - rt.get(c, 0.0) / 2); cols.append(v); used.append(c)
    if not cols: return dict(coins=[], total_return=None, max_dd=None, sharpe_ann=None)
    e = 1000.0 * np.concatenate([[1.0], np.column_stack(cols).mean(axis=1)])
    s = summary([], [], e); return dict(coins=used, total_return=s["total_return"], max_dd=s["max_dd"], sharpe_ann=s["sharpe_ann"])
