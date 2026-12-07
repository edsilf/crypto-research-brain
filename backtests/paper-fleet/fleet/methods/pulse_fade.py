from .base import Method, trend_signal, trend_intent, mark_used, TREND_RULES_TEXT
from ..pulse import fading, FADE

class PulseFade(Method):
    name = "pulse_fade"; version = "v1"; category = "experimental"
    description = "trend_momentum entries; LONGS skipped and open longs exited when buy-to-buy gaps are lengthening (Overseer 2 'fading' definition, clause 1). Skip/exit only, never an entry."
    RULES = {"base_signal": TREND_RULES_TEXT,
             "fading": {"definition": "OLS slope of ln(buy-to-buy gap seconds) on time (minutes) over the trailing 10 min, >= 20 gaps, buys after collapsing same-timestamp records into one order; fading if slope > 0.10/min",
                        "params": FADE, "source": "raw/research/2026-12-03-pulse-backtest-specs.md section (7), clause 1",
                        "clause_2": "EWMA intensity < 40% of peak since first trade: NOT MEASURED (needs full token history)",
                        "coverage": "if fetched trades do not cover the trailing 10 min -> not measured -> no skip/exit"},
             "skip": "a long base signal is skipped when fading is true; shorts are taken as in the base signal",
             "exit": "each run, every open long is checked; fading true -> market exit at the run price",
             "universe": "the method segment: cex = Coinbase/Kraken list; dex = rotating Solana memecoins", "sides": ["long", "short (paper)"]}
    not_measured = ["fading clause 2 (EWMA vs peak since first trade)"]

    def _check(self, ctx, coin, purpose):
        trades, src = ctx.get_trades(coin)
        if trades is None:
            res = (None, None, 0, src)
        else:
            res = fading(trades, ctx.now)
        ctx.log_row("fade_checks.csv", dict(ts=ctx.now_iso, method=self.name, coin=coin["sym"], coin_key=coin["key"],
                    purpose=purpose, fading=res[0], slope=res[1], n_gaps=res[2], note=res[3], trades_source=src))
        return res[0]

    def entries(self, ctx, st, book):
        out = []
        for coin in self.universe(ctx):
            sig = trend_signal(ctx, coin, st)
            if not sig: continue
            mark_used(st, coin, sig)
            if sig["side"] == "long" and self._check(ctx, coin, "entry") is True:
                continue
            out.append(trend_intent(ctx, coin, sig))
        return out

    def extra_exit(self, ctx, st, pos):
        if pos["side"] != "long": return None
        coin = ctx.coins.get(pos["coin_key"])
        if not coin or not coin.get("price_now"): return None
        return "fading_exit" if self._check(ctx, coin, "exit") is True else None
