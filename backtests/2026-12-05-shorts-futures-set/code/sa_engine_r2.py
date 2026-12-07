"""SHORT-ALLOWED COPY of round2-2026-12/code/engine.py (sha e87ba33f...914e) built by build_r2_copy.py; long logic unchanged; see the builder for the diff."""
"""Round 2 engine (replaces engine_stub.py). Implements PREREG sections 4-6 + Amendment 2 sections 4 and 6 literally.
NOT to be run on real prices for outcomes until the prereg is CLEARED (guard in run_round2.py). Synthetic self-test: self_test.py."""
from dataclasses import dataclass
from pathlib import Path
import math
import numpy as np, pandas as pd
from zoneinfo import ZoneInfo
import common_v2 as C

HR = 3600; DEN = ZoneInfo("America/Denver")
RISK = 0.005; BANK = 1000.0; MAX_OPEN = 5; DLS = 0.02; MIN_NOT = 10.0; RR_MIN = 1.5; RR_EPS = 1e-9; FILL_TOL_S = 6 * HR
LIMIT_STOP_EXTRA = 0.188
CARRY = None       # SA hook: CARRY(p, t) -> USD carry due for open position p up to time t
SHORT_OK = None    # SA hook: SHORT_OK(coin, t) -> may a short open at t
ROWS = ("gross", "pf", "pf2x", "maker", "ref070", "ref140")

class CostModel:
    """pass/fail = max(2x0.80% + measuredRT, 0.70%); 2x = 2 x pass/fail; maker = 0.80% + measuredRT (sensitivity); ref = 0.70% / 1.40%. measuredRT from the Kraken spread CSV."""
    def __init__(self, meas_rt=None): self.meas = dict(meas_rt or {})
    @classmethod
    def from_csv(cls, path):
        df = pd.read_csv(path); out = {}
        for s, g in df.groupby("symbol"): out[s] = float(g.buy_cost_bps_usd300.max() + g.sell_cost_bps_usd300.max()) / 1e4
        return cls(out)
    def rt(self, coin, row):
        m = self.meas.get(coin, 0.0)
        if row == "gross": return 0.0
        if row == "maker": return 0.008 + m
        if row == "ref070": return 0.007
        if row == "ref140": return 0.014
        base = max(0.016 + m, 0.007)
        return base * (2 if row == "pf2x" else 1)
    def lower_bound(self, coin): return coin not in self.meas

@dataclass
class Sig:
    coin: str; side: int; t_sig: int                      # side +1 long / -1 short; t_sig = fill-due time (market) or order activation time (limit)
    kind: str = "market"
    atr: float = float("nan"); stop_mult: float = 2.0; tgt_mult: float = 3.0
    stop_frac: float = float("nan"); tgt_frac: float = float("nan")     # explicit fractions of the fill price (override ATR multiples)
    L: float = float("nan"); S: float = float("nan"); T: float = float("nan"); exp_t: int = 0     # limit order (long only)
    hold_s: int = 30 * 14400; cooldown_s: int = 6 * 14400; tag: str = ""; order: tuple = ()

class Market:
    """coin -> contiguous 1h arrays (ts,o,h,l,c,v) + daily frame. Real: from snapshot; synthetic: built by synthetic.py."""
    def __init__(self, h1: dict, d1: dict):
        self.h1 = h1; self.d1 = d1; self.coins = sorted(h1); self.a = {}
        for k, df in h1.items():
            df = df.sort_values("ts").drop_duplicates("ts").reset_index(drop=True); h1[k] = df
            ts = df.ts.values.astype(np.int64)
            self.a[k] = dict(ts0=int(ts[0]), n=len(ts), ts=ts, o=df.o.values, h=df.h.values, l=df.l.values, c=df.c.values, v=df.v.values,
                             contiguous=bool((np.diff(ts) == HR).all()))
        self._nat = {}
    @classmethod
    def from_snapshot(cls):
        h1 = {c: C.load_raw("1h", c) for c in C.COINS}; d1 = {c: C.load_raw("1d", c) for c in C.COINS}
        return cls(h1, d1)
    def native(self, coin, tf):
        k = (coin, tf)
        if k not in self._nat: self._nat[k] = C.native_from(self.h1[coin], self.d1[coin], tf)
        return self._nat[k]
    def row(self, coin, t):
        a = self.a[coin]
        if not a["contiguous"]:
            i = int(np.searchsorted(a["ts"], t)); return i if i < a["n"] and a["ts"][i] == t else None
        r = (t - a["ts0"]) // HR
        return int(r) if 0 <= r < a["n"] else None

def denver_day(t):
    d = pd.Timestamp(t, unit="s", tz="UTC").tz_convert(DEN); return d.year * 10000 + d.month * 100 + d.day

_DAYCACHE = {}
def day_of(t):
    k = t // HR
    if k not in _DAYCACHE: _DAYCACHE[k] = denver_day(int(k * HR))
    return _DAYCACHE[k]

class Result:
    def __init__(s): s.trades = []; s.fills = []; s.equity = []; s.skips = {}; s.open_at_end = []; s.t0 = s.t1 = 0
    def skip(s, why): s.skips[why] = s.skips.get(why, 0) + 1
    def trades_df(s): return pd.DataFrame(s.trades)
    def scored(s):
        d = s.trades_df()
        return d[d.scored] if len(d) else d
    def daily_returns(s, start_equity=BANK):
        """America/Denver-day net returns of book equity over the FULL block day range (days with no change = 0), so series align for PBO."""
        e = pd.DataFrame(s.equity, columns=["t", "eq"]) if s.equity else pd.DataFrame(columns=["t", "eq"])
        e["day"] = [day_of(int(t) - 1) for t in e.t]; last = e.groupby("day").eq.last() if len(e) else pd.Series(dtype=float)
        d0 = pd.Timestamp(str(day_of(s.t0)))
        d1 = pd.Timestamp(str(day_of(s.t1 - 1)))
        idx = [int(d.strftime("%Y%m%d")) for d in pd.date_range(d0, d1, freq="D")]
        last = last.reindex(idx).ffill().fillna(start_equity)
        prev = last.shift(1); prev.iloc[0] = start_equity
        return (last / prev - 1.0).rename("ret")

def run_book(mkt: Market, sigs, t0: int, t1: int, row="pf", cost: CostModel = None, mode="book", gaps=(), start_equity=BANK, p_cap=MAX_OPEN):
    """Run one fresh book on 1h steps in [t0, t1). mode 'book' = master risk block; mode 'signal' = Amendment 2 item 6.1 (fixed $1,000 reference, no cap/daily stop/min notional)."""
    cost = cost or CostModel(); R = Result(); R.t0, R.t1 = t0, t1
    book = mode == "book"; ref = BANK if not book else None
    market = sorted([s for s in sigs if s.kind == "market" and t0 <= s.t_sig < t1], key=lambda s: (s.t_sig, s.coin))
    limits = sorted([s for s in sigs if s.kind == "limit" and t0 <= s.t_sig < t1], key=lambda s: (s.t_sig, s.coin))
    mp = 0; lp = 0; pending = []; active = []
    cash = start_equity; opens = {}; cool = {}
    cur_day = None; day_start = None; blocked_day = None; flatten = False; last_eq = start_equity
    t = t0
    def in_gap(x): return any(a <= x < b for a, b in gaps)
    def unreal(marks):
        u = 0.0
        for p in opens.values():
            u += (marks.get(p["coin"], p["entry"]) - p["entry"]) * p["qty"] * p["side"]
        return u
    def mark_open(tt):
        m = {}
        for p in opens.values():
            r = mkt.row(p["coin"], tt)
            if r is not None: m[p["coin"]] = mkt.a[p["coin"]]["o"][r]
            else: m[p["coin"]] = p.get("last", p["entry"])
        return m
    def close_pos(p, px, why, t_exit, marks_for_eq):
        nonlocal cash
        if CARRY:
            _c = CARRY(p, min(t_exit, t)); cash -= _c; p["carry"] = p.get("carry", 0.0) + _c
        gross = (px - p["entry"]) * p["qty"] * p["side"]
        c = cost.rt(p["coin"], row); cost_exit = 0.5 * c * p["qty"] * px
        net = gross - p["cost_entry"] - cost_exit - p.get("carry", 0.0)
        cash += gross - cost_exit
        del opens[p["coin"]]; cool[p["coin"]] = t_exit + p["cooldown_s"]
        eq_after = cash + unreal(marks_for_eq)
        overlap = in_gap(p["fill_t"]) or any(a < t_exit and b > p["fill_t"] for a, b in gaps)
        R.trades.append(dict(coin=p["coin"], side=p["side"], tag=p["tag"], fill_t=p["fill_t"], exit_t=t_exit, entry=p["entry"], exit=px, reason=why,
                             notional=p["notional"], qty=p["qty"], gross=gross, cost=p["cost_entry"] + cost_exit, carry=p.get("carry", 0.0), net=net, eq_entry=p["eq_entry"],
                             ret_on_eq=net / p["eq_entry"], hold_s=p["hold_until"] - p["fill_t"], stop=p["stop"], target=p["target"], equity_after=eq_after, gap_overlap=overlap,
                             scored=(not overlap)))
        R.fills.append(dict(t=t_exit, coin=p["coin"], event="exit", price=px, reason=why, equity_after=eq_after))
    def try_enter(s, fill_px, t_bar, kind):
        """returns True if entered"""
        nonlocal cash
        coin = s.coin
        if coin in opens: R.skip("coin_open"); return False
        if s.side < 0 and SHORT_OK and not SHORT_OK(coin, t_bar): R.skip("short_no_carry_data"); return False
        if t_bar < cool.get(coin, 0): R.skip("cooldown"); return False
        if in_gap(t_bar): R.skip("gap_entry"); return False
        if book and blocked_day == day_of(t_bar): R.skip("daily_stop_block"); return False
        if book and len(opens) >= p_cap: R.skip("cap_skipped"); return False
        if kind == "limit": stop, target = s.S, s.T
        else:
            if not math.isnan(s.stop_frac): sd, td = s.stop_frac * fill_px, s.tgt_frac * fill_px
            else: sd, td = s.stop_mult * s.atr, s.tgt_mult * s.atr
            if not (sd > 0 and td > 0 and np.isfinite(sd) and np.isfinite(td)): R.skip("bad_atr"); return False
            stop, target = fill_px - s.side * sd, fill_px + s.side * td
        sd = (fill_px - stop) * s.side; td = (target - fill_px) * s.side
        if sd <= 0 or td <= 0: R.skip("bad_levels"); return False
        if td / sd < RR_MIN - RR_EPS: R.skip("rr_below_1_5"); return False
        sf = sd / fill_px
        if book:
            marks = mark_open(t_bar); E = cash + unreal(marks)
            notional = RISK * E / sf; free = E - sum(p["notional"] for p in opens.values()); notional = min(notional, free)
            if notional < MIN_NOT: R.skip("min_notional"); return False
            eq_entry = E
        else:
            notional = min(RISK * BANK / sf, BANK); eq_entry = BANK
        qty = notional / fill_px; c = cost.rt(coin, row); ce = 0.5 * c * notional
        cash -= ce
        p = dict(coin=coin, side=s.side, fill_t=t_bar, entry=fill_px, stop=stop, target=target, qty=qty, notional=notional, cost_entry=ce, eq_entry=eq_entry,
                 hold_until=t_bar + s.hold_s, cooldown_s=s.cooldown_s, tag=s.tag, kind=kind)
        opens[coin] = p
        R.fills.append(dict(t=t_bar, coin=coin, event="entry", price=fill_px, reason=kind, equity_after=cash + unreal(mark_open(t_bar))))
        return True
    while t < t1:
        if not opens and not active and not pending:
            nxt = []
            if mp < len(market): nxt.append(market[mp].t_sig)
            if lp < len(limits): nxt.append(limits[lp].t_sig)
            if not nxt: break
            t = max(t, (min(nxt) // HR) * HR)
            if t >= t1: break
        dday = day_of(t)
        if CARRY:
            for _p in opens.values():
                _c = CARRY(_p, t); cash -= _c; _p["carry"] = _p.get("carry", 0.0) + _c
        # new limit orders become active, new market signals become pending
        while mp < len(market) and market[mp].t_sig <= t: pending.append(market[mp]); mp += 1
        while lp < len(limits) and limits[lp].t_sig <= t: active.append(limits[lp]); lp += 1
        # (1) due exits at this bar's open
        for p in list(opens.values()):
            r = mkt.row(p["coin"], t)
            if r is None: continue
            if flatten or t >= p["hold_until"]:
                close_pos(p, mkt.a[p["coin"]]["o"][r], "daily_stop" if flatten else "time", t, mark_open(t))
        flatten = False
        # (2) entries: collect fillable candidates, serve in (signal time, coin) order
        cands = []
        keep = []
        for s in pending:
            r = mkt.row(s.coin, t)
            if r is None:
                if t - s.t_sig >= FILL_TOL_S: R.skip("no_fill_bar")
                else: keep.append(s)
                continue
            cands.append(((s.t_sig, s.coin), "market", s, mkt.a[s.coin]["o"][r], r))
        pending = keep
        keepl = []
        for s in active:
            r = mkt.row(s.coin, t)
            if r is None: keepl.append(s); continue
            a = mkt.a[s.coin]
            if t >= s.exp_t: R.skip("limit_expired"); continue
            if s.side > 0 and a["l"][r] <= s.L:
                px = a["o"][r] if a["o"][r] <= s.L else s.L
                cands.append(((s.t_sig, s.coin), "limit", s, px, r))
            elif s.side > 0 and (a["h"][r] > s.T or a["l"][r] <= s.S): R.skip("limit_cancelled"); continue
            elif s.side < 0 and a["h"][r] >= s.L:
                px = a["o"][r] if a["o"][r] >= s.L else s.L
                cands.append(((s.t_sig, s.coin), "limit", s, px, r))
            elif s.side < 0 and (a["l"][r] < s.T or a["h"][r] >= s.S): R.skip("limit_cancelled"); continue
            else: keepl.append(s)
        active = keepl
        for key, kind, s, px, r in sorted(cands, key=lambda x: (x[0], 0 if x[1] == "market" else 1)):
            ok = try_enter(s, px, t, kind)
            if not ok and kind == "limit": pass
            if ok: opens[s.coin]["entry_bar_limit"] = (kind == "limit")
        # (3) stop / target scan over this bar
        for p in list(opens.values()):
            r = mkt.row(p["coin"], t)
            if r is None: continue
            a = mkt.a[p["coin"]]; o, h, l = a["o"][r], a["h"][r], a["l"][r]; a_ = p["side"]
            p["last"] = a["c"][r]
            skip_tgt = p.get("entry_bar_limit") and p["fill_t"] == t
            hit = None
            if a_ == 1:
                if o <= p["stop"]: hit = (o, "stop_gap")
                elif l <= p["stop"]: hit = (p["stop"], "stop")
                elif not skip_tgt and o >= p["target"]: hit = (o, "target_gap")
                elif not skip_tgt and h >= p["target"]: hit = (p["target"], "target")
            else:
                if o >= p["stop"]: hit = (o, "stop_gap")
                elif h >= p["stop"]: hit = (p["stop"], "stop")
                elif not skip_tgt and o <= p["target"]: hit = (o, "target_gap")
                elif not skip_tgt and l <= p["target"]: hit = (p["target"], "target")
            if hit:
                marks = {q["coin"]: q.get("last", q["entry"]) for q in opens.values()}
                close_pos(p, hit[0], hit[1], t + (0 if hit[1].endswith("gap") else HR), marks)
        # (4) mark at bar close, equity, daily stop
        marks = {}
        for p in opens.values():
            r = mkt.row(p["coin"], t)
            if r is not None: p["last"] = mkt.a[p["coin"]]["c"][r]
            marks[p["coin"]] = p.get("last", p["entry"])
        eq = cash + unreal(marks)
        R.equity.append((t + HR, eq))
        if book:
            if dday != cur_day: cur_day = dday; day_start = eq if day_of(t - HR) != dday else last_eq   # first 1h close of the Denver day (Amendment 2 sec 6.2); if idle-skipped, equity was constant = last_eq
            elif eq <= (1 - DLS) * day_start and opens:
                flatten = True; blocked_day = dday
            elif eq <= (1 - DLS) * day_start: blocked_day = dday
        last_eq = eq
        t += HR
    for p in opens.values(): R.open_at_end.append(dict(coin=p["coin"], fill_t=p["fill_t"], entry=p["entry"]))
    R.final_equity = cash + unreal({p["coin"]: p.get("last", p["entry"]) for p in opens.values()})
    return R

def block_bounds(block, t_end=C.END_EXCL):
    return (C.TRAIN_START, C.TRAIN_END_EXCL) if block == "train" else (C.TRAIN_END_EXCL, t_end)
