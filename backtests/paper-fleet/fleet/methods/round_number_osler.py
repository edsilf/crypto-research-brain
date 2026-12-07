import math, datetime as dt
from .base import Method, H
from .. import config
from ..indicators import atr

STEPS = {"BTC": 1000.0, "ETH": 100.0, "SOL": 1.0}   # Spec A: BTC $1,000, ETH $100; SOL $1 (descriptive extension)

class RoundNumberOsler(Method):
    name = "round_number_osler"; version = "v1"; category = "experimental"
    segments = ("cex",)
    COINS = ["BTC", "ETH", "SOL"]
    STOP_ATR, BREAK_ATR, TARGET_R, HOLD_H = 0.25, 0.25, 2.0, 48
    extra_books = ["random_level"]
    description = ("Osler-style round-number clustering on BTC/ETH/SOL (paper only): BOUNCE at a round level (orders/take-profits "
                   "cluster at round numbers, Osler 2000) vs BREAK through it (stop-losses cluster just beyond round numbers, "
                   "Osler 2003), with our stop placed just BEYOND the level, never on it. Random-level control: identical rules "
                   "on a density-matched grid (same spacing) shifted by a random offset, in book 'random_level'.")
    RULES = {"source": "Researcher's locked Spec A (raw/research/batch-04-phi-test/backtest-specs.md, sha256 32945505...) for levels, "
                       "stop hygiene and placebo; Osler 2000/2003 via raw/research/2026-12-03-phi-round-numbers-self-fulfilling.md",
             "difference_from_spec_A": "paper fleet extension: trades both bounce and break, paper shorts allowed, SOL included, no 50-day trend filter, target 2R; Spec A's own offline test is separate (backtests/2026-12-03-round-number-levels)",
             "timeframe": "1h closed bars; decision each run on the latest closed bar (closed <= 2 h ago), once per bar per coin",
             "levels": "exact multiples of step: BTC $1,000, ETH $100, SOL $1; subgroup tag 'major' = multiple of 5 x step",
             "ATR": "ATR(14) on closed 1h bars",
             "break_long": "prev close < L and bar close >= L + 0.25 ATR -> long",
             "break_short": "prev close > L and bar close <= L - 0.25 ATR -> paper short",
             "bounce_long": "prev close > L, bar low <= L (traded through), bar low > L - 0.25 ATR (stop zone not hit), bar close > L -> long",
             "bounce_short": "prev close < L, bar high >= L, bar high < L + 0.25 ATR, bar close < L -> paper short",
             "level_choice": "of all levels satisfying a rule, the one nearest the bar close; break preferred on ties",
             "stop": "just beyond the level: long L - 0.25 ATR, short L + 0.25 ATR (never exactly at the round number)",
             "target": "2.0 R from the reference price (R = |price - stop|); R:R >= 1.5 re-checked after measured costs",
             "time_stop": "48 h",
             "random_level_control": "same rules on levels (k + u) x step, u ~ U(0.2, 0.8) drawn per coin per UTC day from sha256(coin|day|round-level-offset); book random_level (controls.csv), equity_curve.random_level",
             "universe": COINS, "sides": ["long", "short (paper)"]}

    def universe(self, ctx):
        return [c for c in ctx.coins.values() if c["tier"] != "meme" and c["sym"] in self.COINS and not c.get("carry_only")]

    def _signal(self, bars, step, offset, a):
        pb, b = bars[-2], bars[-1]
        c1, lo, hi, c = pb[4], b[3], b[2], b[4]
        k0, k1 = math.floor(min(lo, c1) / step) - 1, math.ceil(max(hi, c1) / step) + 1
        cands = []
        for k in range(k0, k1 + 1):
            L = (k + offset) * step
            g = self.STOP_ATR * a
            if c1 < L and c >= L + self.BREAK_ATR * a: cands.append((abs(c - L), 0, "break", "long", L, L - g))
            elif c1 > L and c <= L - self.BREAK_ATR * a: cands.append((abs(c - L), 0, "break", "short", L, L + g))
            elif c1 > L and lo <= L and lo > L - g and c > L: cands.append((abs(c - L), 1, "bounce", "long", L, L - g))
            elif c1 < L and hi >= L and hi < L + g and c < L: cands.append((abs(c - L), 1, "bounce", "short", L, L + g))
        if not cands: return None
        cands.sort(key=lambda x: (x[0], x[1]))
        _, _, kind, side, L, stop = cands[0]
        major = offset == 0.0 and abs(L / (5 * step) - round(L / (5 * step))) < 1e-9
        return dict(kind=kind, side=side, L=L, stop=stop, major=major)

    def entries(self, ctx, st, book):
        out = []
        day = dt.datetime.fromtimestamp(ctx.now, dt.timezone.utc).strftime("%Y-%m-%d")
        from ..book import det_rng
        for coin in self.universe(ctx):
            bars = coin.get("bars") or []
            if len(bars) < 20 or not coin.get("price_now"): continue
            last = bars[-1]
            if last[0] + H < ctx.now - config.STALE_BAR_LIMIT_S: continue
            if st.setdefault("last_bar", {}).get(coin["key"]) == last[0]: continue
            st["last_bar"][coin["key"]] = last[0]
            a = atr(bars, 14)
            if not a: continue
            u = 0.2 + 0.6 * det_rng(coin["key"], day, "round-level-offset").random()
            for bookname, off in (("strategy", 0.0), ("random_level", u)):
                s = self._signal(bars, STEPS[coin["sym"]], off, a)
                if not s: continue
                px = coin["price_now"]
                if (s["side"] == "long" and s["stop"] >= px) or (s["side"] == "short" and s["stop"] <= px): continue
                dist = abs(px - s["stop"])
                tgt = px + self.TARGET_R * dist if s["side"] == "long" else px - self.TARGET_R * dist
                out.append(dict(coin=coin, side=s["side"], ref_price=px, ts=ctx.now, stop=s["stop"], target=tgt,
                                max_hold_s=self.HOLD_H * H, checked_through=ctx.current_bar_ts, book=bookname,
                                note=f"{s['kind']} L={s['L']:.6g} {'major' if s['major'] else ''} offset={off:.3f}".replace("  ", " ")))
        return out
