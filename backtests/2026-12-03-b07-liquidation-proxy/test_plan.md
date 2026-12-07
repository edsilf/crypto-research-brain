# B07 item 11: rebound after liquidation-style hours, price/volume proxy (pre-registration)
Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md (hash logged in PREREG-LOG.md). Written 2026-12-03 ~23:15 MST before any data fetch or code for this test. Immutable; amendments only.
- Data: Coinbase 1h candles BTC-USD, ETH-USD (2018-01-01 onward), SOL-USD (listing onward).
- Trigger at bar t close: r_t = close/prev close - 1 <= 1st percentile of the previous 2160 hourly returns (90 days) AND volume_t >= 3 x median volume of the previous 24 bars. Long at next bar open, exit 24 bars later at open. Non-overlapping per asset (triggers during an open trade skipped). No stop-loss.
- Family: 3 assets; primary = highest fit gross t; pooled row also reported. Random-trigger placebo (random entry hours, same count, same 24h hold).
