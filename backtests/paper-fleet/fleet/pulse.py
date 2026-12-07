"""Pulse (order-flow rhythm) features computed from public trade prints at decision time. Veto/skip/exit use only."""
import math
from .indicators import mean_std, ols_slope

def merge(trades, by_side=False):
    """Collapse trade records sharing an identical timestamp into ONE order BEFORE any gap/burst computation
    (~57% of Coinbase BTC records share timestamps; Solana same-block swaps share block time). by_side=True keeps buys and
    sells at the same timestamp separate (used only for buy-only features)."""
    m = {}
    for t in trades:
        k = (round(t["ts"], 6), t["side"]) if by_side else round(t["ts"], 6)
        if k in m:
            m[k]["notional"] += t["notional"]
            if t.get("wallet") and t["wallet"] not in m[k]["wallets"]: m[k]["wallets"].append(t["wallet"])
        else:
            m[k] = dict(ts=t["ts"], side=t["side"], notional=t["notional"], wallets=[t["wallet"]] if t.get("wallet") else [])
        if not by_side and m[k]["side"] != t["side"]: m[k]["side"] = "mixed"
    return sorted(m.values(), key=lambda x: x["ts"])

CLOCKWORK = {"last_n_orders": 200, "min_orders": 50, "cv_max": 0.5}
CONC = {"cex_last_n_orders": 200, "cex_max_order_share": 0.25,
        "dex_window_s": 3600, "dex_min_buys": 20, "dex_max_wallet_buy_share": 0.25}
FADE = {"window_s": 600, "min_gaps": 20, "slope_per_min": 0.10}

def clockwork(orders):
    o = orders[-CLOCKWORK["last_n_orders"]:]
    if len(o) < CLOCKWORK["min_orders"]:
        return None, len(o)
    gaps = [b["ts"] - a["ts"] for a, b in zip(o[:-1], o[1:])]
    m, sd = mean_std(gaps)
    if not m:
        return None, len(o)
    return sd / m, len(o)

def concentration(orders, trades, is_dex, now):
    if not is_dex:
        o = orders[-CONC["cex_last_n_orders"]:]
        if len(o) < CLOCKWORK["min_orders"]:
            return None, "insufficient orders"
        tot = sum(x["notional"] for x in o)
        return (max(x["notional"] for x in o) / tot if tot else None), "max single aggressor order share of notional (last 200 orders)"
    buys = [t for t in trades if t["side"] == "buy" and t["ts"] >= now - CONC["dex_window_s"] and t.get("wallet")]
    if len(buys) < CONC["dex_min_buys"]:
        return None, f"insufficient buys in last 60 min ({len(buys)})"
    by = {}
    for t in buys: by[t["wallet"]] = by.get(t["wallet"], 0) + t["usd"]
    tot = sum(by.values())
    return (max(by.values()) / tot if tot else None), "top wallet share of buy USD (last 60 min)"

def pulse_flags(trades, is_dex, now):
    orders = merge(trades)
    cv, n = clockwork(orders)
    conc, cdef = concentration(orders, trades, is_dex, now)
    th = CONC["dex_max_wallet_buy_share"] if is_dex else CONC["cex_max_order_share"]
    flags = []
    if cv is not None and cv < CLOCKWORK["cv_max"]: flags.append("clockwork")
    if conc is not None and conc > th: flags.append("concentration")
    return dict(cv=cv, n_orders=n, conc=conc, conc_def=cdef, flags=flags, n_raw=len(trades), n_merged=len(orders),
                measured=(cv is not None or conc is not None))

def fading(trades, now):
    """Overseer 2 locked definition, clause 1 (log-gap slope). Clause 2 (EWMA vs peak since first trade) needs the
    token's full trade history: not measured. Returns (is_fading or None if not measured, slope, n_gaps, note)."""
    if not trades or min(t["ts"] for t in trades) > now - FADE["window_s"]:
        return None, None, 0, "trades do not cover the trailing 10 min"
    buys = [o for o in merge(trades, by_side=True) if o["side"] == "buy" and o["ts"] >= now - FADE["window_s"]]
    gaps = [(b["ts"], b["ts"] - a["ts"]) for a, b in zip(buys[:-1], buys[1:]) if b["ts"] - a["ts"] > 0]
    if len(gaps) < FADE["min_gaps"]:
        return None, None, len(gaps), "fewer than 20 buy-to-buy gaps in trailing 10 min"
    xs = [(t - now) / 60 for t, _ in gaps]; ys = [math.log(g) for _, g in gaps]
    s = ols_slope(xs, ys)
    if s is None:
        return None, None, len(gaps), "slope undefined"
    return s > FADE["slope_per_min"], s, len(gaps), "ok"
