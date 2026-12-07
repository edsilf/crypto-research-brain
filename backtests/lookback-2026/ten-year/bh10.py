"""Generic lump-sum buy-and-hold (Amendment 5; same method as benchmarks/bh.py, any basket). PAPER/BACKTEST ONLY.
Buy at OPEN of first 1h bar >= start (placeholder bars skipped), sell at CLOSE of last 1h bar closing <= end. Each leg gets BANK/n and reserves its own entry fee."""
import math
from datetime import datetime, timedelta
import numpy as np
import lookback as L
BANK = 1000.0; H = L.H; DEN = L.DEN
_cache = {}
def bars(sym):
    if sym not in _cache:
        d = L.load("1h", sym)
        if d is not None and "placeholder" in d: d = d.assign(placeholder=d.placeholder.astype(bool))
        _cache[sym] = d.reset_index(drop=True) if d is not None else None
    return _cache[sym]
def book(syms, start, end, row):
    n = len(syms); held = []
    for s in syms:
        d = bars(s)
        if d is None: return None
        x = d[(d.ts >= start)]
        if "placeholder" in x: x = x[~x.placeholder]
        y = d[d.ts + H <= end]
        if not len(x) or not len(y) or int(y.ts.iloc[-1]) < int(x.ts.iloc[0]): return None
        b0, b1 = x.iloc[0], y.iloc[-1]; r = L.rt_frac(s, row); sl = BANK / n
        notional = sl / (1 + r / 2)
        held.append(dict(sym=s, ts=d.ts.values.astype(np.int64), c=d.c.values.astype(float), b0=b0, b1=b1, r=r, notional=notional,
                         units=notional / float(b0.o), entry_cost=notional * r / 2, cash=sl - notional - notional * r / 2))
    daily = []; day = datetime.fromtimestamp(start, DEN).date(); end_day = datetime.fromtimestamp(end, DEN).date()
    while day < end_day:
        day = day + timedelta(days=1); mk = int(datetime(day.year, day.month, day.day, tzinfo=DEN).timestamp())
        if mk <= start or mk > end: continue
        eq = 0.0
        for h in held:
            k = int(np.searchsorted(h["ts"], mk - H, side="right") - 1)
            eq += h["cash"] + (h["units"] * float(h["c"][k]) if k >= 0 and h["ts"][k] >= int(h["b0"].ts) else h["notional"])
        daily.append((mk, eq))
    net = gross = cost = eq_end = 0.0; legs = []
    for h in held:
        px1 = float(h["b1"].c); xn = h["units"] * px1; tc = (h["notional"] + xn) / 2 * h["r"]; g = xn - h["notional"]
        net += g - tc; gross += g; cost += tc; eq_end += h["cash"] + xn - (tc - h["entry_cost"])
        legs.append(dict(asset=h["sym"], start_bar_open_mst=L.iso(int(h["b0"].ts)), start_px=float(h["b0"].o),
                         end_bar_close_mst=L.iso(int(h["b1"].ts) + H), end_px=px1, net_usd=round(g - tc, 6)))
    if daily and daily[-1][0] == end: daily[-1] = (end, eq_end)
    else: daily.append((end, eq_end))
    a = np.array([BANK] + [e for _, e in daily]); pk = np.maximum.accumulate(a); r_ = a[1:] / a[:-1] - 1
    sh = float(r_.mean() / r_.std(ddof=1) * math.sqrt(365)) if len(r_) > 2 and r_.std(ddof=1) > 0 else None
    return dict(assets="+".join(syms), row=row, legs=legs, start_bar_open_mst=legs[0]["start_bar_open_mst"], end_bar_close_mst=legs[0]["end_bar_close_mst"],
                cost_usd=round(cost, 6), gross_usd=round(gross, 6), net_usd=round(net, 6), equity_start=BANK, equity_end=round(eq_end, 6),
                equity_change_pct=round((eq_end / BANK - 1) * 100, 4), max_dd_pct=round(float(((a - pk) / pk).min() * 100), 4),
                sharpe=(round(sh, 4) if sh is not None else None), n_scheduled=1, n_filled=1, n_daily=len(daily), daily=daily)
