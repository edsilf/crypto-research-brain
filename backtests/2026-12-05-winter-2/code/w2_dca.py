"""WINTER-2 DCA variants (PREREG secs 3a, 3b, 8, 9): schedules, fills, pairing with M1, paired log advantage g = ln(P_M1 / P_X), controls and
book-level descriptives. OUTCOME CODE: only run on real prices through run_w2.py (guarded) or on synthetic markets (self-test). count_w2.py uses only
the schedule / eligibility / fill-existence parts (no g)."""
import wc_common as WCC
import calendar
import numpy as np, pandas as pd
import w2_signals as G
C, E, ST = WCC.C, WCC.E, WCC.ST
DAY, HR = 86400, 3600
BUDGET = 100.0                         # $ per coin per eligible month (M1 and DCA-PHASE); FIBGAP: BUDGET x g / 30.4375 per buy
MONTH_DAYS = 30.4375
A0 = 1483228800                        # 2017-01-01 00:00 UTC (FIBGAP anchor)
WARM_DAYS = 200
FILL_TOL_H = 6

def months(block):
    """[(y, m, ts_utc_month_start)] of the block: train 2017-01..2023-12, holdout 2024-01..2026-11 (PREREG sec 2)."""
    out = []
    y0, y1 = ((2017, 1), (2023, 12)) if block == "train" else ((2024, 1), (2026, 11))
    y, m = y0
    while (y, m) <= y1:
        out.append((y, m, calendar.timegm((y, m, 1, 0, 0, 0)))); m += 1
        if m == 13: y, m = y + 1, 1
    return out

def month_len(y, m): return calendar.monthrange(y, m)[1]

def first_daily(mkt, coin):
    d = mkt.native(coin, "1d"); return int(d.index[np.flatnonzero(~np.isnan(d.c.values))[0]])

def eligible_cm(mkt, coin, month_ts): return first_daily(mkt, coin) <= month_ts - WARM_DAYS * DAY

def fill(mkt, coin, t):
    """(t_fill, open) of the 1h bar at t, else the first bar within the next 6 h with volume > 0; None if none (pair dropped)."""
    a = mkt.a[coin]
    for k in range(FILL_TOL_H + 1):
        r = mkt.row(coin, t + k * HR)
        if r is not None and a["v"][r] > 0 and np.isfinite(a["o"][r]) and a["o"][r] > 0: return t + k * HR, float(a["o"][r])
    return None

def month_table(mkt, coins, block):
    """per (coin, month): eligible flag and the fill (t, price) for every UTC day of the month. Prices are looked up, nothing is scored here."""
    rows = []
    for coin in coins:
        for (y, m, mt) in months(block):
            if not eligible_cm(mkt, coin, mt): continue
            fl = [fill(mkt, coin, mt + d * DAY) for d in range(month_len(y, m))]
            rows.append(dict(coin=coin, y=y, m=m, mt=mt, fills=fl))
    return rows

def fib_instants(gap, offset=0):
    return A0 + (offset + gap * np.arange(0, 4000)) * DAY

def schedule(mkt, name, block, coins=None, delta=None, offset=0, tbl=None):
    """list of (coin, month_ts, day index 0-based) of X buys for the variant; DCA-PHASE also returns 'qualified'."""
    coins = sorted(coins or mkt.coins); tbl = tbl if tbl is not None else month_table(mkt, coins, block); out = []
    if name == "W2-A-DCA-PHASE":
        turn = {c: G.phase_turn(mkt, c, None if delta is None else delta[c]) for c in coins}
        for r in tbl:
            df, cond = turn[r["coin"]]; d, q = G.phase_day(df, cond, r["mt"]); out.append(dict(coin=r["coin"], mt=r["mt"], day=d - 1, qualified=q))
        return out, tbl
    gap = G.FIB_GAPS[name]; inst = fib_instants(gap, offset); keyed = {(r["coin"], r["mt"]): r for r in tbl}
    for r in tbl:
        nd = month_len(r["y"], r["m"]); lo, hi = r["mt"], r["mt"] + nd * DAY
        for t in inst[(inst >= lo) & (inst < hi)]:
            out.append(dict(coin=r["coin"], mt=r["mt"], day=int((t - lo) // DAY)))
    return out, tbl

def pairs(sched, tbl):
    """paired log advantage per X buy: g = ln(P_M1 / P_X); M1 = day 0 fill of the same coin-month. Missing fills drop the pair (counted)."""
    keyed = {(r["coin"], r["mt"]): r for r in tbl}; out = []; dropped = 0
    for s in sched:
        r = keyed[(s["coin"], s["mt"])]; m1 = r["fills"][0]; x = r["fills"][s["day"]]
        if m1 is None or x is None: dropped += 1; continue
        out.append(dict(coin=s["coin"], mt=s["mt"], day=s["day"], t_m1=m1[0], p_m1=m1[1], t_x=x[0], p_x=x[1], g=float(np.log(m1[1] / x[1]))))
    return pd.DataFrame(out), dropped

def cluster_t_month(g, mt):
    """cluster-robust t of mean g with clusters = calendar months (same formula as the locked stats.cluster_t)."""
    g = np.asarray(g, float); n = len(g)
    if n == 0: return dict(t=None, mean=None, se=None, n=0, n_clusters=0)
    u, inv = np.unique(np.asarray(mt), return_inverse=True); m = g.mean(); s = np.bincount(inv, weights=g - m); se = float(np.sqrt((s ** 2).sum()) / n)
    return dict(t=(float(m / se) if se > 0 else None), mean=float(m), se=se, n=n, n_clusters=int(len(u)))

def month_boot(g, mt, B=10000, rng=None):
    rng = rng or np.random.default_rng(0); g = np.asarray(g, float)
    if len(g) == 0: return dict(ci95=(None, None), n_clusters=0)
    u, inv = np.unique(np.asarray(mt), return_inverse=True); G_ = len(u); sums = np.bincount(inv, weights=g); cnt = np.bincount(inv).astype(float)
    idx = rng.integers(0, G_, size=(B, G_)); m = sums[idx].sum(axis=1) / cnt[idx].sum(axis=1)
    return dict(ci95=(float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))), n_clusters=int(G_))

def monthly_series(df, block):
    ms = [mt for (_, _, mt) in months(block)]
    if not len(df): return pd.Series(0.0, index=ms)
    return df.groupby("mt").g.mean().reindex(ms).fillna(0.0)

def summarize(df, dropped):
    if not len(df): return dict(n=0, mean=None, t=None, n_clusters=0, trade_t=None, win=None, median=None, dropped=dropped)
    ct = cluster_t_month(df.g.values, df.mt.values); x = df.g.values
    tt = float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if len(x) > 2 and x.std(ddof=1) > 0 else None
    return dict(n=int(len(x)), mean=ct["mean"], t=ct["t"], n_clusters=ct["n_clusters"], trade_t=tt, win=float((x > 0).mean()), ties_zero=int((x == 0).sum()),
                median=float(np.median(x)), dropped=dropped)

# ---------------- controls (PREREG sec 8) ----------------
def ctrl_random_day(df, tbl, rng, ndays=7):
    """each pair's X day replaced by a uniform day (DCA-PHASE: 1..7; FIBGAP: any day of its month). Returns the control mean g."""
    keyed = {(r["coin"], r["mt"]): r for r in tbl}; gs = []
    for coin, mt in zip(df.coin.values, df.mt.values):
        r = keyed[(coin, mt)]; nd = ndays or len(r["fills"]); d = int(rng.integers(0, nd)); x = r["fills"][d]
        if x is None: continue
        gs.append(np.log(r["fills"][0][1] / x[1]))
    return float(np.mean(gs)) if gs else 0.0

def ctrl_shuffle(df, tbl, rng):
    """each coin's sequence of chosen day offsets circularly shifted across its months by one random offset."""
    keyed = {(r["coin"], r["mt"]): r for r in tbl}; gs = []
    for coin, d in df.groupby("coin"):
        d = d.sort_values("mt"); n = len(d)
        if n == 0: continue
        off = int(rng.integers(1, max(n, 2))); days = np.roll(d.day.values, off)
        for mt, dd in zip(d.mt.values, days):
            r = keyed[(coin, mt)]; x = r["fills"][int(dd)]
            if x is not None: gs.append(np.log(r["fills"][0][1] / x[1]))
    return float(np.mean(gs)) if gs else 0.0

def ctrl_phase(mkt, tbl, rng):
    coins = sorted({r["coin"] for r in tbl}); dl = G.random_deltas(rng, coins, (G.W200,))
    s, _ = schedule(mkt, "W2-A-DCA-PHASE", None, coins, delta=dl, tbl=tbl); d, _ = pairs(s, tbl)
    return float(d.g.mean()) if len(d) else 0.0

def ctrl_offset(mkt, name, tbl, rng):
    gap = G.FIB_GAPS[name]; off = int(rng.integers(1, gap)); s, _ = schedule(mkt, name, None, sorted({r["coin"] for r in tbl}), offset=off, tbl=tbl)
    d, _ = pairs(s, tbl); return float(d.g.mean()) if len(d) else 0.0

def control_plan(name):
    return ["random_day", "phase_surrogate", "shuffle"] if name == "W2-A-DCA-PHASE" else ["random_day_month", "anchor_offset"]

# ---------------- book-level descriptives (no gate) ----------------
def book(mkt, buys, cost, row, t_end):
    """buys: list of (coin, t_fill, price, dollars). Buy cost = half the row RT; liquidation at the close of the last 1h bar closing <= t_end, other half.
    Returns invested, final value, net $, return on invested, TWR max drawdown and monthly Sharpe of the time-weighted daily index (UTC closes)."""
    if not buys: return dict(invested=0.0, final_value=0.0, net_usd=0.0, ret_on_invested=None, max_dd=None, sharpe_monthly=None)
    units = {}; inv = 0.0; flows = {}
    for coin, t, p, usd in sorted(buys, key=lambda z: z[1]):
        rt = cost.rt(coin, row) if row != "gross" else 0.0
        units.setdefault(coin, []).append((t, usd * (1 - 0.5 * rt) / p)); inv += usd; flows[(t // DAY) * DAY] = flows.get((t // DAY) * DAY, 0.0) + usd
    t0 = min(b[1] for b in buys) // DAY * DAY; days = np.arange(t0, t_end, DAY); V = np.zeros(len(days))
    for coin, lst in units.items():
        d1 = mkt.native(coin, "1d"); cl = d1.c.reindex(days).ffill().values; u = np.zeros(len(days))
        for t, q in lst: u[days >= (t // DAY) * DAY] += q
        V += np.nan_to_num(u * cl)
    F = np.array([flows.get(int(d), 0.0) for d in days]); prev = np.concatenate([[0.0], V[:-1]])
    with np.errstate(divide="ignore", invalid="ignore"): r = np.where(prev > 0, (V - F) / prev - 1.0, 0.0)
    idx = np.cumprod(1 + r); dd = float((idx / np.maximum.accumulate(idx) - 1).min())
    mon = pd.Series(r, index=pd.to_datetime(days, unit="s", utc=True)).add(1).resample("MS").prod().sub(1)
    sh = float(mon.mean() / mon.std(ddof=1)) if len(mon) > 2 and mon.std(ddof=1) > 0 else None
    fv = 0.0
    for coin, lst in units.items():
        a = mkt.a[coin]; i = int(np.searchsorted(a["ts"], t_end - HR, side="right")) - 1
        rt = cost.rt(coin, row) if row != "gross" else 0.0
        fv += sum(q for _, q in lst) * float(a["c"][i]) * (1 - 0.5 * rt)
    return dict(invested=inv, final_value=fv, net_usd=fv - inv, ret_on_invested=(fv / inv - 1) if inv > 0 else None, max_dd=dd, sharpe_monthly=sh)

def buys_of(name, df, use_m1=False):
    if not len(df): return []
    if use_m1:
        d = df.drop_duplicates(["coin", "mt"]); return [(c, int(t), float(p), BUDGET) for c, t, p in zip(d.coin, d.t_m1, d.p_m1)]
    usd = BUDGET if name == "W2-A-DCA-PHASE" else BUDGET * G.FIB_GAPS[name] / MONTH_DAYS
    return [(c, int(t), float(p), usd) for c, t, p in zip(df.coin, df.t_x, df.p_x)]

def block_end(block): return calendar.timegm((2024, 1, 1, 0, 0, 0)) if block == "train" else calendar.timegm((2026, 12, 1, 0, 0, 0))

def run_variant(mkt, name, block, cost, rng_for, draws=1000, rows=("pf",), coins=None, bootB=10000):
    """paired statistics + controls + book descriptives for one DCA variant and block."""
    coins = sorted(coins or mkt.coins)
    s, tbl = schedule(mkt, name, block, coins); df, dropped = pairs(s, tbl)
    res = dict(variant=name, block=block, unit="paired buy vs M1", stats=summarize(df, dropped), primary=control_plan(name)[0])
    if name == "W2-A-DCA-PHASE" and s: res["share_qualified"] = float(np.mean([x["qualified"] for x in s])); res["n_months_qualified"] = int(sum(x["qualified"] for x in s))
    res["monthly_mean_g"] = monthly_series(df, block)
    sub = df[df.coin.isin(["BTC", "ETH", "SOL"])] if len(df) else df
    res["BTC_ETH_SOL"] = summarize(sub, 0)
    obs = res["stats"]["mean"]; ctrl = {}
    for ci, c in enumerate(control_plan(name)):
        rr = rng_for({"random_day": 1, "random_day_month": 1, "phase_surrogate": 4, "shuffle": 3, "anchor_offset": 3}[c]); v = []
        for _ in range(draws if len(df) else 0):
            if c == "random_day": v.append(ctrl_random_day(df, tbl, rr, 7))
            elif c == "random_day_month": v.append(ctrl_random_day(df, tbl, rr, None))
            elif c == "shuffle": v.append(ctrl_shuffle(df, tbl, rr))
            elif c == "phase_surrogate": v.append(ctrl_phase(mkt, tbl, rr))
            elif c == "anchor_offset": v.append(ctrl_offset(mkt, name, tbl, rr))
        ctrl[c] = v
    res["ctrl_ps"] = {k: ST.perm_p(obs, v) for k, v in ctrl.items()}; res["ctrl_means"] = {k: (float(np.mean(v)) if v else None) for k, v in ctrl.items()}
    res["bootstrap"] = month_boot(df.g.values, df.mt.values, bootB, rng_for(5)) if len(df) else None
    te = block_end(block); res["book"] = {}
    for row in rows:
        x = book(mkt, buys_of(name, df), cost, row, te); m = book(mkt, buys_of(name, df, use_m1=True), cost, row, te)
        res["book"][row] = dict(X=x, M1=m, delta_ret_on_invested=(x["ret_on_invested"] - m["ret_on_invested"]) if x["ret_on_invested"] is not None and m["ret_on_invested"] is not None else None)
    res["pairs"] = df
    return res
