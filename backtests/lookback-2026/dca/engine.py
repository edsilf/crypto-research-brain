"""DCA engine (PLAN-2026-12-04-1232-DCA.md + amendments 1–2). PAPER/BACKTEST ONLY.
Fill: OPEN of the Coinbase 1h bar whose open time equals the scheduled buy instant."""
from __future__ import annotations
import hashlib, math, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
import lookback as L
DEN = L.DEN; UTC = timezone.utc; H = L.H; BANK = 1000.0
ASSETS = ("BTC", "ETH", "SOL")
DOW = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")  # Monday=0

def load_px():
    out = {}
    for sym in ASSETS:
        d = L.load("1h", sym)
        if d is None or not len(d):
            raise SystemExit(f"missing 1h data for {sym}")
        d = d.sort_values("ts").drop_duplicates("ts")
        ts = d.ts.values.astype(np.int64)
        out[sym] = dict(ts=ts, o=d.o.values.astype(float), c=d.c.values.astype(float),
                        omap={int(t): float(o) for t, o in zip(ts, d.o)},
                        cmap={int(t): float(c) for t, c in zip(ts, d.c)})
    return out

def last_close_px(px, sym, end):
    ts = px[sym]["ts"]; c = px[sym]["c"]
    k = int(np.searchsorted(ts, end - H, side="right") - 1)
    if k < 0: return None, None
    return int(ts[k]) + H, float(c[k])

def first_utc(start, weekday, hour, minute=0):
    dt = datetime.fromtimestamp(start, UTC)
    cand = dt.replace(minute=minute, second=0, microsecond=0)
    if cand.hour != hour or cand < dt:
        cand = cand.replace(hour=hour)
        if cand < dt:
            cand += timedelta(days=1)
    # weekday: Monday=0
    add = (weekday - cand.weekday()) % 7
    cand = cand + timedelta(days=add)
    if cand.timestamp() < start:
        cand += timedelta(days=7)
    return int(cand.replace(hour=hour, minute=minute, second=0, microsecond=0).timestamp())

def first_denver(start, weekday, hour):
    dt = datetime.fromtimestamp(start, DEN)
    cand = dt.replace(hour=hour, minute=0, second=0, microsecond=0)
    if cand < dt:
        cand += timedelta(days=1)
    add = (weekday - cand.weekday()) % 7
    cand = (cand + timedelta(days=add)).replace(hour=hour, minute=0, second=0, microsecond=0)
    if cand.timestamp() < start:
        cand = (cand + timedelta(days=7)).replace(hour=hour, minute=0, second=0, microsecond=0)
    return int(cand.timestamp())

def every_n_days_utc(t0, end, n=14):
    t = t0; step = n * 86400
    while t < end:
        yield t; t += step

def every_n_days_denver(t0, end, n=14, hour=1):
    d = datetime.fromtimestamp(t0, DEN)
    while True:
        ts = int(d.replace(hour=hour, minute=0, second=0, microsecond=0).timestamp())
        if ts >= end: break
        if ts >= t0:
            yield ts
        d = (d + timedelta(days=n)).replace(hour=hour, minute=0, second=0, microsecond=0)

def month_starts_denver(start, end, day, hour=1):
    d0 = datetime.fromtimestamp(start, DEN)
    y, m = d0.year, d0.month
    while True:
        try:
            cand = datetime(y, m, day, hour, 0, tzinfo=DEN)
        except ValueError:
            y, m = (y + 1, 1) if m == 12 else (y, m + 1); continue
        ts = int(cand.timestamp())
        if ts >= end: break
        if ts >= start:
            yield ts
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)

def month_starts_utc(start, end, day, hour):
    d0 = datetime.fromtimestamp(start, UTC)
    y, m = d0.year, d0.month
    while True:
        try:
            cand = datetime(y, m, day, hour, 0, tzinfo=UTC)
        except ValueError:
            y, m = (y + 1, 1) if m == 12 else (y, m + 1); continue
        ts = int(cand.timestamp())
        if ts >= end: break
        if ts >= start:
            yield ts
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)

# ---- grid buy lists ----
def buys_biweekly(start, end, dow, hour_utc, K):
    t0 = first_utc(start, dow, hour_utc)
    space = (14 * 86400) / K
    out = []
    for a in every_n_days_utc(t0, end, 14):
        for j in range(K):
            t = int(a + j * space)
            if start <= t < end and t < a + 14 * 86400:
                out.append(t)
    return out

def _next_month_utc(ts, monthday, hour_utc):
    dt = datetime.fromtimestamp(ts, UTC)
    y, m = (dt.year + 1, 1) if dt.month == 12 else (dt.year, dt.month + 1)
    while True:
        try:
            return int(datetime(y, m, monthday, hour_utc, 0, tzinfo=UTC).timestamp())
        except ValueError:
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)

def buys_monthly(start, end, monthday, hour_utc, K):
    """K buys equally spaced in each interval from this month's (day, hour UTC) to the next month's same slot (same pattern as buys_biweekly)."""
    out = []
    anchors = list(month_starts_utc(start, end, monthday, hour_utc))
    if not anchors:
        return out
    # include a trailing interval start after the last in-window anchor so the last month still gets K slots
    ends = anchors[1:] + [_next_month_utc(anchors[-1], monthday, hour_utc)]
    for a, b in zip(anchors, ends):
        space = (b - a) / K
        for j in range(K):
            t = int(a + j * space)
            if start <= t < end and t < b:
                out.append(t)
    return out

def buys_B1(start, end):
    t0 = first_denver(start, 4, 1)  # Friday=4, 01:00 Denver
    return list(every_n_days_denver(t0, end, 14, 1))

def buys_B1u(start, end):
    t0 = first_utc(start, 4, 8)
    return list(every_n_days_utc(t0, end, 14))

def buys_B2(start, end):
    t0 = first_utc(start, 0, 0)  # Monday 00:00 UTC
    out = []
    for mon in every_n_days_utc(t0, end, 14):
        if start <= mon < end:
            out.append(mon)
        # Friday 01:00 Denver of the same calendar week as that Monday
        md = datetime.fromtimestamp(mon, UTC)  # a Monday
        # Friday of that week is Monday+4 days, 01:00 Denver
        fri_date = (md + timedelta(days=4)).date()
        fri = int(datetime(fri_date.year, fri_date.month, fri_date.day, 1, 0, tzinfo=DEN).timestamp())
        if start <= fri < end:
            out.append(fri)
    return sorted(set(out))

def buys_C0(start, end):
    t0 = first_utc(start, 2, 13)  # Wednesday 13:00 UTC
    return list(every_n_days_utc(t0, end, 14))

def buys_M1(start, end):
    return list(month_starts_denver(start, end, 1, 1))

def buys_M2(start, end):
    return sorted(list(month_starts_denver(start, end, 1, 1)) + list(month_starts_denver(start, end, 15, 1)))

PRIORS = {
    "B1": buys_B1, "B1u": buys_B1u, "B2": buys_B2, "C0": buys_C0, "M1": buys_M1, "M2": buys_M2,
}

def rng(seed_s):
    h = hashlib.sha256(seed_s.encode()).digest()
    return np.random.RandomState(int.from_bytes(h[:8], "big") % (2**32))

def random_buys_like(buy_ts, start, end, interval_s, K, seed_s):
    """K random day/hour slots in each interval of length interval_s starting at the same anchors."""
    if not buy_ts:
        return []
    # recover anchors: first buy of each cycle (buys are sorted)
    r = rng(seed_s)
    # infer anchors as every interval_s from first scheduled cycle start
    # For monthly, interval length varies — caller should pass a list of (anchor, next_anchor, K)
    return None  # used via random_in_intervals

def random_in_intervals(intervals, K, start, end, seed_s):
    """intervals: list of (a, b) half-open. K random UTC hour-aligned instants in [a,b) ∩ [start,end)."""
    r = rng(seed_s)
    out = []
    for a, b in intervals:
        a2, b2 = max(a, start), min(b, end)
        # candidate hours
        h0 = int(math.ceil(a2 / 3600) * 3600)
        hours = list(range(h0, b2, 3600))
        if not hours:
            continue
        pick = r.choice(hours, size=min(K, len(hours)), replace=False)
        out.extend(int(x) for x in sorted(pick))
    return out

def biweekly_intervals(start, end, t0):
    return [(a, a + 14 * 86400) for a in every_n_days_utc(t0, end, 14)]

def monthly_intervals_utc(start, end, monthday, hour):
    anchors = list(month_starts_utc(start, end, monthday, hour))
    out = []
    for a in anchors:
        dt = datetime.fromtimestamp(a, UTC)
        nxt = datetime(dt.year + 1, 1, 1, tzinfo=UTC) if dt.month == 12 else datetime(dt.year, dt.month + 1, 1, tzinfo=UTC)
        out.append((a, int(nxt.timestamp())))
    return out

def denver_month_intervals(start, end):
    """Calendar months overlapping [start, end), marked at 01:00 Denver on the 1st (or start)."""
    d0 = datetime.fromtimestamp(start, DEN)
    y, m = d0.year, d0.month
    out = []
    while True:
        a = int(datetime(y, m, 1, 0, 0, tzinfo=DEN).timestamp())
        y2, m2 = (y + 1, 1) if m == 12 else (y, m + 1)
        b = int(datetime(y2, m2, 1, 0, 0, tzinfo=DEN).timestamp())
        if a >= end: break
        if b > start:
            out.append((max(a, start), min(b, end)))
        y, m = y2, m2
        if a >= end: break
    return out

def simulate(px, buy_ts, asset, start, end, row):
    buy_ts = [int(t) for t in buy_ts if start <= int(t) < end]
    N = len(buy_ts)
    if N == 0:
        return None
    per = BANK / N
    syms = ASSETS if asset == "basket" else (asset,)
    share = 1.0 / len(syms)
    cash = BANK
    units = {s: 0.0 for s in syms}
    cost = 0.0
    n_filled = 0; n_skip = 0
    for t in buy_ts:
        for s in syms:
            o = px[s]["omap"].get(t)
            if o is None:
                n_skip += 1; continue
            r = L.rt_frac(s, row)
            notional = per * share / (1 + r / 2)  # reserve entry fee from this slice
            entry_cost = notional * r / 2
            units[s] += notional / o
            cash -= notional + entry_cost
            cost += entry_cost
            n_filled += 1
    # daily marks
    daily = []
    day = datetime.fromtimestamp(start, DEN).date()
    end_day = datetime.fromtimestamp(end, DEN).date()
    # pre-extract close series
    arr = {s: (px[s]["ts"], px[s]["c"]) for s in syms}
    # running inventory is constant between buys except we need marks after all buys for simplicity:
    # mark using final units is WRONG for intra-window DD. Need incremental units.
    # Re-simulate marks by walking buys + days together.
    return _simulate_with_marks(px, buy_ts, asset, start, end, row)

def _simulate_with_marks(px, buy_ts, asset, start, end, row):
    buy_ts = sorted(int(t) for t in buy_ts if start <= int(t) < end)
    N = len(buy_ts)
    if N == 0:
        return None
    per = BANK / N
    syms = ASSETS if asset == "basket" else (asset,)
    share = 1.0 / len(syms)
    cash = BANK
    units = {s: 0.0 for s in syms}
    cost_entry = 0.0
    n_filled = 0; n_skip = 0
    # buy pointer
    bi = 0
    daily = []
    day = datetime.fromtimestamp(start, DEN).date()
    end_day = datetime.fromtimestamp(end, DEN).date()

    def equity_at(mark_ts):
        eq = cash
        for s in syms:
            ts, c = px[s]["ts"], px[s]["c"]
            k = int(np.searchsorted(ts, mark_ts - H, side="right") - 1)
            if k >= 0 and units[s]:
                eq += units[s] * float(c[k])
        return eq

    def do_buys_upto(tcut):
        nonlocal bi, cash, cost_entry, n_filled, n_skip
        while bi < N and buy_ts[bi] < tcut:
            t = buy_ts[bi]; bi += 1
            for s in syms:
                o = px[s]["omap"].get(t)
                if o is None:
                    n_skip += 1; continue
                r = L.rt_frac(s, row)
                notional = per * share / (1 + r / 2)
                entry_cost = notional * r / 2
                units[s] += notional / o
                cash -= notional + entry_cost
                cost_entry += entry_cost
                n_filled += 1

    while day < end_day:
        day = day + timedelta(days=1)
        mark_ts = int(datetime(day.year, day.month, day.day, tzinfo=DEN).timestamp())
        if mark_ts <= start or mark_ts > end:
            continue
        do_buys_upto(mark_ts)
        daily.append((mark_ts, equity_at(mark_ts)))
    do_buys_upto(end)
    # sell
    gross = 0.0; exit_cost = 0.0; eq_end = cash
    legs = []
    for s in syms:
        t1, px1 = last_close_px(px, s, end)
        if t1 is None or units[s] == 0:
            continue
        exit_notional = units[s] * px1
        r = L.rt_frac(s, row)
        xc = exit_notional * r / 2
        # gross vs sum of entry notionals is messy with many buys; use end value - capital deployed
        eq_end += exit_notional - xc
        exit_cost += xc
        legs.append(dict(asset=s, end_px=px1, units=units[s], exit_notional=exit_notional))
    net = eq_end - BANK
    # fees = entry + exit; gross = net + fees
    fees = cost_entry + exit_cost
    gross = net + fees
    a = np.array([BANK] + [e for _, e in daily[:-1]] + [eq_end] if daily else [BANK, eq_end], dtype=float)
    if daily:
        if daily[-1][0] == end:
            daily[-1] = (end, eq_end)
        else:
            daily.append((end, eq_end))
        a = np.array([BANK] + [e for _, e in daily], dtype=float)
    peak = np.maximum.accumulate(a)
    mdd = float(((a - peak) / peak).min() * 100)
    rret = a[1:] / a[:-1] - 1
    sharpe = float(rret.mean() / rret.std(ddof=1) * math.sqrt(365)) if len(rret) > 2 and rret.std(ddof=1) > 0 else None
    return dict(n_scheduled=N, n_filled=n_filled, n_skipped=n_skip, net_usd=round(net, 6),
                gross_usd=round(gross, 6), cost_usd=round(fees, 6),
                equity_start=BANK, equity_end=round(eq_end, 6),
                equity_change_pct=round((eq_end / BANK - 1) * 100, 4),
                max_dd_pct=round(mdd, 4),
                sharpe=(round(sharpe, 4) if sharpe is not None else None),
                first_buy_mst=L.iso(buy_ts[0]) if buy_ts else None,
                last_buy_mst=L.iso(buy_ts[-1]) if buy_ts else None,
                n_daily=len(daily), daily=daily)


def simulate_net(px, buy_ts, asset, start, end, row):
    """End net $ only (no daily path). Used for the 1,000-draw permutation."""
    buy_ts = [int(t) for t in buy_ts if start <= int(t) < end]
    N = len(buy_ts)
    if N == 0:
        return None
    per = BANK / N
    syms = ASSETS if asset == "basket" else (asset,)
    share = 1.0 / len(syms)
    cash = BANK
    units = {s: 0.0 for s in syms}
    cost_entry = 0.0
    for t in buy_ts:
        for s in syms:
            o = px[s]["omap"].get(t)
            if o is None:
                continue
            r = L.rt_frac(s, row)
            notional = per * share / (1 + r / 2)
            entry_cost = notional * r / 2
            units[s] += notional / o
            cash -= notional + entry_cost
            cost_entry += entry_cost
    eq = cash
    for s in syms:
        t1, px1 = last_close_px(px, s, end)
        if t1 is None or units[s] == 0:
            continue
        exit_notional = units[s] * px1
        eq += exit_notional - exit_notional * L.rt_frac(s, row) / 2
    return eq - BANK

def holm(ps):
    items = sorted([(p if p is not None else 1.0, k) for k, p in ps.items()])
    m = len(items); out = {}; run = 0.0
    for i, (p, k) in enumerate(items):
        run = max(run, min(1.0, (m - i) * p)); out[k] = run
    return out

def p_one(n_ge, n, plus=True):
    if plus:
        return (n_ge + 1) / (n + 1)
    return n_ge / n if n else 1.0
