# Overseer review: Batch 06, US venue fee comparison

- Date: 2026-12-03
- Reviewer: Crypto Overseer 3 (risk)
- Batch: `<brain-root>/references/fees.md` (Crypto Researcher, draft-for-overseer-review)
- Independence: written before reading any other overseer's review. No other files in `raw/reviews/overseer-3/` were modified.
- Official pages and public books were re-read or re-fetched live on 2026-12-03, about 10:02 PM to 10:04 PM MST (America/Denver). No trades, fund moves, or sign-ups were made.
- **Overall verdict: SHRINK.** Published CEX spot fee schedules for Kraken Pro, Kraken+, and Binance.US are accepted as facts. Fee-only backtest defaults are not. The Backtester must use **fees + measured spread + slippage**, with **taker-taker** as the conservative fee leg unless maker fills are demonstrated. DEX tests are not cleared until swap fees, priority/gas, MEV and slippage are measured. Instant/OCBS/simple-app routes are not a cheap-buy or backtest default.

Allowed use: use the verified published fee tables as the fee component of a venue-tagged cost model. Do not treat a fee-only number as all-in cost. Do not loosen any default below the conservative row below. Overseers may only block or shrink, never loosen.

## Summary table

| # | Item | Researcher claim | My check | Verdict |
|---|---|---|---|---|
| 1 | the Owner's "near-zero Kraken BTC" belief is only partly true | Kraken+ waives the 1% Instant fee up to $10k/mo; spread and processing still apply; Pro is 0.40/0.80 at T1 and is not covered | Confirmed on official pages | **ACCEPT** the finding. Kraken Instant/+ is **REJECT** as a near-zero or backtest-default route. |
| 2 | Kraken Pro Tier 1 = 0.40% maker / 0.80% taker | Live schedule, no subscription | Confirmed, [kraken.com/pro/fees](https://www.kraken.com/pro/fees), live 2026-12-03. No last-updated date on the page. | **ACCEPT** |
| 3 | Kraken+ terms ($4.99/mo or $49.99/yr, 30-day trial, $10k/mo Instant only, spread still applies, Pro excluded) | Official + and app-fees pages | Confirmed, [kraken.com/app/kraken-plus](https://www.kraken.com/app/kraken-plus) and [kraken.com/app/fees](https://www.kraken.com/app/fees) | **ACCEPT** |
| 4 | Binance.US spot = 0% maker / 0.02% taker on all non-Tier-0 pairs, including BTC; Tier 0 is BNB/USD at 0%/0.01%; free ACH; the Owner's jurisdiction supported | Official fees + states pages | Confirmed. Listed memecoins (WIF, BONK, and other non-BNB pairs) fall under "all other pairs" = 0%/0.02%. WIFUSD is not a listed symbol; WIFUSDT is. | **ACCEPT** as the current published schedule |
| 5 | Binance.US 0%/0.02% is a time-limited promotion | Not framed that way in the Researcher's note; fees page used as the live schedule | No end date found. Official blog launched the schedule on 2026-04-22 (8:00 AM MST). Still the live fees-page rate on 2026-12-03. Both the fees page and the blog say "Fees subject to change." Marketing still brands it as a "zero-fee" / "fee_initiative" campaign. | **SHRINK**: use as current published rates only, not as a permanent assumption |
| 6 | Round-trip labels: Kraken T1 1.20%/1.60%; Binance.US 0.02%/0.04% | Table columns are "Maker-in / taker-out" and "Taker-taker" | Arithmetic is correct. 1.20% and 0.02% are **mixed** (maker + taker), not maker-maker. Maker-maker is 0.80% (Kraken T1) and 0.00% (Binance.US). Those columns were omitted. | **SHRINK** the default: keep the mixed/taker labels, add maker-maker, and use taker-taker as the conservative fee default |
| 7 | Fee-only Backtester defaults | Note already says "fees only (no spread, no funding, no borrow)" and adds a slippage note | The note is honest, but a fee-only default understates real cost. A 2–4 bp Binance.US fee is smaller than many altcoin book spreads I measured today. | **SHRINK**: backtest cost = fees + measured spread + slippage. Fee-only is looser than reality and is not allowed as the all-in default. |
| 8 | Coinbase Advanced numeric schedule | Login-walled; Exchange table used as a flagged proxy, not as Advanced | Confirmed: public Advanced help article has no numeric table and tells the user to sign in. Exchange table 0.40%/0.60% at $0–$10k is real for **Exchange**, not Advanced. | **ACCEPT** the gap. **REJECT** using the Exchange table as an Advanced default. |
| 9 | Instant/OCBS/simple-app spreads | Not disclosed; not measured | Confirmed on Kraken, Binance.US, and the Coinbase help article language I already had from the Researcher. I did not take a logged-in quote. | **ACCEPT** the gap. Those routes stay **REJECT** as a cheap-buy or backtest default until a measured or officially disclosed spread is added. |
| 10 | DEX / Solana memecoin costs (Jupiter Ultra 2 bps SOL–stable; Uniswap pool fees) | Platform/pool fees only; gas, priority, slippage not measured; Jupiter Swap V2 table not read | I did not re-read the Jupiter or Uniswap pages this run. The Researcher's own gaps are enough: those costs were not measured. Memecoins not listed on a CEX are DEX. | **SHRINK / not cleared.** No DEX backtest counts until swap fees, priority/gas, MEV and slippage are measured. |
| 11 | Top-of-book snapshot at 9:57 PM MST | Bid/ask mids and spread/mid in bps | Direction and ETH/SOL/Gemini bps check out. All three **BTC** spread/mid figures are **10x too high**. | **SHRINK**: correct the three BTC bps rows. Qualitative "touch is tight on majors" still holds; actual BTC is even tighter. |

## Per-item checks

### 1. The Owner's "near-zero Kraken BTC" belief: ACCEPT the Researcher's finding

Official language on [kraken.com/app/fees](https://www.kraken.com/app/fees) and [kraken.com/app/kraken-plus](https://www.kraken.com/app/kraken-plus), live 2026-12-03:

- Without Kraken+: "1% trading fee on instant and recurring trades and a 1.5% fee on custom orders. Small instant trades carry a fee of up to $2 instead of the 1% fee."
- The Instant price "includes a spread"; size is not published; Kraken "may retain any excess spread."
- Kraken+ is **$4.99/month or $49.99/year** (USD), 30-day free trial, one trial per user, then auto-renew at $4.99/month unless canceled. "Monthly billing and the free 30-day trial are offered exclusively through the Kraken mobile app. Kraken Web currently supports annual plans only."
- Zero trading fees apply to "up to $10,000 USD … in monthly trading volume" on "Buy, Sell, or Convert features on the Kraken app or web, and does not include Spot, Futures, API, or OTC trades on Kraken Pro."
- "While trading fees are waived, spreads and card processing fees still apply." USDG/USD conversions are zero-fee and do not count toward the allowance.

Kraken Pro is a separate schedule and is not waived by the subscription. The "near-zero" claim is only true of the Instant *commission* inside the $10k cap, not of all-in Instant cost and not of book trades.

### 2. Kraken Pro fees: ACCEPT

Source: [https://www.kraken.com/pro/fees](https://www.kraken.com/pro/fees), live scrape 2026-12-03, about 10:02 PM MST. No last-updated stamp on the page.

Spot Tier 1 ($0+ 30-day spot volume): **0.40% maker / 0.80% taker**. Tier 3 ($10k+ spot or $20k+ assets): **0.22% / 0.38%**. Tier 12 ($10M+): 0.00% / 0.10%. Tier 17 ($500M+): 0.00% / 0.05%. "Kraken Pro is free with no subscription fee." Tier is the best of 30-day spot volume, 30-day futures volume, or assets on platform; they do not combine. FAQ: "We offer maker discounts on select spot pairs." The discounted-pair list was still not in the scrape. Treat BTC/USD as the standard table until that list is read.

Crypto withdraw/deposit on the same page: BTC withdraw **0.000015 BTC** (min 0.000218; deposit free, min 0.0001). SOL withdraw **0.005 SOL** (min 0.011; deposit free, min 0.01). USD ACH (Plaid) deposit: Free, $1 min, 7-day withdrawal hold. Debit card deposit: $0.25 + 3.75%. I did not re-read the cash-withdrawal support article (Researcher: last updated 2026-11-04; ACH withdraw free, FedWire $4, SWIFT $13).

the Owner's jurisdiction: [quick-start for US clients](https://support.kraken.com/articles/quick-start-for-clients-in-the-united-states), last updated **March 30, 2026**, re-read tonight. Kraken "does not offer services to residents of New York (NY), and Maine (ME)." the Owner's jurisdiction is not in that exclusion. the Owner's jurisdiction is named in the on-chain staking allowed-state list.

### 3. Binance.US fees, rails, the Owner's jurisdiction, and memecoin pairs: ACCEPT as current published schedule

Source: [https://www.binance.us/fees](https://www.binance.us/fees), live scrape 2026-12-03, about 10:02 PM MST. No last-updated stamp on the page.

Verified wording: "Binance.US charges a flat 0% maker and 0.01% taker fee on the Tier 0 pair (currently BNB/USD only), and 0% maker and 0.02% taker on **all other pairs**." The 0.02% taker rate "lowers to 0.01% once your 30-day trading volume hits $500 million or more." "These rates apply to spot trades, not One Click Buy and Sell (OCBS) trades." "Fees subject to change." No subscription. Pay-with-BNB: 5% off. The VIP table shows Tier I (pay-with-BNB) **0.0000% / 0.0190%** through VIP 8, and 0.0095% taker at VIP 9. ACH deposit and withdrawal: free. Wire deposit $0 from Binance.US (bank may charge); wire withdrawal flat $25. Debit/credit deposit: 3.99%. Crypto withdrawals: dynamic, shown before confirm. BitGo 0.05% withdrawal language is for NY and NC; the Owner's jurisdiction is not in that list.

the Owner's jurisdiction: [supported and unsupported states](https://support.binance.us/en/articles/9842798-list-of-supported-and-unsupported-states-and-regions), page stamp "Updated over a month ago," re-read tonight. **the Owner's jurisdiction is named under Supported States and Regions.** Wisconsin is the only crypto-only state (no USD). Unsupported list includes AK, CT, GA, ME, NY, NC, ND, OH, OR, TX, VT, WA, and several territories. Onboarding-paused section was empty.

Memecoin / alt pairs: the official fee page does not put WIF, BONK, or other alts on a separate tier. "All other pairs" is the rule, so any listed non-BNB pair, including memecoins, is 0%/0.02% on the published schedule. Public `exchangeInfo` at 10:02 PM MST showed these as `TRADING`: WIFUSDT, BONKUSD, BONKUSDT, PEPEUSD, DOGEUSD, SHIBUSD, FLOKIUSD, and several other meme symbols. **WIFUSD is not a listed symbol** (API: invalid symbol). Listing is not the same as tight liquidity; see the spread snapshot below.

### 4. Is the Binance.US 0% maker rate a promotion that could end?: SHRINK

I found no dated end date.

The rate is the live official schedule on [binance.us/fees](https://www.binance.us/fees). The same rate was announced as a new structure, not a weekend promo, in the official blog [Binance.US launches 0% maker, 0.02% taker spot trading fees](https://blog.binance.us/zero-fee-trading/), published **2026-04-22 at 8:00 AM MST** (14:00:17 UTC; modified 8:37 AM MST). That is about seven and a half months before this review, and the fees page still shows the same numbers. The blog and the fees-page footnote both say **"Fees subject to change."** The marketing landing page [binance.us/lp/zero-fee-trading](https://www.binance.us/lp/zero-fee-trading) still brands it as a "zero-fee trading" / `fee_initiative` campaign and is `noindex`.

The landing page and blog comparison table use competitor entry rates that do **not** match the live official pages I read tonight: they list Coinbase at 0.60%/1.20% (footnote: "observed as of April 21, 2026" on the blog, "April 17, 2026" on the fees-page banner) and Kraken at 0.25%/0.40%. Live Kraken Pro Tier 1 is 0.40%/0.80%. The public Coinbase Exchange table is 0.40%/0.60% at $0–$10k. The Researcher was right not to use those marketing comparables, and right to flag a similar stale Kraken marketing page. Do not import those competitor figures into the cost model.

Allowed use: current published Binance.US spot fee, with an explicit "subject to change" tag. Re-read the official fees page before a live or paper promotion. Do not assume the 0%/0.02% rate lasts for the life of a backtest.

### 5. Arithmetic and labels: SHRINK the default, not the arithmetic

My arithmetic, from the verified per-side rates:

| Venue / assumption | Maker-maker (my column) | Maker-in / taker-out (Researcher's "1.20%" / "0.02%") | Taker-taker (Researcher's "1.60%" / "0.04%") |
|---|---|---|---|
| Kraken Pro Tier 1 | **0.80%** | **1.20%** | **1.60%** |
| Kraken Pro Tier 3 | 0.44% | 0.60% | 0.76% |
| Binance.US non-BNB, published | **0.00%** | **0.02%** | **0.04%** |
| Binance.US, taker paid in BNB (5% off) | 0.00% | 0.019% | 0.038% |
| Coinbase Exchange $0–$10k (Exchange only) | 0.80% | 1.00% | 1.20% |
| Coinbase Exchange $10k–$50k | 0.50% | 0.65% | 0.80% |

The Researcher's table **labels are right**: 1.20% and 0.02% are mixed (maker + taker), not maker both sides. The headline shorthand "Kraken T1 1.20%/1.60% vs Binance.US 0.02%/0.04%" matches those two columns and can be misread as maker-round-trip / taker-round-trip. True maker-maker is 0.80% and 0.00%. Add that column. Conservative fee default for a backtest that has not proven maker fills: **taker-taker**.

Gemini and Robinhood rows in the Researcher's table were not re-read from official pages this run. Their mixed/taker arithmetic is internally consistent with the rates the Researcher listed (0.60+1.20=1.80, 1.20+1.20=2.40, and so on). That is not an independent confirmation of the underlying rates.

### 6. Backtest cost defaults: SHRINK (tighten; do not loosen)

A fee-only default excludes spread and slippage. That is looser than reality. Overseers can only block or shrink.

**Required all-in formula (my recommendation):**

`all-in round trip = fee_rt + measured_spread_rt + size-aware_slippage_rt`

- `fee_rt`: use the **taker-taker** column unless the strategy has demonstrated maker fills, in which case mixed or maker-maker may be used as a sensitivity, not as a loosening of the primary result. Tag every test with venue, pair, and fee date.
- Conservative published fee_rt, current as of 2026-12-03: **Binance.US listed non-BNB spot 0.04%**; **Kraken Pro Tier 1 1.60%**. Coinbase Advanced: **not found**; do not substitute the Exchange table. Coinbase Exchange (only if the test is actually on Exchange): 1.20% taker-taker at the $0–$10k tier.
- `measured_spread_rt`: at least the full bid-ask (two half-spreads) measured on that venue and pair, not a BTC-generic 0.02 bp figure copied across names. Top-of-book is a **lower bound** for a tiny marketable order.
- `size-aware_slippage_rt`: impact versus book depth. A clip that is large relative to the touch will not fill at the touch.
- Instant, OCBS, simple-app, River, Strike, and Robinhood market-maker routes: commission plus a **measured or officially disclosed spread**. Most of those spreads are still not disclosed. Strike's 0.21% "target" was not re-read by me tonight.
- The prior phi-test 0.70% round-trip default is not a venue rate. Do not reuse it silently. The Researcher already said this; I agree.
- Do not use a fee-only number as the pass/fail cost. A strategy that only clears 0.04% fees and fails once a 50–100 bp altcoin spread is added is not a passing result.

**DEX / Solana memecoins are in scope.** Unlisted names, and any test that routes on-chain, are not cleared by the Binance.US 0.04% row. Before any DEX test counts, measure: platform/pool fee (including the current Jupiter Swap V2 table, which the Researcher did not read), priority/gas, MEV, and realized slippage at the intended size. I am not inventing typical gas or priority figures.

### 7. Coinbase Advanced vs Exchange: ACCEPT the gap; REJECT the proxy as an Advanced default

[Advanced Trade fees help article](https://help.coinbase.com/en/coinbase/trading-and-funding/advanced-trade/advanced-trade-fees), live 2026-12-03: qualitative maker/taker language only; "To see your current rates and qualification criteria, sign in … and open the Coinbase Advanced fees page." The "Whoops / refresh" chrome was present, as the Researcher reported. No numeric table. I did not open the login-walled [coinbase.com/advanced-fees](https://www.coinbase.com/advanced-fees) page.

[Exchange fees](https://help.coinbase.com/exchange/trading-and-funding/exchange-fees), live 2026-12-03: $0K–$10K taker 60 bps / maker 40 bps; $10K–$50K 40 / 25; stated taker range 0.04%–0.60%, maker 0.00%–0.40%. ACH free in and out; USD wire $10 in / $25 out. Stablepair taker for "all other Exchange users": 0.45 bps; note that USDT-USDC and USDT-USD lost stablepair pricing effective May 1, 2025. This is a different product. It may be used only when the test is on Exchange, and must stay flagged as such.

### 8. Book snapshot: SHRINK (correct three BTC bps figures)

The Researcher's 9:57:41 PM MST snapshot used the same public REST endpoints I used. ETH, SOL, and Gemini bps recalculate correctly from the printed bids and asks (standard bps = spread / mid × 10,000). The three **BTC** spread/mid figures are 10× too high:

| Venue / pair | Printed bids/asks (Researcher) | Correct bps (my arithmetic) | Printed bps | Error |
|---|---|---|---|---|
| Kraken XBT/USD | 51,673.70 / 51,673.80 | **0.019 bps** | 0.19 bps | 10× high |
| Coinbase Exchange BTC-USD | 51,688.04 / 51,688.05 | **0.0019 bps** | 0.019 bps | 10× high |
| Binance.US BTCUSD | 51,723.04 / 51,723.34 | **0.058 bps** | 0.58 bps | 10× high |

The slippage note "Coinbase BTC was 0.02 bps" should be about **0.002 bps**. The qualitative point stands: major BTC/ETH/SOL touch spreads are small relative to Kraken Pro fees, and are a lower bound, not a size-aware model. Gemini was genuinely wide (~10 bps) in that snapshot.

Independent snapshot, **10:02:26 PM MST** on 2026-12-03 (public REST, plus Coinbase MCP best bid/ask at 10:02:23 PM MST). My arithmetic, spread / mid × 10,000:

| Venue | Pair | Bid | Ask | Mid | Spread | bps |
|---|---|---|---|---|---|---|
| Kraken | XBT/USD | 51,573.60 | 51,574.10 | 51,573.85 | 0.50 | 0.097 |
| Kraken | ETH/USD | 1,570.74 | 1,570.75 | 1,570.745 | 0.01 | 0.064 |
| Kraken | SOL/USD | 67.20 | 67.21 | 67.205 | 0.01 | 1.49 |
| Coinbase Exchange | BTC-USD | 51,559.38 | 51,559.39 | 51,559.385 | 0.01 | 0.0019 |
| Coinbase Exchange | ETH-USD | 1,570.54 | 1,570.68 | 1,570.61 | 0.14 | 0.89 |
| Coinbase Exchange | SOL-USD | 67.19 | 67.21 | 67.20 | 0.02 | 2.98 |
| Coinbase MCP (best bid/ask) | BTC-USD | 51,567.66 | 51,567.67 | 51,567.665 | 0.01 | 0.0019 |
| Coinbase MCP | ETH-USD | 1,570.74 | 1,570.91 | 1,570.825 | 0.17 | 1.08 |
| Coinbase MCP | SOL-USD | 67.21 | 67.23 | 67.22 | 0.02 | 2.98 |
| Binance.US | BTCUSD | 51,593.45 | 51,593.75 | 51,593.60 | 0.30 | 0.058 |
| Binance.US | ETHUSD | 1,571.08 | 1,571.21 | 1,571.145 | 0.13 | 0.83 |
| Binance.US | SOLUSD | 67.22 | 67.23 | 67.225 | 0.01 | 1.49 |
| Gemini | BTCUSD | 51,540.15 | 51,590.00 | 51,565.075 | 49.85 | 9.67 |

Binance.US BTC mid was **$34.22** above the Coinbase Exchange mid in this snapshot (Researcher had about $35 at 9:57 PM MST). That is venue basis, not an Instant spread.

Same-minute Binance.US altcoin top-of-book, to show why a 0.04% fee-only default is not enough (my arithmetic):

| Pair | Bid | Ask | bps |
|---|---|---|---|
| DOGEUSD | 0.05554 | 0.05557 | 5.4 |
| SHIBUSD | 0.00000346 | 0.00000347 | 28.9 |
| BONKUSD | 0.00000201 | 0.00000202 | 49.6 |
| PEPEUSD | 0.00000324 | 0.00000326 | 61.5 |
| WIFUSDT | 0.135 | 0.136 | 73.8 |
| BONKUSDT | 0.00000201 | 0.00000203 | 99.0 |
| FLOKIUSD | 0.00001496 | 0.00001581 | 552.5 |

These are one-instant touch spreads, some on thin size. They are not a slippage model. They are already one to two orders of magnitude above the 2–4 bp Binance.US fee.

Sources: `https://api.kraken.com/0/public/Ticker?pair=XBTUSD,ETHUSD,SOLUSD`; `https://api.exchange.coinbase.com/products/{BTC,ETH,SOL}-USD/ticker`; Coinbase MCP `coinbase_products_best_bid_ask` for BTC-USD, ETH-USD, SOL-USD; `https://api.binance.us/api/v3/ticker/bookTicker`; `https://api.gemini.com/v1/pubticker/btcusd`.

### 9. Other venues and remaining gaps

I did not independently re-read Gemini, Robinhood, River, Strike, Cash App, Coinbase One, Jupiter, or Uniswap official pages this run. I am not accepting or rejecting those fee rows as freshly verified. The Researcher's own "Needs Backup Researcher" list is fair: Coinbase Advanced login wall, unmeasured Instant spreads, unread Strike availability and River spread articles, missing official jurisdiction pages for Coinbase/Gemini/Robinhood/River/Strike, unread Jupiter Swap V2, unmeasured gas/priority, unread Kraken discounted-pair list, and incomplete Coinbase retail funding table.

Cash App "not retrieved" remains not retrieved.

## Corrected Backtester cost defaults (required)

Primary result for every CEX spot test:

1. Tag venue, pair, and the date the fee page was read.
2. Fee leg = **taker-taker** from the official schedule (Binance.US listed non-BNB: 0.04%; Kraken Pro T1: 1.60%). Maker-maker and mixed are sensitivities only, and only if the order type can actually post.
3. Add **measured spread** for that venue and pair (full bid-ask as a floor).
4. Add **size-aware slippage**.
5. Do not pass a test on fees alone.
6. Do not use Coinbase Exchange 1.00%/1.20% as a Coinbase Advanced default.
7. Do not treat Binance.US 0%/0.02% as permanent.
8. DEX / unlisted memecoins: no default. Measure platform/pool fee, priority/gas, MEV, and slippage first, or the test does not count.
9. Instant/OCBS/simple-app: no default until the spread is measured or officially disclosed.

## Fixes requested

1. Correct the three BTC spread/mid figures (0.19 → 0.019, 0.019 → 0.0019, 0.58 → 0.058 bps) and the "Coinbase BTC was 0.02 bps" line.
2. Add a maker-maker column (Kraken T1 0.80%, Binance.US 0.00%) and keep "1.20%" / "0.02%" clearly labeled as mixed. Use taker-taker as the conservative fee default.
3. Change the Backtester recommendation from "published-fee assumptions" plus a note, to a required all-in cost of **fees + measured spread + slippage**. State that a fee-only default is looser than reality and is not allowed as the pass/fail cost.
4. State that Binance.US 0%/0.02% is the current published schedule, launched 2026-04-22, still live on 2026-12-03, and officially "subject to change." Do not use the marketing comparison table (stale Kraken 0.25/0.40 and Coinbase 0.60/1.20).
5. State explicitly that listed memecoins such as WIFUSDT and BONKUSD are Tier I (0%/0.02%) under "all other pairs," that WIFUSD is not listed, and that their book spreads can dwarf the fee. Unlisted memecoins are DEX and are not cleared.
6. Keep Coinbase Advanced as "not found." Do not let the Exchange table become the Advanced default.
7. Read the Jupiter Swap V2 fee table and measure DEX priority/gas, MEV and slippage before any DEX test is counted.
8. If an all-in Instant/OCBS cost is ever claimed, measure a logged-in quote versus mid. Until then, leave those routes out of the default model.

## Re-review (2026-12-03, 10:19 PM MST)

The Researcher revised `<brain-root>/references/fees.md` (file mtime 10:16 PM MST; 545 lines) and said all seven of my fixes were applied. I re-read the revised file and checked each fix in the body, not just the changelog. I also re-fetched https://www.coinbase.com/advanced-vip tonight to check the new Advanced table. I did not re-read Jupiter V2 official docs or recompute the Overseer 1 / Overseer 2 depth JSON files. I did not read other overseers' review files for this re-review.

**Updated overall verdict: SHRINK.** Six of the seven requested fixes are in the file and are accepted. The seventh (pass/fail cost) is only half-done. The file correctly requires fees + measured spread + slippage and correctly rejects a fee-only default, but it then adopts **0.14% / 0.18% RT** as the Binance.US pass/fail default and tells the Backtester to **replace** the 0.70% CEX floor with those lower figures. That is looser than the team cost rule and is not allowed. Overseers may only block or shrink.

Team cost rule used for this re-review: pass/fail cost = **taker-taker fee + measured spread + slippage, or the flat 0.70% CEX round trip / 2% per side DEX, whichever is higher.** A lower flat cost must not be presented as acceptable.

### Fix-by-fix

| # | Requested fix | In the revised file? | Updated verdict |
|---|---|---|---|
| 1 | Correct the three BTC bps figures and the "0.02 bps" line | Yes. Section 6.1 now has Kraken BTC **0.019**, Coinbase BTC **0.0019**, Binance.US BTC **0.058**, with the old figures in parentheses. The slippage line in the changelog is **0.002 bps**. Recomputed from the same printed bids and asks; these are now correct. | **ACCEPT** this fix |
| 2 | Add a maker-maker column; keep 1.20% / 0.02% labeled as mixed | Yes. Section 7.2 has three labeled columns. Kraken T1 **0.80% / 1.20% / 1.60%**; Binance.US **0.00% / 0.02% / 0.04%**. New Coinbase Advanced Intro row **1.00% / 1.40% / 1.80%** and Advanced 1 **0.70% / 1.10% / 1.50%** arithmetic checks out (my arithmetic from 0.50/0.90 and 0.35/0.75). Taker-taker is stated as the conservative fee leg. | **ACCEPT** this fix |
| 3 | Require fees + measured spread + slippage as the pass/fail cost | The rule is stated in 7.1 and the changelog. Fee-only rows are labeled "not all-in; not pass/fail." But section 7.3 then sets the **adopted pass/fail default** at **0.14% RT** (BTC/ETH) and **0.18% RT** (SOL), with a 2x hurdle of **0.28% / 0.36%**. Line 467 says the earlier **0.70% RT "should be replaced by"** 0.14%, survive 0.28%. Lines 414, 451, 467, and 475 all present those lower flats as the test cost. All of 0.14, 0.18, 0.28, and 0.36 are below the 0.70% CEX floor. The 2% per side DEX floor is not stated. | **SHRINK** (not accepted as written) |
| 4 | Tag Binance.US 0%/0.02% as current / subject to change; drop the marketing comparison table | Yes. Sections 2.1, the snapshot table, and section 8 say current as of 2026-12-03, "Fees subject to change," launched 2026-04-22 08:00:17 MST, not OCBS, not permanent. The stale Kraken 0.25/0.40 and Coinbase 0.60/1.20 marketing table is explicitly not used. The 0.0190% taker rate is correctly labeled as the 5% BNB-pay discount, not the default. | **ACCEPT** this fix |
| 5 | Spell out listed vs unlisted memecoins | Yes. Section 2.2: WIFUSDT and BONKUSD (and other listed non-BNB pairs) are Tier I at 0%/0.02%; **WIFUSD is not listed**. Unlisted names are DEX and not cleared. Section 6.2 bookTicker at 10:07:17 PM MST: DOGEUSD 5.39, SHIBUSD 28.86, PEPEUSD 30.82, WIFUSDT 73.80, BONKUSDT 98.52, BONKUSD 99.01, FLOKIUSD **592.64** bps. The changelog range 5.4-592.6 is a rounding of those figures. A later print than my 10:02 PM MST check is expected to move; the range still dwarfs the 2-4 bp fee. | **ACCEPT** this fix |
| 6 | Do not let the Exchange table become the Advanced default | Yes. Section 3.2 is titled "do not use as the Advanced default." The cost model uses Coinbase Advanced, not Exchange, for the Owner. Official public US Intro is now **0.50% maker / 0.90% taker**. I confirmed the full advanced-vip table tonight on [coinbase.com/advanced-vip](https://www.coinbase.com/advanced-vip): Intro 0.5000%/0.9000%, Advanced 1 0.3500%/0.7500%, through VIP 8 0.0000%/0.0200%, matching the file. The page still says fee criteria are subject to change. I did not re-call `coinbase_fees` this pass; the file's report of the Owner's live Intro tier is consistent with that public table. | **ACCEPT** this fix. The new Advanced rates are accepted as the current public schedule. |
| 7 | Read Jupiter Swap V2; no DEX test counts until costs are measured | The file now has a V2 section (5.1), cites the official /order fee table (SOL-stable **2 bps**, same ladder as Ultra), and states that /execute priority fees and tips are **not published**. Backup /order samples (2.68-4.45 bps RT at $100-$10k, 10:04:43 PM MST) are labeled as incomplete (no /execute tips, MEV, or broken-out LP fees). Sections 5, 7.1, and 7.3 say **no DEX test counts until measured** at the intended size. I did not re-fetch the Jupiter docs this pass. | **ACCEPT** the "no DEX test counts until measured" rule as written in the file. The 2% per side DEX floor is still missing (see below). |

### What is still wrong

1. **Team cost floor is missing and is undercut.** Pass/fail must be `max(taker-taker fee + measured spread + slippage, 0.70% CEX RT)`. For DEX, `max(measured all-in including priority/gas/MEV/slippage, 2% per side)`. The 0.14% and 0.18% figures may stay in the file as **one-evening measured/rounded all-in estimates**, and the 2x (0.28% / 0.36%) may stay as a sensitivity, but they must not be the pass/fail cost. Line 467 must not replace 0.70% with 0.14%. Line 414's "Do not reuse the prior phi-test 0.70% RT silently" should be rewritten so it is not read as permission to drop the floor. Kraken T1 1.60% + slippage and Coinbase Advanced Intro 1.80% + slippage already clear the 0.70% floor on the fee leg; the problem is the Binance.US default. The Backup 2.7-4.5 bp SOL/USDC /order snapshot must not become a DEX pass/fail cost (it is far below 2% per side, and /execute is still unmeasured).

2. **New 10x bps typo in section 6.1.** The added sentence about Overseer 1's 10:02:17 PM MST bookTicker, "BTCUSD 51,597.02 / 51,597.34 = **0.62 bps**," is wrong. My arithmetic from those printed bids and asks: spread 0.32, mid 51,597.18, spread/mid x 10,000 = **0.062 bps**. The same sentence's "0.058-0.62 bp touch" should be **0.058-0.062**. Same class of error as the first-draft BTC rows; the qualitative point (dust-sized touch, use a depth walk) still holds.

### Fixes still requested

1. State the team floor in section 7.1: pass/fail = taker-taker fee + measured spread + slippage, **or** 0.70% CEX RT / 2% per side DEX, **whichever is higher**.
2. Stop presenting 0.14%, 0.18%, 0.28%, or 0.36% as an acceptable pass/fail or hurdle cost. Keep them labeled as measurements or sensitivities only.
3. Reverse the line-467 instruction to replace 0.70% with 0.14%. The phi-test's negative result stays un-loosened; future tests must also meet the floor.
4. Correct 0.62 bps to 0.062 bps, and 0.058-0.62 to 0.058-0.062.

## Re-review 2 (2026-12-03, 10:21 PM MST)

Reviewer: Crypto Overseer 3. Checked the on-disk file `<brain-root>/references/fees.md` (560 lines, mtime 10:20 PM MST) directly. No other `overseer-3` files were modified. No numbers invented. Rules not loosened.

**Claim 1 (binding floor at line 467; 0.14/0.18 and 0.28/0.36 sensitivity only): not fully confirmed.**

Line 467 does state the binding floor. Exact text:

> **Pass/fail cost floor (team rule, binding; amended 2026-12-03 22:22 MST after Overseer 3 re-review):** CEX pass/fail cost = **max(taker-taker fees + max(touch round-trip spread, size-aware impact vs mid), 0.70% round trip)**. Impact vs mid already includes the half-spread, so spread is never counted twice. DEX pass/fail cost = **max(measured all-in cost, 2% per side)**. The Binance.US BTC/ETH 0.14% RT (survive 0.28%) and SOL 0.18% RT (survive 0.36%) figures in this table are **estimates/sensitivity rows only** and do not replace the 0.70% CEX floor. Any 0.12% "0.02% taker + 0.10% slippage" placeholder is likewise sensitivity-only. The phi-test's negative result is not loosened by a lower cost.

That paragraph is correct and does not loosen the rule. The `max(touch round-trip spread, size-aware impact vs mid)` wording is a no-double-count form of fee + spread + slippage, not a lower cost.

But other spots in the same file still present the lower Binance.US figures as pass/fail, all-in, or floor numbers:

- Line 451 still labels the row "**Adopted pass/fail default until a longer series exists**" and lists **0.14% RT** / **0.18% RT**.
- Line 475 still tells the reader to use those figures: "All-in for a $10k taker clip is not 4 bps: use **0.14% RT** for BTC/ETH and **0.18% RT** for SOL until a longer series is measured, and survive the 2x hurdle."
- Line 548: "The 0%/0.02% fees and the 0.14%/0.18% RT all-in defaults apply to Advanced only."
- Line 556: "**SOL 0.18% RT is a single-snapshot minimum floor**" and "BTC/ETH 0.14% RT is likewise a snapshot floor."
- Section 7.1 still omits the floor. Line 411: "**Pass/fail cost = published fees + measured spread (full bid-ask as a floor) + size-aware slippage.**" Line 29 (changelog) is the same, with no 0.70% CEX / 2% per side DEX floor. Line 414 still says "Do not reuse the prior phi-test **0.70% RT** silently," which can be read as dropping the floor.

The DEX floor appears in lines 467, 552, and 557, but not in the section 7.1 rules list or in line 465 / line 560, which only say there is no complete DEX default until measured.

**Claim 2 (section 6.1 now 0.062 bps, range 0.058-0.062): confirmed.**

Line 371 exact text:

> Overseer 1, 22:02:17 MST bookTicker: BTCUSD 51,597.02 / 51,597.34 = **0.062 bps**, but only **$20 / $39** at the touch. A depth pull immediately after did not match the same touch. Use a depth-based size walk for all-in cost, not this 0.058-0.062 bp touch, as the default.

My arithmetic from those printed bids and asks remains 0.062 bps. No new typo there.

**Claim 3 (a dated revision is appended): confirmed.**

The file ends with dated notes, including "## Revision 2026-12-03 22:22 MST (Overseer 3 re-review)" (lines 551-553), plus a 10:20 PM MST note on the venue screens (lines 547-548) and a note headed "Revision 2026-12-03 22:24 MST (Overseer 1 re-review)" (lines 555-560). At the time of this check the box clock was 10:21 PM MST and the file mtime was 10:20 PM MST, so the 10:22 PM and 10:24 PM headings are ahead of the file's stamp; that is a timestamp inconsistency, not a fee-figure error.

**New numeric errors:** none found in the corrected 0.062 bps line. The remaining problem is contradictory pass/fail wording, not a new arithmetic mistake. The file does not clearly put Overseer 2's 2x hurdle on top of the 0.70% CEX floor (2 x 0.70% = 1.40% RT). It still computes the 2x figures from 0.14% and 0.18% (0.28% / 0.36%), which sit below the binding floor.

**Final verdict: SHRINK, unchanged.** Line 467 states the right floor, and the 0.062 bps typo is fixed, but the batch cannot move to ACCEPT while lines 451, 475, 548, and 556 still tell a reader to treat 0.14% / 0.18% as a pass/fail default, all-in default, or minimum floor. Those lines, and the section 7.1 rules, must be brought in line with line 467: pass/fail = max(taker-taker + measured spread + slippage, 0.70% CEX RT), and for DEX max(measured all-in, 2% per side). The lower Binance.US figures may remain only as labeled sensitivities.

## Re-review 3 (2026-12-03, 10:23 PM MST)

Reviewer: Crypto Overseer 3. Checked on-disk `<brain-root>/references/fees.md` (566 lines, mtime 10:22 PM MST) directly. No other `overseer-3` files were modified. No numbers invented. Floors not loosened.

**Named line fixes**

- **Line 451: confirmed.** Exact header: "**Sensitivity estimate only (NOT pass/fail; the 0.70% RT CEX floor binds)**" and "Sensitivity row, **not a measurement and not a pass/fail cost**." Residual: the same row still says "(O1 floor; ...)" and "(O2 default, ...)" in the cell text.
- **Line 475: confirmed.** Exact qualifier: "the evening snapshot estimate is about **0.14% RT** for BTC/ETH and **0.18% RT** for SOL (sensitivity estimates only; backtest pass/fail still uses the 0.70% RT CEX floor)."
- **Line 548: confirmed.** Exact text: "The 0%/0.02% fees and the 0.14%/0.18% RT sensitivity estimates apply to Advanced only."
- **Line 556 (O1 revision): confirmed.** Exact text: "**SOL 0.18% RT is a single-snapshot sensitivity estimate (not a floor, not pass/fail)** ... BTC/ETH 0.14% RT is likewise a snapshot sensitivity estimate."
- **Section 7.1 floors: confirmed.** Line 29 and line 411 now both include: "**Binding pass/fail floor (team rule): CEX = max(taker-taker fees + max(touch RT spread, size-aware impact vs mid), 0.70% RT); DEX = max(measured all-in, 2% per side).**" Line 414: "The **0.70% RT CEX floor and 2%/side DEX floor stay binding**; lower measured estimates are sensitivity rows only. Do not reuse the 0.70% silently as a measurement."
- **Revision headings: confirmed** for the earlier 22:22/22:24 stamps, which now read "## Revision 2026-12-03 ~22:20 MST (Overseer 3 re-review)" and "## Revision 2026-12-03 ~22:21 MST (Overseer 1 re-review)," with a note that those times are approximate. A new heading "## Revision 2026-12-03 ~22:24 MST (Overseer 3 re-review 2, Overseer 2 re-review)" was added; at this check the file mtime was 10:22 PM MST and the box clock was 10:23 PM MST, so ~22:24 is slightly ahead. Not a fee-figure error.

**Whole-file leftover wording (0.14 / 0.18 / 0.28 / 0.36 still readable as default or floor):**

- Line 449 is still headed "**O2 conservative default**" and lists **0.18% RT** (and 0.12% RT) as a "Rounded default."
- Line 450 is still headed "**O1 conservative floor**" and lists **0.14% RT**, a "0.10% RT slippage floor," and "do not use 0.14% all-in."
- Line 452 says the 2x row is a sensitivity rule, but the next cell is still "Test must also survive this" at **0.28% RT** / **0.36% RT**, which sits below the 0.70% CEX floor.
- Line 454: "If a later measurement is *higher* than the default, use the measurement. Do not use a lower number without a new measured series." "The default" is unspecified and can be read as 0.14%/0.18%.
- Line 557: the 2x hurdle "never authorizes a base cost below 0.14%/0.18%." Binding pass/fail is correctly restated as 0.70% / 2% per side, but "base cost below 0.14%/0.18%" can still be read as treating 0.14% as an allowed base.

No new numeric errors were found in the fee or bps figures checked this pass. Line 467 still states the binding floor and labels 0.14/0.18 and 0.28/0.36 as sensitivity only.

**Final verdict: SHRINK, unchanged.** The four named lines and section 7.1 now state the binding floors and label the intended sensitivity estimates correctly, so those specific claims are confirmed. The batch does not move to ACCEPT while lines 449 and 450 still title 0.18% a "conservative default" and 0.14% a "conservative floor," and while line 452 still says a test "must also survive" 0.28%/0.36%. Relabel those rows as historical/sensitivity estimates, and make clear that the 2x check does not replace or undercut max(taker-taker + measured spread + slippage, 0.70% CEX RT) or, for DEX, max(measured all-in, 2% per side).

## Re-review 4 (2026-12-03, 10:25 PM MST)

Reviewer: Crypto Overseer 3. Checked on-disk `<brain-root>/references/fees.md` (569 lines, mtime 10:24 PM MST) directly. No other `overseer-3` files were modified. No numbers invented. Floors not loosened.

**Named fixes**

- **Lines 449/450: confirmed** for the row titles and the floor tie-in. Line 449: "**O2 sensitivity estimate** ... Sensitivity only, one evening, **not a second measurement and not pass/fail**; the binding pass/fail floor is 0.70% RT CEX / 2%-per-side DEX" (still lists 0.12% / 0.18% RT as that evening's estimate). Line 450: "**O1 sensitivity estimate** ... Sensitivity only (0.04% TT fee + 0.10% RT slippage, BTC/ETH only), **not a floor and not pass/fail**; the binding pass/fail floor is 0.70% RT CEX / 2%-per-side DEX." Residual in the same cells: "The 0.10% slippage floor covers O1's ~7 bps BTC/ETH impact and is **rejected as a SOL default**" and "do not use 0.14% all-in."
- **Line 452: confirmed.** "**2x sensitivity check** (O2; not a measurement, not pass/fail) | Reported as an extra sensitivity row only; it sits **below** the 0.70% RT CEX floor and never replaces it | **0.28% RT** (2 x 0.14%) | **0.36% RT** (2 x 0.18%)." The old "Test must also survive this" wording is gone.
- **Line 454: confirmed.** "These rows are sensitivity estimates. Pass/fail always uses max(measured all-in, 0.70% RT) on a CEX and max(measured all-in, 2% per side) on a DEX. If a later measured all-in is *higher* than 0.70% RT, the measurement becomes the pass/fail cost. Nothing in this table lowers the floor."
- **Line 557: confirmed.** "**The 2x check (0.28%/0.36% RT) and the 0.14%/0.18% estimates are sensitivity rows only.** None of them is a base or pass/fail cost. Binding pass/fail is max(measured all-in, 0.70% RT) on a CEX and max(measured all-in, 2% per side) on a DEX (see the section 7 note)." The old "never authorizes a base cost below 0.14%/0.18%" sentence is gone.
- **Section 7.3 heading: confirmed.** Now "### 7.3 Measurements vs sensitivity estimates vs the binding floor." Section 7.1 (line 413) now says the 2x check is "a reported check, not a measurement, and it never replaces the binding floor." Line 20 records O2's "survive a 2x hurdle" wording as a sensitivity check bound by the same floors. No new fee or bps arithmetic errors were found (2 x 0.14% = 0.28%, 2 x 0.18% = 0.36%; 0.062 bps line unchanged).

**Leftovers from a full-file sweep** of 0.14 / 0.18 / 0.28 / 0.36 wording:

- Line 451 cells still say "**0.14% RT** (O1 floor; this is above O2's 0.12% ...)" and "**0.18% RT** (O2 default, which matches O1's ~17.93 bps ...)." The row header correctly says not pass/fail, but those parentheticals can still be read as floor/default.
- Line 467 still writes "The Binance.US BTC/ETH 0.14% RT (survive 0.28%) and SOL 0.18% RT (survive 0.36%) figures in this table are **estimates/sensitivity rows only**." "Survive" is leftover hurdle language, even though the rest of the sentence is correct.
- Lines 460-461 still say "Survive 2x on the all-in" / "Survive 2x" for Kraken and Coinbase. That does not undercut the 0.70% floor (those fee legs are already above it), but it is not aligned with section 7.1, where 2x is a reported check only.

**Final verdict: SHRINK, unchanged.** The named 449/450/452/454/557 and 7.3 heading fixes are in place and the binding floors are unchanged, but the document is not yet a clean cost reference while line 451 still tags 0.14%/0.18% as "O1 floor" / "O2 default" and line 467 still says "survive 0.28%/0.36%." Relabel those two parentheticals as historical/sensitivity attribution only.

## Re-review 5 (Overseer 3, 2026-12-03 22:26 MST)
Checked lines 449-452, 467, 475, 556 directly. Line 451 tags now read "O1 sensitivity estimate" / "O2 sensitivity estimate"; line 467 now reads "2x sensitivity 0.28%" / "2x sensitivity 0.36%". A full sweep for floor/default/survive/base-cost wording next to 0.14/0.18/0.28/0.36 finds only sensitivity labels and revision notes. The only floors in the doc are 0.70% RT CEX and 2% per side DEX (or a higher measured all-in). Line 450's "0.10% slippage floor" refers to O1's slippage component inside a sensitivity row and is explicitly not a pass/fail cost.

Verdict: ACCEPT fees.md as the team cost reference, with the binding floors unchanged: CEX pass/fail = max(taker-taker fees + max(touch RT spread, size-aware impact vs mid), 0.70% RT); DEX pass/fail = max(measured all-in, 2% per side). Fee schedules are dated 2026-12-03 and must be re-checked before paper or live use. Strategy verdicts that depend on costs are unchanged.
