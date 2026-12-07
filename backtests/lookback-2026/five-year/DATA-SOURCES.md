# Data sources: five-year window (Amendment 2)
- Coinbase Exchange public candles (keyless GET api.exchange.coinbase.com/products/<SYM>-USD/candles), USD books. Archive first (raw/history/coinbase daily for all coins, hourly for BTC/ETH/SOL), then lookback-2026/data (hourly 2025-11-15 onward), then paced fetches (0.2 s per call) for earlier hourly ranges. Log: data/fetch.log. First dates: coin-first-dates.csv.
- Hourly warm-up from 2021-11-15 UTC; daily from 2020-10-01 UTC (fetched-window start, not listing date, for older coins).
- Costs: paper-fleet/data/kraken_touch_spread_2026-12-03.csv (single 2026 snapshot as proxy for all five years); fee rule COST-RULE ...2326 (sha 1660d5a2…650c).
- R1 gaps: ops/gap_intervals.py (none inside the window so far).
- NOT used: global Binance, Binance.US, Deribit, Coin Metrics, Firecrawl, Kraken hourly.
