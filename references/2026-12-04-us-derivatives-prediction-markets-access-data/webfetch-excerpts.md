# WebFetch / WebSearch excerpts used (pages that refused curl or were read via search)
Written 2026-12-05 ~00:10 MST. Text below is quoted from the tool output at read time. These pages were not saved byte-for-byte, so no sha is available.

## Kalshi fee schedule (https://kalshi.com/docs/kalshi-fee-schedule.pdf), WebFetch ~00:01 MST 2026-12-05; "Last updated and effective: July 7, 2026"
- "fees = round up(M x 0.07 x C x P x (1-P))"; "round up = rounds up such that the fee + positionCost is rounded to a centicent"
- Maker: "fees = round up(M x 0.0175 x C x P x (1-P)) ... M = the multiplier for each contract (default is 0 unless otherwise indicated)"
- Taker fees apply only to orders "immediately matched". There is no settlement fee and no membership fee, and ACH is free. Card deposits cost up to 2%.
- Non-standard multipliers (maker, taker): KXBTCY "BTC price range EOY" 0/0; KXETHY "ETH price EOY" 0/0; KXBTCMAX150 "When will bitcoin hit 150k?" 1/1.
- Perpetual futures fees on Kalshi: taker 12.0 bps (tier 0) down to 2.6 bps; maker 5.0 bps (tier 0) down to 0.6 bps (30-day perps + prediction volume tiers).
- Table: 100 contracts at $0.50 → $1.75 fee; 1 contract at $0.50 → $0.02.

## realize.tax "Is Kalshi legal in the Owner's jurisdiction?" (WebFetch ~00:00 MST; page "Last checked Dec 3, 2026 ... Updated Nov 12") (CLAIM, third party citing filings)
- "As of December 3, 2026, we found no court order stopping Kalshi in the Owner's jurisdiction, and the state's officials have agreed in federal court not to enforce its gambling laws against Kalshi until a Ninth Circuit rehearing bid ends."
- Timeline: GCD C&D Mar 26, 2025 and Apr 6, 2026. Kalshi sued Apr 12, 2026 (D. Mont. 6:26-cv-00028). PI denied Aug 27, 2026. Ninth Circuit (KalshiEX v. Assad) ruled "for the states, Aug 28, 2026". Joint stipulation of dismissal Sep 17, 2026: state defendants agreed not to pursue a C&D while the pause lasts. Order of dismissal Sep 21, 2026.

## kirha.com Kalshi API guide (WebFetch ~00:02 MST) (CLAIM)
- "The Data Terms of Service, linked from kalshi.com's footer, cover the data on the website: personal, non-commercial use, no scraping, and no use of the data in machine learning or AI."

## WebSearch excerpts (2026-12-04 ~23:56-00:00 MST), quoted as claims unless the URL is the venue's own
- Coinbase blog "Perpetual futures have arrived in the U.S." (Jul 21, 2025, official): "up to 10x leverage"; "fees as low as 0.02%* per contract ... *Trading fees are inclusive of exchange, clearing, and NFA fees. A minimum of \$0.15 is charged per contract".
- Coinbase Help "US perpetual futures - Overview" (official; curl 403): derivatives balances held with Coinbase Financial Markets (CFTC FCM, NFA member); "Contracts expire after five years"; "The current contracts will expire on December 20, 2030"; 24/7 except Friday 5-6 PM ET.
- Coinbase Help "US Perpetual-Style Futures Contract Specifications" (official; curl 403): nano BTC perp 0.01 BTC, tick \$5 = \$0.05; nano ETH perp 0.10 ETH; nano SOL perp 5 SOL; nano XRP perp 500 XRP.
- Kraken Learn "Kraken Derivatives US" (June 18, 2026, official): CME micro MBT 0.1 BTC, MET 0.1 ETH via Kraken Derivatives US.
- Robinhood newsroom (Sep 29, 2026, official): perps "in the coming months ... BTC, ETH, SOL, XRP, DOGE, ADA, LINK, or HYPE ... up to 10x leverage on BTC and ETH perpetuals (3x leverage on everything else). Offered by Robinhood Derivatives through Bitstamp, through the end of the year we'll charge just one basis point per trade (0.01%)".
- Robinhood Support "About perpetual futures" (official, saved as pages/rh-perps): BTC perp minimum order \$10 notional, max leverage 10x, P&L settled every 15 minutes.
- Totalis (Dec 3, 2026, CLAIM): Robinhood event contracts are routed to "KalshiEX LLC, ForecastEX, LLC, Rothera Exchange and Clearing LLC, or Crypto.com Derivatives North America". Commission = k × p × (1−p) × c, with k 10% (5% with Gold), capped at \$0.01 per contract. Kalshi exchange fee via Robinhood is \$0.01 per contract per side. Sports are limited in MD, MI, NV, OH, LA and UT; the Owner's jurisdiction is not on that list.
- Action Network (Dec 3, 2026, CLAIM): Polymarket US available in 41 states + DC; "AZ, IL, MD, MA, MI, jurisdiction, NV, OH and WA are off-limits". CONFLICTS with polymarket.us/trust (official: only Nevada), safebet.ai (Sep 30, 2026: only Nevada), priceofyes (the Owner's jurisdiction available) and predictionmarketspicks (Oct 23, 2026: Polymarket US told them in writing every state except Nevada).
- cryptoslate (CLAIM): Coinbase prediction markets (via Kalshi) are available in 49 states + DC. Not in Nevada, and no sports markets in Michigan.
- DegenHedge (Oct 6, 2026, CLAIM): Kalshi KXBTC15M settles on a 60-s BRTI average, and an exact tie resolves Up. Polymarket international BTC 5-min markets settle on a 60-second Chainlink average (since Aug 14, 2026).
- Polymarket international "Bitcoin above ___ on <date>" rules (polymarket.com event page via search, CLAIM-level copy): "Binance 1 minute candle for BTC/USDT 12:00 in the ET timezone (noon) ... final 'Close' price higher than the price specified".
- CME Group crypto futures page (curl 403; search excerpt): Micro Bitcoin futures "NOTIONAL EST. \$5,380 / MARGIN EST \$1,194" (CME site estimate at crawl time, date unknown).
- Crypto.com Help "Perpetuals Launch Offers FAQ" (official, search excerpt): "Zero trading fees on all available perpetual contracts from October 27 to December 3, 2026".
- bitnxt (CLAIM): CDNA crypto/FX/commodity/index event contracts \$0.02 per contract maker and taker.
- Gemini blog Dec 10, 2025 (official): Gemini Titan LLC got a CFTC DCM licence for prediction markets. May 1, 2026: Gemini Olympus LLC got a DCO licence.
- perpfinder (Sep 2026, CLAIM): "OKX restricts US jurisdictions and all US territories, and the separate OKX US company offers only buying and selling coins, no perpetuals."
