# Amendment v1 (2026-12-03 22:09 MST): Osler-style clustering test and binding cost / validation rules

This file amends, and for the run that follows supersedes, `test_plan.md` (sha256 33d057e552cb711b5fb2fba151b7dbeee5648505966dcb57a4b5e818f90430e8, logged 2026-12-03 22:07 MST). The original plan is not edited. This amendment is to be hashed and appended to `<brain-root>/backtests/PREREG-LOG.md` before any bounce, clustering, or trade statistic is computed.

Paper-only research. No live or paper broker orders. Phi/Fib trading is closed; Fibonacci and prior-ATH families from the original plan are dropped from this run (they are not Osler round-number tests). D. Winter FFT remains deprioritized and is not run here.

## Question
On BTC, ETH, and SOL: (1) do prices bounce more often, and break less often, at round number levels than at density-matched non-round levels (Osler 2000)? (2) After a break, does price extend farther in the break direction at rounds than at non-rounds, consistent with stop-loss orders clustering just beyond the round (Osler 2003)? (3) Does a long-only bounce rule that places its stop *just beyond* the level, not on it, have a net edge after binding all-in costs?

## Data (price series: Coinbase and Kraken only; never Binance)
- Hourly (primary) and daily (robustness only, not in the primary Holm family) OHLC for BTC, ETH, and SOL in USD.
- Kraken: official OHLCVT archive through 2026-09-30, public OHLC API for daily bars through the last fully closed bar on or before 2026-12-03 23:59 UTC; hourly Kraken is cut at 2026-09-30 23:00 UTC (same pre-registered fallback as the Fib folder). Calendar-fill of no-trade bars. No wick clipping.
- Coinbase Exchange public candles (`api.exchange.coinbase.com`), same pairs (BTC-USD, ETH-USD, SOL-USD), last fully closed bar on or before 2026-12-03 23:59 UTC, history as far as the public API provides, not less than two years of hourly bars where the product existed.
- Never Binance, Binance.US, or any Binance market-data endpoint for prices or books.
- Each price venue is run separately and tagged as `venue` in results.

## Split and causality
First 70% of bars per pair and venue and timeframe = train; last 30% = holdout, run once. A touch is assigned to the period of the touch bar. Train bounce, break, extension, and trade outcomes may not use holdout bars; incomplete train events are excluded. Features at bar t use only index < t (ATR and the 50-day average use completed prior bars). No lookahead. Parameters below are frozen (not tuned on train or holdout).

## Round levels (frozen)
A level is "round" only if it is an exact multiple of a listed step (no Fibonacci, no prior highs).
- BTC: primary step $1,000; pre-registered coarse subgroup {$5,000, $10,000}.
- ETH: primary step $100; coarse subgroup {$500, $1,000}.
- SOL: primary step $5; coarse subgroup {$10, $25}. (SOL is included in the primary pooled family; this is declared here, before results, not added later.)
A bar touches L if low <= L <= high and the previous close is strictly on one side of L. De-repeat: the same L is not counted again within 5 bars. Approach from above = support test; from below = resistance test.

## Density-matched placebo (arbitrary levels)
For each step s, placebo levels are {s*(k+0.3) and s*(k+0.7) for integers k}, L > 0. This preserves spacing and the number of levels per price region. Touches, bounces, breaks, extensions, and the trade rule are computed identically. Do not compare a dense round grid to a sparser random set.

## Bounce vs break (primary statistical test)
ATR(14) is Wilder's ATR, causal, using bars up to and including t-1 (the touch bar does not set the threshold). k = 0.5 * ATR(14) at the touch, in price units. Horizon H = 24 hourly bars (5 daily bars on the daily robustness run).
- After a touch of L at bar t, starting with bar t's close and then bars t+1..t+H: a **bounce** if price moves at least k back in the bounce direction (down after resistance, up after support) before it moves at least k through L in the break direction; a **break** if it moves at least k through L first. A bar that trades both is a **break** (conservative). If neither happens by H: neither bounce nor break (touch still counts; these "unresolved" touches are in the denominator of bounce rate and break rate).
- On the touch bar, if the close is already k through L, it is a break; if already k back, a bounce; if the open gapped through L and the close is k through, a break.
- Bounce rate = bounces / touches. Break rate = breaks / touches. Headline comparison: primary-step bounce rate, hourly, pooled BTC+ETH+SOL, rounds vs placebo, one-sided (rounds higher). Also report break rates and per-pair numbers (descriptive).

## Stop clustering / extension after a break (primary mechanistic test)
On each **break** (as defined above):
- Extension at 4 bars and at 12 bars after the break bar: signed price move in the break direction, in units of the pre-break ATR, measured from L (not from the break-bar close). Hourly primary; 1 and 3 bars on daily robustness.
- Hypothesis: mean extension after round breaks is larger than after placebo breaks (one-sided).
- Placement band: δ = 0.25 * ATR(14). For support tests, count subsequent swing lows (percentage zigzag, X = 3% hourly / 20% daily, confirmed only after the extreme) that fall in (L - δ, L); for resistance tests, swing highs in (L, L + δ). Opportunity denominator = number of touches of that level family. Compare the rate of "extrema just beyond the level" at rounds vs placebo (one-sided, rounds higher). This is the stop-placement-just-beyond-the-round test. The zigzag here is used only to locate extrema, not to pick levels.

## Trade rule (paper only, secondary, long-only)
After a **support** touch of a qualifying level, if the touch bar does not close as a break, and the prior day's 50-day simple moving average of daily closes is defined and the previous daily close is above it (uptrend filter): enter long at the next bar's open. Stop = L - 0.25*ATR (just beyond the round, not on it). Target = min(entry + 1.5 * (entry-stop), next larger level of the same step); skip the trade if the achievable R:R (to the closer of those two) is < 1.5. Time stop: 48 hourly bars (or 5 daily bars), exit at that close. Same-bar stop and target: assume the stop. If the next open gaps through the stop, fill the exit at the open and skip a new entry. Gap-through of a limit is not used (entry is at the open). The identical rule is run on placebo levels. One position per pair; skip if already in a position. Starting equity 100. Size: 0.5% of equity at risk to the stop. Equity marked at daily closes. Sharpe: mean daily simple return / sample SD * sqrt(365), rf = 0; null if fewer than 10 daily returns or zero variance.

## Binding all-in costs (Overseer 3; supersedes the original plan's 10 bps + 10 bps and the old 0.70% default)
Pass/fail cost = **taker fees on both legs + measured full bid-ask spread + size-aware slippage**. Instant-buy and Kraken+ are excluded. Maker-maker and mixed maker-taker are sensitivities only and are not used for the verdict.

Fee legs (published schedules read 2026-12-03; Binance.US 0%/0.02% launched 2026-04-22, still described as subject to change):
- **Binance.US** non-BNB pairs, taker-taker: **0.04%** round trip. This is a cost model only. No Binance price or book data are used.
- **Kraken Pro Tier 1**, taker-taker: **1.60%** round trip.

Measured spread and size-aware slippage, frozen from a live unauthenticated L2 snapshot taken **2026-12-03 22:07:54 America/Denver** (2026-12-04T05:07:54Z), method recorded in `data/live_books_2026-12-03.json`:
- Endpoints: `GET https://api.exchange.coinbase.com/products/{BTC-USD,ETH-USD,SOL-USD}/book?level=2` and `GET https://api.kraken.com/0/public/Depth?pair={XBTUSD,ETHUSD,SOLUSD}&count=100`. No login.
- Full bid-ask spread, this snapshot (floor, in bps of mid): Coinbase BTC 0.0019, ETH 1.4002, SOL 1.4867; Kraken XBT 0.0194, ETH 2.2279, SOL 1.4862.
- Size-aware add-on at a $1,000 clip (mean of buy and sell walk-the-book extra versus the touch, this snapshot, in bps): Coinbase BTC 0.0000, ETH 0.5080, SOL 0.3174; Kraken XBT 0.2986, ETH 0.0000, SOL 0.0000. For other notionals, linearly interpolate (and, above $25,000, extrapolate from the $5,000–$25,000 segment, floored at 0) the recorded extras at $200, $1,000, $5,000, and $25,000 in that file, averaging buy and sell. This snapshot is a lower-bound for a quiet moment, not a size-aware historical book.
- Additional volume impact, causal, from the trade's actual notional Q and the entry bar's traded notional V = close * volume: if Q > 0.01 * V, add 0.5 * full_spread * (Q / (0.01*V) - 1) to each fill; else 0.
- All-in round-trip cost, as a fraction of notional: `fee_rt + full_spread + 2 * (interpolated_extra_vs_touch + volume_impact_per_fill)`. Applied to every completed trade. Unfilled or data-end trades are excluded, not marked at a fictional exit.

For the Binance.US *cost row*, the fee leg is 0.04% RT and the spread/slippage floor is the measured book of the **price venue** of that run (Coinbase or Kraken). A Binance.US book is not used (no Binance data). This proxy is stated in `cost_model`. For the Kraken T1 cost row, the fee is 1.60% RT; if the price venue is Kraken, the Kraken book is used; if the price venue is Coinbase, the Coinbase book is used (a Kraken fee on Coinbase prices is a cost sensitivity, also tagged).

Each results record is tagged with `venue` (price venue) and `cost_model` (one of `binanceus_taker_taker_0.04pct_plus_measured_spread_slippage` or `kraken_pro_t1_taker_taker_1.60pct_plus_measured_spread_slippage`).

The old 0.70% round-trip default is not used. The Researcher's batch-04 phi test used 0.70% RT; that is noted in the code review and is not reused here.

## Baselines, permutation stack, and walk-forward
1. Density-matched placebo, as above.
2. In-sample permutation (gate 1): 2,000 shuffles of the round vs placebo labels among the combined touches (or trades) in train, preserving counts; one-sided p.
3. Holdout permutation (gate 2): the same, on the holdout, 2,000 shuffles. This is the primary p for Holm on bounce rate and on post-break extension.
4. Walk-forward (gate 3): three expanding folds with cuts at 40%, 55%, and 70% of the full series (test = the next train segment; the last fold's test is 55–70%). Parameters are frozen, so this is a stability check, not a re-tune. Report fold bounce-rate differences, extension differences, and trade net means.
5. Walk-forward permutation (gate 4): 2,000 label shuffles inside each fold's test segment; report the fraction of shuffles with a difference as large as observed, and the mean of the three fold p-values.
6. Buy-and-hold equal 1/3, all-in RT charged under each cost model, equity-curve baseline.
7. Random-entry control on the trade rule: same number of trades, random eligible opens in the period, long-only, same stop/target/time-stop construction and all-in costs; 2,000 draws.
8. t-stat: one-sample t of trade-rule net returns vs 0, computed separately under each cost model.

## Multiple testing, DSR, PBO, n_trials
Primary Holm family (holdout, pooled BTC+ETH+SOL, computed on each price venue and then also with venues kept separate as robustness, but the *headline* Holm set is **Kraken hourly** to avoid double-counting two overlapping books):
- H1: primary-step bounce rate, rounds vs placebo (permutation p).
- H2: coarse-subgroup bounce rate, rounds vs placebo.
- H3: post-break 12-bar mean extension, rounds vs placebo (4-bar is descriptive).
- H4: extrema-just-beyond rate, rounds vs placebo.

The trade rule is secondary (not in Holm). Coinbase hourly and both daily runs are robustness, counted in `n_trials` (below), not added to Holm after seeing results.

`n_trials` (frozen count for Deflated Sharpe, recorded in results): every trade-rule Sharpe that will be computed and could have been cherrypicked, namely 2 price venues × {hourly, daily} × {primary step, coarse subgroup} = 8, under a single cost model. DSR and PBO are reported under each cost model using this n_trials = 8. Bounce-rate-only analyses are not Sharpes and are not added to n_trials. If a cell has no trades, it still counts as a tried variant (Sharpe null).

Deflated Sharpe Ratio (Bailey and López de Prado, "The Deflated Sharpe Ratio", 2014): compute DSR from the headline trade-rule Sharpe (Kraken hourly, primary step, long-only rule) using the formula in that paper, with N = n_trials, T = number of daily equity returns, and the sample skewness and kurtosis of those daily returns. Record `dsr` as the probability that the observed Sharpe is not a fluke given N trials (their DSR = PSR(SR0)). If T < 10 or variance is zero or N < 2, set `dsr` to null and state the reason.

PBO / CSCV (Bailey, Borwein, López de Prado, and Zhu): S = 8 equal-time chronological groups of the full sample; all combinations of S/2 groups as the "IS" set (C(8,4) = 70); on each combination, pick the variant with the best IS Sharpe among the 8 variants, evaluate it on the complement, and compute the relative OOS rank. `pbo` = the fraction of combinations in which that relative rank is worse than the median (standard PBO). If fewer than 8 non-empty groups or fewer than 2 variants with a defined Sharpe, set `pbo` to null and state the reason.

## Pass / fail / BLOCKED
Required fields in results.json: method, category, status, venue, cost_model, test_window, trade_count, win_rate, total_return_pct, max_drawdown_pct, sharpe, t_stat, baseline_return_pct, holdout_pass, equity_curve, dsr, pbo, n_trials, verdict, blocked_reasons. Use null with a reason in a sibling `*_reason` key or in `blocked_reasons` when a metric is not measured.

If any required field is missing and cannot be filled with a documented null-plus-reason, `verdict` = `BLOCKED` and `blocked_reasons` lists what is missing.

Edge bar (never replaced by DSR/PBO): holdout trade_count >= 100 AND t-stat of net returns vs 0 > 3 AND mean net return > 0, under the **all-in** cost, AND Holm-adjusted holdout p < 0.05 on H1 or H3 with the same sign as train.

Headline `verdict` (pending Overseer review):
- `BLOCKED` if required fields are missing as above.
- `PASS` only if the edge bar is met **under both** cost models (Binance.US all-in and Kraken T1 all-in) on the headline run (Kraken hourly, primary-step trade rule and the Holm condition above).
- otherwise `FAIL`.
A Binance.US-only edge is not a pass. `holdout_pass` is a boolean copy of whether the headline verdict is PASS.

Missing metrics are not invented or rounded up.

## Scope
Experimental, paper-only. Stops parked exactly at a round number are, under Osler's mechanism, a poor location; the trade rule already places the stop 0.25*ATR beyond the level. Real money is not authorized by a pass here.
