"""Paper accounting by cost profile (see fleet/profiles.py). Positions fill GROSS at the reference price (live book mid
for CEX market entries, the level for stop/target fills, DexScreener mid for DEX). Each profile keeps its own cash:
at entry it books half of its round-trip cost estimate (entry leg measured twice); at exit it trues up to the
profile's round-trip cost using both measured legs. A profile whose cost is None (not measurable) stays None."""
import hashlib, random, math
from . import config, profiles as PF
from .indicators import mean_std

def new_book(segment):
    return dict(segment=segment, cash={p: config.BANKROLL for p in PF.table(segment)}, null_profiles=PF.static_null(segment),
                open=[], closed=0, wins=0, trade_rets=[], trade_rets_by={}, seq=0, day=None,
                day_start_equity=config.BANKROLL, skipped=[])

def prow(book):
    return PF.primary(book["segment"])

def unreal(pos, price):
    return (price - pos["entry"]) * pos["size"] if pos["side"] == "long" else (pos["entry"] - price) * pos["size"]

def equity(book, marks, profile=None):
    p = profile or prow(book)
    if p in book["null_profiles"]: return None
    e = book["cash"][p]
    for pos in book["open"]:
        e += unreal(pos, marks.get(pos["coin_key"], pos.get("last_mark", pos["entry"])))
    return e

def exposure(book, marks):
    return sum(abs(p["size"] * marks.get(p["coin_key"], p.get("last_mark", p["entry"]))) for p in book["open"])

def roll_day(book, today, marks):
    if book["day"] != today:
        book["day"] = today; book["day_start_equity"] = equity(book, marks)

def can_enter(book, coin_key, marks):
    if len(book["open"]) >= config.MAX_OPEN: return False, "max_open"
    if any(p["coin_key"] == coin_key for p in book["open"]): return False, "already_open_on_coin"
    if equity(book, marks) < book["day_start_equity"] * (1 - config.DAILY_LOSS_STOP): return False, "daily_loss_stop"
    return True, ""

def plan_size(book, ref_price, side, stop, target, stop_frac, target_frac, marks):
    if stop is None:
        stop = ref_price * (1 - stop_frac) if side == "long" else ref_price * (1 + stop_frac)
        target = ref_price * (1 + target_frac) if side == "long" else ref_price * (1 - target_frac)
    eq = equity(book, marks)
    dist = (ref_price - stop) if side == "long" else (stop - ref_price)
    if dist <= 0: return None, stop, target, eq, "stop_on_wrong_side"
    reward = (target - ref_price) if side == "long" else (ref_price - target)
    if reward / dist < config.MIN_RR - 1e-9: return None, stop, target, eq, f"rr_below_min({reward / dist:.2f})"
    size = config.RISK_PER_TRADE * eq / dist
    cap = config.MAX_EXPOSURE * eq - exposure(book, marks)
    if size * ref_price > cap: size = max(0.0, cap / ref_price)
    if size * ref_price < config.MIN_NOTIONAL: return None, stop, target, eq, "exposure_cap_full"
    return size, stop, target, eq, ""

def leg_meas(segment, cost):
    """one-leg measured cost fraction, or None"""
    if not cost or cost.get("error"): return None
    if segment == "cex": return cost["cost_frac"]
    return cost.get("allin_leg_frac")      # DEX: measured all-in leg cost incl. network + MEV allowance (None if any component unmeasured)

def open_position(book, *, method, coin, side, ref_price, ts, size, stop, target, eq, cost, max_hold_s,
                  checked_through, note="", prefix="S"):
    seg = book["segment"]; notional = size * ref_price
    m1 = leg_meas(seg, cost)
    entry_cost = {}
    for p in PF.table(seg):
        if seg == "dex":      # per-leg costs: the entry leg is measured now and charged in full
            lc = PF.table(seg)[p][1](coin["sym"], m1)
            if lc is None:
                if p not in book["null_profiles"]: book["null_profiles"].append(p)
                entry_cost[p] = None; continue
            entry_cost[p] = notional * lc
            book["cash"][p] -= entry_cost[p]
            continue
        rt = PF.rt_cost(seg, p, coin["sym"], None if m1 is None else 2 * m1)
        if rt is None:
            if p not in book["null_profiles"]: book["null_profiles"].append(p)
            entry_cost[p] = None; continue
        entry_cost[p] = notional * rt / 2
        book["cash"][p] -= entry_cost[p]
    book["seq"] += 1
    pos = dict(trade_id=f"{prefix}-{method.name}-{method.version}-{int(ts)}-{book['seq']}", coin_key=coin["key"],
               sym=coin["sym"], venue=coin.get("venue", ""), source=coin.get("source", ""), tier=coin["tier"],
               side=side, entry=ref_price, stop=stop, target=target, size=size, notional=notional, entry_ts=ts,
               max_hold_until=ts + max_hold_s, checked_through=checked_through, entry_cost=entry_cost,
               cost_entry=cost, meas_entry=m1, last_mark=ref_price, equity_at_entry=eq, note=note)
    book["open"].append(pos)
    return pos, ""

def close_position(book, pos, ref_price, ts, reason, cost):
    seg = book["segment"]
    gross = unreal(pos, ref_price)
    m2 = leg_meas(seg, cost)
    meas_rt = None if (pos["meas_entry"] is None or m2 is None) else pos["meas_entry"] + m2
    pnl, rtc = {}, {}
    for p in PF.table(seg):
        ec = pos["entry_cost"].get(p)
        if seg == "dex":
            lc2 = PF.table(seg)[p][1](pos["sym"], m2)
            if lc2 is None or ec is None:
                if p not in book["null_profiles"]: book["null_profiles"].append(p)
                pnl[p] = None; rtc[p] = None; continue
            exit_cost = pos["size"] * ref_price * lc2
            book["cash"][p] += gross - exit_cost
            pnl[p] = gross - ec - exit_cost
            rtc[p] = (ec + exit_cost) / ((pos["notional"] + pos["size"] * ref_price) / 2)
            continue
        rt = PF.rt_cost(seg, p, pos["sym"], meas_rt)
        if rt is None or ec is None:
            if p not in book["null_profiles"]: book["null_profiles"].append(p)
            pnl[p] = None; rtc[p] = None; continue
        total = (pos["notional"] + pos["size"] * ref_price) / 2 * rt    # round-trip cost on average leg notional
        book["cash"][p] += gross - (total - ec)
        pnl[p] = gross - total; rtc[p] = rt
    book["open"] = [p for p in book["open"] if p["trade_id"] != pos["trade_id"]]
    book["closed"] += 1
    pp = pnl[prow(book)]
    if pp is not None and pp > 0: book["wins"] += 1
    if pp is not None: book["trade_rets"].append(pp / pos["equity_at_entry"])
    return dict(exit=ref_price, exit_ts=ts, gross_pnl=gross, pnl_by=pnl, rt_cost_by=rtc, meas_rt=meas_rt,
                reason=reason, cost=cost)

def scan_bars_for_exit(pos, bars):
    for b in bars:
        ts, o, h, l, c = b[0], b[1], b[2], b[3], b[4]
        if ts <= pos["checked_through"]: continue
        pos["checked_through"] = ts
        if pos["side"] == "long":
            if o <= pos["stop"]: return o, ts + 3600, "stop_gap"
            if l <= pos["stop"]: return pos["stop"], ts + 3600, "stop"
            if o >= pos["target"]: return o, ts + 3600, "target_gap"
            if h >= pos["target"]: return pos["target"], ts + 3600, "target"
        else:
            if o >= pos["stop"]: return o, ts + 3600, "stop_gap"
            if h >= pos["stop"]: return pos["stop"], ts + 3600, "stop"
            if o <= pos["target"]: return o, ts + 3600, "target_gap"
            if l <= pos["target"]: return pos["target"], ts + 3600, "target"
    return None

def now_check(pos, price, now):
    if pos["side"] == "long":
        if price <= pos["stop"]: return "stop_at_run_price"
        if price >= pos["target"]: return "target_at_run_price"
    else:
        if price >= pos["stop"]: return "stop_at_run_price"
        if price <= pos["target"]: return "target_at_run_price"
    if now >= pos["max_hold_until"] - config.TIME_EXIT_TOLERANCE_S: return "time_stop"
    return None

def det_rng(*parts):
    return random.Random(int(hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()[:16], 16))

def _t(iso):
    import datetime as dt
    return dt.datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp()

def append_point(curve, ts_iso, value, now):
    v = None if value is None else round(value, 4)
    if curve and abs(_t(curve[-1][0]) - now) < 300: curve[-1] = [ts_iso, v]
    else: curve.append([ts_iso, v])

def stats(book):
    r = book["trade_rets"]; n = len(r)
    m, sd = mean_std(r)
    return dict(trade_count=book["closed"], win_rate=(book["wins"] / book["closed"]) if book["closed"] else None,
                sharpe=(m / sd) if (n >= 10 and sd) else None, t_stat=(m / (sd / math.sqrt(n))) if (n >= 10 and sd) else None)

def max_dd(curve):
    vals = [v for _, v in curve if v is not None]
    if len(vals) < 2: return None
    peak, dd = -1e18, 0.0
    for v in vals:
        peak = max(peak, v); dd = min(dd, v / peak - 1)
    return dd * 100
