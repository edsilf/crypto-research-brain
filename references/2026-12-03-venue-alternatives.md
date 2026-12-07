---
date: 2026-12-03
timezone: America/Denver (MST, UTC-7)
status: revised 2026-12-03 23:47 MST after Overseer 1/2/3 venue-alternatives reviews (still a reference only; floors unchanged)
author: Executor subagent for Lead Brain (CFO), at the Owner's request (pt132u: "what the best stuff is, is a good thing to look up")
scope: US venues usable from the Owner's jurisdiction, ranked by (A) published book fee+touch (sensitivity only, not pass/fail) and (B) best overall; (C) free research/data sites; (D) independent spread/markup evidence
extends: <brain-root>/references/fees.md (Kraken, Binance.US, Coinbase, Gemini, Robinhood, River, Strike, Cash App, Jupiter, Uniswap are NOT re-derived here; only pointers and new venues)
binding_rule: The team pass/fail cost floor stays 0.70% RT CEX (2%/side DEX). Everything below is SENSITIVITY and VENUE INFO ONLY.
method: Firecrawl search + scrape of official pages; public keyless API calls from the box (read-only GETs, no keys, no accounts). No sign-ins, no accounts, no trades, no previews.
capture: original pages and API calls 2026-12-03 between about 22:40 and 23:20 MST. Official re-captures for the Overseer fixes 23:40–23:44 MST. Fee/availability figures carry "(cap 2026-12-03)" unless a later fetch time is given.
labels: OFFICIAL = read on the venue's own page. THIRD-PARTY = not the venue. UNVERIFIED = could not confirm. NOT FOUND = looked, not located. No invented numbers.
raw_files: snapshots/2026-12-03-venue-alternatives-touch-spreads.json, snapshots/2026-12-03-venue-alternatives-listings.json
---

> Correction 2026-12-05 00:23 MST (the Owner's rule via Brain Architect 00:10, approved by Lead Brain 00:18): verdict wording below ("Hodl Hodl is OFF the list", "Do not use them", "do not use" for Hodl Hodl/Bybit/Bitget, "OFF-LIMITS for US use", "Do not use for trading, accounts, or a forward logger", "Deribit is off-limits") is withdrawn; facts: Hodl Hodl Terms of Service §2.2 prohibit US persons (citizen, permanent resident, tax resident, or currently located in the United States, including all states, DC, Puerto Rico, U.S. Virgin Islands, and territories) from using any Hodlex Ltd Service; Bybit does not offer services or products to users in the United States (help article updated 2026-10-16); Bitget is recorded in this file as US-prohibited per THIRD-PARTY (official US-prohibition page not independently re-verified in this correction); Deribit Terms of Service §2.4 and the Restricted Jurisdictions page (updated 2026-10-06) prohibit access or use of the platform and services by a person located, incorporated, otherwise established in, or a resident of the United States.

<!-- 2026-12-04 23:58 MST pointer, reworded 2026-12-05 00:16 MST: Jupiter Terms of Use (file dated 21 January 2025) state that Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States." Cost figures below are research measurements by a US-located reader, with that Terms fact attached. See references/2026-12-05-jupiter-wording-correction.md, references/2026-12-04-jupiter-research-only-flag.md and references/2026-12-04-jupiter-terms-check.md. -->


# 0. Read this first (5 lines)

1. **Lowest published book fees stay Binance.US Advanced (0% / 0.02%)**, but the Owner can't fund it (no bank linked) and said skip it. Those figures, and every fee+touch figure below, are **sensitivity only and are not pass/fail**. Binding pass/fail stays max(measured all-in, 0.70% RT) on a CEX and max(measured all-in, 2% per side) on a DEX, plus the 2x hurdle on the Kraken-primary cost (amendment 1660d5a2: max(2 x 0.80% taker + measured spread/slippage, 0.70% RT), so 2x is at least 3.20% RT). The Kraken Pro cost rule in fees.md does not change. Among book venues with **official the Owner's jurisdiction confirmation** and a measured US-entity touch, the next-cheapest published fees are **Kraken Pro (0.40% / 0.80%)**, then Robinhood exchange routing (0.50% / 0.95%) and Gemini ActiveTrader (0.60% / 1.20%). **Bitstamp (0.30% / 0.40%)** has lower published fees and a measured touch, but the Owner's jurisdiction is **UNVERIFIED** and it is not treated as a the Owner's jurisdiction-cleared venue. **OKX US Regular (0.20% / 0.35%)** is official for the Owner's jurisdiction by exclusion and those Regular rates are confirmed for BTC/ETH/SOL, but US-entity touch was not measured, so it is **not ranked** as a fully measured, the Owner's jurisdiction-cleared book venue. **Crypto.com Exchange (0.25% / 0.50%)** remains UNVERIFIED for US access and is **not ranked** here.
2. **Many simple-buy apps disclose about 1–4% per side, but that is not universal.** **River / Strike recurring buys** and **Cash App $2,000+** can be **zero commission**, with a spread still possible. Disclosed examples include Webull 1% spread (may vary with market conditions), eToro 1%, Swan 1% (no buy fee on a new client's first $250), SoFi 0.90-1.90%, Cash App 0-2%, PayPal/Venmo 1.5-2.2% plus an undisclosed spread, and Uphold 2.05-2.20%+.
3. **Hodl Hodl is OFF the list: its Terms of Service prohibit US persons in every state** (2.2). **Bybit and Bitget do not serve the US.** Do not use them.
4. **Free keyless best bid/ask exists for:** Kraken, Coinbase Exchange, Gemini, Bitstamp, Binance.US, Crypto.com Exchange, Uphold (reference ticker only), bitFlyer (order board), plus Hyperliquid (not a US venue). Full table in section E. Robinhood answered on an undocumented endpoint; treat as UNVERIFIED and unofficial.
5. **Strongest independent evidence says app spreads are the real cost** (Stotz SSRN 2026: all-in 123-458 bps vs exchange touch 16-34 bps; Frankfurt School 2026: 0.53%-6.45% per round trip). Both are German/EUR brokers, not US. No independent *US* app-spread measurement was found (gap, section D). The Stotz SSRN abstract URL still resolved on 2026-12-03 ~23:43 MST (Firecrawl); curl and WebFetch were 403 / timeout.

**the Owner's jurisdiction money-transmitter licensing (official, not a venue-availability claim).** The Owner's jurisdiction Division of Banking and Financial Institutions, "the Owner's jurisdiction Does Not Regulate Money Transmitters" (https://banking.mt.gov/BFID/mortgage-consumer-finance/, curl HTTP 200 at 2026-12-03 23:40:51 MST): "The Owner's jurisdiction Division of Banking and Financial Institutions (Division) does not regulate money transmitters." The Division's the Owner's jurisdiction Blockchain and Digital Innovation Task Force Final Report (July 2026, https://banking.mt.gov/BFID/_docs/MBDITF-Final-Report.pdf, same fetch; Finding 5) says "the Owner's jurisdiction does not currently license money transmitters." Copies: `raw/research/sources/jurisdiction/`. Absence of a jurisdiction row on a venue license page is **not** proof of unavailability, and is **not** by itself a positive "available in the Owner's jurisdiction" statement. "No license row" and "officially available" stay separate claims. Bitstamp's jurisdiction status remains **UNVERIFIED**.

---

# A. Ranked: published book fee + touch (sensitivity only; not pass/fail) for BTC / ETH / SOL (and memecoins)

**Model (sensitivity only; not pass/fail).** Retail entry tier (30-day volume under about $10k), BTC, USD pair. **Fee+touch (taker)** = 2 x taker fee + one top-of-book BTC touch (measured 2026-12-03, 1 crossing). This is **not** an all-in cost and **not** a pass/fail cost. **Fee-only maker** = 2 x maker fee (needs fills; no spread). Not size-aware: a $10k clip walks the book, see fees.md sections 6.2 and 7.3. **Every row is sensitivity only.** Binding pass/fail stays **max(measured all-in, 0.70% RT) on a CEX** and **max(measured all-in, 2% per side) on a DEX**, plus the 2x hurdle on the Kraken-primary cost (amendment 1660d5a2: max(2 x 0.80% taker + measured spread/slippage, 0.70% RT), so 2x is at least 3.20% RT). The Kraken Pro cost rule in fees.md does not change. For ETH/SOL the touch spread is wider (section E).

## A1. Order-book venues (can trade BTC/ETH/SOL actively)

Every figure in the fee+touch column is **sensitivity only, not pass/fail, and not all-in**. It is 2 x the published taker fee plus one measured top-of-book BTC touch. It does not replace the binding floor: max(measured all-in, 0.70% RT) CEX / max(measured all-in, 2% per side) DEX, plus the 2x hurdle on the Kraken-primary cost (amendment 1660d5a2: max(2 x 0.80% taker + measured spread/slippage, 0.70% RT), so 2x is at least 3.20% RT). OKX US and Crypto.com Exchange are listed under the table, not in the numbered ranks, because they are not fully measured, the Owner's jurisdiction-cleared book venues.

| Rank | Venue / product | Fee maker / taker | Fee-only maker-maker (sensitivity) | Fee+touch, BTC (2x taker + 1 touch; sensitivity only, not all-in, not pass/fail) | jurisdiction status | Note |
|---|---|---|---|---|---|---|
| 1 | **Binance.US Advanced** | 0.00% / 0.02% | 0 bps | fee+touch ~4 bps. Size-aware sensitivity at $10k (fees.md §7): ~14 bps BTC/ETH, ~18 bps SOL. Floor remains 0.70% RT. | OFFICIAL yes (fees.md 2.5) | Needs bank/funding the Owner lacks; the Owner said skip. Memecoins listed: DOGE SHIB PEPE BONK FLOKI TRUMP (not WIF/POPCAT/PENGU/FARTCOIN). |
| 2 | **Bitstamp (by Robinhood)** | 0.30% / 0.40% (<$10k 30d; re-captured 23:43 MST) | 60 bps | fee+touch ~80 bps (touch 0.002 bps BTC). Sensitivity only; floor 0.70% RT. | UNVERIFIED (the Owner's jurisdiction not named; see 2.4). Stays UNVERIFIED. | Tight majors book in the snapshot. USD ACH deposit and withdrawal free. Not a the Owner's jurisdiction-cleared venue. |
| 3 | **Kraken Pro** | 0.40% / 0.80% | 80 bps | fee+touch ~160 bps (touch 0.019 bps). Sensitivity only; floor 0.70% RT. | OFFICIAL yes (fees.md 1.4) | Mixed (maker in, taker out) 120 bps. 7-day withdrawal hold after ACH. Kraken Pro cost rule in fees.md is unchanged. |
| 4 | Coinbase Advanced (Intro) | 0.50% / 0.90% | 100 bps | fee+touch ~180 bps. Sensitivity only; floor 0.70% RT. | UNVERIFIED officially (fees.md 3.4); works for the Owner | Touch 0.002 bps BTC, 0.19 bps ETH, 2.99 bps SOL |
| 5 | Robinhood, exchange routing (limit orders) | 0.50% reduced / 0.95% standard | 100 bps | fee+touch ~190 bps. Sensitivity only; floor 0.70% RT. | OFFICIAL yes (fees.md 4.2) | Default app trades route to market makers: "no commission", spread not disclosed |
| 6 | Gemini ActiveTrader | 0.60% / 1.20% | 120 bps | fee+touch ~253 bps (2 x 1.20% taker = 240 bps, plus 13.4 bps touch). Sensitivity only; floor 0.70% RT. | OFFICIAL yes (fees.md 4.1) | Touch spread was the widest of the CEX books today |

**Not ranked as fully measured, the Owner's jurisdiction-cleared book venues**

| Venue / product | Fee maker / taker | Why it is not ranked here | jurisdiction status | Note |
|---|---|---|---|---|
| OKX US (OKX INC.) | Regular 0.20% / 0.35% (confirmed; see 2.5) | US-entity touch was not measured. A 2 x 0.35% = 70 bps fee-only figure plus global BTC-USDT touch (0.019 bps) is **not** a measured all-in and is not a pass/fail cost. Floor remains 0.70% RT. | OFFICIAL by exclusion: only NY + 4 territories excluded, so jurisdiction is not excluded (see 2.5) | US API host unverified. VIP9 rates conflict across official sources and are not used (see 2.5). |
| Crypto.com Exchange (not the App) | 0.25% / 0.50% w/o CRO (researcher-read 2026-12-03; not re-captured, see 2.6) | US access for the *Exchange* is UNVERIFIED. Not a the Owner's jurisdiction-cleared book venue. Floor remains 0.70% RT. | UNVERIFIED for the *Exchange*; the **App** lists the Owner's jurisdiction (OFFICIAL help article) | CRO-balance discounts need >= 50,000 CRO held; ignore. T&C 13.2(e) bans automated data extraction. |
| bitFlyer USA | fee table did not render (JS); THIRD-PARTY says up to 0.20% | Fees UNVERIFIED; skip. Touch 24.6 bps BTC (board top, see E). | UNVERIFIED (jurisdiction row shows a regulator contact, no license number) | Only BTC/USD and ETH/USD pages seen. |

## A2. Simple-buy / app venues (spread or fee embedded in price)

**The A1–A3 cost columns are sensitivity only and are never pass/fail.** Binding pass/fail stays max(measured all-in, 0.70% RT) on a CEX and max(measured all-in, 2% per side) on a DEX, plus the 2x hurdle on the Kraken-primary cost (amendment 1660d5a2: max(2 x 0.80% taker + measured spread/slippage, 0.70% RT), so 2x is at least 3.20% RT). The Kraken Pro cost rule and the 0.70% round-trip CEX floor do not change.

| Venue | Disclosed cost | RT estimate (sensitivity only, not pass/fail) | Spread disclosed? | the Owner's jurisdiction |
|---|---|---|---|---|
| River recurring buy (2nd+ weekly order) | 0.00% buy fee; sells 1.00% | entry ~25 bps; hold-then-sell ~175 bps | typical ~0.25% buy / ~0.50% sell (fees.md 4.3) | OFFICIAL yes |
| Strike recurring / paycheck | 0% up to caps; one-time 0.89% | entry ~21 bps target spread; one-time ~110 bps entry | official **target** 0.21% (fees.md 4.4) | OFFICIAL (all 50 states statement) |
| Cash App Auto Invest / buys $2,000+ | 0% fee | up to ~150 bps if a 0.75% spread applies each side (page conflict 0.75% vs 1%) | 0-0.75% (or 1%) | UNVERIFIED (no jurisdiction exclusion found) |
| Webull (Webull Pay) | no commission; **1% spread each trade, which "may vary depending on market conditions"** | ~200 bps if the 1% held; **not a fixed cap** (sensitivity only; floor 0.70% RT) | OFFICIAL 1% spread (100 bps) on buy and sell, "may vary depending on market conditions" | UNVERIFIED (no full state-availability list; the fees page discusses NY/Guam/NMI for limits only) |
| eToro USA | 1% each way | ~200 bps | OFFICIAL 1% opening/closing spread; unavailable only in NV, HI, PR, USVI | OFFICIAL yes (jurisdiction not excluded) |
| Swan | 1% buy, 1% sell; **no buy fee on a new client's first $250**; custody $0 self-custody; Vault $30/mo flat to $150k, then 0.02%/mo, cap $500/mo | ~200 bps after the first $250 (+ spread NOT FOUND); sensitivity only; floor 0.70% RT | NOT FOUND | OFFICIAL yes (all US residents) |
| SoFi Crypto | 1.90% (<$1k/mo), 1.50%, 1.25%, 0.90% ($10k+/mo) | 180-380 bps | up to 0.10% extra on amount-entered orders | OFFICIAL yes (50 states + DC) |
| PayPal / Venmo | 2.20% ($1-74.99), 2.00%, 1.80%, 1.50% ($1,000+); official pages also charge an **undisclosed spread** | 300-440 bps is **2 x the published fee only** and **understates all-in**; sensitivity only; floor 0.70% RT | spread also charged (amount not disclosed) | UNVERIFIED (US residents; no state table read) |
| Uphold | BTC/ETH 2.05-2.20%; altcoins 2.45-3.80% (trades up to $5,000) | ~410-440 bps (BTC/ETH) | built into the quote | OFFICIAL not on the unsupported list (see 2.8) |
| Coinbase simple buy / One | fee + spread | see fees.md 3.3 | spread size not disclosed | UNVERIFIED |
| Kraken Instant (+Kraken+) | 1% (0% on up to $10k/mo with Kraken+) | 200 bps (or spread-only) | not disclosed | OFFICIAL no exclusion |

## A3. DEX routes (no state gating, but fiat on/off ramp needed)

| Route | Cost | Source |
|---|---|---|
| Jupiter (SOL/USDC) | measured 2.68-4.45 bps RT at $100-$10k, mostly 2 bps x 2 platform fee. **Excludes** priority fees, tips, MEV, LP impact beyond quote. Floor stays 2%/side. | fees.md 5.1 (Backup 22:04 MST) |
| Uniswap v3 on Base / mainnet | pool fee 0.05% / 0.30% / 1%; gas pennies at the quiet-hour snapshot | fees.md 5.3 |
| Today's live Jupiter quote | 1 SOL -> 66.95 USDC, price impact 0.0093%, `platformFee: null` on the lite quote host (lite-api.jup.ag, 23:06 MST); no wallet or key used | direct API read |
| On-ramp cost | still pay a CEX leg: Kraken SOL withdrawal 0.005 SOL, BTC 0.000015 (fees.md 1.3) | fees.md |

## A4. P2P
- **Bisq:** OFFICIAL wiki https://bisq.wiki/wiki/trading-fees/ (cap 2026-12-03): "Combined BSQ trading fee rate is targeted at 0.975% (0.1125% by maker and 0.8625% by taker)". THIRD-PARTY pages quote ~0.15% maker / 0.75% taker in BTC and older BSQ figures; they conflict, so **UNVERIFIED**. Plus payment-method fees and a price premium. No state gating found; US legal posture UNVERIFIED. No central book or quote API (no bid/ask logger).
- **Hodl Hodl: EXCLUDED.** https://hodlhodl.com/terms_of_service section 2.2 lists "United States | Including all states, the District of Columbia, Puerto Rico..." as restricted. Its fee (0.75% per trade; 0.5% with referral, official FAQ) is moot.

## A5. Memecoin support (public keyless listing APIs, 2026-12-03 ~23:15 MST; GLOBAL lists, US entity may differ)

| Venue | USD spot markets (count) | DOGE SHIB PEPE BONK WIF FLOKI POPCAT TRUMP PENGU FARTCOIN MOG MEW |
|---|---|---|
| Kraken | 665 | all 12 (DOGE is listed as XDG) |
| Coinbase Exchange | 399 | all except MEW |
| Crypto.com Exchange | 400 | all except MEW |
| Gemini | 238 | DOGE SHIB PEPE BONK WIF POPCAT TRUMP PENGU FARTCOIN (no FLOKI, MOG, MEW) |
| Bitstamp (global) | 114 | all except MOG; **Bitstamp USA's own FAQ list excludes** BONK WIF FLOKI POPCAT MEW FARTCOIN MELANIA (non-NY) so those are NOT available to a the Owner's jurisdiction user: https://www.bitstamp.net/faq/unsupported-assets-what-is-available-in-my-region/ |
| Binance.US | 54 | DOGE SHIB PEPE BONK FLOKI TRUMP |
| Crypto.com App | 350+ tokens (OFFICIAL help article) | not itemized |
| eToro USA | 114 coins (THIRD-PARTY cryptoslate) | not itemized |
Thin-book warning stands: Binance.US BONK had 0 trades in a sampled hour (Backup, fees.md). A listing is not liquidity.

---

# B. Ranked: best overall (my judgment, stated criteria; not investment advice)

Criteria: fees, touch spread, coin selection, liquidity/reliability, security track record, research/data quality (free keyless API). Security: only Coinbase's 2025 incident was verified this pass; other venues' histories were NOT researched (UNVERIFIED, not "clean").

| Rank | Venue | One-line reason |
|---|---|---|
| 1 | **Kraken (Pro)** | the Owner's jurisdiction OFFICIAL; 665 USD markets incl. all tested memecoins; tight majors (BTC 0.019 bps touch); free keyless REST/WS incl. OHLC; fees high at retail tier (80/160 bps RT) but the best data surface for our logger. |
| 2 | **Coinbase (Advanced)** | Deepest USD book (BTC 0.002 bps touch), 399 markets, keyless Exchange API; fees 0.50/0.90; the Owner's jurisdiction unconfirmed officially; May 2025 insider data breach (bribed overseas support staff; SEC 8-K, provisional $180M-$400M cost estimate per WSJ/Reuters; I read search excerpts, not the full 8-K). |
| 3 | **Bitstamp (by Robinhood)** | Cheaper than Kraken/Coinbase (0.30/0.40), very tight book, keyless API, ACH free; but US list drops many memecoins and the Owner's jurisdiction not named. |
| 4 | **Binance.US (Advanced)** | Lowest fees (0/0.02) but thin alt books (54 markets), 7-day hold, wider $10k impact than Coinbase/Kraken per fees.md, and the Owner can't fund it. |
| 5 | **Gemini** | the Owner's jurisdiction OFFICIAL, 238 markets, keyless API; fees 0.60/1.20 and widest touch spread today (13 bps BTC). Rank 5 only on regulation/coverage. |
Honorable, not ranked as fully measured the Owner's jurisdiction-cleared book venues: **OKX US** (official jurisdiction by exclusion; Regular 0.20/0.35 confirmed for BTC/ETH/SOL; US-entity touch unmeasured; US API host unverified), **Crypto.com Exchange** (tight touch + 400 markets, but Exchange US access unverified; do not add to the logger — T&C 13.2(e) bans automated data extraction). **River/Strike** (best for BTC-only recurring entry). **Robinhood** (easy, official jurisdiction) loses on undisclosed spread. Bitstamp in the table above remains the Owner's jurisdiction **UNVERIFIED**.

---

# 2. Per-venue record

Fields: the Owner's jurisdiction (source) | lowest-tier maker/taker | instant-buy fee + disclosed spread | ACH deposit | withdrawals/holds | coins | keyless bid/ask API. Venues already fully sourced in fees.md get a pointer.

## 2.1 Kraken (Pro, Kraken+) - fees.md sections 1.1-1.4 MST: OFFICIAL, https://support.kraken.com/articles/quick-start-for-clients-in-the-united-states (only NY, ME excluded). Pro 0.40%/0.80%; Instant 1% (0% on <= $10k/mo with Kraken+ at $4.99/mo or $49.99/yr), spread undisclosed. ACH free, 7-day withdrawal hold. BTC withdrawal 0.000015, SOL 0.005. 665 USD markets today. **API:** YES keyless `GET https://api.kraken.com/0/public/Ticker?pair=XBTUSD` (docs: "Public endpoints - no API key needed", https://docs.kraken.com/exchange/guides/overview).

## 2.2 Coinbase (Advanced, One) - fees.md sections 3.1-3.4
Intro 0.50%/0.90% (official https://www.coinbase.com/advanced-vip). jurisdiction: no current official statement (https://www.coinbase.com/legal/licenses has no jurisdiction row). A Coinbase blog (https://www.coinbase.com/blog/usd-wallets-on-coinbase, **dated Dec 1, 2014**) listed the Owner's jurisdiction among 16 launch states for USD Wallets: historical only, not proof of today. Simple buy/sell/convert: fee calculated at order time; **spread included, size not disclosed** (OFFICIAL https://help.coinbase.com/en/coinbase/trading-and-funding/pricing-and-fees/fees, WebFetch 2026-12-03 ~23:41 MST; curl 403). The **1% execution fee** and "may also charge a **1.875%** Coinbase fee (varies by payment method)" are **simple limit-order fees**, not a standard ACH simple-buy rate. See fees.md §3.3. **API:** YES keyless Exchange ticker `https://api.exchange.coinbase.com/products/BTC-USD/ticker`. (`api.coinbase.com/api/v3/brokerage/market/best_bid_ask` returned 404 on the path I tried; not needed.)

## 2.3 Gemini ActiveTrader - fees.md 4.1
0.60%/1.20% entry; ACH free; jurisdiction OFFICIAL https://www.gemini.com/areas-of-availability/jurisdiction-us. **API:** YES keyless `https://api.gemini.com/v1/pubticker/btcusd`.

## 2.4 Bitstamp (by Robinhood) - NEW
- Fees (OFFICIAL https://www.bitstamp.net/fee-schedule/ "Unified Fee Schedule, valid from 1 December 2026"; re-captured 2026-12-03 ~23:43 MST via Firecrawl after curl/WebFetch hit an Incapsula browser check): **0.30% maker / 0.40% taker** (<$10,000 30d USD volume); stablecoin/FX pairs lower (0.060/0.080; RLUSD 0.030/0.040; USDT 0.015/0.020). Next tier **>$10,000: 0.20% maker / 0.30% taker** (taker now re-read). Full extracted table: `raw/research/sources/bitstamp/fee-schedule_2026-12-03_firecrawl.md`. The same page also discloses a Basic Trading (non-book) spread of 0.5% stablecoins / 1.8% other crypto, plus a 0–0.5% volatility spread; that is not the book rate used in A1.
- Instant Purchase: **4%** (cards, Google/Apple Pay; issuer may add fees). ACH: deposit **free**, withdrawal **free**. International wire deposit 0.05% (min 7.5, max 300), withdrawal 0.1% (min 25).
- the Owner's jurisdiction: **UNVERIFIED, and it stays UNVERIFIED.** https://www.bitstamp.net/legal/usa-inc/ lists money-transmitter licenses for ~40 states + DC + PR and BitLicense; **the Owner's jurisdiction is not named**. Official the Owner's jurisdiction sources (see the licensing note above) say the state does not regulate or currently license money transmitters, which can explain a missing license row, but that is **not** a positive "Bitstamp is available in the Owner's jurisdiction" statement, and Bitstamp has no official "the Owner's jurisdiction: available" line. A third-party licensing map and a Bitstamp Facebook $CC rollout note were previously cited; they do not change the UNVERIFIED label. Ask Bitstamp or check the signup state dropdown before relying.
- Coins: 114 USD markets globally; US excludes the long list at https://www.bitstamp.net/faq/unsupported-assets-what-is-available-in-my-region/ (incl. WIF, BONK, FLOKI, POPCAT, MEW, FARTCOIN, JUP, ONDO, APT, ARB, OP).
- **API:** YES keyless `https://www.bitstamp.net/api/v2/ticker/btcusd/` (has bid, ask).

## 2.5 OKX US - NEW
- Fees, Regular tier (OFFICIAL, re-verified 2026-12-03): **0.2000% maker / 0.3500% taker** for a Regular user (assets $0-100k or 30-day volume $0-100k). Confirmed in two official places: (1) embedded JSON on the live US fee page https://www.okx.com/en-us/fees (curl HTTP 200 at 23:40:51 MST; extracted table `raw/research/sources/okx-us/fees_table_extracted_2026-12-03.json`); (2) "Updates to U.S. Fee Framework 2026" https://www.okx.com/en-us/help/updates-to-us-fee-framework-2026 (published Jan 8, 2026; recaptured 23:43 MST). The framework article puts BTC-USD, ETH-USD, and SOL-USD in Group 1, and Regular is 0.200% / 0.350% in Groups 1, 2, and 3. The earlier "pair-level UNVERIFIED" caveat is therefore unnecessary at the Regular tier used for comparison. Page says "OKX's fees may vary depending on your region" and "always refer to your local OKX fee page." Global OKX is 0.08/0.10 (THIRD-PARTY snippets): **do not use the global figure for a US user.**
- **VIP9 rates are dropped and are UNVERIFIED.** The live `/en-us/fees` JSON shows VIP 9 maker −0.0050% / taker 0.0150%. The official framework article lists VIP 9 Group 1 as **−0.0075% / 0.0175%** (Groups 2–3 differ). The two official sources disagree. VIP9 is unused in any ranking and must not be used as a cost input until the conflict is cleared. Intermediate VIP 1–4 Regular-path rates on the live page (0.10/0.20, 0.075/0.15, 0.06/0.125, 0.05/0.10) match the framework article at those fee percentages; volume-band edges are not all identical across the two pages, and are not used here.
- the Owner's jurisdiction: OFFICIAL https://www.okx.com/en-us/help/us-licenses: "OKX INC. does not provide services to residents of ... New York, American Samoa, Guam, Northern Mariana Islands, and the U.S. Virgin Islands." the Owner's jurisdiction is not excluded. (THIRD-PARTY trade-reclaim says jurisdiction is on neither list; consistent.)
- ACH / instant-buy fee / withdrawal fees: NOT FOUND this pass.
- **API:** global `https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT` is keyless (BTC touch 0.019 bps) but that is the GLOBAL entity. `https://us.okx.com/api/v5/market/ticker?instId=BTC-USD` returned code 51001 "Instrument does not exist" (wrong id or host; US API host UNVERIFIED).

## 2.6 Crypto.com (Exchange vs App) - NEW
- **Exchange** fees (OFFICIAL https://crypto.com/exchange/document/fees-limits?tab=2, page stamp "Last Updated: Dec 4, 2026", i.e. UTC date; first read 2026-12-03 ~22:55 MST): Level 1 (<$10k 30d) **0.250% maker / 0.500% taker**; L2 ($10k+) 0.20/0.40; L3 ($50k+) 0.15/0.25; L4 0.10/0.20; L5 0.08/0.18. With >= 50,000 CRO: 0% maker, taker 12% off (L1 0.44%). 0.5% liquidation fee on forced liquidations. **These Exchange fee figures were not re-captured in the overseer-fix pass:** Crypto.com Exchange Terms and Conditions 13.2(e) bans automated data extraction, so no curl/WebFetch/Firecrawl of the Exchange fee page was run tonight. The numbers stay attributed to the Researcher's earlier official-page read. **US access to the Exchange: UNVERIFIED** (Exchange docs read do not state a US/the Owner's jurisdiction position). The Exchange is not ranked as a measured, the Owner's jurisdiction-cleared book venue.
- **App** (OFFICIAL https://help.crypto.com/en/articles/4494840, July 20, 2026): "may charge an admin fee ... listed in the trade preview"; no fixed size. Spread size: NOT FOUND (no fixed number published on the pages read).
- App the Owner's jurisdiction: OFFICIAL, **listed** at https://help.crypto.com/en/articles/2692288 and https://help.crypto.com/en/articles/1341655; geo-restriction page lists only NY for US (https://help.crypto.com/en/articles/5792178). The two lists differ in other states: treat as indicative.
- Coins: 350+ in App (official); 400 USD markets on Exchange API.
- **API:** YES keyless `https://api.crypto.com/exchange/v1/public/get-tickers?instrument_name=BTC_USD` (b = bid, k = ask).

## 2.7 Robinhood Crypto - fees.md 4.2
MM routing no commission (spread undisclosed); exchange routing 0.50% reduced / 0.95% standard at $0-10k. jurisdiction OFFICIAL. Coins: not counted this pass. **API:** no official keyless API. An undocumented unauthenticated endpoint (`api.robinhood.com/marketdata/forex/quotes/?symbols=BTCUSD`) returned bid/ask ~190 bps wide around its mark; **UNVERIFIED, unofficial, do not build on it** (it may be a fee-inclusive display quote, not a book).

## 2.8 Uphold - NEW
- Fees (OFFICIAL https://uphold.com/en-us/service-fees, "Last updated Dec 2, 2026"; re-captured 2026-12-03 ~23:43 MST via Firecrawl JS render after curl/WebFetch left the BTC/ETH and altcoin cells as `...` placeholders): trades up to $5,000 in the U.S., U.K. and Europe, typical rates: USD/USD-stablecoin 0% (first $20k/mo, 1:1 within 0.2% of $1); other stablecoins < 0.25%; Major Market FX 0.20%–0.30%; **BTC, ETH 2.05%–2.20%**; **altcoins 2.45%–3.80%**; precious metals 2.80%–3.40%; larger trades may incur higher spreads. Costs are in the quoted spread (spread depends on asset, size, volatility; price held open 18 seconds; in-app notice when market spreads are unusually wide, over 4%). Extracted table: `raw/research/sources/uphold/service-fees_2026-12-03_firecrawl.md`. Deposit/withdrawal fees: https://support.uphold.com/hc/en-us/articles/360038404532-Uphold-Fees-Limits (not read: NOT FOUND this pass).
- Location (OFFICIAL https://support.uphold.com/hc/en-us/articles/360026786712-Is-my-location-supported, "Last updated November 30, 2026 11:14"; WebFetch 2026-12-03 ~23:40 MST, curl 403): **"Locations where we do not offer services"** includes **New York (U.S.)**, U.S. Minor Outlying Islands, and Virgin Islands (U.S.). **"Locations where we are unable to offer new accounts"** includes **Louisiana state (U.S.)** and several US territories (American Samoa, Guam, Northern Mariana Islands, Puerto Rico), plus many countries. The list item **"Georgia"** appears **without** a "state (U.S.)" qualifier, alphabetically between Gambia and Ghana, i.e. the **country**, not the US state. The US state of Georgia was not on either list as read tonight. **the Owner's jurisdiction is not listed.** That is not by itself a positive "available in the Owner's jurisdiction" statement (UNVERIFIED as a positive claim). Prior wording that new accounts were unavailable "only for Georgia and Louisiana (US)" and that purchases were restricted "while in New York" is corrected against the Nov 30 page.
- **API:** YES keyless `https://api.uphold.com/v0/ticker/BTC-USD` (bid/ask; it is a reference ticker, with a 44-59 bps spread today, not a guaranteed fill price).

## 2.9 Cash App - fees.md 4.5
Fee by size ($1-499 2.0%, $500-999 1.5%, $1,000-1,999 0.9%, $2,000+ 0%), spread 0-0.75% or 1% (conflicting official pages). jurisdiction: UNVERIFIED (https://cash.app/bitcoin says bitcoin services "are not licensable activity in all U.S. states and territories"; no state list located). No public API.

## 2.10 Strike / River - fees.md 4.4 / 4.3
See fees.md. jurisdiction OFFICIAL. Strike's public rates endpoint `https://api.strike.me/v1/rates/ticker` returned **401 UNAUTHORIZED** (needs a key). River has no public API found.

## 2.11 Swan - NEW
Buy/sell 1% / 1%, and **no buy fee on a new client's first $250** (OFFICIAL https://www.swanbitcoin.com/fees/, curl/WebFetch 2026-12-03 23:40:51 MST: "1% on buys, and no buy fee on a new client's first $250."). Withdrawals: $0 ("$0 to withdraw, always" on the fees page; the help article, updated Sep 9, 2026, WebFetch same evening, says Bitcoin and USD withdrawals are complimentary). Custody (same official fees page): Self-custody $0/mo; Sovereign $25/mo; **Swan Vault $30/month flat to $150k, then 0.02%/month (max $500/month)**; Safe 0.03%/mo of balance ($0 with auto-withdrawals). The help article states Vault as 0.02% AOP/month, minimum $30/month, maximum $500/month, which matches. jurisdiction: OFFICIAL "Swan Personal accounts are available for all US residents" https://help.swanbitcoin.com/hc/en-us/articles/360059000753. Coins: BTC only. No API. Spread: NOT FOUND.

## 2.12 PayPal / Venmo - NEW
OFFICIAL https://www.paypal.com/us/digital-wallet/paypal-consumer-fees and https://venmo.com/resources/our-fees: 2.20% ($1.00-74.99), 2.00% ($75-200), 1.80% ($200.01-1,000), 1.50% (>$1,000); PYUSD buy/sell free. Venmo: "The exchange rate includes a spread that Venmo earns on each purchase and sale." The official pages therefore charge an **undisclosed spread on top of the published fee**, so an RT of 300-440 bps (2 x the published fee only) **understates all-in**. Network fees apply on external sends. Crypto on Venmo is now provided by PayPal Digital Inc. (dba Venmo Digital) from May 19, 2026 (Venmo FAQ). jurisdiction: UNVERIFIED (terms say US residents; PayPal license page not read for jurisdiction). Instant buy only; no book, no API.

## 2.13 Webull (Webull Pay) - NEW
OFFICIAL https://www.webull.com/help/faq/11091-Fees-Limits (curl/WebFetch 2026-12-03 23:40:51 MST): no direct trading fees; **1% spread (100 bps) on both buy and sell**; not on stablecoins. The same page says: "The spread accounts for the cost of facilitating the trade and may vary depending on market conditions." Do not treat 1% or a 200 bps RT as a fixed cap. Crypto is run by Webull Pay LLC, separate from the brokerage. jurisdiction: UNVERIFIED (no full state-availability list; the fees page discusses NY, Guam, and the Northern Mariana Islands for **trading limits**, not a complete state list). Coins/ACH/withdrawal: NOT FOUND. No API.

## 2.14 eToro USA - NEW
OFFICIAL https://help.etoro.com/en-us/s/article/how-does-etoro-crypto-pricing-work-US: "standardized 1% opening/closing spread each time you buy or sell"; crypto trading not available in NV, HI, Puerto Rico, USVI. jurisdiction: OFFICIAL by exclusion list. Coins: 114 at eToro USA (THIRD-PARTY cryptoslate). No book; no public API.

## 2.15 SoFi Crypto - NEW
OFFICIAL https://support.sofi.com/hc/en-us/articles/46379829479181 (modified 2026-10-22): fee built into the price, by monthly crypto volume: <$1,000 **1.90%**; $1,000-4,999.99 **1.50%**; $5,000-9,999.99 **1.25%**; $10,000+ **0.90%**; amount-entered orders may add up to 0.10% spread. Eligibility: "must be within the 50 United States" (https://support.sofi.com/hc/en-us/articles/41377623582221). Fee sheet PDF dated 10.5.26 not read. 40+ coins (SoFi page snippet). No API.

## 2.16 bitFlyer USA - NEW
https://bitflyer.com/en-us/commission rendered no fee numbers (JS tables). THIRD-PARTY: up to 0.20% maker/taker. States page https://bitflyer.com/en-us/states lists a "the Owner's jurisdiction Division of Banking & Financial Institutions" contact row but no license number: **UNVERIFIED**. Pairs seen: BTC/USD, ETH/USD. **API:** keyless order board `https://api.bitflyer.com/v1/getboard?product_code=BTC_USD` works.

## 2.17 Bybit / Bitget - BLOCKED for US
Bybit: OFFICIAL https://www.bybit.com/en/help-center/article/Service-Restricted-Countries lists the United States as excluded. My Bybit API call from this box returned **HTTP 403 (CloudFront blocks the country)**. Bitget: THIRD-PARTY says the US is prohibited (Terms of Use); its public API answers from this box, but using a prohibited venue's feed is a ToS question for the Owner, so do not add it to the logger.

## 2.18 Binance.US - fees.md section 2 (unchanged)

## 2.19 Hyperliquid (not a US venue; data only)
Public `POST https://api.hyperliquid.xyz/info` `{"type":"l2Book","coin":"SOL"}` is keyless and returned SOL bid 66.979 / ask 66.98 (23:12 MST). US-person eligibility NOT researched; data-only, no accounts.

---

# C. Best free research / data sites (no sign-in test = a keyless GET or page fetch from the box, 2026-12-03)

| Site | Free, no sign-in? | What you get | Evidence |
|---|---|---|---|
| **DefiLlama** (api.llama.fi, stablecoins.llama.fi, yields.llama.fi) | **YES, keyless API** | TVL by chain, stablecoin supply (USDT 172.2B circulating in the pull), yields | live 200s for /v2/chains, /stablecoins, /pools |
| **alternative.me** Fear & Greed | **YES, keyless API** | daily index. Latest pull: **6 "Extreme Fear"** (timestamp 1796342400 = 2026-12-04 00:00 UTC) | `https://api.alternative.me/fng/?limit=1` |
| **Coin Metrics community API** | **YES, keyless** | daily asset metrics (e.g. PriceUSD) | `community-api.coinmetrics.io/v4/timeseries/asset-metrics?...` 200 |
| **CoinGecko** public API | YES, keyless, rate-limited | spot prices | 200 |
| **Coinpaprika** | YES, keyless | tickers | 200 |
| **mempool.space** | YES, keyless | BTC fees, mempool | 200 (fees all 1 sat/vB now) |
| **blockchain.com charts API** | YES, keyless | BTC market price series etc. | 200 |
| **Deribit public API** | **OFF-LIMITS for US use.** Do not use for trading, accounts, or a forward logger. | Terms of Service §2.4 and the Restricted Jurisdictions page (updated 2026-10-06) prohibit access or use of the platform and services by a person located, incorporated, otherwise established in, or a resident of the United States. Write-up: `raw/research/2026-12-03-backup-deribit-terms-check.md`. | Official ToS §2.4 + https://support.deribit.com/hc/en-us/articles/25944487427741-Restricted-Jurisdictions |
| **Exchange OHLC** (Kraken, Coinbase Exchange) | YES, keyless | candles for backtests | Kraken OHLC 200 |
| **Farside** (ETF flows) | Page loads via Firecrawl scrape (full daily table, Jan 2024 onward) but plain curl hit a Cloudflare "Just a moment" challenge | daily US spot BTC ETF flows by fund | scrape of https://farside.co.uk/bitcoin-etf-flow-all-data/ |
| **TradingView** | Charts page loads w/o sign-in (HTTP 200); indicators/alerts need account | charts | status only |
| **CoinGlass** | Web UI loads (200). **API needs a key (401 "API key missing")**; cheapest plan Hobbyist $29/mo, 30 req/min (https://www.coinglass.com/pricing) | funding, OI, liquidations (UI) | live |
| **Kaiko Research** | articles at kaiko.com/resources readable; app.kaiko.com/preview loads; full app needs free sign-up ("Sign up for free for the Kaiko App") | liquidity/spread reports (e.g. "A Cheatsheet for Bid Ask Spreads", "Liquidity Concentration Report") | search + 200 |
| **Dune** | Free plan became **view-only for accounts created before July 21, 2026 (from Sept 10)**; API needs key (401). Newer free plan is credit-based. | community SQL dashboards | https://dune.com/blog/new-paid-experience; THIRD-PARTY cryptobriefing |
| **Token Terminal** | Free tier requires sign-up; API 403 without token | protocol revenue | https://tokenterminal.com/pricing |
| **Artemis** | "Investor $0" tier requires login (https://about.artemis.ai/pricing) | chain/app metrics | pricing page |
| **Glassnode** | Studio free ("Standard"): basic metrics, 24h resolution, needs sign-in; API 401 | on-chain | https://studio.glassnode.com/pricing + docs |
| **CryptoQuant** | Free basic charts with sign-in; paid from about $29-39/mo (THIRD-PARTY) | exchange flows | https://cryptoquant.com/pricing |
| **Messari** | API now returns **HTTP 402 Payment Required (x402 pay-per-call)**, not free | - | live |
| **Binance public data** (data.binance.vision) | **OFF-LIMITS for tradable tests.** Do not use or recommend it as a tradable price source. | Tradable tests use Coinbase, Kraken, or Binance.US prices only. Global Binance is literature or a flagged descriptive reconstruction only, never a fee, touch, depth, or slippage source for the Owner's venue. Replaces the old "clear with Overseers first" wording. | team data rule |

**Best sources for our use (US-allowed):** DefiLlama (stablecoin supply idea), alternative.me + Coin Metrics (sentiment and daily metrics, keyless), Kraken/Coinbase OHLC (price; tradable tests use Coinbase, Kraken, or Binance.US only), Farside (ETF flows, via scrape), mempool.space (BTC network fees, keyless). **Deribit is off-limits** for this US-based team and is not in this list. **data.binance.vision is off-limits for tradable tests.**

---

# D. Independent evidence on app spreads / hidden markups (cited)

| Source | What it measured | Result | Caveat |
|---|---|---|---|
| Stotz, "The Retail Costs of Cryptocurrency Trading", SSRN abstract 7540899 (posted 29 Sep 2026) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7540899 (URL still resolved 2026-12-03 ~23:43 MST via Firecrawl; curl 403, WebFetch timed out) | 2,088 round-trip market orders in BTC, ETH, DOGE at **six German brokers**, one-year field experiment | all-in 123-458 bps vs quoted exchange spreads 16-34 bps; "most costs reflect embedded broker-implied fees rather than market spreads" | German/EUR brokers, not US |
| Frankfurt School Centre for Digital Economics + INTAS.tech, 6 May 2026 https://www.frankfurt-school.de/en/knowledge/research/total-costs-in-crypto-trading | 432 standardised round trips, 9 MiCAR apps, 6 coins, EUR 100 and 500 | 0.53% to 6.45% per round trip; Bitvavo lowest, Coinbase highest; no clear size effect | German market only |
| Robinhood newsroom, Sep 20, 2023 https://robinhood.com/newsroom/robinhood-offers-the-most-crypto-for-your-buck/ | Company-run price comparison verified by Radius Insights vs Cash App, Coinbase, Coinbase Advanced, Crypto.com, Kraken | "up to 3.5% more crypto on Robinhood" | **Conflict of interest, 3 years stale; do not use as evidence of today's spreads** |
| NYDFS Industry Letter, Nov 12, 2026 https://www.dfs.ny.gov/industry-guidance/industry-letters/il20261110-guidance-on-advertising-and-marketing | Regulatory guidance | "no-fee trading" ads can be deceptive when spreads/markups are omitted (summary of the $1,000 example is THIRD-PARTY biggo; letter not read in full) | Guidance, not a measurement |
| This pass, live touch spreads (raw JSON in snapshots/) | venue tickers, BTC/ETH/SOL | section E | touch only; not retail instant-buy quotes |

**Gap:** no independent **US** measurement of Coinbase simple buy, Cash App, Robinhood, PayPal, or Kraken Instant markup was found. Measuring it needs account previews (not done; Binance.US previews were blocked and skipped by the Owner). The Frankfurt/Stotz method (paired round trips vs high-frequency exchange quotes) is the template if the Owner ever approves small real trades; that is **his decision, not ours**.

---

# E. Free keyless best bid/ask (live test 2026-12-03 23:10:28 MST, top of book)

| Venue | Endpoint (GET, no key) | BTC bps | ETH bps | SOL bps | Fit for logger |
|---|---|---|---|---|---|
| Kraken | api.kraken.com/0/public/Ticker?pair=XBTUSD | 0.019 | 1.29 | 1.49 | YES (documented public) |
| Coinbase Exchange | api.exchange.coinbase.com/products/BTC-USD/ticker | 0.002 | 0.193 | 2.99 | YES |
| Bitstamp | www.bitstamp.net/api/v2/ticker/btcusd/ | 0.002 | 0.064 | 0.149 | YES |
| Binance.US | api.binance.us/api/v3/ticker/bookTicker?symbol=BTCUSD | 0.056 | 0.516 | 2.99 | YES (already in logger) |
| Crypto.com Exchange | api.crypto.com/exchange/v1/public/get-tickers?instrument_name=BTC_USD | 0.002 | 0.064 | 1.49 | YES for data; Exchange US eligibility UNVERIFIED |
| Gemini | api.gemini.com/v1/pubticker/btcusd | 13.4 | 11.0 | 19.1 | YES |
| Uphold | api.uphold.com/v0/ticker/BTC-USD | 43.8 | 48.3 | 59.4 | reference only, not a book |
| bitFlyer | api.bitflyer.com/v1/getboard?product_code=BTC_USD | 24.6 | n/m | n/m | board must be sorted; check best bid/ask rows before use |
| Robinhood (UNOFFICIAL) | api.robinhood.com/marketdata/forex/quotes/ | 190 | 188 | 189 | **do not use**; undocumented |
| OKX GLOBAL (USDT) | www.okx.com/api/v5/market/ticker?instId=BTC-USDT | 0.019 | 0.064 | 1.49 | data only; not the US entity |
| Hyperliquid | POST api.hyperliquid.xyz/info l2Book | - | - | ~0.15 (66.979/66.98) | data only; not a US venue |
| Strike | api.strike.me/v1/rates/ticker | 401 | | | needs key |
| Bybit | api.bybit.com | 403 | | | blocked for US |
| Cash App, River, Swan, PayPal, Webull, eToro, SoFi | none found | | | | no public book |
| Jupiter | lite-api.jup.ag/swap/v1/quote (SOL->USDC) | | | impact 0.0093% | route quote, not a bid/ask |
Logger suggestion (for the Backtester to decide): add Bitstamp and Gemini touch quotes (keyless, read-only) next to the existing Kraken/Coinbase/Binance.US logger. Do **not** add Crypto.com Exchange (T&C 13.2(e) bans automated data extraction). Do **not** add Deribit (off-limits for US use). Do **not** add data.binance.vision (off-limits for tradable tests).

---

# F. Blocked / unverified / not done

- **No sign-ins or accounts**, so no instant-buy quotes or previews anywhere: all "simple buy" costs are disclosed-fee only, with spreads undisclosed or third-party.
- **the Owner's jurisdiction UNVERIFIED (unchanged):** Coinbase (current official), **Bitstamp (stays UNVERIFIED)**, Crypto.com Exchange, Cash App, PayPal/Venmo, Webull, bitFlyer. OKX US, Uphold (by exclusion, not a positive availability claim), eToro, SoFi, Swan, Crypto.com App confirmed by OFFICIAL pages (some by exclusion list). Official the Owner's jurisdiction Division / Task Force language is now cited in this file; a missing license row is still not a positive "available" statement.
- **Not found:** OKX US ACH/deposit/withdrawal fees; Uphold deposit/withdrawal fees; Webull coins/withdrawals; bitFlyer fee table; Swan spread; Bisq US legal status; SoFi fee-sheet PDF details; security history for every venue except Coinbase 2025.
- **Off-limits:** Deribit (US persons; ToS §2.4 and Restricted Jurisdictions page updated 2026-10-06) — no trading, accounts, or forward logger. data.binance.vision — off-limits for tradable tests (Coinbase, Kraken, or Binance.US only).
- **OKX US VIP9:** live `/en-us/fees` JSON (−0.005% / 0.015%) disagrees with the official 2026 framework article Group 1 (−0.0075% / 0.0175%). Figure dropped; UNVERIFIED; do not use.
- **Crypto.com Exchange fee table:** not re-captured this pass (T&C 13.2(e)).
- Bitstamp `/en-us/fee-schedule/` and Uphold `/en-us/fees` returned 404 (used `/fee-schedule/` and `/en-us/service-fees` instead).
- Hodl Hodl (US prohibited), Bybit (US excluded, 403), Bitget (US prohibited per THIRD-PARTY): do not use.
- OKX US API host not verified. Farside blocks plain curl (Cloudflare); Firecrawl scrape worked.
- Fear and Greed currently 6 (Extreme Fear) with BTC about $51.7k (Kraken 23:06 MST); noted as context only.

---

# G. Source list (all read 2026-12-03; starred items re-captured 23:40–23:44 MST)
Official the Owner's jurisdiction: https://banking.mt.gov/BFID/mortgage-consumer-finance/ , https://banking.mt.gov/BFID/_docs/MBDITF-Final-Report.pdf (July 2026) | Bitstamp https://www.bitstamp.net/fee-schedule/ , https://www.bitstamp.net/legal/usa-inc/ , https://www.bitstamp.net/faq/unsupported-assets-what-is-available-in-my-region/ | OKX https://www.okx.com/en-us/fees , https://www.okx.com/en-us/help/us-licenses , https://www.okx.com/en-us/help/updates-to-us-fee-framework-2026 | Coinbase simple-limit wording https://help.coinbase.com/en/coinbase/trading-and-funding/pricing-and-fees/fees | Deribit ToS §2.4 and https://support.deribit.com/hc/en-us/articles/25944487427741-Restricted-Jurisdictions (write-up `raw/research/2026-12-03-backup-deribit-terms-check.md`) | Crypto.com https://crypto.com/exchange/document/fees-limits?tab=2 , https://help.crypto.com/en/articles/4494840 , https://help.crypto.com/en/articles/2692288 , https://help.crypto.com/en/articles/5792178 | Uphold https://uphold.com/en-us/service-fees , https://support.uphold.com/hc/en-us/articles/360026786712 , https://uphold.com/en-gb/legal/regulators-for-residents-of-united-states | Swan https://www.swanbitcoin.com/fees/ , https://help.swanbitcoin.com/hc/en-us/articles/360059000753 | PayPal https://www.paypal.com/us/digital-wallet/paypal-consumer-fees , Venmo https://venmo.com/resources/our-fees , https://help.venmo.com/cs/articles/cryptocurrency-faq-vhel141 | Webull https://www.webull.com/help/faq/11091-Fees-Limits | eToro https://help.etoro.com/en-us/s/article/how-does-etoro-crypto-pricing-work-US | SoFi https://support.sofi.com/hc/en-us/articles/46379829479181 , https://support.sofi.com/hc/en-us/articles/41377623582221 | bitFlyer https://bitflyer.com/en-us/states , https://bitflyer.com/en-us/commission | Bybit https://www.bybit.com/en/help-center/article/Service-Restricted-Countries | Hodl Hodl https://hodlhodl.com/terms_of_service , https://hodlhodl.com/faq | Bisq https://bisq.wiki/wiki/trading-fees/ | Coinbase 2025 incident https://www.sec.gov/Archives/edgar/data/1679788/000167978825000094/coin-20250514.htm | Coinbase 2014 USD wallet blog https://www.coinbase.com/blog/usd-wallets-on-coinbase | Kraken docs https://docs.kraken.com/exchange/guides/overview | CoinGlass https://www.coinglass.com/pricing | Dune https://dune.com/blog/new-paid-experience | Token Terminal https://tokenterminal.com/pricing | Artemis https://about.artemis.ai/pricing | Glassnode https://studio.glassnode.com/pricing | CryptoQuant https://cryptoquant.com/pricing | Kaiko https://www.kaiko.com/resources/a-cheatsheet-for-bid-ask-spreads | Farside https://farside.co.uk/bitcoin-etf-flow-all-data/ | Stotz SSRN, Frankfurt School, Robinhood newsroom, NYDFS (URLs in section D).

---

# Changelog (append-only, America/Denver)

## 2026-12-03 23:47 MST — Overseer 1/2/3 venue-alternatives fixes (Backup Crypto Researcher)

Reference only. The Kraken Pro cost rule and the binding 0.70% round-trip CEX / 2%-per-side DEX floors are unchanged. No trading, no logins, no posting. Original file copied to `2026-12-03-venue-alternatives.md.bak-234003` before this edit.

- O2-1 / O1-a / O3-3: Relabeled A (and YAML scope) off "cheapest all-in." A1 column is now fee+touch, sensitivity only, not all-in, not pass/fail. Binance.US ~4 bps is no longer bolded as a cost default; size-aware sensitivity ~14 bps BTC/ETH and ~18 bps SOL at $10k (fees.md) is stated on that row. Every A1 rank row and the A2/A3 lead-in repeat the 0.70% RT CEX / 2%-per-side DEX floor and the 2x hurdle (1.40% RT at the CEX floor).
- O2-2 / O1-2: OKX US and Crypto.com Exchange removed from the numbered A1 ranks (not fully measured, the Owner's jurisdiction-cleared book venues). Line 17 rewritten so Bitstamp and Crypto.com Exchange cannot be read as verified-for-the Owner's jurisdiction. Bitstamp jurisdiction status stays UNVERIFIED (O1-c, O3 context).
- O2-3: Official the Owner's jurisdiction Division language and the July 2026 Task Force Final Report are now cited with URLs and the 23:40:51 MST fetch time. "No license row" and "officially available" stay separate claims.
- O2-4: Uphold location wording corrected against the Nov 30, 2026 page: NY is in "do not offer services"; new accounts unavailable in Louisiana and listed US territories; "Georgia" on that list is the country, not the US state; the Owner's jurisdiction is not listed.
- O2-5: Swan first-$250 fee-free buys and Vault custody tier added from the official fees page.
- O2-6: Webull 1% marked "may vary depending on market conditions"; 200 bps RT is not a fixed cap.
- O2-7: Coinbase 1% / 1.875% corrected to simple-limit-order fees, not simple-buy (official help article).
- O2-8: Softened the "every simple buy app is 1-4% per side" headline; River/Strike recurring and Cash App $2,000+ can be zero commission, with a spread still possible.
- O2-9: Re-captured Bitstamp, OKX US, and Uphold numeric fee tables (timestamps and copies under `raw/research/sources/`). Crypto.com Exchange fee table was not re-captured (T&C 13.2(e)). PayPal/Venmo 300-440 bps noted as 2 x published fee only; official pages also charge an undisclosed spread. Stotz SSRN abstract 7540899 URL still resolves.
- O1-b: OKX US VIP9 −0.005/0.015 dropped. Live US fee page JSON and the official 2026 framework article (Group 1 −0.0075/0.0175) disagree; VIP9 is UNVERIFIED and unused. Regular 0.20/0.35 for BTC/ETH/SOL confirmed on both official sources.
- O3-1: Deribit marked off-limits for US use (ToS §2.4; Restricted Jurisdictions page updated 2026-10-06). Removed from "Best 5 for our use." No trading, accounts, or forward logger.
- O3-2: data.binance.vision marked off-limits for tradable tests, replacing "clear with Overseers first." Tradable tests use Coinbase, Kraken, or Binance.US only.

- 2026-12-03 23:51 MST Lead Brain (O2 re-check): replaced the "2x hurdle (1.40% RT at the CEX floor)" shorthand with the Kraken-primary 2x bar (>= 3.20% RT, amendment 1660d5a2). Backup .bak-235200.
