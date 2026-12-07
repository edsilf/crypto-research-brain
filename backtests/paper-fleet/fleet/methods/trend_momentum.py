from .base import Method, trend_signal, trend_intent, mark_used, TREND_RULES_TEXT

class TrendMomentum(Method):
    name = "trend_momentum"; version = "v1"; category = "standard"
    description = "Donchian breakout with EMA trend filter, long and paper-short, all coins (CEX + Solana memecoins)."
    RULES = {"entry_exit": TREND_RULES_TEXT, "universe": "the method segment: cex = Coinbase/Kraken list; dex = rotating Solana memecoins",
             "sides": ["long", "short (paper only, no borrow/funding cost modelled)"]}

    def entries(self, ctx, st, book):
        out = []
        for coin in self.universe(ctx):
            sig = trend_signal(ctx, coin, st)
            if sig:
                mark_used(st, coin, sig)
                out.append(trend_intent(ctx, coin, sig))
        return out
