# Overseer 1 verdict: Batch 06, US venue fee comparison

- Date: 2026-12-03 (review finished 22:05 MST, America/Denver)
- Reviewer: Crypto Overseer 1 (independent; no other overseer's verdict was read)
- Input: `<brain-root>/references/fees.md` (status: draft-for-overseer-review; researcher dated the book snapshot 21:57 MST)
- Researcher files were not modified. My live-book scratch work is in `reviews/overseer-1/batch-06-audit/`.

## Overall verdict: SHRINK

What is accepted: the published fee tables I re-read on official pages, the arithmetic of the fee-only round-trip rows, the "partly true only" reading of the Owner's "near-zero Kraken BTC" belief, and the ranking that Binance.US has the lowest *published* the Owner's jurisdiction book-trading fees (0% maker / 0.02% taker on BTC and other non-BNB pairs from the first trade; ACH is free; the Owner's jurisdiction is on the official supported list).

What is shrunk or blocked:

- Fee-only defaults are not all-in costs. Spread and slippage must be added, measured, and never assumed to be zero. The 1.20% / 1.60% Kraken figures, and the 0.02% / 0.04% Binance.US figures, are trading fees only.
- The Owner buys manually in the browser and is likely a taker (market or marketable limit). The conservative default is **taker-taker**, not maker-in / taker-out. A 0% maker assumption must not be the Backtester default for his style.
- Instant / simple-app / Robinhood market-maker routes stay unusable as complete defaults: commission may be zero or waived, but the spread is not disclosed and was not measured.
- DEX and Solana memecoin routes stay **REJECT** as complete defaults until gas, priority fees, pool/LP fees and size-aware slippage are measured. A platform fee alone (for example Jupiter 2 bps on SOL–USDC) understates the real cost.
- Coinbase Advanced is not "not found." Official public US entry rates exist and are **higher** than the Exchange table. Using Exchange 0.40% / 0.60% as a proxy would understate Advanced retail cost.

Nothing here was loosened. Under the risk limits, an understated cost would loosen backtest rules, so every default below is the more conservative figure I can support from official pages or from a measured lower bound.

## Per-item verdicts

| Item | Researcher claim | My verdict | What this means |
|---|---|---|---|
| The Owner's "near-zero Kraken BTC" belief | Partly true only; not near-zero all-in | **ACCEPT** | Kraken+ waives the 1% Instant *commission* up to $10k/month for $4.99/month after a 30-day trial. Spread and processing fees still apply. It does not cover Pro. Pro Tier 1 is 0.40% / 0.80%. |
| Kraken Pro spot table (T1 0.40/0.80; T3 0.22/0.38; T12 0.00/0.10) | Live schedule | **ACCEPT** | Verified on kraken.com/pro/fees, 2026-12-03. BTC/USD follows the standard table unless a discounted-pair list is read. I also did not capture that list; keep the standard (higher) rates. |
| Kraken+ terms | $4.99/mo or $49.99/yr; 0% fee to $10k/mo; app-only trial/monthly; not Pro | **ACCEPT** | Verified on kraken.com/app/kraken-plus and /app/fees. |
| Kraken Instant fees | 1% instant/recurring; 1.5% custom; up to $2 on small instant; 3% convert-small | **ACCEPT** | Verified. |
| Instant / OCBS / simple-app spreads (Kraken, Binance.US, Coinbase, Gemini, River) | Exist, size not disclosed, not measured | **ACCEPT the gap; REJECT as a backtest default** | Official pages say a spread is included. Strike is the exception, with a 0.21% *target* that may be higher or lower. |
| Kraken USD withdraw / ACH hold | ACH free; FedWire $4; SWIFT $13; 7-day ACH withdrawal hold | **ACCEPT** | Verified; page last updated 2026-11-04; page warns figures can change. |
| Kraken BTC / SOL withdraw | 0.000015 BTC; 0.005 SOL | **ACCEPT as of this date** | Verified on the Pro fees page. Fees can change. |
| Kraken the Owner's jurisdiction | Available; not offered to NY or ME residents; on-chain staking listed for the Owner's jurisdiction | **ACCEPT** | Verified; US page last updated 2026-03-30. |
| Stale Kraken marketing page | Claims $20k Kraken+ waiver and Pro starting 0.25%/0.40%; do not use | **ACCEPT** | Still present on kraken.com/learn/lowest-fee-crypto-exchange (dated 2026-01-21). Conflicts with live fee pages. |
| Binance.US spot 0% / 0.02% | All non-Tier-0 pairs, including BTC, any retail volume; 0.01% taker only at $500M 30d; Tier 0 is BNB/USD only at 0%/0.01% | **ACCEPT** | Verified on binance.us/fees. This covers **both BTCUSD and BTCUSDT**. There is no BTC-pair exclusion. The VIP table 0.0000%/0.0190% is the 5% BNB-pay discount (0.02 × 0.95 = 0.019). Do not use the BNB discount as the default unless the Owner actually pays in BNB. |
| Binance.US OCBS | Spread in the price; not the 0/2 bps spot rate; Advanced has no added spread | **ACCEPT** | Verified. |
| Binance.US ACH / card / wire | ACH free in and out; card 3.99%; wire out $25; crypto withdraw dynamic | **ACCEPT** | Verified. the Owner's jurisdiction is not in the BitGo (NY/NC) 0.05% withdraw list. |
| Binance.US the Owner's jurisdiction | Officially supported, full services, not crypto-only | **ACCEPT** | Verified; the Owner's jurisdiction is named under Supported States. Wisconsin is the only crypto-only state. Page says "Updated over a month ago." |
| Coinbase Advanced numeric schedule | Login-walled; not found; do not assume Exchange equals Advanced | **SHRINK the gap** | The advanced-fees page is still login-walled (WebFetch 403). But official public US rates are on the 2026-09-16 Coinbase blog and on coinbase.com/advanced-vip: US Intro **0.50% maker / 0.90% taker**; Advanced 1 ($10k) 0.35%/0.75%. These are higher than Exchange 0.40%/0.60%. Using Exchange as a proxy would understate cost. |
| Coinbase Exchange table | 0.40%/0.60% at $0–$10k, etc.; stablepair 0.45 bps; ACH free; wire $10/$25 | **ACCEPT for Exchange only** | Verified. Must not be used for Advanced. |
| Coinbase simple buy | Fee varies; spread included, size not disclosed; simple limit 1% plus a possible 1.875% Coinbase fee | **ACCEPT; REJECT as a complete default** | Verified on the public fees article. |
| Coinbase One | $4.99 / $29.99 / $299.99; caps $500 / $10k / unlimited; spread still applies; Advanced excluded from zero-fee; Preferred rebate 25% up to 100 USDC/mo | **ACCEPT the prices and caps; one promo unverified** | Prices, caps, spread, and Advanced exclusion verified. The help article also says the 1% simple limit fee is not covered, and the DEX *service* fee is not eligible. I did not find the "20% off first year on annual plans, ends Dec 15" line on the current One page. |
| Coinbase / Gemini / Robinhood / River / Strike jurisdiction pages | Not found | **ACCEPT the gap** | I also did not locate official state-support pages for those venues this run. Do not treat them as confirmed in the Owner's jurisdiction. |
| Gemini ActiveTrader | Dated 2026-09-01; $0 vol 0.60%/1.20%; $10k 0.40%/0.80%; $25k 0.25%/0.50%; named stables 0/0 | **ACCEPT** | Verified. |
| Gemini Mode / transfers | Mode dated 2026-02-15, fee+spread not disclosed; ACH free; debit 3.49%; PayPal 2.50%; USD wire $25 (footnote 2) | **ACCEPT** | The $25 wire is confirmed; the researcher's "$252" scrape note is a real footnote-concatenation artifact, correctly interpreted. |
| Robinhood exchange routing | $0–$10k 0.50%/0.95%; mid tiers as listed; "0.00%–0.02% goes to the executing partner (included)"; rollout caveat | **ACCEPT the used defaults; SHRINK the table** | Entry and the cited mid tiers match the official PDF (document id prefix 20261102). The PDF also has four omitted rungs: $500k–$1M 0.125%/0.06%; $1M–$5M 0.10%/0.04%; $5M–$10M 0.04%/0.02%; $10M–$25M 0.03%/0.01%; then $25M+ 0.03%/0.00%. Those omissions do not change the retail default. |
| Robinhood market-maker routing | "No commissions"; spread/markup not disclosed; RH is paid by MM rebates | **ACCEPT; REJECT as a complete default** | Verified, including the rebate language. All-in cost is unknown. |
| River | 1.00% one-time up to $1M; recurring 0% from 2nd weekly (or day 8); payroll 0% to $30k/mo; spread may apply; instant cash-out 1% (min $1, max $150) | **ACCEPT** | Verified. Article updated 2026-12-01 (researcher noted the read date but not this update stamp). Spread size still not disclosed on this article. |
| Strike | 0.89% at ≤$4,999.99/month, then the published ladder; recurring 0% trading fee after first week; payroll 0% to $20k/mo; target all-in spread 0.21% | **ACCEPT** | Verified, including the $100,000 → ~$100,210 example. The 0.21% figure is a *target*, not a guarantee. Availability / the Owner's jurisdiction still unread. |
| Cash App | Official fee page not retrieved | **ACCEPT the gap** | Do not invent third-party numbers. |
| Jupiter platform fee (SOL–stable 2 bps; else 0/5/10/50 bps) | Ultra table; Ultra superseded by Swap V2; V2 not read; chain fees unverified | **SHRINK** | The Ultra table matches the live Ultra page, including the deprecation warning. Official Swap V2 `/order` docs (developers.jup.ag/docs/swap) publish the **same** platform-fee ladder, including 2 bps for SOL–stable. `/build` has no Jupiter platform fee. Total `feeBps` can exceed the platform fee (for example gasless recoup). **REJECT 0.04% RT as a complete default**: priority/gas, pool/LP fees and slippage were not measured. |
| Uniswap v2/v3/v4 fee tiers and Dec 2025 protocol fees | v2 0.30%; v3 0.05/0.30/1%; v4 any; v4 protocol additive, cap 0.1%; gas not measured | **ACCEPT the published pool/protocol fees; REJECT as a complete default** | Gas and slippage unmeasured. |
| Live top-of-book snapshot at 21:57 MST | bookTicker spreads; Binance.US BTC 0.58 bps; Gemini ~10 bps; basis vs Coinbase | **SHRINK** | I cannot replay 21:57. The method (bookTicker only) understates executable cost: Binance.US top-of-book size is often dust, and bookTicker can disagree with depth. See measured spreads below. |
| Fee-only RT defaults (Kraken T1 1.20%/1.60%; Binance.US 0.02%/0.04%, etc.) | Arithmetic of entry+exit fees | **ACCEPT the arithmetic; SHRINK the use as all-in defaults** | 0.40 + 0.80 = 1.20 (maker-in / taker-out). 0.80 + 0.80 = 1.60 (taker-taker). These include only the published spot trading fee. They do **not** include spread, slippage, funding, borrow, or withdrawals. |
| "Binance.US is the cheapest confirmed-the Owner's jurisdiction book venue" | Clear published-fee winner | **ACCEPT for published fees; keep slippage in the all-in** | Even with a wider, thinner Binance.US book in my snapshot, $10k BTC taker-taker all-in was still far below Kraken T1 or Coinbase Exchange/Advanced entry fees. Instant routes remain unranked (spreads unknown). |
| Prior phi-test 0.70% RT, and batch-04 audit 0%/0.02% + 0.10% slippage | Tag tests with an explicit venue; 0.70% is a Kraken-ish figure | **SHRINK / revise the Binance.US placeholder** | See recommended defaults. 0.10% RT slippage was a placeholder, not a measurement. It was not exceeded for BTC/ETH clips up to $10k in my snapshot, but it **was** exceeded for SOL at $10k and for thinner alts. The 0.12% maker-in/taker-out all-in should not be the Owner's default. |

## Source checks

Official pages re-read 2026-12-03, after 22:00 MST, unless noted.

| Claim | Check | Result |
|---|---|---|
| Kraken Pro T1 0.40%/0.80%; T2 0.30%/0.60%; T3 0.22%/0.38% at $10k spot or $20k assets; T12 0.00%/0.10% at $10M | Fetched kraken.com/pro/fees | **Verified.** Also "Kraken Pro is free with no subscription fee." FAQ: makers are resting limits; takers are immediate fills / market orders. "We offer maker discounts on select spot pairs" is on the page; the pair list was not in the fetch. |
| Stable/FX/pegged start 0.20%/0.20% (USDT/USD, TBTC/BTC); USDG/USD 0.00%/0.01%; all USDe 0.00%/0.00% | Same page | **Verified.** |
| Kraken Instant 1% / 1.5% / up to $2; spread included, size undisclosed; Kraken may retain excess spread | Fetched kraken.com/app/fees | **Verified.** |
| Kraken+ $4.99/mo or $49.99/yr; 30-day trial, one per user; monthly+trial are app-only; web is annual only; 0% fees to $10k/mo on app/web Buy/Sell/Convert; not Pro; spreads and processing still apply; USD↔USDG does not count | Fetched /app/kraken-plus and /app/fees | **Verified.** |
| Marketing page "No trading fees for Kraken+ up to $20,000"; Pro "start at 0.25% / 0.40%" | Fetched kraken.com/learn/lowest-fee-crypto-exchange (dated 2026-01-21) | **Verified as stale and in conflict** with the live schedule. Correctly unused. |
| Kraken BTC withdraw 0.000015 BTC / min 0.000218; SOL 0.005 / min 0.011; deposits free | Pro fees page, deposit & withdrawal tab | **Verified.** |
| USD ACH deposit free, $1 min, 7-day withdrawal hold; debit $0.25+3.75%; FedWire deposit free; USD ACH withdraw free; FedWire withdraw $4; SWIFT $13; RTP 1.50% (max $50) | Pro fees page + support article updated 2026-11-04 | **Verified.** |
| Kraken not offered to NY or ME residents; the Owner's jurisdiction named in on-chain staking list | support.kraken.com US quick-start, updated 2026-03-30 | **Verified.** |
| Binance.US 0%/0.01% on BNB/USD only; 0%/0.02% on all other pairs until $500M 30d, then 0.01% taker; 5% off paying in BNB; VIP table 0.0000/0.0190 and 0.0000/0.0095; no subscription; not OCBS | Fetched binance.us/fees | **Verified.** Text and table are consistent if the VIP table is the BNB-discounted schedule. |
| Binance.US ACH free; wire in $0; card 3.99%; wire out $25; crypto withdraw dynamic; BitGo NY/NC 0.05% | Same page | **Verified.** |
| the Owner's jurisdiction supported on Binance.US | support.binance.us article 9842798 | **Verified.** Unsupported list matches the note (AK, CT, GA, ME, NY, NC, ND, OH, OR, TX, VT, WA, and territories). Onboarding-paused section was empty in this fetch too. |
| Coinbase advanced-fees login wall / 403 | WebFetch | **Verified** (403; not retried). Help article still says to sign in for numeric rates. |
| Coinbase Advanced US Intro 0.50%/0.90%; Advanced 1 0.35%/0.75%; ladder through VIP 8 0.00%/0.02% | Official blog 2026-09-16 and coinbase.com/advanced-vip | **Verified as official public figures.** The advanced-vip page warns criteria can change. Prefer the logged-in fees page if it ever conflicts; use the **higher** number. |
| Coinbase Exchange 60/40 bps at $0–$10k, then the published ladder; stablepair 0.45 bps; USDT-USDC/USD lost stablepair pricing 2025-05-01; ACH free; USD wire $10/$25 | help.coinbase.com Exchange fees | **Verified.** |
| Coinbase simple: fee at order time; spread included; simple limit 1% plus a possible 1.875%; Advanced has no spread; Lightning 0.2%; USDT withdraw 0.01% max 20 USDT; staking 35% standard, One 31.75/28.5/25.25 | help.coinbase.com pricing-and-fees | **Verified.** |
| Coinbase One prices and zero-fee caps; Preferred "25% off spot… up to 100 USDC/mo" and marketing "up to $100 in rebates"; Advanced, DEX fees, derivatives excluded from zero-fee; spread still applies | coinbase.com/one plus fees article | **Prices, caps, exclusion, and rebate language verified.** "20% off first year… ends Dec 15" **not found** on the current One page. |
| Gemini ActiveTrader dated 2026-09-01; $0 0.60%/1.20%; $10k 0.40%/0.80%; $25k 0.25%/0.50%; RLUSD/USD, USDC/GUSD, GUSD/USD 0/0; other stables 0/0.01% | gemini.com/fees/activetrader-fee-schedule | **Verified.** |
| Gemini Mode dated 2026-02-15; Instant/Recurring include a spread, size not disclosed | gemini.com/fees/gemini-fee-schedule | **Verified.** |
| Gemini transfers dated 2026-01-20; ACH free; debit 3.49%; PayPal 2.50%; USD wire $25 footnote 2 ("same day option"); "Gemini does not pocket the fee" | gemini.com/fees/transfer-fee-schedule | **Verified.** |
| Robinhood MM routing "No commissions"; exchange-routing ladder; 0.00%–0.02% to partner included in the fee; reduced/standard may not be available to all yet; staking 25% | Help article + official PDF | **Entry and cited mid tiers verified.** Four mid rungs omitted from the note's table (see errors). |
| River 1.00% / recurring / payroll $30k / instant cash-out 1% min $1 max $150 / spread may apply | support.river.com fees article, updated 2026-12-01 | **Verified.** Linked spread article still unread. |
| Strike fee ladder, recurring/payroll waivers, 0.21% target spread and $100,000 example | strike.me trading-fees page | **Verified.** |
| Jupiter Ultra fee table and deprecation | developers.jup.ag/docs/ultra/fees | **Verified.** |
| Jupiter Swap V2 `/order` platform fees (same ladder, including SOL–stable 2 bps) | developers.jup.ag/docs/swap | **Verified**, filling the "V2 not read" gap. Gas/priority/slippage still unmeasured. |
| Uniswap v2 0.30%; v3 0.05/0.30/1%; v4 any 0–100%; protocol fees active as of Dec 2025; v4 additive, cap 0.1% | developers.uniswap.org fees page | **Verified.** |

## Arithmetic

All fee-only round-trip rows in section 7 check out, and they include **only** the published maker/taker (or platform/pool) fee:

- Kraken T1: 0.40 + 0.80 = **1.20%** maker-in / taker-out; 0.80 + 0.80 = **1.60%** taker-taker.
- Kraken T3: 0.22 + 0.38 = **0.60%**; 0.38 × 2 = **0.76%**.
- Binance.US: 0.00 + 0.02 = **0.02%**; 0.02 × 2 = **0.04%**. BNB-pay: 0.019 and 0.038.
- Coinbase Exchange $0–$10k: 0.40 + 0.60 = **1.00%**; 0.60 × 2 = **1.20%**.
- Gemini $0: 0.60 + 1.20 = **1.80%**; 1.20 × 2 = **2.40%**. $10k and $25k rows also check.
- Robinhood $0–$10k: 0.50 + 0.95 = **1.45%**; 0.95 × 2 = **1.90%**.
- Jupiter SOL–USDC platform only: 2 bps × 2 = **0.04%**.
- Uniswap v3: 5 bps × 2 = **0.10%**; 30 bps × 2 = **0.60%**.

0.40 / 0.80 are **per side**, not an average. A round trip is not 0.80%, and it is not 1.20% unless the entry is a resting maker fill. For a manual market buyer, 1.60% is the matching Kraken T1 number.

## Errors and gaps that matter

1. **Coinbase Advanced was treated as not found, but official public US rates exist.** The login wall is real, and the researcher was right not to invent a number and right not to equate Exchange with Advanced. The miss is the 2026-09-16 blog and the advanced-vip table. US Intro is 0.50% / 0.90%, which is *worse* than Exchange 0.40% / 0.60%. A proxy would have understated cost.
2. **The Robinhood PDF table in the note skips $500k–$25M.** The retail defaults used from the table are still correct.
3. **The 21:57 MST snapshot used bookTicker only.** On Binance.US, the touch is often a few tens of dollars wide and can move or disagree with depth within seconds. A 0.58 bps BTC "spread" is not an executable cost for a normal retail clip. This understates slippage if used as a default.
4. **Coinbase One "20% off first year on annual plans, ends Dec 15"** was not on the One page I fetched at 22:05 MST. Leave it unverified. It does not affect the Backtester defaults.
5. **Jupiter Swap V2 `/order` fees were readable** and match the Ultra ladder. The "V2 not read" gap can be closed for the *platform* fee only. It does not close gas, priority, LP or slippage.
6. No invented Instant-buy markups, and no invented "typical" gas. Those gaps were handled correctly.

I did not independently locate official jurisdiction pages for Coinbase, Gemini, Robinhood, River or Strike, so that gap stands.

## Measured spreads (my snapshots, not Instant quotes)

These are order-book bid/ask and size-aware impact versus the depth mid. They are a **lower bound** for a marketable order at that moment, not a robust average, and not an Instant-buy markup. Mid prices also differ across venues (basis), as the researcher noted.

**First print, 2026-12-03 22:02:17 MST**, Binance.US `bookTicker` only:

| Pair | Bid | Ask | Mid | Spread | Spread / mid | Size at touch (bid / ask, USD) |
|---|---|---|---|---|---|---|
| BTCUSD | 51,597.02 | 51,597.34 | 51,597.18 | 0.32 | 0.62 bps | $20 / $39 |
| BTCUSDT | 51,684.54 | 51,684.72 | 51,684.63 | 0.18 | 0.35 bps | $38 / $38 |
| ETHUSD | 1,571.26 | 1,571.33 | 1,571.295 | 0.07 | 0.45 bps | $2,100 / $21 |
| SOLUSD | 67.24 | 67.25 | 67.245 | 0.01 | 1.49 bps | $12 / $23 |

A depth pull immediately after this BTCUSD print did **not** match (depth top 51,569.19 / 51,577.56). That is why bookTicker-only spreads are not a safe default.

**Size-aware snapshot, 2026-12-03 22:03:21 MST**, Binance.US depth (impact vs depth mid). Raw JSON: `reviews/overseer-1/batch-06-audit/spreads-2026-12-03-2203-MST.json`.

| Pair | Depth-top spread | $100 buy / sell | $1,000 buy / sell | $10,000 buy / sell | $10,000 RT impact |
|---|---|---|---|---|---|
| BTCUSD | 2.50 bps | 1.25 / 2.30 bps | 1.25 / 3.64 bps | 1.61 / 5.50 bps | **7.11 bps** |
| BTCUSDT | 2.04 bps | 1.02 / 1.02 bps | 4.19 / 1.02 bps | 5.68 / 1.35 bps | **7.03 bps** |
| ETHUSD | 1.27 bps | 2.70 / 1.03 bps | 3.07 / 1.19 bps | 3.71 / 2.79 bps | **6.50 bps** |
| SOLUSD | 5.94 bps | 2.97 / 2.97 bps | 2.97 / 3.16 bps | 7.47 / 6.46 bps | **13.93 bps** |
| XRPUSD | 2.38 bps | 1.99 / 1.19 bps | 2.34 / 2.29 bps | 4.44 / 4.38 bps | **8.82 bps** |
| DOGEUSD | 5.40 bps | 4.25 / 2.70 bps | 5.31 / 2.70 bps | 13.71 / 11.19 bps | **24.90 bps** |
| ADAUSD | 6.48 bps | 4.49 / 4.49 bps | 5.00 / 5.33 bps | 17.60 / 15.19 bps | **32.79 bps** |
| AVAXUSD | 8.17 bps | 8.34 / 8.36 bps | 12.36 / 8.92 bps | 246.87 / 20.42 bps | **thin book; not a usable default** |

Same minute, other venues, depth/book (not Instant):

| Venue | Pair | Top spread | $1,000 / $10,000 buy impact vs mid |
|---|---|---|---|
| Kraken | XBT/USD | 0.02–0.17 bps (ticker vs depth) | 0.98 / 1.22 bps |
| Kraken | ETH/USD | 0.06–1.53 bps | 0.80 / 2.09 bps |
| Kraken | SOL/USD | 1.49 bps | 0.74 / 0.74 bps |
| Coinbase Exchange | BTC-USD | 0.002 bps | 0.13 / 0.48 bps |
| Coinbase Exchange | ETH-USD | 0.95–1.46 bps | 0.73 / 0.78 bps |
| Coinbase Exchange | SOL-USD | 2.97 bps | 1.49 / 2.56 bps |
| Gemini | BTCUSD | 17.8–23.7 bps | book was wide; do not copy Coinbase tightness |

Coinbase Exchange ticker time on this pull: 2026-12-04 05:03:31 UTC = 2026-12-03 22:03:31 MST.

Reading: Binance.US published fees are much lower than Kraken or Coinbase, but its executable spread for a $1k–$10k clip is wider than Coinbase or Kraken in this snapshot, and SOL/alts are wider still. A 0.10% (10 bps) *round-trip* slippage placeholder covers BTC/ETH up to $10k here (~6–8 bps measured) and does **not** cover SOL at $10k (~14 bps) or thinner alts.

## Recommended conservative cost defaults

Rule: tag every backtest with venue, pair class, and order type. Default the Owner's manual browser flow to **taker-taker**. Add measured slippage; never assume zero. If a later measurement is *higher* than the floor below, use the measurement. Do not use a lower number without a new measured series. Withdrawal, funding and borrow fees stay out of the RT default unless the test actually incurs them.

| Use case | Fee default (RT) | Slippage / spread | Conservative all-in to use until a better series is measured | Status |
|---|---|---|---|---|
| **Binance.US spot, BTC or ETH, USD or USDT, manual taker, clips up to ~$10k** | 0.04% (0.02% + 0.02%) | At least 0.10% RT as a floor (placeholder). Tonight's $10k impact was ~0.07%. | **0.14% RT** | Fee accepted. Slippage is a floor, not a forecast. Must re-measure for larger size or stressed books. |
| Binance.US spot, same, if the test *models a resting limit that actually fills*, then a taker exit | 0.02% (0.00% + 0.02%) | Same 0.10% floor, plus unfilled-queue / adverse-selection risk (unmeasured) | 0.12% is a fee+floor figure only; do **not** use this as the Owner's default | Maker fill is not the manual-buyer base case. |
| Binance.US SOL | 0.04% taker-taker | **Unknown, must measure.** Tonight $10k RT impact was already 0.14%, above the 0.10% floor. | Do not use 0.14% all-in. Stay "must measure." | **REJECT 0.10% slippage as a SOL default** |
| Binance.US other alts / thin pairs | 0.04% taker-taker | **Unknown, must measure** at the intended size. Tonight ADA/DOGE $10k was 0.25–0.33% impact; AVAX was not meaningfully fillable at $10k without walking a thin book. | No invented default | **REJECT** any copied BTC slippage |
| Binance.US One Click Buy/Sell | Not the 0/2 bps schedule | Spread not disclosed, not measured | No complete default | **REJECT** |
| **Kraken Pro T1, manual taker** | **1.60%** | Add measured book impact (tight for BTC/ETH/SOL in this snapshot, but not zero) | 1.60% + measured slippage. Do not default to Tier 3 (0.76%) unless $10k 30-day volume or $20k assets is documented. | Fee accepted. |
| Kraken Pro T1, maker-in / taker-out, only if limits are modeled | 1.20% | Same | 1.20% + measured slippage; fill risk unmeasured | Not the manual default. |
| Kraken Instant, with or without Kraken+ | 1% without +; 0% commission with + up to $10k/mo, plus $4.99/mo after trial | Spread **unknown, must measure** | No complete default | **REJECT** |
| **Coinbase Advanced, US Intro, manual taker** | **1.80%** (0.90% + 0.90%), from the 2026-09-16 blog / advanced-vip table | Add measured book impact (Coinbase BTC/ETH were tight here) | 1.80% + measured slippage, pending a logged-in confirm; if that page differs, use the higher figure | **Do not use the Exchange table.** |
| Coinbase Advanced, US Intro, maker-in / taker-out, only if limits are modeled | 1.40% (0.50% + 0.90%) | Same | 1.40% + measured slippage | Not the manual default. |
| Coinbase Advanced, US Advanced 1 ($10k 30d or $500k USDC), taker-taker | 1.50% (0.75% × 2) | Same | Only if that tier is documented. | |
| Coinbase Exchange (only if the test is literally Exchange) | T1 taker-taker 1.20%; $10k–$50k taker-taker 0.80% | Add measured | Fees accepted for Exchange only. | |
| Coinbase simple buy / One zero-fee simple | Commission may be 0 under a cap | Spread **unknown, must measure**; One does not cover Advanced | No complete default | **REJECT** |
| Gemini ActiveTrader, $0 vol, manual taker | **2.40%** | Book was 18–24 bps wide in this snapshot; **must use a measured Gemini spread**, not a Coinbase copy | 2.40% + measured slippage | |
| Robinhood exchange routing, $0–$10k, manual taker (standard/taker) | **1.90%** | Add measured | Only if exchange routing is actually used. Rollout may not apply to every account. | |
| Robinhood market-maker routing | 0% commission | Spread / markup **unknown, must measure** | No complete default | **REJECT** |
| River / Strike one-time or recurring | Published commission (River 1% one-time, 0% recurring after the first qualifying order; Strike 0.89% entry, 0% recurring after first week). Strike official *target* spread 0.21% (variable). River spread undisclosed. | Spread mostly **unknown, must measure**. For Strike, 0.21% is a target, not a cap. | No complete trading-backtest default. the Owner's jurisdiction unconfirmed. | **REJECT** as a strategy-cost default until spread is measured |
| **Jupiter / Solana DEX, including memecoins** | Platform: 2 bps SOL–stable on `/order`; 10 bps "everything else"; 50 bps if token age < 24h. `/build` has no Jupiter platform fee. Plus the **pool/LP fee** of the route, which is not the platform fee. | Gas, priority, tips, price impact and slippage: **unknown, must measure** at the intended size. User-set `slippageBps` is a tolerance, not a cost. | No complete default. Do not enter 0.04% RT, or any other platform-only number, as the cost. | **REJECT** |
| **Uniswap on Ethereum or Base** | Pool fee 0.05%, 0.30% or 1% (v3) or 0.30% (v2), plus any v4 protocol add-on (swapper-paid, cap 0.1%) if the pool is v4 | Gas and slippage **unknown, must measure**. Mainnet gas can dominate a small notional and was not measured. | No complete default. | **REJECT** |

### Batch-04 cost revision

The earlier audit used Binance.US **0% maker / 0.02% taker plus a 0.10% round-trip slippage placeholder = 0.12%**. That should be revised, not loosened:

- For the Owner's manual style on Binance.US BTC/ETH, use **taker-taker 0.04% + at least 0.10% slippage = 0.14% RT**.
- Keep 0.10% RT slippage only as a *minimum floor* for small BTC/ETH clips. It understated SOL and thinner alts in tonight's book, so those stay "must measure."
- The phi-test conclusion (no edge vs placebo; net still negative after lower costs on the hourly rule) is not loosened by this change. Any later test must use the revised default or a measured higher figure.

## Bottom line for the Backtester

Accept the official fee tables and the fee-only arithmetic. Do not treat those rows as all-in costs. Default the Owner to taker pricing. Binance.US remains the cheapest *published-fee* the Owner's jurisdiction book venue, at **0.14% RT** all-in for small BTC/ETH taker clips until slippage is measured more carefully — and that 0.14% is a floor, not a license to assume tighter fills. Instant widgets, Robinhood MM routing, and every DEX/memecoin route stay rejected as complete defaults until the missing spread, gas and impact are measured.

---

# Re-review 2026-12-03 (22:19 MST)

- Input: revised `<brain-root>/references/fees.md` (mtime 22:16 MST; 545 lines). Researcher files were not modified. Other overseers' verdict files were not read.
- A byte-for-byte prior copy of fees.md was not found on disk. The diff below is against the 21:57–22:00 MST draft I reviewed earlier this evening (and against my first-round errors).
- Coinbase One HTML was re-fetched at 22:18 MST. Binance.US "Why can't I withdraw?" and the official River spread article were re-read.

## Overall verdict on the revision: SHRINK

Most first-round errors are fixed, the fee-only arithmetic is extended correctly (including a labeled maker-maker path), and the adopted Binance.US BTC/ETH default of **0.14% RT** plus a 2x sensitivity of **0.28%** is consistent with my earlier floor. Nothing in the adopted pass/fail numbers is looser than my first-round floors.

The revision is not a clean ACCEPT. Three points still need to be held tight:

1. The SOL **0.18% RT** default equals one $10k snapshot (my 13.93 bps impact + 0.04% fees = 17.93 bps), not a series. Keep it only as a **minimum floor**, with a mandatory re-measure at the intended size and hours before any paper or live promotion. The 2x figure (0.36%) is a sensitivity hurdle only and must never be used to justify a cost below 0.18%.
2. "The Owner's live Coinbase Intro tier" is an **unverified agent report** in this re-review (see below). The official public US Intro rate of 0.50% / 0.90% still stands as the Advanced default.
3. The pass/fail wording "fees + measured spread (full bid-ask as a floor) + size-aware slippage" can be read as stacking the touch spread on top of a mid-to-VWAP walk, which would double-count the spread. The *adopted numbers* do not do that. Clarify: use the **greater of** the touch round-trip spread and the size-aware impact versus mid, then add fees. Do not add both.

DEX and Solana memecoins being in scope for research and paper testing does not loosen the cost rule. Those tests still have no complete default and do not count until gas, priority/tips, pool/LP fees, and size-aware slippage are measured at the intended size.

## Per-fix status (first-round errors and shrinks)

| First-round item | Status | Notes |
|---|---|---|
| BTC spread/mid bps in the 21:57:41 MST snapshot were 10x too high (Kraken 0.19, Coinbase 0.019, Binance.US 0.58). I missed this arithmetic error in the first review. | **Fixed** | Recomputed from the same printed bids/asks: 0.10 / 51,673.75 × 10,000 = **0.019 bps**; 0.01 / 51,688.045 × 10,000 = **0.0019 bps**; 0.30 / 51,723.19 × 10,000 = **0.058 bps**. The "Coinbase BTC was 0.02 bps" line is now **0.002 bps**. ETH, SOL, and Gemini BTC were already correct, and remain so. The note correctly says not to use these tight touches as the executable default. |
| Coinbase Advanced treated as "not found"; Exchange must not be a proxy | **Fixed** | Official blog (2026-09-16) and coinbase.com/advanced-vip are now the source. US Intro **0.50% / 0.90%**; Advanced 1 **0.35% / 0.75%**. Exchange stays Exchange-only. Taker-taker Intro **1.80%**, mixed **1.40%**, maker-maker **1.00%** (fees only) all check out. |
| "The Owner's live connector tier is the same Intro 0.50/0.90" | **Not independently verified** | Evidence is prose from Backup (~22:05 MST) and the Researcher (later the same evening) describing a read-only `coinbase_fees` call: pricing_tier Intro, maker 0.005, taker 0.009, 30-day spot volume $0, amount_to_next_tier $10,000, total_balance $0.00. I did not see a raw payload or screenshot, and I did not re-query the connector. Treat the live-tier *match* as an **unverified agent report**. The official public Intro schedule is still the right default. Do not step down to Advanced 1 unless a re-readable account snapshot shows that tier. |
| Fee-only defaults used as all-in / pass/fail | **Fixed** | Section 7.1: pass/fail is fees + measured spread + size-aware slippage; fee-only is not allowed as pass/fail. Paths are labeled fees-only. Taker-taker is the conservative fee leg unless maker fills are demonstrated. See the wording caveat under new issues. |
| 0.40/0.80 "per side" vs 1.20%/1.60% RT | **Fixed** | Three labeled paths: Kraken T1 **0.80% / 1.20% / 1.60%**; Binance.US Advanced **0.00% / 0.02% / 0.04%**, all fees only. Arithmetic is correct. Taker-taker is the conservative fee leg. |
| 0.0190% presented without making clear it is the BNB discount | **Fixed** | Stated as the 5% BNB-pay discount and **not the default**. |
| Binance.US 0%/0.02% applies to which pairs; USD vs USDT; OCBS excluded | **Fixed** | "All other pairs, including BTC and listed memecoins"; both BTCUSD and BTCUSDT; Advanced/Spot only, not OCBS. The note also says not to cost the Owner's manual buys at 0/0.02% until the screen (Advanced vs OCBS) is known. Keep that restriction. |
| Robinhood PDF rungs $500k–$25M omitted | **Fixed** | $500k–$1M 0.125%/0.06%; $1M–$5M 0.10%/0.04%; $5M–$10M 0.04%/0.02%; $10M–$25M 0.03%/0.01%; $25M+ 0.03%/0.00%. Matches the official PDF I read earlier. |
| bookTicker-only snapshot understates executable Binance.US cost | **Fixed** | Section 6.1 now flags dust-sized touches and cites my 22:02:17 MST $20/$39 example. Defaults use a depth walk, not the 0.058–0.62 bp touch. |
| Coinbase One "20% off first year… Ends Dec 15" not found in my 22:05 MST WebFetch | **Fixed / now verified** | The researcher kept the banner and said a ~22:10 MST scrape still showed it. My WebFetch markdown still omitted it at 22:18 MST, but a curl of coinbase.com/one at **22:18 MST** contains the exact text: "20% off your first year on annual plans. Ends Dec 15." It was in the HTML all along; the markdown conversion dropped a banner. The line may stay. |
| Official 7-day Binance.US ACH/card hold not cited in the first draft | **Fixed / verified** | Official article https://support.binance.us/en/articles/9842927-why-can-t-i-withdraw (updated today, 2026-12-03): ACH, credit, debit, and Apple/Google Pay deposits are pre-credited for **trading**, but the USD equivalent, including crypto bought with those funds (including USDT), cannot be withdrawn for **7 days / 168 hours**. The hold cannot be waived. Crypto deposits are not subject to this 7-day hold. The note's wording matches. Kraken's 7-day ACH hold of *all* withdrawals was already verified. |
| Jupiter V2 platform fees unread; 0.04% RT used as a complete DEX default | **Fixed** | V2 `/order` ladder is in (SOL–stable 2 bps, same as Ultra). Backup's $100–$10k SOL/USDC `/order` samples (2.68–4.45 bps RT at 22:04:43 MST) are labeled as one evening, one pair, and still missing `/execute` priority, tips, and MEV. **No DEX test counts until those are measured.** That is the right rule, including now that DEX/Solana memecoins are in scope for research and paper testing. |
| Uniswap / gas unmeasured complete default | **Fixed** (still rejected as complete) | Pool/protocol fees remain published; gas snapshots are attributed and assumption-flagged; no complete default. |
| Instant / MM / River / Strike complete defaults | **Fixed** (still rejected as complete) | River typical buy **0.25%** / sell **0.50%** is now sourced to the official spread article (re-read by me 2026-12-03; updated 2026-10-02). Those are typical and variable, and the note still gives **no complete trading-backtest default**. Strike 0.21% remains a target, not a cap. |
| ADA / DOGE / AVAX and thinner alts must be measured | **Fixed** (still must measure) | Adopted table: "No copied default. Pair-specific depth walk at the intended size, or the name is not treated as executable." My $10k RT impacts are cited: DOGE 24.90 bps, ADA 32.79 bps, AVAX not usable. Listed-memecoin *touches* at 22:07:17 MST (DOGE 5.39 bps through FLOKI 592.64 bps) are bookTicker only and correctly treated as evidence that the 2–4 bp fee is not the story, not as all-in defaults. |
| Batch-04 0.12% placeholder should be revised up, not loosened | **Fixed** | Replaced by **0.14% RT** for Binance.US BTC/ETH manual taker, and the test must also survive **0.28%**. The negative phi-test result is not loosened. |
| Maker 0% as the Owner's default | **Fixed** | Taker-taker is the conservative fee leg unless maker fills are demonstrated. Mixed/maker-maker may be used only as a sensitivity, "not as a loosening of the primary result." |

## New numbers: SOL 0.18%, the 2x hurdle, and stacking

**SOL 0.18% RT.** Arithmetic against my 22:03:21 MST snapshot is correct: 13.93 bps size-aware $10k RT impact + 0.04% taker-taker fees = **17.93 bps ≈ 0.18%**. The note also cites an Overseer 2 walk 13 seconds earlier (I did not re-read that file) of 9.70 bps impact, which plus 4 bps would be only ~0.14%; they adopted the **more conservative** 0.18% figure, which is shrink-only relative to that earlier print. I still do not treat 0.18% as a standing typical cost. It is a **single-evening, single-clip floor**. Keep all of the following, none of which may be relaxed:

- 0.18% is a minimum. If a later measurement is higher, use the measurement. Do not use a lower number without a new measured series.
- Re-measure at the intended size and hours before paper or live promotion. A quieter or more stressed book can differ; the two pulls 13 seconds apart already disagreed (9.70 vs 13.93 bps impact).
- Do not copy 0.18% onto ADA, DOGE, AVAX, listed memecoins, or unlisted DEX names.

**BTC/ETH 0.14% RT.** This remains my conservative floor (0.04% fees + 0.10% RT slippage). It sits above tonight's measured all-in (~9–11 bps BTC, ~8–10.5 bps ETH) and above the researcher-cited 0.12% alternative. Accept as the pass/fail default for Advanced taker clips up to $10k, until a higher measurement appears. Still a floor, not a forecast.

**2x hurdle (0.28% BTC/ETH, 0.36% SOL).** Arithmetic is correct (2 × 0.14, 2 × 0.18). The note's language is right: it is a **sensitivity rule / test hurdle, not a measurement**, and a test that only works at the 1x default is not a pass. Confirm, so this can never be read as loosening: the 2x hurdle does **not** authorize a base cost below 0.14% / 0.18%, and it does not replace a measured series. A pass at 0.36% is not a reason to cost SOL at less than 0.18%.

**Possible double-count in the rule text.** Size-aware impact versus mid already includes crossing the touch. The adopted 0.14% / 0.18% numbers add fees to impact (or to a 0.10% floor), and do not add the bid-ask a second time. Implement the rule as the greater of touch RT spread and size-aware RT impact versus mid, plus fees.

Overseer 2's raw depth rows were not re-checked in this re-review (those files were not opened). The adopted defaults do not depend on taking the tighter of the two snapshots.

## Defaults that stand after this re-review

These are unchanged from the revision except for the shrinks above (re-measure rule, unverified live-tier claim, no double-counting, 2x is not a loosening).

| Use case | Pass/fail default | Also survive | Status |
|---|---|---|---|
| Binance.US Advanced, BTC/ETH, USD or USDT, manual taker, clips ≤ $10k | **0.14% RT** | **0.28% RT** (2x sensitivity only) | Accept as a floor. Re-measure if size or hours differ; use any later higher measurement. Not for OCBS. |
| Binance.US Advanced, SOL, same style and size | **0.18% RT** (minimum floor from one $10k snapshot) | **0.36% RT** (2x sensitivity only) | **SHRINK:** mandatory re-measure before paper or live. Not a typical-cost claim. |
| Binance.US ADA, DOGE, AVAX, listed memecoins, other thin pairs | No copied default; depth-walk at intended size or treat as not executable | 2× the pair-specific measured all-in | **Must measure** |
| Binance.US OCBS / Instant / simple | No complete default | — | **REJECT** |
| Kraken Pro T1, manual taker | **1.60% fees + measured slippage** | 2× that all-in | Do not default to Tier 3 or to discounted-pair rates for BTC/ETH/SOL-USD |
| Coinbase Advanced, US Intro, manual taker | **1.80% fees + measured slippage** | 2× that all-in | Official public Intro schedule. Live-tier match is unverified here. Do not use the Exchange table. |
| Gemini ActiveTrader, $0 vol, manual taker | **2.40% fees + measured Gemini spread** | 2× that all-in | Do not copy Coinbase tightness |
| Instant, Robinhood MM, River, Strike | No complete trading-backtest default | — | **REJECT** until spread is measured at size (official typical/target figures are variable) |
| Jupiter / Uniswap / unlisted Solana memecoins | No complete default | — | **REJECT** as a complete default. In scope for research and paper testing only after gas, priority/tips, pool/LP, and slippage are measured at the intended size. A test without that measurement does not count. |

Batch-04 / phi-test costing should use the Binance.US BTC/ETH row (0.14%, survive 0.28%), not 0.70% or 0.12%.
