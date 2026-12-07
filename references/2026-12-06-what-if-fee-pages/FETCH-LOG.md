# Fee pages fetched 2026-12-06 for the what-if venue tables (Crypto Backtester)
Fetched with curl (plain public GET, desktop user agent) at 2026-12-06 16:27 MST (America/Denver). Free sources only, no sign-in, no Firecrawl. `.txt` files are tag-stripped copies of the saved `.html`. Checksums in SHA256SUMS.txt.

Read today and used:
- Binance.US https://www.binance.us/fees : "0% maker and 0.02% taker on all other pairs" (Tier 0 pair BNB/USD 0.01% taker); VIP 1 to 8 table rows show 0.0190% taker for other pairs (the 5% BNB discount applies); 0.02% used.
- Kraken Pro https://www.kraken.com/pro/fees : Tier 1 ($0+ spot) Maker 0.40% / Taker 0.80%. Same rate the team's Kraken-primary cost rule uses per fill.
- Gemini ActiveTrader https://www.gemini.com/fees/activetrader-fee-schedule : lowest tier (volume and balance >= $0) Maker 0.600% / Taker 1.200%; 0.400% / 0.800% from $10K 30-day volume.

Not readable today (script-rendered page, 403, or browser check), so the last values the team already holds are used and labelled with their date:
- Coinbase Advanced: https://www.coinbase.com/advanced-fees returned a page shell with no fee table (curl) and 403 (WebFetch); help.coinbase.com 403. Used the saved page references/2026-12-fees-venues-subscriptions-data/2026-12-04-2328MST-coinbase-advanced-vip.html: Intro tier ($0+) Maker 0.50% / Taker 0.90% (saved page read again 2026-12-06).
- Fidelity Crypto https://www.fidelity.com/crypto/fees returned HTTP 400. Used references/2026-12-exchange-catalog.md (2026-12-04): 1% buy and sell [official].
- OKX US https://www.okx.com/en-us/fees : page has no fee figures in the HTML. Used catalog 2026-12-04: Regular tier 0.20% maker / 0.35% taker ("Updates to U.S. Fee Framework 2026", Jan 8, 2026, modified Aug 11, 2026).
- Bitstamp https://www.bitstamp.net/fee-schedule/ : browser check, no content. Used catalog 2026-12-04: 0.30% maker / 0.40% taker, schedule valid from 1 Dec 2026.
- Crypto.com Exchange https://crypto.com/exchange/fees : no fee figures in the page text. Used references/2026-12-05-venue-cost-ranking.md: taker 0.50% (0.40% from $10k a month), maker 0.25%.
- Kraken app / Robinhood / Cash App / Strike are spread-or-markup priced (no per-trade commission, or BTC only) and are not in the fee-only venue ranking.

## Coinbase help fee page (added 2026-12-06 16:33 MST, Technician request via Lead Brain)
`2026-12-06-1627MST-coinbase-help-fees.html` / `.txt`: https://help.coinbase.com/en/coinbase/trading-and-funding/pricing-and-fees/fees returned HTTP 403 with a Cloudflare bot-check ("Just a moment... Enable JavaScript and cookies to continue"), re-tried once at 16:33 MST with the same result (also WebFetch 403 earlier). The saved files are that block page, kept because the M-0075 trail referenced this file name; they hold no fees. Coinbase Advanced fee figures used in the venue tables come from the saved Dec 4 page `references/2026-12-fees-venues-subscriptions-data/2026-12-04-2328MST-coinbase-advanced-vip.html` (Intro tier 0.50% maker / 0.90% taker). The page needs a browser to read.
