# Daily pull manifest — 2026-12-04 (America/Denver)

Fetched by `<brain-root>/scripts/daily-pulls/daily_pull.py` (plain script, no bot turn).
Run started (UTC): recorded per source below.
Result: **8/8 sources OK**.

| Source | URL | Fetched at (UTC) | Status | SHA256 | File | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| alternative.me Fear & Greed | https://api.alternative.me/fng/?limit=2&format=json | 2026-12-04T07:05:13.566380+00:00 | OK | `732b28a968ca363aac3d33789e532245194f96279d1596beea325153e0cf8482` | alternative-me-fng.json | 2 daily values |
| DefiLlama total stablecoin supply | https://stablecoins.llama.fi/stablecoincharts/all | 2026-12-04T07:05:15.150091+00:00 | OK | `0a45073b27d4338cfe3ef98a6657bd591461bd96c934bc14360a6e337df29cdc` | defillama-stablecoins.json | 3293 top-level items |
| Coin Metrics community API (QUARANTINED 2026-12-04 under Lead Brain ruling R3) | https://community-api.coinmetrics.io/v4/timeseries/asset-metrics | 2026-12-04T07:05:41.308225+00:00 | OK | `e6d85e53a0d450c43cfb5e39fea35028534685c07ec28adf9f7f83e43e211457` | `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/research/daily/2026-12-04/coinmetrics-btc-eth.json` | btc: 11 daily rows, 31 metrics, eth: 11 daily rows, 31 metrics. File moved (not deleted) 2026-12-04 12:51 MST; not to be used in any cost or verdict. |
| Coinbase Exchange public candles | https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400&start=2026-12-02T07%3A05%3A42Z&end=2026-12-04T07%3A05%3A42Z | 2026-12-04T07:05:48.013179+00:00 | OK | `ded66ce9088c706150ced0833f7843f7816cbc6c7cb5c94ceb01e874f5d0691b` | coinbase-candles.json | 6/6 pair-granularity calls OK |
| Kraken public OHLC daily | https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1440&since=1796108749 | 2026-12-04T07:05:52.376677+00:00 | OK | `6734e22de597175902ed183286f020273605915bd383d89531bb34d2cda68e15` | kraken-ohlc.json | 3/3 pairs OK |
| Binance.US public klines daily | https://api.binance.us/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1796195153877&limit=3 | 2026-12-04T07:06:39.347974+00:00 | OK | `f2338bc2bc17d2dde547099abe4343fdc6eecd75544301d9bf762efdd58dccdb` | binanceus-klines.json | 3/3 symbols OK |
| mempool.space hashrate and difficulty | https://mempool.space/api/v1/mining/hashrate/3d | 2026-12-04T07:06:41.784823+00:00 | OK | `8d7b804e98b64728fdd991f26d84b7083efb4c71dd8cf13a202cb92e40eceaff` | mempool-hashrate-difficulty.json |  |
| Farside BTC ETF flow table | https://farside.co.uk/btc/ | 2026-12-04T07:06:43.927052+00:00 | OK | `814d1d0d52f6eaf00a4d6c63c75fefc8e00d0a2ca7d8fbf8917e1f67b1cd11c7` | farside-btc-etf.json | 291146 bytes HTML, 3 table(s) parsed |

Attribution for Fear & Greed (if present): Crypto Fear & Greed Index data from alternative.me (https://alternative.me/crypto/fear-and-greed-index/)

Note: `coinmetrics-btc-eth.json` was quarantined under Lead Brain ruling R3 on 2026-12-04 (see `<brain-root>/quarantine/2026-12-04-coinmetrics/MANIFEST.md`). The SHA256, timestamps and 8/8 result above are the historical record of this pull and were not changed.
