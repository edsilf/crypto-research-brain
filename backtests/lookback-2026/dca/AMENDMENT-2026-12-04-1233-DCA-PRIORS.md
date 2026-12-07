# Amendment 1 to PLAN-2026-12-04-1232-DCA.md: named out-of-sample prior candidates
Written 2026-12-04 12:33 MST (America/Denver), AFTER the parent DCA plan was hashed and BEFORE any DCA code ran or any DCA outcome was computed.
chmod 444; sha256 in backtests/PREREG-LOG.md. Does not edit the parent plan.
Source: The Owner via Lead Brain (agent-relayed). Candidates named by the Researcher in raw/research/2026-12-04-dca-timing-popularity.md (sha256 fee9d6b8a1f8341ad6e20ad75945e93f27b779822d0718aa663802d20e7c0865, verified 2026-12-04 12:31 MST; prefix fee9d6b8 as required). They were chosen without our price or backtest outcomes, from published popularity / named-slot write-ups. Popularity is not evidence.

## Status
These are PRIORS, reported separately from the 24 grid picks that are selected on the first 70% of the five-year window. There is no selection step on B1, B1u, B2 or C0. Each is evaluated on the full five-year window, on block A, on the 30% holdout (fresh $1,000 at the split), on the 2026 slice, on Dec 2025 onward, and in the per-year table, all under the parent plan's budget, assets (BTC, ETH, SOL, basket), fill rule, costs (MAIN taker + maker sensitivity), and Sharpe/DD method.

## Fill bar convention (restated, applies to the grid and to these priors)
Buy at the OPEN of the Coinbase 1h bar whose open time equals the scheduled buy instant. Sell at the CLOSE of the last 1h bar that closes at or before window end. A missing bar skips that buy; its cash slice stays undeployed (earns 0).

## Frozen priors
B1 — 1 buy every 14 days, every other Friday at 01:00 America/Denver (DST-aware: 08:00 UTC in MST, 07:00 UTC in MDT; equals 03:00 America/New_York year-round). Anchor: the first Friday 01:00 America/Denver on or after the sample start; then every 14 days. (Researcher B1 / River 2026 named hour.)
B1u — fixed-UTC twin of B1: 1 buy every 14 days, every other Friday at 08:00 UTC, anchored on the first Friday 08:00 UTC on or after the sample start. In MDT this is 02:00 America/Denver, not 01:00. (Researcher "fixed-UTC twin".)
B2 — 2 buys every 14 days, half the interval amount on each buy: Monday 00:00 UTC plus the Friday 01:00 America/Denver of the same calendar week. Anchor: the first Monday 00:00 UTC on or after the sample start. The Friday buy is the first Friday 01:00 America/Denver after that Monday. The next cycle starts 14 days after the Monday anchor. If that first Friday 01:00 America/Denver would fall before sample start, skip that Friday and keep the Monday anchors on the 14-day grid. (Researcher B2.)
C0 — CONTROL, a fixed arbitrary slot chosen here before any outcome, not a popular recommendation: 1 buy every 14 days, every other Wednesday at 13:00 UTC, anchored on the first Wednesday 13:00 UTC on or after the sample start. C0 is reported next to the random-day/hour permutation distribution (parent plan, N=1,000) as the noise reference. C0 is not in the prior Holm family.

## Tests for the priors (no selection)
For each prior × asset, report MAIN net $, maker-row net, max DD, Sharpe, trade (buy) count, and net minus lump-sum B&H, on each window above. Permutation: 1,000 random-day/hour draws with the same number of buys and the same per-buy notional as that prior in that window (same seed recipe as the parent plan, with the prior name in the seed string). One-sided p = share of random draws with (net − B&H) ≥ the prior's (net − B&H), add 1 to numerator and denominator, on block A and separately on block B. Holm-Bonferroni family: the 12 holdout (block B) tests of {B1, B1u, B2} × {BTC, ETH, SOL, basket}. A second Holm over the 12 block-A tests is reported as context. C0 is shown against the same random-day distribution but is not Holm-adjusted as a discovery. If Holm-adjusted holdout p is not < 0.05, say plainly that the prior does not beat random-day noise on the holdout.

## Outputs
Same dca/ folder, results.md / results.json, a clearly labelled "Researcher priors (no selection)" section, LEDGER mention, update.py refresh. Still not a gate pass.
