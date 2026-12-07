# PREREG EMA-DONCHIAN (CB-5 families R1 and R2): EMA fast/slow cross and Donchian breakout, daily bars. BACKTEST ONLY.

Written 2026-12-06 15:28-15:35 MST (America/Denver; the PREREG-LOG row time governs) by Crypto Backtester. Nothing here has touched real prices for an outcome. Common rules (data, window, split, cost, gates, DSR, Holm, PBO, labels, outputs, keys) are in PREREG-HX-COMMON.md, sha256 233eae65f7500400b91995ce10540cc85c4870300b86b3f188529b2a4c756051 (first 12 hex 233eae65f750); this file adds only the rule definitions. Where this file and HX-COMMON differ, HX-COMMON wins.

## 1. Source (sources-first)
references/SOURCES.md line 92 section "Validation gates and risk limits" (the Owner, via x_insider4's article): the EMA 20/50 crossover is the article's worked example; the Donchian breakout is the rule in the neurotrader888 walk-through (the video's own Donchian walk-forward demo reported p = 22% per Overseer 3, 2026-12-03). Idea note: references/2026-12-03-ref-x_insider4-four-validation-gates.md, "Testable version", rules R1 and R2.

## 2. Family EMA (50 configs)
- Signal at the close of bar t: EMA(fast) of closes versus EMA(slow) of closes (EMA alpha = 2/(span+1), seeded at the first close, series restarts at its own first bar). Long when EMA(fast) > EMA(slow); when EMA(fast) < EMA(slow): short (L/S side) or flat (long/flat side); flat on equality and during the first `slow` closes.
- Grid: fast in {10, 15, 20, 25, 30} x slow in {40, 50, 60, 80, 100} x side in {long/flat, long/short}. EMA 20/50 (fast 20, slow 50) is the article's example; it is one grid cell, reported as its own row on both sides, never picked specially.

## 3. Family DON (14 configs)
- Close-based Donchian stop-and-reverse. Long when close[t] > max(close[t-n .. t-1]); when close[t] < min(close[t-n .. t-1]): short (L/S) or flat (long/flat); otherwise keep the prior state. Needs n prior closes. Highs and lows are not used (not registered).
- Grid: n in {12, 20, 30, 40, 55, 80, 120} x side in {long/flat, long/short}.

## 4. Trial count and multiplicity
EMA 50 + DON 14 = 64 configs of this file; with TSMOM (10, PREREG-TSMOM.md) the set is 74. DSR n_trials = max(371, highest cumulative N on PREREG-LOG at the run date) + 74 (445 at lock, raise-only). Holm m = 3 (EMA, DON, TSMOM families; pooled Gate P2 p-values). Plateau neighbourhood: EMA = same side, fast and slow grid index within +-1; DON = same side, n index within +-1.

## 5. Sizing and risk
1x notional per coin sleeve, no stop, no target, no leverage, no pyramiding: RISK-RULE-NON-COMPLIANT (no per-trade stop) SCREEN. L/S configs: paper shorts, no borrow or funding modelled, NOT EXECUTABLE BY the Owner.

## 6. Expectations written before data (not criteria)
EMA flips and Donchian reversals at 1.60%+ round trip: cost may dominate on the hit-and-run side of the grid (EMA 10/40 flips most); the plateau pick tends toward slower cells. Stated, not hidden.

## 7. Appendix A (counts only)
After this file is logged, Block A trade counts per config (no price outcome, no return) are filed as APPENDIX-A-counts.json and logged, to flag UNDERPOWERED-BY-COUNT families before any key is asked for. Block B is not counted.
