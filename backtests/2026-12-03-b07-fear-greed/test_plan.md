# B07 item 4: Fear & Greed extreme-fear entries (pre-registration)
Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md (hash logged in PREREG-LOG.md). Written 2026-12-03 ~23:15 MST before any data fetch or code for this test. Immutable; amendments only.
- Data: alternative.me https://api.alternative.me/fng/?limit=0&format=json (attribution: alternative.me Crypto Fear & Greed Index). Prices: Coinbase daily BTC-USD, ETH-USD, SOL-USD.
- Event: first day D with F_D <= 24 after >= 7 consecutive days with F > 24 (days D-7..D-1). Enter at open D+1, exit at open D+1+H.
- H in {7, 30, 90} x assets {BTC, ETH, SOL} = 9 variants. Primary = highest fit gross t. Overlap: a new event while a position of the same variant is open is skipped (non-overlapping). Also reported: pooled BTC/ETH/SOL row for the primary H with SE clustered by event date.
- Baselines: buy-and-hold; random-entry 10,000 draws same count and H; Holm over 9.
