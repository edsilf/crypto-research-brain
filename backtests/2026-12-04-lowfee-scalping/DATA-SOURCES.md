# DATA-SOURCES (lowfee-scalping)

All free, public, read-only, no keys. No Binance, no Firecrawl, no paid data. Retrieved 2026-12-04 (America/Denver); frozen cutoff 2026-12-04T23:00:00Z.

| what | source | access | where saved |
|---|---|---|---|
| 1-minute OHLCV, BTC-USD, ETH-USD, SOL-USD | Coinbase Exchange public API `GET https://api.exchange.coinbase.com/products/<PAIR>/candles?granularity=60&start=..&end=..` (max 300 rows/request; row = [time, low, high, open, close, volume]) | code/fetch_1m.py, 5-hour UTC-aligned chunks, newest year first (2026, 2025 ... 2017), rate limit 0.25 s between requests globally (measured 4.00 requests/s, 0 HTTP 429 in the first 1,200+ requests), retry/backoff on 429/5xx | data/coinbase/<PAIR>/<PAIR>-1m-<year>.parquet (one per coin per year); raw per-chunk rows in data/partial/*.csv; per-request logs in data/reqlog/*.jsonl; never deleted |
| Spot-check, 1-minute OHLC | Kraken public `GET https://api.kraken.com/0/public/OHLC?pair=<XBTUSD|ETHUSD|SOLUSD>&interval=1` (latest ~720 bars only) | curl, one snapshot per pair | data/kraken/kraken-OHLC-1m-*.json; comparison in DATA-QUALITY.md |
| Perp funding history | Hyperliquid public info API `POST https://api.hyperliquid.xyz/info {"type":"fundingHistory","coin":C,"startTime":..}` (500 rows/request, hourly) | code/fetch_funding.py | data/hl_funding/<COIN>-fundingHistory.parquet, raw pages in data/hl_funding/raw/ |
| Hyperliquid fees | https://hyperliquid.gitbook.io/hyperliquid-docs/trading/fees (Markdown variant `.md`) checked 2026-12-04 16:25 MST (23:25:24Z) | WebFetch + curl | fees/HL-fees-snapshot-2026-12-04.md |
| Kraken spot fees (contrast row) | COST-RULE-2026-12-03 (Kraken Tier 1 0.40% maker / 0.80% taker) | existing team rule | ../COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md |

## PROXY STATEMENT
Coinbase SPOT candles are a proxy for Hyperliquid PERP prices. Perps have their own order book, mark/oracle prices, funding and liquidations; Coinbase spot prints differ (Kraken-vs-Coinbase differences on the same minute are in DATA-QUALITY.md as a scale reference, Hyperliquid-vs-Coinbase differences are not measured). Hyperliquid's terms restrict US users; any positive result is research only.

## Data notes
- Coinbase does not emit a candle for a minute with no trades; those minutes are left missing (NaN) and flagged, never filled. Flat bars (O=H=L=C) and zero-volume bars are flagged, not removed.
- Coin starts: BTC-USD and ETH-USD from 2017-01-01 (the ten-year window start); SOL-USD from its first available bar (listing expected 2021-06-17); actual first bars and row counts per coin-year are in DATA-QUALITY.md and MANIFEST.sha256 holds file hashes. `data/DATA-COMPLETE.json` states whether every coin-year is present with zero failed requests.
- Run on a box shared with the round-2 backtest: `nice -n 19`, pinned to cores 6-7.
