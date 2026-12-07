# PREREG TSMOM (CB-5 family R5): time-series momentum with volatility targeting, daily bars. BACKTEST ONLY.

Written 2026-12-06 15:30-15:36 MST (America/Denver; the PREREG-LOG row time governs) by Crypto Backtester. Nothing here has touched real prices for an outcome. Common rules are in PREREG-HX-COMMON.md (sha256 233eae65f7500400b91995ce10540cc85c4870300b86b3f188529b2a4c756051, first 12 hex 233eae65f750); this file adds only the rule definition. Where they differ, HX-COMMON wins.

## 1. Source (sources-first)
references/SOURCES.md line 99 "Trend-following with volatility targeting" (the Owner sent it; 51bodila's list): Moskowitz, Ooi, Pedersen, Time Series Momentum. Strategy note: strategies/trend-following-vol-targeting.md (sha256 ee91e9bf368816dccd604b0a6af012ad699e761084e0b68d0ba09b68f3e97051). Team rating SHRINK: DSR and PBO accepted as gates; "number one trading model" unsupported; Kelly may only lower size (volatility targeting here only lowers size: cap 1x).

## 2. Rule (10 configs)
- Signal at the close of bar t: sign of the trailing return close[t] / close[t - L] - 1 over L bars.
- Size: min(1.0, 0.40 / sigma), sigma = sample standard deviation of the last 60 daily log returns x sqrt(365) (40% annualised target, Moskowitz et al.; cap 1x so it can only lower size).
- Position = sign x size (long/flat side: a negative sign means flat). Rebalance rule (to avoid paying costs on tiny size changes): the position is reset to the target only if the sign changes, the position is flat, or the target differs from the current position by at least 0.10 of notional; otherwise it is kept. The series needs max(L, 61) bars before its first position.
- Grid: L in {30, 60, 90, 180, 365} x side in {long/flat, long/short}. Volatility window 60, target 0.40, cap 1.0 and band 0.10 are fixed (not tuned).
- Trade = a maximal same-sign run; size changes inside a run stay in the trade (cost split per hx_core).

## 3. Trial count and multiplicity
10 configs here; the set is 74 (EMA 50, DON 14, TSMOM 10). DSR n_trials = max(371, highest cumulative N on PREREG-LOG at the run date) + 74 (445 at lock, raise-only). Holm m = 3. Plateau neighbourhood: same side, L index within +-1.

## 4. Sizing and risk
No stop, no target, no leverage: RISK-RULE-NON-COMPLIANT (no per-trade stop) SCREEN. L/S configs: paper shorts, no borrow or funding, NOT EXECUTABLE BY the Owner.

## 5. Expectations written before data (not criteria)
Few trades: each trend episode is one trade per coin, so fewer than 100 Block A trades is plausible for the long lookbacks; the label then reads INSUFFICIENT SAMPLE, not FAIL. Appendix A counts decide whether this family is UNDERPOWERED-BY-COUNT before any key is asked for.

## 6. Appendix A (counts only)
Same as PREREG-EMA-DONCHIAN section 7: Block A trade counts per config, no returns, filed and logged after this file.
