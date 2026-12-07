"""Method base class and the shared trend signal used by the overlay methods."""
from .. import config
from ..indicators import ema, atr

H = 3600

class Method:
    name = "base"; version = "v1"; category = "standard"; stub = False
    description = ""
    RULES = {}
    not_measured = []
    segments = ("cex", "dex")     # which segments this method class can run on
    extra_books = []

    def __init__(self, segment="cex"):
        assert segment in self.segments
        self.segment = segment
        self.uses_memes = segment == "dex"; self.uses_cex = segment == "cex"
        if segment == "dex" and "cex" in self.segments:
            self.name = self.__class__.name + "_dex"
            self.description = self.__class__.description + " [DEX segment: Solana memecoins, GROSS P&L only]"

    def universe(self, ctx):
        out = []
        for k, c in ctx.coins.items():
            if c.get("carry_only"):
                continue
            if c["tier"] == "meme" and self.uses_memes: out.append(c)
            elif c["tier"] != "meme" and self.uses_cex: out.append(c)
        return out

    def entries(self, ctx, st, book):
        return []

    def extra_exit(self, ctx, st, pos):
        return None

# ---------------- shared trend/momentum signal (Donchian breakout + EMA trend filter) ----------------
TREND_PARAMS = {
    "cex": {"donchian": 48, "ema": 100, "min_bars": 120, "atr": 14, "stop_atr": 2.0, "target_atr": 3.0, "max_hold_h": 48},
    "meme": {"donchian": 24, "ema": 48, "min_bars": 50, "atr": 14, "stop_atr": 2.0, "target_atr": 3.0, "max_hold_h": 24},
}
TREND_RULES_TEXT = {
    "timeframe": "1h bars, closed bars only (bar open + 3600 s <= decision time); decision at each run",
    "long_entry": "last closed close > highest high of the previous N closed bars (N = donchian, excluding the signal bar) AND last close > EMA(ema) of closes",
    "short_entry": "last closed close < lowest low of the previous N closed bars AND last close < EMA(ema) (paper short)",
    "signal_freshness": "signal bar must be the latest closed bar and have closed <= 2 h before the decision; each bar acted on once per coin",
    "fill": "market at decision time: CEX = measured VWAP from walking the live public L2 book for the paper size (+ taker fee rows); DEX = DexScreener mid (gross), Jupiter quote cost logged",
    "stop": "stop_atr x ATR(14) from the fill", "target": "target_atr x ATR(14) from the fill (R:R 1.5)",
    "time_stop": "max_hold_h hours after entry (fires at the first run >= deadline - 10 min)",
    "params": TREND_PARAMS,
}

def trend_signal(ctx, coin, st):
    """returns dict(side, atr, bar_ts, params) or None; does not mark the bar as used"""
    P = TREND_PARAMS["meme" if coin["tier"] == "meme" else "cex"]
    bars = coin.get("bars") or []
    if len(bars) < P["min_bars"] or not coin.get("price_now"):
        return None
    last = bars[-1]
    if last[0] + H < ctx.now - config.STALE_BAR_LIMIT_S:
        return None
    if st.setdefault("last_bar", {}).get(coin["key"]) == last[0]:
        return None
    prev = bars[-(P["donchian"] + 1):-1]
    closes = [b[4] for b in bars]
    e = ema(closes, P["ema"])[-1]
    a = atr(bars, P["atr"])
    if e is None or not a:
        return None
    c = last[4]
    side = None
    if c > max(b[2] for b in prev) and c > e: side = "long"
    elif c < min(b[3] for b in prev) and c < e: side = "short"
    if not side:
        return None
    return dict(side=side, atr=a, bar_ts=last[0], params=P)

def trend_intent(ctx, coin, sig, note=""):
    P = sig["params"]; px = coin["price_now"]
    return dict(coin=coin, side=sig["side"], ref_price=px, ts=ctx.now,
                stop_frac=P["stop_atr"] * sig["atr"] / px, target_frac=P["target_atr"] * sig["atr"] / px,
                max_hold_s=P["max_hold_h"] * H, checked_through=ctx.current_bar_ts, note=note,
                signal_bar=sig["bar_ts"])

def mark_used(st, coin, sig):
    st.setdefault("last_bar", {})[coin["key"]] = sig["bar_ts"]
