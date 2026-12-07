# Amendment 2 to PLAN-2026-12-04-1232-DCA.md: monthly named priors M1 and M2
Written 2026-12-04 12:37 MST (America/Denver), AFTER Amendment 1 (B1, B1u, B2, C0; sha logged) and BEFORE any DCA code ran or any DCA outcome was computed.
chmod 444; sha256 in backtests/PREREG-LOG.md. Does not edit the parent plan or Amendment 1.
Source: The Owner via Lead Brain (agent-relayed; the Owner t123u). Logged by Brain Architect in strategies/recurring-buys-dca.md ("Monthly schedules", 1st of the month, and 1st plus 15th) and parameters.md "Recurring buy schedule" (current value: monthly candidates are the 1st of each month, and the 1st plus the 15th). Clock time is frozen here as 01:00 America/Denver (DST-aware), the same wall-clock as B1, because the logged pages name the dates but not a month-day hour; 01:00 America/Denver is 08:00 UTC in MST and 07:00 UTC in MDT. These candidates come from published popular conventions in the Researcher's note (sha256 fee9d6b8…0865), not from our price or backtest outcomes. Popularity is not evidence.

## Status
M1 and M2 are PRIORS, reported with B1, B1u and B2, separate from the 24 grid picks selected on the first 70% of the five-year window. There is no selection step on M1 or M2. Budget, assets (BTC, ETH, SOL, basket), fill rule (open of the Coinbase 1h bar at the buy instant), costs (MAIN Kraken taker + maker sensitivity), windows, per-year table, lump-sum B&H comparison, 70/30 holdout and permutation control are exactly as in the parent plan and Amendment 1.

## Frozen rules
M1 — monthly, 1 buy on the 1st of each calendar month at 01:00 America/Denver (DST-aware). Anchor: the first 1st-of-month 01:00 America/Denver that is on or after the sample start; then each subsequent 1st at 01:00 America/Denver. If a given 1st 01:00 America/Denver would fall before sample start, skip it and use the next month's 1st. The $1,000 is split evenly across the M1 buys that fall in the window.
M2 — semi-monthly, 2 buys per calendar month: the 1st and the 15th, each at 01:00 America/Denver (DST-aware), half of that month's amount on each buy (the $1,000 is split evenly across all M2 buys that fall in the window, which is the same if every month has both days). Anchor: the first of {1st, 15th} at 01:00 America/Denver that is on or after the sample start; then every later 1st and 15th at 01:00 America/Denver. If the 1st of the first month is before sample start but the 15th is on or after it, take only the 15th in that month and then both days thereafter.

A missing 1h bar skips that buy; its cash slice stays undeployed (earns 0).

## Holm family (replaces Amendment 1's 12-test family)
Holm-Bonferroni family for the named priors: the holdout (block B, fresh $1,000) permutation tests of {B1, B1u, B2, M1, M2} × {BTC, ETH, SOL, basket} = 20 tests. A second Holm over the same 20 tests on block A is reported as context. C0 remains a control and is not in this family. One-sided p and the random-day recipe are unchanged from Amendment 1 (N=1,000; statistic = MAIN net $ minus lump-sum B&H net $; add 1 to numerator and denominator). If Holm-adjusted holdout p is not < 0.05, say plainly that the prior does not beat random-day noise on the holdout.

## Outputs
Same dca/ folder; a "Researcher priors (no selection)" section that includes B1, B1u, B2, M1, M2 and the C0 control. Still not a gate pass.
