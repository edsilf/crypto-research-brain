# Data sources: lookback-2026
- Coinbase Exchange public candles, keyless GET `https://api.exchange.coinbase.com/products/<SYM>-USD/candles` (granularity 3600 and 86400). USD books.
- Archive first: BTC/ETH/SOL hourly and all 23-coin daily series copied from `raw/history/coinbase/` (built 2026-12-04 00:05 MST); later bars and all other hourly series (from 2025-11-15 UTC, warm-up) fetched by `fetch_data.py`. BONK/WIF/TRUMP/PEPE daily fetched from 2023-01-01 UTC (or listing). Log: data/fetch.log, data/fetch_summary.json.
- Stored: data/1h/<SYM>.parquet, data/1d/<SYM>.parquet (ts = bar open, UTC epoch; o,h,l,c,v). Rebuildable by deleting data/ and rerunning fetch_data.py.
- Costs: paper-fleet/data/kraken_touch_spread_2026-12-03.csv (Kraken public Depth snapshots, 2026-12-03 MST) as a proxy for the whole window. No historical Kraken books.
- Paused intervals: ops/INCIDENTS.csv via ops/gap_intervals.py (R1).
- NOT used: global Binance / data.binance.vision, Binance.US, Deribit (terms, see terms/), Coin Metrics (R3 quarantine), Firecrawl, Kraken hourly (Oct-Nov 2026 archive gap).
- S2 daily bars are UTC days (registered rule ranks Sunday 00:00 UTC); its Dec 2025 / 2026 lines therefore split at UTC midnight on 2026-01-01 day-end marks, 7 h off the America/Denver boundary used by S1.
