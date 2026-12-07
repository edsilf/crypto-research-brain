"""CB-23 study engine (primaries): rows for any set/config, blocks, trade and book statistics, grid statistics, the T1-T6 and G machinery, what-if windows.
Pure functions on bar dicts (cb23_data.load layout). No data access here; run_cb23.py supplies bars. Every placebo/control lives in cb23_ctrl.py.
Conventions: rows = cb23_ind.sim_market rows on the bars they were computed on; trade net = (1-cs)^2 * exit/entry - 1 with cs per side; 2x = 2 * cs. A trade belongs to the
block of its fill; trades not closed by the end of the window are censored and counted (not in trade statistics)."""
import sys, math, contextlib
sys.dont_write_bytecode = True
import numpy as np
sys.path.insert(0, "<brain-root>/backtests/_harness")
import hx_core as H
import r2_stats_copy as R2
import cb23_ind as I, cb23_sets as X, hx_event as E

SPLIT = 1704067200; WIN0 = 1483228800; DAY = 86400
N_FLOOR = 6465                       # NOTE 3 C-o4 / widening: raise-only DSR trial floor
M_PRIM = 7
PRIMARIES = [("TL", "TL", X.TL_DEFAULT), ("CH", "CH", X.CH_DEFAULT), ("WT", "WT", X.WT_DEFAULT), ("DOW", "DOW", X.DOW_DEFAULT), ("VR", "VR", X.VR_DEFAULT),
             ("FIB-L0382", "FIB", X.FIB_GRID[0]), ("FIB-GP", "FIB", X.FIB_GRID[2])]
def grids():
    return {"TL": X.tl_grid(), "CH": X.ch_grid(), "WT": X.wt_grid(), "DOW": X.dow_grid(), "VR": X.vr_grid(), "FIB": list(X.FIB_GRID)}
EXPECTED_GRID = {"TL": 1479, "CH": 272, "WT": 90, "DOW": 576, "VR": 481, "FIB": 5}

def clear_caches(): X._tl_cache.clear(); X._dow_cache.clear()

@contextlib.contextmanager
def start_at(ts0):
    """simulate with the first allowed fill at ts0 (start flat, indicators warmed on earlier bars)"""
    old = X.WIN0; X.WIN0 = int(ts0)
    try: yield
    finally: X.WIN0 = old

# ------------------------------------------------------------------ rows for a set/config
def rows_cfg(set_, cfg, dd, d1h=None, coins=("BTC", "ETH")):
    """-> {coin: (rows, bars_used)}; rows index the bars_used arrays"""
    out = {}
    if set_ == "DOW":
        tr = X.dow_trades_both(dd, cfg); al = X.align(dd)
        for c in coins:
            b = X.to_weekly_series(al[c]) if cfg["tf"] == "1w" else al[c]; out[c] = (tr[c][0], b)
        return out
    for c in coins:
        d = dd[c]
        if set_ == "TL": r = X.tl_trades(d, cfg); b = d
        elif set_ == "CH": r = X.ch_trades(d, cfg); b = d
        elif set_ == "WT": r = X.wt_trades(d, cfg); b = d
        elif set_ == "VR":
            b = X.ny_days(d1h[c]) if cfg.get("day") == "ny" else d; r = X.vr_trades(b, cfg)
        elif set_ == "FIB":
            if cfg["var"] == "L0382": r = X.fib_a_trades(d, d1h[c] if cfg["res"] == "1h" else None, cfg["res"])
            else: r = X.fib_gp_trades(d, cfg["k"])
            b = d
        else: raise ValueError(set_)
        out[c] = (np.asarray(r, float).reshape(-1, 7), b)
    return out

def to_daily_rows(rows, bars_ts, dts):
    """map rows on other bars (weekly, New-York day) to the coin's UTC daily bars for the per-bar series; trade returns stay exact (prices unchanged)"""
    rows = np.asarray(rows, float).reshape(-1, 7).copy()
    if len(rows) == 0: return rows
    e = rows[:, 1].astype(int); rows[:, 1] = np.searchsorted(dts, bars_ts[e], side="right") - 1; x = rows[:, 2].astype(int); ok = x >= 0
    xd = np.full(len(rows), -1.0); xd[ok] = np.searchsorted(dts, bars_ts[x[ok]], side="right") - 1; rows[:, 2] = xd
    return rows

def daily_net(rows, bars, d, cs):
    """per-bar net series on the coin's UTC daily bars d"""
    same = (len(bars["ts"]) == len(d["ts"])) and bool(np.array_equal(bars["ts"], d["ts"]))
    r = rows if same else to_daily_rows(rows, bars["ts"], d["ts"])
    return E.rows_net(r, d["c"], cs)

def trades_in(rows, bars, cs, t0, t1):
    """complete trades with fill-bar time in [t0, t1): dict(net, gross, ts (fill), xts (exit), reason, ep, xp) + censored count"""
    rows = np.asarray(rows, float).reshape(-1, 7); ts = bars["ts"]
    if len(rows) == 0: return dict(net=np.zeros(0), gross=np.zeros(0), ts=np.zeros(0, np.int64), xts=np.zeros(0, np.int64), reason=np.zeros(0), ep=np.zeros(0), xp=np.zeros(0), censored=0)
    fts = ts[rows[:, 1].astype(int)]; inw = (fts >= t0) & (fts < t1); cen = int(((rows[:, 2] < 0) & inw).sum()); ok = inw & (rows[:, 2] >= 0); r = rows[ok]
    xts = ts[r[:, 2].astype(int)]
    return dict(net=(1 - cs) ** 2 * r[:, 4] / r[:, 3] - 1.0, gross=r[:, 4] / r[:, 3] - 1.0, ts=fts[ok].astype(np.int64), xts=xts.astype(np.int64), reason=r[:, 5], ep=r[:, 3], xp=r[:, 4], censored=cen)

# ------------------------------------------------------------------ windows, pooling, metrics
def window_mask(d, t0, t1): return (d["ts"] >= t0) & (d["ts"] < t1)

def pool(series, ds, t0, t1):
    """equal-sleeve pooled daily net: mean over the coins that have a bar on the day (flat sleeves count as 0). returns (days, x)"""
    acc = {}; 
    for s, d in zip(series, ds):
        m = window_mask(d, t0, t1); day = (d["ts"][m] // DAY).astype(np.int64)
        for a, b in zip(day, s[m]): acc.setdefault(int(a), []).append(float(b))
    days = np.array(sorted(acc), np.int64); return days, np.array([np.mean(acc[int(k)]) for k in days])

def metrics_series(x):
    x = np.asarray(x, float)
    if len(x) < 3: return dict(days=len(x), total_return=None, max_dd=None, sharpe=None)
    return dict(days=len(x), total_return=H.total_return(x), max_dd=H.max_drawdown(x), sharpe=H.sharpe_ann(x))

def trade_metrics(tr):
    x = tr["net"]; n = len(x)
    if n == 0: return dict(n=0, censored=tr["censored"], win_rate=None, mean_net=None, mean_gross=None, t_trade=None, t_cluster=None, t_gate=None, n_clusters=0)
    t1 = H.tstat(x); ct = R2.cluster_t(x, tr["ts"], 14); ts_ = [q for q in (t1, ct["t"]) if q is not None]
    return dict(n=n, censored=tr["censored"], win_rate=float((x > 0).mean()), mean_net=float(x.mean()), mean_gross=float(tr["gross"].mean()), t_trade=t1, t_cluster=ct["t"],
                t_gate=(min(ts_) if len(ts_) == 2 else None), n_clusters=ct["n_clusters"])

def pool_trades(trs):
    keys = ("net", "gross", "ts", "xts", "reason", "ep", "xp")
    out = {k: np.concatenate([t[k] for t in trs]) for k in keys}; out["censored"] = int(sum(t["censored"] for t in trs)); return out

def run_book(set_, cfg, dd, d1h, t0, t1, start=None):
    """rows for a config over the window [t0, t1) with the first fill at or after `start` (default t0)"""
    clear_caches()
    with start_at(t0 if start is None else start):
        rc = rows_cfg(set_, cfg, dd, d1h)
    return rc

def book_metrics(rc, dd, cs_map, t0, t1, mult=1.0):
    """per coin and pooled metrics at cost multiple `mult` (0 = before fees)"""
    per = {}; series = []; ds = []; trs = []
    for c, (rows, bars) in rc.items():
        cs = cs_map[c] * mult; tr = trades_in(rows, bars, cs, t0, t1); sr = daily_net(rows, bars, dd[c], cs)
        d, x = pool([sr], [dd[c]], t0, t1)
        per[c] = dict(**trade_metrics(tr), **metrics_series(x)); series.append(sr); ds.append(dd[c]); trs.append(tr)
    days, xp = pool(series, ds, t0, t1); ptr = pool_trades(trs)
    per["POOLED"] = dict(**trade_metrics(ptr), **metrics_series(xp)); per["_pooled_series"] = (days, xp); per["_pooled_trades"] = ptr
    return per

def bh_daily(d, t0, t1, cs):
    """buy at the open of the first bar of the window, one entry and one exit cost, valued at the window's last close"""
    m = np.where(window_mask(d, t0, t1))[0]; out = np.zeros(len(d["c"]))
    if len(m) == 0: return out
    a, b = m[0], m[-1]; out[a] = (d["c"][a] / d["o"][a]) * (1 - cs) - 1.0
    for t in range(a + 1, b + 1): out[t] = d["c"][t] / d["c"][t - 1] - 1.0
    out[b] = (1 + out[b]) * (1 - cs) - 1.0 if b > a else (1 + out[b]) * (1 - cs) - 1.0
    return out

def bh_metrics(dd, cs_map, t0, t1, mult=1.0):
    per = {}; series = []; ds = []
    for c, d in dd.items():
        s = bh_daily(d, t0, t1, cs_map[c] * mult); dd_, x = pool([s], [d], t0, t1); per[c] = metrics_series(x); series.append(s); ds.append(d)
    days, xp = pool(series, ds, t0, t1); per["POOLED"] = metrics_series(xp); return per

# ------------------------------------------------------------------ grid statistics (sensitivity map, DSR variance, PBO)
def grid_block(set_, grid, dd, d1h, cs_map, t0, t1, skip=None):
    """for every config: pooled trade count, net mean per trade, pooled daily series on one day axis. returns dict(days, M (days x K), n, mean, names)"""
    K = len(grid); cols = []; ns = []; means = []; names = []; day_axis = None
    for k, cfg in enumerate(grid):
        rc = run_book(set_, cfg, dd, d1h, t0, t1); bm = book_metrics(rc, dd, cs_map, t0, t1, 1.0); days, x = bm["_pooled_series"]
        if day_axis is None: day_axis = days
        full = np.zeros(len(day_axis)); idx = np.searchsorted(day_axis, days); okm = (idx < len(day_axis)) & (day_axis[np.minimum(idx, len(day_axis) - 1)] == days); full[idx[okm]] = x[okm]
        cols.append(full); ns.append(bm["POOLED"]["n"]); means.append(bm["POOLED"]["mean_net"]); names.append(str(sorted(cfg.items())))
    return dict(days=day_axis, M=np.array(cols).T, n=ns, mean=means, names=names, sharpe=[H.sharpe_ann(c) for c in cols])

def family_stats(gb, k_primary, n_trials_list, S=16):
    """DSR of the primary's pooled series at each N (var_sr = variance of the non-annualised pooled Sharpe across the grid) and PBO by CSCV on the grid's pooled daily series"""
    M = gb["M"]; sd = M.std(axis=0, ddof=1); mu = M.mean(axis=0); sr = np.where(sd > 0, mu / np.where(sd > 0, sd, 1.0), 0.0)
    var_sr = float(np.var(sr, ddof=1)) if M.shape[1] > 1 else 0.0; x = M[:, k_primary]
    dsr = {str(n): R2.dsr(x, int(n), var_sr) for n in n_trials_list}
    pbo = R2.pbo_cscv(M, S) if M.shape[0] >= S * 5 and M.shape[1] >= 2 else dict(pbo=None, note="not measured: too few days or configs")
    return dict(var_sr=var_sr, dsr=dsr, pbo=pbo, k_primary=k_primary)

# ------------------------------------------------------------------ what-if windows
WHATIF = [("1 year", "2025-12-06"), ("2.5 years", "2024-06-06"), ("5 years", "2021-12-06"), ("10 years", "2016-12-06")]
def whatif_start_ts(date_str):
    """start instant 00:00 MST (07:00 UTC) on the date; the first daily bar opening at or after it"""
    import datetime as dt
    y, m, d = (int(v) for v in date_str.split("-")); return int(dt.datetime(y, m, d, 7, 0, tzinfo=dt.timezone.utc).timestamp())

def whatif_row(set_, cfg, dd, d1h, cs_map, label, date_str, mult=1.0, end_ts=None, usd=1000.0):
    """$1,000 total (BTC and ETH $500 each) starting flat at the first bar at or after the start; indicators warmed on earlier bars; an open trade at the end is
    valued at the last close less the exit cost. 10-year row: strategy fills begin at the first bar at or after 2017-01-01 00:00 UTC (the loaded window start); B&H buys at the first bar at or after the start."""
    t_start = whatif_start_ts(date_str); end = max(int(d["ts"][-1]) for d in dd.values()) + DAY if end_ts is None else end_ts
    s_start = max(t_start, WIN0)
    rc = run_book(set_, cfg, dd, d1h, s_start, end); out = {}
    for c, (rows, bars) in rc.items():
        cs = cs_map[c] * mult; d = dd[c]; sr = daily_net(rows, bars, d, cs); m = window_mask(d, s_start, end); x = sr[m]
        op = bool(len(rows)) and bool(rows[-1, 2] < 0) and bool(bars["ts"][int(rows[-1, 1])] >= s_start)
        val = float(np.prod(1 + x)) * ((1 - cs) if op else 1.0)
        bh = bh_daily(d, t_start, end, cs); mb = window_mask(d, t_start, end); bval = float(np.prod(1 + bh[mb]))
        out[c] = dict(strategy_end=usd / 2 * val, bh_end=usd / 2 * bval, bh_start_bar=int(d["ts"][mb][0]) if mb.any() else None, strategy_first_fill_allowed=s_start,
                      open_at_end=op, trades=int(((rows[:, 2] >= 0) & (bars["ts"][rows[:, 1].astype(int)] >= s_start)).sum()) if len(rows) else 0)
    out["POOLED"] = dict(strategy_end=sum(out[c]["strategy_end"] for c in rc), bh_end=sum(out[c]["bh_end"] for c in rc))
    out["_label"] = label; out["_date"] = date_str; out["_start_ts"] = t_start; out["_end_ts"] = end; return out
