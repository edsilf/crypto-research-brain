# Test plan (PRE-REGISTERED, written 2026-12-03 21:56 MST, before any round-number or published-level bounce or trade statistic was computed; do not edit — log deviations in deviations.md)

## Question
On Kraken BTC, ETH, and SOL, do prices bounce more often at round numbers and at a small pre-registered set of widely watched published levels than at arbitrary levels of the same spacing? Follow-up to `2026-12-03-phi-round-numbers-self-fulfilling.md` (Osler 2000/2003). Fibonacci is included only as one "published technical" family, not as a claim that phi is special.

## Data
The same official Kraken XBTUSD, ETHUSD, and SOLUSD daily and hourly OHLC used in `../2026-12-03-fib-kraken-alt-swings/` (archive through 2026-09-30, public API / public trades to the last fully closed bar on or before 2026-12-03 23:59 UTC; calendar-fill of no-trade bars; no Binance; no wick clipping). Primary timeframe is hourly; daily is a secondary robustness run with the same rules (horizons in bars as below). `./run.sh`.

## Split and causality
First 70% of bars per pair = train; last 30% = holdout, once, with any chosen parameter frozen. A touch is assigned to the period of the touch bar. Features and "published" levels at bar t use only data with index < t (the prior bar's close and prior confirmed events). Train bounce/trade outcomes may not use holdout bars; incomplete train events are excluded.

## Level families (pre-registered)
Nice steps S are {1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1,000, 2,000, 2,500, 5,000, 10,000, 20,000, 25,000, 50,000, 100,000, 200,000, 250,000, 500,000, 1,000,000}.

1. Round numbers (primary). At a candidate touch of level L (L > 0), L is a qualifying round level if there exists an S in the nice set such that L is an integer multiple of S and 0.005 <= S/L <= 0.10. (The level is "round" at a psychologically visible increment between 0.5% and 10% of itself.) A bar touches L if low <= L <= high, and the previous close is not already on the other side of a prior counted touch of the same L in the last 5 bars (de-repeat). Approach side: previous close < L means a test of resistance from below; previous close > L means a test of support from above; previous close == L is not a new touch.
2. Offset (arbitrary) levels (primary control). The same S and the same 0.5%–10% relative-step rule, but the grid is shifted: L = (n + 0.3) S and L = (n + 0.7) S for integers n, with L > 0. These are not round numbers. Touches and bounces are computed identically. This is the main "arbitrary levels" comparator (Osler-style offset grid).
3. Prior all-time high (published / watched). L = the maximum high on bars with index < t, for that pair. A touch is counted at most once per distinct ATH value (after a new high, the new ATH becomes the next level). Approach is almost always from below.
4. Fibonacci 0.618 of the last confirmed percentage-zigzag leg (published technical). Zigzag X is frozen at the Definition-0 train choice from the sibling Fib test if that file has already written a chosen X; otherwise X = 0.20 (1d) and 0.03 (1h), stated in results, not searched here. Confirmation must be strictly before t. L = B - 0.618(B-A). Ineligible if already crossed between B and confirmation. One active Fib level per pair (the most recently confirmed leg).

No other families. No moving averages, weekly opens, or extra Fib ratios.

## Bounce definition
After a touch of L at bar t, scan the next H bars, or until a new touch is not needed. Horizon H is 24 bars on the hourly primary (about one UTC day) and 5 bars on daily. k = 0.5% of L.

- Bounce: price moves at least k back in the bounce direction (down after a resistance test, up after a support test) before it moves at least k through L in the break direction. Measured from the high/low of bars t+1, …, t+H, and also from bar t after the touch using that bar's close only if needed: on the touch bar, if the close is already k through L, it is a fail; if the close is already k back, it is a bounce; if the open gapped through L and the close is k through, fail. A later bar that trades both k back and k through is a fail (conservative, same as the Fib test).
- If neither happens by H: no bounce (touch counts).
- Touches whose H-bar window would cross the train/holdout cut are excluded from train.

Statistic: bounce rate = bounces / touches, pooled across pairs for the headline, also reported per pair and per family. Primary comparison: family 1 (round) vs family 2 (offset), hourly, pooled.

## Parameter choice
k and H are frozen above (not tuned), to avoid searching for a bounce window that favors rounds. No other free parameters. The zigzag X used for family 4 is not tuned in this test.

## Tradable rule (for required trade metrics)
After a support touch (approach from above) of a qualifying level, if the touch bar does not close k through the level (break), place a buy stop at the touch-bar high, filled at max(buy-stop, next bars' opens) on the first subsequent bar that trades at or above it, within H bars; if unfilled, no trade. Stop: k below L (fill at min(stop, open) if gapped). Target: 1.5 times the entry-to-stop distance above entry (fill at max(target, open) if gapped). Time stop: 2H bars after entry, exit at close. Same-bar stop and target: assume the stop. Symmetric shorts after a resistance touch (paper only). Costs: 10 bps fee + 10 bps stated slippage = 20 bps per fill. Risk 0.5% of equity to the stop. One position per pair; skip if already in a position. Starting equity 100, daily marks, Sharpe annualized with sqrt(365), rf = 0. Families 1, 2, 3, and 4 are run as separate methods (separate $100 books).

## Baselines and tests
1. Offset-grid bounce rate (family 2) as the arbitrary-level baseline for family 1. Permutation p, one-sided (round bounce rate higher): 2,000 shuffles that reassign the "round vs offset" labels among the combined set of touches in the period, preserving the two counts; p = (1 + count of shuffles with rate_round - rate_offset >= observed) / (1 + 2000). The same style of p is reported for family 3 vs family 2 and family 4 vs family 2 (secondary).
2. Random-level placebo (additional): 2,000 draws of a shifted grid with offset U{0.1, 0.2, 0.3, 0.4, 0.6, 0.7, 0.8, 0.9} × S (0.5 excluded because it can collide with 2.5-style nice numbers). p as above vs family 1. Secondary.
3. Buy-and-hold equal 1/3, 40 bps RT, equity-curve baseline, same period.
4. Random-entry control on the family-1 book: same number of trades, random eligible opens, random long/short with the empirical split, same stop/target/time-stop/costs; 2,000 draws.
5. Walk-forward inside train, three expanding folds at 40/55/70% of the full series, no re-tuning (parameters are frozen); report fold bounce-rate differences and trade net means as a stability check.
6. t-stat: one-sample t of family-1 (and, separately, 3 and 4) net trade returns vs 0.

## Multiple testing
Primary family: 2 timeframes × 1 comparison (round vs offset bounce rate, pooled) = 2 holdout p-values, Holm-Bonferroni. Per-pair, ATH, Fib-0.618, tradable-rule, and placebo-offset p-values are secondary.

## Pass / fail (edge bar)
Hourly (primary) or daily (secondary) PASS only if all of: the corresponding family's tradable rule has at least 100 holdout trades, t-stat of net returns vs 0 is > 3, mean net return > 0 after costs, and the Holm-adjusted p for the bounce-rate comparison (round vs offset, or, if claiming ATH or Fib, that family's secondary p is not the headline) is < 0.05 with the same sign as train. The folder headline is the hourly round-vs-offset test: PASS only if that hourly holdout meets the edge bar. Otherwise FAIL. Missing metrics: null / "not measured". No numbers are rounded up.

## Scope
Experimental. Costs and slippage as stated. No funds are moved. Stops placed exactly beyond round numbers are known, from Osler, to be a poor location; that is one reason the trade rule is reported with costs and may fail even if bounce rates are slightly higher.
