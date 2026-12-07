# Head-to-head: all-in cost by size, one-time vs monthly recurring, BTC/ETH/SOL, with the Owner's jurisdiction evidence

Written 2026-12-05 00:15 MST (America/Denver, box clock) by the Crypto Researcher, for the Owner via Lead Brain (t295u). Source entry: [SOURCES.md](SOURCES.md), section 1, "Head-to-head venue comparison" and "Swap sites head to head" (added first, 00:02 MST). Research only: no account, sign-up, sign-in, form, purchase, trade or message. No frozen/444 file touched. Global Binance and Deribit not used.

Builds on [2026-12-exchange-catalog.md](2026-12-exchange-catalog.md), [2026-12-exchange-catalog-addendum-20261204.md](2026-12-exchange-catalog-addendum-20261204.md) and [2026-12-fees-venues-subscriptions.md](2026-12-fees-venues-subscriptions.md). Data, scripts, raw pages and the Owner's jurisdiction attempts log are in [2026-12-exchange-head-to-head-data/](2026-12-exchange-head-to-head-data/) (sha256 list in SHA256SUMS.txt). Terms check for the new keyless sources: [2026-12-05-swap-quotes-gas-terms-check.md](2026-12-05-swap-quotes-gas-terms-check.md).

Wording rule (the Owner via Brain Architect, 00:10 MST): this file states facts and computed numbers only. It has no prefer/avoid/buy/skip lists and no venue verdicts.

## 1. How the numbers are built

- **All-in = trading fee + spread + deposit fee**, one side (a buy), on the stated assumptions. Withdrawal is shown separately, and as a second figure that adds one withdrawal a month.
- **Sizes:** $25, $100, $500, $1k, $5k, $10k. "One-time" is a single order by a new account (lowest volume tier). "Recurring" is one buy of that size each month, so volume tiers use that monthly amount, and a subscription (Kraken+, Coinbase One) is charged in full against that one monthly buy.
- **Spread labels:** measured (our own order-book data or a dated third-party measurement), published (the venue's own number or example), claim (third-party), or NOT MEASURED. **Where the spread is NOT MEASURED, the all-in figure is a fee-only lower bound and is shown with "≥".** No spread is guessed. One sensitivity column in the CSV applies a published or third-party estimate where one exists (PayPal/Venmo ~1% spread claim; Coinbase simple buy measured all-in 3.5% at $100 to $400, NYU Stern).
- **Order-book costs (one side):** Kraken BTC 2.07 bps, ETH 1.97 bps and Coinbase BTC 1.02 bps, ETH 1.14 bps (half the median spread plus median $10k slippage, 171 samples in backtests/_shared/spread_log.csv, Dec 3 22:10 to Dec 4 23:13 MST). Bitstamp BTC 2.4 / ETH 1.1 bps (catalog, highest of 10 global-book walks). Gemini BTC 9.4 / ETH 4.0 bps (catalog median). Binance.US BTC 4.7 / ETH 5.8 bps, background only (decisions items 14 to 16: never a cost source or deciding number). SOL book costs: NOT MEASURED anywhere.
- **Deposit fees:** most venues' ACH fee was not read. Those rows use $0 and carry the flag "ACH deposit fee not read". Card fees are listed but not added (all-in assumes ACH or cash balance).
- **Withdrawal to self-custody:** most venues publish "network-based" or were not read. Only Cash App (standard BTC withdrawal free) and Swan (BTC withdrawals free) publish $0. For the others the "incl. 1 withdrawal/month" column adds a **network-cost floor**, not the venue's fee: BTC $0.0639 (PublicNode estimatesmartfee 1.01 sat/vB x 141 vB at BTC $44,858) and ETH $0.0114 (PublicNode eth_gasPrice 0.387 gwei x 21,000 gas at ETH $1,403.08), 00:07 MST. Prices: CoinGecko, "Data by CoinGecko". SOL: NOT MEASURED. These are lower bounds; venue withdrawal fees are usually higher than the network cost.
- **Kraken Pro / Coinbase Advanced / Gemini ActiveTrader / Bitstamp / OKX US** are taker (market) orders. These order-book routes have no built-in recurring buy. A monthly buy there is a manual order each month, so they are listed separately from built-in recurring tools.
- Full grid (582 rows: 28 venue-products x sizes x modes x supported coins, all columns requested): [table1_cex_grid.csv](2026-12-exchange-head-to-head-data/table1_cex_grid.csv). Scripts: grid.py, lowest_cost.py (output lowest_cost.json), condensed.py.

## 2. Table 1 (condensed): BTC all-in % per size, "one-time / monthly recurring"

"–" means the mode doesn't exist for that product. "n/m" means not measured. "≥" means a fee-only lower bound (spread NOT MEASURED). Fee-based only. The ACH flag applies to most rows (see the CSV).

| Venue / product | jurisdiction | $25 | $100 | $500 | $1,000 | $5,000 | $10,000 |
|---|---|---|---|---|---|---|---|
| Kraken: Pro (taker, T1 one-time; steady tier recurring) | catalog (reused) | 0.82% / 0.82% | 0.82% / 0.82% | 0.82% / 0.82% | 0.82% / 0.82% | 0.82% / 0.62% | 0.82% / 0.40% |
| Kraken: app Instant Buy / Recurring | catalog (reused) | 2.47% / 2.47% | 2.47% / 2.47% | 2.47% / 2.47% | 2.47% / 2.47% | 2.47% / 2.47% | 2.47% / 2.47% |
| Kraken: Kraken+ ($4.99/mo) recurring | catalog (reused) | – / 21.43% | – / 6.46% | – / 2.47% | – / 1.97% | – / 1.57% | – / 1.52% |
| Coinbase: Advanced (taker, Intro one-time; steady tier recurring) | no official list; venue status per owner | 0.91% / 0.91% | 0.91% / 0.91% | 0.91% / 0.91% | 0.91% / 0.91% | 0.91% / 0.91% | 0.91% / 0.76% |
| Coinbase: simple buy / recurring (claims) | no official list; venue status per owner | 6.46% / 6.46% | 3.49% / 3.49% | 1.99% / 1.99% | 1.99% / 1.99% | 1.99% / 1.99% | 1.99% / 1.99% |
| Coinbase: Coinbase One Basic ($4.99/mo) recurring | no official list; venue status per owner | – / 20.46% | – / 5.49% | – / 1.50% | – / n/m | – / n/m | – / n/m |
| Gemini: ActiveTrader (taker) | official: names jurisdiction / all states | 1.29% / 1.29% | 1.29% / 1.29% | 1.29% / 1.29% | 1.29% / 1.29% | 1.29% / 1.29% | 1.29% / 0.89% |
| Gemini: Standard Instant / Recurring | official: names jurisdiction / all states | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% |
| Binance.US: Advanced (taker) - BACKGROUND ONLY | official: names jurisdiction / all states | 0.07% / 0.07% | 0.07% / 0.07% | 0.07% / 0.07% | 0.07% / 0.07% | 0.07% / 0.07% | 0.07% / 0.07% |
| Bitstamp: Bitstamp USA (taker) | official exclusion list omits jurisdiction | 0.42% / 0.42% | 0.42% / 0.42% | 0.42% / 0.42% | 0.42% / 0.42% | 0.42% / 0.42% | 0.42% / 0.42% |
| Robinhood: app (spread only) | official: names jurisdiction / all states | 0.96% / 0.96% | 0.96% / 0.96% | 0.96% / 0.96% | 0.96% / 0.96% | 0.96% / 0.96% | 0.96% / 0.96% |
| Cash App: market buy | terms: any US resident; no state list | 2.75% / – | 2.75% / – | 2.25% / – | 1.65% / – | 0.00% / – | 0.00% / – |
| Cash App: Auto Buy | terms: any US resident; no state list | – / 0.00% | – / 0.00% | – / 0.00% | – / 0.00% | – / 0.00% | – / 0.00% |
| PayPal: buy / recurring | terms: any US resident; no state list | ≥2.20% / ≥2.20% | ≥2.00% / ≥2.00% | ≥1.80% / ≥1.80% | ≥1.80% / ≥1.80% | ≥1.50% / ≥1.50% | ≥1.50% / ≥1.50% |
| Venmo: buy | official exclusion list omits jurisdiction | ≥2.20% / – | ≥2.00% / – | ≥1.80% / – | ≥1.80% / – | ≥1.50% / – | ≥1.50% / – |
| Uphold: buy (claims) | official exclusion list omits jurisdiction | 6.01% / – | 3.04% / – | 2.05% / – | 2.05% / – | 2.05% / – | 2.05% / – |
| River: buy / recurring | official exclusion list omits jurisdiction | ≥1.00% / ≥0.00% | ≥1.00% / ≥0.00% | ≥1.00% / ≥0.00% | ≥1.00% / ≥0.00% | ≥1.00% / ≥0.00% | ≥1.00% / ≥0.00% |
| Strike: buy / recurring | official: names jurisdiction / all states | 1.10% / 0.21% | 1.10% / 0.21% | 1.10% / 0.21% | 1.10% / 0.21% | 1.00% / 0.21% | 1.00% / 0.21% |
| Swan: buy / recurring | official: names jurisdiction / all states | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% |
| eToro: buy | official: names jurisdiction / all states | ≥1.00% / – | ≥1.00% / – | ≥1.00% / – | ≥1.00% / – | ≥1.00% / – | ≥1.00% / – |
| OKX US: spot (taker) | official exclusion list omits jurisdiction | ≥0.35% / ≥0.35% | ≥0.35% / ≥0.35% | ≥0.35% / ≥0.35% | ≥0.35% / ≥0.35% | ≥0.35% / ≥0.35% | ≥0.35% / ≥0.35% |
| Fidelity: buy | official: names jurisdiction / all states | ≥1.00% / – | ≥1.00% / – | ≥1.00% / – | ≥1.00% / – | ≥1.00% / – | ≥1.00% / – |
| Webull: buy (spread) | mixed official signals | 1.00% / – | 1.00% / – | 1.00% / – | 1.00% / – | 1.00% / – | 1.00% / – |
| Public: buy / recurring | official: names jurisdiction / all states | ≥2.76% / ≥1.25% | ≥1.69% / ≥1.25% | ≥1.26% / ≥1.25% | ≥1.25% / ≥1.25% | ≥1.25% / ≥1.25% | ≥1.25% / ≥1.25% |
| SoFi: buy / recurring | official: names jurisdiction / all states | 2.00% / 2.00% | 2.00% / 2.00% | 2.00% / 2.00% | 2.00% / 1.60% | 2.00% / 1.35% | 2.00% / 1.00% |
| Schwab: Schwab Crypto | official exclusion list omits jurisdiction | 0.75% / – | 0.75% / – | 0.75% / – | 0.75% / – | 0.75% / – | 0.75% / – |
| Crypto.com: app | official: names jurisdiction / all states | n/m / – | n/m / – | n/m / – | n/m / – | n/m / – | n/m / – |

Notes on the table:
- Kraken+ and Coinbase One include the full $4.99 subscription against one monthly buy, so they are high at small sizes. Coinbase One Basic waives fees only up to $500 a month; the rule above $500 was not read (n/m).
- Coinbase simple buy uses third-party fee claims (flat $0.99 to $2.99 under $200; 1.49% above $200, but another source says 2.99%) plus a ~0.50% spread claim. NYU Stern measured 3.5% to 4.2% all-in on $100 to $400 Coinbase buys.
- Cash App market buy uses the published spread maximum of 0.75% under $2k (the range is 0% to 0.75%). Its published fee and spread are both 0% from $2k up. Cash App Auto Buy publishes 0% fee and 0% spread. Cash App purchase limits: NOT MEASURED.
- Strike one-time uses 0.89% (0.79% from $5k, assuming the order counts toward the monthly tier) plus its published 0.21% spread target. Recurring is 0% after the first week, plus that spread.
- River recurring is 0% fee after the first week. Its spread is NOT MEASURED, so "≥0.00%" is a lower bound. River's true recurring cost could be above or below Strike's 0.21%.
- Robinhood's 0.96% is Robinhood's own published example spread (Jun 15, 2026), not a measurement.
- Bitstamp uses the under-$10k taker rate at $10k, because the schedule says "above $10K" for the lower rate.

**ETH differences.** Bitstamp 0.41%, Kraken Pro 0.82% (0.40% steady tier at $10k/month), Coinbase Advanced 0.91% (0.76% at $10k/month), Gemini ActiveTrader 1.24%, Robinhood 0.96%. Cash App, Strike, River and Swan are BTC only. PayPal/Venmo, SoFi, Public and Schwab use the same fee schedules as BTC.

**SOL differences.** No SOL order-book cost was measured, so Kraken Pro, Coinbase Advanced and OKX US SOL figures are fee-only lower bounds (≥0.80%, ≥0.90%, ≥0.35%). SOL is listed at Kraken, Coinbase, Robinhood, OKX US, Fidelity, Webull, SoFi, Schwab and PayPal/Venmo. Gemini, Bitstamp and Public SOL: not verified.

## 3. Lowest computed all-in cost at each size (on these assumptions)

Two columns: across all venues in the grid, and across venues whose own official pages name the Owner's jurisdiction (or "all states"), or whose official exclusion list omits the Owner's jurisdiction, plus Kraken (catalog, reused). Rows with a NOT MEASURED spread (lower bounds) are not ranked; they are listed when their lower bound sits below the computed lowest. Binance.US is not ranked (background only).

### BTC
| Size | One-time, all venues | One-time, jurisdiction official evidence | Built-in recurring, all venues | Built-in recurring, jurisdiction official evidence | Lowest manual monthly order (no built-in recurring) |
|---|---|---|---|---|---|
| $25 | Bitstamp USA taker 0.42% ($0.11) | Bitstamp USA taker 0.42% | Cash App Auto Buy 0.00% | Strike recurring 0.21% ($0.05) | Bitstamp 0.42% |
| $100 | Bitstamp 0.42% ($0.42) | Bitstamp 0.42% | Cash App Auto Buy 0.00% | Strike 0.21% ($0.21) | Bitstamp 0.42% |
| $500 | Bitstamp 0.42% ($2.12) | Bitstamp 0.42% | Cash App Auto Buy 0.00% | Strike 0.21% ($1.05) | Bitstamp 0.42% |
| $1,000 | Bitstamp 0.42% ($4.24) | Bitstamp 0.42% | Cash App Auto Buy 0.00% | Strike 0.21% ($2.10) | Bitstamp 0.42% |
| $5,000 | Cash App market buy 0.00% (published 0% fee and 0% spread from $2k) | Bitstamp 0.42% ($21.20) | Cash App Auto Buy 0.00% | Strike 0.21% ($10.50) | Bitstamp 0.42% |
| $10,000 | Cash App market buy 0.00% | Bitstamp 0.42% ($42.40) | Cash App Auto Buy 0.00% | Strike 0.21% ($21.00) | Kraken Pro 0.40% (steady $10k/month tier; Bitstamp 0.42%) |

Lower bounds below the computed lowest: OKX US taker ≥0.35% one-time at every size (spread NOT MEASURED). River recurring ≥0.00% (spread NOT MEASURED) against Strike's 0.21%.

Cash App's the Owner's jurisdiction evidence is terms-only: its terms accept any US resident and publish no state list (section 6).

### ETH (no ETH-capable venue in the grid has a built-in recurring buy priced lower than Robinhood)
- One-time, every size: Bitstamp USA taker 0.41% (jurisdiction: official exclusion list omits jurisdiction). OKX US ≥0.35% is a lower bound.
- Built-in recurring, every size: Robinhood 0.96% (published example spread; jurisdiction: official, all states). SoFi reaches 1.00% at $10k/month.
- Manual monthly order: Bitstamp 0.41% up to $5k; Kraken Pro 0.40% at $10k/month.

### SOL
- One-time, every size: Schwab Crypto 0.75% (published 0.75% fee, zero spread; jurisdiction: official exclusion list omits jurisdiction). Lower bounds below it: OKX US ≥0.35%.
- Built-in recurring, every size: Robinhood 0.96%. Lower bounds below it: OKX US ≥0.35%, Kraken Pro ≥0.80% and Coinbase Advanced ≥0.90% (manual orders).

## 4. Table 2: swap sites (Jupiter not included)

Jupiter's Terms state it does not interact with US wallets; it is not included in this comparison (see [2026-12-04-jupiter-terms-check.md](2026-12-04-jupiter-terms-check.md)).

**Team rule used for every swap figure: cost per side = max(measured, 2%).** Measured costs below 2% therefore show as 2%.

Measured quotes (Ethereum mainnet, USDC to ETH/WETH and USDC to WBTC, keyless APIs, 2026-12-05 00:07:24 to 00:08:00 MST; gas 0.387 gwei from PublicNode eth_gasPrice at 00:07:24 MST). File: [table2_swap_quotes.csv](2026-12-exchange-head-to-head-data/table2_swap_quotes.csv), raw [swap_quotes.json](2026-12-exchange-head-to-head-data/swap_quotes.json).

| Venue | Fee model | Measured at $100 / $1k / $10k | Price impact, $100 to $10k | Cost per side under the 2% rule | US / notes |
|---|---|---|---|---|---|
| ParaSwap / Velora | Quote is net of DEX fees; gas paid separately | Gas $0.10 / $0.16 / $0.41 (0.10% / 0.016% / 0.004%) | ETH +0.017%, WBTC −0.037% | 2% | Terms: personal, non-commercial use; US not excluded by name |
| CoW Swap | 0.02% + quote-improvement fee (claim); quote includes network fee | Fee $0.19 / $0.32 / $1.22 for ETH (0.19% / 0.03% / 0.01%); $0.10 / $0.29 / $0.21 for WBTC | ETH +0.011%, WBTC −0.021% | 2% | US not excluded by name in the interface terms |
| Uniswap | $0 interface fee since Dec 27, 2025; pool fees 0.01/0.05/0.30/1% | NOT MEASURED (Trading API needs a key). ParaSwap's $1k and $10k WBTC routes used Uniswap v3 pools | NOT MEASURED | 2% | |
| 1inch | No interface fee; infrastructure fee 0 to 5 / 0 to 30 bps (claim) | NOT MEASURED (key needed) | NOT MEASURED | 2% | US allowed (official, catalog) |
| Matcha / 0x | 0.25% (0% stable to stable) | NOT MEASURED (key needed) | NOT MEASURED | 2% | |
| Changelly | 0.25% floating (claim) | NOT MEASURED | NOT MEASURED | 2% | US restricted (claim, catalog) |
| SimpleSwap | Fee built into the rate | NOT MEASURED | NOT MEASURED | 2% | |
| ChangeNOW | Fee built into the rate | NOT MEASURED | NOT MEASURED | 2% | US users need KYC via ChangeNOW Pro; Pro terms list the Owner's jurisdiction (catalog) |

Facts about the measurement: against the CoinGecko snapshot the quotes came out −0.08% to −0.41% (that is, slightly better than the reference). That gap is timing and a WBTC/BTC reference mismatch, not a negative cost. So the measured costs above use gas/fee and size impact only. Both DEX routes start from USDC already on chain; getting it there costs a Table 1 buy plus a withdrawal.

## 5. the Owner's jurisdiction: official evidence (by venue)

Context: the Owner's jurisdiction does not regulate money transmitters (the Owner's jurisdiction Division of Banking and Financial Institutions, doa.mt.gov/bfid, catalog). So the absence of a jurisdiction row on a licence page or in NMLS says nothing either way. Every attempt is in [jurisdiction_attempts_log.csv](2026-12-exchange-head-to-head-data/jurisdiction_attempts_log.csv) (59 rows: route, URL, time MST, result).

| Venue | Evidence class | What the official source says (date) | Route that gave it |
|---|---|---|---|
| Bitstamp (Bitstamp by Robinhood / Bitstamp USA) | Official exclusion list omits jurisdiction | FAQ "Which countries is the Bitstamp by Robinhood app available in?": "United States (excluding Hawaii & Nevada)" (iOS); "United States (except Hawaii & Nevada)" (Android). Firecrawl cache dated Dec 3, 2026 12:21 MST. A second FAQ says app buy/sell is disabled "for users in certain regions" without naming them. | bitstamp.net/faq via Firecrawl (plain fetch and the Wayback copy were JS shells) |
| Schwab Crypto | Official exclusion list omits jurisdiction | schwab.com/cryptocurrency/trade-crypto FAQ: "Accounts are not currently available to residents of New York or Louisiana, residents of U.S. territories". Risk Disclosure (October 2026): "Residents of New York, Louisiana, and U.S. territories are not currently eligible to participate." | official FAQ + disclosure PDF (curl) |
| OKX US | Official exclusion list omits jurisdiction | US Licenses page (updated Sep 15, 2026): "OKX INC. does not provide services to residents of the following states and territories at this time: New York, American Samoa, Guam, Northern Mariana Islands, and the U.S. Virgin Islands." the Owner's jurisdiction has no licence row (jurisdiction does not license). | okx.com/en-us/help/us-licenses (curl) |
| Uphold | Official exclusion list omits jurisdiction | "Is my location supported?" (updated Nov 30, 2026): US entries are "New York (U.S.)" (no service) and "Louisiana state (U.S.)" (no new accounts). | support.uphold.com (curl 403; text from the search index extract) |
| Venmo | Official exclusion list omits jurisdiction | "not available in Hawaii and where prohibited by law" | help.venmo.com |
| River | Official exclusion list omits jurisdiction | "We support every US state except: Nevada, New York" (Apr 12, 2026) | addendum (reused) |
| SoFi | Official: 50 states + DC | "within the 50 United States, including the District of Columbia" | support.sofi.com |
| Public | Official (provider list names jurisdiction) | zerohash "Permitted United States Jurisdictions" lists the Owner's jurisdiction; Public crypto runs on zerohash for customers physically in the US | docs.zerohash.com |
| Cash App | Terms: any US resident; no state list | ToS (Dec 1, 2026): "You must be a resident of the United States"; "Certain features ... may only be available in certain states". Bitcoin disclosures: "Virtual currency services are not licensable activity in all U.S. states and territories." No excluded state named. | cash.app ToS + disclosures (curl). NMLS 403; sign-up is app-only (cash.app/account 403); Wayback has disclosures only |
| PayPal | Terms: any US resident; no state list | Crypto T&C (May 19, 2026): "must be a resident of the United States or one of its territories". The 2023 version excluded Hawaii; the current text read names no state. | paypal.com legalhub (WebFetch; curl 403 today) |
| Coinbase | No official state list; venue status per owner | User Agreement (Oct 21, 2026): "at least 18 years old, and reside in the United States". Licences page has no jurisdiction row (expected). Staking page restricts only CA/MD/WI (staking, not accounts). | coinbase.com legal + help (curl/WebFetch); sign-up page 403 |
| Webull | Mixed official signals | Help: crypto executed and held by Coinbase for US customers outside NY/Guam/NMI. Webull Pay licences page has no jurisdiction row (expected). ABA article: "operates in 47 states" (claim). | webull help + licences page |
| Strike, Swan, eToro, Fidelity, Gemini, Robinhood, Crypto.com, Binance.US | Official (catalog, reused) | See catalog | catalog |
| Kraken | Catalog/fees study (reused) | See fees study | reused |

Routes that settled nothing (each logged):
- **NMLS Consumer Access:** HTTP 403 bot block on the home and entity pages. Its search needs terms acceptance and a captcha, so it was not pursued.
- **FinCEN MSB search:** www.fincen.gov redirects to msb.fincen.gov, which refused a TLS connection from the box. The search is a form, so it was not submitted (rules).
- **the Owner's jurisdiction BFID:** doa.mt.gov refused TLS today. The catalog quote from Dec 4 is reused, and banking.mt.gov FAQ pages hold no venue lists.
- **Read-only sign-up pages and JS bundles:** OKX US, Uphold, Webull and Public loaded (15, 4, 15 and 15 bundles scanned), with 0 "the Owner's jurisdiction" strings; the state lists load at runtime. Coinbase and Cash App returned 403. Bitstamp onboarding is a 212-byte shell. Nothing was entered or submitted.
- **web.archive.org:** the Bitstamp FAQ and legal snapshots (Oct 31 / Nov 3, 2026) are JS shells, and the OKX and Uphold US pages are not archived.

What would settle the terms-only and mixed cases (Cash App, PayPal, Coinbase, Webull): The Owner opens each app's sign-up or state selector and reads whether the Owner's jurisdiction is offered (read-only, no submission), or asks each venue's support in writing for a the Owner's jurisdiction answer.

## 6. the Owner's jurisdiction: ANECDOTAL (does not change section 5)

- Reddit r/Bitcoin, u/Nutsnbolts12345, Sep 4, 2019 (02:11 MDT; 7 years old): https://www.reddit.com/r/Bitcoin/comments/czhxbq/buying_btc_in_jurisdiction/ said: "recently I moved to the Owner's jurisdiction and I'm running in to an issue with sites like CoinBase not allowing me to connect a bank account or my new visa ... Coin Mama I read doesn't do business with people in my state". It is a single post that predates current terms, and the cause was not stated.
- **X:** two searches (00:05 to 00:06 MST, x tools search_posts_all, last 30 days index) returned no post by a the Owner's jurisdiction user about signing up for or being blocked by Cash App, Bitstamp, Coinbase, OKX, Uphold, PayPal, Venmo or Webull. The results were unrelated (politics, donations, a podcast).
- **Reddit JSON** (old.reddit.com and www.reddit.com search.json): 302 to login / 403 from the box. Search-engine snippets found only the 2019 post.
- Aggregator sites (cryptobystate, tradinglookup, coinchoose, trade-reclaim) are third-party claims, not anecdotes. They disagree on Coinbase and OKX US for the Owner's jurisdiction (for example cryptobystate lists the Owner's jurisdiction as "unverified" for Coinbase).

## 7. NOT MEASURED

- Spreads: Gemini Standard, PayPal/Venmo, River, Swan, eToro, Fidelity, Public/zerohash, OKX US, Crypto.com app (everything), Binance.US Auto-Buy, and all SOL order books. Kraken app spread above $400 orders and for recurring buys.
- Deposit (ACH) fees for most venues (flagged per row). Withdrawal fees in dollars for every venue except Cash App and Swan (only network floors given). SOL network cost.
- Cash App purchase limits. Coinbase One fee rule above $500/month. Strike tier counting rule. Bitstamp recurring-buy support. Uphold, eToro and Crypto.com full coin lists.
- Swap quotes for Uniswap, 1inch, 0x/Matcha, Changelly, SimpleSwap and ChangeNOW (key or account needed), and swaps on chains other than Ethereum.
- Official the Owner's jurisdiction answer for Cash App, PayPal, Coinbase and Webull.

## 8. Firecrawl log (this task)

| Time (MST) | URL | Result | Credits |
|---|---|---|---|
| ~00:05 | https://www.bitstamp.net/faq/ | 200, FAQ index (cache miss) | 1 |
| ~00:06 | https://www.bitstamp.net/faq/which-countries-is-the-bitstamp-by-robinhood-app-available-in | 200, US except HI & NV (cache hit, Dec 3) | 1 |
| ~00:06 | https://www.bitstamp.net/faq/buy-and-sell-options-are-not-available-in-my-region-why-is-that/ | 200, regions not named | 1 |

The scrape metadata reports 3 credits. The account counter still read 385 of 1,000 remaining at 00:12 MST (period Nov 25 22:11 MST to Dec 25 22:11 MST), so the counter appears to lag.

## 9. Risks of using these numbers
- Spreads move. Every book cost here is a snapshot or a one-day median. App spreads (Kraken app, Robinhood example, Cash App range) can be wider in fast markets.
- Several inputs are third-party claims (Coinbase simple-buy fees, Uphold spread, the Gemini convenience fee) and are labelled as such in the CSV.
- Published "0%" products (Cash App Auto Buy, River/Strike recurring after week 1) can change terms. The figures are as read on the dates given.
