# Historical crypto options data sources usable by a US resident (the Owner's jurisdiction)

- Date of review: 2026-12-04 (America/Denver)
- Reviewer role: Crypto Researcher (no data pull, no accounts, no sign-in)
- Method: public WebSearch and WebFetch only. No Firecrawl. No downloads.
- Intended use under review: personal, non-commercial backtesting of BTC and ETH options (at least).
- Hard exclusions already in force: Deribit (venue terms bar US residents); global Binance (team ban). A vendor that only redistributes Deribit data is included only if its own licence can be read as granting use to US customers; the Deribit-origin issue is flagged in plain language and is not a legal opinion.
- Evidence class: terms and coverage claims as published on the cited pages on the review date. Prices and date ranges that were not shown on those pages are marked "not published" or "not measured." No numbers were invented.
- Nothing in this note was pulled, purchased, or used.

## Recommendation (one line, then detail)

**Primary recommendation: Databento usage-based historical `GLBX.MDP3` for CME options on Bitcoin and Ether futures (and the listed Micro / Friday contracts).** This is the cleanest path found for actual BTC/ETH options that a US person can use: the underlying venue is a US DCM that serves US residents, the vendor is a US company, historical access is self-serve and usage-based, and the vendor's public licensing FAQ states that Databento users do not need an exchange licence for historical (T+24h) data. Precomputed IV and greeks are not listed as a Databento schema; those would have to be computed by the user from trades, quotes, and definitions.

**Cheaper / free fallback:** use the published $125 new-user historical credits on the same Databento CME dataset to test a limited window (credit amount published; how far those credits go in GB or in calendar days is not published / not measured). If the research question can accept an ETF-options *proxy* rather than options on BTC/ETH futures or spot, ThetaData Options Value at $40 per month (seen 2026-12-04) is the lowest published recurring price for US-listed options, which should include IBIT and ETHA if those names are listed on OPRA, though the pricing page does not name those tickers.

**If the research question specifically needs offshore crypto-option (Deribit-style) IV and greeks:** Tardis.dev is the only vendor whose own current terms clearly licence "research, educational or personal" use, including trading and research, and whose fetched Terms of Service contain no United States geographic bar. That data is still Deribit-, OKX-, Bybit-, and (in the Options plan) Binance-origin. Do not pull it until Lead Brain / Overseer review of the origin issue. If it were ever used, global-Binance-origin files would have to be excluded under the existing Binance ban. Official dollar prices were not published on the Tardis pages fetched.

No data should be pulled from any of these sources until that review, and none was pulled in this review.

## Ranked shortlist

### 1. Databento — CME Globex MDP 3.0 (`GLBX.MDP3`) historical options on BTC/ETH futures — recommended

- **Price (seen 2026-12-04):** usage-based historical access, billed per uncompressed binary GB, with CSV/JSON at no extra charge. The public pricing page does not publish the $/GB rate (not published; an estimate appears only after a catalog/batch request, which was not run). New users receive $125 in historical-data credits that expire after 6 months. Live CME data is a separate licensed product and is not required for historical T+24h use, per the vendor's licensing FAQ.
- **US eligibility and allowed use:** Databento, Inc. is a Utah, USA company. The User Agreement (page heading: "Effective: January 31, 2024") grants "a non-exclusive, non-transferable, non-sublicensable right and license, to access and use, solely for its internal business purposes, the Platform and third-party data." Section 1.5(e) further requires the customer "to limit all use of Third-Party Data by itself and its Authorized Users to internal Customer purposes and not to engage in any Redistribution of Third-Party Data, except and only to the extent that" venue terms or written approval allow it. No US-resident bar was found in that agreement. A 2023-10-02 Databento blog, "Market data licensing FAQ part 1," states: "You do NOT need a license to access historical (T+1) data" and "Databento users don't need a license to access historical data, which we define as 24 hours into the past," with listed exceptions for redistribution, exotic OTC data, and ICE PCAPs. That blog is explanatory, not the binding agreement; the User Agreement still subjects use to CME's third-party terms. Personal, non-commercial backtesting is an internal use. CME's own Exchange Data Policy on Databento (effective April 8, 2025) defines non-professional *live* data and requires a funded futures account and supported trading software for real-time CME; those live-data conditions were not stated as applying to historical T+24h data.
- **Coverage:** asset class "Futures & Options"; "MDP 3.0 is the sole data feed for all instruments traded on CME Globex, including futures, options, spreads and combinations"; available from 2010-06-06 UTC, "Historical data availability could vary between schemas." CME's 29 May 2026 FAQ lists options on Bitcoin futures, Micro Bitcoin futures, Bitcoin Friday futures, Ether futures, and Micro Ether futures (also SOL and XRP). A Databento catalog page exists for CME options on Bitcoin futures (`/catalog/cme/GLBX.MDP3/options/BTC`). The first listing date for each crypto option product was not published on the pages fetched (not published). Schemas include MBO, MBP-1/10, TBBO, trades, BBO, OHLCV (1s/1m/1h/1d), definitions, statistics, and status. IV and greeks are not listed as schemas (not included as a delivered field; not measured here).
- **Underlying venue:** CME Group designated contract market. Serves US persons through registered FCMs (FAQ Q3, 29 May 2026). These are options on USD-settled futures, not options on spot BTC/ETH; label the difference in any later spec.
- **URLs:** https://databento.com/datasets/GLBX.MDP3 ; https://databento.com/catalog/cme/GLBX.MDP3/options/BTC ; https://databento.com/pricing ; https://databento.com/legal/databento-user-agreement ; https://databento.com/blog/introduction-market-data-licensing ; https://databento.com/legal/exchange-data-policy ; https://www.cmegroup.com/articles/faqs/frequently-asked-questions-options-on-cryptocurrency-futures.html

### 2. ThetaData — US equity and ETF options (IBIT / ETHA *proxy*) — cheapest published paid US path

- **Price (seen 2026-12-04 on https://www.thetadata.net/pricing):** Options Value $40 per month (1-minute intervals, 6 years of data); Options Standard $80 per month (tick-level, 10 years, every NBBO quote reported by OPRA). Options Pro is listed but its monthly price was not shown on the fetched page (not published). "All prices are in USD and subject to applicable sales tax." "Instant Access. Cancel Anytime. Individual Use."
- **US eligibility and allowed use:** Theta Data Inc. is a Delaware corporation. Subscriber Agreement, section 1(a): licence "to use the Data solely for Licensee's internal personal use purposes/the permitted use set forth in Exhibit A." Exhibit A.C: "Use of the Data for the benefit of Licensee in the ordinary course of its internal personal use/the purpose of trading on Licensee’s behalf, analysis, and/or research" and OPRA terms: the subscriber "shall receive OPRA Data solely for such person’s own use" and "shall not retransmit or otherwise furnish OPRA Data to any other person (other than, in the case of a Professional Subscriber, such Professional Subscriber’s employees)." No US-resident bar was found. Personal backtesting fits the stated permitted use. URL: https://www.thetadata.net/subscriber-agreement (no last-updated date published on the fetched page).
- **Coverage:** "Symbols included are US Index & Stocks" and "100% market coverage." IBIT and ETHA are not named on the pricing page. If those ETF options are listed on US options exchanges, they would fall under OPRA coverage, but that inclusion was not demonstrated on the page (not measured). Value: 6 years, 1-minute. Standard: 10 years, tick and NBBO. Greeks and IV are not listed as included fields on the pricing page (not published). This is a *proxy* for crypto options: IBIT/ETHA options are options on US-listed spot BTC/ETH ETFs, not options on BTC/ETH futures or on Deribit-style inverse/linear crypto options.
- **Underlying venue:** OPRA (US equity-options SIP). Those venues serve US persons.
- **URLs:** https://www.thetadata.net/pricing ; https://www.thetadata.net/subscriber-agreement

### 3. Databento — OPRA.PILLAR historical US equity-option data (IBIT / ETHA *proxy*)

- **Price (seen 2026-12-04):** same usage-based historical model and $125 credits as above. $/GB not published. Live OPRA licence fees are a separate matter (the live-data guide lists personal OPRA at $1.25 per display or non-display device); historical T+24h is described in the 2023-10-02 blog as not requiring a venue licence, subject to the same caveats as item 1.
- **US eligibility and allowed use:** same Databento User Agreement clauses as item 1, plus OPRA as the third-party provider. Internal use only, no redistribution except as venue terms allow.
- **Coverage:** "Consolidated last sale and national BBO across all US equity options exchanges. Includes single name stock options (e.g. TSLA), options on ETFs (e.g. SPY, QQQ), index options (e.g. VIX)..." Available from 2013-04-01 UTC. IBIT and ETHA are not named (not measured whether history for those roots is complete from first listing). Schemas: CMBP-1, CBBO, TCBBO, trades, OHLCV, statistics, status, definition. IV and greeks are not listed as schemas. Label as ETF-options *proxy*.
- **Underlying venue:** 18 US equity-options venues via OPRA. Serve US persons.
- **URL:** https://databento.com/datasets/OPRA.PILLAR

### 4. CME DataMine (direct) — same CME crypto options as item 1, more licence friction

- **Price:** not published on the public DataMine page fetched (catalog pricing is behind account/order flow).
- **US eligibility and allowed use:** CME is a US DCM. DataMine's public page (https://www.cmegroup.com/datamine.html) states users must "Create an account or login to place an order" and "Complete the required license agreements." A CME cryptocurrency-indices FAQ (not the options-on-futures FAQ) states: "All customers are required to sign a Market Data License Agreement (MDLA). The creation and distribution of derived works require a separate Derived Data License Agreement." That MDLA text was not fetched (not published on the pages opened). Historical data for crypto options is pointed to DataMine in the 29 May 2026 options FAQ, Q21: "Historical data is on DataMine."
- **Coverage:** CME options on BTC, ETH, SOL, and XRP futures (and Micros / Bitcoin Friday), as listed in the 29 May 2026 FAQ. Granularity options listed on DataMine include settlements, market-by-order, and PCAP, among other futures-and-options datasets. Exact crypto-option history start, file schemas, and whether IV/greeks are delivered were not published on the pages fetched.
- **Underlying venue:** CME DCM, serves US persons.
- **URLs:** https://www.cmegroup.com/datamine.html ; https://www.cmegroup.com/articles/faqs/frequently-asked-questions-options-on-cryptocurrency-futures.html ; https://www.cmegroup.com/market-data/browse-data/cryptocurrency-data.html

### 5. Tardis.dev — tick and options-chain history including Deribit / OKX / Bybit — include with a plain Deribit-origin flag; do not pull yet

- **Price (seen 2026-12-04):** official dollar prices were **not published** on the fetched homepage (https://tardis.dev/) or billing FAQ (https://docs.tardis.dev/faq/billing-and-subscriptions). Plans are Options, Perpetuals, Spot, Derivatives, or All Exchanges, in Academic, Solo, Professional, or Business types. History windows published: monthly billing (Solo / Professional / Business) = 4 months; quarterly = 12 months; yearly = 4 years; Business yearly = all available history (earliest 2019-03-30, dates per exchange). Free: "Data for the first day of each month is free for every exchange and data type, as CSV files and through the raw data replay API, without a Data API key." A one-month trial covers days 1–10 of the previous calendar month and 60 GB of transfer. Third-party write-ups of dollar prices were not used.
- **US eligibility and allowed use:** Terms of Service last modification date 2026-10-28, https://docs.tardis.dev/legal/terms-of-service. Defined Permitted Use: "use by Customer Users for the Customer's internal business, research, educational or personal purposes. This includes trading, investment, research and risk management for the Customer's clients." Clause 9.1 grants a "non-exclusive, non-transferable licence for the Permitted Use only." Clause 9.2 prohibits redistributing or reselling the data and using it to provide a data feed, API, or "analytics, charting or backtesting platform" to others. The FAQ "What can I use the data for?" repeats: "For your own internal business, research, educational or personal use, such as backtesting, strategy development, trading and risk management." No United States or residency restriction was found in the fetched Terms. Personal, non-commercial backtesting is expressly in scope of Tardis's own licence.
- **Deribit-origin flag (and related venue flags):** Tardis documents that its Options plan includes "Binance European Options, OKX Options, Deribit, Bybit Options, Kraken Futures, Delta Exchange India, Bullish, and HTX Options (delisted)." The options_chain CSV is "collected from exchanges' real-time WebSocket options data feeds" and includes bid_iv, ask_iv, mark_iv, delta, gamma, vega, theta, and rho (empty when the exchange does not provide them). Deribit itself bars US residents; OKX states that US users are "expressly prohibited from accessing any of those foreign products and services" and that Simple Options are "not available to U.S. Persons"; Bybit lists the United States as an Excluded Jurisdiction; global Binance is already banned by the team. Tardis is redistributing that venue data under Tardis's own licence, which does not itself bar US customers. Whether a US person may use Deribit-origin (or OKX/Bybit/Binance-origin) data obtained from a third-party vendor is a residual legal question and is **not decided here**. Do not pull until reviewed. If later approved, exclude Binance-origin files.
- **Coverage (published start dates):** Deribit since 2019-03-30; OKX Options since 2020-02-01; Bybit Options since 2023-04-05 (https://docs.tardis.dev/faq/general and the billing FAQ). Granularity: tick-level L2, trades, quotes, and tick-level options_chain (IV and greeks as provided by the exchange). That history includes dates from December 2025 onward for a current subscription, subject to the billing-interval windows above.
- **Underlying venues:** Deribit, OKX, Bybit, and others, which generally do not serve US persons for options trading. Kraken Futures and Bullish would need a separate terms check before any use; that check was not completed in this pass.
- **URLs:** https://tardis.dev/ ; https://docs.tardis.dev/legal/terms-of-service ; https://docs.tardis.dev/faq/billing-and-subscriptions ; https://docs.tardis.dev/faq/data ; https://docs.tardis.dev/faq/general ; https://docs.tardis.dev/downloadable-csv-files/data-types

## Excluded or not recommended (one line each)

- **Deribit direct:** already out; venue terms bar US residents. Not re-fetched in this pass.
- **Coinbase Global Derivatives options:** help article states the offering "is currently only available to eligible customers in supported regions outside of the U.S." and that the options are "executed on Deribit infrastructure." URL: https://help.coinbase.com/en/coinbase/derivatives/global-derivatives-options (no last-updated date on the fetched page).
- **Coinbase Derivatives Exchange (US CFTC venue):** public product pages fetched describe futures and perps, not a listed options contract on that US exchange. Not a historical options source as of the pages reviewed.
- **OKX public historical archive (direct):** historical-data terms (published 26 Oct 2023, "Last updated: 26 October 2023") allow "personal use" including "development of your own trading strategy," but those terms "form part of the OKX Terms of Service" and apply to users "who download or access historical data ... from https://www.okx.com/historical-data." OKX U.S. Risk & Compliance Disclosures (last updated June 18, 2026) state: "OKX's centralized exchange services (except for those offered by OKX INC. ('OKX US')) are not available in the United States" and "US users are expressly prohibited from accessing any of those foreign products and services." Options trading: Schedule 1 S10.2 (Simple Options, last updated 22 October 2026) "are not available to U.S. Persons (as defined in Regulation S) or to persons in the United States." Direct use by a jurisdiction resident is excluded.
- **Bybit public historical / API archives (direct):** Service Restricted Countries page quotes platform terms that "Bybit does not offer services or products to Users in a few excluded jurisdictions including the United States." URL: https://www.bybit.com/en/help-center/article/Service-Restricted-Countries (no last-updated date on the fetched page). Excluded.
- **Global Binance options (direct or via a vendor file):** team ban; also typically not available to US persons. If Tardis were later approved, Binance-origin files stay out.
- **CryptoDataDownload Deribit options OHLCV:** the site offers Deribit BTC and ETH options OHLCV by maturity (files last updated 2026-09-30; Plus+ required for the listed zips). Its Terms of Use (last updated 20 Sep 2023) compile data "from the websites of the cryptocurrency exchanges identified herein" and disclaim "WHETHER THE DATA ON ITS WEBSITE IS SUBJECT TO INTELLECTUAL PROPERTY RIGHTS AND USE RESTRICTIONS OF OTHERS." There is no US-resident bar in those terms, but the data is Deribit-origin and CDD itself flags third-party use restrictions. Not recommended; do not pull.
- **optionsDX BTC option chains:** the shop's BTC product is described in third-party and product listings as Deribit BTC chains; the fetched Terms page only states that digital-content sales are final (https://www.optionsdx.com/terms/). Allowed-use and US-eligibility clauses were not published on that page. The FAQ says datasets not in the store can be requested; IBIT/ETHA were not confirmed as stocked products. Insufficient terms and Deribit-origin. Not recommended.
- **Amberdata options:** docs describe historical options OHLCV and note "Block trades are included in the calculation of OHLCV for Deribit" (https://docs.amberdata.io/http/market/options-ohlcv). Terms of Service (last updated December 21, 2020) licence paid subscribers to use data for "Subscriber's own purposes" and bar use "under the laws of the jurisdiction in which you reside" if those laws bar it (https://docs.amberdata.io/legal/terms). Official public price was not published on the pages fetched (not published). Deribit-origin flag applies. Enterprise/self-serve checkout was not opened. Not recommended as a first source.
- **Kaiko:** authorized redistributor list includes CME and Deribit (https://www.kaiko.com/exchange-agreements). Pricing is "custom data plans for our enterprise clients" — contact for a quote; no public price (https://www.kaiko.com/about-kaiko/pricing-and-contracts). The "standard data licensing agreement" was mentioned but its full text was not present in the fetched page. Usable in principle for CME options if a licence is executed, but not a self-serve personal product as published.
- **Laevitas:** Terms (last updated 01 July 2024) section 2.2: "You shall not store, archive, reproduce, distribute, modify, display, perform, publish, license, create derivative works from, offer for sale, or use (except as explicitly authorized in these Terms) ... any Material." Section 9.1: "Nothing herein shall be construed as a representation by the Company that the information and materials contained in or accessed through this Website and/or the API is appropriate or available for use in geographic areas or jurisdictions other than Singapore." URL: https://www.laevitas.ch/TermsOfService/. Those clauses are a poor fit for downloading history for US-resident backtesting. Official price not taken from the pages fetched. Not recommended.
- **Glassnode options metrics:** Terms (updated May 21, 2026) grant "a temporary, strictly personal, revocable, non-transferable limited license" and bar distribution or resale (https://studio.glassnode.com/terms-and-conditions). No US-resident bar was found in the fetched terms. The options API is model-interpolated IV by tenor and delta, not full option chains, and the required exchange parameter includes `deribit`, `binance`, `bybit`, and `okex` (https://docs.glassnode.com/basic-api/endpoints/options). Glassnode also publishes IBIT IV metrics (ETF *proxy*, US hours). Official subscription price was not published on the pages fetched. Useful as a derived-IV series after a terms-and-origin review, not as a chain-level backtest source.
- **OptionMetrics IvyDB ETF / WRDS:** IvyDB ETF is EOD US-listed ETF options from November 1998 onward, with IV and greeks (delta, gamma, vega, theta) and a volatility surface (https://optionmetrics.com/etfs/). IBIT/ETHA would be in scope if listed, as a *proxy*. Access is institutional / academic (WRDS is a common academic route). Public price: not published. Not a self-serve source for a private individual on the pages fetched.
- **Kaggle / Zenodo / Mendeley academic dumps:** no currently maintained, clearly licensed, full BTC/ETH option-chain dataset with documented US-eligible terms was identified in the searches run. Not used.

## How the shortlist should be read

- **Actual BTC/ETH options, cleanest US path:** Databento `GLBX.MDP3` or CME DataMine. These are options on CME futures, European-style, USD-settled, listed on a US DCM (CME FAQ, 29 May 2026). They are not the same contracts as Deribit or OKX options. Any later test design must label the contract type.
- **Proxy only:** ThetaData and Databento OPRA (and OptionMetrics / Glassnode IBIT IV) cover options on spot BTC/ETH ETFs. Label as proxy. They do not substitute for CME futures options or for offshore crypto options without a pre-registered mapping.
- **Offshore crypto options (IV/greeks, BTC/ETH spot-vol):** Tardis is the only vendor in this review whose own licence clearly allows personal backtesting by an individual and does not, on the face of the fetched Terms, bar US residents. The data is still venue-origin from venues that bar US persons. That origin issue is a review item, not an approval.
- **Pass/fail costs stay Kraken-primary.** None of these sources is a cost, verdict, or trade input unless a pre-registered spec says how, with Overseer review, consistent with standing cost rules and Lead Brain decisions items 14–16.

## What was not done

- No accounts, logins, checkouts, API keys, or data downloads.
- No Firecrawl.
- Exact Databento $/GB, Tardis official plan prices, CME DataMine catalog prices, Amberdata official list prices, Kaiko quotes, Glassnode plan prices, and OptionMetrics licence fees: not published on the pages fetched.
- CME and IBIT/ETHA first-listing dates for options: not published on the pages fetched.
- Whether ThetaData and Databento OPRA histories actually contain IBIT and ETHA from first listing: not measured.
- Kraken Futures, Bullish, and other non-flagged Tardis venues: terms not fully checked in this pass.
- This note is not legal advice and does not authorise a pull.

## Source list (pages fetched or quoted)

- https://databento.com/datasets/GLBX.MDP3
- https://databento.com/catalog/cme/GLBX.MDP3/options/BTC
- https://databento.com/datasets/OPRA.PILLAR
- https://databento.com/pricing
- https://databento.com/legal/databento-user-agreement (Effective: January 31, 2024)
- https://databento.com/blog/introduction-market-data-licensing (October 02, 2023)
- https://databento.com/legal/exchange-data-policy (Effective: April 8, 2025)
- https://www.cmegroup.com/articles/faqs/frequently-asked-questions-options-on-cryptocurrency-futures.html (29 May 2026)
- https://www.cmegroup.com/datamine.html
- https://www.cmegroup.com/market-data/browse-data/cryptocurrency-data.html
- https://www.thetadata.net/pricing
- https://www.thetadata.net/subscriber-agreement
- https://tardis.dev/
- https://docs.tardis.dev/legal/terms-of-service (Last modification date: 2026-10-28)
- https://docs.tardis.dev/faq/billing-and-subscriptions
- https://docs.tardis.dev/faq/data
- https://docs.tardis.dev/faq/general
- https://docs.tardis.dev/downloadable-csv-files/data-types
- https://www.okx.com/en-us/help/historicaldata-terms-and-conditions (Last updated: 26 October 2023)
- https://www.okx.com/en-us/help/okx-options-trading-user-agreement (Last updated: 22 October 2026)
- https://www.okx.com/en-us/help/us-risk-and-compliance-disclosures (Last Updated: June 18, 2026)
- https://www.bybit.com/en/help-center/article/Service-Restricted-Countries
- https://help.coinbase.com/en/coinbase/derivatives/global-derivatives-options
- https://www.cryptodatadownload.com/terms-of-use/ (last updated 20 Sep 2023)
- https://www.cryptodatadownload.com/data/deribit/
- https://www.optionsdx.com/terms/
- https://www.optionsdx.com/faq/
- https://docs.amberdata.io/legal/terms (Last Updated December 21, 2020)
- https://docs.amberdata.io/http/market/options-ohlcv
- https://www.kaiko.com/about-kaiko/pricing-and-contracts
- https://www.kaiko.com/exchange-agreements
- https://www.laevitas.ch/TermsOfService/ (Last updated: 01 July 2024)
- https://studio.glassnode.com/terms-and-conditions (Updated: May 21, 2026)
- https://docs.glassnode.com/basic-api/endpoints/options
- https://optionmetrics.com/etfs/
