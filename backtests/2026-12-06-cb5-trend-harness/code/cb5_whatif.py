"""CB-5 "what if I had started" tables and the buy-and-hold baseline with the exit cost (CONDITIONS sections 3 and 4). Descriptive only: no gate, no verdict, no re-pick.
Windows: UTC daily bars, start = open of the first bar on or after the date (10-year row: the registered window start 2017-01-01, or a coin's first bar if later);
end = the last bar of the registered snapshot. Position path = the frozen pick's own path from the single continuous run; nothing is re-optimised for a window."""
import os, sys, calendar, datetime
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "_harness"))
import hx_core as H, hx_gates as G, hx_pool as P
import cb5_labels as L, cb5_bh_fix as BH

DAY = 86400; WIN0 = 1483228800; START_USD = 1000.0
WINDOWS = [("1y", "2025-12-06"), ("2.5y", "2024-06-06"), ("5y", "2021-12-06"), ("10y", "2016-12-06")]

def date_ts(d): return calendar.timegm(datetime.date.fromisoformat(d).timetuple())
def ts_date(t): return datetime.datetime.fromtimestamp(int(t), datetime.timezone.utc).strftime("%Y-%m-%d")

def window_start(label, date):
    s = date_ts(date); return max(s, WIN0) if label == "10y" else s

def _net_path(hold, R, cs, i0, entry, exit_):
    """per-bar net returns from bar i0 to the end. The position carried into bar i0 pays its entry cost (cs x |hold|) when `entry`; the last bar pays the exit
    side on the position still held when `exit_` (liquidation at the latest close). cs = 0 gives the before-fee path."""
    net = H.bar_net(np.asarray(hold, float), np.asarray(R, float), float(cs))[i0:].copy()
    h0 = float(hold[i0])
    net[0] = h0 * R[i0] - (cs * abs(h0) if entry else 0.0)
    if exit_: net[-1] -= cs * abs(float(hold[-1]))
    return net

def whatif_pooled(coins, cfg, label, date, cs_fn, exit_=True, entry=True, only=None):
    """cfg None = buy-and-hold (held from the window start or the coin's first bar). cs_fn(name, v) -> cost per side. only = list of series names (single-coin rows).
    Returns dict(value, days, start, end, n_series, open_end) or dict(status=NOT APPLICABLE)."""
    s0 = window_start(label, date); acc = {}; cnt = {}; n = 0; open_end = 0; first_ts = None
    for name, v in coins.items():
        if only is not None and name not in only: continue
        ts = np.asarray(v["ts"]); 
        if ts[-1] < s0: continue
        if only is not None and label != "10y" and ts[0] > s0: return dict(status=L.NOT_APPLICABLE, why=f"{name} first bar {ts_date(ts[0])} is after the window start {ts_date(s0)}")
        i0 = int(np.searchsorted(ts, s0, side="left"))
        R = H.bar_returns(v["o"], v["c"])
        hold = np.ones(len(ts)) if cfg is None else G.holds_for(cfg, v["c"])
        net = _net_path(hold, R, cs_fn(name, v), i0, entry, exit_)
        for t, x in zip(ts[i0:], net): d = int(t) // DAY; acc[d] = acc.get(d, 0.0) + float(x); cnt[d] = cnt.get(d, 0) + 1
        n += 1; open_end += int(abs(hold[-1]) > 0); first_ts = ts[i0] if first_ts is None else min(first_ts, ts[i0])
    if not n: return dict(status=L.NOT_APPLICABLE, why="no series with bars in the window")
    days = sorted(acc); x = np.array([acc[d] / cnt[d] for d in days])
    return dict(status="ok", value=START_USD * float(np.prod(1.0 + x)), days=len(days), start=ts_date(days[0] * DAY), end=ts_date(days[-1] * DAY), n_series=n, open_end=open_end)

def cs_rule(mult=1.0): return lambda name, v: mult * v["cs"]
def cs_zero(): return lambda name, v: 0.0
def cs_fee(fee): return lambda name, v: fee

def bh_pooled_block(coins, which, cost_mult=1.0, with_exit=True):
    """thin re-export of cb5_bh_fix.bh_pooled_block (corrected buy-and-hold; harness v2 is not edited)."""
    return BH.bh_pooled_block(coins, which, cost_mult, with_exit)

def whatif_grid(coins, cfg, venues, only=None, entry_only_bh=False):
    """for each window: before fees, after fees (rule), after fees x2, and each venue; returns {window: {col: result}}. cfg None = buy-and-hold."""
    out = {}
    for label, date in WINDOWS:
        cols = {"before": whatif_pooled(coins, cfg, label, date, cs_zero(), only=only), "rule": whatif_pooled(coins, cfg, label, date, cs_rule(), only=only),
                "rule2x": whatif_pooled(coins, cfg, label, date, cs_rule(2.0), only=only)}
        if cfg is None and entry_only_bh: cols["rule_entry_only"] = whatif_pooled(coins, cfg, label, date, cs_rule(), exit_=False, only=only)
        for v in venues: cols["venue:" + v["name"]] = whatif_pooled(coins, cfg, label, date, cs_fee(v["taker"]), only=only)
        out[label] = cols
    return out
