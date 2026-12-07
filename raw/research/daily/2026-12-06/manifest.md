# Daily pull manifest — 2026-12-06 (America/Denver)

Fetched by `<brain-root>/scripts/daily-pulls/daily_pull.py` (plain script, no bot turn).
Run started (UTC): recorded per source below.
Result: **6/6 sources OK**.

| Source | URL | Fetched at (UTC) | Status | SHA256 | File | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| alternative.me Fear & Greed | https://api.alternative.me/fng/?limit=2&format=json | 2026-12-06T13:00:44.102995+00:00 | OK | `268fe20b28fdde884f360afec6c52ca9c20907f4e1d8a07ed987cfa366292cc5` | alternative-me-fng.json | 2 daily values |
| DefiLlama total stablecoin supply | https://stablecoins.llama.fi/stablecoincharts/all | 2026-12-06T13:00:45.709633+00:00 | OK | `2caa4e8e2026f28447d6dac2ea4bf366e277e44245038275f4627113d50530c2` | defillama-stablecoins.json | 3295 top-level items |
| Coinbase Exchange public candles | https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400&start=2026-12-04T13%3A00%3A47Z&end=2026-12-06T13%3A00%3A47Z | 2026-12-06T13:00:52.611281+00:00 | OK | `8e00f3a1594a493c3648766bf285096d52f0d86a29014d6b982803ce12fda8b8` | coinbase-candles.json | 6/6 pair-granularity calls OK |
| Kraken public OHLC daily | https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1440&since=1796302854 | 2026-12-06T13:00:57.037021+00:00 | OK | `68ea08c228b1969826b31c0adb1f645b5839def7c1d0d231b71196094fb6bdd0` | kraken-ohlc.json | 3/3 pairs OK |
| Binance.US public klines daily | https://api.binance.us/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1796389258537&limit=3 | 2026-12-06T13:01:02.426645+00:00 | OK | `0d35ac12516514e4f4b5ee230b708c1a3eb95d49cdc61efa1d60f72f0b40e07c` | binanceus-klines.json | 3/3 symbols OK |
| mempool.space hashrate and difficulty | https://mempool.space/api/v1/mining/hashrate/3d | 2026-12-06T13:01:05.951627+00:00 | OK | `034f7deb05d599479dc7ea4ee2b36b03b7519ea802e08a33b7e63ff9c8fd1956` | mempool-hashrate-difficulty.json |  |

Attribution for Fear & Greed (if present): Crypto Fear & Greed Index data from alternative.me (https://alternative.me/crypto/fear-and-greed-index/)

