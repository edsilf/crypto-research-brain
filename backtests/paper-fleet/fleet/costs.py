# 2026-12-04 23:58 MST pointer, reworded 2026-12-05 00:16 MST: Jupiter Terms of Use (file dated 21 January 2025) state that Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States." Quote-API use and costs are research measurements by a US-located reader, with that Terms fact attached. See references/2026-12-05-jupiter-wording-correction.md, references/2026-12-04-jupiter-research-only-flag.md and references/2026-12-04-jupiter-terms-check.md.
"""Measured execution costs at fill time (public books / public quotes only; nothing is ever submitted)."""
import time
from . import config
from .http import DataError

USDC = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"

def _kraken_book(client, sym):
    pair = config.KRAKEN_PAIR[sym]
    r = client.get("https://api.kraken.com/0/public/Depth", params={"pair": pair, "count": 100})
    if r.get("error"): raise DataError(str(r["error"]))
    k = list(r["result"])[0]; d = r["result"][k]
    bids = [(float(x[0]), float(x[1])) for x in d["bids"]]; asks = [(float(x[0]), float(x[1])) for x in d["asks"]]
    return bids, asks, f"kraken:/0/public/Depth?pair={pair}"

def _coinbase_book(client, sym):
    b = client.get(f"https://api.exchange.coinbase.com/products/{sym}-USD/book", params={"level": 2})
    return ([(float(p), float(q)) for p, q, *_ in b["bids"]], [(float(p), float(q)) for p, q, *_ in b["asks"]],
            f"coinbase:/products/{sym}-USD/book?level=2 (FALLBACK: Kraken book unavailable)")

def cex_book(client, sym):
    """Kraken public Depth is the primary (venue = Kraken Pro, amendment 2026-12-03 23:26); Coinbase L2 is a logged fallback."""
    try:
        bids, asks, src = _kraken_book(client, sym)
        if not bids or not asks: raise DataError("empty kraken book")
    except Exception:
        bids, asks, src = _coinbase_book(client, sym)
    if not bids or not asks: raise DataError(f"empty book {sym}")
    return dict(bids=bids, asks=asks, source=src, ts=time.time())

def cex_book_coinbase(client, sym):
    bids, asks, src = _coinbase_book(client, sym)
    return dict(bids=bids, asks=asks, source=src.replace(" (FALLBACK: Kraken book unavailable)", " (legacy rule book)"), ts=time.time())

def walk(book, side, notional_usd):
    """side 'buy' walks asks, 'sell' walks bids. Returns measured cost vs mid."""
    bb, ba = book["bids"][0][0], book["asks"][0][0]
    mid = (bb + ba) / 2
    levels = book["asks"] if side == "buy" else book["bids"]
    rem = notional_usd; qty = 0.0; spent = 0.0; short = False
    for p, q in levels:
        take = min(rem, p * q)
        qty += take / p; spent += take; rem -= take
        if rem <= 1e-9: break
    if rem > 1e-9:
        p = levels[-1][0]; qty += rem / p; spent += rem; short = True
    vwap = spent / qty
    touch = ba if side == "buy" else bb
    adverse = (vwap - mid) / mid if side == "buy" else (mid - vwap) / mid
    walk_bps = abs(vwap - touch) / mid * 1e4
    return dict(mid=mid, bid=bb, ask=ba, spread_bps=(ba - bb) / mid * 1e4, half_spread_bps=(ba - bb) / mid * 5e3,
                slippage_bps=walk_bps, cost_frac=adverse, vwap=vwap, depth_exhausted=short,
                book_source=book["source"], book_ts=book["ts"])

def measure_cex(client, sym, side, notional_usd, cache):
    k = sym
    if k not in cache: cache[k] = cex_book(client, sym)
    return walk(cache[k], side, notional_usd)

def mint_decimals(client, mint, state):
    dc = state.setdefault("decimals", {})
    if mint in dc: return dc[mint]
    r = client.solana_rpc("getAccountInfo", [mint, {"encoding": "jsonParsed"}])
    d = int(r["value"]["data"]["parsed"]["info"]["decimals"]); dc[mint] = d
    return d

DEX_COMPONENTS = None      # set by run_fleet each run from dexcost.measure_components (dict) or None when not measurable

def measure_dex(client, coin, side, notional_usd, mid_usd, state):
    """Jupiter executable quote at the paper size (api.jup.ag, Metis). The fill price IS that executable price, so
    swap fee and impact are already in the fill (quote_cost vs fill = 0). Network USD is added; MEV is not (BLOCKED)."""
    from . import data as D
    dec = mint_decimals(client, coin["mint"], state)
    hint = mid_usd or coin.get("price_now")
    r = D.jupiter_exec(client, coin["mint"], side, notional_usd, dec, mid_hint=hint)
    q, fill = r["quote"], r["price"]
    impact = None
    try: impact = float(q.get("priceImpactPct")) * 1e4
    except (TypeError, ValueError): pass
    comp = DEX_COMPONENTS or {}
    net_usd = comp.get("network_usd_per_tx")
    # MEV is unmeasured / BLOCKED (GeckoTerminal dropped); do not include a heuristic from the archived tape
    allin = None if net_usd is None else max(0.0, net_usd / notional_usd)   # swap already in the fill
    return dict(mid=fill, dex_quote_cost_bps=0.0, price_impact_pct=q.get("priceImpactPct"), price_impact_bps=impact,
                network_cost_bps=None if net_usd is None else net_usd / notional_usd * 1e4,
                mev_allowance_bps=None, allin_leg_frac=allin,
                allin_leg_bps=None if allin is None else allin * 1e4,
                route="|".join(h["swapInfo"].get("label", "?") for h in q.get("routePlan", [])),
                quote_source=r["source"])
