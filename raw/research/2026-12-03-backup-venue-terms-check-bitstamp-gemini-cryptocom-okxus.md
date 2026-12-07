---
date: 2026-12-03
topic: Terms check before adding keyless top-of-book logging — Bitstamp, Gemini, Crypto.com Exchange, OKX US
author: Backup Crypto Researcher
sources_fetched: 2026-12-03 23:16–23:20 MST (file mtimes); copies + SHA256SUMS in raw/research/sources/{bitstamp,gemini,cryptocom,okx-us}/
questions: (a) Is US-located access allowed? (b) Is automated/systematic collection of public market data forbidden?
---

# Verdicts
| Venue | (a) US access | (b) automated public-data collection | Verdict |
|---|---|---|---|
| Gemini | Allowed (US company; worldwide API license) | Expressly allowed via the keyless market-data API within 120 req/min; may "receive, download, store, and copy" for internal use/analysis | **ADD** |
| Bitstamp (US users → Bitstamp USA Inc) | Allowed (US residents are served by Bitstamp USA; only embargoed or Bitstamp-designated jurisdictions are excluded) | Bans automated means "**not provided by Bitstamp**". The public API is provided by Bitstamp, with documented rate limits. Only *commercial* use needs a Data License Agreement | **ADD** (internal, non-commercial research only) |
| OKX US (OKX INC.) | Allowed in OKX US's approved states (the Owner's jurisdiction note in venue-alternatives says only NY + 4 territories are excluded; not re-verified here) | No clause found in the US ToS or the global ToS forbidding automated collection or restricting market data. Official US docs publish a keyless public WS/REST host | **ADD** (secondary; see the instrument caveat) |
| Crypto.com Exchange | Unclear for the Exchange. The T&C found is Foris DAX Limited's; no US-specific Exchange T&C was located | **Forbidden** without written consent: 13.2(e) | **SKIP — nothing collected** |

# Gemini
- API Agreement (dated October 12, 2025), https://www.gemini.com/legal/api-agreement, fetched 2026-12-03 23:16 MST (`sources/gemini/api-agreement_2026-12-03.html/.txt`):
  - "we hereby grant to you a non-assignable, non-exclusive, worldwide, and royalty-free limited license to use our API. You may not use our API if … (ii) you are a person barred from using our API under the applicable laws of the United States or other countries…"
  - Request Types table: "Gemini Market Data | No [API key required]".
  - "Subject to the terms and conditions set forth in this API Agreement, you are free to use our API within the following limits: … Public API entry points (i.e., symbol list, public market data, current order book, etc.) Up to 120 requests per minute".
- Market Data Agreement (October 12, 2025), https://www.gemini.com/legal/market-data-agreement, fetched 23:16 MST:
  - "Permitted Use means your use of Gemini Market Data solely for: (i) personal and/or internal use; (ii) general informational purposes; or (iii) analysis of prices and markets and financial products relating thereto … you may receive, download, store, and copy Gemini Market Data to further any Permitted Use."
  - Prohibited Use includes creating financial products, benchmarks or indices, and "distribute, redistribute, disseminate … sell, resell, license". We do none of these.
  - The agreement references a "Market Data Fee Schedule". Its link (https://www.gemini.com/fees/market-data-fee-schedule) rendered only the generic fees index, with no market-data fee listed (curl 23:19 MST + WebFetch ~23:20 MST). Noted as a residual check.
- No scraping/robot clause appears in either document. Logging uses the documented WS (one connection, not request-rate based).

# Bitstamp (Bitstamp USA Inc)
- Terms of Use – Bitstamp USA Inc, "Last Updated Date: 23 July 2026", https://www.bitstamp.net/legal/terms-of-use/inc/. Read via Firecrawl at 23:18 MST (curl/WebFetch hit an Imperva bot wall); the text is saved as `sources/bitstamp/terms-of-use-bitstamp-usa-inc_2026-12-03_firecrawl.txt`.
  - Prohibited activity: "use any robot, spider, crawler, scraper, or other automated means or interface **not provided by Bitstamp** to access the Services or to extract data".
  - "4.2 Restricted Locations: You may not use the Services if you are located in, or a citizen or resident of any state, country, territory or other jurisdiction that is embargoed by the United States or where your use of the Services would be illegal … You also may not use the Services if you are located in, or a citizen or resident of, any other jurisdiction where Bitstamp has determined, at its discretion, to prohibit use of the Services."
- API docs, https://www.bitstamp.net/api/, fetched 23:16 MST (`sources/bitstamp/api_2026-12-03.html/.txt`):
  - "As standard, all clients can make 400 requests per second. There is a default limit threshold of 10,000 requests per 10 minutes in place."
  - "Companies seeking to utilize Bitstamp's exchange data for their own commercial purposes are directed to contact [email redacted] to receive and sign a commercial use Data License Agreement."
  - The site footer says "Virtual currency services to US residents are provided by Bitstamp USA, Inc."
- Caveats:
  - the Owner's jurisdiction is not named in Bitstamp USA's license list (venue-alternatives 2.4), and no Bitstamp document prohibits it.
  - Use stays internal and non-commercial. No redistribution or republishing.
  - The UK (Bitstamp Ltd) terms (May 30, 2025) apply to non-US users and were also scraped for the record.

# OKX US (OKX INC.)
- Official API host (US & AU docs), https://app.okx.com/docs-v5/en/, fetched 23:16 MST (`sources/okx-us/docs-v5-us_2026-12-03.html/.txt`): "Production Trading Services … REST: https://us.okx.com Public WebSocket: wss://wsus.okx.com/ws/v5/public". The global docs (https://www.okx.com/docs-v5/en/) say "US & AU users (registered on app.okx.com): Use `us.okx.com` as your API domain."
- WS limits (same docs): "The total number of 'subscribe'/'unsubscribe'/'login' requests per connection is limited to 480 times per hour … The connection will break automatically if the subscription is not established or data has not been pushed for more than 30 seconds." The logger sends `ping` every 20 s.
- U.S. Terms of Service ("Last Updated: 25 October 2026"), https://www.okx.com/en-us/help/terms-of-service-us, fetched 23:19 MST: "Within the U.S., OKX only provides its Services to users in specific states and territories … if you do not meet certain eligibility requirements, you are prohibited from using the Services." The text has no robot/scraper/automated-collection clause and no market-data licensing clause; I searched it for robot, scrap, crawl, automated, data mining and market data.
- Global ToS ("Last Updated: 29 October 2026"), https://www.okx.com/en-us/help/terms-of-service: OKX INC. serves "residents of one of OKX US's approved operating locations within the United States"; no scraping clause found.
- U.S. Risk & Compliance Disclosures (June 18, 2026): Restricted Locations include "parts of the United States of America and its territories".
- **Instrument caveat:**
  - us.okx.com has **no BTC/ETH/SOL-USD** instrument (the WS returned "instId: BTC-USD doesn't exist"; REST code 51001).
  - Its public instrument list (1,255 spot pairs incl. PLN/AUD/BRL/EUR quotes) and volumes look like OKX's shared book, so whether these quotes are the OKX US user book is **unverified**.
  - I log BTC/ETH/SOL vs **USDT and USDC** as a descriptive stablecoin proxy only.

# Crypto.com Exchange — SKIPPED
- Exchange Terms and Conditions, Foris DAX Limited, "Last Update: 22 December 2025", https://static2.crypto.com/exchange/assets/documents/tnc.pdf, fetched 23:16 MST (`sources/cryptocom/exchange-tnc_2026-12-03.pdf/.txt`):
  - 13.2(e): "You will not, without our prior written consent, extract any data, attempt to modify or interfere with the Exchange, the Website, the App, the Exchange Materials and/or its functionalities by using any data mining, robot, spider, crawler, scraper, script, browser extension, offline reader, or other automated means or interface."
  - 13.2(a): Exchange Materials include "our Exchange application programming interface and/or Exchange Market Data". You may not "deal with them … in any way that is not specifically contemplated by the Agreement (including by way of downloading, copying, reproducing…)" without consent.
  - The only US-related wording found is in the sanctions definition. Availability is via an "Available Jurisdiction" list ("stated here"), which was not retrieved, and no US-specific Exchange T&C was located.
- Under 13.2(e) a scripted logger needs written consent → **nothing collected**.

This is a reading of the published terms, not legal advice.
