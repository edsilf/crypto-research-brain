"""Buy-and-hold benchmarks (PLAN-2026-12-04-1230-BH-FEE-V4.md). PAPER/BACKTEST ONLY.
Buy at first Coinbase 1h open >= start; sell at last 1h close <= end. Costs: 2326 Kraken-primary."""
import sys, json, math
from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
import lookback as L
DEN = L.DEN; H = L.H; D = L.D; BANK = 1000.0
ASSETS = ("BTC", "ETH", "SOL")

def bars(sym):
    d = L.load("1h", sym)
    if d is None or not len(d): return None
    return d.sort_values("ts").drop_duplicates("ts").reset_index(drop=True)

def first_open(d, start):
    x = d[d.ts >= start]
    return None if not len(x) else x.iloc[0]

def last_close(d, end):
    # last bar that CLOSES at or before end (bar close = ts+H)
    x = d[d.ts + H <= end]
    return None if not len(x) else x.iloc[-1]

def rt(sym, row):
    return L.rt_frac(sym, row)

def book_one(sym, start, end, row):
    d = bars(sym)
    if d is None: return None
    b0 = first_open(d, start); b1 = last_close(d, end)
    if b0 is None or b1 is None or int(b1.ts) < int(b0.ts): return None
    px0 = float(b0.o); t0 = int(b0.ts)
    px1 = float(b1.c); t1 = int(b1.ts) + H
    r = rt(sym, row)
    # Reserve the entry fee from the $1,000 so cash is not negative: invest BANK / (1 + r/2)
    notional = BANK / (1 + r / 2)
    units = notional / px0
    entry_cost = notional * r / 2
    cash = BANK - notional - entry_cost  # ~0
    # daily marks at Denver day-end
    daily = []
    ts_arr = d.ts.values.astype(np.int64)
    c_arr = d.c.values.astype(float)
    # Walk civil Denver dates (do not add 86400s: DST fall-back would stall the loop).
    day = datetime.fromtimestamp(start, DEN).date()
    end_day = datetime.fromtimestamp(end, DEN).date()
    while day < end_day:
        day = day + timedelta(days=1)
        mark_ts = int(datetime(day.year, day.month, day.day, tzinfo=DEN).timestamp())
        if mark_ts <= start or mark_ts > end: continue
        k = int(np.searchsorted(ts_arr, mark_ts - H, side="right") - 1)
        if k < 0: continue
        eq = cash + units * float(c_arr[k])
        daily.append((mark_ts, eq))
    # sell
    exit_notional = units * px1
    total_cost = (notional + exit_notional) / 2 * r
    net = (exit_notional - notional) - total_cost
    eq_end = cash + exit_notional - (total_cost - entry_cost)
    # append/replace last daily point at end with after-cost equity
    if daily and daily[-1][0] == end:
        daily[-1] = (end, eq_end)
    else:
        daily.append((end, eq_end))
    # stats
    series = [BANK] + [e for _, e in daily]
    a = np.array(series, dtype=float)
    peak = np.maximum.accumulate(a)
    mdd = float(((a - peak) / peak).min() * 100)
    rret = a[1:] / a[:-1] - 1
    sharpe = float(rret.mean() / rret.std(ddof=1) * math.sqrt(365)) if len(rret) > 2 and rret.std(ddof=1) > 0 else None
    return dict(
        asset=sym, row=row,
        start_bar_open_mst=L.iso(t0), start_px=px0,
        end_bar_close_mst=L.iso(t1), end_px=px1,
        units=units, notional_entry=round(notional, 6),
        rt=r, cost_usd=round(total_cost, 6),
        gross_usd=round(exit_notional - notional, 6),
        net_usd=round(net, 6),
        equity_start=BANK, equity_end=round(eq_end, 6),
        equity_change_pct=round((eq_end / BANK - 1) * 100, 4),
        max_dd_pct=round(mdd, 4),
        sharpe=(round(sharpe, 4) if sharpe is not None else None),
        n_daily=len(daily),
        daily=daily,
    )

def book_basket(start, end, row):
    legs = []
    # allocate 1/3 of $1000 to each leg, each reserving its own entry fee from its slice
    slice_cash = BANK / 3
    held = []
    for sym in ASSETS:
        d = bars(sym)
        if d is None: return None
        b0 = first_open(d, start); b1 = last_close(d, end)
        if b0 is None or b1 is None: return None
        r = rt(sym, row)
        notional = slice_cash / (1 + r / 2)
        units = notional / float(b0.o)
        entry_cost = notional * r / 2
        held.append(dict(sym=sym, d=d, b0=b0, b1=b1, r=r, notional=notional, units=units, entry_cost=entry_cost,
                         cash=slice_cash - notional - entry_cost))
    daily = []
    arrays = {h["sym"]: (h["d"].ts.values.astype(np.int64), h["d"].c.values.astype(float)) for h in held}
    day = datetime.fromtimestamp(start, DEN).date()
    end_day = datetime.fromtimestamp(end, DEN).date()
    while day < end_day:
        day = day + timedelta(days=1)
        mark_ts = int(datetime(day.year, day.month, day.day, tzinfo=DEN).timestamp())
        if mark_ts <= start or mark_ts > end: continue
        eq = 0.0
        for h in held:
            ts_arr, c_arr = arrays[h["sym"]]
            k = int(np.searchsorted(ts_arr, mark_ts - H, side="right") - 1)
            if k < 0: return None
            eq += h["cash"] + h["units"] * float(c_arr[k])
        daily.append((mark_ts, eq))
    net = 0.0; gross = 0.0; cost = 0.0; eq_end = 0.0
    legs_out = []
    for h in held:
        px1 = float(h["b1"].c)
        exit_notional = h["units"] * px1
        total_cost = (h["notional"] + exit_notional) / 2 * h["r"]
        g = exit_notional - h["notional"]
        n = g - total_cost
        e = h["cash"] + exit_notional - (total_cost - h["entry_cost"])
        net += n; gross += g; cost += total_cost; eq_end += e
        legs_out.append(dict(asset=h["sym"], start_bar_open_mst=L.iso(int(h["b0"].ts)), start_px=float(h["b0"].o),
                             end_bar_close_mst=L.iso(int(h["b1"].ts) + H), end_px=px1,
                             notional_entry=round(h["notional"], 6), rt=h["r"], gross_usd=round(g, 6),
                             cost_usd=round(total_cost, 6), net_usd=round(n, 6)))
    if daily and daily[-1][0] == end: daily[-1] = (end, eq_end)
    else: daily.append((end, eq_end))
    a = np.array([BANK] + [e for _, e in daily], dtype=float)
    peak = np.maximum.accumulate(a)
    mdd = float(((a - peak) / peak).min() * 100)
    rret = a[1:] / a[:-1] - 1
    sharpe = float(rret.mean() / rret.std(ddof=1) * math.sqrt(365)) if len(rret) > 2 and rret.std(ddof=1) > 0 else None
    return dict(asset="BTC_ETH_SOL_ew", row=row, legs=legs_out,
                start_bar_open_mst=min(x["start_bar_open_mst"] for x in legs_out),
                end_bar_close_mst=max(x["end_bar_close_mst"] for x in legs_out),
                cost_usd=round(cost, 6), gross_usd=round(gross, 6), net_usd=round(net, 6),
                equity_start=BANK, equity_end=round(eq_end, 6),
                equity_change_pct=round((eq_end / BANK - 1) * 100, 4),
                max_dd_pct=round(mdd, 4), sharpe=(round(sharpe, 4) if sharpe is not None else None),
                n_daily=len(daily), daily=daily)

WINDOWS = None  # filled by runner from latest_end
