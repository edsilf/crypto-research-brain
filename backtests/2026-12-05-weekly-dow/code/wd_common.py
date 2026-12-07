"""WEEKLY-DOW common module (PREREG secs 2-6). BACKTEST ONLY. Pure functions plus the data loader; nothing here runs on real prices unless run_wd.py
(guarded) or count_wd.py (counts only, after the PREREG row) calls it. Definitions of M1, M2, B1 (biweekly Friday), the $1,000-per-window basis, fills,
skips, daily marks, liquidation and Kraken cost rows are COPIES of the M-0008 study code (lookback-2026/dca/engine.py sha eb29f946..., lookback-2026/lookback.py
rt_frac, ten-year/dca/run_dca10.py, ten-year/bh10.py); parity with engine.py is tested in the self-test."""
import sys, os, re, math, hashlib, calendar
from pathlib import Path
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
sys.dont_write_bytecode = True
import numpy as np, pandas as pd

CODE = Path(__file__).resolve().parent; BASE = CODE.parent; BT = BASE.parent; BRAIN = BT.parent
DEN = ZoneInfo("America/Denver"); UTC = timezone.utc; H = 3600; DAY = 86400
COINS = ("BTC", "ETH", "SOL")
DOW = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")        # Monday = 0 (Denver local date)
BANK = 1000.0
def den(y, m, d): return int(datetime(y, m, d, tzinfo=DEN).timestamp())
RS = den(2017, 1, 1)                  # 1483254000 = 2017-01-01 00:00 MST
END = 1796367600                      # 2026-12-04 00:00 MST (= 07:00 UTC): the M-0008 latest_end() on the Dec 4 2026 23:14 MST snapshot
SPLIT = 1704128400                    # 2024-01-01 17:00 UTC (M-0008 Amendment 4 fixed split)
WINDOWS = {"block_A": (RS, SPLIT), "block_B": (SPLIT, END), "ten_year": (RS, END), "pre2022_unseen": (RS, den(2022, 1, 1))}
TRAIN_WINDOWS = ("block_A", "pre2022_unseen"); HOLDOUT_WINDOWS = ("block_B", "ten_year")
ROWS = ("gross", "pf", "pf2x", "maker", "bus", "bus2x")
WEEKLY = tuple(f"W-{d}" for d in DOW); BIWEEKLY = tuple(f"B-{d}" for d in DOW); CONTROLS = ("M1", "M2", "B1")
M_HOLM = 7; N_SET = 7; N_CUM_FLOOR_PREREG = 340; N_CUM_352 = 352; N_CUM_MIN = 359   # 340 (winter-2) -> 352 (gross-six PREREG row 13:22 MST, the highest cumulative on PREREG-LOG at this PREREG) + this set's 7 = 359; raise-only via --cum-trials
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

# ---------------- calendar schedules (copies of lookback-2026/dca/engine.py, Denver clock) ----------------
def first_denver(start, weekday, hour):
    dt = datetime.fromtimestamp(start, DEN); cand = dt.replace(hour=hour, minute=0, second=0, microsecond=0)
    if cand < dt: cand += timedelta(days=1)
    add = (weekday - cand.weekday()) % 7
    cand = (cand + timedelta(days=add)).replace(hour=hour, minute=0, second=0, microsecond=0)
    if cand.timestamp() < start: cand = (cand + timedelta(days=7)).replace(hour=hour, minute=0, second=0, microsecond=0)
    return int(cand.timestamp())

def every_n_days_denver(t0, end, n=14, hour=1):
    d = datetime.fromtimestamp(t0, DEN); out = []
    while True:
        ts = int(d.replace(hour=hour, minute=0, second=0, microsecond=0).timestamp())
        if ts >= end: break
        if ts >= t0: out.append(ts)
        d = (d + timedelta(days=n)).replace(hour=hour, minute=0, second=0, microsecond=0)
    return out

def month_starts_denver(start, end, day, hour=1):
    d0 = datetime.fromtimestamp(start, DEN); y, m = d0.year, d0.month; out = []
    while True:
        try: cand = datetime(y, m, day, hour, 0, tzinfo=DEN)
        except ValueError: y, m = (y + 1, 1) if m == 12 else (y, m + 1); continue
        ts = int(cand.timestamp())
        if ts >= end: break
        if ts >= start: out.append(ts)
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out

def buys_M1(start, end): return month_starts_denver(start, end, 1, 1)
def buys_M2(start, end): return sorted(month_starts_denver(start, end, 1, 1) + month_starts_denver(start, end, 15, 1))
def buys_B1(start, end): return every_n_days_denver(first_denver(start, 4, 1), end, 14, 1)          # M-0008 B1: every 14 days, Friday 01:00 Denver
def buys_weekly(start, end, dow): return every_n_days_denver(first_denver(start, dow, 1), end, 7, 1)
def buys_biweekly(start, end, dow): return every_n_days_denver(first_denver(start, dow, 1), end, 14, 1)
def schedule_fn(name):
    if name == "M1": return buys_M1
    if name == "M2": return buys_M2
    if name == "B1": return buys_B1
    k, d = name.split("-"); dow = DOW.index(d)
    if k == "W": return lambda a, b: buys_weekly(a, b, dow)
    if k == "B": return lambda a, b: buys_biweekly(a, b, dow)
    raise KeyError(name)
ALL_SCHEDULES = WEEKLY + BIWEEKLY + CONTROLS

def random_week_buys(start, end, rng):
    """RANDOM-WEEKDAY control: one buy per Denver calendar week (Mon-start) on a uniformly random weekday at 01:00 Denver, kept if in [start, end)."""
    d = datetime.fromtimestamp(start, DEN).date(); d0 = d - timedelta(days=d.weekday()); out = []
    while int(datetime(d0.year, d0.month, d0.day, tzinfo=DEN).timestamp()) < end:
        day = d0 + timedelta(days=int(rng.integers(0, 7))); ts = int(datetime(day.year, day.month, day.day, 1, tzinfo=DEN).timestamp())
        if start <= ts < end: out.append(ts)
        d0 = d0 + timedelta(days=7)
    return out

# ---------------- costs (copy of lookback.rt_frac; BUS rows as the team's BUS_TT definition) ----------------
class Cost:
    def __init__(self, meas_rt_bps, bus_taker=None): self.meas = meas_rt_bps; self.bus = bus_taker
    @classmethod
    def from_csv(cls, path, bus_taker=None):
        df = pd.read_csv(path); out = {}
        for s, g in df.groupby("symbol"): out[str(s)] = float(g.buy_cost_bps_usd300.max() + g.sell_cost_bps_usd300.max())
        return cls(out, bus_taker)
    def rt(self, coin, row):
        m = self.meas.get(coin); mf = (m / 1e4) if m is not None else 0.0
        if row == "gross": return 0.0
        if row == "maker": return 0.008 + mf
        if row in ("bus", "bus2x"):
            if self.bus is None: raise ValueError("BUS row not measured")
            return (2 * self.bus + mf) * (2 if row == "bus2x" else 1)
        base = max(0.016 + mf, 0.007)
        return base * (2 if row == "pf2x" else 1)
    def rows(self): return ROWS if self.bus is not None else ROWS[:4]

BUS_FILE = BT / "_shared" / "fees" / "BINANCEUS-FEES.md"
def parse_bus_taker(text):
    """(fraction, line) from the line 'BUS_BASE_TAKER_PCT: <x>%'; else (None, reason). Never a remembered value."""
    for ln in text.splitlines():
        m = re.match(r"\s*[-*]?\s*`?BUS_BASE_TAKER_PCT`?\s*[:=]\s*([0-9]*\.?[0-9]+)\s*%", ln)
        if m: return float(m.group(1)) / 100.0, ln.strip()
    return None, "no BUS_BASE_TAKER_PCT line"

# ---------------- market ----------------
class Market:
    """coins -> dict(ts, o, c, ph) of 1h bars (ts = bar open, UTC epoch); d1 -> dict(coin -> pd.Series of daily closes indexed by day-open ts, placeholders dropped)."""
    def __init__(self, hourly, daily=None):
        self.a = {}
        for c, d in hourly.items():
            d = d.sort_values("ts").drop_duplicates("ts")
            self.a[c] = dict(ts=d.ts.values.astype(np.int64), o=d.o.values.astype(float), c=d.c.values.astype(float),
                             ph=(d.placeholder.astype(bool).values if "placeholder" in d else np.zeros(len(d), bool)))
        self.d1 = {}
        for c, d in (daily or {}).items():
            d = d.sort_values("ts").drop_duplicates("ts"); ph = d.placeholder.astype(bool).values if "placeholder" in d else np.zeros(len(d), bool)
            s = pd.Series(d.c.values.astype(float), index=d.ts.values.astype(np.int64)); self.d1[c] = s[~ph]
        self.coins = tuple(c for c in COINS if c in self.a)
        self.start = {}
        for c in self.coins:
            if c == "SOL":
                dsol = datetime.fromtimestamp(int(self.a[c]["ts"][0]), DEN).date(); d1 = dsol + timedelta(days=1)
                self.start[c] = int(datetime(d1.year, d1.month, d1.day, tzinfo=DEN).timestamp())   # first full Denver day after SOL's first hourly bar (M-0008)
            else: self.start[c] = RS
        self._marks = {}
    def eff(self, coin, window):
        a, b = WINDOWS[window]; a2 = max(a, self.start[coin]); return (a2, b) if a2 < b else None
    def marks(self, start, end):
        k = (start, end)
        if k not in self._marks:
            day = datetime.fromtimestamp(start, DEN).date(); end_day = datetime.fromtimestamp(end, DEN).date(); M = []
            while day < end_day:
                day = day + timedelta(days=1); m = int(datetime(day.year, day.month, day.day, tzinfo=DEN).timestamp())
                if m <= start or m > end: continue
                M.append(m)
            M = np.array(M, np.int64)
            ym = np.array([(lambda dt: dt.year * 100 + dt.month)(datetime.fromtimestamp(int(t) - 1, DEN)) for t in M], np.int64)
            self._marks[k] = (M, ym)
        return self._marks[k]

DATA = BASE / "data"
DATA_MANIFEST_SHA = "60e14f1de064d5041c4ea847f2fc1a72d6585eaa6bae87cdee832e953e78f8ac"   # sha256 of data/MANIFEST.tsv (7 files: 1h and 1d BTC/ETH/SOL + Kraken spread CSV)
def verify_data(manifest_sha):
    """re-hash MANIFEST.tsv and every file in it; returns the manifest sha. Raises SystemExit on any mismatch."""
    mp = DATA / "MANIFEST.tsv"
    if not mp.exists() or sha(mp) != manifest_sha: raise SystemExit("REFUSED: data/MANIFEST.tsv missing or sha mismatch")
    bad = []
    for ln in mp.read_text().splitlines():
        if not ln.strip(): continue
        f, h = ln.split("\t")
        if not (DATA / f).exists() or sha(DATA / f) != h: bad.append(f)
    if bad: raise SystemExit(f"REFUSED: data hash mismatch {bad}")
    return sha(mp)

def load_market(daily=True):
    h = {c: pd.read_parquet(DATA / "1h" / f"{c}.parquet") for c in COINS}
    d = {c: pd.read_parquet(DATA / "1d" / f"{c}.parquet") for c in COINS} if daily else None
    return Market(h, d)

def load_market_ts_only():
    """COUNTS ONLY: reads ts and placeholder columns, never a price (count_wd.py)."""
    h = {}
    for c in COINS:
        d = pd.read_parquet(DATA / "1h" / f"{c}.parquet", columns=["ts", "placeholder"]); d["o"] = 1.0; d["c"] = 1.0; h[c] = d
    return Market(h, None)

# ---------------- simulation (vectorised copy of engine._simulate_with_marks, one coin, $1,000 per window) ----------------
def simulate(mk, coin, buys, start, end, r, keep_fills=False):
    """$1,000 spread evenly over the N scheduled buys in [start, end); each buy at the OPEN of the 1h bar whose open time equals the scheduled instant
    (missing or placeholder bar: skipped, cash stays); notional = per/(1 + r/2); entry fee notional*r/2; daily marks at Denver midnights on the last close
    <= the mark; liquidation at the close of the last 1h bar closing <= end with exit fee r/2 of proceeds. Returns dict or None when N = 0."""
    bt = np.array(sorted(int(t) for t in buys if start <= int(t) < end), np.int64); N = len(bt)
    if N == 0: return None
    a = mk.a[coin]; ts, o, c, ph = a["ts"], a["o"], a["c"], a["ph"]; per = BANK / N
    idx = np.searchsorted(ts, bt); idx_c = np.minimum(idx, len(ts) - 1)
    ok = (idx < len(ts)) & (ts[idx_c] == bt) & (~ph[idx_c]) & np.isfinite(o[idx_c]) & (o[idx_c] > 0)
    bt_ok = bt[ok]; o_ok = o[idx_c][ok]; notional = per / (1 + r / 2); units_i = notional / o_ok
    cumU = np.concatenate([[0.0], np.cumsum(units_i)]); n_ok = int(ok.sum()); spent = per * np.arange(n_ok + 1)
    M, ym = mk.marks(start, end)
    k = np.searchsorted(bt_ok, M, side="left"); j = np.searchsorted(ts, M - H, side="right") - 1
    px = np.where(j >= 0, c[np.maximum(j, 0)], np.nan); U = cumU[k]
    eq = BANK - spent[k] + np.where(U > 0, U * np.where(np.isfinite(px), px, 0.0), 0.0)
    jn = int(np.searchsorted(ts, end - H, side="right") - 1); px1 = float(c[jn]); te = int(ts[jn]) + H
    Ut = cumU[n_ok]; exit_notional = Ut * px1 if Ut > 0 else 0.0; xc = exit_notional * r / 2
    eq_end = BANK - spent[n_ok] + exit_notional - xc
    if len(M) and M[-1] == end: eq = eq.copy(); eq[-1] = eq_end; Mx, eqx, ymx = M, eq, ym
    else: Mx, eqx, ymx = np.append(M, end), np.append(eq, eq_end), np.append(ym, (lambda dt: dt.year * 100 + dt.month)(datetime.fromtimestamp(end - 1, DEN)))
    fees = n_ok * notional * r / 2 + xc; net = eq_end - BANK
    a_ = np.concatenate([[BANK], eqx]); pk = np.maximum.accumulate(a_); mdd = float(((a_ - pk) / pk).min() * 100)
    rr = a_[1:] / a_[:-1] - 1; sd = rr.std(ddof=1) if len(rr) > 2 else 0.0
    sharpe = float(rr.mean() / sd * math.sqrt(365)) if len(rr) > 2 and sd > 0 else None
    out = dict(n_scheduled=N, n_filled=n_ok, n_skipped=N - n_ok, net_usd=float(net), gross_usd=float(net + fees), fees_usd=float(fees), eq_end=float(eq_end),
               ret_pct=float((eq_end / BANK - 1) * 100), max_dd_pct=mdd, sharpe=sharpe, marks=Mx, eq=eqx, ym=ymx, exit_px=px1, exit_t=te, start=start, end=end)
    if keep_fills: out.update(fill_t=bt_ok, fill_px=o_ok, sched_t=bt)
    return out

def simulate_c3(mk, coin, start, end, r):
    """lump-sum buy-and-hold (copy of bh10.book, one coin): buy at the OPEN of the first non-placeholder 1h bar >= start, sell at the CLOSE of the last 1h bar
    closing <= end; entry fee notional*r/2, exit fee proceeds*r/2."""
    a = mk.a[coin]; ts, o, c, ph = a["ts"], a["o"], a["c"], a["ph"]
    i0 = int(np.flatnonzero((ts >= start) & (~ph))[0]); i1 = int(np.searchsorted(ts, end - H, side="right") - 1)
    if i1 < i0: return None
    notional = BANK / (1 + r / 2); units = notional / o[i0]
    M, ym = mk.marks(start, end); j = np.searchsorted(ts, M - H, side="right") - 1
    eq = np.where((j >= 0) & (ts[np.maximum(j, 0)] >= ts[i0]), units * c[np.maximum(j, 0)], notional)
    xn = units * c[i1]; eq_end = xn - xn * r / 2
    if len(M) and M[-1] == end: eq = eq.copy(); eq[-1] = eq_end; Mx, eqx, ymx = M, eq, ym
    else: Mx, eqx, ymx = np.append(M, end), np.append(eq, eq_end), np.append(ym, (lambda dt: dt.year * 100 + dt.month)(datetime.fromtimestamp(end - 1, DEN)))
    a_ = np.concatenate([[BANK], eqx]); pk = np.maximum.accumulate(a_); rr = a_[1:] / a_[:-1] - 1; sd = rr.std(ddof=1) if len(rr) > 2 else 0.0
    return dict(n_scheduled=1, n_filled=1, n_skipped=0, net_usd=float(eq_end - BANK), eq_end=float(eq_end), ret_pct=float((eq_end / BANK - 1) * 100),
                max_dd_pct=float(((a_ - pk) / pk).min() * 100), sharpe=(float(rr.mean() / sd * math.sqrt(365)) if sd > 0 else None), marks=Mx, eq=eqx, ym=ymx, start=start, end=end)

def net_only(mk, coin, buys, start, end, r):
    """end net $ only (random-weekday draws); identical accounting to simulate()."""
    bt = np.array(sorted(int(t) for t in buys if start <= int(t) < end), np.int64); N = len(bt)
    if N == 0: return None
    a = mk.a[coin]; ts, o, c, ph = a["ts"], a["o"], a["c"], a["ph"]; per = BANK / N
    idx = np.searchsorted(ts, bt); ic = np.minimum(idx, len(ts) - 1)
    ok = (idx < len(ts)) & (ts[ic] == bt) & (~ph[ic]) & np.isfinite(o[ic]) & (o[ic] > 0)
    U = float(((per / (1 + r / 2)) / o[ic][ok]).sum()); jn = int(np.searchsorted(ts, end - H, side="right") - 1)
    return float(BANK - per * int(ok.sum()) + U * c[jn] * (1 - r / 2) - BANK)

# ---------------- paired monthly statistics (M-0008 compare(), plus the t-stat) ----------------
def month_pnl(res):
    """Denver-month equity changes from the daily marks (month of t1 - 1 s), as run_dca10.month_pnl; first leg starts at BANK."""
    e = np.concatenate([[BANK], res["eq"]]); d = np.diff(e); out = {}
    for k, v in zip(res["ym"], d): out[int(k)] = out.get(int(k), 0.0) + float(v)
    return out

def pooled_diff(xs, cs):
    """pooled monthly paired difference across coins: sum over coins of (X month pnl - control month pnl). xs, cs = lists of sim results (None skipped)."""
    acc = {}
    for x, c in zip(xs, cs):
        if x is None or c is None: continue
        mx, mc = month_pnl(x), month_pnl(c)
        for k in set(mx) | set(mc): acc[k] = acc.get(k, 0.0) + mx.get(k, 0.0) - mc.get(k, 0.0)
    keys = sorted(acc); return keys, np.array([acc[k] for k in keys], float)

def rng_from(seed): return np.random.default_rng(int.from_bytes(hashlib.sha256(seed.encode()).digest()[:8], "big"))

def paired_stats(d, seed, nboot=10000):
    """n months, total (= delta net $), mean, t = mean / (sd / sqrt(n)) over month clusters, two-sided sign-flip p = (1 + #{|sum(s*d)| >= |obs|}) / (1 + B) (as
    M-0008), bootstrap 95% CI of the total over months."""
    n = len(d)
    if n < 3: return dict(n_months=n, total=float(d.sum()) if n else None, mean=None, t=None, p_sign=None, ci95_total=None)
    sd = float(d.std(ddof=1)); mean = float(d.mean()); t = (mean / (sd / math.sqrt(n))) if sd > 0 else None
    r = rng_from("sign|" + seed); sg = r.choice(np.array([-1.0, 1.0]), size=(nboot, n)); obs = float(d.sum())
    p = (int((np.abs((sg * d).sum(axis=1)) >= abs(obs) - 1e-9).sum()) + 1) / (nboot + 1)
    rb = rng_from("boot|" + seed); boots = d[rb.integers(0, n, size=(nboot, n))].sum(axis=1); lo, hi = np.percentile(boots, [2.5, 97.5])
    return dict(n_months=n, total=obs, mean=mean, sd=sd, t=t, p_sign=float(p), ci95_total=[float(lo), float(hi)])

# ---------------- regime labels (REGIME-RULE View 1) and per-buy rows ----------------
UPR, DNR = 0.15, -0.15; BUS_LIKE_RT = 0.001; MIN_N = 30; REGIMES = ("Rising", "Sideways", "Falling", "Unlabeled")
def regime_label(mk, coin, t_entry):
    """R = close(D-1) / close(D-91) - 1 with D the UTC day of the entry, closes of daily bars that are not placeholders; Rising R > +15%, Falling R < -15%."""
    s = mk.d1[coin]; D = (int(t_entry) // DAY) * DAY; a, b = D - DAY, D - 91 * DAY
    if a not in s.index or b not in s.index: return "Unlabeled"
    ca, cb = float(s[a]), float(s[b])
    if not (np.isfinite(ca) and np.isfinite(cb)) or cb <= 0: return "Unlabeled"
    R = ca / cb - 1; return "Rising" if R > UPR else ("Falling" if R < DNR else "Sideways")

def per_buy(mk, coin, name, block, res, rt_pf):
    """one row per FILLED buy: entry = the fill, exit = the block-end liquidation; gross = P_end / P_fill - 1; net = after half the Kraken pass/fail round trip on
    each side ((1 - rt/2)^2 * P_end / P_fill - 1); BUS-like = gross - 0.10%; regime of the coin on the entry day (REGIME-RULE View 1)."""
    if res is None or "fill_t" not in res: return pd.DataFrame()
    ft, fp, pe, te = res["fill_t"], res["fill_px"], res["exit_px"], res["exit_t"]; gr = pe / fp - 1; nr = (1 - rt_pf / 2) ** 2 * pe / fp - 1
    d = pd.DataFrame(dict(variant=name, block=block, coin=coin, entry_t=ft, exit_t=te, gross_ret=gr, net_ret=nr, bus_like_ret=gr - BUS_LIKE_RT))
    d["entry_utc"] = pd.to_datetime(d.entry_t, unit="s", utc=True).astype(str); d["exit_utc"] = pd.to_datetime(d.exit_t, unit="s", utc=True).astype(str)
    d["regime"] = [regime_label(mk, coin, t) for t in ft]; return d

def regime_split(pt):
    d = pt; out = dict(total_n=int(len(d)), cells={})
    for r in REGIMES:
        x = d[d.regime == r] if len(d) else d; n = int(len(x)); cell = dict(n=n, judge="too few to judge" if n < MIN_N else "ok")
        if n: cell.update(mean_gross=float(x.gross_ret.mean()), mean_net=float(x.net_ret.mean()), mean_bus_like=float(x.bus_like_ret.mean()), win_rate_net=float((x.net_ret > 0).mean()))
        out["cells"][r] = cell
    out["buckets_sum_to_total"] = sum(c["n"] for c in out["cells"].values()) == out["total_n"]; return out
