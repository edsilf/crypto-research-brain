# B07 item 12: Hash Ribbons recovery buy (pre-registration; descriptive)
Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md (hash logged in PREREG-LOG.md). Written 2026-12-03 ~23:15 MST before any data fetch or code for this test. Immutable; amendments only.
- Data: mempool.space GET /api/v1/mining/hashrate/all (daily avgHashrate). Coinbase daily BTC-USD (from 2015-07). Pre-Coinbase events: not measured.
- MA30, MA60 of daily hashrate. Capitulation = MA30 < MA60. Signal day D = first day MA30 >= MA60 after >= 1 day of capitulation. Enter at open D+2, exit 90 days later at open. Non-overlapping.
- Single rule, no variants. Spec falsifier: mean 90-day return of signals not above random-date 90-day returns at p < 0.05 (10,000 draws). n expected single digits to low tens: G3 will fail on n and is reported as such.
