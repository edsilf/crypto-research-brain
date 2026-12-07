import datetime as dt
from .base import Method, H
from ..indicators import atr

class TimingHour21(Method):
    name = "timing_hour21"; version = "v1"; category = "experimental"
    segments = ("cex",)
    description = "Paper-only test of the 'buy 21:00 UTC, sell 23:00 UTC' hour-of-day rule (REJECTED for money by Overseer 1) on BTC/ETH/SOL."
    COINS = ["BTC", "ETH", "SOL"]
    RULES = {"source": "batch-01 idea 1, S3 rule as quoted in Overseer 1 verdict (rejected for real money; paper-tested per the Owner’s standing rule)",
             "entry": "long at the first run whose UTC hour is 21 (once per coin per UTC day), market at the run price",
             "exit": "time stop 2 h after entry (fires at first run >= deadline - 10 min, i.e. the ~23:00 UTC run)",
             "stop": "1.5 x ATR(14) on closed 1h bars; target 2.25 x ATR (R:R 1.5) -- team rule: every trade has a stop",
             "universe": COINS, "sides": ["long"]}

    def universe(self, ctx):
        return [c for c in ctx.coins.values() if c["tier"] != "meme" and c["sym"] in self.COINS and not c.get("carry_only")]

    def entries(self, ctx, st, book):
        d = dt.datetime.fromtimestamp(ctx.now, dt.timezone.utc)
        if d.hour != 21: return []
        day = d.strftime("%Y-%m-%d"); out = []
        for coin in self.universe(ctx):
            if st.setdefault("done", {}).get(coin["key"]) == day: continue
            a = atr(coin.get("bars") or [], 14)
            if not a or not coin.get("price_now"): continue
            st["done"][coin["key"]] = day
            px = coin["price_now"]
            out.append(dict(coin=coin, side="long", ref_price=px, ts=ctx.now, stop_frac=1.5 * a / px,
                            target_frac=2.25 * a / px, max_hold_s=2 * H, checked_through=ctx.current_bar_ts))
        return out
