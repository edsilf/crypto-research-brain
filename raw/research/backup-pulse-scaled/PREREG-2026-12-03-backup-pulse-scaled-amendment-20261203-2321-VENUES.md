# AMENDMENT — backup pulse scaled: secondary venues (Bitstamp, Gemini, OKX US top-of-book); Crypto.com not collected
- Written: 2026-12-03 23:21 MST, BEFORE any code for these venues. Requested by Lead Brain (CFO bot) via the Owner, 23:15 MST.
- Parent prereg: PREREG-2026-12-03-backup-pulse-scaled.md, sha256 a960772f504d0ee0f2a5dcbe38a75706b5dc6ff29de0f3bedb70273204272dd2 (unchanged; frozen).
- Prior amendments, unchanged:
  - 2242-COST (beff8a85…)
  - 2243-LOGGER (bac8f956…)
  - 2248-HOLM (2064ea60…)
  - 2310-DEPTH10 (6cf0457c…)
- Terms check: raw/research/2026-12-03-backup-venue-terms-check-bitstamp-gemini-cryptocom-okxus.md. Source copies + SHA256SUMS: raw/research/sources/{bitstamp,gemini,cryptocom,okx-us}/.

## 1. Status of the new venues (binding)
- Data from Bitstamp, Gemini and OKX US is **descriptive/secondary only**.
- These venues are **outside every existing Holm family** (2248-HOLM: one family per venue = {V1, P1, P2}, m = 3, alpha 0.01, for Coinbase/Kraken/Binance.US as already declared). They add no hypotheses, change no m, and carry no confirmatory claim.
- A future dated amendment, frozen before any holdout statistic on that venue, is required to add any of them to a family.
- They do not change the cost rule: 2242-COST still binds, with the 0.70% RT CEX floor.
- Permitted uses: descriptive cross-venue BBO dispersion, crossed-market counts across venues, and quote-staleness context.

## 2. What is collected (public, keyless, no orders)
Same quote schema and sampling as 2243-LOGGER: `ts_utc,exch_ts,venue,pair,bid,ask,bid_sz,ask_sz,chg`, a row on BBO change at most 1 per second per pair, keep-alive every 3 s, chg = 1/0/X (X = crossed or locked). Output goes to raw/quotes/<venue>/YYYY-MM-DD.csv.gz (UTC date). No trades and no depth for these venues.

| venue dir | endpoint (one WS per venue) | channel | pairs |
|---|---|---|---|
| bitstamp | wss://ws.bitstamp.net | order_book_<pair> (top-100 snapshot per push; level 1 kept) | btcusd, ethusd, solusd |
| gemini | wss://api.gemini.com/v2/marketdata | l2 (local book from snapshot + updates; top kept) | BTCUSD, ETHUSD, SOLUSD |
| okxus | wss://wsus.okx.com/ws/v5/public (official US host per app.okx.com/docs-v5) | tickers (bidPx/bidSz/askPx/askSz, ts) | BTC-USDT, ETH-USDT, SOL-USDT, BTC-USDC, ETH-USDC, SOL-USDC |

- OKX US has no BTC/ETH/SOL-USD instrument on us.okx.com (checked 23:20 MST: subscribe error 60018; REST 51001). The USDT/USDC pairs are a stablecoin proxy. It is unverified whether the book is OKX US-specific or OKX's shared book.
- Reconnects use the existing backoff (1→60 s with jitter). OKX gets a text "ping" every 20 s (its docs say 30 s without data closes the connection). Subscribe messages are sent once per connection, well under 480/h. No REST polling.

## 3. Not collected
- **Crypto.com Exchange**: Exchange T&C 13.2(e) forbids extracting data by "robot, spider, crawler, scraper, script … or other automated means or interface" without prior written consent.
- **Deribit**: unchanged (2310-DEPTH10).

## 4. Analysis rules for the new venues
- Rows with chg = X are counted and reported, never used as prices.
- Any table using these venues is labelled "secondary/descriptive (VENUES amendment)".
- No p-values from them enter any Holm adjustment.
