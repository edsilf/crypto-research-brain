# Data sources (item 3)
- Coinbase Exchange GET /products (847 products; 497 USD-quoted incl. 98 status 'delisted'), saved ../2026-12-03-b07-_batch/data/coinbase_products.json at 23:10 MST.
- Daily candles for every USD product from 2019-01-01 (where available) in ../2026-12-03-b07-_batch/data/xs/ (fetch log data/fetch_daily_all.log). Coinbase Exchange public candles via ../2026-12-03-b07-_batch/fetch_prices.py (raw CSVs in ../2026-12-03-b07-_batch/data/), fetched 2026-12-03 23:10-23:19 MST; bars at/after 2026-12-04 00:00 UTC dropped. No Binance data.
