# AMENDMENT 3 (2026-12-03 22:52 MST) to test_plan.md: Overseer 2 review fixes (funding extremes)
Logged before the results.md / results.json edits that apply it. Does not change the locked event rule, the cost rule, or the 2026 holdout definition. Source: `raw/reviews/overseer-2/2026-12-03-timing-backtests-review.md`. Overseer 2 confirmed the reported numbers and REJECT as an entry (research only; no paper trading).

## S_BA14 in the headline
Binance.US Advanced 14 bps RT sensitivity net mean and t are stated in the headline rows (Test 3 locked 24h rule, and RohOnChain (a) where a holdout is reported) and in `results.json` `cost_sensitivity`, so the FAIL is visible at the adopted Advanced default, not only at the 70 bps floor. S_BA14 remains sensitivity only and never decides pass/fail.

## Retest holdout
Any later retest that could produce a PASS must use a holdout that has not already been viewed. The 2026 window has been seen in legacy v0 and in the placeholder-cost v1 run (and in the reported Amendment-2 run). A retest on 2026 is not a clean out-of-sample test.

## Status
Entry verdict: REJECT. `results.json` `status` is `rejected-for-money`. The idea remains research-only. The Overseer-2 review is recorded; the FAIL against the bar stands.
