# Round 2 variant spec W: D. Winter phi coherence (W-4h, W-1d, W-1w)
STATUS: DRAFT pending Overseer 3 + Lead Brain review, NOT RUN. Part of PREREG-round2-2026-12-04.md (master). Every common rule (engine, risk block, costs, controls, statistics, gates, labels) is in the master; this file fixes only what is specific to W. Nothing here is tuned: there is no parameter grid. Every value below is final.

## Idea tested
D. Winter's claim: when the two strongest cycles in a rolling spectrum of the price series stand in a golden-ratio relationship (ratio ~1.618), the market is "phi-coherent" and the sine-extrapolated direction is more reliable. Round 1 (2026-12-03-phi-coherence-fft/test_plan.md, e5301be8) was written but NEVER RUN (DEPRIORITIZED). The Researcher's pilot (batch-04, 3 pairs, daily/4h, 17 pooled trades, placebo p=0.26, v2 FAIL) used the same window. This round re-specifies the flag with the round-1 FFT definition (below) and adds exits, risk limits, the point-in-time universe and a placebo-ratio control.

## Variants (3, all primaries; all long-only)
| id | bar | FFT window W (closes) | forecast horizon H (bars) | flag decluster gap | label |
|---|---|---|---|---|---|
| W-4h | 4h (00/04/08/12/16/20 UTC) | 128 (21.3 days) | 12 (2 days) | 12 bars | INFORMATION-ONLY (pilot holdout overlap) |
| W-1d | 1d (UTC day) | 128 | 10 | 10 bars | INFORMATION-ONLY (pilot holdout overlap) |
| W-1w | 1w (Mon 00:00 to Sun 23:59:59 UTC, built from 7 closed daily bars) | 64 (1.2 years) | 4 | 4 bars | SCREEN (no earlier W-1w test; same price path as everything else) |
Parameter origin: the round-1 grid midpoints (1d: W 128, H 10; 1h: W 256, H 24), re-expressed for 4h and weekly bars. They were NOT selected on any outcome. There is no walk-forward re-selection.

## Flag (closed bars only; features at bar t use bars with index <= t)
1. Take the last W closes ending at bar t (all W bars must exist; any missing bar in the window means no flag). r_i = ln(close_i / close_{i-1}), N = W-1 returns.
2. Hann window w = scipy.signal.windows.hann(N, sym=False). X = numpy.fft.rfft(r * w). Power P[k] = |X[k]|^2 for k = 1..K, K = floor((N-1)/2) (DC and the Nyquist bin dropped).
3. Bin k is a peak if (k = K or P[k] > P[k+1]) and (k = 1 or P[k] > P[k-1]) and P[k] >= the 75th percentile (numpy.percentile, linear) of {P[1..K]}. At k = 1 only the inward neighbour P[2] is compared; at k = K only P[K-1].
4. Need at least 2 peaks. Take the two peaks with the largest power. Ratio rho = k_high / k_low (> 1).
5. Flag if |rho - phi| / phi <= 0.03, phi = 1.6180339887 (rho in about [1.56949, 1.66657]).
6. Declustering per coin: after a flag, the next flag on that coin must be at least the gap in the table above (in bars) later. Declustering is applied to the flag series whether or not a trade results.
Note (disclosed): bin indices are integers, so flagged ratios are drawn from a lattice (for example 8/5, 13/8, 21/13, 11/7, 16/10 and similar pairs). Placebo ratios live on the same lattice, which is why the placebo is run through the identical pipeline.

## Direction (sine forecast, round-1 definition)
k* = argmax of P[1..K]; theta = angle(X[k*]). Predicted H-bar return sign = sign of S = sum over j = N .. N+H-1 of cos(2 pi k* j / N + theta). If S > 0: LONG signal. If S <= 0 (including exactly 0): no trade (counted as "flagged, not long"). Shorts are NOT tested (spot venue, long-only rule); the short side is "not measured".

## Entry, stop, target, time stop (common engine, MASTER section 4)
Signal at the close of bar t. Market fill at the open of the first 1h bar of bar t+1 (rule for a missing 1h bar in MASTER section 4). Stop = fill - 2.0 x ATR14(bar t); target = fill + 3.0 x ATR14(bar t) (gross R:R = 1.5 exactly, which meets the >= 1.5 rule); ATR is Wilder, native bars, up to and including bar t. Time stop at the open of the first 1h bar at or after fill + max hold. Max hold / min hold / cooldown (bars): 4h 30 / 6 / 6; 1d 20 / 3 / 3; 1w 8 / 2 / 2. Min hold has no binding effect (the only exits are stop, target, time stop, daily-stop flatten; none is discretionary); it is recorded for audit.

## Warm-up and point-in-time eligibility
A coin is eligible for W-<tf> from the later of 2022-01-01 00:00 UTC and (first bar of that coin's snapshot series at that timeframe + 128 bars for 4h and 1d, + 64 bars for 1w). First bars are in INVENTORY.tsv. New listings are therefore excluded until warm-up completes (for example TRUMP: first 1d bar 2025-01-21, eligible for W-1d from about 2025-05-29; PEPE and WIF: first bar 2024-11-13, eligible from about 2025-03-21).

## Primary statistic and p-value
- Scored per-trade quantity: net return on equity at entry (net P&L in dollars / equity at the entry fill), pass/fail cost row.
- Primary test statistic: mean net return per trade of the W-<tf> book in the scored block.
- PRIMARY p-value: placebo-ratio permutation p (one-sided, "phi book better than placebo books"). 1,000 draws; for each draw rho_p ~ Uniform[1.30, 2.00] excluding [0.97 phi, 1.03 phi]; the flag becomes |rho - rho_p| / rho_p <= 0.03; everything else identical (same W, H, decluster gap, sine direction, exits, engine, costs, cap). p = (1 + #{placebo books with mean net >= phi book's}) / (1 + 1000). A placebo book with fewer than 10 trades is kept in the count with its mean and flagged.
- Controls that must also hold for the "candidate" label (MASTER section 8): matched random entry, circular-shift shuffled timing (both defined in MASTER). Each at p <= 0.05, unadjusted, one-sided.
- Gating t (MASTER section 7): cluster-robust t of mean per-trade net return, clusters = calendar blocks of 7 days (4h), 14 days (1d), 28 days (1w) of entry fill time. The same block length is the block-bootstrap length (10,000 resamples).

## Secondary (reported, not in Holm, not used for gating)
Directional accuracy of the sine forecast, flagged vs declustered unflagged windows (round-1 test 1); AR(1) forecast accuracy; the same flag on log(1+volume) with frozen W, H (round-1 test 7); per-coin tables; uncapped signal-level series (MASTER section 9); buy-and-hold baselines.

## Expected-sample disclosure
Empirical train signal counts (flags, long flags, post-cooldown counts, cap-bounded counts) are NOT in this file; they are produced from the frozen rules by code/count_signals.py (signals only, no prices of outcomes, no returns) and filed as a separate hashed appendix after this file is hashed. Rule: expected train trades < about 245 means UNDERPOWERED (expected holdout trades about 0.408 x train; below 100 holdout trades the verdict is "insufficient sample", never "pass"). W-1w is expected to be flagged on structure: at most 5 concurrent positions with 8-week max hold and 2-week cooldown, weekly bars, 182 train weeks.
