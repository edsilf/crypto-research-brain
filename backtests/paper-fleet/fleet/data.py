"""Public market-data loaders. Every function returns closed 1h bars only (bar open ts + 3600 <= fetch time)
plus a separate current price. Nothing in here can trade."""
import time, json, os, datetime as dt
from . import config
from .http import DataError

H = 3600

def _closed(bars, now):
    """bars: list of (ts_open, o, h, l, c, v) any order -> ascending closed bars"""
    out = sorted({b[0]: b for b in bars if b[0] + H <= now}.values(), key=lambda b: b[0])
    return out

def coin_key_cex(sym):
    return f"CEX:{sym}"

def tier_of(sym):
    return "major" if sym in config.MAJORS else "alt"

# ---------------- CEX (Coinbase primary, Kraken fallback) ----------------
def cex_bars(client, sym, now, log):
    """returns dict(key, sym, bars, price_now, price_ts, source, venue, tier) or raises DataError"""
    errs = []
    try:
        raw = client.get(f"https://api.exchange.coinbase.com/products/{sym}-USD/candles", params={"granularity": 3600})
        if not isinstance(raw, list) or not raw:
            raise DataError(f"coinbase empty for {sym}")
        bars = [(int(r[0]), float(r[3]), float(r[2]), float(r[1]), float(r[4]), float(r[5])) for r in raw]
        cur = max(bars, key=lambda b: b[0])
        closed = _closed(bars, now)
        price = cur[4] if cur[0] + H > now else closed[-1][4]
        return dict(key=coin_key_cex(sym), sym=sym, bars=closed, price_now=price, price_ts=now,
                    source="coinbase:/products/{}-USD/candles".format(sym), venue="coinbase", tier=tier_of(sym),
                    price_note="close of in-progress 1h candle (latest trade)")
    except DataError as e:
        errs.append(str(e))
    pair = config.KRAKEN_PAIR.get(sym)
    if not pair:
        raise DataError("; ".join(errs) + f"; no kraken pair for {sym}")
    raw = client.get("https://api.kraken.com/0/public/OHLC", params={"pair": pair, "interval": 60})
    if raw.get("error"):
        raise DataError("; ".join(errs) + f"; kraken {raw['error']}")
    res = raw["result"]; k = [x for x in res if x != "last"][0]
    bars = [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[6])) for r in res[k]]
    cur = max(bars, key=lambda b: b[0])
    closed = _closed(bars, now)
    log("warn", f"{sym}: coinbase failed, using kraken fallback", detail="; ".join(errs))
    return dict(key=coin_key_cex(sym), sym=sym, bars=closed, price_now=cur[4], price_ts=now,
                source=f"kraken:/0/public/OHLC?pair={pair}", venue="kraken", tier=tier_of(sym),
                price_note="close of in-progress 1h candle (latest trade)")

def cex_trades(client, sym, now, need_window_s=600, max_pages=3):
    """Recent aggressor trades: list of dict(ts, side('buy'|'sell' = TAKER side), size, price, notional, wallet=None).
    Coinbase 'side' is the MAKER side, so taker side is the opposite. Pages back (after=<oldest trade_id>) up to
    max_pages x 1000 trades until the trailing need_window_s seconds are covered. Kraken Trades is the fallback."""
    try:
        out, after, pages = [], None, 0
        while pages < max_pages:
            params = {"limit": 1000}
            if after: params["after"] = after
            raw = client.get(f"https://api.exchange.coinbase.com/products/{sym}-USD/trades", params=params)
            pages += 1
            if not raw: break
            for t in raw:
                ts = dt.datetime.fromisoformat(t["time"].replace("Z", "+00:00")).timestamp()
                side = "buy" if t["side"] == "sell" else "sell"
                p_, s_ = float(t["price"]), float(t["size"])
                out.append(dict(ts=ts, side=side, size=s_, price=p_, notional=p_ * s_, wallet=None, tid=int(t["trade_id"])))
            oldest = min(out, key=lambda x: x["ts"])
            if oldest["ts"] <= now - need_window_s: break
            after = oldest["tid"]
        uniq = {t["tid"]: t for t in out}
        return sorted(uniq.values(), key=lambda x: x["ts"]), f"coinbase:/products/{sym}-USD/trades (pages={pages})"
    except DataError:
        pair = config.KRAKEN_PAIR[sym]
        raw = client.get("https://api.kraken.com/0/public/Trades", params={"pair": pair, "since": int((now - need_window_s - 60) * 1e9)})
        res = raw["result"]; k = [x for x in res if x != "last"][0]
        out = [dict(ts=float(r[2]), side="buy" if r[3] == "b" else "sell", size=float(r[1]), price=float(r[0]),
                    notional=float(r[0]) * float(r[1]), wallet=None) for r in res[k]]
        return sorted(out, key=lambda x: x["ts"]), f"kraken:/0/public/Trades?pair={pair}"

# ---------------- DEX memecoins ----------------
def _iso(ts):
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def dexscreener_tokens(client, mints):
    # Host api.dexscreener.com is allowlisted as of 2026-12-06 18:35 MST; this helper stays unused in the current pass.
    raise DataError("DexScreener token lookup is not wired into this pass (marks use Jupiter; rotation frozen)")
    """mint -> list of pairs (DexScreener /tokens/v1/solana, <=30 per call)"""
    out = {}
    mints = list(mints)
    for i in range(0, len(mints), 30):
        chunk = mints[i:i + 30]
        raw = client.get("https://api.dexscreener.com/tokens/v1/solana/" + ",".join(chunk))
        for p in raw or []:
            out.setdefault(p["baseToken"]["address"], []).append(p)
    return out

QUOTES = {"So11111111111111111111111111111111111111112": "SOL", "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v": "USDC"}

def _best_pair(pairs):
    ok = [p for p in pairs if p.get("quoteToken", {}).get("address") in QUOTES and p.get("liquidity", {}).get("usd")]
    return max(ok, key=lambda p: p["liquidity"]["usd"]) if ok else None

def rotate_memecoins(client, now, log, cex_syms):
    raise DataError("memecoin rotation frozen: GeckoTerminal still dropped; DexScreener listing path not re-enabled with the 2026-12-06 host allowlist")
    """Apply the documented MEME_RULE. Returns universe dict."""
    R = config.MEME_RULE
    chosen, notes = [], []
    # established tier
    try:
        mk = client.get("https://api.coingecko.com/api/v3/coins/markets",
                        params={"vs_currency": "usd", "category": "solana-meme-coins", "order": "volume_desc",
                                "per_page": 40, "page": 1})
        lst_path = os.path.join(config.DATA_DIR, "coingecko_coins_list.json")
        need = (not os.path.exists(lst_path)) or (now - os.path.getmtime(lst_path) > 20 * H)
        if need:
            lst = client.get("https://api.coingecko.com/api/v3/coins/list", params={"include_platform": "true"}, timeout=60)
            json.dump(lst, open(lst_path, "w"))
        lst = json.load(open(lst_path))
        mint_of = {c["id"]: (c.get("platforms") or {}).get("solana") for c in lst}
        cands = []
        for m in mk:
            sym = m["symbol"].upper()
            mint = mint_of.get(m["id"])
            if not mint or sym in cex_syms:
                continue
            cands.append((m["id"], sym, mint))
        ds = dexscreener_tokens(client, [c[2] for c in cands])
        E = R["established_tier"]
        for cid, sym, mint in cands:
            bp = _best_pair(ds.get(mint, []))
            if not bp:
                continue
            liq = bp["liquidity"]["usd"]; vol = (bp.get("volume") or {}).get("h24") or 0
            age_d = (now - (bp.get("pairCreatedAt") or now * 1000) / 1000) / 86400
            if liq >= E["min_liquidity_usd"] and vol >= E["min_vol24_usd"] and age_d >= E["min_pool_age_days"]:
                chosen.append(dict(key=f"DEX:{mint}", sym=sym, mint=mint, pool=bp["pairAddress"], dex=bp["dexId"],
                                   tier="meme", meme_tier="established", liquidity_usd=liq, vol24_usd=vol,
                                   pool_age_days=round(age_d, 1), coingecko_id=cid))
            if len([c for c in chosen if c["meme_tier"] == "established"]) >= E["take"]:
                break
    except DataError as e:
        log("error", "memecoin established tier failed", detail=str(e)); notes.append(f"established tier failed: {e}")
    # fresh tier (pump.fun graduates on PumpSwap)
    F = R["fresh_tier"]
    try:
        pools = []
        for page in (1, 2, 3):
            raw = client.get("https://api.geckoterminal.com/api/v2/networks/solana/dexes/pumpswap/pools",
                             params={"page": page, "sort": "h24_volume_usd_desc"})
            pools += raw.get("data", [])
        have = {c["mint"] for c in chosen}
        seen, cands = set(), []
        for p in pools:
            a = p["attributes"]; r = p["relationships"]
            base = r["base_token"]["data"]["id"].split("_", 1)[1]
            quote = r["quote_token"]["data"]["id"].split("_", 1)[1]
            if quote not in QUOTES or base in QUOTES or base in have or base in seen:
                continue
            created = dt.datetime.fromisoformat(a["pool_created_at"].replace("Z", "+00:00")).timestamp()
            if (now - created) / H < F["min_pool_age_hours"]:
                continue
            seen.add(base)
            cands.append(dict(base=base, pool=a["address"], name=a["name"], vol=float(a["volume_usd"]["h24"] or 0),
                              age_h=(now - created) / H))
        ds = dexscreener_tokens(client, [c["base"] for c in cands]) if cands else {}
        n = 0
        for c in sorted(cands, key=lambda x: -x["vol"]):
            pr = [p for p in ds.get(c["base"], []) if p["pairAddress"] == c["pool"]]
            if not pr:
                continue
            liq = pr[0].get("liquidity", {}).get("usd") or 0; vol = (pr[0].get("volume") or {}).get("h24") or 0
            if liq >= F["min_liquidity_usd"] and vol >= F["min_vol24_usd"]:
                chosen.append(dict(key=f"DEX:{c['base']}", sym=pr[0]["baseToken"]["symbol"].upper(), mint=c["base"],
                                   pool=c["pool"], dex="pumpswap", tier="meme", meme_tier="fresh", liquidity_usd=liq,
                                   vol24_usd=vol, pool_age_days=round(c["age_h"] / 24, 2)))
                n += 1
            if n >= F["take"]:
                break
    except DataError as e:
        log("error", "memecoin fresh tier failed", detail=str(e)); notes.append(f"fresh tier failed: {e}")
    return dict(rotation_id=dt.datetime.fromtimestamp(now, dt.timezone.utc).strftime("%Y-%m-%d"),
                created=_iso(now), rule=R, coins=chosen, notes=notes)

def dex_bars(client, coin, now):
    raise DataError("GeckoTerminal dropped; no allowed DEX OHLC source")
    raw = client.get(f"https://api.geckoterminal.com/api/v2/networks/solana/pools/{coin['pool']}/ohlcv/hour",
                     params={"aggregate": 1, "limit": 300, "currency": "usd"})
    lst = raw["data"]["attributes"]["ohlcv_list"]
    bars = [(int(r[0]), float(r[1]), float(r[2]), float(r[3]), float(r[4]), float(r[5])) for r in lst]
    return _closed(bars, now), f"geckoterminal:/networks/solana/pools/{coin['pool']}/ohlcv/hour"

def dex_prices(client, coins):
    raise DataError("DexScreener mid is not used; use jupiter_mark instead")
    """key -> (price, source) from DexScreener for the exact pool"""
    ds = dexscreener_tokens(client, [c["mint"] for c in coins])
    out = {}
    for c in coins:
        pr = [p for p in ds.get(c["mint"], []) if p["pairAddress"] == c["pool"]]
        if pr and pr[0].get("priceUsd"):
            out[c["key"]] = (float(pr[0]["priceUsd"]), f"dexscreener:/tokens/v1/solana/{c['mint'][:6]}.. pair {c['pool'][:6]}..")
    return out

def dex_trades(client, coin):
    raise DataError("GeckoTerminal dropped; no allowed DEX trade-tape source")
    """GeckoTerminal last <=300 trades (24h) -> list of dict(ts, side, usd, wallet, tx, price)"""
    raw = client.get(f"https://api.geckoterminal.com/api/v2/networks/solana/pools/{coin['pool']}/trades")
    out = []
    for t in raw.get("data", []):
        a = t["attributes"]
        if a.get("is_anomalous"):
            continue
        ts = dt.datetime.fromisoformat(a["block_timestamp"].replace("Z", "+00:00")).timestamp()
        side = a["kind"]
        if side == "buy":
            tok_amt = float(a["to_token_amount"]); price = float(a["price_to_in_usd"])
        else:
            tok_amt = float(a["from_token_amount"]); price = float(a["price_from_in_usd"])
        out.append(dict(ts=ts, side=side, usd=float(a["volume_in_usd"]), notional=float(a["volume_in_usd"]),
                        size=tok_amt, price=price, wallet=a["tx_from_address"], tx=a["tx_hash"], block=a["block_number"]))
    return sorted(out, key=lambda x: x["ts"]), f"geckoterminal:/networks/solana/pools/{coin['pool']}/trades"


def kraken_mids(client, syms):
    """Kraken public Ticker (one batched call): mid of best bid/ask per symbol. Used as the CEX price reference (Kraken Pro primary venue)."""
    pairs = [config.KRAKEN_PAIR[s] for s in syms if s in config.KRAKEN_PAIR]
    r = client.get("https://api.kraken.com/0/public/Ticker", params={"pair": ",".join(pairs)})
    if r.get("error"): raise DataError(str(r["error"]))
    res = r["result"]; out = {}
    for s in syms:
        pair = config.KRAKEN_PAIR.get(s)
        if not pair: continue
        for k in (pair, "X" + pair[:-3] + "ZUSD"):
            if k in res:
                a, b = float(res[k]["a"][0]), float(res[k]["b"][0])
                if a > 0 and b > 0: out[s] = (a + b) / 2
                break
    return out


def jupiter_exec(client, mint, side, notional_usd, decimals, mid_hint=None):
    """GET api.jup.ag/swap/v1/quote only (Metis). Returns implied executable USD/token and the raw quote.
    side 'buy' spends notional USD of USDC; side 'sell' sells notional/mid_hint tokens (mid_hint required)."""
    from . import costs as C
    url = config.JUPITER_QUOTE
    if side == "buy":
        amt = max(1, int(round(notional_usd * 1e6)))
        q = client.get(url, params={"inputMint": C.USDC, "outputMint": mint, "amount": amt, "slippageBps": 50})
        in_usd = int(q["inAmount"]) / 1e6
        out_tok = int(q["outAmount"]) / 10 ** decimals
        if out_tok <= 0: raise DataError("jupiter buy quote outAmount=0")
        price = in_usd / out_tok
    else:
        if not mid_hint or mid_hint <= 0: raise DataError("sell quote needs a mid hint")
        tok = notional_usd / mid_hint
        amt = max(1, int(round(tok * 10 ** decimals)))
        q = client.get(url, params={"inputMint": mint, "outputMint": C.USDC, "amount": amt, "slippageBps": 50})
        out_usd = int(q["outAmount"]) / 1e6
        in_tok = int(q["inAmount"]) / 10 ** decimals
        if in_tok <= 0: raise DataError("jupiter sell quote inAmount=0")
        price = out_usd / in_tok
    return dict(price=price, quote=q, source="jupiter:api.jup.ag/swap/v1/quote (Metis executable)")

def jupiter_mark(client, coin, state, notional_usd=25.0):
    """Mark price = executable buy quote of notional_usd USDC (size-aware mid for marks of coins without a position size)."""
    from . import costs as C
    dec = C.mint_decimals(client, coin["mint"], state)
    r = jupiter_exec(client, coin["mint"], "buy", notional_usd, dec)
    return r["price"], r["source"]
