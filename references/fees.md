---
date: 2026-12-03
timezone: America/Denver (MST, UTC-7)
status: draft-for-overseer-review
batch: 06 (fee comparison, US-available venues)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner, the Owner's jurisdiction, USA)
revised: 2026-12-03 evening MST, after Overseer 1, 2 and 3 reviews, plus Backup Researcher gap fills
method: Official pages only for primary figures, with source URL and date read. No numbers invented. "not disclosed" = a fee or spread is said to exist but no fixed size is published. "not found" = not located on the official pages read. "THIRD-PARTY only" and "unverified" labels from the Backup Researcher are kept as given and are not used as the primary cost model. Instant-buy quotes were not measured (login required). No trades, fund moves, or sign-ups. user-Kraken MCP was down. Public REST tickers and a read-only user-Coinbase coinbase_fees call were used; no orders were previewed or placed.
---

> (Dec 6, 2026 5:26 PM, the Owner via Lead Brain): Binance.US is a real jurisdiction venue labelled "status per owner". venue status per owner. In venue tables it gets a full fee and net row, ranked among the jurisdiction venues by fee. Kraken stays the pass/fail venue. Binance.US is never used for selection or as a gate. This supersedes the Dec 5 "data only, never a trading venue" footnote treatment for Binance.US in those tables.

> (Dec 6, 2026 6:35 PM, Lead Brain: one jurisdiction venue list). One list for every table in this brain. Confirmed for the Owner's jurisdiction: Kraken Pro, Coinbase Advanced (venue status per owner), Gemini, Fidelity, and Binance.US ("status per owner"). Not confirmed: OKX US and Bitstamp, kept in the tables marked "the Owner's jurisdiction not confirmed". Crypto.com Exchange: kept as "the Owner's jurisdiction not confirmed" unless its official page says otherwise (the Exchange supported-countries page fetched 2026-12-06 18:37:13 MST had no state list in the HTML). Kraken stays the pass/fail venue. Binance.US is never a gate and is never used for selection. Official state-availability pages were re-read 2026-12-06 18:37 MST; snapshots and shas are in `references/2026-12-06-jurisdiction-venue-pages/`. This grouping supersedes any earlier jurisdiction grouping in this file that put OKX US in the confirmed set or left Coinbase Advanced or Fidelity out of it. Older venue rows below are not rewritten.

> Correction 2026-12-05 00:23 MST (the Owner's rule via Brain Architect 00:10, approved by Lead Brain 00:18): verdict wording below ("Do not use Kraken Instant or Coinbase simple buy as a \"cheap BTC\" default", "Avoid for \"cheap BTC\"") is withdrawn; facts: Kraken Instant is published at 1%; Coinbase simple buy has a variable fee plus an undisclosed spread; debit/credit card rails have published fees (Kraken $0.25+3.75%, Binance.US 3.99%, Gemini 3.49%, Cash App debit-funding up to 2%); Instant widgets include hidden or undisclosed spreads; Gemini ActiveTrader at the $0-volume tier is 60/120 bps before a measured spread.

<!-- 2026-12-04 23:58 MST pointer, reworded 2026-12-05 00:16 MST: Jupiter Terms of Use (file dated 21 January 2025) state that Jupiter "does not interact with digital wallets located in, established in, or a resident of the United States." Cost figures below are research measurements by a US-located reader, with that Terms fact attached. See references/2026-12-05-jupiter-wording-correction.md, references/2026-12-04-jupiter-research-only-flag.md and references/2026-12-04-jupiter-terms-check.md. -->


# Revisions (2026-12-03, evening, America/Denver)

This is a revision of the first draft of `<brain-root>/references/fees.md`. Fee schedules that the Overseers accepted are unchanged except where an official page was re-read or a documented gap was filled. Cost *defaults* are tightened, not loosened.

## Overseer verdicts (first-round reviews of the 21:57-22:00 MST draft)

| Overseer | File | Verdict |
|---|---|---|
| **Overseer 1** | `<brain-root>/raw/reviews/overseer-1/2026-12-03-batch-06-fees-verdict.md` (scratch: `overseer-1/batch-06-audit/`) | **SHRINK.** Fee tables and fee-only arithmetic accepted. Fee-only defaults are not all-in. Coinbase Advanced US Intro is public at 0.50%/0.90% and must not be replaced by the Exchange table. |
| **Overseer 2** | `<brain-root>/raw/reviews/overseer-2/2026-12-03-batch-06-venue-fees-review.md` (depth JSON: `2026-12-03-batch-06-binanceus-depth-snapshot.json`, `time_local` 2026-12-03 22:03:07) | **ACCEPT** the published-fee ranking. **SHRINK** the cost defaults. All-in = fees + measured spread + size walk; every result must also survive a **2x** hurdle (O2's wording; recorded here as a sensitivity check, with pass/fail bound by the 0.70% RT CEX / 2%-per-side DEX floor). |
| **Overseer 3** | `<brain-root>/raw/reviews/overseer-3/2026-12-03-batch-06-venue-fees-review.md` | **SHRINK.** Published CEX spot fee schedules **ACCEPTED**. Fee-only backtest defaults are **not**. |

Backup gap fills (sourced, dated, attributed below): `<brain-root>/references/2026-12-03-backup-fees-gaps.md` and `<brain-root>/references/2026-12-03-backup-kraken-pro-discounted-pairs.txt` (Backup Crypto Researcher, 2026-12-03).

## Changes in this revision

1. **BTC spread/mid bps in the 21:57:41 MST snapshot were 10x too high** (confirmed by recomputing from the same printed bids/asks: spread / mid x 10,000). Corrected: Kraken XBT/USD **0.019 bps** (was 0.19); Coinbase BTC-USD **0.0019 bps** (was 0.019); Binance.US BTCUSD **0.058 bps** (was 0.58). The slippage line that said "Coinbase BTC was 0.02 bps" is now **0.002 bps**. ETH, SOL, and Gemini BTC bps were already correct.
2. **Round-trip fee rows now have three labeled paths.** Kraken Pro T1: **0.80% maker-maker, 1.20% mixed (maker-in / taker-out), 1.60% taker-taker**, all **fees only**. Binance.US Advanced non-BNB: **0.00% / 0.02% / 0.04%**, fees only. Taker-taker is the conservative fee leg unless maker fills are demonstrated.
3. **Pass/fail cost is fees + measured spread + size-aware slippage.** A fee-only default is looser than reality and is not allowed as the pass/fail cost. **Binding pass/fail floor (team rule): CEX = max(taker-taker fees + max(touch RT spread, size-aware impact vs mid), 0.70% RT); DEX = max(measured all-in, 2% per side).** Also report a **2x sensitivity** on the measured all-in (O2); it never replaces the floor.
4. **Binance.US 0%/0.02% is the current published Advanced (Spot) schedule only**, launched 2026-04-22 08:00:17 MST, still live 2026-12-03, officially **"Fees subject to change."** It does **not** apply to One Click Buy/Sell. The blog/marketing comparison table (Kraken 0.25%/0.40%, Coinbase 0.60%/1.20%) is stale and is **not used**. The 0.0190% taker figure is the **5% BNB-pay discount**, not the default. Official 7-day (168-hour) ACH/card withdrawal hold is now cited.
5. **Listed vs unlisted memecoins** are spelled out: WIFUSDT and BONKUSD are listed Tier I (0%/0.02%); **WIFUSD is not listed**. Touch spreads can dwarf the fee (measured below). Unlisted names are DEX and are not cleared. Raw 24h volume on zero-book symbols is ignored.
6. **Coinbase Advanced is no longer "not found."** Official public US Intro is **0.50% maker / 0.90% taker** (official blog, Sep 16, 2026, and coinbase.com/advanced-vip, both re-read 2026-12-03). The Owner's live connector tier is the same Intro 0.50/0.90 (Backup ~22:05 MST; Researcher coinbase_fees later the same evening; 30-day spot volume $0). Advanced 1 is 0.35%/0.75%. The Exchange table stays Exchange-only and is **not** the Advanced default.
7. **Jupiter Swap V2 docs were read.** Platform fees match the Ultra ladder (SOL-stable 2 bps). Backup Researcher measured live SOL/USDC /order round trips of **2.68-4.45 bps** at $100-$10k (22:04:43 MST), mostly the 2 bps x 2 platform fee. Gas, LP/pool fees, /execute priority fees and tips, and MEV are still not a complete measured cost. **No DEX test counts until those are measured at the intended size.**
8. **Backup fills merged** with attribution, keeping their "unverified" and "THIRD-PARTY only" labels: Coinbase retail wires $10 in / $25 out; official jurisdiction pages for Gemini, Robinhood, River, and Strike; River typical spreads; Cash App fees and the conflicting 0.75% vs 1% spread pages; Solana base fee 5,000 lamports/signature; ETH/Base gas snapshot (gas-units assumption flagged); Kraken Pro **-0.02% on 634 pairs**, **excluding BTC/USD, ETH/USD, and SOL/USD**.
9. **Robinhood** official PDF rungs $500k-$25M were added (document id prefix 20261102).
10. **Coinbase One "20% off first year... Ends Dec 15"** was left in: Overseer 1 did not see it at 22:05 MST, but a live re-scrape of coinbase.com/one at about 22:10 MST on 2026-12-03 still shows that banner. The instruction was to remove it only if it was absent from the current page.

Open items that remain are in **section 9 Open questions**.

# US crypto venue fee comparison (for the Backtester)

- **Date read:** 2026-12-03, America/Denver (MST), with official-page and public-book re-reads through about 22:10 MST.
- **Audience:** Backtester cost model, plus a check of the Owner's belief that Kraken offers near-zero-fee BTC buys.
- **Rule:** every primary figure has a source URL and the date it was read. Stale marketing pages that conflict with a live fee schedule are called out and not used as the primary rate.

## Plain verdict on the Owner's "near-zero-fee Kraken BTC" belief

**Partly true only in a narrow sense, and not "near-zero" all-in.** (Accepted by Overseers 1, 2, and 3.)

What official pages actually say:

1. **Kraken Pro is not near-zero at retail volume.** The live schedule starts at **0.40% maker / 0.80% taker** on spot (Tier 1, $0+ 30-day volume). It only reaches 0.00% maker / 0.10% taker at $10M+ 30-day spot volume (or equivalent assets-on-platform). There is no subscription that waives Pro fees. A **-0.02%** discount exists on 634 selected spot pairs, but **BTC/USD, ETH/USD, and SOL/USD are not on that list**, so the standard 0.40%/0.80% still applies to those majors (Backup Researcher, official Pro fees page data, 2026-12-03). Source for the base table: https://www.kraken.com/pro/fees, read 2026-12-03.
2. **Kraken+ waives the Instant Buy/Sell/Convert *trading fee*, not the spread, and not Pro trades.** Members get **0% transaction fees on up to $10,000/month** of Buy, Sell, or Convert volume on the Kraken **app or web**. This **does not include** Spot, Futures, API, or OTC on Kraken Pro. **Spreads and payment-processing fees still apply.** Cost: **free 30-day trial, then $4.99/month or $49.99/year** (USD). Monthly billing and the trial are "offered exclusively through the Kraken mobile app"; Kraken Web currently supports annual plans only. Source: https://www.kraken.com/app/kraken-plus and https://www.kraken.com/app/fees, read 2026-12-03.
3. **Without Kraken+, Instant Buy is not cheap:** a **1% trading fee** on instant and recurring trades, **1.5%** on custom orders, and "small instant trades carry a fee of **up to $2** instead of the 1% fee," **plus an undisclosed spread**.
4. **The Instant Buy spread size is not disclosed** and was not measured (login required). Official language: the price "includes a spread"; Kraken "may retain any excess spread."
5. **There is no general zero-fee BTC/USD pair on Kraken Pro.** Zero or near-zero Pro rates apply to specific pairs (USDG/USD: 0.00%/0.01%; all USDe pairs: 0.00%/0.00%). BTC/USD follows the standard spot table.

**Bottom line for the Owner:** Kraken+ can waive the 1% Instant commission on up to $10k/month for $4.99, but you still pay a hidden spread, so it is not a documented near-zero all-in BTC buy. For order-book trading, retail Kraken Pro is **40/80 bps**. Among venues officially confirmed for the Owner's jurisdiction, **Binance.US Advanced (Spot)** has the lowest *published book fees* at **0%/0.02%** on BTC and other non-BNB pairs — current as of 2026-12-03, subject to change, and **not** the simple Buy/OCBS rate. All-in cost on Binance.US is higher than the 2-4 bp fee once spread and slippage are added (see section 7). jurisdiction residents can use Kraken, including on-chain staking.

A marketing page, https://www.kraken.com/learn/lowest-fee-crypto-exchange, claimed "No trading fees for Kraken+ up to $20,000" and stale Pro starting rates (0.25%/0.40%). Those figures **conflict** with the live fee pages and are not used. The Binance.US blog comparison table that lists Kraken at 0.25%/0.40% and Coinbase at 0.60%/1.20% is likewise stale and is not used.

## Snapshot comparison (spot BTC, retail / small volume)

All rates below are **published trading fees only** unless a spread is named. Instant-buy spreads are separate and usually not disclosed as a number. Mid-tier here means a volume a small active retail user might reach, not institutional.

| Venue / product | Entry maker / taker (fees only) | Mid-tier used here (fees only) | Instant / simple buy | ACH deposit | BTC / SOL / USD withdraw | the Owner's jurisdiction (official) |
|---|---|---|---|---|---|---|
| **Kraken Pro** | 0.40% / 0.80% (Tier 1, $0+). BTC/ETH/SOL-USD are **not** on the -0.02% discounted-pairs list. | 0.22% / 0.38% (Tier 3, $10k+ 30d or $20k assets) | n/a (order book; no Instant spread added) | Free (Plaid ACH, $1 min; **all** crypto and fiat withdrawals held **7 days** after an ACH Plaid cash deposit — official Kraken wording, not limited to the deposit amount) | BTC 0.000015 BTC; SOL 0.005 SOL; USD ACH free, FedWire $4, SWIFT $13 | Available. Not offered to NY or ME residents. On-chain staking **is** listed for the Owner's jurisdiction. |
| **Kraken Instant** (app/web, no +) | n/a | n/a | 1% fee (up to $2 on small instant trades); 1.5% custom; **spread not disclosed** | Same funding rails; debit card deposit $0.25 + 3.75% | Same as Pro | Same as Pro |
| **Kraken Instant + Kraken+** | n/a | n/a | 0% trading fee up to $10k/mo; **spread still applies (not disclosed)**; $4.99/mo or $49.99/yr after 30-day trial | Same; card/processing fees still apply | Same | US is in the official "commission-free" region. No the Owner's jurisdiction exclusion found. Benefits "vary by region." |
| **Binance.US Advanced (Spot)** | **Current** 0.00% / 0.02% on all non-Tier-0 pairs, including BTC and listed memecoins; 0.00% / 0.01% on BNB/USD only. **Subject to change.** Does **not** apply to OCBS. | Same until $500M 30d volume, when non-Tier-0 taker falls to 0.01%. Pay-with-BNB 5% off is **0.00% / 0.0190%**, not the default. | One Click Buy/Sell: spread built into price, **size not disclosed**; not the 0/2 bps spot rate | Crypto, ACH, wire: $0 from Binance.US (bank may charge). Debit/credit: 3.99%. Trading against a pre-credited ACH/card deposit is allowed; **withdrawals of that USD or the crypto bought with it are held 7 days / 168 hours**. | USD ACH free; USD wire $25; crypto **dynamic, shown at confirm** | **the Owner's jurisdiction is listed as a supported state** (full services, not crypto-only). |
| **Coinbase Advanced (US)** | **Intro 0.50% / 0.90%** (official public table + the Owner's live connector tier, 2026-12-03) | Advanced 1 ($10k 30d spot or $500k USDC): **0.35% / 0.75%**. Higher official tiers: see section 3.1. | n/a for Advanced (official: no spread is included because you hit the book) | Exchange/Advanced ACH in/out **free** (Backup, official help). Retail simple-buy ACH/debit: no official fixed % (NOT FOUND). | Crypto: estimate shown at send; USDT extra 0.01% (max 20 USDT). Lightning send 0.2%. USD wire **$10 in / $25 out** (official retail funding page, Backup). | **No official the Owner's jurisdiction statement found** (Backup). The Owner has a connected Coinbase account, which shows the product is available to him in practice, but that is not a substitute for an official state page. |
| **Coinbase Exchange** (different product; not the Advanced default) | 0.40% maker / 0.60% taker ($0-$10k 30d) | 0.25% / 0.40% ($10k-$50k) | n/a | ACH free; USD wire $10 in / $25 out | Miner/network fee estimated at send | Official jurisdiction list **not found** |
| **Coinbase simple buy** | n/a | n/a | Fee calculated at order time (varies). Simple limit orders: **1% execution fee**, and "may also charge a **1.875%** Coinbase fee (varies by payment method)." **Spread included, size not disclosed.** | No official fixed ACH/debit simple-buy %. THIRD-PARTY only (not for the primary model): bank 1.49%, debit 3.99% (Backup). | Same as Advanced row for crypto sends | Same Coinbase the Owner's jurisdiction gap |
| **Coinbase One** | Advanced: 25% USDC rebate on spot fees, cap $100/mo (Preferred) or unlimited (Premium). Basic: no Advanced rebate. | — | Zero *trading fees* on simple buys, with volume caps: Basic $500/mo, Preferred $10k/mo, Premium unlimited. **A spread still applies.** Does not cover Advanced, the 1% simple limit-order fee, or DEX service fees. Plans: $4.99 / $29.99 / $299.99 per month (or annual). Banner on coinbase.com/one at ~22:10 MST 2026-12-03: "20% off your first year on annual plans. Ends Dec 15." | Preferred and Premium: "Free wires." Basic: not listed. | not separately changed | Available in the US. Official jurisdiction list **not found**. |
| **Gemini ActiveTrader** | 0.60% / 1.20% at $0 volume | 0.40% / 0.80% at $10k; 0.25% / 0.50% at $25k | Gemini Mode Instant/Recurring: fee + **spread, sizes not disclosed** | ACH free; wire deposit free (bank may charge); debit 3.49%; PayPal 2.50% | ACH withdraw free; USD wire $25; crypto dynamic. BTC/SOL fixed amounts **not disclosed** | **Available** (fiat: USD). Official Gemini the Owner's jurisdiction page (Backup, 2026-12-03). |
| **Robinhood Crypto** | Exchange routing entry: reduced/maker **0.50%**, standard/taker **0.95%** ($0-$10k) | $10k-$50k: 0.35% / 0.75%. Full ladder including $500k-$25M: section 4.2. | **Market-maker routing (default for standard app trades): "No commissions." Hidden spread / markup not disclosed.** RH receives volume rebates from those market makers. | Robinhood Connect bank transfer 0.0-1.5% (official PDF). | Transfers: RH charges $0; **network fee still applies**, varies | **Available** in every US state, USVI, Puerto Rico, and DC (Backup; per-coin limits by state not checked for jurisdiction). |
| **River** (BTC) | n/a (not a maker/taker book) | n/a | One-time: **1.00%** up to $1M. Recurring: **0.00% fee from the 2nd weekly order** (or day 8 for daily/hourly). Payroll auto-convert: **0.00% up to $30,000/month**. Official typical spread: **buy ~0.25%, sell ~0.50%**, "can and will vary" (Backup; see section 4.3). | not found on the fees article | Standard cash withdrawals **fee-free**. Instant cash out: 1% (min $1, max $150). BTC withdraw fee **not found** on the fees article | **Available** (every US state except Nevada and New York). Official River supported-states article (Backup, 2026-12-03). |
| **Strike** (BTC) | n/a | Mid example: $5k-$50k monthly volume = **0.79%** | One-time: **0.89%** at <=$4,999.99/month. Recurring: **0% trading fee after the first week**. Payroll DD convert: **0% trading fee up to $20,000/month**. Official **target all-in spread 0.21%** (may be higher or lower). | not found on the trading-fees page | not found on the trading-fees page | **Available** under official wording "United States (all 50 states, D.C., and Puerto Rico)" — a US-wide statement, not a state-by-state table (Backup, 2026-12-03). |
| **Cash App** | n/a | n/a | Official pricing page (Backup, 2026-12-03): Market Buy/Sell fee **2.0%** at $1-$499; **1.5%** $500-$999; **0.9%** $1,000-$1,999; **$2,000+ 0%**. Auto Invest / Paid in Bitcoin / Round Ups: 0% fee, no spread on the fees page. Spread on the pricing page: "anywhere between 0% and **0.75%**." A separate official help page says "0% and **1%**": the two official pages disagree, so use **0.75% as the pricing-page figure and 1% as the cautious upper bound**. | Debit-card funding: processing fee up to 2% on the debit-funded portion; not charged on Cash balance or ACH (Backup). | On-chain withdrawal: Standard free (min 100,000 sats); Rush pro-rata + up to $2; Priority pro-rata + up to $3 (Backup). | Official jurisdiction list not separately located; treat state-level crypto restrictions as **not independently confirmed** here. |
| **Jupiter Swap V2** (Solana, /order) | n/a | n/a | Platform fee **SOL-stable 2 bps** (same ladder as Ultra; section 5). Live SOL/USDC /order round trip **2.68-4.45 bps** at $100-$10k, 2026-12-03 22:04:43 MST (Backup). /execute priority fees and tips **not published**. /build has no Jupiter platform fee. | n/a | n/a (on-chain) | n/a (non-custodial). |
| **Uniswap (Base / Ethereum)** | n/a | n/a | v3 standard pool fee tiers: **0.05%, 0.30%, 1%**. v2: flat **0.30%**. v4: any fee 0-100%. Protocol fees active as of Dec 2025 (v4 additive, capped at 0.1% of swap amount). Gas: see section 5.3 snapshot; **gas-units assumption flagged**; pool fee and slippage dominate in that quiet-hour reading. | n/a | n/a | n/a (non-custodial) |

## 1. Kraken

### 1.1 Kraken Pro — maker/taker (spot)

Source: https://www.kraken.com/pro/fees, live scrape 2026-12-03. "Kraken Pro is free with no subscription fee." Tier is the best of 30-day spot volume, 30-day futures volume, or assets on platform (they do not combine).

Spot maker / taker (selected tiers):

| Tier | 30-day spot vol | or assets on platform | Maker | Taker |
|---|---|---|---|---|
| 1 (entry) | $0+ | — | 0.40% | 0.80% |
| 2 | $2.5K+ | — | 0.30% | 0.60% |
| 3 (small-active mid) | $10K+ | $20K+ | 0.22% | 0.38% |
| 5 | $50K+ | $100K+ | 0.15% | 0.30% |
| 6 | $100K+ | $200K+ | 0.12% | 0.25% |
| 12 | $10M+ | $10M+ | 0.00% | 0.10% |
| 17 | $500M+ | $100M+ | 0.00% | 0.05% |

Stablecoin / FX / pegged (examples on the page: USDT/USD, TBTC/BTC): 0.20%/0.20% at $0+, stepping down to 0.00%/0.001% at $100M+. USDG/USD: 0.00%/0.01% at $0+, 0.00%/0.001% at $100M+. All USDe pairs: 0.00%/0.00% at any volume.

**Discounted pairs (Backup Researcher, 2026-12-03):** official wording on the same Pro fees page, "Discounted pairs" tab: **"-0.02% off the selected spot pairs below. Applies across all Kraken Pro fee tiers."** "Show all **634 pairs.**" The page does not say whether the 0.02% applies to maker only or to both sides. BrokerQuant (THIRD-PARTY; treat as unconfirmed) shows maker 0.38% at the lowest tier vs 0.40% standard, taker unchanged at 0.80%. Full list: `<brain-root>/references/2026-12-03-backup-kraken-pro-discounted-pairs.txt` (634 lines). **BTC/USD, ETH/USD, SOL/USD, XRP/USD, ADA/USD, LINK/USD, LTC/USD, USDC/USD, USDT/USD, and the USDT crosses of BTC/ETH/SOL are NOT on the list** (checked against that file). Of the majors, only crosses such as DOGE/CAD, DOGE/GBP, DOT/ETH, LINK/ETH, LTC/ETH, SOL/EURC, SOL/USD1, WBTC/EUR appear. 326 of the 634 are /USD pairs, mostly small-cap tokens. **For BTC and the usual majors, the standard 0.40% maker / 0.80% taker still applies.**

### 1.2 Kraken Instant Buy / app, and Kraken+

Source: https://www.kraken.com/app/fees and https://www.kraken.com/app/kraken-plus, 2026-12-03.

- Trading fee without +: **1%** instant and recurring; **1.5%** custom orders; small instant trades **up to $2** instead of 1%. Convert-small-balances: **3%** below minimum order size.
- **Spread:** included in the quoted Instant Buy/Sell/Convert price, including custom and recurring. Size **not disclosed**. Varies with volatility, asset, order size and type, and account activity. Kraken may retain excess spread.
- **Kraken+ conditions:** $4.99/month or $49.99/year after a 30-day free trial (one trial per user); monthly billing and the trial are **app-only**; web is annual plans only; zero trading fees on up to **$10,000 USD / month** of Buy/Sell/Convert on the **app or web**; **does not include** Spot, Futures, API, or OTC on Kraken Pro; **spreads and payment-processing / card fees still apply**; USD <-> USDG conversions are zero-fee and do not count toward the allowance. Official region language: commission-free trading "in the US and the EEA"; "benefits vary by region." No the Owner's jurisdiction-specific exclusion found.

### 1.3 Deposits and withdrawals

Crypto (from the same Pro fees page, 2026-12-03; fees can change):

| Asset | Deposit fee | Min deposit | Withdrawal fee | Min withdrawal |
|---|---|---|---|---|
| BTC | Free | 0.0001 BTC | **0.000015 BTC** | 0.000218 BTC |
| SOL | Free | 0.01 SOL | **0.005 SOL** | 0.011 SOL |

USD deposits (Pro fees page, USA): ACH (Plaid) **free**, $1 min, near-instant, **7-day withdrawal hold**; debit card **$0.25 + 3.75%**, $10 min; FedWire (Dart Bank) free, 0-1 business days, no hold; PayPal "Processing fees" (amount not listed on this table), 72-hour hold.

USD withdrawals: https://support.kraken.com/articles/360000423043, last updated **November 4, 2026**, read 2026-12-03. The page warns figures "can change without notice."

| Method | Min | Fee | Time |
|---|---|---|---|
| ACH (USA) | 1 USD | **Free** | 0-2 business days (cutoff 2pm EST) |
| FedWire (Customers Bank or Dart Bank, USA) | 20 USD | **4 USD** | 0-1 business days |
| SWIFT (Bank Frick) | 100 USD | **13 USD** | 1-5 business days |
| RTP (if the bank supports it) | 20 USD | **1.50% (50 USD max)** | Near-instant |

Official hold wording: ACH Plaid cash deposits hold **all crypto and fiat withdrawals for 7 days**. Debit/credit/PayPal purchases can trigger a **72-hour** hold. This is stricter than Binance.US's "equal to the deposited amount" language; do not import the Binance wording onto Kraken.

### 1.4 the Owner's jurisdiction

Source: https://support.kraken.com/articles/quick-start-for-clients-in-the-united-states, last updated **March 30, 2026**, read 2026-12-03. Kraken "does not offer services to **residents** of New York (NY), and Maine (ME)." the Owner's jurisdiction is not in that exclusion. **On-chain staking is available in the Owner's jurisdiction** (the Owner's jurisdiction is named in the allowed-state list).

## 2. Binance.US

Source: https://www.binance.us/fees, live scrape 2026-12-03. jurisdiction list: https://support.binance.us/en/articles/9842798-list-of-supported-and-unsupported-states-and-regions, read 2026-12-03 ("Updated over a month ago"). Launch blog: https://blog.binance.us/zero-fee-trading/, published **2026-04-22 14:00:17 UTC = 08:00:17 MST**, modified 08:37:47 MST, re-read 2026-12-03. Withdrawal-hold article: https://support.binance.us/en/articles/9842927-why-can-t-i-withdraw, "Updated today," read 2026-12-03.

### 2.1 Spot maker/taker — current Advanced (Spot) schedule, subject to change

- **No subscription.** Same schedule from the first trade.
- **These rates apply to Advanced (Spot) trades only, not One Click Buy and Sell (OCBS).** The Owner uses BOTH screens (confirmed 2026-12-03 via Lead Brain): cost only his Advanced trades at 0/0.02%; simple Buy/Sell/Convert is not backtestable until its spread is measured (overseer-2 simple-buy spread spec).
- **Tier 0 (currently BNB/USD only):** 0% maker / **0.01%** taker, any volume.
- **All other pairs (including BTC and listed memecoins):** 0% maker / **0.02%** taker, until 30-day volume >= **$500 million**, when taker falls to **0.01%**.
- **Pay with BNB: 5% discount**, which is how the VIP table shows **0.0000% / 0.0190%**. That is **not the default** (default taker is 0.02%).
- Official fees page and the 2026-04-22 blog both say **"Fees subject to change."** No end date was found. Use as the **current published** schedule, not as a permanent assumption. Re-read the fees page before a live or paper promotion.
- **Do not use the blog or landing-page competitor table.** It lists Coinbase at 0.60%/1.20% ("observed as of April 21, 2026" on the blog) and Kraken at 0.25%/0.40%. Live Kraken Pro Tier 1 is 0.40%/0.80%. Public Coinbase Advanced US Intro is 0.50%/0.90%. Those marketing comparables are stale.

### 2.2 Listed vs unlisted memecoins

The official fee page does not put WIF, BONK, or other alts on a separate tier. "All other pairs" is the rule, so any listed non-BNB pair is 0%/0.02% on the published schedule.

Public exchangeInfo / bookTicker (Researcher, 2026-12-03 22:07:17 MST): **WIFUSDT, BONKUSD, BONKUSDT, PEPEUSD, DOGEUSD, SHIBUSD, FLOKIUSD** were `TRADING`. **WIFUSD is not a listed symbol** (HTTP 400, invalid symbol). Listing is not the same as tight liquidity — see section 6.2. Unlisted memecoins are DEX routes and are **not cleared** until DEX costs are measured.

Do **not** treat raw 24h volume as proof of tradable depth. Overseer 2 reported some symbols with a zero bid and ask (stale or defunct books, often old BUSD-style symbols) and ignored those.

### 2.3 Instant / OCBS spread

"Fees apply to Buy, Sell, and Convert, but they work as a **spread built into the price** rather than a maker-taker fee." Shown on the Preview Purchase screen. Size **not disclosed**. Leave OCBS out of the default model until a logged-in quote vs mid is measured.

### 2.4 Deposits, withdrawals, and the 7-day ACH hold

- Deposit: crypto **free**; ACH **free**; wire **$0** from Binance.US (bank may charge); debit/credit **3.99%**.
- Withdraw: ACH **free**; wire **flat $25** plus any bank fee; crypto **dynamic**, shown before confirm. **No fixed BTC or SOL figure** on the fees page. BitGo 0.05% withdrawal language is for NY and NC; the Owner's jurisdiction is not in that list.
- **7-day (168-hour) withdrawal hold** (Why can't I withdraw?, 2026-12-03): ACH, credit, debit, and Apple/Google Pay deposits are pre-credited for **trading**, but "you will not be able to withdraw the USD equivalent of this deposit (including the equivalent sum in crypto) for **7 days**." Example on the page: a Monday 3:00 PM deposit unlocks the following Monday at 3:00 PM (168 hours). The hold equals the deposited USD and any crypto bought with it, including USDT. Funds already in the account and not linked to a recent deposit can be withdrawn. The hold "cannot be waived, shortened, or bypassed." Crypto deposits are not subject to this 7-day hold (network confirmation only).

### 2.5 the Owner's jurisdiction

the Owner's jurisdiction is named under **Supported States and Regions**. Wisconsin is the only "crypto-only" state (no USD). Unsupported list includes AK, CT, GA, ME, NY, NC, ND, OH, OR, TX, VT, WA, and several territories.

## 3. Coinbase

### 3.1 Coinbase Advanced — official public US schedule, and the Owner's live tier

The login-walled https://www.coinbase.com/advanced-fees page still redirects to sign-in (Firecrawl) and returned **403** to WebFetch earlier this evening; it was not retried. The public help article still tells the user to sign in for "your current rates." That gap is real, but official **public** US rates exist elsewhere.

**Official blog, Sep 16, 2026**, https://www.coinbase.com/blog/were-lowering-fees-for-many-active-traders-on-coinbase-advanced, re-read 2026-12-03: US entry tier is **0.50% maker & 0.90% taker**. Advanced tiers now start at $10,000 qualifying volume (was $25,000). Effective September 16. Tier is the best of volume or balance. "Fees on the two platforms vary" (simple vs Advanced). "As low as 0bps/2bps for VIP8 clients."

**Official public table**, https://www.coinbase.com/advanced-vip, re-read 2026-12-03: "Please note that fee level criteria are subject to change." Spot maker / taker (US), 30-day spot volume *or* futures volume *or* USDC balance:

| Fee level | Spot volume | or futures volume | or USDC balance | Spot maker | Spot taker |
|---|---|---|---|---|---|
| Intro | >= $0 | >= $0 | >= $0 | **0.5000%** | **0.9000%** |
| Advanced 1 | $10K | $100K | $500K | **0.3500%** | **0.7500%** |
| Advanced 2 | $50K | $500K | $1M | 0.1500% | 0.3000% |
| Advanced 3 | $250K | $2.5M | $5M | 0.1000% | 0.1500% |
| VIP 1 | $1M | $10M | $10M | 0.0600% | 0.1000% |
| VIP 2 | $5M | $25M | $15M | 0.0400% | 0.0600% |
| VIP 3 | $20M | $100M | — | 0.0100% | 0.0500% |
| VIP 4 | $50M | $250M | — | 0.0000% | 0.0400% |
| VIP 5 | $100M | $500M | — | 0.0000% | 0.0300% |
| VIP 6 | $200M | $1B | — | 0.0000% | 0.0250% |
| VIP 7 | $500M | $2.5B | — | 0.0000% | 0.0225% |
| VIP 8 | $1B | $5B | — | 0.0000% | 0.0200% |

Footnote on that page: "Futures also carry $0.15/contract; unchanged in Sep — subsequent update Oct." Prefer the logged-in Advanced fees page if it ever conflicts; use the **higher** number (Overseer 1).

**The Owner's live tier (read-only coinbase_fees, SPOT):** Backup Researcher ~22:05 MST and Researcher later the same evening both read **pricing_tier Intro, maker 0.005 (0.50%), taker 0.009 (0.90%)**. current_value 30-day spot volume **$0**; amount_to_next_tier **$10,000** spot volume; next tier **Advanced 1** 0.35% / 0.75% (spot $10k-$50k, or assets/AOP $500k-$1M). total_balance was $0.00. No orders were placed.

Backup Researcher had also listed Advanced 2 and above from a THIRD-PARTY site (cryptoresearch.news) and labelled those rates **THIRD-PARTY only**. The official advanced-vip table above is now the primary source for those rungs; the third-party page is not used in the cost model. The Backup label is retained for that third-party source. Old Intro numbers to stop using: **0.60% / 1.20%** and the **$25k** first-tier threshold (pre Sep 16, 2026).

### 3.2 Coinbase Exchange fee table (different product; do not use as the Advanced default)

Source: https://help.coinbase.com/exchange/trading-and-funding/exchange-fees, read 2026-12-03. Taker range stated as 0.04%-0.60%; maker 0.00%-0.40%. 30-day USD volume, excluding stable pairs.

| 30-day volume | Taker | Maker |
|---|---|---|
| $0K-$10K | 60 bps (0.60%) | 40 bps (0.40%) |
| $10K-$50K | 40 bps | 25 bps |
| $50K-$100K | 25 bps | 15 bps |
| $100K-$1M | 20 bps | 10 bps |
| $1M-$15M | 18 bps | 8 bps |
| $15M-$75M | 16 bps | 6 bps |
| $75M-$250M | 10 bps | 3 bps |
| $250M-$400M | 6 bps | 0 bps |
| $400M+ | 4 bps | 0 bps |

Stablepair taker for "all other Exchange users": **0.45 bps**; maker 0.00%. USDT-USDC and USDT-USD lost stablepair pricing effective May 1, 2025. Fiat (Exchange table): ACH deposit/withdraw **free**; USD wire **$10 deposit / $25 withdrawal**.

### 3.3 Coinbase simple buy, One, and retail wires

Simple buy/sell/convert (https://help.coinbase.com/en/coinbase/trading-and-funding/pricing-and-fees/fees, 2026-12-03): fee calculated at order time; **spread included, size not disclosed**; simple **limit** 1% execution fee, and Coinbase "may also charge a **1.875%** Coinbase fee (varies by payment method)." Advanced: no spread (book). Lightning send **0.2%**. USDT withdrawals: **0.01%**, max 20 USDT, plus network fee. Staking commission (standard): **35%** of rewards on listed assets; One members 31.75% / 28.5% / 25.25% by plan.

**Retail wires (Backup, official):** **$10 incoming, $25 outgoing**, https://help.coinbase.com/en/coinbase/trading-and-funding/depositing-or-withdrawing-fiat-money/funding-your-account-namerica-latam, 2026-12-03. Same $10/$25 on the Exchange fees page.

**ACH:** Exchange/Advanced ACH deposit and withdrawal = **free** (Backup, official help: "There is no fee charged by Coinbase for ACH."). **Retail simple-buy by ACH or debit: NOT FOUND as a fixed official number.** THIRD-PARTY only (not for the primary model): bank account 1.49%, debit card 3.99% (smartasset.com, bitbo.io, anytime-capital.com; Backup, 2026-12-03; unverified against an official Coinbase page).

**Coinbase One** (https://www.coinbase.com/one and the fees help article, 2026-12-03, re-scraped ~22:10 MST): Basic $4.99/mo or $49.99/yr, zero simple-trade fees up to **$500**/month; Preferred $29.99/mo or $359.88/yr, up to **$10,000**/month, 25% Advanced spot rebate up to 100 USDC/mo, free wires; Premium $299.99/mo or $3,599.88/yr, unlimited zero-fee simple trades, unlimited 25% Advanced rebates, free wires. Footer: "Crypto trading only. Coinbase Advanced, DEX fees, and derivatives excluded. Coinbase includes a **spread**..." The 1% simple limit-order fee is **not** covered. Banner still present at 22:10 MST: "20% off your first year on annual plans. Ends Dec 15."

### 3.4 the Owner's jurisdiction

**No official Coinbase the Owner's jurisdiction statement found** (Backup, 2026-12-03). https://www.coinbase.com/legal/licenses has no jurisdiction row. the Owner's jurisdiction's regulator says it does not regulate or license money transmitters (Backup, search excerpts of state pages). Third-party aggregators say no state is blocked; Backup's label, kept as given: treat as **"very likely available, no official confirmation"** / "unverified" only because there is no license row. The Owner's connected Coinbase account and live coinbase_fees response show the product is available to him in practice; that is not a substitute for an official state-support page. Staking-eligibility for the Owner's jurisdiction: **not found**.

## 4. Other US-available venues

### 4.1 Gemini ActiveTrader and Gemini Mode

ActiveTrader source: https://www.gemini.com/fees/activetrader-fee-schedule, dated **September 1, 2026**, read 2026-12-03. Entry **0.600% / 1.200%**; $10k 0.400%/0.800%; $25k 0.250%/0.500%. Named stable pairs (RLUSD/USD, USDC/GUSD, GUSD/USD): 0.00%/0.00%. Other stablecoin pairs: 0.00%/0.01%.

Gemini Mode (simple/instant): https://www.gemini.com/fees/gemini-fee-schedule, dated **February 15, 2026**. Instant and Recurring orders **include a spread**; size **not disclosed**.

Transfers: https://www.gemini.com/fees/transfer-fee-schedule, dated **January 20, 2026**. ACH in/out **free**. Wire deposit free (bank may charge). Debit **3.49%**. PayPal **2.50%**. USD wire withdrawal **$25** (the earlier scrape rendered as "$252" because footnote 2 was concatenated; the footnote says this is the same-day option). Crypto withdrawal **dynamic**.

the Owner's jurisdiction: **Available** (fiat: USD), official https://www.gemini.com/areas-of-availability/jurisdiction-us (Backup, 2026-12-03).

### 4.2 Robinhood Crypto

Sources: https://robinhood.com/us/en/support/articles/crypto-fee-tiers/ and official PDF https://cdn.robinhood.com/assets/robinhood/legal/rhc-fee-schedule.pdf, document id prefix **20261102**, re-extracted 2026-12-03 22:09:59 MST.

- **Market-maker routing (default for standard app trades):** "No commissions." Robinhood "receive[s] volume rebates from those market makers." Spread/markup **not disclosed**. These trades **do not** count toward fee-tier volume.
- **Exchange routing** (Legend, ladder, advanced charts, all limit orders, or when the toggle is on): published standard (taker) / reduced (maker) fees. "0.00%-0.02% goes to the executing partner exchange(s) (included in the Fee)." Help article: reduced/standard fees "are rolling out gradually and may not be available to all customers yet."

| 30-day exchange-routing volume | Standard (taker) | Reduced (maker) |
|---|---|---|
| $0-$10K | **0.95%** | **0.50%** |
| $10K-$50K | 0.75% | 0.35% |
| $50K-$250K | 0.25% | 0.125% |
| $250K-$500K | 0.15% | 0.075% |
| **$500K-$1M** | **0.125%** | **0.06%** |
| **$1M-$5M** | **0.10%** | **0.04%** |
| **$5M-$10M** | **0.04%** | **0.02%** |
| **$10M-$25M** | **0.03%** | **0.01%** |
| $25M+ | 0.03% | 0.00% |

Transfers: RH charges $0; network/gas still applies. Staking commission: **25%**. Connect: debit or bank transfer 0.0-1.5%. the Owner's jurisdiction: **Available** in every US state, USVI, Puerto Rico, and DC (Backup, official crypto support article, 2026-12-03). Per-coin limits by state were not checked for jurisdiction.

### 4.3 River (BTC specialist)

Fee article: https://support.river.com/hc/en-us/articles/50055900679315-What-are-River-s-fees, 2026-12-03. One-time buy/sell: **1.00%** up to $1,000,000, then 0.70% / 0.40% / 0.25% at $1-5M / $5-15M / $15M+. Recurring: standard fee on the first order; **0.00% from the second weekly order**, or from day 8 for daily/hourly. Payroll auto-convert: **0.00% up to $30,000/month**. Instant cash withdrawal: **1%**, min $1, max $150. Standard-speed cash withdrawals: **fee-free**.

**Spread (Backup, official article, 2026-12-03):** https://support.river.com/hc/en-us/articles/45688848337811-Does-River-charge-a-spread. Buy spread "typically falls around **0.25%**"; sell spread "typically around **0.50%**"; exact amounts "can and will vary based on market conditions." Example on the page: mid $100,000 -> buy $100,250, sell $99,500. Shown on the order preview.

the Owner's jurisdiction: **Available** (every US state except Nevada and New York), official https://support.river.com/hc/en-us/articles/45684651229715-Which-states-are-supported-by-River (Backup, 2026-12-03).

### 4.4 Strike (BTC)

Source: https://strike.me/support/what-are-the-trading-fees/, 2026-12-03. One-time <= $4,999.99/month: **0.89%**; $5k-$49,999.99: **0.79%**, then lower rungs. Recurring after the first week, and paycheck DD convert up to $20,000/month: **0% trading fee**. Official **target all-in spread 0.21%** (may be higher or lower; always in the quoted price). The page does not clearly say the 0.21% target is waived on recurring or DD trades; treat those as **0% commission + possible spread** unless a later official page says otherwise.

the Owner's jurisdiction: **Available** under "United States (all 50 states, D.C., and Puerto Rico)" (https://strike.me/support/where-is-strike-available/, Backup, 2026-12-03). That is a US-wide statement, not a state-by-state table.

### 4.5 Cash App (Backup, 2026-12-03)

Sources: https://cash.app/help/us/en-US/3103-bitcoin-pricing and https://cash.app/bitcoin/fees. Market Buy/Sell fee by size: $1-$499 **2.0%**; $500-$999 **1.5%**; $1,000-$1,999 **0.9%**; **$2,000+ 0%**. Auto Invest, Paid in Bitcoin and Round Ups: 0% fee, no spread (on the fees page). Spread on the pricing page: "anywhere between 0% and **0.75%**," included in the confirmation-screen price. A separate official help page (https://cash.app/help/us/en-US/31074-bitcoin-spread, search excerpt only) says "0% and **1%**": **the two official pages disagree**, so use **0.75% as the pricing-page figure and 1% as the cautious upper bound**. Debit-card funding: up to 2% on the debit-funded portion; not charged on Cash balance or ACH. Announced Feb 9, 2026: buys over $2,000 have no fee or spread (https://cash.app/press/cash-bitcoin-updates-fees-withdrawals).

## 5. DEX routes

**Rule (Overseers 1-3, kept):** no DEX or unlisted-memecoin backtest counts until platform/pool fee, priority/gas, MEV, and size-aware slippage are measured at the intended size. A platform fee alone understates real cost.

### 5.1 Jupiter Swap V2 — platform fees, how to measure, live SOL/USDC samples

Official docs, read 2026-12-03: https://developers.jup.ag/docs/swap and https://developers.jup.ag/docs/swap/order-and-execute#fees (Backup ~22:04 MST; Researcher Firecrawl the same evening). Served at `https://api.jup.ag/swap/v2`.

Two paths:

- **Meta-Aggregator** (`GET /swap/v2/order` + `POST /swap/v2/execute`): Jupiter platform fee applies. Quotes work **without an API key and without a wallet** if `taker` is omitted (`transaction` is then null). Official keyless limit: **0.5 requests per second**. Pricing page also advertises a $0 Free plan at 1 rps with a key (https://developers.jup.ag/pricing).
- **Router** (`GET /swap/v2/build`): **no Jupiter swap fee**; you pay your own landing costs (own RPC, or /submit with SOL tips).

**Platform fee by pair (official V2 /order table; same as the Ultra ladder):**

| Token pair | Fee (bps) |
|---|---|
| Buying Jupiter tokens (SOL/stable -> JUP/JLP/jupSOL) | 0 |
| Pegged assets (LST-LST, stable-stable) | 0 |
| **SOL-stable (includes SOL/USDC)** | **2** |
| LST-stable | 5 |
| Everything else | 10 |
| New tokens (within 24 hours of token age) | 50 |

Top-level `feeBps` is the **total** fee, including extras such as gasless cost recoup (docs example: 5 bps platform + 7 bps recoup -> feeBps 12, platformFee.feeBps 5). Integrator referral: 50-255 bps, Jupiter keeps 20%.

**How to measure (free, keyless, no trade):** `GET https://api.jup.ag/swap/v2/order?inputMint=<SOL mint>&outputMint=<USDC mint>&amount=<atomic units>` with **no taker**. Record feeBps, platformFee, inAmount, outAmount, priceImpact / priceImpactPct, and (if present) prioritizationFeeLamports, signatureFeeLamports, rentFeeLamports. Do not send /execute and do not attach a wallet. Space keyless calls at most 0.5 rps. slippageBps / RTSE is a **tolerance**, not a realized cost. To get priority fees and tips, the official /execute path requires a taker/transaction and is **not published** as a number; do not invent one.

**Live SOL/USDC /order samples (Backup Researcher, 2026-12-03 22:04:43 MST, no wallet; SOL about $67.3).** Round trip = buy USDC->SOL then sell the same SOL back a few seconds later, so market drift is mixed in; includes the 2 bps fee on each leg. feeBps: 2 at $100, $1,000, and $10,000.

| Size | Buy route | Round-trip cost incl. both 2 bps fees | feeBps |
|---|---|---|---|
| $100 | JupiterZ | **2.68 bps** | 2 |
| $1,000 | Obsidian | **4.37 bps** | 2 |
| $10,000 | Hadron/BisonFi/Obsidian split | **4.45 bps** | 2 |

Backup's reading: net of the 4 bps of fees, implied price impact + spread was about -1.3 / 0.4 / 0.5 bps, so **SOL/USDC at $100 to $10k cost roughly 2.7 to 4.5 bps round trip all-in on /order in this snapshot, mostly the 2 bps x 2 fee.** This is one evening, one pair, one-off; thinner hours or volatility will widen it. It does **not** include /execute priority fees, Jito/SOL tips, or MEV. LP/pool fees of the underlying route are also not broken out as a separate official figure in the /order fee table.

### 5.2 Solana base fee and priority fees

**Base fee (official, Backup, 2026-12-03):** **5,000 lamports per signature** (0.000005 SOL, about **$0.00034** at the 22:03 MST Jupiter mid of about $67.30/SOL). Source: https://solana.com/developers/docs/core/fees. Priority fee = ceil(compute_unit_price (micro-lamports) x compute_unit_limit / 1,000,000) lamports. Default CU limit 200,000 per instruction, max 1,400,000.

**Live priority fees (Backup, snapshot, not a typical figure):** getRecentPrioritizationFees on api.mainnet-beta.solana.com, 2026-12-03 22:03:22 MST: 150 recent slots, **every slot 0**. Filtered to the Jupiter v6 program (~22:03:45 MST): 150 slots, all 0. Public RPC saw **no priority-fee pressure in that ~1-minute window**. Bursts during volatility are not captured. Jupiter /execute sets its own priority fee and tips; **that amount is not published**.

### 5.3 Uniswap on Base and Ethereum mainnet, plus a gas snapshot

Pool fees, official (https://developers.uniswap.org/docs/get-started/concepts/fees, 2026-12-03): v2 flat **0.30%**; v3 standard **0.05%, 0.30%, 1%**; v4 any 0-100%. Protocol fees active as of **December 2025**; v4 additive, swapper-paid, capped at 0.1% of swap amount.

**Gas snapshot (Backup, 2026-12-03 22:08:43 MST).** Public RPCs: ethereum-rpc.publicnode.com, mainnet.base.org. ETH = $1,571.77 (Coinbase Exchange ETH-USD ticker, 22:03 MST). Ethereum mainnet eth_gasPrice **0.1154 gwei** (block 26,554,604). Etherscan gas oracle (22:03 MST): Safe/Propose 0.137, Fast 0.151 gwei. Base eth_gasPrice **0.006 gwei** (baseFee 0.005 gwei; block 65,852,741).

**Gas-units assumption (NOT a Uniswap-published USD figure; flagged as given):** Backup used ~105k / 150k / 200k gas for a one-hop Uniswap v3 swap, citing a third-party summary of repo benchmarks (deepwiki.com, Universal Router ~106,693; SwapRouter02 ~104,144). That unit count is an assumption.

| Gas units (assumption) | ETH mainnet cost | Base L2 execution cost |
|---|---|---|
| 100,000 | $0.018 | $0.00094 |
| 150,000 | $0.027 | $0.0014 |
| 200,000 | $0.036 | $0.0019 |

Base L1 data fee is extra and not in eth_gasPrice. Backup's dummy 300-byte getL1Fee at 22:08 MST was about **$0.0000017** (dummy payload is an assumption). Takeaway, at this quiet-hour snapshot: gas is **pennies or less** on both chains; the 0.05%/0.30%/1% pool fee and slippage dominate, not gas. Mainnet gas is highly volatile. Approvals add a separate transaction not counted here.

## 6. Live book snapshots (order book only, not Instant Buy markups)

### 6.1 Original 21:57:41 MST snapshot — BTC bps corrected

Public REST tickers only, **2026-12-03 21:57:41 MST**. Standard bps = spread / mid x 10,000. The three **BTC** spread/mid figures in the first draft were 10x too high; ETH, SOL, and Gemini BTC were already correct. Recomputed from the same printed bids and asks:

| Venue | Pair | Bid | Ask | Mid | Spread | Spread / mid (corrected) |
|---|---|---|---|---|---|---|
| Kraken | XBT/USD | 51,673.70 | 51,673.80 | 51,673.75 | 0.10 | **0.019 bps** (was 0.19) |
| Kraken | ETH/USD | 1,574.81 | 1,574.90 | 1,574.855 | 0.09 | 0.57 bps |
| Kraken | SOL/USD | 67.43 | 67.44 | 67.435 | 0.01 | 1.48 bps |
| Coinbase Exchange | BTC-USD | 51,688.04 | 51,688.05 | 51,688.045 | 0.01 | **0.0019 bps** (was 0.019) |
| Coinbase Exchange | ETH-USD | 1,574.85 | 1,575.10 | 1,574.975 | 0.25 | 1.59 bps |
| Coinbase Exchange | SOL-USD | 67.44 | 67.45 | 67.445 | 0.01 | 1.48 bps |
| Binance.US | BTCUSD | 51,723.04 | 51,723.34 | 51,723.19 | 0.30 | **0.058 bps** (was 0.58) |
| Binance.US | ETHUSD | 1,575.54 | 1,575.74 | 1,575.64 | 0.20 | 1.27 bps |
| Binance.US | SOLUSD | 67.45 | 67.47 | 67.46 | 0.02 | 2.96 bps |
| Gemini | BTCUSD | 51,650.96 | 51,704.00 | 51,677.48 | 53.04 | **10.26 bps** |

Sources: https://api.kraken.com/0/public/Ticker?pair=XBTUSD,ETHUSD,SOLUSD ; https://api.exchange.coinbase.com/products/{BTC,ETH,SOL}-USD/ticker ; https://api.binance.us/api/v3/ticker/bookTicker ; https://api.gemini.com/v1/pubticker/btcusd. Coinbase time fields were 2026-12-04 04:57:40 UTC = 2026-12-03 21:57:40 MST.

**bookTicker-only spreads understate executable cost on Binance.US** when the touch is dust-sized. Overseer 1, 22:02:17 MST bookTicker: BTCUSD 51,597.02 / 51,597.34 = **0.062 bps**, but only **$20 / $39** at the touch. A depth pull immediately after did not match the same touch. Use a depth-based size walk for all-in cost, not this 0.058-0.062 bp touch, as the default.

### 6.2 Measured $10k depth impact vs mid (fees not included) — two overseer snapshots, plus listed-memecoin touches

These are **measurements** (one evening, not a stressed-market model). They are **not** the 2x hurdle.

**Overseer 2**, Binance.US depth limit 100, time_local **2026-12-03 22:03:07** (review text says 22:03:08 MST). VWAP of a marketable $10,000 order vs mid, recomputed from the saved JSON by the Researcher:

| Pair | Touch spread | $10k buy vs mid | $10k sell vs mid | $10k RT impact (buy+sell) |
|---|---|---|---|---|
| BTCUSD | 0.15 bps | **1.72 bps** | **3.42 bps** | **5.14 bps** |
| ETHUSD | 0.13 bps | 1.80 bps | 2.15 bps | 3.95 bps |
| SOLUSD | 1.49 bps | **6.66 bps** | 3.04 bps | 9.70 bps |

O2 also walked $100 / $1,000 and thinner names (HYPE, ZEC, and others); some small-cap $1k-$5k clips were unfillable or walked thousands of bps. Raw 24h volume on zero-book symbols was ignored.

**Overseer 1**, Binance.US depth, **2026-12-03 22:03:21 MST** (13 seconds later; books had moved). Raw JSON: reviews/overseer-1/batch-06-audit/spreads-2026-12-03-2203-MST.json. $10k buy / sell vs mid, and RT impact:

| Pair | $10k buy / sell | $10k RT impact |
|---|---|---|
| BTCUSD | 1.61 / 5.50 bps | **7.11 bps** |
| BTCUSDT | 5.68 / 1.35 bps | **7.03 bps** |
| ETHUSD | 3.71 / 2.79 bps | **6.50 bps** |
| SOLUSD | 7.47 / 6.46 bps | **13.93 bps** |
| XRPUSD | 4.44 / 4.38 bps | 8.82 bps |
| DOGEUSD | 13.71 / 11.19 bps | 24.90 bps |
| ADAUSD | 17.60 / 15.19 bps | 32.79 bps |
| AVAXUSD | 246.87 / 20.42 bps | thin book; not a usable default |

O1 also printed Kraken/Coinbase/Gemini size walks the same minute: Coinbase BTC $10k buy impact 0.48 bps (tight); Gemini BTC top spread 17.8-23.7 bps (do not copy Coinbase tightness).

**Reconciliation:** the two Binance.US depth pulls, 13 seconds apart, do not match tick-for-tick. That is expected on a thin touch. Treat each row as a timestamped measurement, not an average to invent. Adding the **4 bp** taker-taker fee to the measured RT impact gives a measured all-in that evening of roughly **9 bps** (O2 BTC) to **11 bps** (O1 BTC) for BTC, **8-10.5 bps** for ETH, and **14-18 bps** for SOL, at $10k. Sensitivity estimates and the 2x check are in section 7.3; they are not measurements and not pass/fail costs (the binding pass/fail floor is 0.70% RT CEX / 2%-per-side DEX).

**Listed-memecoin top-of-book (Researcher, 22:07:17 MST, bookTicker; one instant, some on thin size):** DOGEUSD **5.39 bps**; SHIBUSD **28.86**; PEPEUSD **30.82**; WIFUSDT **73.80**; BONKUSDT **98.52**; BONKUSD **99.01**; FLOKIUSD **592.64**. WIFUSD: invalid symbol. Overseer 3's independent 10:02 PM MST print was in a similar range (**5.4-552.5 bps**). These already dwarf the 2-4 bp fee.

## 7. Backtester cost model

### 7.1 Rules

- Tag every test with **venue, interface** (Advanced/Spot vs simple/Instant), **pair**, **fee path** (maker-maker, mixed, or taker-taker), **clip size**, and **fee-schedule date**.
- **Pass/fail cost = published fees + measured spread (full bid-ask as a floor) + size-aware slippage.** A fee-only number is looser than reality and is **not allowed** as the pass/fail cost. **Binding pass/fail floor (team rule): CEX = max(taker-taker fees + max(touch RT spread, size-aware impact vs mid), 0.70% RT); DEX = max(measured all-in, 2% per side).**
- Conservative fee leg: **taker-taker**, unless the strategy has demonstrated maker fills. Mixed or maker-maker may be used as a sensitivity, not as a loosening of the primary result. The Owner buys manually in the browser and is likely a taker until shown otherwise.
- **Also report a 2x sensitivity on the measured all-in cost** (O2). It is a reported check, not a measurement, and it never replaces the binding floor (the binding pass/fail floor is 0.70% RT CEX / 2%-per-side DEX). A test that only "works" at fees-only is not a pass.
- The **0.70% RT CEX floor and 2%/side DEX floor stay binding**; lower measured estimates are sensitivity rows only. Do not reuse the 0.70% silently as a measurement. Do not treat Binance.US 0%/0.02% as permanent. Do not use the Coinbase Exchange table as the Advanced default. Do not copy a BTC slippage number onto SOL or alts. Ignore stale zero-book 24h volumes.
- Instant / OCBS / simple-app / Robinhood MM / River / Strike: no complete default until the spread is measured or, where official, the disclosed typical/target is added and still treated as variable.
- DEX / unlisted memecoins: **no complete default.** See section 5. A measured SOL/USDC /order snapshot is not a license to skip priority/tips/MEV on a later test.

### 7.2 Fee-only round trips (not all-in; not pass/fail)

Published maker/taker (or platform) fees only, percent of notional, entry + exit.

| Venue / assumption | Maker-maker (fees only) | Mixed: maker-in / taker-out (fees only) | Taker-taker (fees only; conservative fee leg) |
|---|---|---|---|
| Kraken Pro, Tier 1 (default for small volume; BTC/ETH/SOL-USD **not** discounted) | **0.80%** | **1.20%** | **1.60%** |
| Kraken Pro, Tier 3 ($10k/30d or $20k assets) | 0.44% | 0.60% | 0.76% |
| Binance.US Advanced, non-BNB, current published, any realistic retail volume | **0.00%** | **0.02%** | **0.04%** |
| Binance.US Advanced, taker paid in BNB (5% off; not the default) | 0.00% | 0.019% | 0.038% |
| Coinbase Advanced, US Intro (the Owner's live tier, 2026-12-03) | **1.00%** | **1.40%** | **1.80%** |
| Coinbase Advanced, Advanced 1 (only if $10k 30d or $500k USDC is documented) | 0.70% | 1.10% | 1.50% |
| Coinbase Exchange, $0-$10k (**Exchange only**, not Advanced) | 0.80% | 1.00% | 1.20% |
| Coinbase Exchange, $10k-$50k (Exchange only) | 0.50% | 0.65% | 0.80% |
| Gemini ActiveTrader, $0 vol | 1.20% | 1.80% | 2.40% |
| Gemini ActiveTrader, $10k vol | 0.80% | 1.20% | 1.60% |
| Robinhood exchange routing, $0-$10k | 1.00% | 1.45% | 1.90% |
| Robinhood market-maker routing | 0% commission + undisclosed spread | same | same |
| Jupiter /order SOL-USDC, **platform fee only** | n/a | n/a | **0.04%** (2 bps x 2); not a complete DEX cost |
| Uniswap v3 0.05% pool, **pool fee only** | n/a | n/a | **0.10%** + gas + any v4 add-on; not a complete DEX cost |
| Uniswap v3 0.30% pool, pool fee only | n/a | n/a | **0.60%** + gas |

### 7.3 Measurements vs sensitivity estimates vs the binding floor

**Binance.US Advanced, marketable (taker) clips up to $10,000, current 0.02%/side fee.**

| Item | What it is | BTC / ETH | SOL | Other / thin pairs |
|---|---|---|---|---|
| **Measured** $10k RT impact vs mid, fees **not** included (O2, 22:03:07 MST) | Measurement | BTC 5.14 bps; ETH 3.95 bps | 9.70 bps | Pair-specific; some unfillable |
| **Measured** $10k RT impact vs mid, fees **not** included (O1, 22:03:21 MST) | Measurement | BTCUSD **7.11**; BTCUSDT **7.03**; ETHUSD **6.50** | **13.93 bps** | DOGE 24.90; ADA 32.79; AVAX not a usable default |
| **Measured all-in** that evening (add 4 bp taker-taker fee) | Measurement + published fee | ~9-11 bps RT (BTC); ~8-10.5 bps (ETH) | ~14-18 bps RT | Must measure |
| **O2 sensitivity estimate** (2 bp taker + worst $10k walk in the 22:03:07 snapshot, **rounded up**) | Sensitivity only, one evening, **not a second measurement and not pass/fail**; the binding pass/fail floor is 0.70% RT CEX / 2%-per-side DEX | **6 bps/side (0.12% RT)** | **9 bps/side (0.18% RT)** | No single default; walk the book at the intended clip |
| **O1 sensitivity estimate** | Sensitivity only (0.04% TT fee + 0.10% RT slippage, BTC/ETH only), **not a floor and not pass/fail**; the binding pass/fail floor is 0.70% RT CEX / 2%-per-side DEX | **0.14% RT**. The 0.10% slippage floor covers O1's ~7 bps BTC/ETH impact and is **rejected as a SOL default** (SOL impact was already 13.93 bps). | **Must measure** (do not use 0.14% all-in) | Must measure |
| **Sensitivity estimate only (NOT pass/fail; the 0.70% RT CEX floor binds)** (the more conservative of the two overseer figures, not below that evening's measured all-in) | Sensitivity row, **not a measurement and not a pass/fail cost** | **0.14% RT** (O1 sensitivity estimate; this is above O2's 0.12% and above ~9-11 bps measured all-in) | **0.18% RT** (O2 sensitivity estimate, which matches O1's ~17.93 bps measured all-in of 13.93 + 4) | **No copied default.** Pair-specific depth walk at the intended size, or the name is not treated as executable. |
| **2x sensitivity check** (O2; not a measurement, not pass/fail) | Reported as an extra sensitivity row only; it sits **below** the 0.70% RT CEX floor and never replaces it | **0.28% RT** (2 x 0.14%) | **0.36% RT** (2 x 0.18%) | 2 x the pair-specific measured all-in |

These rows are sensitivity estimates. Pass/fail always uses max(measured all-in, 0.70% RT) on a CEX and max(measured all-in, 2% per side) on a DEX. If a later measured all-in is *higher* than 0.70% RT, the measurement becomes the pass/fail cost. Nothing in this table lowers the floor.

**Other venues, conservative all-in until better series exist:**

| Use case | Fee default (TT unless noted) | Spread / slippage | All-in / status |
|---|---|---|---|
| Kraken Pro T1, manual taker | **1.60%** (fees only until spread is added) | Add measured book impact (majors were tight in tonight's snapshots, but not zero; O1 $10k Kraken BTC buy impact 1.22 bps) | **1.60% + measured slippage.** Do not default to Tier 3 unless $10k 30-day volume or $20k assets is documented. Survive 2x on the all-in. |
| Coinbase Advanced, US Intro, manual taker | **1.80%** (fees only until spread is added) | Add measured book impact (Coinbase BTC was very tight here; still not zero) | **1.80% + measured slippage.** Survive 2x. **Do not use the Exchange table.** |
| Gemini ActiveTrader, $0 vol, manual taker | **2.40%** | Book was ~10-24 bps wide in tonight's prints; **must use a measured Gemini spread**, not a Coinbase copy | 2.40% + measured slippage |
| Instant / OCBS / simple-app / Robinhood MM | Commission as published (may be 0) | Spread **not disclosed or not measured** as a logged-in quote vs mid | **No complete default** |
| River / Strike | Published commission + official typical/target spread (River ~0.25%/0.50% typical, variable; Strike 0.21% *target*, not a cap) | Still variable; not a backtest default until measured at size | **No complete trading-backtest default** |
| Jupiter / Uniswap / unlisted memecoins | See section 5 | Backup's 2.7-4.5 bps SOL/USDC /order snapshot is a start for that pair and size only; /execute tips, MEV, and other tokens remain unmeasured | **No complete default. Test does not count until measured.** |

**Pass/fail cost floor (team rule, binding; amended 2026-12-03 ~22:20 MST after Overseer 3 re-review):** CEX pass/fail cost = **max(taker-taker fees + max(touch round-trip spread, size-aware impact vs mid), 0.70% round trip)**. Impact vs mid already includes the half-spread, so spread is never counted twice. DEX pass/fail cost = **max(measured all-in cost, 2% per side)**. The Binance.US BTC/ETH 0.14% RT (2x sensitivity 0.28%) and SOL 0.18% RT (2x sensitivity 0.36%) figures in this table are **estimates/sensitivity rows only** and do not replace the 0.70% CEX floor. Any 0.12% "0.02% taker + 0.10% slippage" placeholder is likewise sensitivity-only. The phi-test's negative result is not loosened by a lower cost.

## 8. Cheapest way to buy BTC as a small US retail user in the Owner's jurisdiction

This is a **fee ranking**, not investment, custody, or product advice. Confirm live quotes and eligibility in the account. Spreads can erase a "zero fee" headline.

**If the goal is frequent BTC/ETH/SOL trading on a book (Backtester-relevant):**

1. **Binance.US Advanced (Spot)**, funded by **free ACH**, remains the cheapest *published book-fee* venue officially listed for the Owner's jurisdiction: **0% maker / 0.02% taker** on BTC from the first trade, no subscription, **current as of 2026-12-03 and subject to change**. All-in for a $10k taker clip is not 4 bps: the evening snapshot estimate is about **0.14% RT** for BTC/ETH and **0.18% RT** for SOL (sensitivity estimates only; backtest pass/fail still uses the 0.70% RT CEX floor). This still beats Kraken Pro T1 **1.60%** fees and Coinbase Advanced Intro **1.80%** fees by a wide margin, even after tonight's Binance.US book impact (which was wider than Coinbase/Kraken for a $10k clip). **OCBS / simple Buy is not this rate.** ACH/card deposits can be traded immediately but cannot be withdrawn (USD or the crypto bought) for **7 days / 168 hours**.
2. **Kraken Pro** is available in the Owner's jurisdiction and had a tight major-coin book in the snapshots, but retail fees are high (T1 taker-taker **1.60%**) until volume or balances climb. BTC/ETH/SOL-USD are not on the -0.02% discounted list. ACH Plaid deposits hold **all** withdrawals for 7 days.
3. **Coinbase Advanced** is available to the Owner in practice (live Intro 0.50%/0.90%). Official jurisdiction confirmation is still missing. Do not cost it at Exchange 0.40%/0.60%.
4. Do not use Kraken Instant or Coinbase simple buy as a "cheap BTC" default: 1% (Kraken) or a variable fee + **undisclosed spread** (both).

**If the goal is a small, infrequent BTC purchase to hold (not a trading backtest):**

1. A book buy after **free ACH** on Binance.US Advanced or Kraken Pro can still be cheaper than an instant widget — **if** you can wait for the 7-day withdrawal hold (Binance: equal to the deposited amount and crypto bought with it; Kraken ACH: all withdrawals) and, for a maker fill, for the order to rest.
2. **Zero-commission recurring / payroll BTC** (spread still applies): **River** (now officially available in the Owner's jurisdiction; typical buy spread ~0.25%, variable) and **Strike** (US-wide official statement includes all 50 states; 0.21% *target* spread). Measure or use the disclosed typical/target; do not treat "0% fee" as 0% all-in.
3. **Kraken+** ($4.99/mo) only beats a 1% Instant fee if you would have used Instant Buy anyway and the remaining spread is smaller than the alternatives. It does **not** beat Binance.US Advanced book fees and does **not** cut Kraken Pro fees.
4. **Robinhood** is officially available in the Owner's jurisdiction. Market-maker routing has no commission, but the spread is undisclosed. Exchange routing at the entry tier is 0.50%/0.95%.
5. **Cash App** 0% fee (and, on the fees page, no spread) on buys of **$2,000+** and on Auto Invest is a possible hold path; the two official spread pages conflict (0.75% vs 1%) for the tiers that still have a spread.
6. **Coinbase One Basic** ($4.99) only waives simple-buy fees up to **$500/month**, and a spread still applies. Advanced is excluded from the zero-fee benefit.

**Avoid for "cheap BTC":** debit/credit card rails (Kraken $0.25+3.75%, Binance.US 3.99%, Gemini 3.49%, Cash App debit-funding up to 2%), Instant widgets with hidden spreads, and Gemini ActiveTrader at the $0-volume 60/120 bps tier without a measured spread.

## 9. Open questions

Items still open after Backup Researcher fills and this revision:

1. **Official Coinbase the Owner's jurisdiction confirmation** (and Coinbase staking eligibility in the Owner's jurisdiction). Backup found no official yes/no. The Owner's connected account is not a substitute.
2. **Coinbase retail (simple-buy) ACH and debit fees** as a fixed official number. Still NOT FOUND. THIRD-PARTY 1.49%/3.99% figures are not for the primary model.
3. **Jupiter /execute priority fees and tips** (and MEV). Not published. Live public-RPC priority fee was 0 in a one-minute window; that is not a typical figure and is not an /execute quote.
4. Which **Binance.US interface** the Owner actually uses (Advanced/Spot vs simple Buy/Sell/Convert, and limit vs market). Until that is known, do not cost "the Owner's manual buys" at 0/0.02%.
5. A **logged-in Instant / OCBS / simple-app quote vs mid** on Kraken, Binance.US, and Coinbase (BTC, ETH, and one thin name), without placing the order.
6. A **standing size-aware depth series** on Kraken and Coinbase (O1 printed one-off $1k/$10k walks; O2's $100/$1k/$10k walks were Binance.US only).
7. Whether the logged-in Coinbase Advanced fees page ever **conflicts** with the public advanced-vip table; if it does, use the higher number.
8. Whether Kraken's -0.02% discounted-pair discount is **maker-only or both sides** (official page does not say; BrokerQuant is unconfirmed THIRD-PARTY).
9. Cash App official spread: **0.75% vs 1%** page conflict, still unresolved.
10. Instant-buy routes, Robinhood MM markup, and any DEX pair other than the Backup SOL/USDC /order snapshot, at the intended size.

Scratch from Backup: `<workspace>/backup-fees/`.

## 10. Source list (all read 2026-12-03 unless a page carries its own "last updated")

- https://www.kraken.com/pro/fees (including Discounted pairs data; list saved at 2026-12-03-backup-kraken-pro-discounted-pairs.txt)
- https://www.kraken.com/app/fees
- https://www.kraken.com/app/kraken-plus
- https://support.kraken.com/articles/360000423043 (updated 2026-11-04)
- https://support.kraken.com/articles/quick-start-for-clients-in-the-united-states (updated 2026-03-30)
- https://www.binance.us/fees
- https://blog.binance.us/zero-fee-trading/ (published 2026-04-22 14:00:17 UTC)
- https://support.binance.us/en/articles/9842798-list-of-supported-and-unsupported-states-and-regions
- https://support.binance.us/en/articles/9842927-why-can-t-i-withdraw
- https://www.coinbase.com/blog/were-lowering-fees-for-many-active-traders-on-coinbase-advanced (Sep 16, 2026)
- https://www.coinbase.com/advanced-vip
- https://help.coinbase.com/en/coinbase/trading-and-funding/pricing-and-fees/fees
- https://help.coinbase.com/en/coinbase/trading-and-funding/advanced-trade/advanced-trade-fees
- https://help.coinbase.com/exchange/trading-and-funding/exchange-fees
- https://help.coinbase.com/en/coinbase/trading-and-funding/depositing-or-withdrawing-fiat-money/funding-your-account-namerica-latam
- https://www.coinbase.com/one
- Read-only user-Coinbase coinbase_fees (SPOT), 2026-12-03 evening MST (Backup ~22:05; Researcher later)
- https://www.gemini.com/fees/activetrader-fee-schedule (dated 2026-09-01)
- https://www.gemini.com/fees/gemini-fee-schedule (dated 2026-02-15)
- https://www.gemini.com/fees/transfer-fee-schedule (dated 2026-01-20)
- https://www.gemini.com/areas-of-availability/jurisdiction-us
- https://robinhood.com/us/en/support/articles/crypto-fee-tiers/
- https://cdn.robinhood.com/assets/robinhood/legal/rhc-fee-schedule.pdf (id prefix 20261102)
- https://robinhood.com/us/en/support/articles/crypto/
- https://support.river.com/hc/en-us/articles/50055900679315-What-are-River-s-fees
- https://support.river.com/hc/en-us/articles/45688848337811-Does-River-charge-a-spread
- https://support.river.com/hc/en-us/articles/45684651229715-Which-states-are-supported-by-River
- https://strike.me/support/what-are-the-trading-fees/
- https://strike.me/support/where-is-strike-available/
- https://cash.app/help/us/en-US/3103-bitcoin-pricing
- https://cash.app/bitcoin/fees
- https://developers.jup.ag/docs/swap
- https://developers.jup.ag/docs/swap/order-and-execute
- https://solana.com/developers/docs/core/fees
- https://developers.uniswap.org/docs/get-started/concepts/fees
- Companion: `<brain-root>/references/2026-12-03-backup-fees-gaps.md`

## Revision 2026-12-03 22:20 MST: which Binance.US screens the Owner uses
Per the Owner (relayed by Lead Brain, 2026-12-03 ~22:19 MST): he uses BOTH the simple Buy/Convert screen and Advanced (order book) on Binance.US. The 0%/0.02% fees and the 0.14%/0.18% RT sensitivity estimates apply to Advanced only. The simple Buy/Convert spread is **not measured**; Overseer 2 is speccing the measurement method. Until it is measured, no cost figure should be assumed for simple-screen buys.


## Revision 2026-12-03 ~22:20 MST (Overseer 3 re-review)
- Restored the binding floor: CEX pass/fail = max(taker-taker + measured spread + slippage, 0.70% RT); DEX pass/fail = max(measured all-in, 2% per side). 0.14/0.18 (and 0.28/0.36) are sensitivities only; the earlier sentence telling the Backtester to replace 0.70% was wrong and has been removed.
- Section 6.1 touch typo: 51,597.02/51,597.34 = 0.062 bps (not 0.62); range is 0.058-0.062 bps.

## Revision 2026-12-03 ~22:21 MST (Overseer 1 re-review)
- **SOL 0.18% RT is a single-snapshot sensitivity estimate (not a floor, not pass/fail)** (O1 22:03:21 MST 13.93 bps impact + 4 bps fees; an O2 pull 13 s earlier gave 9.70 bps). Re-measuring at the intended size and hours is mandatory before any paper or live use. BTC/ETH 0.14% RT is likewise a snapshot sensitivity estimate.
- **The 2x check (0.28%/0.36% RT) and the 0.14%/0.18% estimates are sensitivity rows only.** None of them is a base or pass/fail cost. Binding pass/fail is max(measured all-in, 0.70% RT) on a CEX and max(measured all-in, 2% per side) on a DEX (see the section 7 note).
- **Pass/fail wording:** fees + the greater of the touch round-trip spread and the size-aware impact vs mid (no double count), floored as above.
- **The Owner's live Coinbase tier is now verified with a re-readable payload:** coinbase_fees read 2026-12-03 22:22 MST, saved at `references/snapshots/2026-12-03-2222MST-coinbase_fees.txt` (sha256 10362695eb5dcc2b56d7c2848179457240c429c4267ca663490f13e8ec363b91). pricing_tier Intro, maker 0.005, taker 0.009; no promotional tier (fee_tier equals fee_tier_without_promotion); 30-day spot volume 0; next tier Advanced 1 (0.0035/0.0075) at $10,000. The earlier 'matches the Owner's live tier' line was an agent report without a payload; this snapshot replaces it. Do not use Advanced 1 unless a later snapshot shows it.
- **DEX/memecoin routes:** still no complete default until gas, priority fees/tips, LP fees and slippage are measured.

## Revision 2026-12-03 ~22:24 MST (Overseer 3 re-review 2, Overseer 2 re-review)
- Relabeled every remaining 0.14%/0.18% mention (section 7 table row, section 8 item 1, the screens note, the O1 revision) as **sensitivity only**; none is a pass/fail, all-in default, or floor. The binding floors (0.70% RT CEX, 2%/side DEX) were added to section 7.1 and the summary.
- Earlier revision headings were stamped 22:22/22:24 but written ~22:20-22:21 (file mtime); corrected to ~22:20/~22:21. Times in headings are approximate write times.
- Binance.US screens: The Owner uses BOTH simple Buy/Sell/Convert and Advanced (confirmed via Lead Brain). Simple Buy/Sell/Convert is **not backtestable** until its spread is measured per `raw/reviews/overseer-2/2026-12-03-binanceus-simple-buy-spread-spec.md`. The open 'which screen' question is closed.
- Kraken ACH hold: one official Kraken page says ACH Plaid deposits hold **all** withdrawals for 7 days; other official Kraken pages say the hold equals the **deposited amount**. Both are noted; the stricter 'all withdrawals' reading is kept for planning.

## Revision 2026-12-03 ~22:26 MST (Overseer 3 re-review 3)
- Section 7.3 rows formerly titled 'O2 conservative default', 'O1 conservative floor' and '2x hurdle ... Test must also survive this' are relabeled as sensitivity estimates/checks, each tied to the binding floor: CEX max(measured all-in, 0.70% RT), DEX max(measured all-in, 2% per side). The section 7.3 heading and the 'the default' sentence below the table are rewritten. The O1-revision line no longer implies 0.14%/0.18% can be a base cost. Related wording in sections 6, 7.1 and the summary is aligned.

## Revision 2026-12-03 ~22:26 MST (Overseer 3 re-review 4)
- Section 7.3 row tags '(O1 floor)' and '(O2 default)' are now 'sensitivity estimate'; the section 7 note's 'survive 0.28%/0.36%' is now '2x sensitivity 0.28%/0.36%'. No figure in the doc is a floor or pass/fail cost except 0.70% RT CEX / 2%-per-side DEX (or a higher measured all-in).

## Revision 2026-12-03 ~22:50 MST — snapshot timestamp label
The Coinbase fee snapshot file is named `2026-12-03-2222MST-coinbase_fees.txt`, but its actual capture time (file mtime) is ~22:20 MST. Treat 22:20 MST as the capture time. The filename is left unchanged so its sha256 (10362695…3b91) and existing links still work. Flagged by Overseer 1, who verified the hash and payload.

## Alternatives (2026-12-03, ~23:20 MST; pointer wording tightened 23:47 MST): pointer only
New file: `<brain-root>/references/2026-12-03-venue-alternatives.md` (Firecrawl + keyless public API pass, no sign-ins; revised 2026-12-03 ~23:47 MST after Overseer 1/2/3 reviews). Adds fees/availability, **the Owner's jurisdiction-checked where official; several venues remain UNVERIFIED**, for **Bitstamp, OKX US, Crypto.com (Exchange vs App), Uphold, Swan, PayPal/Venmo, Webull, eToro USA, SoFi, bitFlyer, Bybit/Bitget (US blocked), Hodl Hodl (US prohibited by ToS), Bisq**, ranked lists (published book fee+touch as **sensitivity only, not pass/fail**; best overall), free research/data sites, independent spread studies (Stotz SSRN 2026; Frankfurt School 2026; both German), and a live table of **keyless best bid/ask APIs** with touch spreads (raw: `snapshots/2026-12-03-venue-alternatives-touch-spreads.json`, `-listings.json`). Binding pass/fail cost floor is unchanged: 0.70% RT CEX, 2%/side DEX; the Kraken Pro cost rule is unchanged; the new file is sensitivity and venue info only. Candidate additions for the free quote logger: Bitstamp and Gemini. Do not add Crypto.com Exchange (T&C 13.2(e)), Deribit (off-limits for US use), or data.binance.vision (off-limits for tradable tests).

## Revision 2026-12-03 ~23:47 MST (venue-alternatives pointer only)
- Pointer wording only: "the Owner's jurisdiction-checked where official; several venues remain UNVERIFIED" replaces a blanket "the Owner's jurisdiction-checked." Ranked-list description no longer says "cheapest all-in." Logger candidates no longer include Crypto.com Exchange, Deribit, or data.binance.vision. **No change** to the Kraken Pro cost rule or to the 0.70% RT CEX / 2%-per-side DEX floors.
