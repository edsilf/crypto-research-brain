# Amendment 3 to PLAN-2026-12-04-1232-DCA.md: M1 and M2 are the controls; report differences
Written 2026-12-04 12:39 MST (America/Denver), AFTER Amendments 1 and 2 were hashed and BEFORE any DCA outcome was computed (no results.json or trade/equity outputs existed in dca/ at write time; engine.py exists but had not been run).
chmod 444; sha256 in backtests/PREREG-LOG.md. Does not edit the parent plan or Amendments 1–2.
Source: The Owner via Lead Brain (agent-relayed; the Owner t124u, 12:37 MST). Logged by Brain Architect in strategies/recurring-buys-dca.md section "Controls (the Owner, 2026-12-04 12:37, t124u)" and decisions.md (12:37 MST entry). Clock times, fill rule, budget, assets, costs and windows stay as in the parent plan and Amendments 1–2 (M1/M2 still 01:00 America/Denver, DST-aware).

## Reframe
M1 (monthly, one buy on the 1st at 01:00 America/Denver) and M2 (semi-monthly, buys on the 1st and the 15th at 01:00 America/Denver, half each) are the two CONTROLS. They are not discovery candidates. C0 (every other Wednesday 13:00 UTC) and the 1,000-draw random-day/hour distribution remain noise references, not the primary controls.
Every other schedule is reported as a DIFFERENCE versus M1, versus M2, and versus lump-sum B&H (from the hashed B&H plan), not only as a stand-alone net:
- B1, B1u, B2 (Researcher priors, no selection)
- the 24 grid picks selected on the first 70% of the five-year window (S × K × asset)
- C0 and a summary of the random-day/hour distribution (median and the same difference metrics)
M1 and M2 themselves are still shown as stand-alone nets (so the control levels are visible) and as a difference versus lump-sum B&H only.

## Equal spend; frequency flag
Total spend is $1,000 per asset per window on every schedule (undeployed cash from a skipped bar stays in the book and earns 0). Buy counts differ: M1 is ~12 buys/year, M2 ~24, B1/B1u/C0 ~26, B2 ~52. Any comparison whose buy frequency is not the same as the control is flagged "frequency mixed with timing" (biweekly vs monthly, or 1 buy/14d vs 2 buys/14d, or M1 vs M2). Where possible a frequency-matched comparison is also reported:
- B1, B1u and C0 (one buy every 14 days) vs a random biweekly slot with one buy per 14-day interval (the parent-plan random-day recipe at K=1, N=1,000)
- B2 (two buys every 14 days) vs a random biweekly slot with K=2
- the selected grid pick vs random draws with the same S and K
- M1 vs M2 is a frequency comparison (12 vs 24 buys/year) as well as a calendar comparison; it is reported as control-vs-control with the frequency flag, not as a discovery

## Difference metric and uncertainty (frozen before outcomes)
For schedule X vs baseline B, on a given asset and window:
- delta_net_$ = net_usd(X) − net_usd(B)
- delta_pct = 100 × delta_net_$ / 1,000 (equal-spend percent of starting cash)
Uncertainty, stated choice: a paired block-bootstrap 95% CI on delta_net_$. Pairing: the aligned holding-period returns of X and B. Blocks are calendar months (America/Denver month starts). For each of 1,000 resamples, draw months with replacement (seed = sha256(f"boot|{X}|{B}|{asset}|{window}|2026-12-04-dca-amend3") as an integer), reconstruct each book's net by summing that book's month-by-month marked P&L (daily equity change inside the month, including fees booked in that month; the end-of-window sell fee is kept in the last month), and take the difference of the two reconstructed nets. CI = 2.5th and 97.5th percentiles of the 1,000 differences. Also report a one-sided paired permutation p on the same monthly paired differences: under the null, randomly sign each month's (X−B) difference 1,000 times (same seed recipe with prefix "sign"); p = (1 + count of |perm sums| ≥ |observed delta|) / (1 + 1,000). This p is for the difference, not for beating random-day noise.
Frequency-matched random-slot tests keep the Amendment 1 recipe (N=1,000 random-day/hour draws with the same K and interval count; one-sided p = (1 + count of random nets ≥ X's net) / (1 + 1,000), and also the p that (net(X)−net(M1)) exceeds (net(random)−net(M1)), same add-one formula).

## Holm family (replaces Amendment 2's family)
Because M1 and M2 are controls, they are dropped from the discovery family. Holm-Bonferroni for named priors is now the holdout (block B, fresh $1,000) frequency-matched tests of {B1, B1u, B2} × {BTC, ETH, SOL, basket} = 12 tests (B1/B1u vs random K=1 biweekly; B2 vs random K=2 biweekly). A second Holm over the 12 holdout tests of delta_net vs M1 (paired-sign p) is reported as a sensitivity family, and a third vs M2. C0 and the 24 grid picks have their own holdout p-values; the 24 grid picks keep the parent plan's Holm over the 24 random-day holdout tests. If a Holm-adjusted holdout p is not < 0.05, say plainly that the schedule does not beat the stated baseline on the holdout.

## Scope and outputs
Differences are computed per asset (BTC, ETH, SOL), for the basket, for each window (five-year, 2026 slice, Dec 2025 onward), for each calendar year 2022–2026 (fresh $1,000), and on the 70/30 holdout (block A and block B, fresh $1,000). results.md is compact: one delta table per window (rows = B1, B1u, B2, C0, selected grid picks; columns = vs M1, vs M2, vs B&H, with delta $, delta %, 95% CI, p, and a frequency flag) plus a holdout-only table. Stand-alone M1/M2/B&H nets sit in a short control-level table. Still not a gate pass.
