# Pre-registered specs for the Backtester (do not run here)

- Date written: 2026-12-03
- Author: Crypto Researcher, after Overseer 1 and Overseer 3 reviews of batch 04
- Status: draft specs, frozen for the Backtester. Not executed in this batch.
- These tests are **offline / paper only**. Neither idea is cleared for real money. Even a pass unlocks at most 30 days of paper, then small size, then the Owner's approval, under the risk limits below.

Risk limits (if a later test ever passes): 0.5% risk/trade, 1x max exposure, R:R ≥ 1.5, 2% daily loss stop, max 5 open positions, a stop with every buy.

Venue and costs (use these unless the Backtester has measured Binance.US spreads):
- Primary venue assumption: Binance.US Advanced (Spot). Long-only (spot cannot short).
- Fees, read 2026-12-03 from https://www.binance.us/fees: 0% maker / 0.02% taker on all pairs other than the Tier 0 pair (BNB/USD only, 0% / 0.01%). No volume requirement for that 0.02% rate. Taker falls to 0.01% only at $500M+ 30-day volume (do not assume this). 5% discount if fees are paid in BNB (do not assume this unless specified). Not One-Click Buy/Sell. NY/NC BitGo accounts may differ. Fees subject to change.
- Slippage: do not invent a figure. Prefer a measured Binance.US bid-ask / walk-the-book slippage at the test's size. If that cannot be measured, show a fee-only case (0.02% round trip for maker entry + taker exit) and a sensitivity band (e.g. +0.05% and +0.10%), and label 0.10% as an unsourced assumption.
- Also report a Kraken Pro Tier 3 bookend (0.22% maker + 0.38% taker; kraken.com/pro/fees) for comparison, not as the primary venue.

Split and inference (both specs):
- Chronological train / holdout, last 30% untouched until the final run.
- Pre-register with an immutable hashed copy of the spec **before** running. Do not rewrite the hashed file after seeing results.
- Holm-Bonferroni over the pre-registered holdout family. Report raw p-values and 95% confidence intervals beside Holm values. A Holm value of 1.00 is a cap, not a measured p.
- Block bootstrap or clustered standard errors that treat BTC and ETH (and SOL if used) as correlated, and overlapping positions as dependent. Joint calendar-week blocks are acceptable.
- Censor train outcome windows at the train cut (no train path may read holdout bars).
- Long-only is primary.
- Planted-effect / power check on synthetic data, using the same code, before reading real holdout results (Overseer 1, FFT fix 7; also useful for Spec A).

---

## Spec A — Round-number support and resistance on hourly BTC and ETH

Purpose: test the only idea in batch 04 with a measured mechanism (Osler 2000/2003: orders cluster at round numbers). Batch 04 did **not** test this on crypto. Evidence class in FX is moderate; in crypto it is untested.

Instruments and data:
- Hourly (and, if feasible, 15-minute) BTC-USD and ETH-USD. Prefer Binance.US public candles if available without a key; otherwise Coinbase and/or Kraken public OHLC, with the venue named. If using Kraken OHLC, note the 720-candle cap and paginate via trades if a longer history is needed.
- History as long as practical, not less than two years of hourly bars.

Round levels (frozen):
- BTC: every $1,000, plus the coarser set {$5,000, $10,000} as a pre-registered subgroup, not a second family unless listed below.
- ETH: every $100, plus {$500, $1,000} as a subgroup.
- A level is "round" only if it is an exact multiple of those steps (no Fibonacci, no prior swing highs).

Placebo (density-matched):
- For each round step s (e.g. $1,000), draw non-round levels uniformly from the mid-bins, e.g. multiples of s/2 that are not multiples of s, or from {s×(k+0.3), s×(k+0.7)} so that the spacing matches the round grid. The placebo must have the same number of levels per price region as the round grid (matched density). Do not compare a dense round grid to sparse random levels.

Causal rule:
- A touch is the first hourly bar whose low/high trades through the level, with the level already known (it is a fixed number, so no swing confirmation is needed).
- Bounce: after the touch, price moves 0.5×ATR (14) back from the level before it moves 0.5×ATR through it. Pre-register ATR length and the 0.5 multiple; do not tune them on the holdout.
- Alternative / trade rule (secondary, still long-only): buy a bounce at a round support in an uptrend (close > 50-day average), stop just beyond the level (pre-register the stop gap, e.g. 0.25×ATR, and do **not** park the stop exactly at the round number — that is the hygiene implication of Osler's stop-loss clustering), target 1.5R or the next round level, whichever is closer, provided R:R ≥ 1.5. Time stop: 48 hours.

Primary family (Holm):
1. Hourly BTC+ETH pooled bounce rate at round $1,000 / $100 levels vs density-matched placebo (one-sided).
2. The same, $5,000 / $500 subgroup.
3. Long-only trade-rule mean net return at Binance.US fees + measured or banded slippage, vs the same rule at placebo levels.

Report per-asset numbers as descriptive. Do not add SOL to the primary family after seeing results.

---

## Spec B — D. Winter "phi coherence" (FFT / spectral ratio), with Overseer 1's seven fixes

Purpose: test Winter's specific claim that a price or volume wave becomes predictable when its spectral-peak ratio (or successive swing-amplitude ratio) is near phi (1.618). Batch 04 wrote a sketch only; this is the frozen version. Untested = no trading use.

Window and spectrum:
- Rolling window of 128 daily bars (frozen). Also report a non-overlapping 128-bar robustness run, because overlapping windows make flags autocorrelated (O1 fix 3). Primary inference on the non-overlapping flags, or on overlapping flags with a block bootstrap that respects the 128-bar dependence.
- Apply a pre-registered taper (Hann) to each window. Detrend log price (linear detrend of log close) as the **primary** series Winter's price-wave claim would use. Volume (log volume, same taper) is a pre-registered secondary series, not a data-mined substitute (O1 fix 2).
- Peak definition, frozen (O1 fix 2): on the periodogram, a peak is a local maximum with prominence of at least 2× the median periodogram value in that window. Take the two highest-frequency peaks that pass this rule (exclude the zero-frequency bin). If fewer than two peaks exist, the window is unflagged.

Phi flag (O1 fix 1 — discrete ratios):
- A 128-bar FFT has integer frequency bins. Achievable ratios are a coarse discrete set (e.g. 5:8 = 1.6, 8:13 ≈ 1.625, 13:21 ≈ 1.619, 21:34 ≈ 1.619). The window is flagged if the ratio of the two peak frequencies is within 3% of 1.618 **and** that ratio is one of the discrete bin ratios that can actually occur.
- **Placebo must be hit-rate matched on the same discrete set**, not a continuous 1.3–2.0 draw. Procedure: list every discrete ratio of two peak-eligible bins in (1.3, 2.0) excluding those within 3% of 1.618; the placebo flags when the observed peak ratio is within 3% of a pre-registered alternative (e.g. 1.5 = 2:3, or the median of the non-phi discrete set). The placebo target is chosen before the run and must have a comparable opportunity rate (check on train only that phi-adjacent bin pairs and the placebo bin pairs occur at similar frequencies; if they do not, switch the placebo to a stratified sample of non-phi discrete ratios with the same count of opportunities, using train only).

Amplitude-ratio branch, separate (O1 fix 5):
- Successive zigzag-leg amplitude ratio (leg i+1 / leg i) near 1.618 is **not** the same test as T2 retracement depth. Pre-register a zigzag X (use the batch-04 canonical 20% daily). Flag when |ratio / 1.618 − 1| ≤ 0.03. Placebo: density-matched neighbour targets (e.g. 1.4 and 1.9), same window, same one-sided comparison as v2 T3. Do not treat a T2-style 0.618 retracement as evidence for this branch.

Outcome metric, frozen before the run (O1 fix 4):
- Primary: sign accuracy of the next 10 daily returns, in flagged windows, versus a no-change / historical-base-rate benchmark, and versus the same accuracy in placebo-flagged windows.
- Secondary: MSE of a fixed AR(1) forecast of the next 10-day return, flagged vs placebo vs unflagged.
- Do not add a trading rule to the primary family unless it is written here first: long-only, enter at the next open after a flag, hold 10 days, stop 2×ATR, costs as above. If included, it is one extra Holm member, not a replacement for the forecast metric.

Inference (O1 fixes 3, 6, 7):
- Overlapping flags are dependent. Use non-overlapping windows for the primary count, or a block bootstrap with block length ≥ 128 bars.
- Holdout = last 30% of daily bars. Holm over the primary family: (price-series phi vs discrete placebo, sign accuracy) and (volume-series phi vs discrete placebo, sign accuracy). Amplitude-ratio branch is a third member if run.
- Immutable hashed pre-registration before any real-data run (O1 fix 6). The v1 batch-04 pre-reg timestamp could not be proven from files; do not repeat that.
- Power first (O1 fix 7): plant a spectral component with period ratio 1.618 in synthetic series, confirm the pipeline flags it and that the placebo does not, then read the real holdout.

Out of scope: heart-coherence, "self-aware market", or any other Winter claim that is not operationalised above.
