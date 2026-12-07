"""SHORT-ALLOWED COPY of 2026-12-04-four-mood/code/fm_engine.py (sha 8c0fe876...2620) built by build_fm_copy.py; long path unchanged; see the builder."""
"""four-mood engine (PREREG sections 2, 3, 5, 6, 8 RF-HOLD, 9). Pure functions of the arrays passed in; the real-data loader lives in
run_fourmood.py / count_signals.py. Signal at close of bar s, fill at the open of bar s+1 (+1 more bar on the delayed row)."""
import math
import numpy as np
from fm_params import H, BANK, rt, delay_of, FM_VARIANTS
import fm_regime as RG
from killswitch import KillSwitch, stale_ok
SUB_ID = {"CALM": 1, "RANGE": 2, "NERV": 3}; SUB_NAME = {1: "CALM", 2: "RANGE", 3: "NERV"}
SHORTS = False     # SA switch: add the mirror (short) entries; must be set before Coin objects are built
CARRY = None       # SA hook: CARRY(p, coin, t) -> USD carry due for open position p up to time t
SHORT_OK = None    # SA hook: SHORT_OK(coin, t)
def scan_short(st, tgt, o, h, l):
    """short: stop first; a bar opening beyond a level fills at its open"""
    if o >= st: return o, "stop_gap"
    if h >= st: return st, "stop"
    if tgt is not None:
        if o <= tgt: return o, "target_gap"
        if l <= tgt: return tgt, "target"
    return None, None

class Coin:
    """one coin on a global hourly grid G (int64 open times). Missing hours: present=False, prices NaN."""
    def __init__(s, name, G, ts, o, h, l, c, v, placeholder, P):
        s.name = name; s.G = G; n = len(G)
        pos = ((np.asarray(ts, np.int64) - G[0]) // H).astype(np.int64)
        assert (G[pos] == ts).all()
        s.present = np.zeros(n, bool); s.present[pos] = True
        s.o, s.h, s.l, s.c = (np.full(n, np.nan) for _ in range(4))
        s.o[pos], s.h[pos], s.l[pos], s.c[pos] = o, h, l, c
        s.ph = np.zeros(n, bool); s.ph[pos] = placeholder
        s.pos = pos; s.native = (np.asarray(ts, np.int64), o, h, l, c)
        s.first_g = int(pos[0]); s.set_params(P)
    def set_params(s, P):
        ts, o, h, l, c = s.native
        F, raw, conf = RG.regimes(ts, o, h, l, c, P)
        n = len(s.G); s.P = P
        def grid(x, fill=np.nan, dt=float):
            out = np.full(n, fill, dtype=dt); out[s.pos] = x; return out
        s.F = {k: grid(v) for k, v in F.items()}
        s.raw = grid(raw, RG.UNKNOWN, np.int8); s.conf = grid(conf, RG.UNKNOWN, np.int8)
        s.intent_base = s.intents(P)
    def intents(s, P):
        """sub-strategy intent at each signal bar (0 none). Built from bars <= s only."""
        n = len(s.G); out = np.zeros(n, np.int8); c, h, conf, T = s.c, s.h, s.conf, s.F["T"]
        def prior_max(N):
            m = np.full(n, np.nan)
            if n > N:
                w = np.lib.stride_tricks.sliding_window_view(h, N)[:-1]       # windows h[s-N..s-1]
                m[N:] = w.max(axis=1)                                           # NaN if any missing
            return m
        with np.errstate(invalid="ignore"):
            calm = (conf == RG.CALM) & (T >= P["T_TREND"]) & (c > prior_max(P["BO_C"]))
            rng = (conf == RG.RANGING) & (c <= s.F["LL"] + P["ZONE"] * (s.F["HH"] - s.F["LL"]))
            nerv = (conf == RG.NERVOUS) & (T >= P["T_TREND"]) & (c > prior_max(P["BO_N"]))
        out[calm] = 1; out[rng] = 2; out[nerv] = 3
        if SHORTS:
            lo = s.l
            def prior_min(N):
                m = np.full(n, np.nan)
                if n > N:
                    w = np.lib.stride_tricks.sliding_window_view(lo, N)[:-1]
                    m[N:] = w.min(axis=1)
                return m
            with np.errstate(invalid="ignore"):
                calm_s = (conf == RG.CALM) & (T <= -P["T_TREND"]) & (c < prior_min(P["BO_C"]))
                rng_s = (conf == RG.RANGING) & (c >= s.F["HH"] - P["ZONE"] * (s.F["HH"] - s.F["LL"]))
                nerv_s = (conf == RG.NERVOUS) & (T <= -P["T_TREND"]) & (c < prior_min(P["BO_N"]))
            z = out == 0
            out[calm_s & z] = -1; out[rng_s & z] = -2; out[nerv_s & z] = -3
        out[np.isnan(s.F["atr"])] = 0
        return out
    def payload(s, sub, i, P):
        """(atr, target, stop_abs) from the signal bar i"""
        a = s.F["atr"][i]
        if sub == 2:
            HH, LL = s.F["HH"][i], s.F["LL"][i]
            return a, (HH + LL) / 2, LL - P["STOP_R"] * a
        if sub == -2:
            HH, LL = s.F["HH"][i], s.F["LL"][i]
            return a, (HH + LL) / 2, HH + P["STOP_R"] * a
        return a, None, None

def scan(side_long_stop, tgt, o, h, l):
    """long only: stop first; a bar opening beyond a level fills at its open"""
    st = side_long_stop
    if o <= st: return o, "stop_gap"
    if l <= st: return st, "stop"
    if tgt is not None:
        if o >= tgt: return o, "target_gap"
        if h >= tgt: return tgt, "target"
    return None, None

def run_book(coins, P, row, a_ts, b_ts, subs=("CALM", "RANGE", "NERV"), unit_frac=1.0, intent_override=None, elig=None, record_daily=True):
    """FM book. coins: list of Coin on the same grid. Entries with fill time in [a_ts, b_ts). Returns dict(trades, censored, daily, skips, events).
    intent_override: {coin: int8 array} replaces the intents (shuffled-timing control). elig: {coin: first eligible fill ts}."""
    G = coins[0].G; d = delay_of(row); allowed = {SUB_ID[x] for x in subs}
    ga = int(max(0, (a_ts - G[0]) // H)); gb = int(min(len(G), (b_ts - G[0]) // H))
    rts = {c.name: rt(c.name, row) for c in coins}
    names = sorted(c.name for c in coins); byname = {c.name: c for c in coins}
    intent = {c.name: (intent_override[c.name] if intent_override else c.intent_base) for c in coins}
    cash = BANK; open_ = {}; trades = []; daily = []; skips = {}; ks = KillSwitch(P, BANK)
    last_exit = {n: -10**9 for n in names}; last_nerv = {n: -10**9 for n in names}; marks = {}
    def sk(k): skips[k] = skips.get(k, 0) + 1
    def equity():
        return cash + sum(p["units"] * marks.get(n, p["E"]) for n, p in open_.items())
    eq_last_close = BANK
    def close_pos(n, X, g, reason):
        nonlocal cash
        p = open_.pop(n); c = rts[n] / 2
        if CARRY:
            _c = CARRY(p, n, int(G[g])); cash -= _c; p["carry"] = p.get("carry", 0.0) + _c
        exit_cost = c * abs(p["units"]) * X; cash += p["units"] * X - exit_cost
        gross = p["units"] * (X - p["E"]); cost = p["entry_cost"] + exit_cost; net = gross - cost - p.get("carry", 0.0)
        marks[n] = X
        tr = dict(coin=n, sub=SUB_NAME[abs(p["sub"])], sig_g=p["sig_g"], entry_g=p["g"], entry_ts=int(G[p["g"]]), E=p["E"], notional=p["notional"],
                  units=p["units"], size=p["size"], stop0=p["stop0"], target=p["tgt"], exit_g=g, exit_ts=int(G[g]), X=X, reason=reason,
                  gross=gross, cost=cost, net=net, ret=net / p["notional"], eq_entry=p["eq_entry"], hold_bars=g - p["g"], side=("long" if p["sub"] > 0 else "short"), carry=p.get("carry", 0.0),
                  regime_at_signal=int(byname[n].conf[p["sig_g"]]))
        tr["equity_after"] = equity(); trades.append(tr); last_exit[n] = g; ks.on_trade_closed(g, net)
    for g in range(ga, gb):
        t_open = int(G[g])
        for n in names:
            x = byname[n]
            if x.present[g]: marks[n] = x.o[g]
        if CARRY:
            for _n, _p in open_.items():
                _c = CARRY(_p, _n, t_open); cash -= _c; _p["carry"] = _p.get("carry", 0.0) + _c
        # (1a) kill-switch flatten
        if ks.flatten:
            for n in list(open_):
                if byname[n].present[g]: close_pos(n, byname[n].o[g], g, "kill_flatten")
            if not open_: ks.flatten = False
        # (1b) time stops
        for n in list(open_):
            p = open_[n]
            if byname[n].present[g] and g >= p["g"] + p["hold"]: close_pos(n, byname[n].o[g], g, "time")
        # (1c) entries due at this open
        if t_open >= a_ts:
            for n in names:
                x = byname[n]; s_ = g - 1 - d                 # original signal bar
                if s_ < 1: continue
                sub = int(intent[n][s_])
                if sub == 0 or abs(sub) not in allowed: continue
                if elig and t_open < elig.get(n, 0): sk("not_eligible"); continue
                if not x.present[g]: sk("no_fill_bar"); continue
                if not stale_ok(x.present, x.ph, G, g - 1): sk("K5_stale"); continue
                if n in open_: sk("already_open"); continue
                if sub < 0 and SHORT_OK and not SHORT_OK(n, t_open): sk("short_no_carry_data"); continue
                if g < last_exit[n] + P["COOLDOWN"]: sk("cooldown"); continue
                if abs(sub) == 3 and g < last_nerv[n] + P["NERV_SPACING"]: sk("nerv_spacing"); continue
                ok, why = ks.can_enter(g, t_open, len(open_), eq_last_close)
                if not ok: sk(why); continue
                E = x.o[g]; atr, tgt, stop_r = x.payload(sub, s_, P)
                if not (atr > 0): sk("atr_missing"); continue
                if sub == 2:
                    if E >= tgt or E <= stop_r: sk("fill_outside_bracket"); continue
                    stop, trail, hold = stop_r, None, P["HOLD_R"]
                elif sub == 1: stop, trail, hold = E - P["STOP_C"] * atr, P["TRAIL_C"] * atr, P["HOLD_C"]
                elif sub == 3: stop, trail, hold = E - P["STOP_N"] * atr, P["TRAIL_N"] * atr, P["HOLD_N"]
                elif sub == -2:
                    if E <= tgt or E >= stop_r: sk("fill_outside_bracket"); continue
                    stop, trail, hold = stop_r, None, P["HOLD_R"]
                elif sub == -1: stop, trail, hold = E + P["STOP_C"] * atr, P["TRAIL_C"] * atr, P["HOLD_C"]
                else: stop, trail, hold = E + P["STOP_N"] * atr, P["TRAIL_N"] * atr, P["HOLD_N"]
                size = P["NERV_SIZE"] if abs(sub) == 3 else 1.0
                eq = eq_last_close
                if not SHORTS: notional = min(unit_frac * size * eq, cash / (1 + rts[n] / 2))
                else:
                    gross_open = sum(abs(q["units"]) * marks.get(m, q["E"]) for m, q in open_.items())
                    notional = min(unit_frac * size * eq, max(0.0, equity() - gross_open) / (1 + rts[n] / 2))
                if notional <= 0: sk("no_cash"); continue
                sgn = 1 if sub > 0 else -1
                units = sgn * notional / E; ec = rts[n] / 2 * notional; cash -= sgn * notional + ec
                open_[n] = dict(sub=sub, sig_g=s_, g=g, E=E, units=units, notional=notional, entry_cost=ec, stop=stop, stop0=stop, tgt=tgt,
                                trail=trail, hh=E, hold=hold, size=size, eq_entry=eq)
                if abs(sub) == 3: last_nerv[n] = g
        # (2) stop / target scan, (3) trailing update
        for n in list(open_):
            x = byname[n]
            if not x.present[g]: continue
            p = open_[n]; X, why = (scan if p["sub"] > 0 else scan_short)(p["stop"], p["tgt"], x.o[g], x.h[g], x.l[g])
            if X is not None: close_pos(n, X, g, why); continue
            if p["trail"] is not None and p["sub"] > 0:
                p["hh"] = max(p["hh"], x.h[g]); p["stop"] = max(p["stop"], p["hh"] - p["trail"])
            elif p["trail"] is not None:
                p["hh"] = min(p["hh"], x.l[g]); p["stop"] = min(p["stop"], p["hh"] + p["trail"])
        # (4) mark at close, kill switch
        for n in names:
            x = byname[n]
            if x.present[g]: marks[n] = x.c[g]
        eq = equity(); eq_last_close = eq; tc = t_open + H
        ks.on_close(g, tc, eq)
        if record_daily: daily.append((tc, eq))
    censored = [dict(coin=n, entry_ts=int(G[p["g"]]), E=p["E"], mark=marks.get(n), unrealized=p["units"] * (marks.get(n, p["E"]) - p["E"]) - p["entry_cost"]) for n, p in open_.items()]
    return dict(trades=trades, censored=censored, hourly=daily, skips=skips, events=ks.events)

def daily_from_hourly(hourly, a_ts, b_ts, eq0=BANK):
    """equity at every America/Denver midnight close inside (a_ts, b_ts], plus b_ts; first point = eq0 at a_ts"""
    from datetime import datetime
    from zoneinfo import ZoneInfo
    DEN = ZoneInfo("America/Denver"); out = [(a_ts, eq0)]
    for tc, e in hourly:
        if tc <= a_ts or tc > b_ts: continue
        if datetime.fromtimestamp(tc, DEN).hour == 0 or tc == b_ts: out.append((tc, e))
    return out

def run_rfhold(coins, P, row, a_ts, b_ts, unit_frac=1.0, conf_override=None, elig=None):
    """regime filter alone: exposure 1 (CALM/RANGING), 0.5 (NERVOUS), 0 otherwise; change fills at next open (+delay)."""
    G = coins[0].G; d = delay_of(row)
    ga = int(max(0, (a_ts - G[0]) // H)); gb = int(min(len(G), (b_ts - G[0]) // H))
    names = sorted(c.name for c in coins); byname = {c.name: c for c in coins}; rts = {n: rt(n, row) for n in names}
    cash = BANK; units = {n: 0.0 for n in names}; tgt = {n: 0.0 for n in names}; marks = {}; hourly = []; segs = []; seg = None; nchg = 0
    def equity(): return cash + sum(units[n] * marks.get(n, 0.0) for n in names)
    for g in range(ga, gb):
        t_open = int(G[g])
        for n in names:
            if byname[n].present[g]: marks[n] = byname[n].o[g]
        for n in names:
            x = byname[n]; s_ = g - 1 - d
            if s_ < 0 or not x.present[g]: continue
            cf = int((conf_override[n] if conf_override else x.conf)[s_])
            e = 1.0 if cf in (RG.CALM, RG.RANGING) else (0.5 if cf == RG.NERVOUS else 0.0)
            if (elig and t_open < elig.get(n, 0)) or t_open < a_ts: e = 0.0
            if e != tgt[n]:
                eq = equity()
                if seg is None and e > 0 and all(tgt[m] == 0 for m in names): seg = dict(start_ts=t_open, eq0=eq, coins=set())
                want = e * unit_frac * eq / x.o[g]; du = want - units[n]
                if du > 0: du = min(du, cash / (x.o[g] * (1 + rts[n] / 2)))
                cost = rts[n] / 2 * abs(du) * x.o[g]; cash -= du * x.o[g] + cost; units[n] += du; tgt[n] = e; nchg += 1
                if seg is not None: seg["coins"].add(n)
                if seg is not None and all(tgt[m] == 0 for m in names):
                    eq1 = equity(); segs.append(dict(start_ts=seg["start_ts"], end_ts=t_open, ret=eq1 / seg["eq0"] - 1, bars=(t_open - seg["start_ts"]) // H, coins=",".join(sorted(seg["coins"])))); seg = None
        for n in names:
            if byname[n].present[g]: marks[n] = byname[n].c[g]
        eqc = equity()
        if g == gb - 1: eqc -= sum(rts[n] / 2 * units[n] * marks.get(n, 0.0) for n in names)   # liquidation cost at block end
        hourly.append((t_open + H, eqc))
    return dict(segments=segs, open_segment=seg, hourly=hourly, changes=nchg)

def run_bh(coins, row, a_ts, b_ts, elig=None):
    """buy-and-hold (PREREG section 9): equal weight of the coins eligible at a_ts; re-split equally once each time another coin becomes eligible
    (sells first, then buys); RT/2 cost on every traded notional; liquidation cost charged on the last bar."""
    G = coins[0].G; ga = int(max(0, (a_ts - G[0]) // H)); gb = int(min(len(G), (b_ts - G[0]) // H))
    names = sorted(c.name for c in coins); byname = {c.name: c for c in coins}; rts = {n: rt(n, row) for n in names}
    cash = BANK; units = {n: 0.0 for n in names}; marks = {}; hourly = []; held = set(); events = []
    for g in range(ga, gb):
        t_open = int(G[g])
        for n in names:
            if byname[n].present[g]: marks[n] = byname[n].o[g]
        ready = {n for n in names if byname[n].present[g] and t_open >= (elig or {}).get(n, 0)}
        if ready - held:
            new = held | ready; eq = cash + sum(units[n] * marks[n] for n in held); tgt = eq / len(new)
            for n in sorted(held):                          # sells
                du = tgt / marks[n] - units[n]
                if du < 0: cash += -du * marks[n] * (1 - rts[n] / 2); units[n] += du
            for n in sorted(new - held):                    # buys with the cash available, cost included
                spend = min(tgt, cash); units[n] = spend / (1 + rts[n] / 2) / marks[n]; cash -= spend
            held = new; events.append((t_open, sorted(new)))
        for n in names:
            if byname[n].present[g]: marks[n] = byname[n].c[g]
        eqc = cash + sum(units[n] * marks.get(n, 0.0) for n in held)
        if g == gb - 1: eqc -= sum(rts[n] / 2 * units[n] * marks[n] for n in held)
        hourly.append((t_open + H, eqc))
    return dict(hourly=hourly, events=events)
