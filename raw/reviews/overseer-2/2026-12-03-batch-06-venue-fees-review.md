---
reviewer: Crypto Overseer 2
date: 2026-12-03
review_of: Batch 06 — US venue fee comparison (Crypto Researcher, status draft-for-overseer-review)
input: <brain-root>/references/fees.md (book snapshot 2026-12-03 21:57:41 MST)
supporting: <brain-root>/raw/reviews/overseer-2/2026-12-03-batch-06-binanceus-depth-snapshot.json
independence: verdict formed without reading any other overseer's review or transcript. Only overseer-2/ was listed; format reference is my own batch 01 review. I did not open other review files in that folder.
spot-check tools: WebFetch/WebSearch of official fee and support pages (Binance.US, Kraken, Coinbase, Kraken marketing article); public REST (api.binance.us depth and bookTicker, api.kraken.com Ticker, api.exchange.coinbase.com ticker); user-Coinbase MCP read-only (coinbase_fees, coinbase_products_best_bid_ask). No orders, quotes-for-execution, transfers, or fund moves.
re-check window: official pages and live books read 2026-12-03, about 22:01–22:05 MST (America/Denver).
---

# Overall verdict

**SHRINK the backtester cost defaults. ACCEPT the core venue ranking for published book fees, with the label and figure fixes below.**

- **The Owner's "near-zero Kraken BTC fees" belief is only partly true, as the Researcher said, and is not documented as near-zero all-in.** Kraken+ costs $4.99/month (or $49.99/year) after a 30-day app-only trial and waives the Instant Buy/Sell/Convert *trading fee* on up to $10,000/month. Spreads and payment-processing fees still apply. It does not cut Kraken Pro fees. Kraken Pro Tier 1 is 0.40% maker / 0.80% taker on standard spot.
- **Binance.US Advanced (Spot) is the cheapest published book-fee schedule among venues officially confirmed for the Owner's jurisdiction:** 0% maker / 0.02% taker on BTC and other non-BNB pairs from the first trade, with no subscription, and free ACH in and out. Those maker/taker rates do **not** apply to Buy/Sell/Convert (One Click Buy/Sell), which uses a built-in, undisclosed spread. If the Owner "buys manually" with the simple Buy button, he is not getting 0/0.02%.
- **The Researcher's fee-only backtester defaults understate cost and must be tightened.** A fees-only Binance.US round trip of 0.02% (maker-in/taker-out) or 0.04% (taker-taker) ignores half-spread and slippage. On a live Binance.US book tonight, a $10,000 BTC marketable sell was 3.42 bps from mid before the 2 bp taker fee (about 5.4 bps all-in per side). Thin names were tens to hundreds of bps at $100, and some $1,000–$5,000 clips were unfillable or walked the book by thousands of bps. Defaults below include fee + measured book cost, and every test must also survive **2x** those assumed costs.
- **Two figure/label fixes do not overturn the ranking.** (1) The shorthand "Kraken T1 1.20%/1.60% round trip" is mixed (0.40+0.80) and taker-taker (0.80+0.80). Maker-maker is 0.80% and was omitted. The detailed table's column headers are right; the shorthand is easy to misread as maker RT / taker RT. (2) Every BTC "spread / mid" figure in the 21:57 MST snapshot table is **10x too high** (0.58 bps was really 0.058 bps on Binance.US BTC, and similarly for Kraken and Coinbase BTC). ETH, SOL, and Gemini BTC bps are correct. The qualitative point (tight major-coin books, Gemini wider in that instant) still holds.
- **The flagged gaps stay real, and one of them can now be filled for the Owner only.** Coinbase Advanced's public numeric schedule is still login-walled. The Owner's connected Coinbase account, read-only tonight, is on the **Intro** spot tier at **0.50% maker / 0.90% taker** (30-day spot volume reported as 0). That is not the public Coinbase Exchange entry table (0.40%/0.60%), so Exchange must not be used as a proxy for his Advanced costs. Instant-buy spreads remain unmeasured. Official the Owner's jurisdiction state lists were still not found for Coinbase, Gemini, Robinhood, River, or Strike; that does not change the Binance.US conclusion (the Owner's jurisdiction is on the official supported list, full services). DEX gas remains unmeasured and does not change the CEX book-fee ranking.

# Claim-by-claim check

Status: **Confirmed** = official page or measured figure matches. **Confirmed with a label/figure fix** = the substance is right, a number or label needs a correction. **Unverified** = not independently established. **Wrong** = the stated number or wording does not match the source or the arithmetic.

| # | Claim | Status | What I checked | Notes |
|---|---|---|---|---|
| 1 | Binance.US Advanced/Spot: 0% maker / 0.02% taker on BTC and other non-BNB pairs from the first trade; no subscription | **Confirmed** | [binance.us/fees](https://www.binance.us/fees), 2026-12-03 | Flat 0%/0.02% on all non-Tier-0 pairs until 30-day volume ≥ $500M, when taker falls to 0.01%. Tier 0 (currently BNB/USD only) is 0%/0.01% at any volume. "Everyone has access to the same fee schedule." |
| 2 | Pay-with-BNB is 5% off (0.00%/0.0190% on non-Tier-0) | **Confirmed** | Same page, VIP table | 0.02% × 0.95 = 0.0190%. Staked BNB cannot be used to pay fees. |
| 3 | Those 0/0.02% rates apply to Advanced (Spot) only, not Buy/Sell/Convert / One Click Buy/Sell; simple interface uses a built-in spread, size not disclosed; Advanced "carries no spread" | **Confirmed** | Same page | "Fees apply to Buy, Sell, and Convert, but they work as a spread built into the price rather than a maker-taker fee." Shown on Preview Purchase. I did not measure that spread (checkout required). |
| 4 | ACH deposit and withdrawal are free on Binance.US | **Confirmed** | Same page | Crypto deposits free; wire deposit $0 from Binance.US (bank may charge); debit/credit 3.99%; USD wire withdrawal $25; crypto withdrawal fees dynamic and shown at confirm. the Owner's jurisdiction is not in the NY/NC BitGo 0.05% withdrawal list. |
| 5 | the Owner's jurisdiction is officially supported on Binance.US (full services, not crypto-only) | **Confirmed** | [support.binance.us article 9842798](https://support.binance.us/en/articles/9842798-list-of-supported-and-unsupported-states-and-regions), "Updated over a month ago" | the Owner's jurisdiction is named under Supported States and Regions. Wisconsin is the only crypto-only state. Unsupported list matches the memo (AK, CT, GA, ME, NY, NC, ND, OH, OR, TX, VT, WA, and listed territories). Onboarding-paused section was empty on my read too. |
| 6 | the Owner, who "buys manually" on Binance.US, should be assumed to pay 0/0.02% | **Unverified, and likely too optimistic if "manual" means the simple Buy button** | Official fee-page split above; no account statement or screenshot of the Owner's ticket | 0/0.02% only if he uses Advanced/Spot (limit or market on the book). The simple Buy/Sell/Convert flow is a spread product. Until he confirms which screen he uses, live-execution cost for "the Owner's manual buys" is **unmeasured**. |
| 7 | Kraken+ is $4.99/mo or $49.99/yr after a 30-day trial; monthly billing and the trial are app-only; web is annual only | **Confirmed** | [kraken.com/app/kraken-plus](https://www.kraken.com/app/kraken-plus) and [kraken.com/app/fees](https://www.kraken.com/app/fees) | "Only one free trial per user," then auto-renew at $4.99/month unless canceled. |
| 8 | Kraken+ waives the Instant trading fee up to $10,000/month on Buy/Sell/Convert on app or web; does not include Pro Spot/Futures/API/OTC; spreads and payment-processing fees still apply | **Confirmed** | Same two pages | USD↔USDG conversions are zero-fee and do not count toward the allowance, as stated. |
| 9 | Without Kraken+: Instant 1% (up to $2 on small instant trades), 1.5% custom, plus undisclosed spread; convert-small-balances 3% below minimum | **Confirmed** | kraken.com/app/fees | Spread language matches: included in the quoted price; size varies; Kraken may retain excess spread. Not measured. |
| 10 | Kraken Pro is free to use (no subscription) and Tier 1 is 0.40% maker / 0.80% taker; Tier 3 ($10k+ 30d or $20k assets) is 0.22%/0.38%; 0.00%/0.10% at $10M+ | **Confirmed** | [kraken.com/pro/fees](https://www.kraken.com/pro/fees) | Selected mid-tiers I opened also match (Tier 2 0.30/0.60, Tier 5 0.15/0.30, Tier 6 0.12/0.25). USDG/USD 0.00%/0.01% and USDe 0.00%/0.00% at any volume, and stable/FX/pegged starting 0.20%/0.20%, match the memo. The "Discounted pairs" list was still not in the public scrape; treat BTC/USD as the standard table until that list is read. |
| 11 | Shorthand "Kraken T1 1.20%/1.60% round trip" and "Binance.US 0.02%/0.04%" | **Confirmed with a label fix** (arithmetic of the published rates is right; labels must name the path) | Arithmetic on the confirmed rates | See the next section. The detailed table already headers these as maker-in/taker-out and taker-taker. Maker-maker is missing. |
| 12 | Kraken ACH (Plaid) deposit is free, $1 minimum, with a 7-day withdrawal hold; USD ACH withdrawals are free; FedWire withdrawal $4; SWIFT $13 | **Confirmed**, with one precision note | [Cash deposits](https://support.kraken.com/articles/360000381846) (updated 2026-12-03); [Plaid ACH](https://support.kraken.com/articles/8795459449492) (updated 2026-11-11); [Cash withdrawals](https://support.kraken.com/articles/360000423043) (updated 2026-11-04) | The hold applies to crypto and fiat withdrawals and equals the deposited (or purchased) amount; trading is allowed. The memo's "hold all crypto and fiat withdrawals" is slightly loose if read as locking the whole account. Debit card $0.25+3.75% also matches the memo. I did not re-check every crypto withdrawal satoshi amount on the Pro fees page tonight. |
| 13 | Kraken is available in the Owner's jurisdiction; not offered to residents of NY or ME; on-chain staking is listed for the Owner's jurisdiction | **Confirmed** | [Quick start for US clients](https://support.kraken.com/articles/quick-start-for-clients-in-the-united-states), updated 2026-03-30 | the Owner's jurisdiction is named in the on-chain staking state list. |
| 14 | The Kraken Learn marketing page is stale and must not be used as a rate source ("Kraken+ up to $20,000"; Pro starting 0.25%/0.40%) | **Confirmed** (still stale on my read) | [kraken.com/learn/lowest-fee-crypto-exchange](https://www.kraken.com/learn/lowest-fee-crypto-exchange), bylined January 21, 2026, read tonight | Still says "No trading fees for Kraken+ up to $20,000" and "Maker fees: Start at 0.25% Taker fees: Start at 0.40%," plus "0.00%–0.25% for makers and 0.08%–0.40% for takers." Conflicts with the live Pro and Kraken+ pages. Correctly discarded. |
| 15 | Coinbase Advanced numeric schedule is behind login; public help article has no table; Exchange entry is 0.40% maker / 0.60% taker and must not be assumed equal to Advanced | **Confirmed**, and the Advanced gap can be filled **for the Owner's account only** | help.coinbase.com Advanced fees article (still tells you to sign in); Exchange fees article (table matches); user-Coinbase `coinbase_fees` (SPOT), 2026-12-03 about 22:04 MST | the Owner's live Advanced spot tier is **Intro: 0.50% maker / 0.90% taker** (volume 0). Next published step on that account is Advanced 1 at 0.35%/0.75% after $10,000 of 30-day spot volume (or a $500,000–$1,000,000 assets band). This is **not** the Exchange entry table. The full public Advanced schedule is still not posted. |
| 16 | Coinbase simple buy/sell/convert charges a fee plus an undisclosed spread; simple limit orders have a separate 1% execution fee and may also charge a 1.875% Coinbase fee; Advanced includes no spread | **Confirmed** | [Coinbase pricing and fees](https://help.coinbase.com/en/coinbase/trading-and-funding/pricing-and-fees/fees) | No single published percentage for a standard ACH market buy. Lightning 0.2% and USDT withdrawal 0.01% (max 20 USDT) also match. |
| 17 | Coinbase One: Basic $4.99/mo or $49.99/yr, zero simple-trade fees up to $500/month; Preferred $29.99/mo or $359.88/yr, $10,000/month plus 25% Advanced spot rebate up to 100 USDC/mo; Premium $299.99/mo or $3,599.88/yr, unlimited; spread still applies; Advanced and DEX service fees excluded from the zero-fee benefit | **Confirmed** | [coinbase.com/one](https://www.coinbase.com/one) and the fees article | Footer language matches. The 1% simple limit-order fee is not covered. |
| 18 | Official Coinbase / Gemini / Robinhood / River / Strike the Owner's jurisdiction state-support pages not found | **Confirmed as still not found** on an official page in this run | WebSearch; Coinbase licenses page does not, by itself, establish a the Owner's jurisdiction product list | This does **not** change the Binance.US ranking (the Owner's jurisdiction is officially listed there). The Owner already has a connected Coinbase account, so Coinbase is available to him in practice, but that is not a substitute for an official state page. River and Strike "cheap recurring BTC" rows stay **the Owner's jurisdiction-unverified**. |
| 19 | 21:57:41 MST top-of-book snapshot (bids, asks, mids, dollar spreads) and the cross-venue BTC mid basis of about $35 | **Confirmed** (dollar figures and arithmetic of mid and dollar spread). **Wrong** on every BTC bps column (10x high) | Recomputed from the memo's bid/ask; live books a few minutes later were in the same neighborhood | Correct bps are in the snapshot-correction table below. Gemini BTC 10.26 bps, and all ETH/SOL bps, are right. |
| 20 | Binance.US ACH is free to trade against immediately, but the Researcher's aside that "Binance.US settlement" may delay withdrawals | **Confirmed**, with a source the memo should add | [Why can't I withdraw?](https://support.binance.us/en/articles/9842927-why-can-t-i-withdraw) and related ACH articles | Binance.US also applies a **7-day (168-hour)** withdrawal hold on ACH (and card) deposits, equal to the USD amount and any crypto bought with it. Trading is allowed. This was not on the fees page. |
| 21 | Gemini ActiveTrader entry 0.60%/1.20%, Robinhood exchange-routing entry 0.50%/0.95%, River/Strike/Jupiter/Uniswap headline fees | **Not re-checked line by line tonight** | — | I did not reopen those official pages. Nothing I did check contradicts them. They do not drive the Binance.US vs Kraken vs Coinbase cost recommendation. |
| 22 | Instant-buy / OCBS / simple-app spreads, and DEX gas / priority fees, were not measured | **Confirmed as still unmeasured** | No logged-in checkout quote was taken; no on-chain gas snapshot | Does not change the published-fee ranking for book trades. It does block any claim that Kraken+, Coinbase One, River, or Strike is cheap all-in. |

# Round-trip arithmetic (labels)

Published fees only, as a percent of notional. Round trip = entry + exit.

| Venue and path | Calculation | Correct label | Researcher's shorthand |
|---|---|---|---|
| Kraken Pro T1, maker-maker | 0.40 + 0.40 = **0.80%** | maker-maker RT | Omitted |
| Kraken Pro T1, maker-in / taker-out | 0.40 + 0.80 = **1.20%** | mixed (maker-in / taker-out) RT | The "1.20%" in "1.20%/1.60%" |
| Kraken Pro T1, taker-taker | 0.80 + 0.80 = **1.60%** | taker-taker RT | The "1.60%" |
| Binance.US non-BNB, maker-maker | 0.00 + 0.00 = **0.00%** | maker-maker RT (fees only) | Omitted |
| Binance.US non-BNB, maker-in / taker-out | 0.00 + 0.02 = **0.02%** | mixed RT (fees only) | The "0.02%" |
| Binance.US non-BNB, taker-taker | 0.02 + 0.02 = **0.04%** | taker-taker RT (fees only) | The "0.04%" |
| Coinbase Exchange $0–$10k, mixed / taker-taker | 0.40+0.60 = **1.00%** / 0.60+0.60 = **1.20%** | Exchange only, not Advanced | Matches the memo's Exchange row |
| Coinbase Advanced, the Owner's Intro tier, mixed / taker-taker | 0.50+0.90 = **1.40%** / 0.90+0.90 = **1.80%** (maker-maker 1.00%) | the Owner's live Advanced rates, 2026-12-03 | Not in the memo (login wall) |

The arithmetic of 1.20 and 1.60 is not a 0.40+0.40 error. What is wrong is using "1.20%/1.60% round trip" without saying **mixed / taker-taker**, and leaving maker-maker out. The same applies to Binance.US 0.02%/0.04%: those are fees only, and they are mixed and taker-taker, not a typical all-in cost.

# Snapshot correction and new book measurements

The Researcher's 21:57:41 MST bid, ask, mid, and dollar spread all recompute cleanly. The **bps column is 10x too high for every BTC row** (spread / mid × 100,000 instead of × 10,000). Other rows are right.

| Venue / pair | Memo bps | Correct bps (from the same bid/ask) |
|---|---|---|
| Kraken XBT/USD | 0.19 | **0.019** |
| Coinbase Exchange BTC-USD | 0.019 | **0.0019** |
| Binance.US BTCUSD | 0.58 | **0.058** |
| Kraken ETH, Kraken SOL, Coinbase ETH, Coinbase SOL, Binance.US ETH, Binance.US SOL, Gemini BTC | as written | Confirmed |

Live prints a few minutes later (not Instant Buy quotes):

| Time (MST) | Source | Pair | Bid / ask | Spread | Spread / mid |
|---|---|---|---|---|---|
| 22:02:22 | Binance.US bookTicker | BTCUSD | 51,593.38 / 51,599.54 | 6.16 | **1.19 bps** |
| 22:03:08 | Binance.US depth (limit 100) | BTCUSD | 51,593.10 / 51,593.86 | 0.76 | **0.15 bps** |
| 22:03:08 | same | ETHUSD | 1,570.48 / 1,570.50 | 0.02 | **0.13 bps** |
| 22:03:08 | same | SOLUSD | 67.17 / 67.18 | 0.01 | **1.49 bps** |
| 22:03:57 | Coinbase `products_best_bid_ask` | BTC-USD | 51,588.41 / 51,588.42 | 0.01 | **0.0019 bps** |
| 22:03:57 | same | ETH-USD | 1,571.11 / 1,571.30 | 0.19 | **1.21 bps** |
| 22:03:57 | same | SOL-USD | 67.23 / 67.25 | 0.02 | **2.97 bps** |
| 22:04:04 | Kraken public Ticker | XBT/USD | 51,593.7 / 51,593.9 | 0.20 | **0.039 bps** |
| 22:04:04 | same | ETH/USD | 1,571.33 / 1,571.34 | 0.01 | **0.064 bps** |
| 22:04:04 | same | SOL/USD | 67.25 / 67.27 | 0.02 | **2.97 bps** |

Binance.US size walks vs mid, same 22:03:08 MST depth snapshot (VWAP of a marketable order; this is one instant, not a typical-spread model):

| Pair (24h USD volume, genuine USD book) | Touch half-spread | $100 buy / sell vs mid | $1,000 buy / sell | $10,000 buy / sell |
|---|---|---|---|---|
| BTCUSD (~$17.6M) | 0.07 bps | 0.21 / 1.12 bps | 0.27 / 2.32 bps | 1.72 / **3.42 bps** |
| ETHUSD (~$4.5M) | 0.06 bps | 0.45 / 1.47 | 0.56 / 1.75 | 1.80 / 2.15 |
| SOLUSD (~$1.6M) | 0.74 bps | 1.89 / 0.74 | 2.68 / 1.00 | **6.66** / 3.04 |
| HYPEUSD (~$0.81M) | 3.22 bps | 3.22 / 3.22 | 3.22 / 3.94 | 14.49 / 7.26 |
| ZECUSD (~$0.60M) | 6.84 bps | 8.21 / 6.84 | 13.94 / 13.08 | 21.06 / 22.27 |
| AAVEUSD (~$1.1k) | 30 bps | 42 / 34 | 85 / 39 | 8,018 bps buy; sell **unfilled** at $5k+ |
| ATOMUSD (~$801) | 90 bps | 91 / 113 | 551 / 511 | 14,951 bps buy; sell unfilled at $10k |
| CRVUSD (~$1.2k) | 48 bps | 48 / 54 | 1,649 buy; sell unfilled | unfilled both sides at $10k |

Data-quality note: many Binance.US `*USD` 24h tickers show large quote volume and ~4,000 trades with a **zero bid and ask** (stale or defunct books, often old BUSD-style symbols). I ignored those and used pairs with a live two-sided book. Do not take raw 24h volume as proof of tradable depth.

# Recommended backtester cost defaults (tighten-only)

Use **all-in cost per side = published fee + half-spread + slippage (size walk vs mid)**. Do not treat the Researcher's fee-only 0.02%/0.04% (Binance.US) or 1.20%/1.60% (Kraken T1 mixed/taker-taker) as all-in. Tag every test with venue, interface (Advanced/Spot vs simple/Instant), fee path (maker-maker, mixed, or taker-taker), and clip size.

**Every result must also survive a 2x sensitivity on the assumed all-in cost.** A test that only "works" at fees-only is not a pass.

These defaults are conservative relative to the Researcher's fee-only rows. They are based on **one evening's measurements** for Binance.US depth and on published fees plus top-of-book only for Coinbase and Kraken. They are not a stressed-market or large-clip impact model. I did not invent an unmeasured "typical" Instant-buy spread.

| Use case | Conservative all-in default | Round trip | Must also survive (2x) | Basis |
|---|---|---|---|---|
| Binance.US Advanced, **BTC or ETH**, marketable clips up to $10,000 | **0.06% (6 bps) per side** | 0.12% | 0.12% per side / 0.24% RT | 2 bp taker fee + 3.42 bp worst $10k BTC walk vs mid in the 22:03:08 MST depth snapshot, rounded up to 6 bps. ETH's $10k walk was lower (2.15 bps). BTC touch in a ~6-minute window ranged from 0.15 bps to 1.19 bps (Researcher 21:57 print, correctly computed, was 0.058 bps). |
| Binance.US Advanced, **SOL**, marketable clips up to $10,000 | **0.09% (9 bps) per side** | 0.18% | 0.18% per side / 0.36% RT | 2 bp taker fee + 6.66 bp $10k buy walk vs mid, same snapshot, rounded up to 9 bps. |
| Binance.US Advanced, **other pairs / small caps** | **No single default.** Use a pair-specific measured half-spread plus a depth walk at the intended clip, or do not treat the name as executable. | — | 2x that measured all-in | At $100 tonight, AAVE/CRV/ATOM buys were 42 / 48 / 91 bps vs mid **before** the 2 bp fee. Several $1,000–$5,000 clips were much worse or unfilled. A fees-only 2–4 bp RT would be badly wrong. |
| Binance.US Advanced, maker-maker (resting limits) | Fee is 0.00%, but all-in is **not** zero. Until queue/adverse-selection is measured, do not give maker fills a cheaper all-in default than the marketable default for that pair. | same as above unless a fill model is added | 2x | Maker fill rate and adverse selection were **not measured**. |
| Kraken Pro, Tier 1, **fees by path** | MM **0.80%** RT, mixed **1.20%** RT, taker-taker **1.60%** RT, **plus residual book cost** | as labeled | 2x the all-in number actually used | Fees dominate a tiny BTC clip (Kraken BTC touch 0.039 bps at 22:04:04 MST; Researcher 21:57 half-spread was 0.010 bps, not 0.095). Size impact on Kraken was **not walked** tonight, so do not equate all-in with fees only. |
| Coinbase Advanced, **the Owner's current Intro tier** | 0.50% maker / 0.90% taker (MM 1.00%, mixed 1.40%, TT 1.80% RT) **plus residual book cost** | as labeled | 2x all-in | `coinbase_fees` tonight. Coinbase BTC touch was 0.0019 bps; ETH 1.21 bps; SOL 2.97 bps (22:03:57 MST). Size impact on Coinbase was **not walked**. Do **not** use the Exchange 0.40%/0.60% table as his rate. |
| Instant / OCBS / simple-app / River / Strike / Robinhood market-maker routing | **Do not backtest as a cheap route** until a logged-in quote vs mid is measured (or, for Strike, until the official 0.21% target spread is used explicitly and stress-tested). | — | 2x whatever all-in is eventually measured | Spreads are undisclosed except Strike's official target, which I did not re-measure. |
| On-chain (Jupiter / Uniswap) | Platform or pool fee as published, **plus unmeasured gas/priority**. Do not invent a USD gas number. | — | 2x once gas is measured | Still unmeasured. |

The prior phi-test default of **0.70% round trip** (~35 bps/side) sits between Kraken T3 mixed (0.60%) and Kraken T1 mixed (1.20%), and is many times a Binance.US BTC/ETH all-in at $10k (0.12% RT). Do not silently reuse 70 bps for a Binance.US-majors test, and do not silently drop from 70 bps to a 4 bp fee-only RT. Tag the venue. For a Binance.US-only majors test, the rows above are the primary default and the 2x hurdle; 70 bps RT may be kept as an optional cross-venue stress (it is a Kraken-like fee regime, not a measured Binance.US BTC cost).

# Gaps, and whether they change the conclusion

| Gap | Still open? | Changes the ranking? |
|---|---|---|
| Coinbase Advanced public tier table login-walled | Yes, as a public schedule. **The Owner's current Intro rates are now known** (0.50%/0.90%). | It changes the Coinbase *cost row* for the Owner: do not use Exchange 0.40%/0.60%. It does not dethrone Binance.US Advanced on published book fees (0/0.02% vs 0.50/0.90%). |
| Instant-buy / OCBS / simple spreads unmeasured | Yes | No change to the book-fee ranking. It blocks any "near-zero all-in" claim for Kraken+, Coinbase One, or simple Buy buttons. |
| Official jurisdiction pages missing for Coinbase, Gemini, Robinhood, River, Strike | Yes | No change for Binance.US or Kraken (both have official the Owner's jurisdiction language). Recurring "0% fee" River/Strike options stay eligibility-unverified for the Owner's jurisdiction. |
| DEX gas / priority unmeasured; Jupiter Swap V2 table unread | Yes | No change to the CEX book-fee ranking the Owner would use on Binance.US. |
| Kraken "Discounted pairs" list not captured | Yes | Until read, BTC/USD stays on the standard 0.40/0.80 table. |
| Binance.US 7-day ACH withdrawal hold not sourced on the fees page | Hold **exists**; source added above | Does not change trading-fee ranking. Trading during the hold is allowed; withdrawals of that amount (USD or crypto) are not. Same broad shape as Kraken's ACH hold. |

# Fixes for the Researcher

1. **Label every round-trip figure with the path** (maker-maker, mixed, taker-taker). Add Kraken T1 maker-maker **0.80%** and Binance.US maker-maker **0.00% fees**. Do not shorthand "1.20%/1.60%" or "0.02%/0.04%" without those labels, and always say when a figure is fees-only.
2. **Correct the BTC bps column** in the 21:57 MST snapshot (divide those three BTC bps figures by 10). Recheck the script that produced them.
3. **Replace fee-only backtester defaults** with the all-in table above, including the mandatory 2x sensitivity, pair-specific small-cap walks, and no silent 70 bp or 4 bp default.
4. **Do not proxy Coinbase Advanced with the Exchange table.** For the Owner, use Intro 0.50%/0.90% until his volume or balances move him. Keep the public Advanced table listed as login-walled.
5. **State clearly that 0/0.02% is Advanced/Spot only.** Ask the Owner which Binance.US screen he actually uses. Until then, do not cost "the Owner's manual buys" at 0/0.02%.
6. **Cite the Binance.US 7-day ACH withdrawal hold** from the official withdraw-help article, not as an unsourced "settlement" aside. Tighten the Kraken hold wording to "equal to the deposited amount."
7. **Do not use raw Binance.US 24h volumes** on symbols with a zero bid/ask. Measure depth on each alt before calling it tradable.
8. Keep discarding the January 21, 2026 Kraken Learn article; it is still stale tonight.

# Open questions

1. Which Binance.US interface does the Owner use for manual buys (simple Buy/Sell/Convert vs Advanced/Spot, and limit vs market)? A recent order receipt or screenshot would settle this.
2. Can a logged-in Preview Purchase / Instant / simple-app quote be compared to the public mid on BTC, ETH, and one thin name, on Binance.US, Kraken, and Coinbase, without placing the order? Until that is measured, all-in simple-buy cost stays unknown.
3. What is the full official Coinbase Advanced schedule (all tiers), as opposed to the Owner's current Intro row only?
4. Does Kraken's "Discounted pairs" list include BTC/USD or ETH/USD?
5. What is size-aware depth on Kraken and Coinbase (same $100 / $1,000 / $10,000 walks I ran on Binance.US)?
6. Is there an official Coinbase (and Gemini, Robinhood, River, Strike) US-state / the Owner's jurisdiction page, including staking eligibility?
7. Jupiter Swap V2 fees and a live Solana/Base/Ethereum gas snapshot, if any on-chain route will be costed.

# Short note for Lead Brain (CFO)

The fee memo is mostly right: The Owner's "near-zero Kraken BTC fees" idea is only partly true, and Binance.US Advanced remains the cheapest published book-fee venue officially listed for the Owner's jurisdiction (0% maker / 0.02% taker from the first trade, free ACH). Kraken+ at $4.99/month waives the 1% Instant commission up to $10,000, but not the spread, processing fees, or Pro rates (0.40%/0.80% at Tier 1). The backtester should not use fees-only 0.02%/0.04% as all-in cost: on a live Binance.US book tonight, a $10,000 BTC marketable order was about 6 bps per side including the fee, and thin names were tens to hundreds of bps, or unfillable. Two fixes: label Kraken's 1.20%/1.60% as mixed and taker-taker (maker-maker is 0.80%), and do not use the public Coinbase Exchange table as the Owner's Advanced rate — his live Intro tier is 0.50% maker / 0.90% taker.


# Re-review (2026-12-03, 22:20 MST)

Re-checked the revised `<brain-root>/references/fees.md` (header: revised 2026-12-03 evening MST) against this review. I did not re-open official fee pages, and I did not read other overseers' review folders or transcripts. O1 depth figures are checked only as cited and for internal arithmetic. O2 walks were recomputed from `2026-12-03-batch-06-binanceus-depth-snapshot.json`. New information received after the first review: **The Owner uses both the simple Buy/Sell/Convert screen and Advanced on Binance.US.** Advanced uses the all-in defaults below. The simple screen stays **not backtestable** until its hidden spread is measured; the measurement spec is in `2026-12-03-binanceus-simple-buy-spread-spec.md`.

## Verdict on the first-round fixes

**Accepted.** The batch-6 fixes I asked for are in the revision. Published-fee arithmetic is right, BTC bps are corrected, Coinbase is costed at Intro 0.50%/0.90%, 0/0.02% is marked Advanced-only, the 7-day Binance.US ACH hold is cited from the official withdraw article, zero-book 24h volumes are ignored, and other names still need a pair-specific depth walk or are not treated as executable. The adopted Binance.US Advanced pass/fail defaults are the **stricter** of the two overseer defaults and sit **above** that evening's measured taker-taker all-in. Nothing in the adopted Advanced defaults is looser than my first-round 0.12%/0.18% RT figures.

## Fix-by-fix check

| Fix from the first review | Status | Check |
|---|---|---|
| Label every RT path; add maker-maker | **Accepted** | Section 7.2 has three labeled columns. Kraken T1 0.80 / 1.20 / 1.60, Binance.US 0.00 / 0.02 / 0.04, Coinbase Intro 1.00 / 1.40 / 1.80, Advanced 1 0.70 / 1.10 / 1.50, Exchange entry 0.80 / 1.00 / 1.20, Kraken T3 0.44 / 0.60 / 0.76, Gemini $0 1.20 / 1.80 / 2.40, Robinhood exchange entry 1.00 / 1.45 / 1.90. All of those sums match the published one-way rates. Rows are marked fees-only and are not pass/fail. |
| Correct the 10x BTC bps column | **Accepted** | Section 6.1: Kraken XBT/USD **0.019**, Coinbase BTC-USD **0.0019**, Binance.US BTCUSD **0.058**. The old "Coinbase BTC was 0.02 bps" line is now 0.002 bps (rounding of 0.0019). ETH, SOL, and Gemini BTC are unchanged and still correct. |
| Replace fee-only defaults with all-in + 2x; no silent 70 bp or 4 bp default | **Accepted** (see arithmetic below) | Section 7.1 forbids fee-only as pass/fail. Adopted Advanced taker defaults: BTC/ETH **0.14% RT**, survive **0.28%**; SOL **0.18% RT**, survive **0.36%**. The old 0.70% RT is not reused silently; it is reserved as a possible cross-venue stress and is not used to loosen the phi-test result. |
| Coinbase Advanced = Intro 0.50/0.90; do not proxy Exchange | **Accepted**, and the public-schedule gap is now filled | Official blog (Sep 16, 2026) and coinbase.com/advanced-vip table: Intro 0.50%/0.90%, Advanced 1 0.35%/0.75%. The Owner's live connector read is the same Intro row, volume $0. Exchange stays Exchange-only. I did not re-fetch those pages in this re-review. |
| 0/0.02% is Advanced/Spot only | **Accepted** | Sections 2.1 and 7.1. OCBS/simple is left out of the default model until a logged-in quote vs mid is measured. |
| Cite the Binance.US 7-day ACH hold | **Accepted** | Section 2.4 cites https://support.binance.us/en/articles/9842927-why-can-t-i-withdraw: 7-day (168-hour) hold, equal to the deposited USD and crypto bought with it, trading allowed, not waivable. |
| Ignore raw 24h volume on zero-book symbols | **Accepted** | Sections 2.2, 6.2, and 7.1. |
| Other names: pair-specific depth walk, or not executable | **Accepted — this rule survived** | Section 7.3, "Other / thin pairs" column: "No copied default. Pair-specific depth walk at the intended size, or the name is not treated as executable." 2x applies to that measured all-in. DOGE/ADA/AVAX are not copied onto a majors default. |

## Arithmetic of the adopted Advanced defaults (tighten-only)

O2 measured $10k impact vs mid (fees not included), recomputed from the saved JSON: BTC 1.72 + 3.42 = **5.14** bps; ETH 1.80 + 2.15 = **3.95**; SOL 6.66 + 3.04 = **9.70**. Adding the 4 bp taker-taker fee: **9.14 / 7.95 / 13.70** bps RT. The memo's "~9–11 / ~8–10.5 / ~14–18" range is those figures plus the cited O1 walks.

O1 $10k RT impact, as cited, adds correctly: 1.61+5.50=**7.11**, 5.68+1.35=**7.03**, 3.71+2.79=**6.50**, 7.47+6.46=**13.93**. Plus 4 bp fee: **11.11 / 11.03 / 10.50 / 17.93** bps RT.

Competing *defaults* for a marketable clip up to $10k:

| Pair | O2 rounded default | O1 stated floor | That evening's higher measured TT all-in | Adopted | 2x hurdle | Stricter? |
|---|---|---|---|---|---|---|
| BTC / ETH | 0.12% RT (6 bps/side) | **0.14% RT** | BTC 0.111%; ETH 0.105% | **0.14% RT** | **0.28%** (2 × 0.14, not 2 × 0.12) | Yes. Above both my default and the measured all-in. Hurdle was tightened with the default. |
| SOL | **0.18% RT** (9 bps/side) | No SOL default (0.14% was rejected for SOL) | 0.1793% (13.93 + 4) | **0.18% RT** | **0.36%** | Yes. Equals my default and is 0.07 bp above O1's measured all-in. |

Nothing adopted is looser than my first-round defaults. If a later measurement is higher than the default, the memo says to use the measurement. That is tighten-only and is accepted.

One residual, not a failed fix: a mechanical restatement of O1's walks using my "2 bp fee + worst side, applied to both legs" recipe would be 5.50×2+4 = **15 bps (0.15%)** for BTC and 7.47×2+4 = **18.94 bps (~0.19%)** for SOL. Those were not O1's stated defaults. The revision correctly took the stricter of the two *stated* defaults and stayed at or above measured taker-taker all-in. I am not requiring a further 1 bp tighten on that basis.

## Remaining issues (do not block acceptance)

1. **Interface question is now answered, and the memo is slightly stale.** Open question 4 and section 2.1 still say "until it is known which Binance.US screen the Owner uses." He uses **both**. Advanced trades should be costed at the adopted all-in defaults (0.14% / 0.18% RT, survive 2x). Simple Buy/Sell/Convert remains **not backtestable** until the hidden spread is measured (open question 5). A measurement spec is filed beside this review.
2. **Kraken ACH hold wording** in §1.3 still says official language holds "all crypto and fiat withdrawals for 7 days," and the memo declines to import Binance's "equal to the deposited amount" sentence onto Kraken. Other official Kraken pages say the hold equals the deposited or purchased amount and that trading is allowed. This is a wording discrepancy across official pages, resolved here in the stricter direction. Not a loosening. Trading during the hold remains allowed on both venues.
3. **Maker fills** are still not given a cheaper all-in default, which is correct until a fill model exists. Conservative fee leg is taker-taker.
4. Instant/simple spreads, DEX gas, and an official Coinbase the Owner's jurisdiction page remain open, as before. They do not change the Advanced book-fee ranking.

## Short note for Lead Brain (re-review)

The Researcher's fee-memo revision applies the batch-6 fixes, and I accept them: Binance.US Advanced pass/fail cost is now 0.14% round trip for BTC/ETH and 0.18% for SOL, with 2x hurdles of 0.28% and 0.36%, which is the stricter of the two overseer defaults and is above tonight's measured all-in. The Owner uses both Binance.US screens, so Advanced trades can use those defaults, but simple Buy/Sell/Convert is still not backtestable until its hidden spread is measured under the spec filed tonight.


# Venue alternatives (2026-12-03, 23:40 MST)

Reviewed `<brain-root>/references/2026-12-03-venue-alternatives.md` and the pointer at the end of `fees.md`. Spot-checked official fee and the Owner's jurisdiction/availability pages with WebFetch (and curl where WebFetch hit a bot check). I did not read other overseers' reviews. I did not invent numbers, place orders, or call any signed quote API.

## Verdict

**SHRINK as a reference.** Keep it as sensitivity and venue-info only. It does **not** loosen the binding 0.70% RT CEX / 2%-per-side DEX floor, and it does not tell anyone to move funds or change venue without the Owner's decision. Batch-06 book fees are consistent (Binance.US Advanced 0%/0.02%, Kraken Pro T1 0.40%/0.80%, Coinbase Intro 0.50%/0.90%). Touch-spread snapshots are timestamped (2026-12-03 23:10:28 MST), from public keyless endpoints, contain no API keys or quote IDs, and the bps arithmetic matches the saved bids and asks. Several new-venue fee tables could not be re-read tonight, the "cheapest all-in" column is really fee-plus-touch (or disclosed fee only), and a few the Owner's jurisdiction/source and wording fixes are needed before this is treated as a clean reference.

## What holds

- Front matter, section 0, the A-model note, and the `fees.md` pointer all say the 0.70% / 2%-per-side floors stay binding and that this file is sensitivity/venue info only. I found no instruction to transfer assets or open a new venue; logger adds are "for the Backtester to decide," and any live preview or test trade is left as the Owner's decision.
- Confirmed official pages: OKX US does not serve NY or the four listed territories (the Owner's jurisdiction is not excluded; page updated Sep 15, 2026). Crypto.com App officially lists the Owner's jurisdiction (help article, Sep 15, 2025). Swan Personal accounts are available to all US residents (help article). eToro 1% opening/closing spread; crypto not available in NV, HI, PR, USVI. SoFi fee tiers 1.90% / 1.50% / 1.25% / 0.90%, plus up to 0.10% on amount-entered orders. Webull: no direct trading fee, 1% spread on buy and sell (stablecoins excluded). Swan buy/sell 1% / 1%, withdrawals $0. Hodl Hodl ToS §2.2 prohibits US persons in every state. Bybit officially excludes the United States (page updated 2026-10-16).
- the Owner's jurisdiction money-transmitter licensing: the memo's substance is right, but it cited only a third-party law firm. Official sources say the same thing: the Owner's jurisdiction Division of Banking and Financial Institutions, "the Owner's jurisdiction Does Not Regulate Money Transmitters" (https://banking.mt.gov/BFID/mortgage-consumer-finance/), and the Division's July 2026 Blockchain Task Force final report ("the Owner's jurisdiction does not currently license money transmitters"). Absence of a jurisdiction row on a venue license page is therefore not proof of unavailability, and not by itself a positive "available in the Owner's jurisdiction" statement. The memo already treats Bitstamp and Coinbase that way; keep that distinction.

## Fees and spreads: measured vs claimed

- **Measured, with a timestamp:** section E touch spreads (and the raw JSON). These are top-of-book only, not size-aware and not instant-buy quotes, which the file itself states. Snapshot BTC/ETH/SOL bps recompute cleanly from the stored bids/asks (e.g. Binance.US BTC 0.056, Kraken BTC 0.019, Coinbase BTC 0.002, Gemini BTC 13.358, Uphold reference 43.769).
- **Published fees, not measured all-in:** the A1 "RT taker-taker + BTC touch" column is 2 × taker fee plus a one-crossing touch. For Binance.US that prints as **~4 bps**, with a parenthetical to the fees.md size-aware sensitivity (~14 bps BTC/ETH, ~18 SOL at $10k). The lead number is fee-plus-touch, not all-in, and sits far below the 0.70% floor. Relabel the column; do not title the table "cheapest all-in."
- **Disclosed but unmeasured tonight:** River/Strike typical or target spreads, Cash App 0.75% vs 1% conflict, Webull 1%, eToro 1%, SoFi tiers, Swan 1%, PayPal/Venmo fee ladders, Uphold official ranges. No logged-in preview vs mid was taken, which the file correctly flags as a gap. PayPal/Venmo "300-440 bps" is 2 × the published fee only; the official pages also charge an undisclosed spread, so that RT understates all-in.
- **Not re-verified in this spot-check:** Bitstamp and Crypto.com Exchange fee tables (bot wall / JavaScript). OKX US 0.20%/0.35% did not appear in the `/en-us/fees` HTML I retrieved. Uphold's official page confirms the Dec 2, 2026 update, spread-in-quote language, 18-second hold, and 4% notice, but the BTC/ETH 2.05%-2.20% and altcoin 2.45%-3.80% cells rendered as blank in my fetch. Leave those figures labelled as read by the Researcher on 2026-12-03, not independently re-checked here.

## Fixes

1. Rename A1 "cheapest all-in" and the ~4 bps Binance.US cell so they cannot be mistaken for a pass/fail cost. State fee+touch vs size-aware sensitivity vs the binding 0.70% floor on every ranking row.
2. Do not rank OKX US or Crypto.com Exchange as if they were fully measured, the Owner's jurisdiction-cleared book venues: OKX US touch was not measured on the US entity; Crypto.com Exchange US access is still UNVERIFIED.
3. Cite the official the Owner's jurisdiction Division / Task Force language on money-transmitter licensing, not only the third-party map. Keep "no license row" and "officially available" as separate claims.
4. Uphold location page (updated Nov 30, 2026): New York is in the "do not offer services" list; new accounts are unavailable in Louisiana and several US territories; **Georgia was not on the lists I read tonight**; the Owner's jurisdiction is still not listed. Correct the "Georgia and Louisiana / NY purchases only" wording against that page.
5. Swan official fees page also says no buy fee on a new client's first $250, and lists a Vault custody tier ($30/month flat to $150k, then 0.02%/month, cap $500/month) that the memo omitted.
6. Webull's 1% spread "may vary depending on market conditions"; do not treat 200 bps RT as a fixed cap.
7. Coinbase simple-buy "1% / 1.875%" in §2.2 over-simplifies fees.md §3.3 (those figures are the simple limit-order fees, not a standard ACH market-buy rate).
8. Opening line "every simple buy app is 1-4% per side" conflicts with the next sentence (River/Strike recurring and Cash App $2,000+ can be zero commission, with a spread still possible). Soften the headline.
9. Attach or re-capture the Bitstamp, OKX US, Crypto.com Exchange, and Uphold numeric fee tables so those new-venue rates are auditable. Stotz SSRN abstract 7540899 timed out on my fetch; confirm the URL still resolves.

Nothing in this file should be used to lower the 0.70% RT CEX floor or to move funds.


# Venue alternatives re-check (2026-12-03, 23:50 MST)

Verified sha256 of `<brain-root>/references/2026-12-03-venue-alternatives.md` is **d8f67a81540905675425dcab24d435f060a0be5789f4b62a76f7d240c609ead7**, matching the claimed hash (mtime 23:47 MST). The prior copy `.bak-234003` is **783841f00d769bd06b4f151becb383f40bc83823c7d88dc02dcf700fabebbedf**, matching 783841f0…. Diff is the 23:47 changelog plus the fixes below. I did not re-open other overseers' reviews. No fund-move or venue-change instruction appears in the new text.

## The nine O2 fixes

| # | Fix | Landed? |
|---|---|---|
| 1 | Relabel A1 off "cheapest all-in"; Binance.US ~4 bps not a pass/fail cost; state fee+touch vs size-aware vs the floor on ranking rows | **Yes.** Title is now published book fee+touch, sensitivity only. Binance.US row states fee+touch ~4 bps, size-aware ~14/18 bps at $10k, and "Floor remains 0.70% RT." |
| 2 | Do not rank OKX US or Crypto.com Exchange as fully measured, the Owner's jurisdiction-cleared book venues | **Yes.** Removed from numbered A1 ranks; listed under the table with the gaps (US-entity touch unmeasured; Exchange US access UNVERIFIED). |
| 3 | Cite official the Owner's jurisdiction money-transmitter sources; keep "no license row" vs "officially available" separate | **Yes.** Division page and July 2026 Task Force report are cited (fetch 23:40:51 MST, copies under `raw/research/sources/jurisdiction/`). Bitstamp stays UNVERIFIED. |
| 4 | Correct Uphold location wording against the Nov 30, 2026 page | **Yes.** NY is in "do not offer services"; Louisiana and listed territories for new accounts; "Georgia" is the country, not the US state; the Owner's jurisdiction is not listed, and that is not a positive availability claim. |
| 5 | Swan first $250 and Vault custody tier | **Yes.** |
| 6 | Webull 1% "may vary"; 200 bps RT is not a fixed cap | **Yes.** |
| 7 | Coinbase 1% / 1.875% are simple limit-order fees, not a standard ACH simple-buy rate | **Yes.** |
| 8 | Soften the "every simple buy app is 1–4% per side" headline | **Yes.** |
| 9 | Re-capture Bitstamp, OKX US, and Uphold fee tables; note Crypto.com T&C; PayPal/Venmo understates all-in; Stotz URL | **Yes, with the known partial.** Extracts exist under `raw/research/sources/` (Bitstamp 0.30/0.40, OKX Regular 0.2000/0.3500, Uphold BTC/ETH 2.05–2.20%). Crypto.com Exchange table was not re-captured (T&C 13.2(e)), as flagged. OKX VIP9 is marked UNVERIFIED and unused. Stotz URL noted as resolving via Firecrawl (~23:43 MST). |

## Leftover (floor wording — not a loosening of the rule as written, but it can be misread)

The file says the Kraken Pro cost rule in fees.md does not change, and that this document is sensitivity only. That is accepted. What is new, and should be tightened, is the repeated phrase **"2x hurdle (1.40% RT at the CEX floor)."** Under the Kraken-primary amendment (`1660d5a2…`), pass/fail is **max(2 × 0.80% + measured Kraken touch spread + size-aware slippage, 0.70% RT)**, and the result must also survive **2× that cost**. With 1.60% taker-taker fees the 0.70% component does not bind, and 2× the Kraken all-in is at least **3.20% RT**, not 1.40% (which is only 2 × 0.70%). The YAML `binding_rule` line still names only the 0.70% / 2%-per-side floors. Pointing at fees.md is not enough while 1.40% is printed as the hurdle. Fix: either drop the 1.40% shorthand or write the full Kraken-primary formula beside it. Do not use 1.40% as a pass/fail cost.

## Final verdict

**SHRINK as a reference**, narrowly, until that 1.40% hurdle line is aligned with amendment 1660d5a2. The nine requested fixes landed (fix 9 with the agreed Crypto.com partial). Nothing in the revision instructs moving funds or changing venue without the Owner's decision, and the fee+touch figures remain sensitivity only.
