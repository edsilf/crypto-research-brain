# Fees, venues and subscriptions: does Kraken+ beat the alternatives for recurring buys?

Written 2026-12-04 23:35 MST (America/Denver, box clock) by Crypto Researcher, for the Owner via Lead Brain. Research only: no account, no sign-in, no purchase, no trade, no Firecrawl, no frozen file touched. Authority: decisions.md, 2026-12-04 23:27 MST (the Owner approves the "Fees, venues and subscriptions" category). Source entry: [SOURCES.md](SOURCES.md), section 1 "Kraken+ subscription vs fee venues for recurring buys" (added first, 23:33 MST). Raw pages, the PDF, order-book snapshots and the model script are in [2026-12-fees-venues-subscriptions-data/](2026-12-fees-venues-subscriptions-data/) (sha256 list in SHA256SUMS.txt there).

Asset: BTC (ETH notes where cheap). Buying only, one side. Funding assumed from a bank (ACH) or cash balance, no card (card adds fees; see assumptions).

## 1. Summary (plain words)

- **Kraken+ saves money only against the plain Kraken app, and only above about $500 a month.** It removes the app's 1% fee but costs $4.99 a month ($4.17 a month on the annual plan). Break-even against the app is about $499 a month (monthly plan) or about $417 a month (annual plan), because 1% of that equals the subscription. Below that, the subscription costs more than the fee it removes.
- **Kraken+ does not beat Kraken Pro at any size we modelled.** Pro's 0.40% maker / 0.80% taker is a small fraction of the app's hidden spread. The app spread is the swing factor: the only measurement found puts it near 1.5% per buy for BTC, which makes Kraken+ about 1.5% (central) to 2.0% (high) all-in even at $10,000 a month, against 0.22% to 0.80% on Pro. Kraken+ would only win if the app spread were below roughly 0.4% (details in section 5), and nothing we found supports a spread that low.
- **Cheapest on fees alone: Binance.US Advanced (0% maker / 0.02% taker), then Kraken Pro, then Coinbase Advanced.** The Binance.US number is a lower bound, because we did not measure its order book or its Auto-Buy/instant-buy spread (NOT MEASURED).
- **Coinbase simple buy is the most expensive route at small sizes** (flat fees of $0.99 to $2.99 per buy on small orders, per third-party reports; Coinbase's own page publishes no numbers). Coinbase One Basic ($4.99 a month) waives fees only on the first $500 a month; the Preferred plan ($29.99 a month) covers $10,000 a month but only pays off at about $5,000 a month and up.
- **Hands-off recurring buys on Pro or Advanced are not native.** On Pro/Advanced each buy is a manual limit or market order (maker needs a resting limit order that may not fill). The in-app recurring tools are the app routes (Kraken app, Coinbase simple buy, Binance.US Auto-Buy). Automating Pro/Advanced via API would be trading and was not explored.
- **Cost-basis effect on the team's CEX costs: none to any frozen file.** See section 8.

## 2. Verified fees (read today, 2026-12-04, MST)

| Venue / plan | Verified fee | Source (fetched) | Notes |
|---|---|---|---|
| Kraken app (Instant Buy/Sell, recurring) | **1%** on instant and recurring trades; 1.5% on custom orders; "small instant trades carry a fee of up to $2 instead of the 1% fee"; 3% on Convert Small Balances below minimum order size; spread inside the price, size not published; "the spread is higher when you buy cryptocurrency from a post" | https://www.kraken.com/app/fees, 2026-12-04 23:28 MST | Payment fees depend on method (card, Apple/Google Pay, ACH, balance). The "$2 instead of 1%" wording is ambiguous (see NOT MEASURED). |
| Kraken+ | **$4.99/month or $49.99/year**; 0% trading fee on Buy/Sell/Convert/Custom/Recurring up to **$10,000/month** of volume; spreads and payment/card fees still apply; excludes Kraken Pro spot/futures/API/OTC; monthly billing and the 30-day free trial are app-only (web = annual only); allowance resets at every renewal; "Once your monthly trading volume exceeds $10,000 ... standard trading fees will apply to any volume beyond this threshold. If a single trade pushes your total trading volume over $10,000, only the portion exceeding this limit will be subject to fees." | https://www.kraken.com/app/kraken-plus (2026-12-04 23:28 MST); https://support.kraken.com/articles/kraken-faq-subscription-service-overview (last updated Sep 17, 2026, read 2026-12-04 23:3x MST); https://support.kraken.com/articles/kraken-subscription-service-benefits (last updated Nov 25, 2026) | Volume counts Buy, Sell and Convert together. Non-fee perks (boosted stablecoin rates up to 4.5% on USDG/4% USDC, airdrops, Koinly report, faster support) are not valued here. |
| Kraken Pro (new account, Tier 1) | **0.40% maker / 0.80% taker** (spot, 0 to $2.5K 30-day volume). Tier 2 ($2.5K+): 0.30% / 0.60%. Tier 3 ($10K+ spot, or $20K+ assets): 0.22% / 0.38%. Tier 4 ($25K+): 0.20% / 0.35%. | https://www.kraken.com/pro/fees, 2026-12-04 23:28 MST (https://www.kraken.com/features/fee-schedule returns the same page as /app/fees, not the Pro table) | "Kraken Pro is free with no subscription fee." Discounted pairs (-0.02%) do not include BTC/USD or ETH/USD (see fees.md section 1.1). Tiers use 30-day volume, so a new account starts at Tier 1. |
| Binance.US Advanced (Spot) | **0% maker / 0.02% taker** on all pairs except Tier 0 (currently BNB/USD only: 0% / 0.01%); taker drops to 0.01% only at $500M+ 30-day volume; "Fees subject to change." Buy/Sell/Convert and Auto-Buy instead use a spread built into the price (not published). | https://www.binance.us/fees, 2026-12-04 23:30:27 MST (HTTP 200, 211,197 bytes, same size as the 22:25:55 MST snapshot); existing file backtests/_shared/fees/BINANCEUS-FEES.md (BUS_BASE_TAKER_PCT 0.02%) agrees; Auto-Buy: https://support.binance.us/en/articles/9842926-auto-buy-recurring-buy-faqs (Oct 20, 2026): ACH or USD balance only | **the Owner's jurisdiction is on the supported-states list** (https://support.binance.us/en/articles/9842798-list-of-supported-and-unsupported-states-and-regions, read 2026-12-04 23:30 MST; the page text did not carry a visible update date). Advanced rates do not apply to the instant-buy/Auto-Buy screens. |
| Coinbase Advanced (US) | Intro **0.50% maker / 0.90% taker** (30-day volume $0 to $10K). Advanced 1 ($10K): 0.35% / 0.75%. Advanced 2 ($50K): 0.15% / 0.30%. "Fee level criteria are subject to change." No spread (order book). | https://www.coinbase.com/advanced-vip, 2026-12-04 23:28 MST; matches fees.md section 3.1 and venue tier per owner | Intro numbers changed Sep 16, 2026 (blog, in fees.md). Older 0.60%/1.20% is stale. |
| Coinbase simple buy / recurring | Coinbase's own page publishes **no percentage**: "fees ... are calculated at the time you place your order"; spread included, amount not stated; simple limit orders carry a separate **1%** execution fee; "may also charge a 1.875% Coinbase fee (varies by payment method)." | https://help.coinbase.com/en/coinbase/trading-and-funding/pricing-and-fees/fees (read by WebFetch 2026-12-04 ~23:30 MST; curl got HTTP 403) | The numbers in the model (spread ~0.50%, flat $0.99/$1.49/$1.99/$2.99 under $200, about 1.49% bank-funded above $200, about 3.99% by debit card) are third-party **claims**: WalletGrower (2026), altrookie (figures as of 2026-10-05), Wealthvieu (updated Sep 16, 2026). One source (CryptoRyancy, Mar 27, 2026, updated Apr 2026) says about 2.99% over $200: the sources conflict. |
| Coinbase One | **Basic $4.99/month or $49.99/year**: zero trading fees up to **$500/month**; **Preferred $29.99/month ($359.88/yr)**: up to **$10,000/month**, plus 25% back on Advanced spot fees up to 100 USDC/month; **Premium $299.99/month**: unlimited. "(a spread applies)"; "Trading volume limits may apply"; zero-fee benefit does not cover the 1% simple limit-order fee. Page also showed "20% off your first year on annual plans. Ends Dec 15." | https://www.coinbase.com/one, 2026-12-04 23:28 MST; help page above for the limit-order carve-out; the $500 cap is also in the NYU Stern paper footnote (Sept 2026 draft) | Comparable to Kraken+, with a much lower free-fee cap on the $4.99 plan. |

## 3. Assumptions

1. **Recurring buys per month:** default weekly = **4.33 buys a month** (each buy = monthly total / 4.33). Flat per-buy fees matter for Coinbase simple buy, so a sensitivity table follows (monthly = 1, weekly = 4.33, daily = 30.4).
2. **Spread range for the Kraken app (one side, per buy):** low 0.50%, central 1.50%, high 2.00% (section 5). The Kraken 1% fee is added on top for A1 only.
3. **Coinbase simple-buy spread:** 0.50% (third-party claim). Fees as in section 2 (bank-funded, third-party claims). This route is labelled CLAIM-BASED throughout.
4. **Pro/Advanced maker vs taker:** Both shown. Taker = a market order, always fills, pays the order-book spread/slippage. Maker = a resting limit order: cheaper fee, no spread crossed, but it may fill late or not at all, may require manual re-entry each week, and fills are not guaranteed; the model sets book cost to 0 for maker and ignores non-fill and adverse-selection costs (NOT MEASURED).
5. **Order-book cost for Kraken Pro taker:** low 0.02 bps / central 2.1 bps / high 8.1 bps per buy (BTC), derived in section 5. Central is used in the tables; it is under 0.03% and does not change any ranking. Coinbase Advanced book cost is set to 0 in the table (measured about 0 to 0.8 bps at $10K median in today's snapshots; see section 5), and Binance.US book cost is NOT MEASURED (fee only, lower bound).
6. **Tier by volume (steady state):** B3/B4 and E1/E2 use the tier the monthly volume earns on a 30-day trailing basis: Kraken Tier 2 at $5,000 (0.30%/0.60%), Tier 3 at $10,000 (0.22%/0.38%, borderline at exactly $10K+); Coinbase Advanced 1 at $10,000 (0.35%/0.75%). The first month of a new account is Tier 1 / Intro (B1/B2 and the Intro rate show that case). At $1,000 and below, Tier 1 / Intro applies in every month.
7. **Subscriptions:** monthly plan = $4.99 a month; annual plan = $49.99 / 12 = $4.17 a month. The free 30-day trial (new subscribers, app) is ignored. Coinbase One Basic: zero fee up to $500 a month of volume; volume above that is charged the third-party-claimed 1.49% fee (a flat-fee mix is ignored); Preferred $29.99.
8. **Kraken+ above $10,000:** only the excess is charged 1%. Example: $15,000 a month, central spread = $4.99 + $50.00 (1% of the $5,000 excess) + $225.00 spread = $279.99, or 1.87%. Sells and Convert count toward the $10,000.
9. **Effective % = total monthly cost / monthly dollars bought.** Fees are treated as a percent of the order amount (not backed out of it). Network/withdrawal fees, taxes and price movement are excluded. Card funding is excluded (Kraken card/debit deposit: $0.25 + 3.75% per fees.md section 1.3; Coinbase card about 3.99%, third-party claim).
10. **No native Pro/Advanced recurring order was found** in the sources read; "NOT VERIFIED" whether Pro has one. API automation would be trading and is not assessed.

## 4. Cost tables (weekly buys, 4.33 a month, BTC)

### 4.1 Effective % of money bought, CENTRAL case

| Route | $100 | $250 | $500 | $1,000 | $5,000 | $10,000 |
|---|---:|---:|---:|---:|---:|---:|
| A1. Kraken app (1% + spread), no subscription | 2.50% | 2.50% | 2.50% | 2.50% | 2.50% | 2.50% |
| A2. Kraken+ monthly ($4.99/mo) + spread | 6.49% | 3.50% | 2.50% | 2.00% | 1.60% | 1.55% |
| A3. Kraken+ annual ($49.99/yr = $4.17/mo) + spread | 5.67% | 3.17% | 2.33% | 1.92% | 1.58% | 1.54% |
| B1. Kraken Pro taker, Tier 1 (0.80%) + book cost | 0.82% | 0.82% | 0.82% | 0.82% | 0.82% | 0.82% |
| B2. Kraken Pro maker, Tier 1 (0.40%) | 0.40% | 0.40% | 0.40% | 0.40% | 0.40% | 0.40% |
| B3. Kraken Pro taker, tier earned by that volume | 0.82% | 0.82% | 0.82% | 0.82% | 0.62% | 0.40% |
| B4. Kraken Pro maker, tier earned by that volume | 0.40% | 0.40% | 0.40% | 0.40% | 0.30% | 0.22% |
| C1. Binance.US Advanced taker (0.02%), fee only (LOWER BOUND) | 0.02% | 0.02% | 0.02% | 0.02% | 0.02% | 0.02% |
| C2. Binance.US Advanced maker (0%), fee only (LOWER BOUND) | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| D1. Coinbase simple buy, bank-funded (claim fees + 0.50% spread claim) | 6.95% | 5.68% | 3.09% | 1.99% | 1.99% | 1.99% |
| D2. Coinbase One Basic ($4.99/mo) + simple buy | 5.49% | 2.50% | 1.50% | 1.74% | 1.94% | 1.97% |
| D3. Coinbase One Preferred ($29.99/mo) + spread | 30.49% | 12.50% | 6.50% | 3.50% | 1.10% | 0.80% |
| E1. Coinbase Advanced taker (Intro 0.90%; Adv 1 0.75% at $10k) | 0.90% | 0.90% | 0.90% | 0.90% | 0.90% | 0.75% |
| E2. Coinbase Advanced maker (Intro 0.50%; Adv 1 0.35% at $10k) | 0.50% | 0.50% | 0.50% | 0.50% | 0.50% | 0.35% |

Reading guide: A1 to A3 and D1 to D2 use the central Kraken app spread (1.50%) or the Coinbase 0.50% claim. Rows C1 and C2 are fee-only lower bounds (book and instant-buy spread NOT MEASURED).

### 4.2 Total monthly cost in dollars, CENTRAL case

| Route | $100 | $250 | $500 | $1,000 | $5,000 | $10,000 |
|---|---:|---:|---:|---:|---:|---:|
| A1. Kraken app (1% + spread), no subscription | $2.50 | $6.25 | $12.50 | $25.00 | $125.00 | $250.00 |
| A2. Kraken+ monthly ($4.99/mo) + spread | $6.49 | $8.74 | $12.49 | $19.99 | $79.99 | $154.99 |
| A3. Kraken+ annual ($49.99/yr = $4.17/mo) + spread | $5.67 | $7.92 | $11.67 | $19.17 | $79.17 | $154.17 |
| B1. Kraken Pro taker, Tier 1 (0.80%) + book cost | $0.82 | $2.05 | $4.11 | $8.21 | $41.05 | $82.10 |
| B2. Kraken Pro maker, Tier 1 (0.40%) | $0.40 | $1.00 | $2.00 | $4.00 | $20.00 | $40.00 |
| B3. Kraken Pro taker, tier earned by that volume | $0.82 | $2.05 | $4.11 | $8.21 | $31.05 | $40.10 |
| B4. Kraken Pro maker, tier earned by that volume | $0.40 | $1.00 | $2.00 | $4.00 | $15.00 | $22.00 |
| C1. Binance.US Advanced taker (0.02%), fee only (LOWER BOUND) | $0.02 | $0.05 | $0.10 | $0.20 | $1.00 | $2.00 |
| C2. Binance.US Advanced maker (0%), fee only (LOWER BOUND) | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| D1. Coinbase simple buy, bank-funded (claim fees + 0.50% spread claim) | $6.95 | $14.20 | $15.45 | $19.90 | $99.50 | $199.00 |
| D2. Coinbase One Basic ($4.99/mo) + simple buy | $5.49 | $6.24 | $7.49 | $17.44 | $97.04 | $196.54 |
| D3. Coinbase One Preferred ($29.99/mo) + spread | $30.49 | $31.24 | $32.49 | $34.99 | $54.99 | $79.99 |
| E1. Coinbase Advanced taker (Intro 0.90%; Adv 1 0.75% at $10k) | $0.90 | $2.25 | $4.50 | $9.00 | $45.00 | $75.00 |
| E2. Coinbase Advanced maker (Intro 0.50%; Adv 1 0.35% at $10k) | $0.50 | $1.25 | $2.50 | $5.00 | $25.00 | $35.00 |

### 4.3 Kraken app and Kraken+ across the spread range, and Coinbase simple high case (effective %)

| Route | $100 | $250 | $500 | $1,000 | $5,000 | $10,000 |
|---|---:|---:|---:|---:|---:|---:|
| A1 low spread (0.50%) | 1.50% | 1.50% | 1.50% | 1.50% | 1.50% | 1.50% |
| A1 high spread (2.00%) | 3.00% | 3.00% | 3.00% | 3.00% | 3.00% | 3.00% |
| A2 low spread (0.50%) | 5.49% | 2.50% | 1.50% | 1.00% | 0.60% | 0.55% |
| A2 high spread (2.00%) | 6.99% | 4.00% | 3.00% | 2.50% | 2.10% | 2.05% |
| A3 low spread (0.50%) | 4.67% | 2.17% | 1.33% | 0.92% | 0.58% | 0.54% |
| A3 high spread (2.00%) | 6.17% | 3.67% | 2.83% | 2.42% | 2.08% | 2.04% |
| D1 high (fee 2.99% on buys over $200, claim) | 6.95% | 5.68% | 3.09% | 3.49% | 3.49% | 3.49% |

Sensitivity to the spread: every 0.50 percentage-point change in the app spread moves A1, A2 and A3 by the same 0.50 points at every size, so the subscription-vs-app gap does not depend on the spread. The Kraken+ vs Pro gap does (section 5).

### 4.4 Sensitivity to the number of buys per month (flat fees)

Coinbase simple buy, bank-funded, claim fees plus 0.50% spread, effective %:

| Buys a month | $100 | $250 | $500 | $1,000 | $5,000 | $10,000 |
|---|---:|---:|---:|---:|---:|---:|
| 1 (monthly) | 3.49% | 1.99% | 1.99% | 1.99% | 1.99% | 1.99% |
| 4.33 (weekly) | 6.95% | 5.68% | 3.09% | 1.99% | 1.99% | 1.99% |
| 30.4 (daily) | 30.60% | 12.54% | 9.56% | 6.55% | 2.32% | 1.99% |

Kraken app: the page says "small instant trades carry a fee of up to $2 instead of the 1% fee." If a flat $2 per buy applied to buys under about $200 (one reading of that sentence; the threshold and whether recurring buys count are NOT MEASURED), the central-case effective % would be 3.50% / 2.50% / 2.50% / 2.50% / 2.50% / 2.50% for monthly buys, 10.16% / 4.96% / 3.23% / 2.50% / 2.50% / 2.50% weekly, and 62.3% / 25.8% / 13.7% / 7.6% / 2.7% / 2.5% daily, across the six sizes. Kraken+ waives all of these, so more buys a month favors Kraken+ over the app. Kraken Pro, Binance.US Advanced and Coinbase Advanced charge percentages, so the number of buys does not change their effective %.

ETH: the central-case app spread for ETH is higher (measured 1.94%, section 5), so A1 to A3 rise by about 0.44 points. Pro/Advanced fee rows are unchanged; the book cost for ETH is measured at about 1 to 2 bps (section 5), still tiny. Rankings are unchanged.

## 5. Kraken app spread estimate (the key unknown)

**Result: low 0.50% / central 1.50% / high 2.00% per buy, one side, BTC.** Kraken does not publish a figure. The central value and the high end rest on one measurement and one third-party test; the low end is a claim-only floor with no measurement behind it.

| # | Source (date) | Evidence class | What it says |
|---|---|---|---|
| 1 | Rösch, Shohfi, Stanco, Walz, "The Actual Cost of Retail Crypto," NYU Stern Microstructure Meeting program paper, first draft Mar 2026, this draft Sep 2026: https://pages.stern.nyu.edu/jhasbrou/SternMicroMtg/SternMicroMtg2026/Program%20Papers%20SMC%202026/9%20retail%20crypto%20trades.pdf (read 2026-12-04; PDF copy in the data folder) | **MEASURED** (real trades through the basic Kraken interface, 17 Apr to 3 Sep 2025; trade sizes $100 to $400; Kraken: 14 BTC, 18 ETH, 20 SOL, 20 DOGE trades; a working draft, not peer-reviewed as far as the file shows) | Effective spread vs the local Kaiko mid, displayed price (before the explicit 1% fee), round-trip-equivalent = 2 x the distance from mid: **BTC 294.4 bps, ETH 387.4, SOL 391.4** (DOGE 567.8 vs a three-exchange mid). One side is half: **BTC about 1.47%, ETH about 1.94%, SOL about 1.96%**. All-in with the fee: BTC 493.3 bps round trip (about 2.47% a side). Caveats stated by the authors: Kraken quote data was about 10 seconds stale on average; small samples; trades were $100 to $400, not $1,000 to $10,000. |
| 2 | Coinbird, "Kraken Fees - Costs & Calculator (2026)": https://www.coinbird.com/exchanges/kraken/fees (read 2026-12-04 23:3x MST; page undated) | **CLAIM** (their own test of $500 BTC instant buys, "multiple tests the same day averaged"; raw data not published) | Spread **1.70%**, total 2.70% with the 1% fee. |
| 3 | investalternative.com Kraken review, updated Sep 17, 2026: https://investalternative.com/reviews/kraken-review | **CLAIM** (cites "secondary 2026 analysis") | Spread **0.5% to 2%**, all-in 1.5% to 2.5%; its $10,000 worked example uses about 1% ("the low end of the reported range"). |
| 4 | altrookie.com Kraken pricing guide (undated, read 2026-12-04): https://altrookie.com/guide/kraken-pricing | **CLAIM** (it labels the spread "Not confirmed") | "Third-party reviews have estimated it at 0.5% to about 1.5%." |
| 5 | Reddit r/Kraken, Aug 13, 2025: https://www.reddit.com/r/Kraken/comments/1movo7j/ | **ANECDOTE / assumption** | Poster "assumed (generously low) minimum" 0.9%; it is an assumption, not a measurement. Kraken support's reply did not give a spread and pointed to airdrops and convenience. |
| 6 | Reddit r/Kraken, Feb 4, 2026: https://www.reddit.com/r/Kraken/comments/1qvj0o2/ | **ANECDOTE** | One user: the spread "is a higher fee than the Kraken Pro trading fee," so Pro is cheaper even with Kraken+. No number. |
| 7 | Kraken's own pages (fees page, Kraken+ page, support FAQ), 2026-12-04 | **PUBLISHED, no number** | "Spread ... varies based on volatility, asset type, order size and type, and overall account activity"; Kraken "may retain any excess spread." |

**How the range was set:** central = the measured BTC half-spread (1.47%, rounded to 1.50%), which the Coinbird test (1.70%) brackets from above. High = 2.00% (the top of the claimed range; the measured ETH figure is 1.94%). Low = 0.50% (the bottom of the claimed range; **no measurement supports it**). If you want measured only, use about 1.47% (BTC) to about 1.94% (ETH).

**Option (b), Kraken public endpoints (honest result): an app quote is NOT available keyless.** Checks on 2026-12-04, 23:28 to 23:32 MST:
- Kraken's documented public endpoints (Depth, Ticker) are the **Pro** order book, not the app's Instant Buy quote. Comparing them with each other gives only the Pro spread, not the app spread.
- https://www.kraken.com/prices/bitcoin carries a single price ($44,246.00 in its page metadata) with no side or timestamp. The Pro book mid at the same minute was $44,735.75, a gap of about 1.1%, but that page price is a rendered reference of unknown time, not an executable buy quote, so it was **not used**.
- https://www.kraken.com/convert/btc-usd returned HTTP 410 (gone).
- No other keyless Kraken price source for the app quote was found; logged-in quote screens would need an account, which is out of scope.

**Option (c), Coinbase public data:**
- https://api.coinbase.com/v2/prices/BTC-USD/buy, /sell and /spot returned the **same number** (44,690.925) at 23:29 MST, so that endpoint carries no spread or fee information for the simple-buy flow. It also differed from the Coinbase Exchange ticker mid (44,730.97) by about 0.09%, i.e. a lagging reference. Probe only; not used as data.
- The NYU Stern paper (same source #1) measured Coinbase simple-buy displayed prices at about zero spread vs the exchange mid (BTC -1.5 bps, ETH +0.3 bps) but explicit fees of **351 bps (BTC) and 416 bps (ETH)** of the all-in price on $100 to $400 trades in Apr to Sep 2025 (payment method not given in the text read). That is MEASURED for 2025 small trades and sits above the third-party claim (about 1.49% plus a flat fee); it is shown as a high case in section 6.

**Pro order books today (MEASURED, public Depth/Ticker and Coinbase Exchange /book, no account):**
- My 12 snapshots, 23:30 to 23:31 MST (file book_snapshots.json, sha256 3707c758...ae6b): Kraken BTC/USD touch spread median 0.022 bps (max 5.1); a $10,000 market buy walked up the book cost median 0.017 bps vs mid (max 3.99). Kraken ETH/USD: touch 1.67 bps median (max 5.3); $10,000 buy 1.25 bps median (max 2.7). Coinbase Exchange BTC-USD: touch 0.002 bps median (max 0.20); $10,000 buy 0.80 bps median (max 4.15). Coinbase ETH-USD: touch 0.61 bps; $10,000 buy 0.84 bps median.
- The Backtester's logger (backtests/_shared/spread_log.csv, 171 Kraken BTC rows from 2026-12-04 05:10 UTC = 22:10 MST Dec 3, to 2026-12-05 06:13 UTC = 23:13 MST Dec 4, with gaps noted in spread_log.notes.md): BTC spread median 2.37 bps, 95th percentile 9.58, max 61.8; $10,000 per-side slippage median 0.88, 95th percentile 3.35, max 8.2. ETH: spread median 2.64, 95th 12.97, max 22.4; slippage median 0.65, 95th 2.68, max 6.76.
- Derived Pro taker book cost per BTC buy (my arithmetic, one-side = half the spread + slippage): low 0.02 bps (my snapshot median), central 2.1 bps (half of 2.37 + 0.88), high 8.1 bps (half of 9.58 + 3.35). Third-party corroboration: thecryptoeconomy.com, Nov 24, 2026: a $1,000 BTC market buy filled 0.0175% above mid; comparecryptofees.xyz, Nov 20, 2026: Pro spread 0.001% for a EUR 1,000 order. These are within 1 to 2 bps of the numbers above.

**Break-even app spread for Kraken+ vs Pro:** Kraken+ monthly beats Pro taker (Tier 1, 0.80%) only if the app spread s satisfies s < 0.80% - 4.99 / M, and beats Pro maker (Tier 1, 0.40%) only if s < 0.40% - 4.99 / M. At M = $10,000 that is s < 0.75% (taker) or s < 0.35% (maker). At M = $1,000 it is s < 0.30% (taker) or s < -0.10% (maker, impossible). With the low-end claim of 0.50%, Kraken+ would beat Pro taker from about $1,663 a month up (4.99 / 0.003) but never Pro maker. With the measured 1.47% it never beats either.

## 6. Best option at each size (plain words)

"Cheapest" ignores convenience and the fact that Pro/Advanced buys are manual. "In-app, hands-off" means Kraken's own recurring buy tool, since only the app routes have native recurring orders.

- **$100 a month:** Cheapest: Binance.US Advanced (fee 0% to 0.02%, about $0.00 to $0.02, book NOT MEASURED), then Kraken Pro maker 0.40% ($0.40) or taker 0.82% ($0.82), then Coinbase Advanced ($0.50 to $0.90). In-app: skip Kraken+. The subscription alone ($4.17 to $4.99) is 4% to 5% of $100, so Kraken+ costs 5.7% to 6.5% against about 2.5% for the plain app (central). Coinbase simple buy is the worst here (about 7%, claim-based, from flat fees on a roughly $23 weekly buy).
- **$250 a month:** Same ranking. Kraken+ costs 3.2% to 3.5% vs the plain app 2.5%; skip it. Coinbase One Basic is about 2.5% (claim-based spread), about even with the Kraken app.
- **$500 a month:** Cheapest: Binance.US Advanced / Kraken Pro maker ($2.00, 0.40%) / Coinbase Advanced maker ($2.50). In-app: **tie between Kraken+ and the plain app** (2.33% to 2.50% central; Kraken+ breaks even at $417 to $499). Coinbase One Basic is about 1.50% in the model but that rests on the 0.50% claimed Coinbase spread, unlike Kraken's 1.5%; treat as unproven.
- **$1,000 a month:** Cheapest: Pro maker $4.00 (0.40%), taker $8.21 (0.82%), Coinbase Advanced $5.00 to $9.00, Binance.US about $0.00 to $0.20. In-app: **Kraken+ annual starts to pay**: $19.17 (1.92%) vs the plain app $25.00 (2.50%), saving about $5.83 a month (central). It is still about 5x the Pro maker cost.
- **$5,000 a month:** Cheapest: Binance.US Advanced ($0 to $1 fee-only lower bound), Pro maker at Tier 2 $15.00 (0.30%) or taker $31.05 (0.62%), Coinbase Advanced maker $25.00. In-app: Kraken+ annual $79.17 (1.58%) vs the plain app $125.00 (2.50%): saves about $46 a month, still about 5x the Pro maker cost. Coinbase One Preferred ($29.99) comes to about 1.10% with the claimed 0.50% spread.
- **$10,000 a month:** Cheapest: Binance.US Advanced ($0 to $2 fee-only), Pro Tier 3 maker $22.00 (0.22%) or taker $40.10 (0.40%), Coinbase Advanced Advanced-1 maker $35.00 (0.35%). In-app: Kraken+ annual $154.17 (1.54%) vs the plain app $250.00 (2.50%): saves about $96 a month, but sits at the $10,000 cap exactly (any sell, convert or extra buy pays 1%) and is about 7x the Pro maker cost. Coinbase One Preferred about 0.80% in the model (claim-based spread).

Across the whole range the bottom line is the same: the choice that matters most is **app vs order book**, which costs roughly 1.5% to 3% vs 0.2% to 0.9%. Kraken+ only shrinks the app side of that gap, by the fee it waives.

## 7. What is NOT MEASURED

- Kraken app spread **at $1,000 to $10,000 per order** (the only measurement used trades of $100 to $400), and for any trade after Apr to Sep 2025 apart from the undated Coinbird test.
- Whether the Kraken app spread differs for **recurring buys** vs one-off instant buys, or for Kraken+ members.
- The meaning of "up to $2 instead of the 1% fee" for small Kraken trades (threshold, and whether recurring buys count).
- **Binance.US** order-book spread and slippage, and the Binance.US Auto-Buy / Buy-Sell-Convert spread (published only as "a spread built into the price"). No Binance.US data pull was made for this study; Binance.US numbers are fee-only lower bounds.
- **Coinbase simple-buy** spread and flat/percentage fees (Coinbase publishes none; the model uses third-party claims that conflict on the over-$200 rate: 1.49% vs 2.99%); the exact payment-method mix of the 2025 measured 351 to 416 bps.
- Maker-order **fill probability and timing** on Pro and Advanced; adverse selection; the cost of manual order entry.
- The dollar **value of Kraken+ and Coinbase One extras** (boosted stablecoin rates, airdrops, Koinly or CoinTracker offers, rebates). Reddit anecdotes: one user says two airdrops worth $70 over three months (Aug 17, 2025); another says about $300 in airdrops on a $50 annual plan (Feb 8, 2026). Anecdote only.
- Kraken Pro **native recurring-order** feature (not found, not verified).
- Whether the Owner's own account has a **Kraken tier or a fee discount** beyond Tier 1 (no account access used).
- Card-funded buys beyond the third-party Coinbase claim.
- ETH measurements beyond the spread table above (one NYU sample of 18 Kraken ETH trades).

## 8. Team cost context (Kraken-primary 1.60% round trip; 2x hurdle of at least 3.20%)

- The team's CEX pass/fail cost is Kraken Pro Tier 1 taker both ways, **0.80% x 2 = 1.60% round trip** (legacy "1.40%" basis is not used here). This study does **not** change it and no frozen file was edited.
- **Kraken+ would not lower it.** It covers only app Buy/Sell/Convert, not Pro spot, API or futures, and the app's measured spread of about 1.5% each side makes an app round trip about 3% or more, worse than 1.60%.
- **Cheaper venues on paper:** Binance.US Advanced is 0.04% round trip fee-only (taker both ways, 0% maker), Coinbase Advanced Intro is 1.80% (0.90% x 2), Kraken Pro Tier 3 is 0.76% taker round trip (0.38% x 2) at $10K+ a month. Per decisions items 14 to 16, Binance.US numbers can appear only as labelled background or a tighten-only/descriptive sensitivity row, and background sources may inform a verdict only through a pre-registered spec with Overseer review; they are never the pass/fail cost. Any change to the Kraken-primary cost basis would need a new dated amendment by Lead Brain/Brain Architect, which is not proposed here.
- For **DCA / buy-and-hold**, the relevant cost is one side (this study's tables). A later sale doubles it (Kraken+ also waives the app sell fee inside the same $10,000).

## 9. Sources and dates (all free, keyless; read 2026-12-04 MST unless stated)

Official:
- https://www.kraken.com/app/kraken-plus and https://www.kraken.com/app/fees, 23:28 MST; https://www.kraken.com/pro/fees, 23:28 MST
- https://support.kraken.com/articles/kraken-faq-subscription-service-overview (last updated Sep 17, 2026); https://support.kraken.com/articles/kraken-subscription-service-benefits (last updated Nov 25, 2026)
- https://www.binance.us/fees, 23:30:27 MST; https://support.binance.us/en/articles/9842798-list-of-supported-and-unsupported-states-and-regions; https://support.binance.us/en/articles/9842926-auto-buy-recurring-buy-faqs (Oct 20, 2026)
- https://www.coinbase.com/advanced-vip and https://www.coinbase.com/one, 23:28 MST; https://help.coinbase.com/en/coinbase/trading-and-funding/pricing-and-fees/fees (WebFetch ~23:30 MST)
- Public APIs: https://api.kraken.com/0/public/Depth and /Ticker; https://api.exchange.coinbase.com/products/{BTC,ETH}-USD/book?level=2 and /ticker (same Kraken/Coinbase public endpoints covered by references/2026-12-04-whale-kraken-coinbase-ticker-terms-check.md; /book is a second documented public route on the same Coinbase Exchange host); one probe of https://api.coinbase.com/v2/prices/BTC-USD/{buy,sell,spot} (not used as data; no new terms-check note written because no data was kept or relied on)

Third-party (claims unless stated): NYU Stern paper (measured; link above); Coinbird; investalternative.com (Sep 17, 2026); altrookie.com Coinbase guide (figures as of 2026-10-05) and Kraken pricing guide; walletgrower.com Coinbase fees (2026); wealthvieu.com Coinbase fees (updated Sep 16, 2026); cryptoryancy.com Coinbase instant buy (Mar 27, 2026, updated Apr 2026); thecryptoeconomy.com (Nov 24, 2026); comparecryptofees.xyz (Nov 20, 2026); tradegid.com Kraken fees (Nov 17, 2026); Reddit threads linked in section 5.

Internal: references/fees.md (sections 1.1, 1.2, 2.1, 3.1, 3.3); backtests/_shared/fees/BINANCEUS-FEES.md; backtests/_shared/spread_log.csv and spread_log.notes.md; decisions.md 2026-12-04 23:27 MST; decisions/2026-12-04-lead-brain-written-approvals.md items 14 to 16.

## 10. Risks and flags

- **Hype / pump flags:** none. Several comparison sites carry affiliate links or sell products (Coinbird, investalternative, altrookie, Wealthvieu); their figures are treated as claims.
- **Fees change without notice:** every page says so. Re-read Kraken, Coinbase and Binance.US before acting; the order preview screen is the final word.
- **Kraken+ cap:** $10,000 a month of Buy+Sell+Convert combined; non-fee perks may change "upon notice."
- **Binance.US** terms and fees are labelled "subject to change"; the blog promotion has no end date found.
- **Single-sample risks:** the app spread rests on one 2025 sample of small trades; the Pro book snapshots are about 100 seconds of one calm minute plus the Backtester's 25-hour log.
