## 1. Pre-registration (written 2026-12-03 21:43 MST, BEFORE any test statistic was computed)

Data was downloaded first (row counts only were checked). No level, bounce, ratio, or trade statistic had been computed when this section was written. The design below is frozen; any deviation is listed in section 4.

**Data.** Coinbase Exchange public candles API (`api.exchange.coinbase.com/products/<pair>/candles`, no key, 300 candles per request, paginated).
- Daily (1d): BTC-USD from 2015-07-20, ETH-USD from 2016-05-18, SOL-USD from 2021-06-17, all to 2026-12-03.
- Hourly (1h): BTC-USD and ETH-USD from 2019-01-01, SOL-USD from 2021-06-01, all to 2026-12-04 04:00 UTC.

**Split.** For each asset and timeframe, the first 70% of bars are the train set and the last 30% are the holdout. A swing or trade belongs to the period in which its confirmation bar falls. The holdout is evaluated once, with the parameters frozen on train.

**Swing detection (causal zigzag).** A swing high B is confirmed when the low falls X% below the running high. A swing low is confirmed when the high rises X% above the running low. The leg is A to B, where A is the prior confirmed pivot. Levels only become usable after the confirmation bar, so there is no lookahead.
- Grid of X values: 1d {10, 15, 20, 25, 30}%; 1h {3, 5, 8}%.
- **X is chosen on train only.** It is the value that maximises the pooled (3 assets) Fib-minus-placebo bounce-rate difference in train. This deliberately gives Fibonacci its best in-sample chance; the holdout then checks whether the edge survives.

**Test 1: levels bounce.** For each confirmed leg and each retracement ratio r, the level is L = B - r(B - A) for an up leg, mirrored for a down leg. Only levels that were not already crossed between B and the confirmation bar are eligible. Scanning forward from the bar after confirmation, the first touch is when price trades through L. The scan stops if price first makes a new extreme beyond B (trend resumed, no touch) or after 400 bars.
- After the touch, it counts as a **bounce** if price moves k = 0.075·|leg| back toward B before moving k further past L.
- A bar that hits both counts as a fail, applied identically to all levels.
- Fib set: {0.382, 0.5, 0.618, 0.786}.
- Placebo 1: 2,000 draws of 4 levels, each U[0.33, 0.83] i.i.d. per draw, using the same legs.
- Placebo 2: the fixed non-Fib set {0.33, 0.45, 0.55, 0.70}.
- Statistic: bounce rate (bounces / touches) pooled across the 4 levels. One-sided p = share of placebo draws with a bounce rate ≥ Fib's.

**Test 2: where retracements end (clustering).** Using hindsight zigzag pivots (descriptive only, not tradable), depth = |B to C| / |A to B| for consecutive legs.
- For each Fib level f, count depths within ±0.02 of f versus the two adjacent bands [f-0.06, f-0.02) and (f+0.02, f+0.06]. With no effect, the middle band's expected share is 1/3.
- Pooled one-sided binomial test across the 4 levels.

**Test 3: time ratios.** For consecutive hindsight legs, ratio = duration(leg i+1) / duration(leg i), in bars.
- Hit = the ratio lies within ±7.5% (relative) of any of {0.618, 1.0, 1.618}.
- Null: 2,000 draws of 3 multiples, log-uniform on [0.4, 2.6]. One-sided p = share of null hit rates ≥ observed.
- Only legs of at least 3 bars count, to avoid integer-ratio artifacts.

**Test 4: tradable rule (long and short, symmetric).** After a confirmed leg, rest a limit order at the 0.618 retracement, in the trend direction (buy after an up leg, sell short after a down leg). Fill = first touch, as in Test 1.
- Stop: just beyond the 0.786 level (stop at r_stop = 0.786 + 0.02).
- Target: B, the prior swing extreme.
- Time stop: 3 times the leg duration, then exit at the close.
- If a bar hits both stop and target, assume the stop (conservative).
- Placebo: the same rule where the entry r is drawn per trade from U[0.45, 0.75] and the stop sits at r + 0.188 (the same distance as Fib). 2,000 draws.
- Fixed non-Fib comparisons: entry 0.55 (stop 0.738) and entry 0.70 (stop 0.888).
- Statistic: mean net return per trade (%). One-sided p = share of placebo means ≥ Fib's.
- Also reported: a t-test of the Fib net mean against 0.

**Costs.**
- Base case: 0.70% per round trip, built from a Kraken Pro Tier 3 maker entry (0.22%), a taker exit (0.38%), and ~0.10% slippage. Fees are from kraken.com/pro/fees, read 2026-12-03.
- High-cost case: 1.30% per round trip (Kraken Tier 1: 0.40% maker + 0.80% taker + 0.10% slippage).
- Zero-cost case, for reference.
- Coinbase Advanced retail fees are equal or higher (a third-party summary cites 0.50% maker / 0.90% taker at the US lowest tier, Sept 2026; not verified on Coinbase's own page, which requires login).

**Multiple comparisons.** The primary family is the 4 tests × 2 timeframes = 8 holdout p-values, pooled across assets and corrected with Holm-Bonferroni. Per-asset results are secondary and descriptive only.

**Success criterion (frozen).** "Phi works on crypto" requires a Holm-adjusted holdout p < 0.05 on Test 1 or Test 4, with the same sign as in train. For Test 4, the Fib net mean after base-case costs must also be > 0.

