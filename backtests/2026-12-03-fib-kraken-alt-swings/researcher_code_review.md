# Review of the Researcher's Coinbase Fib test (`batch-04-phi-test/phi_test.py`)

Reviewed 2026-12-03 against lookahead, fill, and fee errors. This review was written from the source and write-up, before the Kraken follow-up statistics were computed.

## What is clean
- Percentage zigzag confirmation is causal: a pivot is only confirmed on a later bar than the extreme, and levels are used only after confirmation (Deviation 2 is correct).
- Train-only selection of X, a frozen holdout, Holm-Bonferroni on the eight primary holdout tests, and a pre-registered success rule are all in order.
- Test 2 and Test 3 are labeled descriptive / hindsight and are not used as trade rules.
- Wick clipping, when applied, uses only that bar's own OHLC (no lookahead). Same-bar stop-and-target on Test 4 is resolved as a stop (conservative).
- The 0.70% / 1.30% round-trip costs are subtracted after a gross return; the arithmetic of that subtraction is consistent.

## Issues

1. **Holdout leakage into train outcomes and into X selection.** Bounce and trade scans are not censored at the 70% cut. `norm_paths` extends forward from confirmation up to `ci + 1 + MAXSCAN + 3 * leg_duration`, and that window can cross into the holdout for late-train legs. X is chosen by the train Fib-minus-placebo bounce-rate gap, so holdout prices can influence the parameter that is then taken into the holdout. Train-period Test 1 / Test 4 numbers are similarly contaminated near the boundary. Holdout-confirmed legs that only look forward inside the holdout are still clean. The follow-up censors train scans at the cut.

2. **Optimistic gap-through limit fills.** Test 4 always fills at the limit L. If the first touch bar *opens* already through L, a resting limit would fill at the open (a worse price), not at L. Daily bars can gap. This biases gross returns upward. The follow-up fills at the open when the open is through L, and at the open when the open is through the stop or the target.

3. **Fee convention does not match the team's 10 bps + slippage per fill rule.** The researcher charges 0.70% (or 1.30%) once per round trip, built from Kraken Pro retail maker + taker plus *0.10% slippage once*, not per fill. Stops, which are taker and often in fast moves, are not given extra slippage. The follow-up uses 10 bps fee + 10 bps stated slippage on every fill (40 bps round trip).

4. **Wick clipping can cancel real stop fills.** Setting a wick more than 50% beyond the body to the body edge (Deviation 1; 1 BTC and 2 ETH daily bars, 0 hourly) removes traded prices that would have triggered stops. That biases Test 4 P&L upward. It was disclosed. The follow-up does not clip wicks.

5. **No portfolio path, so no total return, max drawdown, or Sharpe.** Test 4 is a bag of possibly overlapping per-trade returns. The 1d holdout has 17 trades, below the 100-trade edge bar. There is no buy-and-hold equity comparison and no walk-forward inside train. The T3 null is not density-matched (disclosed; it biases toward Fib and still did not pass).

6. **Minor items.** The last daily Coinbase bar (2026-12-04) is a partial day and was included. Test 1 ignores same-bar bounce vs fail after the touch (the scan starts the next bar), unlike Test 4's same-bar stop check. Bounce resolution after a touch is not capped at MAXSCAN (touch scan is). None of these is lookahead.

## Bottom line
The Researcher's *holdout* "no Fib edge on Coinbase" conclusion is not overturned by these issues: the large-sample 1h holdout was worse than random levels after costs, and Holm-adjusted p-values were all 1. The issues matter for the size of Test 4 means (optimistic fills, wick clipping, fee convention) and for the integrity of *train* selection (uncensored scans). The Kraken follow-up is designed to close those gaps, not to assume the Coinbase holdout was computed incorrectly in sign.
