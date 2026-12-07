"""SHORT-ALLOWED COPY of lookback-2026/lookback.py (sha 355ae3fb...1657) built by build_lb_copy.py; logic unchanged except the listed hooks."""
"""FULL-YEAR LOOKBACK 2026 (descriptive; in-sample hindsight, NOT a gate pass). PAPER/BACKTEST ONLY.
Plan: PLAN-2026-12-04-1140-lookback.md (sha 3022c7f2…4c9) + AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md (sha 4aecc922…173).
Reads data/1h, data/1d (Coinbase public candles). Writes results.json, results.md, out_*/ CSVs, charts/*.png."""
import json, math, csv, sys, hashlib, os
from pathlib import Path
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
DEN = ZoneInfo("America/Denver"); H = 3600; D = 86400
sys.path.insert(0, "<brain-root>/ops"); import gap_intervals as G
UNIVERSE = list(__import__("sf_params").LB_UNIVERSE)   # SA copy: set by the caller (set_universe)
CARRY = None       # SA hook: CARRY(p, t) -> USD carry due for position p up to time t (perp funding or margin fees); None = no carry
SHORT_OK = None    # SA hook: SHORT_OK(sym, t) -> True if a short may open (carry data covers the coin at t); None = always
BUS_PCT = None     # SA: Binance.US base taker % per side, set by the caller from BINANCEUS-FEES.md (None -> BUS rows refuse)
def set_universe(u):
    global UNIVERSE; UNIVERSE = list(u)
def _carry_step(b, t, marks):
    for p in b.open:
        c = CARRY(p, t)
        if c: b.cash -= c; p["carry"] = p.get("carry", 0.0) + c
FLEET19 = ["BTC","ETH","SOL","XRP","DOGE","ADA","AVAX","LINK","LTC","DOT","BCH","UNI","AAVE","SUI","XLM","BONK","WIF","TRUMP","PEPE"]
def den(y, m, d): return int(datetime(y, m, d, tzinfo=DEN).timestamp())
_rs = os.environ.get("LB_RUN_START", "2025-12-01").split("-")   # five-year window sets LB_RUN_START=2022-01-01
DATA = Path(os.environ.get("SA_DATA", str(HERE.parent.parent / "round2-2026-12" / "data-snapshot-10y")))
RUN_START = den(int(_rs[0]), int(_rs[1]), int(_rs[2])); YEAR_START = den(2026, 1, 1); CAP = den(2027, 1, 1)
BANK = 1000.0; RISK = 0.005; MAX_EXP = 1.0; MAX_OPEN = 5; DLS = 0.02; MIN_NOT = 10.0; MIN_RR = 1.5
TM = dict(atr=14, donchian=48, ema=100, max_hold_h=48, stop_atr=2.0, target_atr=3.0, window=300)

# ---------------- costs (Kraken-primary pass/fail, sha 1660d5a2…650c) ----------------
def load_costs():
    df = pd.read_csv(os.environ.get("SA_SPREAD", str(HERE.parent.parent / "round2-2026-12" / "data-snapshot-10y" / "aux" / "kraken_touch_spread_2026-12-03.csv")))
    out = {}
    for s, g in df.groupby("symbol"):
        b, a = g.buy_cost_bps_usd300.max(), g.sell_cost_bps_usd300.max()
        out[s] = dict(meas_rt_bps=float(b + a), touch_spread_max_bps=float(g.touch_spread_bps.max()), n=len(g), measured=True)
    return out
COSTS = load_costs()
def rt_frac(sym, row):
    if row == "gross": return 0.0
    if row in ("bus_tt", "bus_tt2x"):
        if BUS_PCT is None: raise RuntimeError("BUS rows need BUS_PCT from BINANCEUS-FEES.md")
        mm = COSTS.get(sym); v = 2 * BUS_PCT / 100 + (mm["meas_rt_bps"] / 1e4 if mm else 0.0)
        return v * (2 if row == "bus_tt2x" else 1)
    m = COSTS.get(sym)
    if row == "maker": return 0.008 + (m["meas_rt_bps"] / 1e4 if m else 0.0)   # SENSITIVITY ONLY (fee-aware plan)
    base = max(0.016 + (m["meas_rt_bps"] / 1e4 if m else 0.0), 0.007)
    return base * (2 if row == "pf2x" else 1)
def cost_basis(sym):
    m = COSTS.get(sym)
    return (f"1.60% + measured Kraken {m['meas_rt_bps']:.3f} bps RT (max of 2026-12-03 snapshots, $300 walk)" if m
            else "1.60% fee only: Kraken spread/slippage NOT MEASURED (lower bound)")

# ---------------- data ----------------
def load(tf, sym):
    p = DATA / tf / f"{sym}.parquet"
    if not p.exists(): return None
    d = pd.read_parquet(p).sort_values("ts").drop_duplicates("ts")
    return d if len(d) else None
def latest_end():
    """end = latest complete America/Denver day boundary covered by the BTC hourly data (cap 2027-01-01)"""
    b = load("1h", "BTC"); last_close = int(b.ts.max()) + H
    dt = datetime.fromtimestamp(last_close, DEN)
    end = int(datetime(dt.year, dt.month, dt.day, tzinfo=DEN).timestamp())
    return min(end, CAP)
GAPS = G.get_windows(pad_s=2)

# ---------------- book ----------------
class Book:
    def __init__(s, row):
        s.row = row; s.cash = BANK; s.open = []; s.closed = []; s.day = None; s.dse = BANK; s.skips = {}
    def eq(s, marks):
        return s.cash + sum(((marks.get(p["sym"], p["entry"]) - p["entry"]) * p["size"] * (1 if p["side"] == "long" else -1)) for p in s.open)
    def expo(s, marks): return sum(abs(p["size"] * marks.get(p["sym"], p["entry"])) for p in s.open)
    def skip(s, why): s.skips[why] = s.skips.get(why, 0) + 1
    def can(s, sym, marks, t):
        if len(s.open) >= MAX_OPEN: s.skip("max_open"); return False
        if any(p["sym"] == sym for p in s.open): s.skip("already_open_on_coin"); return False
        if s.eq(marks) < s.dse * (1 - DLS): s.skip("daily_loss_stop"); return False
        if G.in_gap(t, GAPS): s.skip("R1_paused_interval"); return False
        return True
    def roll(s, t, marks):
        d = datetime.fromtimestamp(t, DEN).date()
        if d != s.day: s.day = d; s.dse = s.eq(marks)
    def enter(s, sym, side, px, t, stop, target, marks, tag, fixed_notional=None, fee_cap_eq=None):
        eq = s.eq(marks)
        if fixed_notional is None:
            dist = (px - stop) if side == "long" else (stop - px)
            if dist <= 0: s.skip("stop_wrong_side"); return None
            if target is not None and ((target - px) if side == "long" else (px - target)) / dist < MIN_RR - 1e-9: s.skip("rr"); return None
            size = RISK * eq / dist
        else: size = fixed_notional / px
        if fee_cap_eq is not None: size = min(size, fee_cap_eq * eq / rt_frac(sym, "pf") / px)   # fee-aware V4: pf round-trip fee <= fee_cap_eq x equity
        cap = MAX_EXP * eq - s.expo(marks)
        if size * px > cap: size = max(0.0, cap / px)
        if size * px < MIN_NOT: s.skip("exposure_cap_full_or_min_notional"); return None
        rt = rt_frac(sym, s.row); ec = size * px * rt / 2; s.cash -= ec
        p = dict(sym=sym, side=side, entry=px, entry_ts=t, stop=stop, target=target, size=size, notional=size * px,
                 rt=rt, ec=ec, eq_entry=eq, tag=tag)
        s.open.append(p); return p
    def exit(s, p, px, t, reason, marks):
        if CARRY:
            _c = CARRY(p, t)
            if _c: s.cash -= _c; p["carry"] = p.get("carry", 0.0) + _c
        gross = (px - p["entry"]) * p["size"] * (1 if p["side"] == "long" else -1)
        total = (p["notional"] + p["size"] * px) / 2 * p["rt"]
        s.cash += gross - (total - p["ec"]); s.open.remove(p); marks[p["sym"]] = px
        _cy = p.get("carry", 0.0)
        r = dict(p, exit=px, exit_ts=t, reason=reason, gross_usd=gross, cost_usd=total, carry_usd=_cy, net_usd=gross - total - _cy,
                 ret_on_eq=(gross - total - _cy) / p["eq_entry"], gap_overlap=G.overlaps(p["entry_ts"], t, GAPS))
        r["equity_after"] = s.eq(marks); s.closed.append(r); return r

def scan(p, o, h, l):
    """stop first; a bar opening beyond a level fills at its open"""
    st, tg = p["stop"], p["target"]
    if p["side"] == "long":
        if st is not None and o <= st: return o, "stop_gap"
        if st is not None and l <= st: return st, "stop"
        if tg is not None and o >= tg: return o, "target_gap"
        if tg is not None and h >= tg: return tg, "target"
    else:
        if st is not None and o >= st: return o, "stop_gap"
        if st is not None and h >= st: return st, "stop"
        if tg is not None and o <= tg: return o, "target_gap"
        if tg is not None and l <= tg: return tg, "target"
    return None, None

# ---------------- S1 trend_momentum v1 ----------------
def lin_weights():
    n, k = TM["window"], 2 / (TM["ema"] + 1)
    w = np.zeros(n); w[:TM["ema"]] = 1 / TM["ema"]
    for j in range(TM["ema"], n): w *= (1 - k); w[j] += k
    a = TM["atr"]; m = n - 1; wa = np.zeros(m); wa[:a] = 1 / a
    for j in range(a, m): wa *= (a - 1) / a; wa[j] += 1 / a
    return w, wa
def s1_signals():
    w, wa = lin_weights(); N = TM["window"]; out = {}
    for sym in UNIVERSE:
        d = load("1h", sym)
        if d is None: continue
        ts = d.ts.values.astype(np.int64); o, h, l, c = (d[x].values for x in "ohlc")
        idx = {int(t): i for i, t in enumerate(ts)}
        tr = np.maximum(h[1:] - l[1:], np.maximum(abs(h[1:] - c[:-1]), abs(l[1:] - c[:-1])))
        sig = {}
        for i in range(N - 1, len(ts) - 1):
            if ts[i] - ts[i - N + 1] != (N - 1) * H: continue      # need a contiguous 300-bar window
            e = float(c[i - N + 1:i + 1] @ w); a = float(tr[i - N + 1:i] @ wa)
            hi = h[i - TM["donchian"]:i].max(); lo = l[i - TM["donchian"]:i].min()
            side = "long" if (c[i] > hi and c[i] > e) else ("short" if (c[i] < lo and c[i] < e) else None)
            if side and a > 0: sig[int(ts[i]) + H] = (side, a)     # keyed by fill-bar open time
        out[sym] = dict(ts=ts, o=o, h=h, l=l, c=c, idx=idx, sig=sig)
    return out
def run_s1(data, start, end, row, sides=("long", "short"), opt=None):
    opt = opt or {}; stop_atr = opt.get("stop_atr", TM["stop_atr"]); target_atr = opt.get("target_atr", TM["target_atr"]); hold_h = opt.get("max_hold_h", TM["max_hold_h"])
    b = Book(row); marks = {}; daily = []; per_trade = []
    for t in range(start, end, H):
        bars = {sym: x["idx"].get(t) for sym, x in data.items()}
        for sym, i in bars.items():
            if i is not None: marks[sym] = float(data[sym]["o"][i])
        if CARRY: _carry_step(b, t, marks)
        for p in list(b.open):                    # time stop at the open
            i = bars.get(p["sym"])
            if t >= p["entry_ts"] + hold_h * H and i is not None:
                b.exit(p, float(data[p["sym"]]["o"][i]), t, "time", marks)
        b.roll(t, marks)
        for sym in UNIVERSE:                      # entries (fleet universe order)
            x = data.get(sym)
            if x is None or bars.get(sym) is None: continue
            s = x["sig"].get(t)
            if not s or s[0] not in sides: continue
            if s[0] == "short" and SHORT_OK and not SHORT_OK(sym, t): b.skip("short_no_carry_data"); continue
            if not b.can(sym, marks, t): continue
            px = float(x["o"][bars[sym]]); a = s[1]
            sf, tf = stop_atr * a / px, target_atr * a / px
            if opt.get("min_move_mult") and tf < opt["min_move_mult"] * rt_frac(sym, "pf"): b.skip("min_move_filter"); continue
            stop = px * (1 - sf) if s[0] == "long" else px * (1 + sf); tgt = px * (1 + tf) if s[0] == "long" else px * (1 - tf)
            b.enter(sym, s[0], px, t, stop, tgt, marks, "trend_momentum_v1", fee_cap_eq=opt.get("fee_cap_eq"))
        for p in list(b.open):                    # bar scan
            i = bars.get(p["sym"])
            if i is None: continue
            x = data[p["sym"]]; fill, why = scan(p, x["o"][i], x["h"][i], x["l"][i])
            if fill is not None: b.exit(p, float(fill), t, why, marks)
        for sym, i in bars.items():
            if i is not None: marks[sym] = float(data[sym]["c"][i])
        if datetime.fromtimestamp(t + H, DEN).hour == 0 or t + H == end:
            daily.append((t + H, b.eq(marks)))
    return b, daily, marks

# ---------------- S2 xs-momentum J1K1 ----------------
def s2_data():
    out = {}
    for sym in UNIVERSE:
        d = load("1d", sym)
        if d is None: continue
        d = d.reset_index(drop=True)
        ts = d.ts.values.astype(np.int64); o, h, l, c, v = (d[x].values for x in "ohlcv")
        tr = np.r_[np.nan, np.maximum(h[1:] - l[1:], np.maximum(abs(h[1:] - c[:-1]), abs(l[1:] - c[:-1])))]
        atr = np.full(len(ts), np.nan)              # Wilder ATR14 of bars up to and incl. i
        if len(ts) > 15:
            atr[14] = np.nanmean(tr[1:15])
            for i in range(15, len(ts)): atr[i] = (atr[i - 1] * 13 + tr[i]) / 14
        out[sym] = dict(ts=ts, o=o, h=h, l=l, c=c, v=v, atr=atr, idx={int(t): i for i, t in enumerate(ts)})
    return out
def s2_picks(data, R):
    """registered J1K1 ranking at rank time R (Sunday 00:00 UTC) using bars closed before R"""
    elig = []
    for sym, x in data.items():
        i = x["idx"].get(R - D)                   # rank-eve bar
        if i is None or i < 365: continue
        j = x["idx"].get(R - 8 * D)               # close 7 days before rank-eve close
        if j is None: continue
        qv = float((x["v"][max(0, i - 29):i + 1] * x["c"][max(0, i - 29):i + 1]).sum())
        elig.append((sym, qv, x["c"][i] / x["c"][j] - 1, x["atr"][i]))
    elig = sorted(elig, key=lambda r: -r[1])[:20]
    if len(elig) < 10: return None, len(elig)
    k = math.ceil(len(elig) / 5)
    return sorted(elig, key=lambda r: -r[2])[:k], len(elig)
S2_ANCHOR = int(datetime(2025, 12, 7, tzinfo=timezone.utc).timestamp())
def s2_short_picks(data, R):
    """SA MIRROR of s2_picks: the same eligibility and top-20 liquidity set, the BOTTOM quintile by 7-day return (k = ceil(n/5))."""
    elig = []
    for sym, x in data.items():
        i = x["idx"].get(R - D)
        if i is None or i < 365: continue
        j = x["idx"].get(R - 8 * D)
        if j is None: continue
        qv = float((x["v"][max(0, i - 29):i + 1] * x["c"][max(0, i - 29):i + 1]).sum())
        elig.append((sym, qv, x["c"][i] / x["c"][j] - 1, x["atr"][i]))
    elig = sorted(elig, key=lambda r: -r[1])[:20]
    if len(elig) < 10: return None
    k = math.ceil(len(elig) / 5)
    return sorted(elig, key=lambda r: r[2])[:k]
def run_s2(data, start, end, row, stop_overlay=True, opt=None):
    opt = opt or {}
    b = Book(row); marks = {}; daily = []; weeks = []
    t0 = (start // D) * D
    for t in range(t0, end, D):
        if t < start - D: continue
        bars = {s: x["idx"].get(t) for s, x in data.items()}
        for s, i in bars.items():
            if i is not None: marks[s] = float(data[s]["o"][i])
        if CARRY: _carry_step(b, t, marks)
        for p in list(b.open):                    # delisted / missing: exit at last close
            if bars.get(p["sym"]) is None and (t - p.get("last_ts", t)) > 3 * D:
                b.exit(p, marks[p["sym"]], t, "no_more_bars", marks)
        b.roll(t, marks)
        if datetime.fromtimestamp(t, timezone.utc).weekday() == 6 and t >= start and (not opt.get("biweekly") or ((t - S2_ANCHOR) // D // 7) % 2 == 0):
            picks, n = s2_picks(data, t)
            shorts = (s2_short_picks(data, t) or []) if (opt.get("s2_short") and picks) else []
            sel = {r[0]: r for r in (picks or [])}
            side_of = {r[0]: "long" for r in (picks or [])}; side_of.update({r[0]: "short" for r in shorts}); sel.update({r[0]: r for r in shorts})
            weeks.append(dict(rank_utc=datetime.fromtimestamp(t, timezone.utc).date().isoformat(), n_eligible=n, picks=",".join(sel)))
            for p in list(b.open):
                if (p["sym"] not in sel or p["side"] != side_of.get(p["sym"])) and bars.get(p["sym"]) is not None: b.exit(p, marks[p["sym"]], t, "rank_exit", marks)
            if picks:
                held = {p["sym"] for p in b.open}
                eq = b.eq(marks)
                for sym, qv, ret, a, _sd in [tuple(r) + ("long",) for r in picks] + [tuple(r) + ("short",) for r in shorts]:
                    if sym in held or bars.get(sym) is None: continue
                    if _sd == "short" and SHORT_OK and not SHORT_OK(sym, t): b.skip("short_no_carry_data"); continue
                    if not b.can(sym, marks, t): continue
                    px = marks[sym]
                    if stop_overlay:
                        if not (a > 0): b.skip("atr_missing"); continue
                        b.enter(sym, _sd, px, t, (px - 2.0 * a) if _sd == "long" else (px + 2.0 * a), None, marks, "xs_J1K1_stop2ATR")
                    else:
                        b.enter(sym, "long", px, t, None, None, marks, "xs_J1K1_nostop_ew", fixed_notional=eq / len(picks))
        for p in list(b.open):
            i = bars.get(p["sym"])
            if i is None: continue
            p["last_ts"] = t
            if stop_overlay:
                x = data[p["sym"]]; fill, why = scan(p, x["o"][i], x["h"][i], x["l"][i])
                if fill is not None: b.exit(p, float(fill), t, why, marks)
        for s, i in bars.items():
            if i is not None: marks[s] = float(data[s]["c"][i])
        if t + D > start: daily.append((t + D, b.eq(marks)))
    return b, daily, marks, weeks

# ---------------- metrics ----------------
def stats(trades, daily, eq0, label_from, label_to):
    tr = [r for r in trades if label_from <= r["entry_ts"] < label_to and not r["gap_overlap"]]
    n = len(tr); net = sum(r["net_usd"] for r in tr); gross = sum(r["gross_usd"] for r in tr)
    wins = sum(1 for r in tr if r["net_usd"] > 0)
    rets = np.array([r["ret_on_eq"] for r in tr])
    t = float(rets.mean() / (rets.std(ddof=1) / math.sqrt(n))) if n > 2 and rets.std(ddof=1) > 0 else None
    dv = [(ts, e) for ts, e in daily if label_from < ts <= label_to]
    e0 = eq0 if eq0 is not None else None
    series = ([e0] if e0 is not None else []) + [e for _, e in dv]
    mdd = None; sharpe = None; ret_pct = None; e_end = None
    if len(series) >= 2:
        a = np.array(series); peak = np.maximum.accumulate(a); mdd = float(((a - peak) / peak).min() * 100)
        r = a[1:] / a[:-1] - 1
        sharpe = float(r.mean() / r.std(ddof=1) * math.sqrt(365)) if len(r) > 2 and r.std(ddof=1) > 0 else None
        e_end = float(a[-1]); ret_pct = float((a[-1] / a[0] - 1) * 100)
    return dict(trades=n, wins=wins, win_rate=(wins / n if n else None), gross_usd=round(gross, 4), net_usd=round(net, 4),
                fees_usd=round(gross - net, 4), net_pct_of_start=(round(net / eq0 * 100, 4) if eq0 else None),
                equity_start=(round(eq0, 4) if eq0 else None), equity_end=(round(e_end, 4) if e_end else None),
                equity_change_pct=(round(ret_pct, 4) if ret_pct is not None else None),
                max_dd_pct=(round(mdd, 4) if mdd is not None else None), sharpe=(round(sharpe, 4) if sharpe is not None else None),
                mean_net_ret_on_eq_pct=(round(float(rets.mean() * 100), 5) if n else None), t_stat=(round(t, 4) if t is not None else None),
                excluded_gap_overlap=sum(1 for r in trades if label_from <= r["entry_ts"] < label_to and r["gap_overlap"]))
def eq_at(daily, ts):
    if ts <= daily[0][0] - D: return BANK
    v = BANK
    for t, e in daily:
        if t <= ts: v = e
    return v
def iso(t): return datetime.fromtimestamp(t, DEN).strftime("%Y-%m-%d %H:%M %Z")
