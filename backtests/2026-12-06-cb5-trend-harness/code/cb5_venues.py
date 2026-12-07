"""CB-5 venue table (CONDITIONS section 4 as updated by REPORT-SPEC-CB5-2026-12-06.md): same trade log, only the cost per side changes. Descriptive only:
never used for selection and never a gate. Binance.US: full fee and net row labelled "status per owner" (the Owner via Lead Brain, 2026-12-06 17:26 MST),
ranked by fee among the jurisdiction-usable venues. Kraken stays the pass/fail venue."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "_harness"))
import hx_core as H, hx_pool as P
import cb5_labels as L

FEES = os.path.join(HERE, "cb5_venue_fees.json")

def load_venues():
    d = json.load(open(FEES)); out = []
    for v in d["venues"]:
        mt = v["jurisdiction"].startswith("yes")
        status = L.BINANCE_US_STATUS if v["name"].startswith("Binance.US") else (L.KRAKEN_STATUS if v["name"].startswith("Kraken") else "")
        out.append(dict(v, jurisdiction_usable=mt, status=status))
    return out

def rank_venues(venues=None):
    """(ranked jurisdiction-usable venues by rising taker fee, not-ranked venues by rising fee). Binance.US ranks by fee like any other jurisdiction venue."""
    venues = venues or load_venues()
    a = sorted([v for v in venues if v["jurisdiction_usable"]], key=lambda v: (v["taker"], v["name"])); b = sorted([v for v in venues if not v["jurisdiction_usable"]], key=lambda v: (v["taker"], v["name"]))
    return a, b

def with_cost(coins, per_side=None, zero=False):
    """shallow copy of the coin dict with cost per side replaced (venue taker fee, no spread) or zero (before fees). Prices and ts are shared, not copied."""
    out = {}
    for k, v in coins.items():
        w = dict(v); w["cs"] = 0.0 if zero else float(per_side); out[k] = w
    return out

def block_stats(cfg, coins, which, cost_mult=1.0):
    """stats of one config on Block `which` at the coins' own cs: trade stats (n, win rate, mean net, t trade, t cluster), pooled equal-sleeve daily total return,
    max drawdown, annualised Sharpe."""
    tr = P.pooled_trades(cfg, coins, which, cost_mult); ts = P.trade_gate_stats(tr)
    D, cnt = P.pooled_daily([cfg], coins, which, cost_mult); x = D[0][~np.isnan(D[0])]
    return dict(n=ts["n"], win_rate=ts["win_rate"], mean_net=ts["mean_net"], t_trade=ts["t_trade"], t_cluster=ts["t_cluster"], t_gate=ts["t_gate"], censored=ts["censored"],
                total_return=H.total_return(x) if len(x) else None, max_dd=H.max_drawdown(x) if len(x) else None, sharpe=H.sharpe_ann(x) if len(x) else None, days=int(len(x)))

def venue_rows(cfg, coins, which):
    """rows: before fees, after fees (Kraken-primary, per-coin spread), after fees 2x, then every venue at its taker fee on the same position paths.
    Returns list of dict(label, kind, fee, status, stats)."""
    rows = [dict(label="before fees (no fee, no spread)", kind="before", fee=0.0, status="", stats=block_stats(cfg, with_cost(coins, zero=True), which)),
            dict(label="after fees: Kraken-primary rule (pass/fail row)", kind="rule", fee=None, status=L.KRAKEN_STATUS, stats=block_stats(cfg, coins, which)),
            dict(label="after fees: Kraken-primary rule x2", kind="rule2x", fee=None, status="", stats=block_stats(cfg, coins, which, 2.0))]
    a, b = rank_venues()
    for i, v in enumerate(a, 1):
        rows.append(dict(label=f"venue rank {i} (jurisdiction-usable): {v['name']}", kind="venue", fee=v["taker"], status=v["status"], tier=v["tier"], source=v["source"], jurisdiction=v["jurisdiction"],
                         stats=block_stats(cfg, with_cost(coins, v["taker"]), which)))
    for v in b:
        rows.append(dict(label=f"not ranked (the Owner’s jurisdiction not confirmed): {v['name']}", kind="venue-unranked", fee=v["taker"], status=v["status"], tier=v["tier"], source=v["source"], jurisdiction=v["jurisdiction"],
                         stats=block_stats(cfg, with_cost(coins, v["taker"]), which)))
    return rows
