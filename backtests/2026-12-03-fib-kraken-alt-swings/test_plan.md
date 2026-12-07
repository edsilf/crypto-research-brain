# Test plan (PRE-REGISTERED, written 2026-12-03 21:55 MST, before any Kraken Fib or alternative-definition statistic was computed; do not edit — log deviations in deviations.md)

## Question
Does a Fibonacci retracement edge appear on official Kraken public OHLC for BTC, ETH, and SOL (USD books), and does it appear under at least two alternative swing or bounce definitions? This is a follow-up to the Researcher's Coinbase test in `<brain-root>/raw/research/batch-04-phi-test/` (write-up `2026-12-03-phi-crypto-test.md`), which found no Fib edge on the Coinbase holdout.

## Data
Official Kraken spot OHLCVT, never Binance, never a third-party candle vendor.
- Source A (history through 2026-09-30): Kraken "Downloadable historical OHLCVT" complete archive (`https://assets.kraken.com/marketing/institutions/Kraken_OHLCVT_Full.zip.part00`–`part04`, documented at support.kraken.com, last updated 2026-11-02). Files: `XBTUSD_1440.csv`, `XBTUSD_60.csv`, `ETHUSD_1440.csv`, `ETHUSD_60.csv`, `SOLUSD_1440.csv`, `SOLUSD_60.csv`. Columns: `timestamp, open, high, low, close, volume, trades` (no header; Unix timestamp of bar open, UTC).
- Source B (2026-10-01 through the last fully closed bar on or before 2026-12-03 23:59 UTC): Kraken public REST `GET /0/public/OHLC` (up to 720 most recent candles) for daily, and, for any hourly gap the 720-candle cap does not cover, official public `GET /0/public/Trades` aggregated to 60-minute bars (VWAP close, first/last/min/max trade prices). If the hourly gap cannot be filled completely, the hourly sample is cut at 2026-09-30 23:00 UTC (no hole in the middle of the series); this will be stated, not patched with another venue.
- Pairs: XBTUSD, ETHUSD, SOLUSD. Each series starts at that pair's first Kraken bar and ends at the last fully closed bar.
- Missing archive intervals (Kraken omits bars with no trades) are calendar-filled: open=high=low=close=previous close, volume=0, trades=0, so bar counts are chronological.
- No wick clipping in the primary run. Bars with high or low <= 0 are dropped and the gap is calendar-filled as above. Wick extremes (high/low more than 50% beyond the body) are counted and reported; they are not altered.
- Fetch is cached under `data/` (and `_shared/kraken_ohlc/`). Rerun: `./run.sh`.

## Split and causality
For each pair and timeframe, the first 70% of bars (chronological) are the in-sample / train set; the last 30% are the holdout. A swing or trade is assigned to the period in which its confirmation bar falls. Parameter choice uses train only. The holdout is run once with frozen parameters.

Zigzag / fractal / ATR state may use earlier bars (that is causal). Train bounce and trade outcomes are right-censored at the cut: scans and exits may not use any holdout bar. A train-confirmed trade that has not exited by the last train bar is excluded from train statistics (not marked to the cut, and not moved into the holdout). Holdout-confirmed trades may complete in the holdout.

No lookahead: a level is usable only after the confirmation bar; fills are on later bars; the FFT/filters of other tests are not used here. If the first touch bar's open is already through the limit, the fill is at that open (not at the limit). Same-bar stop and target: assume the stop (conservative), including on the entry bar.

## Costs, sizing, and portfolio path (for every tradable rule)
- 10 bps fee + 10 bps stated slippage = 20 bps per fill, 40 bps per round trip, subtracted from each trade's return (applied to entry and exit). No estimates beyond this stated slippage.
- Every trade has a stop.
- Position size: 0.5% of current equity at risk to the stop at entry. One position per pair at a time; a new signal while a position is open is skipped.
- Starting equity 100. Equity is marked at each daily close (hourly tests are downsampled to 00:00 UTC closes for the path).
- Sharpe: mean of those daily simple returns / sample standard deviation, annualized with sqrt(365), risk-free rate 0. If fewer than 10 daily returns or zero variance: not measured (null).
- Max drawdown: peak-to-trough of the marked equity path, in percent of the peak.
- Total return: (final equity / 100 - 1) * 100.
- t-stat: one-sample t of per-trade net returns against 0 (not the Sharpe). Also reported vs the random-level placebo mean via the permutation test below.
- Win rate: fraction of trades with net return > 0.

## Definition 0 — replication of the Researcher's rule, on Kraken
Causal percentage zigzag: a swing high at the running high is confirmed when a later bar's low is at least X below that high; a swing low is confirmed when a later bar's high is at least X above the running low. A reversal cannot be confirmed on the same bar that set the extreme. Levels are usable only after confirmation.

- X grid, chosen on train only, by maximizing the pooled (3 pairs) Fib-minus-placebo bounce-rate difference among values with at least 50 train Fib touches (else the max available): 1d {0.10, 0.15, 0.20, 0.25, 0.30}; 1h {0.03, 0.05, 0.08}.
- Fib set: {0.382, 0.5, 0.618, 0.786}. Fixed non-Fib set: {0.33, 0.45, 0.55, 0.70}.
- Test 1 (bounce rate). After a confirmed A-to-B leg, level L = B - r(B-A) (mirrored on down legs). Ineligible if already crossed between B and confirmation. Scan from the bar after confirmation, max 400 bars, or until a new extreme beyond B. First touch = price trades through L. Bounce if, starting the bar after the touch, price moves k = 0.075·|leg| back toward B before moving k further past L. A later bar that hits both is a fail. Statistic: bounce rate pooled across the 4 Fib levels. Placebo: 2,000 draws of 4 levels i.i.d. uniform on [0.33, 0.83] (evaluated on a 0.0025 grid), one-sided p = (1 + count of draws with rate >= Fib) / (1 + draws). Also report the fixed non-Fib set.
- Test 2 (retracement clustering) and Test 3 (duration ratios): same rules as the Researcher's pre-registration (descriptive / hindsight pivots, not tradable). Reported for Definition 0 only, not in the primary Holm family.
- Test 4 (tradable rule): after confirmation, limit at the 0.618 retracement in the trend direction (long after an up leg, short after a down leg). Stop at r = 0.806. Target = B. Time stop = 3 × leg duration (bars), then exit at that bar's close. Unfinished at data end: excluded. Placebo: entry r drawn per leg from the 0.0025 grid on [0.45, 0.75], stop at r+0.188; 2,000 draws. Fixed non-Fib entries 0.55 (stop 0.738) and 0.70 (stop 0.888). Mean net return per trade; one-sided permutation p vs placebo; t-test of Fib net mean vs 0.

## Definition 1 — alternative swing: ATR zigzag, original bounce and rule
Same bounce (Test 1) and tradable rule (Test 4) as Definition 0, but swings are confirmed when price retraces N × ATR(14) from the running extreme, where ATR is Wilder ATR using bars up to and including the bar before the candidate confirmation bar (the confirmation bar's range does not set the threshold). ATR warm-up: 14 bars; earlier bars are not used for confirmation. Grid, chosen on train with the same Fib-minus-placebo bounce-rate rule as Definition 0: N in {2.0, 3.0, 4.0} for 1d and for 1h. Same-bar confirmation of the extreme is forbidden.

## Definition 2 — alternative bounce: percentage zigzag, close-confirmation bounce; close-based rule
Swings: the same percentage zigzag as Definition 0, with X re-chosen on train under this bounce definition (same X grid and selection rule, at least 50 train touches when available).

Bounce (Test 1 alt): after a first touch of L, starting with the touch bar's close, it is a bounce if a close is back on the B side of L by at least 0.5% of the touch-bar close within 10 bars, before a close is through L by at least 0.5%. If neither happens in 10 bars: not a bounce (touch counts, bounce does not). Same-bar close already 0.5% through L: fail. Same-bar close already 0.5% back toward B, and not 0.5% through: bounce.

Tradable rule (Test 4 alt): limit at 0.618 as in Definition 0 (gap-through fills at the open). Exit on a close 0.5% of entry back through L against the trade (stop, filled at that close) or a close at or through B (target, filled at max(B, open) on that bar for longs, min(B, open) for shorts — if the bar opens through the target, fill at the open). Time stop: 10 bars after entry, exit at close. Costs 20 bps per fill. Placebo and fixed non-Fib entries as in Definition 0, with this exit rule (stop distance for placebo: a close 0.5% through the placebo entry, not r+0.188).

## Baselines (every definition, train and holdout)
1. Buy-and-hold: equal notional 1/3 XBT, 1/3 ETH, 1/3 SOL, bought at each pair's first close in the period and sold at its last close, minus 40 bps round trip. Pairs missing in a period are omitted and weights renormalized. This is the equity-curve baseline.
2. Random-level placebo: as in Tests 1 and 4.
3. Random-entry control (Test 4 path only): for each Fib trade, one synthetic trade on the same pair, starting at a uniformly chosen later bar in the same period that is not during an open position, with the same stop distance in percent of entry, the same target distance, and the same time stop; 2,000 draws of the whole set; report mean net return and the share of draws whose mean >= Fib's.
4. Walk-forward (train only, not used to pick the holdout parameters): three expanding folds with cutoffs at 40%, 55%, and 70% of the full series (the last fold's test segment is the remainder of train, i.e. 55–70%). On each fold, X or N is re-chosen on the fold's training prefix and Test 1 / Test 4 are evaluated on the fold's test segment. Report the three fold results and their mean. The holdout still uses parameters chosen on the full train.

## Multiple-testing correction
Primary family: 3 definitions × 2 timeframes × 2 tests (T1, T4) = 12 holdout p-values (T1 vs random-level placebo; T4 vs random-level placebo), pooled across the three pairs. Holm-Bonferroni adjustment. Per-pair numbers are descriptive. Tests 2–3 and walk-forward and random-entry p-values are secondary.

## Pass / fail (edge bar)
A definition × timeframe "passes" on the holdout only if all of: (i) Test 4 has at least 100 trades, (ii) the one-sample t-stat of Test 4 net returns vs 0 is > 3, (iii) Test 4 mean net return is > 0 after costs, (iv) the Holm-adjusted holdout p-value for T1 or T4 is < 0.05, with the same sign as train (Fib better than placebo). Otherwise FAIL. Insufficient sample (<100 holdout T4 trades) is a fail of the edge bar, not a pass. The overall headline for this folder is PASS only if at least one definition × timeframe passes; otherwise FAIL. Numbers are not rounded up; missing metrics are written as null / "not measured".

## What is not tested here
D. Winter FFT phi-coherence, and round-number / published-level bounce rates, are in the sibling folders registered on this same date, not in this script.
