# Batch 01 supporting data (S10 Coinbase check and Binance.US snapshot)

- **Date saved:** 2026-12-03 (America/Denver, MST)
- **Purpose:** make the Researcher's S10 hourly sanity check reproducible, and record a point-in-time Binance.US book for listing/spread notes in the overseer revision.

## Coinbase BTC-USD 1-hour candles (S10)

- File: `coinbase_btc_usd_1h.csv` (675 bars, no gaps)
- Script: `s10_hourly_profile.py` (rerun from this folder)
- Venue: Coinbase BTC-USD spot
- Endpoint / connector: Coinbase Advanced Trade public candles, originally pulled with the Coinbase MCP tool `coinbase_products_candles`, `granularity=ONE_HOUR`, product `BTC-USD`
- Range: 2026-11-06 01:00 UTC through 2026-12-04 03:00 UTC
- Timestamps: Unix seconds, UTC. The window is entirely after the 2026-11-01 US DST change, so 15:00-16:00 ET = 20:00-21:00 UTC throughout.
- Headline multiples (volume / all-hours mean): 14:00 UTC 2.06x, 15:00 UTC 2.31x, 16:00 UTC 1.55x, 20:00 UTC 1.29x; weekend/weekday daily-volume ratio 0.587 (8 weekend vs 19 weekday complete UTC days).
- Thursday outlier: 2026-12-03 UTC daily volume 74,332 vs the other three Thursdays' mean 10,007, during a sell-off from about 59,188 (01:00 UTC high area) to a 12:00 UTC close of 51,295. Day-of-week means from this sample are not a finding.

## Binance.US book snapshot

- `binanceus_bookticker_2026-12-03.json`: full `GET https://api.binance.us/api/v3/ticker/bookTicker` response.
- `binanceus_spreads_snapshot.csv`: selected symbols.
- As-of: 2026-12-04 04:52:23 UTC = 2026-12-03 21:52 MST (America/Denver).
- Listing status also taken from `GET https://api.binance.us/api/v3/exchangeInfo` in the same session.
- Spreads are a single snapshot, not average spreads. SAND and APE books were extremely wide at that moment; do not treat those figures as typical without a longer sample.
