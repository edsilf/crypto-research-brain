"""Weekly portfolio helpers for items 3 and 10 (same COMMON plan rules)."""
import os, json, math, datetime as dt
import numpy as np, pandas as pd
import b07lib as L
def wstats(x, per_year=52):
    x = np.asarray(x, float); n = len(x); t = L.tstat(x)
    if n == 0: return dict(n=0)
    v = np.cumprod(1 + x); peak = np.maximum.accumulate(np.r_[1.0, v])[1:]; sd = x.std(ddof=1) if n > 1 else 0
    return dict(n=n, mean_bps=float(x.mean() * 1e4), t=t, p_one=L.p_one(t, n), total_pct=float((v[-1] - 1) * 100), dd=float((v / peak - 1).min() * 100),
                sharpe=float(x.mean() / sd * math.sqrt(per_year)) if sd > 0 else None, win=float((x > 0).mean()))
def gate_bar(n_trades, ex_net, p_plc):
    t = L.tstat(ex_net); m = float(np.mean(ex_net)) if len(ex_net) else None
    return bool(n_trades >= 100 and t is not None and t > 3 and m > 0 and p_plc is not None and p_plc < 0.05)
