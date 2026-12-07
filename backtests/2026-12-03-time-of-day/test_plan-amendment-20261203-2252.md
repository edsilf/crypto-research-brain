# AMENDMENT 3 (2026-12-03 22:52 MST) to test_plan.md: Overseer 2 review fixes (time-of-day)
Logged before the results.md / results.json edits that apply it. Does not change the trade rule, the cost rule, the cell list, or the 2026 holdout definition. Source: `raw/reviews/overseer-2/2026-12-03-timing-backtests-review.md`. Overseer 2 confirmed the reported numbers and REJECT as an entry.

## Primary-cell rule under a flat cost floor
Amendment 1 named the primary candidate as the family-A cell with the highest fit net t on the BUS row. Under a flat cost floor that is large relative to the gross edge (the 70 bps pass/fail floor of Amendment 2), that rule reduces to picking the least-negative net t among cells that all fail, and the ranking can flip when the floor binds.

What happened: at the placeholder cost used in the discarded development run (~4.3 bps, `debug_placeholder_cost/`), the rule selected `A_utc21` (fit gross +5.15 bps, fit gross t +3.63, which was also the highest fit gross t). After the 70 bps floor was applied, the same net-t rule selected `A_utc14` (fit gross −1.12 bps; less negative net t only because its volatility is higher, so the flat 70 bps subtracts fewer t-units). The switch is a cost-floor ranking artifact. It does not change the verdict: 0 of 48 family-A+C cells pass at 70 bps or at the 14 bps sensitivity.

This amendment replaces the net-t primary rule:
- All 56 pre-declared cells are reported with equal status; none is a selected "winner."
- If a single family-A cell is needed for a gate table, DSR/PBO series or equity curve, use the cell with the highest **fit gross t** (cost-independent). That cell is `A_utc21` for both BTC-USD and ETH-USD. It is an illustration, not a promoted rule.
- The pre-declared Vojtko 21–23 UTC rule (family B) is always reported beside it.
- `A_utc14` is reported as the cell the retired net-t rule produced under the floor, so the switch is explicit.

## S_BA14 in the headline
Binance.US Advanced 14 bps RT sensitivity net mean and t are stated in the headline rows (and in `results.json` `cost_sensitivity`) so the FAIL is visible at the adopted Advanced default, not only at the 70 bps floor. S_BA14 remains sensitivity only and never decides pass/fail.

## Retest holdout
Any later retest that could produce a PASS must use a holdout that has not already been viewed. The 2026 window has been seen in legacy v0 and in the placeholder-cost v1 run (and in the reported Amendment-2 run). A retest on 2026 is not a clean out-of-sample test.

## Status
Entry verdict: REJECT. `results.json` `status` is `rejected-for-money`. The Overseer-2 review is recorded; the FAIL against the bar stands.
