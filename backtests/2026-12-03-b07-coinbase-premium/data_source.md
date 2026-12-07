# Data sources (item 2)
- Coinbase BTC-USD daily 2015-07-20..2026-12-03. Coinbase Exchange public candles via ../2026-12-03-b07-_batch/fetch_prices.py (raw CSVs in ../2026-12-03-b07-_batch/data/), fetched 2026-12-03 23:10-23:19 MST; bars at/after 2026-12-04 00:00 UTC dropped. No Binance data.
- OKX public BTC-USDT daily UTC candles (GET https://www.okx.com/api/v5/market/history-candles?instId=BTC-USDT&bar=1Dutc, paginated), 3250 rows 2018-01-11..2026-12-04; only confirmed bars (confirm flag 1) used. Fetched 23:11 MST by ../2026-12-03-b07-_batch/fetch_other.py. Binance substitution per plan.
