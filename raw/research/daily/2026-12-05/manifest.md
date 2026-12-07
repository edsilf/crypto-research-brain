# Daily pull manifest — 2026-12-05 (America/Denver)

Fetched by `<brain-root>/scripts/daily-pulls/daily_pull.py` (plain script, no bot turn).
Run started (UTC): recorded per source below.
Result: **6/6 sources OK**.

| Source | URL | Fetched at (UTC) | Status | SHA256 | File | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| alternative.me Fear & Greed | https://api.alternative.me/fng/?limit=2&format=json | 2026-12-05T21:02:48.097127+00:00 | OK | `d8253bb5f7dce6d2fdeed458a4136bb58bb3bc04e8dd7e2d90d4892c3cc060f3` | alternative-me-fng.json | 2 daily values |
| DefiLlama total stablecoin supply | https://stablecoins.llama.fi/stablecoincharts/all | 2026-12-05T21:02:49.668415+00:00 | OK | `08fe46e832b45268f5d46829e31e009e9036198d49501e32b55bf7a8ed3c3c49` | defillama-stablecoins.json | 3294 top-level items |
| Coinbase Exchange public candles | https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400&start=2026-12-03T21%3A02%3A51Z&end=2026-12-05T21%3A02%3A51Z | 2026-12-05T21:02:56.384546+00:00 | OK | `623320df4d0c36d0f808af9206b093e6670322cffa302230165e169a572a59fa` | coinbase-candles.json | 6/6 pair-granularity calls OK |
| Kraken public OHLC daily | https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1440&since=1796245377 | 2026-12-05T21:03:00.761105+00:00 | OK | `9d781a1079e7a4b9bc6ee6d467f6577753d2daf181b99c178c1990d87cc7dae2` | kraken-ohlc.json | 3/3 pairs OK |
| Binance.US public klines daily | https://api.binance.us/api/v3/klines?symbol=BTCUSDT&interval=1d&startTime=1796331782261&limit=3 | 2026-12-05T21:03:06.151059+00:00 | OK | `646d4a8435d6d845b42cc67a42ed302e285d3a0c013eee1f2853a1c624d55700` | binanceus-klines.json | 3/3 symbols OK |
| mempool.space hashrate and difficulty | https://mempool.space/api/v1/mining/hashrate/3d | 2026-12-05T21:03:08.518351+00:00 | OK | `6a59f214d5b759ba6fdd07573a5c3b93faf08d368941613294155231b8d6a602` | mempool-hashrate-difficulty.json |  |

Attribution for Fear & Greed (if present): Crypto Fear & Greed Index data from alternative.me (https://alternative.me/crypto/fear-and-greed-index/)

