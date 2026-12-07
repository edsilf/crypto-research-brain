# Amendment v2 (2026-12-03 22:13 MST): align the run to Researcher's locked Spec A

This file amends, and for the run that follows supersedes, both `test_plan.md` (sha256 33d057e552cb711b5fb2fba151b7dbeee5648505966dcb57a4b5e818f90430e8, logged 22:07 MST) and `AMENDMENT-2026-12-03-v1-osler-clustering-and-binding-costs.md` (sha256 39d0ac3bcc1c0da7832382a65441af550956ff6902e45a263ad47b3b43232ea5, logged 22:09 MST). Those files are not edited.

This amendment is the Backtester's test plan for the run. It implements **Spec A** of the Researcher's locked specs as written:

- Path: `<brain-root>/raw/research/batch-04-phi-test/backtest-specs.md`
- sha256 verified 2026-12-03 22:11 MST and again 22:13 MST: `32945505a4cd4d8437f337a5c6750ccd3f86bcc46d342f737b0e3634938c8ee3` (starts 32945505, ends 8ee3). This matches the hash already logged in PREREG-LOG at 22:06 MST for that file.

This amendment must be hashed and appended to `<brain-root>/backtests/PREREG-LOG.md` **before** any bounce, clustering, or trade statistic is computed.

## What was computed before this amendment (none of it is a Spec A result)
- No `test_rounds.py`, `results.json`, or `results.md` existed, and no bounce, break, extension, or trade statistic had been computed.
- Data only: official Kraken OHLC copies, Coinbase Exchange candles trimmed to the last fully closed bar on or before 2026-12-03 23:59 UTC, and a live unauthenticated Coinbase/Kraken L2 snapshot at 22:07:54 America/Denver in `data/live_books_2026-12-03.json`.
- Design only: the original plan and v1 amendment (v1 had put SOL in the primary Holm family and had added stop-clustering tests and a touch-then-enter rule that Spec A does not use). Those are superseded for this run and are not results.

Paper-only. Phi/Fib is closed for trading. Spec B (Winter FFT) is not run.

## Spec A, as implemented (instruments, levels, rule, family)
Copied in substance from the locked Spec A; where Spec A left a numeric example, the value is frozen here.

**Data.** Hourly BTC and ETH in USD, not less than two years. Venues, named in `venue`: Coinbase Exchange public candles, official Kraken OHLCVT (hourly cut at 2026-09-30 23:00 UTC because the public OHLC API only returns 720 recent hours and the Oct-Nov 2026 gap was not trade-backfilled), and, if the public Binance.US kline API (`api.binance.us`, no key) returns a usable history, Binance.US. Global Binance (`api.binance.com` or equivalent) is never used. Calendar-fill Kraken no-trade bars. No wick clipping. Last fully closed bar on or before 2026-12-03 23:59 UTC. Fifteen-minute bars are robustness only if they can be fetched in this session; if not, they are "not measured" and are not in Holm or `n_trials`. SOL is not in the primary family. SOL hourly (same venues, when present) is a pre-registered descriptive appendix only, declared here before results, not added later.

**Split and inference (locked specs, both specs section).** First 70% of bars per pair, venue, and timeframe = train; last 30% = holdout, run once. Train outcome windows are censored at the cut. Holm-Bonferroni on the primary holdout family below; report raw p-values and 95% CIs beside Holm values. A Holm value of 1.00 is a cap, not a measured p. Block bootstrap with joint calendar-week blocks (BTC and ETH together; 2,000 replicates) for the pooled bounce-rate difference and for the trade-rule mean net; this is the reported CI. Long-only is primary. Planted-effect / power check on synthetic data, using the same code, is run and written **before** the real holdout is computed or read.

**Round levels (frozen, Spec A).** A level is "round" only if it is an exact multiple of a listed step (no Fibonacci, no prior highs).
- BTC: primary step $1,000; coarse subgroup {$5,000, $10,000}.
- ETH: primary step $100; coarse subgroup {$500, $1,000}.
(The coarse set is in the primary Holm family as test 2, as Spec A lists it there.)

**Placebo (density-matched, Spec A).** For each step s, placebo levels are {s*(k+0.3) and s*(k+0.7) for integers k}, L > 0. Same spacing and count per price region as the round grid.

**Touch and bounce (Spec A; horizons frozen here).** A touch is the first hourly bar whose low/high trades through L, with the previous close strictly on one side of L. After a touch is resolved (bounce, break, or horizon) the next first touch of that L may be counted. Bounce: after the touch, price moves 0.5 * ATR(14) back from the level before it moves 0.5 * ATR(14) through it. ATR is Wilder ATR(14), causal, using bars up to t-1. The 14 and the 0.5 multiple are frozen and are not tuned. A bar that trades both ways is a break (conservative). Horizon if neither has happened: 48 hourly bars (aligned with the trade-rule time stop). Unresolved touches count in the denominator and are neither bounce nor break. Support = approach from above; resistance = from below. Same-bar close already 0.5*ATR through L is a break; already 0.5*ATR back is a bounce.

**Trade rule (Spec A, long-only, secondary in the prose, but Holm member 3).** Buy a **bounce** (not a mere touch) at a round **support** in an uptrend (the prior daily close is above the prior 50-day simple moving average of daily closes). Entry = open of the bar after the bounce-confirmation bar. Stop = L - 0.25*ATR(14) (just beyond the round, not on it; 0.25 is the frozen Spec A example). Target = the closer of (entry + 1.5*(entry-stop) and the next larger round of the same step); skip if that R:R is < 1.5. Time stop: 48 hours, exit at that close. Same-bar stop and target: assume the stop. If the entry open is through the stop, fill the exit at the open (no position). The identical rule is run on placebo levels. One position per pair; skip if already in a trade. Starting equity 100. Size: 0.5% of equity at risk to the stop. Equity marked at daily closes. Sharpe: mean daily simple return / sample SD * sqrt(365), rf = 0; null if fewer than 10 daily returns or zero variance.

**Primary Holm family (Spec A, holdout, hourly, pooled BTC+ETH, one-sided toward a round-number edge).** Run separately on each price venue; the **headline venue** is Kraken hourly if that series has at least two years, otherwise Coinbase hourly (named in results). Coinbase (and Binance.US if obtained) are robustness of the same family, not extra Holm members added later.
1. Bounce rate at primary steps (BTC $1,000, ETH $100) vs density-matched placebo.
2. Bounce rate at the coarse subgroup (BTC $5,000 and $10,000, ETH $500 and $1,000) vs placebo.
3. Long-only trade-rule mean net return vs the same rule at placebo levels, under the **Binance.US pass/fail all-in cost** defined below.

Per-asset numbers are descriptive.

## Binding costs (Overseer 3; this supersedes Spec A's fee-only wording for pass/fail)
Pass/fail cost = taker fees on both legs + measured full bid-ask spread + size-aware slippage. Instant-buy and Kraken+ are excluded. The old 0.70% default is not used (the Researcher's batch-04 phi test used 0.70% RT; that is a code-review finding, not a cost here).

**Pass/fail fee legs**
- Binance.US non-BNB pairs, **taker-taker 0.04% round trip** (0.02% per side). Cost model tag: `binanceus_taker_taker_0.04pct_plus_measured_spread_slippage`. No global Binance data.
- Kraken Pro Tier 1 is 0.40% maker / 0.80% taker **per side**. Pass/fail uses **taker-taker 1.60% round trip**. Cost model tag: `kraken_pro_t1_taker_taker_1.60pct_plus_measured_spread_slippage`. Do not label this row "0.40/0.80".

**Measured spread and size-aware slippage (pass/fail).** For Coinbase and Kraken price venues, use the frozen 2026-12-03 22:07:54 America/Denver L2 snapshot in `data/live_books_2026-12-03.json` (method in that file): full bid-ask as the floor, plus walk-the-book extra versus touch interpolated at the trade's notional from the recorded $200 / $1,000 / $5,000 / $25,000 extras (mean of buy and sell), plus the causal volume-impact term from v1 (if notional Q > 1% of the entry bar's traded notional V = close*volume, add 0.5 * full_spread * (Q/(0.01*V) - 1) to each fill; else 0). All-in RT fraction = `fee_rt + full_spread + 2 * (interpolated_extra_vs_touch + volume_impact_per_fill)`. For a Binance.US *price* venue, if a contemporaneous public `api.binance.us` depth snapshot can be recorded in `data/` before statistics, use that book the same way; otherwise fall back to Overseer 1's 2026-12-03 22:03:21 America/Denver Binance.US depth snapshot ($10,000 RT impact 7.11 bps BTCUSD, 6.50 bps ETHUSD, 13.93 bps SOLUSD; source `raw/reviews/overseer-1/2026-12-03-batch-06-fees-verdict.md`) and state the fallback. For a Binance.US *cost row* on Coinbase or Kraken *prices*, the fee is 0.04% RT and the spread/slippage floor is the measured book of the price venue (a proxy, tagged in `cost_model`).

Headline `verdict` is PASS only if the edge bar (below) holds under **both** pass/fail all-in rows (Binance.US taker-taker 0.04% and Kraken T1 taker-taker 1.60%, each plus measured spread and slippage) on the headline venue's trade rule, **and** Holm-adjusted holdout p < 0.05 on H1, H2, or H3 with the same sign as train. A cheaper cost row alone is not a pass.

**Sensitivity rows only (not pass/fail), labelled exactly as follows**
- `kraken_pro_t1_mixed_maker_taker_1.20pct_plus_spread_slippage` — fees 1.20% RT (maker entry 0.40% + taker exit 0.80%), plus the same measured spread and slippage. Not labelled "0.40/0.80".
- `kraken_pro_t1_maker_maker_0.80pct_plus_spread_slippage` — fees 0.80% RT (0.40% per side), plus the same measured spread and slippage. Not labelled "0.40/0.80".
- `binanceus_taker_taker_0.04pct_plus_o1_10k_depth_impact` — fees 0.04% RT plus Overseer 1's $10,000 RT depth impact (7.11 bps BTC, 6.50 bps ETH, 13.93 bps SOL; the ~7 bps BTC/ETH and ~14 bps SOL interim figures), with no additional interpolated snapshot extras. Labelled as an interim sensitivity, not as the pass/fail cost.
- `kraken_pro_t3_mixed_maker_taker_0.60pct_plus_spread_slippage` — Spec A's Kraken Pro Tier 3 bookend (0.22% maker + 0.38% taker = 0.60% RT), plus the same measured spread and slippage. Comparison only.

Maker-maker and mixed rows assume the order type can post when labelled maker; they remain sensitivities.

## Validation gates (on top of, never replacing, the edge bar)
Edge bar: holdout trade_count >= 100, one-sample t-stat of net returns vs 0 > 3, and mean net return > 0, under each pass/fail all-in cost.

Four-gate permutation stack: (1) in-sample permutation, 2,000 label shuffles of round vs placebo among combined events, one-sided; (2) holdout permutation, same, 2,000 shuffles (primary p for Holm); (3) walk-forward, three expanding folds at 40% / 55% / 70% of the full series, parameters frozen; (4) walk-forward permutation, 2,000 shuffles in each fold's test segment.

`n_trials` for DSR/PBO: every trade-rule Sharpe that is computed and could be cherrypicked, namely (each obtained price venue among {Kraken, Coinbase, Binance.US}) × {primary steps, coarse subgroup} on hourly data. Expected 4 if two venues, 6 if three. Fifteen-minute or daily or SOL runs, if present, are descriptive and are not added to `n_trials`.

DSR: Bailey and López de Prado (2014) Deflated Sharpe Ratio on the headline trade-rule daily equity returns (headline venue, primary-step rule), N = n_trials, T = number of daily equity returns, using sample skewness and Pearson kurtosis. Null with a reason if T < 10, zero variance, or N < 2.

PBO: CSCV with S = 8 equal-time groups of the full sample, all C(8,4) = 70 splits, picking the best IS Sharpe among the n_trials variants, `pbo` = the fraction with OOS relative rank worse than the median. Null with a reason if fewer than 8 non-empty groups or fewer than 2 defined Sharpes.

Required results.json keys: method, category (`experimental`), status, venue, cost_model, test_window, trade_count, win_rate, total_return_pct, max_drawdown_pct, sharpe, t_stat, baseline_return_pct, holdout_pass, equity_curve, dsr, pbo, n_trials, verdict, blocked_reasons. If a required field is missing and cannot be a documented null, `verdict` = `BLOCKED` and `blocked_reasons` lists the gap. Otherwise `verdict` is `PASS` or `FAIL` versus the bar, pending Overseer review. `holdout_pass` is true only when verdict is PASS. Numbers are not invented or rounded up.

## Scope
Experimental, paper-only. A pass does not authorize real money.
