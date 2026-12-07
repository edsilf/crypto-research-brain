# Data sources (item 13)
- DefiLlama https://api.llama.fi/overview/dexs/solana?excludeTotalDataChartBreakdown=true (1887 daily points from 2021-10-02) and .../ethereum (placebo, 2955 points from 2018-11-02), fetched 23:11 MST. Last point (2026-12-04, in progress) dropped.
- Coinbase SOL-USD daily from 2021-06-17. Coinbase Exchange public candles via ../2026-12-03-b07-_batch/fetch_prices.py (raw CSVs in ../2026-12-03-b07-_batch/data/), fetched 2026-12-03 23:10-23:19 MST; bars at/after 2026-12-04 00:00 UTC dropped. No Binance data.
