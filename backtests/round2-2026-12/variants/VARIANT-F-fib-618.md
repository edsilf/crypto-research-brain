# Round 2 variant spec F: Fibonacci 61.8% retracement bounce, long-only (F-4h, F-1d, F-1w)
STATUS: DRAFT pending Overseer 3 + Lead Brain review, NOT RUN. Part of PREREG-round2-2026-12-04.md (master). Common rules (engine, risk block, costs, controls, statistics, gates, labels) are in the master. No parameter grid exists in this file: every value is final.

## Idea tested
After a confirmed up-leg A (swing low) to B (swing high), price retraces to the 0.618 level of the leg and bounces to B. Round 1 (2026-12-03-fib-kraken-alt-swings, BTC/ETH/SOL, Kraken): FAIL (1d def1 n=80, t=+0.95; 1h def1 n=772, t=-4.21). This round re-tests the same idea on 27 Coinbase USD coins, 2022-2026, with fixed values, new timeframes (4h, weekly), the global risk block and a random-level placebo.

## Variants (3, all primaries; long-only; down-legs produce no trade; short side "not measured")
| id | bar | label |
|---|---|---|
| F-4h | 4h aligned 00/04/08/12/16/20 UTC | INFORMATION-ONLY, forward confirmation required |
| F-1d | 1d (UTC day) | INFORMATION-ONLY, forward confirmation required |
| F-1w | 1w (Mon 00:00 to Sun 23:59:59 UTC from 7 closed daily bars) | INFORMATION-ONLY, forward confirmation required |
Reason for all three (Overseer 3, A1): contaminated at rule level. Round-1's holdout covered BTC/ETH/SOL through 2026-12-02 (for BTC and ETH it also covers 2.5 to 3.5 years of this round's train window); the swing family "def1" (ATR zigzag) is the definition with the best round-1 1d holdout result, so keeping the family is holdout-informed. Any result here carries NO weight; to count, it needs forward or paper confirmation on data after the holdout end (paper only with the Owner's approval).

## Swing definition (ATR zigzag, round-1 def1 family; N fixed at 3.0)
N = 3.0 x ATR for all three bars. Why 3.0: it is the middle of the round-1 grid {2.0, 3.0, 4.0}; round 1 selected 2.0 (1d) and 4.0 (1h) by its own rule, and those selected values are deliberately NOT used (they came from a process that saw the holdout). N is not tuned.
- ATR14 = Wilder ATR on native bars. At bar t the threshold uses ATR14 through bar t-1 (the confirmation bar's own range does not set the threshold). Needs 14 bars of ATR.
- State machine per coin (closed native bars only):
  - UNKNOWN (start): track running high (with index) and running low (with index). At bar t, before updating: if high_t - runLow >= N x ATR_{t-1}, confirm a swing LOW at runLow, state = UP, runHigh = high_t at index t. Else if runHigh - low_t >= N x ATR_{t-1}, confirm a swing HIGH at runHigh, state = DOWN, runLow = low_t at index t. If both hold on one bar, confirm neither. Then update the extremes with bar t.
  - UP: if high_t > runHigh then runHigh = high_t (index t) and no confirmation on this bar. Else if runHigh - low_t >= N x ATR_{t-1}: confirm swing HIGH B = runHigh at its index; state = DOWN; runLow = low_t at index t.
  - DOWN: mirror image (confirm swing LOW when high_t - runLow >= N x ATR_{t-1} and bar t did not set a new running low).
- A reversal cannot be confirmed on the bar that set the extreme. A swing is usable only from its confirmation bar close.

## Setup, entry, stop, target (up-legs only)
At the confirmation of swing HIGH B, with A = the most recently confirmed swing LOW (must exist), leg = B - A > 0, leg duration D = index(B) - index(A) native bars (at least 1).
- Level L = B - 0.618 x leg (limit buy). Stop S = B - 0.806 x leg. Target T = B. Gross R:R = (B - L)/(L - S) = 0.618/0.188 = 3.29 (meets >= 1.5).
- Ineligible if any native bar from index(B)+1 through the confirmation bar has low <= L (level already crossed before confirmation).
- The order becomes active at the close of the confirmation bar and is monitored on 1h bars from the next 1h bar. It is cancelled at the first of: (a) a 1h bar with high > B (new extreme beyond B) before any fill; (b) a 1h bar with low <= S before a fill; (c) expiry after 3 x D native bars (minimum 3 bars) from the confirmation bar close.
- Fill: first 1h bar with low <= L. If that bar opens at or below L, fill at the open; otherwise fill at L. Same 1h bar touching both L and S after the fill: stop is assumed first (conservative), including on the entry bar. A bar that opens at or below S after the fill exits at its open.
- A fill needs capacity at fill time (global cap 5, one position per coin, cooldown, daily stop not active); if the cap is full when L is touched the order is cancelled and counted "cap_skipped". Several orders touched in one 1h bar are served in order of (confirmation time, then coin ticker alphabetical).
- Sizing: stop distance as a fraction of the fill price = (fill - S)/fill; notional = 0.5% equity / that fraction, cut to the 1x cap and the $10 minimum (MASTER section 5).
- Exit: stop S (market on touch, gap fills at open), target B (fill at B, open if the bar opens at or above B), time stop = min(3 x D native bars, max hold for the bar) after the fill (bar max hold: 4h 30, 1d 20, 1w 8; exit at the open of the first 1h bar at or after the time). Min hold / cooldown (bars): 4h 6 / 6; 1d 3 / 3; 1w 2 / 2 (min hold is non-binding because no exit is discretionary).

## Warm-up and point-in-time eligibility
Eligible from the later of 2022-01-01 00:00 UTC and (the coin's first snapshot bar at that timeframe + 40 native bars: 14 for ATR plus 26 for structure). First bars: INVENTORY.tsv. A leg whose A or B lies before eligibility is not used.

## Primary statistic and p-value
- Scored per-trade quantity: net return on equity at entry (pass/fail cost row). Primary statistic: mean over the scored block.
- PRIMARY p-value: random-level placebo p (one-sided). 1,000 draws; in each draw every eligible leg gets its own r drawn uniformly from the grid {0.45, 0.4525, ..., 0.75} (step 0.0025) excluding [0.598, 0.638]; the placebo level is B - r x leg and its stop is B - (r + 0.188) x leg (so S stays above A); target B; the same eligibility, cancel, fill, size and exit rules; the same engine and cap. p = (1 + #{placebo books with mean net >= Fib book's}) / (1 + 1000).
- Additional controls required for "candidate" (MASTER section 8): matched random entry and circular-shift shuffled timing, each p <= 0.05 one-sided. Descriptive only: the two fixed non-Fib levels 0.55 (stop 0.738) and 0.70 (stop 0.888).
- Gating t: cluster-robust t, clusters of 7 days (4h), 14 days (1d), 28 days (1w) of entry fill time; same block length for the 10,000-resample block bootstrap.

## Secondary (reported, not in Holm)
Round-1 Test 1 bounce rate (Fib levels vs placebo levels, bounce = move of 0.075 x leg back toward B before a further 0.075 x leg past L); per-coin tables; uncapped signal-level series (MASTER section 9); buy-and-hold baselines.

## Expected-sample disclosure
Empirical train signal counts (confirmed up-legs, eligible setups, touched/filled orders before expiry, cap-bounded counts) are produced by code/count_signals.py from these frozen rules, signals only, no returns, and filed as a separate hashed appendix after this file is hashed. Underpowered rule: expected train trades < about 245 (expected holdout about 0.408 x train; below 100 holdout trades the verdict is "insufficient sample").
