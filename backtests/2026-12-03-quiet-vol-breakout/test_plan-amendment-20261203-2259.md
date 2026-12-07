# AMENDMENT 4 (2026-12-03 22:59 MST) to test_plan.md: Overseer 1 and Overseer 3 fixes (quiet-vol 4h breakout)
Logged before any results.md / results.json / script edits that apply it, and before the archive move. Does not change the trade rule, the L set, the cost floor, or the 2x hurdle. No new holdout evaluation is run. Sources: `raw/reviews/overseer-1/2026-12-03-backtest-timing-batch-verdict.md` and `raw/reviews/overseer-3/2026-12-03-timing-backtests-review.md`.

## Insufficient sample (unproven)
The money verdict remains REJECT (status rejected-for-money). The correct label for this FAIL is "insufficient sample (unproven)": holdout n is 18 (BTC) and 22 (ETH), both below 100, and BTC holdout net is negative at 70 bps and at 14 bps. ETH holdout gross was positive, so a small positive gross is not excluded; the result is under-powered, not a disproof. Any later retest needs a fresh preregistration, at least 100 trades (pooling assets or timeframes if needed), and forward data only. The 2026 / last-30% holdout is burned for this family.

## Double view of the holdout (real-cost run misfiled)
`debug_placeholder_cost/results_run2.*` is not a placeholder-cost run. It used the measured `cost_model.json` (measured_at 2026-12-03 22:18:27 MST) and has file mtime 2026-12-03 22:27:19 MST. The final `results.json` has mtime 22:28:23 MST and differs from that run mainly in the Holm-over-4 block (which reads the sibling funding results). The rules did not change between the two runs. The holdout was therefore viewed twice (22:27:19 and 22:28:23 MST). That folder will be moved out of the results tree into `backtests/_archive/2026-12-03-not-results/quiet-vol-breakout/real-cost-intermediate-2026-12-03-2227MST/` and relabeled. The copied v0-legacy disclosure remains retracted (Amendment 3); this test never had `results_v0_legacy.*`.

## IS/fit stats in results.json; exports
Development/tuning and fit stats already published in `results.md` will be copied into `results.json`. Cell-level tables and the stored equity curve will be exported to CSV from those existing artifacts. Trade-level series are not exported this turn (would re-view the holdout) and are noted for the next rerun.

## Fees, no paper (common)
Coinbase Advanced Intro 0.50%/0.90% is verified (snapshot sha256 10362695…3b91 and the 22:58 MST `advanced-vip` page); drop "unverified". Binance.US 0%/0.02% and Kraken Pro T1 0.40%/0.80% are verified from the 22:58 MST official-page snapshots. Buy/Convert remains not measured. Do not use any measured all-in below the 70 bps floor. No promotion to paper.
