from .base import Method, trend_signal, trend_intent, mark_used, TREND_RULES_TEXT
from ..pulse import pulse_flags, CLOCKWORK, CONC

class PulseVeto(Method):
    name = "pulse_veto"; version = "v1"; category = "experimental"
    description = "trend_momentum entries, VETOED when public trade flow looks clockwork-regular or concentrated (veto-only pulse overlay)."
    RULES = {"base_signal": TREND_RULES_TEXT,
             "veto": {"when": "computed only when a base signal fires, from the latest public trades at decision time",
                      "trades_source": "CEX: Coinbase /products/{sym}-USD/trades (Kraken Trades fallback); DEX: GeckoTerminal pool trades (<=300, wallet = tx_from_address)",
                      "merge": "trade records sharing an identical timestamp are collapsed into one order before any gap computation (team rule)",
                      "clockwork": CLOCKWORK, "concentration": CONC,
                      "rule": "veto if CV of gaps between the last 200 merged orders < 0.5, OR concentration above its threshold",
                      "unknown": "if neither feature can be measured the entry is NOT vetoed (logged as not measured)"},
             "universe": "the method segment: cex = Coinbase/Kraken list; dex = rotating Solana memecoins", "sides": ["long", "short (paper)"]}
    not_measured = ["Hawkes branching ratio (not used live)", "unique-wallet clustering"]

    def entries(self, ctx, st, book):
        out = []
        for coin in self.universe(ctx):
            sig = trend_signal(ctx, coin, st)
            if not sig: continue
            mark_used(st, coin, sig)
            trades, src = ctx.get_trades(coin)
            if trades is None:
                f = dict(measured=False, flags=[], cv=None, conc=None, n_orders=0, conc_def=src)
            else:
                f = pulse_flags(trades, coin["tier"] == "meme", ctx.now)
            vetoed = bool(f["flags"])
            ctx.log_row("pulse_checks.csv", dict(ts=ctx.now_iso, method=self.name, version=self.version, coin=coin["sym"],
                        coin_key=coin["key"], side=sig["side"], cv=f["cv"], n_raw=f.get("n_raw"), n_orders=f["n_orders"], conc=f["conc"],
                        conc_def=f["conc_def"], flags="|".join(f["flags"]), measured=f["measured"],
                        decision="veto" if vetoed else "enter", trades_source=src))
            if not vetoed:
                out.append(trend_intent(ctx, coin, sig, note="pulse:" + ("ok" if f["measured"] else "not_measured")))
        return out
