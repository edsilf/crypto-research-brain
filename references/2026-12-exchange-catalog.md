# Exchange catalog: cheapest and most popular USD on-ramps for the Owner's jurisdiction, plus swap venues (Dec 2026)
Written 2026-12-04 23:53 MST (America/Denver, box clock) by the Crypto Researcher for the Owner via Lead Brain. Research only: no account, no sign-up, no sign-in, no purchase, no trade, no message. Source entries: [SOURCES.md](SOURCES.md), section 1, "Cheapest/most popular USD on-ramps and swap venues for the Owner's jurisdiction" and "Swap sites and DEX aggregators" (added first, 23:43 MST; request t288u, the Owner via Lead Brain 23:42 MST). Raw pages, order-book snapshots, a CSV and a SHA256SUMS list: [2026-12-exchange-catalog-data/](2026-12-exchange-catalog-data/). Terms check for the new data sources: [2026-12-04-exchange-catalog-terms-check.md](2026-12-04-exchange-catalog-terms-check.md). Kraken, Coinbase and Binance.US fee facts are reused from [2026-12-fees-venues-subscriptions.md](2026-12-fees-venues-subscriptions.md) and not redone. The team CEX cost basis (Kraken Pro T1 taker, 1.60% round trip) is not changed by this catalog.

**Evidence labels.** `[official]` = read on the venue's or regulator's own page this session. `[measured]` = computed from data we pulled ourselves (who, when). `[claim]` = third-party site, aggregator, review or press summary; aggregators (cryptobystate, brokerfineprint, cryptsy, dappatlas and similar) quote official pages and can be stale or affiliate-driven. Anything with no label is not measured.

## 1. Headline findings
- **Cheapest published fees for BTC:** Cash App Auto Buy (0% fee, 0% spread, official) and Cash App market buys of $2,000 or more (0% fee, spread-free, official); then Binance.US Advanced (0% maker / 0.02% taker, plus a measured BTC book cost of 3.1 to 4.7 bps today); then Bitstamp spot (0.30% maker / 0.40% taker, plus 1.3 to 2.4 bps measured); then OKX US (0.20% / 0.35%, spread not measured). Recurring buys at Strike and River are 0% after the first week (official). All the cheapest options for small buys are **Bitcoin-only** or **maker/taker order books** that need a limit or market order, not a "tap to buy" screen.
- **the Owner's jurisdiction (official) CONFIRMED:** Kraken, Coinbase (from the fees study; jurisdiction list not found for Coinbase), Binance.US, Gemini, Crypto.com, Robinhood, Strike, Swan, eToro US, Fidelity Crypto. **NOT CONFIRMED on an official list:** Cash App, PayPal, Venmo, River, Bitstamp USA, OKX US, SoFi, Public, Webull, Schwab. **Unclear or likely not:** Uphold (official pages do not name the Owner's jurisdiction; one third-party review says it excludes the Owner's jurisdiction). **Not available to US residents:** Bitget, Bybit. Swap side: Jupiter's interface and Changelly say they do not serve the US.
- **the Owner's jurisdiction has no money-transmitter licensing** (official the Owner's jurisdiction Division of Banking and Financial Institutions page: "the Owner's jurisdiction Does Not Regulate Money Transmitters"; https://doa.mt.gov/bfid, fetched 2026-12-04). So the Owner's jurisdiction does not appear on state licence lists, and "not on the licence list" does not mean "not served". Only the venue's own state list or the sign-up screen settles it.
- **Fee-only is not the whole cost.** The simple-buy apps (Robinhood, Webull, Kraken app, Coinbase simple, Crypto.com, Gemini Instant) put a spread inside the price. Where an order book exists we measured the spread; where it does not, the spread is "not measured".
- **Finding that touches earlier team work:** Jupiter's Terms of Use (Block Raccoon S.A.) list the United States among Prohibited Localities (`[claim]` via search excerpts of https://developers.jup.ag/docs/legal/terms-of-use and dexsheet.com, 2026-12; the terms page itself was not re-read in full). The team's 2026-12-03 Jupiter cost measurements (2.68 to 4.45 bps, fees.md section 1) are data on the quote API, not proof a the Owner's jurisdiction user may use the Jupiter interface. Flagged for Lead Brain.

## 2. Ranked lists
Effective cost = fee + spread/book cost, one side, BTC, bank (ACH) funding, central case. "Maker" = resting limit order (cheaper but may not fill). Sizes are single orders. Full table in section 3.

### 2.1 Cheapest for small buys ($25 to $500)
| Rank | Venue | Effective % per buy | Reason | Caveats |
|---|---|---|---|---|
| 1 | **Cash App Auto Buy** (Auto Invest, Round Ups, Paid in Bitcoin) | **0.00%** [official] | "0% fee and spread-free" on Auto Buy products (cash.app/bitcoin/fees) | BTC only. **the Owner's jurisdiction not confirmed on an official list.** Auto Buy is recurring, not a one-off market buy. |
| 2 | **Strike** and **River** recurring | **0.00%** after the first week [official]; first week 0.89% (Strike) / 1.00% (River) | Both publish zero fee on recurring purchases after the first week | BTC only. Strike says its spread target is 0.21%; River says spread "may be included". Spreads not measured. River jurisdiction not confirmed. |
| 3 | **Binance.US Advanced** (taker) | **0.05% to 0.07%** (0.02% fee + 3.1 to 4.7 bps measured BTC book; maker 0%) | Lowest published exchange fee | Order-book ticket, not the app's simple buy (Buy/Auto-Buy use an unpublished spread). Binance.US data is BACKGROUND ONLY (decisions 14-16): not a cost source or verdict-decider. |
| 4 | **Bitstamp spot** (maker / taker) | **0.30% maker; 0.41% to 0.42% taker** (0.40% + 1.3 to 1.7 bps measured) | Official schedule valid from 1 Dec 2026; ACH free | **the Owner's jurisdiction not confirmed.** Book measured on the global BTC/USD book; US book not confirmed. |
| 5 | **Kraken Pro** (T1) | **0.40% maker; 0.82% taker** (fees study) | Reused; no subscription | Kraken app is 2.5% (1% + 1.47% measured spread) and Kraken+ does not beat Pro (fees study). |
Next in line: Schwab Crypto 0.75% (zero spread, `[official]` page; jurisdiction and rollout not confirmed), Coinbase Advanced 0.50% / 0.90%, Robinhood default ~0.96% (spread only, example [official]), eToro / Fidelity / Webull 1.00%, Public 1.26% to 2.76% (flat fee ladder), SoFi 1.90%, PayPal/Venmo about 3.0% to 3.2% (fee 1.8% to 2.2% + ~1% spread claim), Coinbase simple about 2.0% to 6.0% [claim].

### 2.2 Cheapest for larger buys ($1,000 to $10,000)
| Rank | Venue | Effective % per buy | Reason | Caveats |
|---|---|---|---|---|
| 1 | **Cash App market buy $2,000+** | **0.00%** [official] ($1,000 to $1,999: 0.9% + up to 0.75% spread) | 0% fee and spread-free over $2,000 (cash.app/bitcoin/fees) | BTC only. Purchase limits not read. **jurisdiction not confirmed.** |
| 2 | **Binance.US Advanced** (taker) | **0.06% to 0.07%** [fee official; book measured 23:47 MST] | 0% / 0.02% | Background only (decisions 14-16). |
| 3 | **Bitstamp spot** | **0.30% maker; 0.42% taker** [fee official; book measured] | 30-day volume over $10K drops to 0.20% / 0.30% | jurisdiction not confirmed. |
| 4 | **Kraken Pro** | **0.82% taker at T1; 0.38% taker after $10K+ 30-day volume (T3)** [fees study] | Tiered | Tier moves with 30-day volume. |
| 5 | **Schwab 0.75%** / **Coinbase Advanced 0.75% (Advanced 1) to 0.90%** / **Strike 0.79% ($5K+)** | 0.75% to 0.90% | | Schwab: jurisdiction and rollout not confirmed. |
Also: OKX US 0.20% / 0.35% (spread not measured; jurisdiction unclear), Gemini ActiveTrader 0.60% / 1.20% (0.40% / 0.80% at $10K; plus 0.09% measured BTC book, so **about 0.89% to 1.29%**).

### 2.3 Most popular
Popularity here uses each company's own latest filing or release. Definitions differ (monthly actives vs funded accounts vs registered), so this is a rough ordering, not a like-for-like ranking. App-store ranks were not measured.
| Rank | Venue | Signal (source, date) | Note |
|---|---|---|---|
| 1 | **Coinbase** | 7.4M Monthly Transacting Users, Q3 2026 (10-Q for period ended 2026-09-30; Q3 release 2026-10-29); 10.7% crypto volume market share; consumer volume $23.4B (Yahoo summary of release) [official/claim] | Only US crypto-specific user count among the big names. CoinGecko 24h volume 140,051 BTC (self-reported). |
| 2 | **Robinhood (Crypto + Bitstamp)** | 28.7M funded customers (whole app) Q3 2026; crypto notional volume $50B (Robinhood app $21B + Bitstamp $29B) (Q3 2026 release, 2026-10-27) [official/claim] | Crypto revenue and volume both down year over year. |
| 3 | **Kraken (Payward)** | 7.1M funded accounts; $353B platform volume (all products, global), Q3 2026 (Payward release 2026-11-13) [official/claim] | CoinGecko 24h 98,227 BTC. |
| 4 | **Cash App** | 60M monthly transacting actives (whole app, Sep 2026; Block Q3 letter 2026-11-03) [official] | Crypto-only user count not published. BTC only. |
| 5 | **Crypto.com** | "150M users" on the company's About page; Motley Fool 2026-07-30 repeats it [claim] | Registered, global, unverified. CoinGecko 24h 42,582 BTC. |
Others: Gemini 577k MTUs, $4.5B spot trading volume Q3 2026 (8-K 2026-11-12) [official]; Bitstamp $29B Q3 crypto volume; Venmo debit card 6.7M monthly actives (not crypto users); Binance.US no public count (CoinGecko 24h 3,124 BTC); Strike, River, Swan, Public, Webull, SoFi, Fidelity, eToro: none gathered. CoinGecko volumes: fetched 2026-12-04 ~23:46 MST, `Data by CoinGecko`, exchange-reported and not normalized (trust scores: Coinbase 10, Kraken 10, Crypto.com 9, Bitstamp 9, Gemini 8, Binance.US 8).

### 2.4 Best for set-and-forget recurring
| Rank | Venue | Recurring fee | Why | Caveats |
|---|---|---|---|---|
| 1 | **Cash App Auto Buy** | 0% fee, 0% spread [official]; autobuyindex claim checked 2026-11-23 | Cheapest anywhere on paper | BTC only; jurisdiction not confirmed. |
| 2 | **Strike** | 0% after first week (personal accounts) [official] | | BTC only; spread (target 0.21%) not measured. |
| 3 | **River** | 0% from the second weekly order (daily/hourly: from day 8) [official] | | BTC only; spread "may be included"; jurisdiction not confirmed. |
| 4 | **Robinhood Recurring** | No commission; spread (example 0.96%, official as of Jun 15, 2026); limit orders collared to 1% above last trade and may be skipped if price moves more [official] | Multi-asset (BTC, ETH, SOL listed); the Owner's jurisdiction confirmed | Skipped buys are possible. |
| 5 | **Public recurring** | 1.25% flat of order (e.g. $0.31 on a $25 weekly buy) [official Sep 1, 2026] | Multi-asset (BTC, ETH; SOL not verified) | jurisdiction not confirmed. |
Others: Swan (daily/weekly/monthly; standard 1% fee, recurring fee not found); Coinbase One Basic ($4.99/mo, zero fees up to $500/mo plus ~0.5% spread [claim]); Kraken+ (about 1.5% to 2.0% all-in per fees study; 1% fee waived up to $10K/mo); Gemini Recurring (spread, not measured); Binance.US Auto-Buy (spread not measured); SoFi (recurring counts toward tier; 1.9% to 0.9%). Bitstamp, Fidelity, eToro, Webull, Crypto.com, PayPal, Venmo: recurring not verified or unknown.

## 3. Per-venue table
Bucket sizes: one-off BTC buy, ACH. `NM` = not measured. Spread numbers measured by this Researcher, 2026-12-04 23:46:49 to 23:47:58 MST, 10 snapshots each (median; maximum in brackets for context). Raw: data/book_snapshots_catalog.json.

### 3.1 Effective % per buy
| Venue (route) | $25 | $100 | $250 | $500 | $1k | $5k | $10k | Label |
|---|---|---|---|---|---|---|---|---|
| Cash App Auto Buy | 0 | 0 | 0 | 0 | 0 | 0 | 0 | official |
| Cash App market buy | 2.00 + 0-0.75 | 2.00 + 0-0.75 | 2.00 + 0-0.75 | 1.50 + 0-0.75 | 0.90 + 0-0.75 | 0 | 0 | official |
| Strike (non-recurring) | 0.89 | 0.89 | 0.89 | 0.89 | 0.89 | 0.79 | 0.79 | official fee; spread NM |
| River | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | official fee; spread NM |
| Swan | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 (0.99 claim after first $10K) | official |
| Schwab Crypto | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | official; jurisdiction/rollout NM |
| Binance.US Advanced taker | 0.051 | 0.051 | 0.058 | 0.061 | 0.062 | 0.065 | 0.067 | fee official; book measured; BACKGROUND |
| Binance.US Advanced maker | 0 | 0 | 0 | 0 | 0 | 0 | 0 | official |
| Bitstamp spot taker | 0.413 | 0.413 | 0.417 | 0.417 | 0.418 | 0.422 | 0.424 | fee official; book measured (global) |
| Bitstamp spot maker | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 | official |
| Kraken Pro taker (T1) | 0.82 | 0.82 | 0.82 | 0.82 | 0.82 | 0.82 | 0.82 (T3 0.38 after $10K 30d volume) | fees study |
| Kraken Pro maker (T1) | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | fees study |
| Coinbase Advanced taker / maker (Intro) | 0.90 / 0.50 | 0.90 / 0.50 | 0.90 / 0.50 | 0.90 / 0.50 | 0.90 / 0.50 | 0.90 / 0.50 | 0.75 / 0.35 (Adv 1) | fees study |
| OKX US Regular taker / maker | 0.35 / 0.20 + NM | | | | | | | official fee; spread NM; jurisdiction unclear |
| Robinhood default | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | 0.96 | official example (Jun 15, 2026) |
| eToro US | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | official; spread NM |
| Fidelity Crypto | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | official; spread NM |
| Webull | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | official (1% spread) |
| Public (flat max fee, then 1.25%) | 2.76 | 1.69 | 1.32 | 1.26 | 1.25 | 1.25 | 1.25 | official; spread NM |
| SoFi (monthly-volume tier) | 1.90 | 1.90 | 1.90 | 1.90 | 1.50 | 1.25 | 0.90 | official; +0 to 0.10 spread |
| Gemini ActiveTrader taker (<$10K vol) | 1.29 | 1.29 | 1.29 | 1.29 | 1.29 | 1.29 | 0.89 (0.80% tier after $10K vol) | fee official; book measured 9.4 bps median (BTC) |
| Gemini ActiveTrader maker | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 | 0.60 | 0.40 | official |
| PayPal / Venmo | 2.20 + ~1 | 2.00 + ~1 | 1.80 + ~1 | 1.80 + ~1 | 1.80 + ~1 | 1.50 + ~1 | 1.50 + ~1 | fee official; spread ~1% is PayPal's own estimate per cryptsy [claim] |
| Kraken app | 2.5 | 2.5 | 2.5 | 2.5 | 2.5 | 2.5 | 2.5 | fees study (measured 1.47% spread, NYU Stern) |
| Coinbase simple | ~6 | ~3.5 | ~2.0 | ~2.0 | ~2.0 | ~2.0 | ~2.0 | claims only (fees study; NYU Stern measured 3.5% to 4.2% explicit fees on $100-$400 in 2025) |
| Bitstamp Instant Purchase (card) | 4 | 4 | 4 | 4 | 4 | 4 | 4 | official; ACH route uses spot |
| Uphold | NM | 2.05-2.20 + $0.99 under $500 | | | | | | claim; jurisdiction unclear |
| Crypto.com app, Gemini Standard | NM | | | | | | | spread/admin fee not published |

ETH snapshots (median buy-walk, bps vs mid, $100 to $10K): Gemini 4.0, Bitstamp 0.6 to 1.1, Binance.US 3.4 to 5.8. Gemini BTC touch spread median 18.7 bps (maximum 35.9); Bitstamp BTC 2.2 (7.6); Binance.US 3.0 (8.7).

### 3.2 Per-venue facts
Format: **Venue**: the Owner's jurisdiction (label) | buy fees | deposits | recurring | assets | withdrawals | popularity.
- **Kraken**: yes (fees study) | app 1% + spread; Pro 0.40% / 0.80% | see fees study | yes (Kraken+ $4.99/mo or $49.99/yr) | BTC ETH SOL | network-based | 7.1M funded accounts.
- **Coinbase**: available; official jurisdiction list not found | simple: spread + fees (claims), Advanced 0.50% / 0.90% | see fees study | yes | BTC ETH SOL | network-based | 7.4M MTUs.
- **Binance.US**: yes `[official]` supported-states list | Advanced 0% / 0.02%; Buy/Auto-Buy spread unpublished | see fees study | Auto-Buy (ACH or USD balance) | BTC ETH measured; SOL not verified | not re-read | no public count.
- **Gemini**: yes `[official]` (gemini.com/areas-of-availability/jurisdiction-us, USD only) | ActiveTrader 0.60% / 1.20% (0.40/0.80 at $10K, 0.25/0.50 at $25K; Sept 1, 2026); Standard/Instant: spread, % not published on the page read (Feb 15, 2026); ~1% convenience fee `[claim]` (cites Gemini 10-K via brokersandexchanges, Oct 23, 2026); one older source says 0.50% plus flat; Cryptopedia (Mar 2026) 0.20% / 0.40% is stale | ACH not read; debit 3.49% `[claim]` | Recurring orders (spread) | BTC ETH yes (measured book); SOL not verified | not read | 577k MTUs.
- **Crypto.com**: yes `[official]` (help.crypto.com article Sep 15, 2025; 49 states, not NY) | app: admin fee + spread, % not published; Exchange L1 0.25% / 0.50% `[claim]` | ACH free; debit/Apple Pay/Google Pay 1.49% (help article Jun 9, 2026, via brokerfineprint) | not verified | not verified | not read | 150M users `[claim]`.
- **Robinhood Crypto**: yes, every US state `[official]` | 0 commission, spread built in; as of Jun 15, 2026 Robinhood receives $0.95 per $100 from market makers; example spread 0.96%; exchange-routing ladder 0.95% to 0.25% by volume (0.50% to 0.125% reduced) | not read | yes (limit orders collared up to 1%) | BTC ETH SOL | not read | 28.7M funded customers.
- **Cash App**: not confirmed (disclosures list no excluded states; aggregator says all 50 states plus DC `[claim]`; Terms Dec 1, 2026 require US residence) | table in 3.1; Feb 9, 2026 press release announced changes | not read | Auto Buy, Auto Invest, Paid in Bitcoin, Round Ups: 0% | BTC only | standard BTC withdrawals free; on-chain minimum ₿5,000 sats `[official]` | 60M actives.
- **PayPal / Venmo**: not confirmed (PayPal terms require US residence) | 2.20% / 2.00% / 1.80% / 1.50% by size (official PayPal fee page, last updated May 19, 2026; Venmo's own fee page lists the same tiers); the page also says the quoted rate includes a conversion spread (size not published) | not read | PayPal terms mention recurring buys; Venmo unknown | not verified | network fee shown before transfer; receiving free; PayPal-to-Venmo free | no crypto count. Venmo crypto is provided by PayPal Digital dba Venmo Digital since May 19, 2026.
- **Bitstamp (by Robinhood)**: not confirmed (aggregators: all states except HI and NV; cryptobystate lists it "unverified") | official schedule valid from Dec 1, 2026: Standard 0.30% / 0.40% under $10K 30-day volume; ACH deposit and withdrawal free; Instant Purchase 4%; crypto deposits free, withdrawals variable; Basic 1.8% fixed spread `[claim]` | ACH free | not verified | BTC ETH measured; SOL not verified | variable | $29B Q3 volume.
- **Uphold**: unclear. Official regulators page (updated Jul 1, 2026) has no jurisdiction row; help page "Is my location supported?" (updated Nov 30, 2026) names New York (not served) and Louisiana (no new accounts) but not the Owner's jurisdiction; Yahoo Finance (Aug 31, 2026) and other reviews say Uphold leaves out CA, HI, LA, MA, jurisdiction, NE, NY, WI `[claim]`. Fees: spread 2.05% to 2.20% plus $0.99 under $500 `[claim]`.
- **River**: not confirmed (official page says "supported states" with no list; buybitcoinsmart, Aug 12, 2026, says River excludes only NY and NV `[claim]`) | 1.00% up to $1M (support.river.com, Dec 1, 2026) | not read | free recurring after the first week | BTC only | instant cash withdrawal 1% ($1 to $150).
- **Strike**: yes, "United States (all 50 states, D.C., and Puerto Rico)" `[official]` | personal fees by monthly volume: 0.89% to $4,999.99; 0.79% to $49,999.99; 0.69% to $499,999.99; recurring after first week 0%; direct-deposit conversion free up to $20K/mo | BTC only.
- **Swan**: yes, "all US residents" `[official]` (Dec 18, 2025 update) | 1% (Sep 9, 2026); custody 0.03%/mo, waived with auto-withdrawal | daily/weekly/monthly | BTC only; BTC and USD withdrawals free.
- **eToro US**: yes `[official]` list | 1% buy / sell crypto; crypto trading not available in NV, HI, PR, USVI | wallet/withdrawal fees not read; recurring not confirmed.
- **OKX US**: unclear. Official licences page (updated Sep 15, 2026) has no the Owner's jurisdiction heading and no exclusion for the Owner's jurisdiction; trade-reclaim (Oct 13, 2026) says CA, HI, MA, jurisdiction, UT, WY are on neither list `[claim]`. Fees `[official]` ("Updates to U.S. Fee Framework 2026", Jan 8, 2026, modified Aug 11, 2026): Regular 0.200% / 0.350% on Group 1 (BTC-USD, ETH-USD, SOL-USD, etc.), VIP 1 0.100% / 0.200%; Convert has no trading fee, spread not published.
- **Fidelity Crypto**: yes `[official]` (the Owner's jurisdiction section on availability page; Oregon IRA and some assets excluded; not in Guam, PR, USVI) | 1% buy and sell; none on FIDD | BTC, ETH, SOL, LINK, LTC, AAVE and others.
- **Webull**: not confirmed (aggregator: all states, executed by Coinbase outside NY `[claim]`) | 1% spread, no commission `[official]` | BTC ETH SOL.
- **Public.com**: not confirmed (cryptobystate: all states `[claim]`; official: physically in US, via zerohash) | $0.49 to $6.29 flat by order size up to $500; 1.25% over $500; recurring plan 1.25% `[official Sep 1, 2026]`.
- **SoFi Crypto**: not confirmed (needs SSN or ITIN and supported state) | 1.90% / 1.50% / 1.25% / 0.90% by monthly volume (<$1K, $1K to $4,999.99, $5K to $9,999.99, $10K+); built into price; spread up to 0.10% on coin-amount orders `[official]` | BTC ETH SOL (Finder, Nov 2, 2026).
- **Schwab Crypto**: not confirmed (launched May 13, 2026 to a first group; excludes NY and LA at launch per The Block; separate account linked to a brokerage account) | 0.75% with zero spread (Schwab page) | BTC and ETH.
- **Bitget**: NOT AVAILABLE to US residents (Terms of Use, last updated Nov 4, 2026, search excerpt).
- **Bybit**: NOT AVAILABLE in the US (Service Restricted Countries page and Platform T&C 11.3, effective Sep 2, 2026).

## 4. Swap sites and DEX aggregators (secondary list)
Not USD on-ramps: they swap crypto for crypto, so a USD stablecoin is needed first. **Team DEX cost rule: max(measured all-in, 2% per side).** Apply it to every row. Gas and slippage were not measured here; the fees study and earlier DEX notes have the Jupiter and Uniswap measurements.
| Venue | Fee (label) | Typical markup/spread | KYC / US | Chains | Notes |
|---|---|---|---|---|---|
| **Uniswap** (Labs interface, Protocol) | $0 interface fee since Dec 27, 2025 `[official]` (support.uniswap.org). Pool fees: v2 0.30%; v3 0.01/0.05/0.30/1%; v4 any; protocol fee on v4 capped at 0.1% of swap `[official in fees.md]` | LP pool fee dominates; slippage by pool | no KYC; US availability of the interface not checked | Ethereum, Base, others | Non-custodial. Earlier interface fee was 0.25% (The Block, Apr 2024) and is now zero. |
| **1inch** | No interface fee ("made available without charge"); infrastructure fee 0 to 5 bps on stable pairs, 0 to 30 bps on other pairs `[claim]` (bitcoin.com review, read Nov 27, 2026, quoting 1inch's fee pages); help article Oct 9, 2026 | Fusion fills may include resolver margin: NM | no KYC; **US users allowed** (help.1inch.com "Restricted territory", Sep 23, 2026: "available to users in the USA") `[official]` | EVM chains, Solana (not verified) | Terms: restricted persons list. |
| **Jupiter** | Swap V2 platform fee SOL-stable 2 bps; measured live round trip 2.68 to 4.45 bps (Backup, 2026-12-03 22:04:43 MST; fees.md) | priority fees, tips, MEV not measured | **US NOT available** per Terms "Prohibited Localities" `[claim]` via excerpts; not re-read in full | Solana | The team's quote-API measurements do not clear the interface for a the Owner's jurisdiction user. |
| **CoW Swap** | Protocol volume fee 0.02% (2 bps), 0 between stablecoins; quote-improvement fee (half of surplus) `[claim]` (bitcoin.com review Nov 25, 2026; docs.cow.fi/governance/fees is the official page, not re-read) | no separate line item; fees built into received amount | no KYC; US not checked | Ethereum, Gnosis, Base, Arbitrum, others (not verified) | MEV protection via batch auctions. |
| **Matcha (0x)** | 0.25% on most non-stable swaps, 0% stable-to-stable; limit orders 0.25% (0.02% stable); cross-chain 0.40% (0.04% stable) `[official excerpts]` (help.matcha.xyz, "last updated 3 months ago"; dexsheet Dec 1, 2026) | Auto mode includes gas in quote | no KYC; US not checked | EVM chains + Solana | |
| **Changelly** | 0.25% from output amount on floating-rate swaps (`[claim]` via Cryptogeek Oct 23, 2026, Coin Bureau Jun 23, 2026, quoting terms) | spread/markup on fixed rate: NM | KYC on request; **terms restrict the US and its territories** `[claim]` | many | Treat as NOT available in the Owner's jurisdiction. |
| **SimpleSwap** | No explicit fee; margin baked into rate `[claim]` (Oct 19, 2026, May 4, 2026) | **NOT MEASURED** | KYC on risk flags; Terms list restricted locations (US not seen in the excerpt read; not confirmed) | many | |
| **ChangeNOW** | Cost "included in the final rate" (terms); partner default commission 0.4% is for integrations, not the consumer fee `[official]` | **NOT MEASURED** | **US users: mandatory KYC; US service through ChangeNOW Pro**; Pro terms list the Owner's jurisdiction among the US states where crypto-to-crypto is processed via third-party exchangers (https://changenow.io/terms-of-use/changenow-pro; Sep 18, 2026 main terms) `[official]` | many | Main terms prohibit the US except via Pro. |
| **ParaSwap/Velora** | not researched | | | | Not done: no source read. |
Under the team rule, the floor for each swap route is 2% per side until a measured all-in at the intended size beats it.

## 5. the Owner's jurisdiction-unavailable and unconfirmed
- **Not available:** Bitget (US residents, official terms), Bybit (US, official), Jupiter interface (US, Terms per claim excerpts), Changelly (US, claim). ChangeNOW main site (US) excluded; US via Pro only.
- **Unclear or likely not:** Uphold (official pages silent on jurisdiction; a reviewer says excluded); OKX US (jurisdiction on neither list).
- **Not confirmed on an official list (probably available, verify at signup):** Cash App, PayPal, Venmo, River, Bitstamp USA, SoFi, Public, Webull, Schwab (phased launch).
- **Confirmed available:** Kraken, Coinbase (US-wide; jurisdiction list not found), Binance.US, Gemini, Crypto.com, Robinhood, Strike, Swan, eToro US, Fidelity.

## 6. NOT MEASURED (do not use as numbers)
- Spread (app / simple-buy): Kraken app (one measurement only), Coinbase simple (claims), Robinhood (one official example, no order book), Gemini Instant/Recurring, Crypto.com app and admin fee %, Webull 1% (official but not verified against the book), Fidelity, eToro, Public, SoFi (up to 0.10% stated), Strike (0.21% target), River, Swan, PayPal/Venmo (about 1% is PayPal's own estimate via cryptsy), Binance.US Buy/Auto-Buy, Bitstamp US book (global book used), OKX US, Uphold, Cash App (0 to 0.75% stated range).
- the Owner's jurisdiction official lists for Cash App, PayPal, Venmo, River, Bitstamp USA, OKX US, SoFi, Public, Webull, Schwab; Coinbase.
- Gemini deposit methods and withdrawal fees; Gemini official "Standard" fee %; Venmo recurring; River and Strike deposit fees; Fidelity, eToro, Public, SoFi recurring and deposits; Crypto.com exchange spread (API terms 13.2: not used); Cash App purchase limits; SOL support at Gemini, Bitstamp, Binance.US, Public, Crypto.com, PayPal, Venmo, eToro.
- App-store ranks for every venue; crypto-only user counts for Cash App, Crypto.com, PayPal, Venmo, Strike, River, Swan, Fidelity, Webull, Public, SoFi, eToro, Binance.US.
- Maker fill rates and adverse selection on resting limit orders.
- DEX gas, slippage, MEV, resolver margin, SimpleSwap and ChangeNOW markups, ParaSwap/Velora anything, CoW Swap and Uniswap US availability.
- One book snapshot window only (about 70 seconds on a Friday night); spread varies over the day.

## 7. How to test this
1. For each "NOT CONFIRMED" jurisdiction venue, read the venue's own state list or sign-up screen (needs account steps; not done under this task's rules).
2. Repeat the three order-book pulls hourly across a week (Gemini, Bitstamp, Binance.US, plus Kraken and Coinbase from the existing spread log) for a spread-by-hour distribution.
3. For Cash App, Strike, River and Robinhood simple/recurring buys, compare the executed price to the mid at the time of a small real buy (requires account and purchase; out of scope here).
4. Re-read fee pages monthly; Bitstamp's schedule changed on Oct 21 and Dec 1, 2026, and Coinbase and Kraken changed in Sep 2026.

## 8. Risks and flags
- Aggregators (cryptobystate, brokerfineprint, cryptsy, dexsheet, bitcoin.com reviews, trade-reclaim) may be SEO or affiliate content; all their numbers are `[claim]`.
- Cash App's best prices are BTC-only and may be restricted by purchase limits (not read); Auto Buy is not a one-off market buy.
- Tiered fees: Strike's tiers are monthly; SoFi's tiers use monthly volume; Gemini and Bitstamp tiers use 30-day volume. A new account starts at the top tier.
- Cheap routes need maker/limit orders for the lowest rate; unfilled orders and manual re-entry are real costs (not measured).
- Binance.US figures are descriptive background only (decisions 14-16).
- Hype note: "zero fee" claims (Cash App, Strike, River) shift cost into spread or limit conditions; the spreads are not measured.

## 9. Firecrawl log (approved for this job, sparingly)
| # | Time (MST) | Call | Result | Credits |
|---|---|---|---|---|
| 1 | ~23:4x Dec 4 | `firecrawl_credit_usage` | remaining 385 of 1,000 plan credits (period 2026-11-26 to 2026-12-26) | 0 |
| 2 | ~23:48 Dec 4 | `firecrawl_scrape` https://www.bitstamp.net/en-us/fee-schedule/ | HTTP 404 (bad URL guess; plain fetch had hit a browser check) | 1 |
| 3 | ~23:49 Dec 4 | `firecrawl_scrape` https://www.bitstamp.net/fee-schedule/ | HTTP 200, fee schedule valid from Dec 1, 2026 (cached 2026-12-04 16:35 MST, i.e. 23:35 UTC) | 1 |
| 4 | ~23:53 Dec 4 | `firecrawl_credit_usage` | remaining 385 of 1,000 | 0 |

Total: 2 scrapes, **2 credits reported by the tool** (`creditsUsed` 1 each; one wasted on a 404). A `firecrawl_credit_usage` re-check at ~23:53 MST still showed 385 of 1,000 remaining (balance may lag; both responses were served from cache, `cacheState: hit`).

## 10. Source list (dates read: 2026-12-04 MST unless noted)
Official: gemini.com/areas-of-availability/jurisdiction-us; gemini.com/fees/gemini-fee-schedule (Feb 15, 2026); help.crypto.com jurisdiction article (Sep 15, 2025); Robinhood Crypto disclosures and fee PDF; cash.app/bitcoin/fees and cash.app/us/en/legal/bitcoin-disclosures; paypal.com/us/digital-wallet/paypal-consumer-fees (May 19, 2026); venmo.com/resources/our-fees; bitstamp.net/fee-schedule/ (valid Dec 1, 2026); uphold.com regulators and help pages; support.river.com (Dec 1, 2026); strike.me; swanbitcoin.com (Sep 9, 2026); okx.com licences page (Sep 15, 2026) and US fee framework (Aug 11, 2026); fidelity.com/crypto/help (availability, fees); help.public.com (Sep 1, 2026); support.sofi.com fee tiers; schwab.com/cryptocurrency/crypto-trading; webull.com/help/faq/11091; support.uniswap.org; help.1inch.com; help.matcha.xyz; changenow.io terms and Pro terms; doa.mt.gov/bfid; Robinhood Q3 2026 release (2026-10-27); Coinbase 10-Q (period ended 2026-09-30) and Q3 release (2026-10-29); Block Q3 shareholder letter (2026-11-03); Gemini Q3 release (2026-11-12); Payward Q3 release (2026-11-13).
Claims: cryptobystate.com, brokerfineprint, cryptsy.com (Dec 2, 2026), trade-reclaim (Oct 13, 2026), buybitcoinsmart (Aug 12, 2026), Yahoo Finance (Aug 31, 2026), bitcoin.com reviews (Nov 25 and 27, 2026), dexsheet.com (Dec 1, 2026), Cryptogeek (Oct 23, 2026), Coin Bureau (Jun 23, 2026), CoinChoose (Nov 7, 2026), CryptoRestrictions (Nov 10, 2026), Finder (Nov 2, 2026), The Block (May 13, 2026), cointelegraph, coindesk.
Measured by this Researcher: order-book snapshots 2026-12-04 23:46:49 to 23:47:58 MST (Gemini, Bitstamp, Binance.US); CoinGecko exchange list ~23:46 MST. NYU Stern figures come from the fees study.
