> Correction 2026-12-05 00:23 MST (the Owner's rule via Brain Architect 00:10, approved by Lead Brain 00:18): verdict wording below ("What a the Owner's jurisdiction person can use", "are barred", "Cheapest per-side cost seen") is withdrawn; facts: the official terms, fee pages, the Owner's jurisdiction GCD letter of 2026-04-06, and D. Mont. 6:26-cv-00028 litigation record already cited in this file stand as facts; this file states no prefer/avoid/buy/skip list.

<!-- CORRECTION 2026-12-05 00:16 MST: This file has no prefer/avoid list and no "NOT USABLE" label. Verdict-like headings and phrases ("What a the Owner's jurisdiction person can use", "are barred", "Cheapest per-side cost seen") are withdrawn as desk verdicts; the underlying official terms and fee figures stand as facts. Neighbor-state facts: references/2026-12-05-kalshi-polymarket-us-neighbor-states.md. Wording note: references/2026-12-05-jupiter-wording-correction.md. Body not rewritten. -->

# US/the Owner's jurisdiction legal access to crypto shorts, perps, futures and prediction markets, plus a crypto-price prediction-markets study

Written: 2026-12-05 00:00–00:20 MST (box clock America/Denver). Author: Crypto Researcher (executor). Research only: no accounts, sign-ups, sign-ins, bets or trades. Not legal advice; this is a reading of public venue and regulator text.
Authority: The Owner via Lead Brain, decisions.md 2026-12-04 23:56 MST (t293u): shorting, futures and bets track (SHORT-ALLOWED, FUNDING-CARRY, HEDGE, PREDICTION-MARKETS) plus "which of these venues a the Owner's jurisdiction/US person may legally use". SOURCES.md entries were filed first, under §9 "Shorting, futures and bets" (2026-12-04 ~23:58 MST).
FINDINGS category: "Shorting, futures and bets".
Data folder: [2026-12-04-us-derivatives-prediction-markets-access-data/](2026-12-04-us-derivatives-prediction-markets-access-data/). `pages/` holds raw HTML and PDF plus `.txt` extracts; `fetch-log.txt` gives the time, URL, HTTP code, size and sha256 of every curl fetch; `webfetch-excerpts.md` holds quoted text from pages that refused curl or were read through search; `api/` holds one Kraken public ticker for notional maths.
Terms checks written for this study: [2026-12-04-kalshi-terms-check.md](2026-12-04-kalshi-terms-check.md) (**FAIL**) and [2026-12-04-polymarket-terms-check.md](2026-12-04-polymarket-terms-check.md) (international **FLAG**; Polymarket US public gateway **proposed PASS WITH CONDITIONS, held for Lead Brain**).
Prereg: [backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md](../backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md).
Firecrawl: **0 calls, 0 credits.** WebFetch: 5 calls (Kalshi fee PDF, Kalshi terms page with title only, realize.tax, kirha.com, polymarket.us/terms). Global Binance and Deribit were not used. Polymarket international's own "Bitcoin above" rule cites a Binance candle; that is quoted as a rule, not used as data.

Labels: **OFFICIAL** = the venue's, regulator's or court's own page, read and saved here. **OFFICIAL (excerpt)** = the venue's own page, read through a search excerpt because curl was refused. **CLAIM** = a third-party page. **NOT MEASURED** = not found or not read.

---

## Part (a) — Legal access for a the Owner's jurisdiction / US person

### a.1 Summary table

| Venue (entity) | US? | the Owner's jurisdiction? | Products for a US person | Key fees (per side unless noted) | Leverage / min size | Free public data (terms status) |
|---|---|---|---|---|---|---|
| **Coinbase Financial Markets** (FCM) on **Coinbase Derivatives, LLC** (DCM) | YES (OFFICIAL excerpt: "available to residents of the US") | NOT CONFIRMED (no state list read; help pages refused curl) | Perp-style futures: nano BTC (0.01 BTC), nano ETH (0.10 ETH), nano SOL, nano XRP and many alts. Each is a 5-year contract with funding; the current ones expire 2030-12-20. Dated futures (nano BTC/ETH, BTI, ETI, etc.). Prediction markets via Kalshi (CLAIM: 49 states + DC, not NV). No spot margin shorting (Kraken page says so; Coinbase not checked). | Exchange fee, Non-Professional electronic: **$0.10/contract** for nano BTC/ETH perp and dated (OFFICIAL fee schedule eff. 2026-08-17); BTI/ETI $0.75. All-in "as low as 0.02% ... minimum of $0.15 per contract" incl. exchange, clearing, NFA (OFFICIAL blog Jul 21 2025). At BTC $44,844.10 (Kraken last, 2026-12-05 00:03 MST) one nano BTC perp is $448.44 notional, so $0.10 = 0.022% and $0.15 = 0.033% per side. CFM commission schedule: NOT MEASURED. | Up to 10x intraday on crypto perps (OFFICIAL blog). Min 1 contract = 0.01 BTC. | Spot ticker on Coinbase Exchange passed an earlier check (2026-12-04-whale-kraken-coinbase-ticker-terms-check.md). **Derivatives market-data and funding endpoints: NOT CHECKED.** |
| **Kraken Derivatives US** (NinjaTrader Clearing LLC d/b/a KDUS, FCM, NFA 0309379) | YES ("only available to clients in the United States", OFFICIAL 2026-07-28) | NOT CONFIRMED: "Certain states may have restrictions, eligibility is confirmed at sign-up" (OFFICIAL futures page) | (1) **US spot margin, incl. shorting**, for retail with no ECP status: 25 pairs, up to 20x BTC/USD, 10x ETH/SOL (OFFICIAL 2026-08-11). (2) **US perps** listed on Bitnomial: 16–17 contracts (BTC, ETH, SOL, XRP and more), funding paid daily at 3:00 pm CT. (3) **CME futures**: MBT 0.1 BTC, MET 0.1 ETH, BTC, ETH, SOL, Micro SOL and others. | Perps: all-in **$0.0113/contract** ($0.0003 commission + $0.001 exchange/clearing + $0.01 NFA) (OFFICIAL US Futures Fees, 2026-10-30). **CONFLICT:** kraken.com/features/futures says "A 0.25% fee is applied to the notional value ... to open" and again to close. The Bitnomial perp contract size was not read, so the % cost is NOT MEASURED. Liquidation fee $10 (perps only). CME commission e.g. MES/MNQ $0.39; MBT/MET commission NOT MEASURED. Margin: an opening fee plus a rollover fee every 4 h; rates are "listed in the Kraken fee schedule" and were NOT READ. | Margin 20x/10x/5x/3x/2x tiers. Perp leverage "varies by contract". Margin call at 80% and liquidation at 40% of required margin. | Kraken spot Ticker passed an earlier check. Kraken Futures public API (non-US entity) and KDUS data: **NOT CHECKED**; the FUNDING-CARRY track needs its own check. |
| **Kalshi** (KalshiEX LLC, DCM; Kalshi Klear DCO) | YES (CFTC DCM) | **CONTESTED.** the Owner's jurisdiction GCD C&D of 2026-04-06 (OFFICIAL, court exhibit) calls all Kalshi "event contracts" gambling under MCA §23-5-112(14)(a), not just sports. Per realize.tax (CLAIM, checked Dec 3 2026), the state agreed on Sep 17, 2026 not to enforce while a Ninth Circuit rehearing bid is pending, and no court order stops Kalshi in jurisdiction. Crypto contracts are **not** carved out of the C&D. | Crypto event contracts: above/below, ranges, 15-min up/down, min/max over a period, hit-by-date. Also Kalshi **perpetual futures** (fee schedule eff. 2026-07-07). Product availability: NOT MEASURED. | Taker `ceil(0.07 × C × P × (1−P))`; maker `0.0175×…` only on series with a maker multiplier. No settlement fee, ACH free, card ≤2% (OFFICIAL fee PDF via WebFetch). KXBTCY and KXETHY (year-end ranges) have a 0/0 multiplier, so they are fee-free. Perps: taker 12 bps, maker 5 bps at tier 0. | Fully collateralised event contracts ($0.01–$0.99). | Keyless API exists, but the Developer Agreement limits use to "a members own trading": **FAIL**. |
| **Polymarket international** (polymarket.com, Panama/on-chain) | **NO.** ToS eff. 2026-08-11 (OFFICIAL): trading "NOT PERMITTED BY PERSONS ... WHO RESIDE IN, ARE LOCATED IN ... THE UNITED STATES"; "Polymarket.com is not accessible for US residents" (help, 2026-06-25). VPN use banned. | NO | — (Content Features only) | Crypto taker fee rate 0.01 (BTC 5-min and 15-min up/down: 0.05). Fee = C × rate × p × (1−p). Makers pay nothing (OFFICIAL docs, read 2026-12-04). | — | Gamma/CLOB/Data APIs are keyless, but the ToS bans scraping and monitoring: **FLAG**. |
| **Polymarket US** (QCX LLC DCM; QC Clearing LLC DCO) | YES (OFFICIAL: "legal, federally regulated exchange ... regulated by the CFTC") | **YES per the operator**: "*Trading currently not available in Nevada" (polymarket.us/trust, OFFICIAL). **CONFLICT:** Action Network (CLAIM, Dec 3 2026) lists jurisdiction among 9 excluded states. Others (safebet Sep 30, predictionmarketspicks Oct 23, priceofyes) say only NV. Same jurisdiction gambling-law exposure as Kalshi in principle; no jurisdiction action against Polymarket US was found. | Crypto event contracts on CF Benchmarks BRTI (see Part b). iOS app only; Android "coming soon". | Taker `Θ × C × p × (1−p)`: Θ = 0.11 / 0.10 / 0.09 / 0.0695 by 30-day taker volume (app/web) or a flat 0.0695 via API. API takers get a 70% rebate through 2026-12-31. New accounts pay 0.0695 for days 1–7. Maker rebates only from $10M of maker volume (OFFICIAL fee schedule eff. 2026-11-25). | Fully collateralised. | Public keyless gateway: **proposed PASS WITH CONDITIONS, held**. |
| **Robinhood Derivatives, LLC** (FCM) | YES | NOT CONFIRMED for perps or futures. Event contracts: sports limited in MD, MI, NV, OH, LA, UT; **jurisdiction not listed** (CLAIM, Totalis, Dec 3 2026). | **Perps** (Bitstamp-routed): BTC/ETH up to 10x, others 3x (OFFICIAL newsroom Sep 29 2026 said "coming months"; the support page describes live specs: min order $10 notional, P&L settled every 15 min). Event contracts via Kalshi, ForecastEx, Rothera and CDNA (CLAIM). CME futures via Robinhood: NOT MEASURED. No spot margin shorting (per Kraken page; not verified at Robinhood). | Perps 0.01% per trade "through the end of the year" (OFFICIAL newsroom); after that, NOT MEASURED. Event contracts: commission k × p × (1−p) × c, k 10% (5% with Gold), capped at $0.01/contract, plus Kalshi exchange fee $0.01/contract (CLAIM, citing the Robinhood fee schedule eff. 2026-06-01). | 10x BTC/ETH perps; min $10. | No public keyless API checked: NOT CHECKED. |
| **CME Group** BTC (5 BTC), MBT (0.1 BTC), ETH, MET (0.1 ETH), BFF and options, via any FCM (IBKR, Schwab, Webull, Tastytrade, NinjaTrader, Kraken DUS) | YES (federal futures; broker approval) | YES in principle (no state-level futures bar found). Each broker's state list: NOT CHECKED. | Dated futures and options; short as easily as long. No perps. | IBKR (OFFICIAL, read 2026-12-05): MBT commission **$0.85/contract** (≤1,000/mo) plus CME exchange-fee recovery **$1.15** (MBT), $0.10 (MET), $8.25 (BTC), $6.05 (ETH); BTC commission $5.00. NFA/regulatory fees: NOT MEASURED. MBT at BTC $44,844.10 is $4,484.41 notional, so $2.00 = 0.045% per side before NFA. Webull micro $0.25/contract (OFFICIAL page, generic micros; crypto-specific: NOT MEASURED). Schwab $2.25/contract (generic). Tastytrade micro $0.75 open + clearing (CLAIM, search excerpt). | CME site estimate for MBT: margin ≈ $1,194 vs notional ≈ $5,380 (OFFICIAL excerpt, date unknown). | Free CME data source and its terms: NOT CHECKED. |
| **Bitnomial** (Bitnomial Exchange LLC DCM; Bitnomial Clearing FCM) | YES (US DCM, direct retail via its FCM) | NOT CONFIRMED | Perps, futures, options, leveraged spot, prediction markets (OFFICIAL site). | Exchange+clearing **$0.07 participant / $0.10 non-participant per side** per contract, or $0.0007/$0.0010 per minimum contract (OFFICIAL, page dated 2026-12-01). FCM commission: NOT MEASURED. | NOT MEASURED | API terms: NOT CHECKED. |
| **Crypto.com** (Foris DAX FCM LLC; Crypto.com \| Derivatives North America = CDNA, DCM) | YES ("Prediction Trading is ... available in the United States", OFFICIAL help) | NOT CONFIRMED | **Perps** in the app (BTC, ETH, SOL, HYPE, ZEC, SEI at launch, Oct 27 2026), funding every 8 h (OFFICIAL help). **Event contracts**, incl. a Bitcoin event contract settling on the "U-BTC" Lukka/ICE bid-ask-mid index (OFFICIAL CFTC filing, 2026-04-01). Weekly crypto contracts close 5–6 pm ET daily. | Perps: 0% promo Oct 27 – Dec 3, 2026 (OFFICIAL); standard fees NOT MEASURED. Event contracts: the help example shows an exchange fee of $0.0175–$0.02/contract plus a $0 technology fee (OFFICIAL, general example). Crypto contracts $0.02/contract (CLAIM, bitnxt). | Perp leverage cap: NOT MEASURED. | Crypto.com was dropped in the Dec 4 exchange-catalog terms check; NOT CHECKED for derivatives. |
| **Gemini** (Gemini Titan LLC DCM, licensed 2025-12-10; Gemini Olympus DCO, 2026-05-01) | YES for Gemini Predictions ("Open to U.S. residents 18+", OFFICIAL promo text) | NOT CONFIRMED | Prediction markets (event contracts). Crypto-price contracts: NOT MEASURED. US perps: NOT MEASURED (CNBC Apr 30 2026 reports expansion plans). | NOT MEASURED | — | NOT CHECKED |
| **Binance.US** | Spot only | — | No derivatives or margin found on the venue (CLAIM-level; the Dec 3–4 fee files show spot fees only). | — | — | Spot data allowed as labelled background (item 14). |
| **OKX US** | Spot only (CLAIM, perpfinder Sep 2026); OKX global restricts US (OFFICIAL disclosures page lists restricted services; US-specific derivative wording not quoted) | — | None | — | — | Not used |
| **Webull** | YES (CME futures via Webull Futures) | NOT CHECKED | CME micro BTC/ETH futures | See CME row | — | — |
| **Hyperliquid** | **NO**: ToS §1.6 (last updated June 15 2026, OFFICIAL, see 2026-12-04-hyperliquid-info-api-terms-check.md): "Restricted Persons include ... persons ... who reside in, are located in ... the United States" | NO | — | — | — | Info API PASS WITH CONDITIONS (Lead Brain 21:53 ruling; read-only, never trade) |
| **dYdX** | **NO**: Terms "Last updated March 12, 2026" (OFFICIAL): Restricted Persons include those who "reside in, are located in ... or are operated or controlled from, the United States" | NO | — | — | — | Not used |
| **Drift** | **NO**: Terms "LAST UPDATED: JULY 2026" (OFFICIAL): "NOT OFFERED TO AND MAY NOT BE USED BY PERSONS ... WHO RESIDE IN, ARE CITIZENS OF, ARE LOCATED IN ... THE UNITED STATES" | NO | — | — | — | Not used |

### a.2 What a the Owner's jurisdiction person can use, in plain words
- **Short crypto or hold a perp from the US.** These routes are legal and regulated:
  - Kraken Pro's US spot margin (borrow and sell, up to 20x on BTC);
  - Kraken's US perps (Bitnomial);
  - Coinbase's nano perps (5-year contracts with funding);
  - Robinhood perps;
  - Crypto.com perps;
  - CME futures through any futures broker.

  Each one asks for its own futures or margin approval and says some states may be excluded. **No official page read here confirms the Owner's jurisdiction for any of them**, so jurisdiction eligibility is NOT CONFIRMED for every derivatives venue. Only an eligibility check at sign-up would settle it, and that needs an account, which we may not open.
- **Offshore perps (Hyperliquid, dYdX, Drift, global Binance, Bybit, OKX global) are barred** by their own terms for US persons.
- **Prediction markets.**
  - Polymarket's international site is barred for US persons.
  - Polymarket US, Kalshi, Coinbase (via Kalshi), Robinhood (via Kalshi, CDNA and others), Crypto.com (CDNA) and Gemini Predictions are federally regulated.
  - the Owner's jurisdiction's Gambling Control Division says Kalshi's event contracts, all of them, are illegal gambling under the Owner's jurisdiction law. Enforcement is paused by agreement (claim, citing filings). Federal law vs state law here is unsettled in the Ninth Circuit, which covers the Owner's jurisdiction.
  - The Kalshi and sports-contract state fights do **not** clearly spare crypto contracts in the Owner's jurisdiction, because the C&D's gambling theory covers every event contract.
- **Cheapest per-side cost seen** (perps and futures):
  - Coinbase nano BTC perp exchange fee: about 0.022% at today's price. Coinbase's own all-in minimum of $0.15 works out to about 0.033%.
  - CME MBT at IBKR: about 0.045% before NFA fees.
  - Robinhood perps: 0.01% promo to Dec 31.
  - Kraken's US perps can't be compared: the per-contract fee is clear, but the contract size wasn't read, and another Kraken page says 0.25%.
  - Funding, borrow and rollover costs are NOT MEASURED.

---

## Part (b) — Crypto-price prediction markets

### b.1 Contract types and resolution

| Venue | Families (crypto) | Settlement source and statistic | Edge cases (as written) |
|---|---|---|---|
| **Kalshi** | Above/below, ranges, 15-min up/down (KXBTC15M), min/max over a period (BTCMINMAX), hit-by-date (KXBTCMAX150), year-end ranges (KXBTCY, KXETHY) (OFFICIAL help article + contract terms PDFs) | CF Benchmarks indexes (BRTI for BTC). Most markets: "simple average of the CF Benchmarks index over the 60 seconds before the time named". 15-min: the last-minute average vs the pre-open minute average. Min/max: average over each minute "ignoring the top 20% and the bottom 20% of values" (BTCPRICE.pdf). | BTCMINMAX: "If no data is available on the Expiration Date at the Expiration Time, then the market resolves to No." Revisions after expiration are ignored. 15-min tie resolves Yes/Up (CLAIM, DegenHedge). Maintenance Thu 3–5 AM ET (CLAIM). |
| **Polymarket US** | Up/Down 15-min and 60-min, around the clock. Above/Below and Price Range ladders: hourly, daily (5:00 PM ET), weekly (Fri 5:00 PM ET). One-Touch monthly. Hand-listed year-end ranges (OFFICIAL Crypto FAQ). **Note:** "The automated families are currently listed in the preprod environment and roll out to production as announced in the changelog". Which families are live in production: NOT MEASURED. Action Network (CLAIM) says BTC/ETH/SOL/XRP 5-min, 15-min and hourly up/down are listed. | BRTI only. Average of the 60 BRTI prints in [T−60 s, T), rounded to 2 dp. One-Touch uses a rolling 60-s 20% trimmed mean. Ladder strikes are $100 apart (hourly) and $500 apart (daily, weekly). | Up/Down tie settles Up; Above/Below at the strike settles Yes; ranges are inclusive and tile in 1-cent steps. Missing index data defers settlement ("No market settles on partial data"). Up/Down windows overlapping maintenance are not listed. Trading ends at the settlement instant. Expiration is 30 min after it. |
| **Polymarket international** (US-barred; context only) | BTC 5-min and 15-min up/down; hourly and daily up/down; "Bitcoin above ___ on <date>" weekly ladders | 5-min: 60-s Chainlink BTC/USD average (since Aug 14, 2026) (CLAIM, DegenHedge). "Bitcoin above": "Binance 1 minute candle for BTC/USDT 12:00 in the ET timezone (noon) ... final 'Close' price higher than" the strike (market rules via search, CLAIM-level copy). | A single exchange's single candle decides "above" markets, which is a manipulation and outage risk. |
| **Crypto.com CDNA** | Bitcoin event contracts: at/above/below a value at a date and time; weekly crypto contracts | "U-BTC": Lukka or ICE/Blockstream bid-ask midpoints. Each second, the mid prices of the prior 60 s (≥25 needed) with the top and bottom 20% removed (OFFICIAL CFTC filing 2026-04-01). Source Agency is the Exchange itself. Contract type "Swap". | If no data: "the value most recently available prior to [time]". |
| **Robinhood** | Routes to Kalshi, ForecastEx, Rothera and CDNA contracts (CLAIM); rules follow the listing exchange | Per listing exchange | — |
| **Coinbase** | Kalshi contracts via CFM (CLAIM) | Kalshi rules | — |

### b.2 Fees (taker, 100 contracts, computed from the published formulas; % of position cost)

| Price p | Kalshi 0.07 (round up) | Polymarket US Tier 1 Θ=0.11 | PM US API Θ=0.0695 (before 70% rebate) | PM US API net of 70% rebate (to 2026-12-31) | Robinhood→Kalshi (exchange $0.01 + commission ≤$0.01; CLAIM inputs) | PM international crypto 0.01 (US-barred) |
|---|---|---|---|---|---|---|
| 0.10 | $0.63 (6.30%) | $0.99 (9.90%) | $0.63 (6.30%) | $0.19 | $1.90 (19.0%) | $0.09 (0.90%) |
| 0.30 | $1.47 (4.90%) | $2.31 (7.70%) | $1.46 (4.87%) | $0.44 | $2.00 (6.67%) | $0.21 (0.70%) |
| 0.50 | $1.75 (3.50%) | $2.75 (5.50%) | $1.74 (3.48%) | $0.52 | $2.00 (4.00%) | $0.25 (0.50%) |
| 0.70 | $1.47 (2.10%) | $2.31 (3.30%) | $1.46 (2.09%) | $0.44 | $2.00 (2.86%) | $0.21 (0.30%) |
| 0.90 | $0.63 (0.70%) | $0.99 (1.10%) | $0.63 (0.70%) | $0.19 | $1.90 (2.11%) | $0.09 (0.10%) |

- The fee is charged on entry. Holding to settlement adds no fee on Kalshi ("no settlement fee") or on PM US (automatic settlement). Selling before settlement pays a second taker fee if you cross the spread.
- Kalshi rounds up per order (to a centicent on fee plus position cost). PM US rounds each fee to the nearest cent. On one-contract orders, rounding can take the whole edge.
- CDNA crypto: $0.02/contract (CLAIM), which is 4.0% at p = 0.50.
- **Measured account evidence on fee drag** (from [2026-12-04-linked-articles-audit.md](2026-12-04-linked-articles-audit.md) §3.1, Polymarket international Data API, background):
  - The Dan1ro0 account ("dangerously-skip-permissions") trades BTC 5-minute up/down.
  - At the post date (2026-11-22): gross trade P&L $475,159.29, fees paid −$349,721.55 (73.6% of gross), realized P&L $125,382.31, maker rebate $22,592.50, taker rebate $168,573.98, Polymarket "economic P&L" $317,648.55, volume $15.43M, 1,420,054 trade records.
  - At 2026-12-04: economic P&L $350,627.46, fees −$380,847.05, rebates $205,870.10.
  - In plain words: on a high-turnover 5-minute strategy, fees ate about three-quarters of gross, and rebates supplied most of the net.
  - That account traded under Polymarket's international fee schedule, which is not available to a US person. On PM US the rebates are different (maker rebates only from $10M; taker rebates from $250k; API 70% rebate only through Dec 31).

### b.3 Pricing accuracy vs realized price: is free point-in-time history available?
- **Kalshi:** yes. Keyless candlesticks give 1-min, 1-h and 1-day bars with OHLC for price and bid/ask, plus a historical endpoint. **Terms: FAIL** (Developer Agreement: own trading by members only; no storing data for other purposes). Not pulled.
- **Polymarket international:** yes. Keyless CLOB prices-history and Gamma market metadata. **Terms: FLAG** for a US person (Content Features only; anti-scraping and anti-monitoring clauses). Not pulled.
- **Polymarket US:** yes, by documentation.
  - `GET https://gateway.polymarket.us/v1/price-history` returns timestamped, book-derived display prices: "longPrice ... normally derived from the best ask; shortPrice ... from one minus the best bid". They are not trades.
  - Fixed profiles reach back over a market's whole life at 3-hour or daily points. Custom ranges at about 1-minute fidelity are "intended for short windows of up to 24 hours".
  - Whether settled crypto markets keep minute-level history after expiry: NOT MEASURED.
  - **Terms: proposed PASS WITH CONDITIONS, held for Lead Brain's ruling.** Not pulled.
- **Result: no descriptive calibration was run. n = 0. Brier and calibration: NOT MEASURED.**
- Realized-price side: BRTI itself is a licensed CF Benchmarks product, and no free keyless BRTI history was checked (NOT CHECKED). The prereg uses each venue's own published settlement value as the outcome, and Kraken public OHLC only as a model input.

### b.4 Forward paper prereg (summary; the full text is frozen)
See [prediction-markets-crypto-forward-prereg-20261204.md](../backtests/preregs/prediction-markets-crypto-forward-prereg-20261204.md).
- **Source:** Polymarket US public gateway only, gated on Lead Brain's terms ruling plus a dated amendment that approves a logger. Kalshi is excluded (FAIL); Polymarket international is excluded (FLAG).
- **Snapshots:**
  - BTC Up/Down 60-min windows at T−55m, T−30m and T−10m before settlement;
  - BTC Above/Below daily ladder (5:00 PM ET) at T−6h and T−1h;
  - each snapshot records best bid/ask, sizes, mid, spread, price-to-beat or strike, and the Kraken mid.
- **Outcome:** the venue's settlement value.
- **Metrics:**
  - Brier and log loss of the market mid;
  - a 10-bin reliability table;
  - Brier difference vs a zero-drift lognormal using realized volatility from the last 720 Kraken 1-min closes (12 h);
  - paper net P&L of a frozen "model beats ask plus fee plus 2c" rule, at the Tier 1 fee Θ = 0.11 (sensitivity at 0.0695).
- **Holm** across m = 10 tests.
- **Paper period:** 90 days from the first valid counted snapshot, with no early stop.
- **Min n per cell:**
  - UD60: 300 windows for model-vs-market; 100 entered windows for P&L.
  - ABD daily: 60 events for model-vs-market; 30 events with an entry for P&L.
  - With no Friday daily ladder, ABD reaches about 77 events at most, so it may end INSUFFICIENT.
- **Prereg sha256:** `d07be7c0e5e5e0fd2ac64a7cc116114a7474a373522f682e8a8848950394b24d`, chmod 444.
- **Labels:** "INSUFFICIENT (unproven)" below min n. A PASS needs n at or above the minimum, Holm-adjusted p < 0.05, and a mean of the right sign in both the first 70% and the last 30% of the paper period, chronologically. For the P&L tests, the mean is net of the Tier 1 fee and entries cross the spread. The team's 3.20% round-trip hurdle is a CEX spot rule and is not used. Here costs enter directly, as the venue fee plus the bid/ask actually crossed.

---

## NOT MEASURED (consolidated)
- jurisdiction eligibility for every derivatives venue: Coinbase CFM, Kraken Derivatives US (margin and perps), Robinhood perps and futures, Crypto.com perps, Bitnomial, Webull, IBKR and the other brokers. Each says state limits may apply, and none publishes a state list that was read.
- Kalshi member terms (kalshi.com/regulatory/terms-of-use refused curl; WebFetch returned only a title) and the Kalshi Data ToS (third-party summary only).
- The Polymarket US app terms of service for non-account API readers (not found; polymarket.us/terms is a referral page).
- Which Polymarket US crypto families are live in production (docs say preprod; third parties say listed).
- Kraken: the spot margin opening and rollover rates; the Bitnomial perp contract size, and so the % cost of Kraken US perps; the 0.25% vs $0.0113/contract conflict; MBT/MET commission at Kraken.
- CFM commission, so the all-in Coinbase perp cost beyond the $0.15 minimum claim; Coinbase derivatives state list.
- Robinhood perps fees after 2026-12-31; whether Robinhood perps are live for all eligible accounts (the newsroom said "coming months" on Sep 29; the support page reads as live).
- Crypto.com perps standard fees and leverage cap; Gemini crypto event contracts and any US perps.
- NFA and regulatory fees on CME trades at each broker; broker margin requirements beyond CME's site estimate.
- Funding-rate levels, borrow and rollover costs on every venue (FUNDING-CARRY / SHORT-ALLOWED work, not this note).
- Free derivatives data terms for Coinbase derivatives, Kraken Futures and KDUS, Bitnomial, Robinhood, Crypto.com and CME.
- All prediction-market calibration numbers (n = 0).
- Whether settled Polymarket US markets keep minute-level price history.

## Risks and flags
- **Legal risk in the Owner's jurisdiction is not zero for event contracts.** The state's gambling regulator has twice told Kalshi its event contracts are illegal gambling. The Ninth Circuit sided with the states (Nevada case, Aug 28, 2026, per CLAIM). Enforcement in the Owner's jurisdiction is paused by agreement only.
- **Short-window crypto contracts are a high-fee, high-turnover game.** At p = 0.50 the US taker fee is 3.5% (Kalshi) to 5.5% (PM US Tier 1) of the stake per entry. The measured Dan1ro0 account lost 73.6% of gross to fees and relied on rebates that a US retail account would not get.
- **Settlement-source mismatch.** BRTI (Kalshi, PM US), U-BTC (CDNA) and Binance/Chainlink (PM international) are different prices. A model fed by Kraken prints carries basis risk to BRTI (NOT MEASURED).
- **Hype flags:** promo windows (0% Crypto.com perp fees to Dec 3; Robinhood 0.01% to Dec 31; PM US 70% API rebate to Dec 31; "$25 to trade" referral on polymarket.us/terms) make costs look lower than steady state.
