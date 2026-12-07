---
date: 2026-12-03
topic: AMENDMENT (live logger specification) to PREREG-2026-12-03-backup-pulse-scaled.md
parent_prereg: raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md
parent_sha256: a960772f504d0ee0f2a5dcbe38a75706b5dc6ff29de0f3bedb70273204272dd2
also_read_with: PREREG-2026-12-03-backup-pulse-scaled-amendment-20261203-2242-COST.md (sha256 beff8a85f119e1e2f144d3188ec4503bbfd8087bdecff5ae48b62527f292f91d)
author: Backup Crypto Researcher
written: 2026-12-03 22:43 MST, before any logger code. Liquidity survey (raw trade-rate counts only, no returns) inspected; no quotes logged.
status: FROZEN at logging time. The parent prereg is not edited.
---

The parent says "logged live" but does not fix the pair list beyond primary+extension, the quote sampling, or the storage. This amendment fixes them.

# 1. Pairs logged
Pair choice is based on the trade rate over the last 1,000 public trades per pair (backup-pulse-logger/liquidity_survey.json, run ~22:35 MST, a quiet US-night hour). The rule for extras is >= 1,000 trades/hour on that venue.
| Venue | Primary (parent §1) | Extension (parent §1, descriptive only) | Extras (descriptive only, NOT in V1/P1/P2 or Holm families) |
|---|---|---|---|
| Coinbase Exchange | BTC-USD, ETH-USD, SOL-USD | BONK-USD, WIF-USD | XRP-USD (6,230/h), LTC-USD (2,150/h), ADA-USD (1,489/h), LINK-USD (1,028/h) |
| Kraken | BTC/USD, ETH/USD, SOL/USD | (none; parent lists none for Kraken) | XRP/USD (1,770/h) |
| Binance.US | BTCUSD, ETHUSD, SOLUSD | BONKUSD (~1/h), WIFUSDT (~0/h) | BTCUSDT, ETHUSDT, SOLUSDT (5,131 / 2,312 / 1,567 per h; USDT books are deeper than the USD ones on Binance.US); USDTUSD (1,594/h, also used to convert USDT quotes to USD) |
- **Primary tests stay as in the parent:** BTC/ETH/SOL vs USD on each venue. The Binance.US USDT pairs are reported as a parallel descriptive/sensitivity view only, converted with the concurrent USDTUSD mid.
- USDT pairs on Coinbase/Kraken were below 1,000/h and are not logged.

# 2. Quote sampling and fields
- Source: Coinbase `level2_batch` (the server serves `level2_50`; best bid/ask taken from the maintained book); Kraken WS v2 `ticker` with `event_trigger: bbo`; Binance.US `<sym>bookTicker` on wss://stream.binance.us:443.
- A row is written when the best bid/ask (price or size) changes, **at most one row per pair per 1.0 s** (the latest state at emission), plus a **keep-alive row every 3 s** when unchanged (`chg=0`). Every logged second-level state is therefore known, and parent/cost-amendment "valid quote within 5 s" checks are possible.
- Fields: ts_utc (receipt, UTC, µs), exch_ts (exchange time where the feed gives one: Kraken ticker; empty for Coinbase level2 and Binance.US bookTicker), venue, pair, bid, ask, bid_sz, ask_sz, chg.
- Rows with bid >= ask or non-positive prices are written with a flag (`chg=X`) and excluded from metrics.
- No depth beyond L1 is stored. Per the parent §4, slippage = 0 and the 0.70% RT binding floor governs.

# 3. Trades
- Every public print is stored (needed for taker events and rush-order chunks): recv_ts, exch_ts, venue, pair, trade_id, price, size, taker_side.
- Coinbase `matches` side is the maker side, so taker = opposite. Kraken v2 `trade` side = taker. Binance.US `trade` m=true → taker sell.

# 4. Storage and continuity
- Files: raw/quotes/<venue>/<YYYY-MM-DD>.csv.gz (quotes) and raw/quotes/<venue>/trades/<YYYY-MM-DD>.csv.gz, by UTC date of receipt, gzip appended every ~10 s.
- A session (parent §1, 13:00–21:00 UTC) qualifies only if < 5% of its minutes lack a quote row for that pair. Logger restarts and disconnects are logged in backup-pulse-logger/logger.log and count against that rule. Logging runs 24/7; only the 13:00–21:00 UTC window is used for sessions.
