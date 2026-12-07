# M-0076 Kraken+ subscription vs fee venues for recurring buys

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Fees, venues and subscriptions** · Status: **descriptive only**

## CFO's note

This is a fee model, not a trading-edge test. It compares Kraken+ (about $4.99 a month, waiving app trading fees up to $10,000 a month) with the plain Kraken app, Kraken Pro, and other fee venues at recurring-buy sizes, counting fees plus the bid-ask spread. Kraken+ saved money only against the plain app, and only above about $500 a month; it did not beat Kraken Pro at any size modelled. The app spread was the swing factor: the only measurement found put it near 1.5% per Bitcoin buy, which made the plus plan much more expensive all-in than Pro. This is about costs, not about whether a strategy picks prices well.

| Field | Detail |
|---|---|
| Also known as | Kraken+ study; fees-venues-subscriptions |
| What it is | Compare Kraken+ ($4.99/month, waives app trading fees on up to $10k/month) with the plain Kraken app, Kraken Pro, and other fee venues at recurring-buy sizes, counting fees plus spread. |
| Where the idea came from | the Owner approved a Fees, venues and subscriptions category (Dec 4, 2026, 11:27 PM MST). |
| Suggested by | the Owner, Dec 4, 2026 |
| Pre-registered / locked | SOURCES entry first, then the study write-up 11:35 PM MST Dec 4, 2026 |
| Run dates | Written Dec 4, 2026, 11:35 PM MST (research model, not a trade backtest) |
| PREREG file(s) | references/SOURCES.md (section on Kraken+); decisions.md 23:27 MST Dec 4 |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a trade-count test
- **In plain words:** Kraken+ saved money only against the plain Kraken app, and only above about $500 a month (break-even about $499 monthly or $417 annual). Kraken+ did not beat Kraken Pro at any size modelled. The app spread was the swing factor: the only measurement found put it near 1.5% per buy for BTC, which makes Kraken+ about 1.5% (central) to 2.0% (high) all-in even at $10,000 a month, against 0.22% to 0.80% on Pro. This is a fee model, not a trading-edge test.
- **Results files listed:** references/2026-12-fees-venues-subscriptions.md; references/fees.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of references/2026-12-fees-venues-subscriptions.md (research note; first 40 lines)</summary>

# Fees, venues and subscriptions: does Kraken+ beat the alternatives for recurring buys?

Written 2026-12-04 23:35 MST (America/Denver, box clock) by Crypto Researcher, for the Owner via Lead Brain. Research only: no account, no sign-in, no purchase, no trade, no Firecrawl, no frozen file touched. Authority: decisions.md, 2026-12-04 23:27 MST (the Owner approves the "Fees, venues and subscriptions" category). Source entry: [SOURCES.md](../references/SOURCES.md), section 1 "Kraken+ subscription vs fee venues for recurring buys" (added first, 23:33 MST). Raw pages, the PDF, order-book snapshots and the model script are in [2026-12-fees-venues-subscriptions-data/](../references/2026-12-fees-venues-subscriptions-data/) (sha256 list in SHA256SUMS.txt there).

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



</details>

<details><summary>Top of references/fees.md (research note; first 40 lines)</summary>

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


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0076.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0076.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| ~2026-12-04 23:35 | Idea / reference note | `references/2026-12-fees-venues-subscriptions.md` | listed in the catalog (results_path); mentions 1 line(s): L3; e.g. “Written 2026-12-04 23:35 MST (America/Denver, box clock) by Crypto Researcher, for the Owner via Lead Brain. Res” |
| ~2026-12-04 23:52 | Idea / reference note | `references/2026-12-exchange-catalog.md` | mentions 1 line(s): L2; e.g. “Written 2026-12-04 23:53 MST (America/Denver, box clock) by the Crypto Researcher for the Owner via Lead Brain. ” |
| 2026-12-05 | Idea / reference note | `references/2026-12-05-venue-cost-ranking.md` | mentions 7 line(s): L3, L9, L132, L364, L379, L461 (+1 more); e.g. “Written by the Crypto Researcher, Dec 5, 2026 (box time, MST). Research only: no accounts opened, no sign-ups,” |
| ~2026-12-05 00:15 | Idea / reference note | `references/2026-12-exchange-head-to-head.md` | mentions 1 line(s): L5; e.g. “Builds on [2026-12-exchange-catalog.md](../references/2026-12-exchange-catalog.md), [2026-12-exchange-catalog-addendum-20261” |
| ~2026-12-05 13:05 | Idea / reference note | `references/2026-12-05-venue-cost-ranking-data/doc_template.md` | mentions 7 line(s): L3, L9, L68, L114, L129, L211 (+1 more); e.g. “Written by the Crypto Researcher, Dec 5, 2026 (box time, MST). Research only: no accounts opened, no sign-ups,” |
| ~2026-12-06 16:33 | Idea / reference note | `references/2026-12-06-what-if-fee-pages/FETCH-LOG.md` | mentions 2 line(s): L10, L18; e.g. “- Coinbase Advanced: https://www.coinbase.com/advanced-fees returned a page shell with no fee table (curl) and” |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 1 line(s): L32; e.g. “- 2026-12-04 23:36 MST: fees/venues/subscriptions study (the Owner via Lead Brain, decisions.md 23:27 MST): references/2” |
| ~2026-12-06 18:23 | Overseer review / clearance | `reviews/OVERSEER3-QUEUE.md` | mentions 1 line(s): L12; e.g. “- 2026-12-04 23:37 MST, Crypto Researcher: references/2026-12-fees-venues-subscriptions.md (sha256 7a26d9ff328” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (prereg_path); mentions 5 line(s): L52, L57, L65, L81, L327; e.g. “### Kraken+ subscription vs fee venues for recurring buys” |
| ~2026-12-06 18:39 | Idea / reference note | `references/fees.md` | listed in the catalog (results_path) |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 6 line(s): L883, L884, L890, L967, L968, L1322; e.g. “![Ranked bars, $500 a month](../findings/fees-venues-subscriptions/charts/b_ranked_bars_500_per_month.png)” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L626; e.g. “/ M-0076 / Kraken+ subscription vs fee venues for recurring buys / descriptive only / descriptive-only entry: ” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L144; e.g. “/ M-0076 / Kraken+ subscription vs fee venues for recurring buys / descriptive only / descriptive-only entry: ” |
| ~2026-12-06 18:42 | Decision (Lead Brain / the Owner ruling) | `decisions.md` | listed in the catalog (prereg_path) |

Trail size: 14 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Idea / reference note ×7; Overseer review / clearance ×1; Research note ×1; Results ×1; SOURCES.md line ×1; Study file ×1.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
