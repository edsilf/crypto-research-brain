# AMENDMENT 4 (2026-12-03 22:59 MST) to test_plan.md: Overseer 1 and Overseer 3 fixes (funding extremes)
Logged before any results.md / results.json / script edits that apply it. Does not change the locked event rule, the cost floor, the 2x hurdle, or any already-computed return. No new holdout evaluation is run. Sources: `raw/reviews/overseer-1/2026-12-03-backtest-timing-batch-verdict.md` and `raw/reviews/overseer-3/2026-12-03-timing-backtests-review.md`.

## Kraken 2026 sample: fit n=0
Kraken Futures funding history is about 365 days. After the locked 180-day lookback there are no fit-period (through 2025-12-31) signals: fit n=0. The 2026 trades are the only post-warmup sample, not a holdout in the train/test sense. Results will be labelled that way. The numbers already reported are not recomputed.

## Info-only; retest window
This test remains research / info-only (the Owner has no perps; no paper trading without a new Overseer review). Any later retest uses post-2026-08 data only, with the 70 bps floor and the 2x hurdle, and a holdout that has not already been viewed. The 2026 window, including 2026-09+, has been seen.

## Fees, archive, exports, no paper (common)
Coinbase Advanced Intro 0.50%/0.90% is verified (snapshot sha256 10362695…3b91 and `2026-12-03-2258MST-coinbase-advanced-vip.html` sha256 c9fb1a5857125e7646a84554fa81e337217ef9a85bd7c5e66aad448e8d95f7f2); drop "unverified". Binance.US 0%/0.02% and Kraken Pro T1 0.40%/0.80% are verified from the 22:58 MST official-page snapshots (see `references/snapshots/2026-12-03-2258MST-fee-verification-note.md`). Buy/Convert remains not measured. Do not use any measured all-in below the 70 bps floor. Intermediate/placeholder outputs move to `backtests/_archive/2026-12-03-not-results/`. Cell-level tables and stored equity curves will be exported to CSV from existing artifacts; trade-level series are not exported this turn (would re-view the holdout) and are noted for the next rerun. No promotion to paper.
