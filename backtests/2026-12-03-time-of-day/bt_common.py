"""Shared helpers for the 2026-12-03 timing backtests (identical copy lives in each test folder).
Conventions
- Costs: FEE_BPS=10 and SLIP_BPS=5 charged on EVERY fill (entry and exit) => 15 bps per fill, 30 bps per round trip.
- Long trade net return  = (exit/entry) * (1-c)/(1+c) - 1 ; short = (1-c) - (exit/entry)*(1+c), c=0.0015, per unit of entry notional.
- Equity: 100% of equity per trade, trades are sequential/non-overlapping, closed-trade equity, sampled at each UTC day end.
- Sharpe: mean/std of daily equity returns (zero-return days included) * sqrt(365).  t-stat: mean(trade net ret)/(std/sqrt(n)).
- Max drawdown: peak-to-trough on the daily closed-trade equity curve.
- Random-entry baseline: n random entry slots (n = trade count, same holding period, same direction rule) drawn from the same segment,
  N_SIM draws (uniform, with replacement); permutation p = (1 + #(sim mean net ret >= observed mean net ret)) / (1 + N_SIM).
"""
import math, datetime as dt
import numpy as np

FEE_BPS, SLIP_BPS = 10.0, 5.0
C = (FEE_BPS + SLIP_BPS) / 1e4
N_SIM = 5000
SEED = 20261203

def long_net(entry, exit_, c=C):
    return (exit_ / entry) * (1 - c) / (1 + c) - 1

def short_net(entry, exit_, c=C):
    return (1 - c) - (exit_ / entry) * (1 + c)

def tstat(x):
    x = np.asarray(x, float); n = len(x)
    if n < 2: return None
    sd = x.std(ddof=1)
    return None if sd == 0 else float(x.mean() / (sd / math.sqrt(n)))

def norm_p(t):
    """two-sided normal-approx p-value (large n)."""
    return math.erfc(abs(t) / math.sqrt(2))

def daily_equity(times, rets, start, end, init=1.0):
    """times: list of datetime (trade exit), rets: net returns. Returns list of (date, equity) for each UTC day from start..end."""
    days = []
    d = start.date(); last = end.date()
    ev = sorted(zip(times, rets)); i = 0; eq = init
    while d <= last:
        day_end = dt.datetime(d.year, d.month, d.day, tzinfo=dt.timezone.utc) + dt.timedelta(days=1)
        while i < len(ev) and ev[i][0] < day_end:
            eq *= (1 + ev[i][1]); i += 1
        days.append((d.isoformat(), eq)); d += dt.timedelta(days=1)
    return days

def curve_stats(curve):
    v = np.array([x[1] for x in curve], float)
    if len(v) < 3: return dict(sharpe=None, max_dd_pct=None)
    r = v[1:] / v[:-1] - 1
    sd = r.std(ddof=1)
    sharpe = float(r.mean() / sd * math.sqrt(365)) if sd > 0 else None
    peak = np.maximum.accumulate(v); dd = (v / peak - 1).min()
    return dict(sharpe=sharpe, max_dd_pct=float(dd * 100))

def summarize(times_exit, rets, start, end, label=""):
    """Full metric dict for a list of net trade returns (chronological)."""
    rets = list(rets); n = len(rets)
    if n == 0:
        return dict(label=label, trades=0, win_rate=None, total_return_pct=0.0, mean_net_bps=None, t_stat=None, sharpe=None, max_dd_pct=0.0, curve=daily_equity([], [], start, end))
    curve = daily_equity(times_exit, rets, start, end)
    cs = curve_stats(curve)
    tot = float(np.prod(1 + np.array(rets)) - 1)
    return dict(label=label, trades=n, win_rate=float(np.mean(np.array(rets) > 0)), total_return_pct=tot * 100,
                mean_net_bps=float(np.mean(rets) * 1e4), t_stat=tstat(rets), sharpe=cs["sharpe"], max_dd_pct=cs["max_dd_pct"], curve=curve)

def buy_hold(open_first, close_series_daily, start, end):
    """close_series_daily: list of (date_iso, close). One round trip of costs (long)."""
    first = open_first
    curve = []; 
    for d, cl in close_series_daily:
        curve.append((d, long_net(first, cl) + 1))
    cs = curve_stats(curve)
    tot = curve[-1][1] - 1
    return dict(total_return_pct=tot * 100, sharpe=cs["sharpe"], max_dd_pct=cs["max_dd_pct"], curve=curve)

def random_baseline(pool_returns, n, rng, n_sim=N_SIM):
    """pool_returns: array of net returns of every eligible random-entry slot (same holding/direction rule).
    Returns (sim_means, sim_totals) for n draws without replacement."""
    pool = np.asarray(pool_returns, float); pool = pool[~np.isnan(pool)]
    idx = rng.integers(0, len(pool), size=(n_sim, n))   # uniform draws with replacement from eligible slots
    sims = pool[idx]
    return sims.mean(axis=1), np.prod(1 + sims, axis=1) - 1

def perm_p(obs_mean, sim_means):
    return float((1 + np.sum(sim_means >= obs_mean)) / (1 + len(sim_means)))

def fmt(x, d=2, pct=False):
    if x is None or (isinstance(x, float) and (math.isnan(x))): return "not measured"
    return f"{x:.{d}f}" + ("%" if pct else "")

def block_boot_mean_ci(x, block=1, n=2000, rng=None, alpha=0.05):
    rng = rng or np.random.default_rng(SEED)
    x = np.asarray(x, float); L = len(x)
    if L == 0: return (None, None)
    nb = int(math.ceil(L / block)); starts = rng.integers(0, max(1, L - block + 1), size=(n, nb))
    means = np.array([np.concatenate([x[s:s + block] for s in row])[:L].mean() for row in starts])
    return float(np.quantile(means, alpha / 2)), float(np.quantile(means, 1 - alpha / 2))
