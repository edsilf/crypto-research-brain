import csv, datetime as dt
from .base import Method, trend_signal, trend_intent, mark_used, TREND_RULES_TEXT, H

class TimingMacroWeekend(Method):
    name = "timing_macro_weekend"; version = "v1"; category = "experimental"
    segments = ("cex",)
    description = "trend_momentum entries on Coinbase/Kraken coins, VETOED inside macro-release windows (-2h/+4h of FOMC/CPI/NFP) and on Saturday/Sunday UTC (volatility/liquidity calendar use only)."
    RULES = {"base_signal": TREND_RULES_TEXT,
             "macro_window": "veto if decision time is within [event - 2 h, event + 4 h] of any event in macro_calendar.csv (UTC). Adding newly published official dates to the calendar is a data update, not a rule change.",
             "weekend": "veto if decision time is Saturday or Sunday (UTC)",
             "open_positions": "not affected (no forced exits)",
             "universe": "Coinbase/Kraken coins only", "sides": ["long", "short (paper)"],
             "source_notes": "batch-01 ideas 1 and 4; Overseer 1 verdict: timing allowed as an execution/volatility calendar only"}

    def entries(self, ctx, st, book):
        out = []
        now = ctx.now
        wd = dt.datetime.fromtimestamp(now, dt.timezone.utc).weekday()
        in_ev = [e for e in ctx.macro_events if e["ts"] - 2 * H <= now <= e["ts"] + 4 * H]
        reason = "weekend" if wd >= 5 else (f"macro:{in_ev[0]['event']}" if in_ev else None)
        for coin in self.universe(ctx):
            sig = trend_signal(ctx, coin, st)
            if not sig: continue
            mark_used(st, coin, sig)
            if reason:
                ctx.note(f"{self.name}: vetoed {sig['side']} {coin['sym']} ({reason})"); continue
            out.append(trend_intent(ctx, coin, sig))
        return out
