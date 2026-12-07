# Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive (Dec 5, 2026)

Written by the Crypto Researcher, Dec 5, 2026 (box time, MST). Research only: no accounts opened, no sign-ups, free sources only. Built on [`2026-12-exchange-head-to-head.md`](2026-12-exchange-head-to-head.md) (+ addendum and `-data/`), [`2026-12-exchange-catalog.md`](2026-12-exchange-catalog.md), and [`2026-12-fees-venues-subscriptions.md`](2026-12-fees-venues-subscriptions.md). The Owner asked (message t335u) for one comparison of every venue's transaction fees and subscriptions, lined up best to worst, and whether a monthly subscription costs less than paying per trade.

Everything below is wording about what the numbers show; none of it is a recommendation. Cost is fee + spread + subscription, as a share of the money bought.

## 1. Short answer

![Ranked bars at $500 a month](../findings/fees-venues-subscriptions/charts/b_ranked_bars_500_per_month.png)

**Bitcoin, one buy a month, market (instant) orders, measured or published costs only** (rows whose spread is NOT MEASURED are listed with "≥" in section 3 and are left out of this top five):

| Rank | $100 a month | $1,000 a month |
|---:|---|---|
| 1 | Cash App Auto Buy: 0.00% ($0.00) | Cash App Auto Buy: 0.00% ($0.00) |
| 2 | Binance.US Advanced taker: 0.067% ($0.07) | Binance.US Advanced taker: 0.067% ($0.67) |
| 3 | Strike recurring buy: 0.21% ($0.21) | Strike recurring buy: 0.21% ($2.10) |
| 4 | Bitstamp USA taker: 0.424% ($0.42) | Bitstamp USA taker: 0.424% ($4.24) |
| 5 | Schwab Crypto: 0.75% ($0.75) | Schwab Crypto: 0.75% ($7.50) |
| next | Kraken Pro taker 0.82% ($0.82) | Kraken Pro taker 0.82% ($8.21) |

Weekly buying (4 buys a month) gives the same ranking and the same percentages in the top five; weekly versus monthly only matters for plans with a flat fee per buy (PayPal-style ladders, Uphold's $0.99, Coinbase One Basic's flat pieces) and for Kraken Pro's volume tiers.

- **Lower-bound rows that could land above or below that list** (fee known, spread NOT MEASURED, so the true cost is at least the figure shown): Crypto.com app ≥0.00% (US fee percentage not published), River recurring ≥0.00%, OKX US taker ≥0.35%, Crypto.com Exchange taker ≥0.50%.
- **Cheapest option that handles more than one coin:** Binance.US Advanced taker, 0.067% for Bitcoin and 0.078% for Ethereum, both measured (Dec 5 order-book snapshot); a Solana cost was not measured. For Solana the lowest published figure is Schwab at 0.75%; OKX US (≥0.35%) and Crypto.com Exchange (≥0.50%) are lower bounds. Cash App, Strike, River and Swan are Bitcoin only.
- **Built-in recurring buys, cheapest first:** Cash App Auto Buy 0.00% (Bitcoin only), Strike 0.21% (Bitcoin only), Robinhood 0.96% (many coins), SoFi 2.00% at $500 a month, Kraken app 2.47%. Binance.US Advanced, Bitstamp, Schwab, Kraken Pro and Coinbase Advanced have no built-in recurring buy, so they mean placing each buy by hand.
- **Limit (maker) orders** cost less than instant orders when they fill: Binance.US 0%, OKX US 0.20%, Crypto.com Exchange 0.25%, Bitstamp 0.30%, Kraken Pro 0.40%. Fills are not guaranteed, so they are ranked separately (section 6).

### Do subscriptions pay off?

In every measured or published case, a subscription ended up more expensive than the cheapest no-subscription option at every budget scanned ($10 to $60,000 a month). Cash App Auto Buy (0%) and Binance.US Advanced (0.067%) cost less than any plan with a monthly charge. Against the *same* venue without the subscription, the break-even points are:

| Subscription | Price | Break-even versus the same venue without it (Bitcoin) |
|---|---|---|
| Kraken+ | $4.99/mo or $49.99/yr | about $499 a month of buys (monthly plan), about $417 (annual); at $10,000 a month it saves about $96 |
| Coinbase One Basic | $4.99/mo or $49.99/yr | about $335 a month of single monthly buys ($280 annual); about $45 a month when buying weekly; above $500 a month the saving stays near $2.46 a month because only the first $500 is fee-free |
| Coinbase One Preferred | $29.99/mo | about $2,015 a month versus Coinbase simple buy; about $2,180 versus Coinbase One Basic |
| Coinbase One Premium | $299.99/mo | about $20,130 a month versus simple buy; about $28,120 versus Preferred |
| Coinbase One Preferred with Advanced trading | $29.99/mo | about $16,000 a month versus Advanced taker alone (25% rebate on trading fees, $100 a month cap) |
| SoFi Plus | $10/mo | about $1,000–$1,025 a month if the 1% match stays in the account; no break-even if the matched money is withdrawn |
| eToro Club | $4.99/mo | about $9,980 a month (international fee page: 0.95% instead of 1.00%); US applicability unconfirmed |
| Robinhood Gold | $5/mo | none: no crypto fee change found on the pages read |
| Crypto.com Level Up Plus / Pro | $4.99 / $29.99 per month | cannot be computed: the US app fee without the subscription is not published, and the page says "other transaction fees and spread may still apply" |
| Gemini, Uphold, Webull, Public, Cash App, Strike, River, Swan, Binance.US | — | no subscription found (section 8) |

Kraken+ also does not cover Kraken Pro or API trades. Kraken Pro taker (0.82%) is below the Kraken app plus Kraken+ (2.47% at $500 a month) at every size.

## 2. Method

- **Cost per month** = subscription (per month) + sum over the buys of [fee + spread × buy size]. Fee tiers use the monthly budget as steady-state 30-day volume. One-time rows use a new account's lowest tier. Budgets: $50, $100, $250, $500, $1,000, $2,500, $5,000, $10,000, for (a) one buy a month and (b) weekly (4 equal buys). One-time buys: $25 to $10,000.
- **Spread sources:** order-book spreads (Binance.US, Kraken Pro, Coinbase Advanced, Gemini, Bitstamp) come from the Dec 5, 2026 12:07 AM MST snapshot in `2026-12-exchange-head-to-head-data/`. App spreads are the published figure where a venue publishes one (Robinhood 0.96% example, Cash App up to 0.75%, Strike 0.21% target, SoFi up to 0.10%, Uphold's all-in 2.05–2.20%, Webull's 1.00%), a third-party claim where marked C, or NOT MEASURED. No spread was invented: a NOT MEASURED spread counts as zero and the row is marked "≥".
- **Basis codes:** M measured, P published by the venue, C third-party claim, LB lower bound (spread or fee not measured/published; true cost is at least the figure).
- **Market (instant) and built-in recurring** orders are ranked together; **limit (maker)** orders are ranked in their own table, because a resting order might not fill.
- **Break-even** is the monthly budget at which the plan with the subscription costs the same as the comparison; found by scanning budgets $10 to $60,000 and cross-checked by hand (price ÷ fee saved per dollar).
- The model is reproducible: `2026-12-05-venue-cost-ranking-data/model.py` (all plans and rules), `analysis.py`, `charts.py`, `build_doc.py`, with the output grid in `cost_grid.csv` (2,706 rows) and `breakevens.json`.
- Bitcoin price used for dollar conversions: $44,858 (CoinGecko snapshot in the head-to-head file).

## 3. Bitcoin, one buy a month, ranked (market, instant and built-in recurring orders)

Percent of the money bought, all-in. Sorted by the $500 column. "—" in the Rank column means a lower-bound row (not ranked).

| Rank | Venue | Plan | Basis | $50 | $100 | $250 | $500 | $1,000 | $2,500 | $5,000 | $10,000 |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| — | Crypto.com | app buy (US fee NOT PUBLISHED; spread NOT MEASURED) | LB | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% |
| 1 | Cash App | Auto Buy (Auto Invest, 0% fee, spread-free) | P | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| — | River | recurring buy (0% after first week) | LB | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% |
| 2 | Binance.US | Advanced taker (0.02%) | M | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% |
| 3 | Strike | recurring buy (0% after first purchase; spread target 0.21%) | P | 0.21% | 0.21% | 0.21% | 0.21% | 0.21% | 0.21% | 0.21% | 0.21% |
| — | OKX US | spot taker (0.35%) | LB | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% |
| 4 | Bitstamp USA | spot taker (0.40%) | M | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% |
| — | Crypto.com | Exchange taker (0.50%, 0.40% from $10k/mo) | LB | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.40% |
| 5 | Schwab Crypto | buy (0.75%, zero spread published) | P | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% |
| 6 | Kraken | Pro taker (tiered by 30-day volume) | M | 0.82% | 0.82% | 0.82% | 0.82% | 0.82% | 0.62% | 0.62% | 0.40% |
| 7 | Coinbase | Advanced taker (Intro 0.90%, 0.75% from $10k/mo) | M | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.76% |
| — | Robinhood | app, exchange routing standard fee (0.95%, 0.75% from $10k/mo) | LB | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.75% |
| 8 | Robinhood | app, market-maker routing (spread only) | P | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% |
| — | Crypto.com | Level Up Plus ($4.99): zero trading fees to $20k/mo; spread NOT MEASURED **[subscription]** | LB | ≥9.98% | ≥4.99% | ≥2.00% | ≥1.00% | ≥0.50% | ≥0.20% | ≥0.10% | ≥0.05% |
| — | eToro (US) | crypto buy (1.00% per position) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Fidelity Crypto | buy (1.00% fee) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Gemini | Standard Instant / Recurring (~1% convenience fee claim, spread unpublished) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | River | one-time buy (1.00%) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Swan | buy (1.00%; first $250 of a new client free) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| 9 | Webull | crypto buy (1.00% spread, no fee) | P | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% |
| 10 | Strike | instant buy (0.89%, 0.79% from $5k/mo; spread target 0.21%) | P | 1.10% | 1.10% | 1.10% | 1.10% | 1.10% | 1.10% | 1.00% | 1.00% |
| — | Public | recurring investment plan (1.25%) | LB | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% |
| — | Public | manual order (flat ladder to $500, 1.25% above) | LB | ≥2.38% | ≥1.69% | ≥1.32% | ≥1.26% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% |
| 11 | Gemini | ActiveTrader taker (1.20%, 0.80% from $10k/mo) | M | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% | 0.89% |
| 12 | Coinbase | Coinbase One Basic annual ($49.99/yr) **[subscription]** | C | 8.83% | 4.67% | 2.17% | 1.33% | 1.66% | 1.86% | 1.92% | 1.96% |
| 13 | Coinbase | Coinbase One Basic ($4.99): zero fee up to $500/mo, spread stays **[subscription]** | C | 10.48% | 5.49% | 2.50% | 1.50% | 1.74% | 1.89% | 1.94% | 1.97% |
| — | PayPal | buy / recurring (fee ladder 2.20-1.50%) | LB | ≥2.20% | ≥2.00% | ≥2.00% | ≥1.80% | ≥1.80% | ≥1.80% | ≥1.50% | ≥1.50% |
| — | eToro | Club subscription $4.99 (Platinum): 0.95% instead of 1.00% (international fee page) **[subscription]** | LB | ≥10.93% | ≥5.94% | ≥2.95% | ≥1.95% | ≥1.45% | ≥1.15% | ≥1.05% | ≥1.00% |
| 14 | Robinhood | Robinhood Gold ($5): no crypto fee change found; market-maker routing **[subscription]** | P | 10.96% | 5.96% | 2.96% | 1.96% | 1.46% | 1.16% | 1.06% | 1.01% |
| 15 | Coinbase | simple buy / recurring (claimed fees + 0.50% claimed spread) | C | 4.48% | 3.49% | 1.99% | 1.99% | 1.99% | 1.99% | 1.99% | 1.99% |
| 16 | SoFi | buy / recurring (1.90 / 1.50 / 1.25 / 0.90% by monthly volume + spread up to 0.10%) | P | 2.00% | 2.00% | 2.00% | 2.00% | 1.60% | 1.60% | 1.35% | 1.00% |
| 17 | Uphold | buy (all-in 2.05% low end of 2.05-2.20%, plus $0.99 under $500) | P | 4.03% | 3.04% | 2.45% | 2.05% | 2.05% | 2.05% | 2.05% | 2.05% |
| 18 | Cash App | market buy (2.0/1.5/0.9/0% by order size + spread up to 0.75%) | P | 2.75% | 2.75% | 2.75% | 2.25% | 1.65% | 0.00% | 0.00% | 0.00% |
| 19 | Kraken | Kraken+ annual ($49.99/yr = $4.17/mo) **[subscription]** | C | 9.80% | 5.64% | 3.14% | 2.30% | 1.89% | 1.64% | 1.55% | 1.51% |
| 20 | Kraken | Kraken+ monthly ($4.99): app fee waived up to $10k/mo, spread stays **[subscription]** | C | 11.45% | 6.46% | 3.47% | 2.47% | 1.97% | 1.67% | 1.57% | 1.52% |
| 21 | Kraken | app Instant Buy / Recurring (1% + measured spread 1.47%) | C | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% |
| 22 | SoFi | SoFi Plus ($10): 1% crypto match in points on SoFi Bank-funded buys (before withdrawals) **[subscription]** | P | 21.00% | 11.00% | 5.00% | 3.00% | 1.60% | 1.00% | 0.55% | 0.10% |
| — | Crypto.com | Level Up Pro annual ($299.90/yr = $24.99/mo) **[subscription]** | LB | ≥49.98% | ≥24.99% | ≥10.00% | ≥5.00% | ≥2.50% | ≥1.00% | ≥0.50% | ≥0.25% |
| — | Crypto.com | Level Up Pro ($29.99): zero trading fees to $50k/mo; spread NOT MEASURED **[subscription]** | LB | ≥59.98% | ≥29.99% | ≥12.00% | ≥6.00% | ≥3.00% | ≥1.20% | ≥0.60% | ≥0.30% |
| 23 | Coinbase | Coinbase One Preferred ($29.99): zero fee up to $10,000/mo **[subscription]** | C | 60.48% | 30.49% | 12.50% | 6.50% | 3.50% | 1.70% | 1.10% | 0.80% |
| 24 | Coinbase | Coinbase One Preferred ($29.99) + Advanced taker (25% rebate, max $100/mo) **[subscription]** | M | 60.67% | 30.68% | 12.68% | 6.68% | 3.68% | 1.88% | 1.29% | 0.87% |
| 25 | Coinbase | Coinbase One Premium ($299.99): zero fee, unlimited **[subscription]** | C | 600.48% | 300.49% | 120.50% | 60.50% | 30.50% | 12.50% | 6.50% | 3.50% |

Dollar cost per month for the main options (Bitcoin, one buy a month):

| Plan | Basis | $50 | $100 | $250 | $500 | $1,000 | $2,500 | $5,000 | $10,000 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cash App: Auto Buy (Auto Invest, 0% fee, spread-free) | P | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| Binance.US: Advanced taker (0.02%) | M | $0.03 | $0.07 | $0.17 | $0.33 | $0.67 | $1.68 | $3.35 | $6.70 |
| Strike: recurring buy (0% after first purchase; spread target 0.21%) | P | $0.10 | $0.21 | $0.53 | $1.05 | $2.10 | $5.25 | $10.50 | $21.00 |
| Bitstamp USA: spot taker (0.40%) | M | $0.21 | $0.42 | $1.06 | $2.12 | $4.24 | $10.60 | $21.20 | $42.40 |
| Schwab Crypto: buy (0.75%, zero spread published) | P | $0.38 | $0.75 | $1.88 | $3.75 | $7.50 | $18.75 | $37.50 | $75.00 |
| Kraken: Pro taker (tiered by 30-day volume) | M | $0.41 | $0.82 | $2.05 | $4.10 | $8.21 | $15.52 | $31.04 | $40.07 |
| Coinbase: Advanced taker (Intro 0.90%, 0.75% from $10k/mo) | M | $0.46 | $0.91 | $2.28 | $4.55 | $9.10 | $22.75 | $45.51 | $76.02 |
| Robinhood: app, market-maker routing (spread only) | P | $0.48 | $0.96 | $2.40 | $4.80 | $9.60 | $24.00 | $48.00 | $96.00 |
| Webull: crypto buy (1.00% spread, no fee) | P | $0.50 | $1.00 | $2.50 | $5.00 | $10.00 | $25.00 | $50.00 | $100.00 |
| Gemini: ActiveTrader taker (1.20%, 0.80% from $10k/mo) | M | $0.65 | $1.29 | $3.23 | $6.47 | $12.94 | $32.35 | $64.70 | $89.40 |
| SoFi: buy / recurring (1.90 / 1.50 / 1.25 / 0.90% by monthly volume + spread up to 0.10%) | P | $1.00 | $2.00 | $5.00 | $10.00 | $16.00 | $40.00 | $67.50 | $100.00 |
| Coinbase: simple buy / recurring (claimed fees + 0.50% claimed spread) | C | $2.24 | $3.49 | $4.97 | $9.95 | $19.90 | $49.75 | $99.50 | $199.00 |
| Uphold: buy (all-in 2.05% low end of 2.05-2.20%, plus $0.99 under $500) | P | $2.01 | $3.04 | $6.12 | $10.25 | $20.50 | $51.25 | $102.50 | $205.00 |
| Kraken: app Instant Buy / Recurring (1% + measured spread 1.47%) | C | $1.23 | $2.47 | $6.17 | $12.35 | $24.70 | $61.75 | $123.50 | $247.00 |
| Kraken: Kraken+ monthly ($4.99): app fee waived up to $10k/mo, spread stays | C | $5.73 | $6.46 | $8.66 | $12.34 | $19.69 | $41.74 | $78.49 | $151.99 |
| Kraken: Kraken+ annual ($49.99/yr = $4.17/mo) | C | $4.90 | $5.64 | $7.84 | $11.52 | $18.87 | $40.92 | $77.67 | $151.17 |
| Coinbase: Coinbase One Basic ($4.99): zero fee up to $500/mo, spread stays | C | $5.24 | $5.49 | $6.24 | $7.49 | $17.44 | $47.29 | $97.04 | $196.54 |
| Coinbase: Coinbase One Preferred ($29.99): zero fee up to $10,000/mo | C | $30.24 | $30.49 | $31.24 | $32.49 | $34.99 | $42.49 | $54.99 | $79.99 |
| SoFi: SoFi Plus ($10): 1% crypto match in points on SoFi Bank-funded buys (before withdrawals) | P | $10.50 | $11.00 | $12.50 | $15.00 | $16.00 | $25.00 | $27.50 | $10.00 |
| Robinhood: Robinhood Gold ($5): no crypto fee change found; market-maker routing | P | $5.48 | $5.96 | $7.40 | $9.80 | $14.60 | $29.00 | $53.00 | $101.00 |

![Monthly dollar cost by budget](../findings/fees-venues-subscriptions/charts/a_monthly_cost_by_budget.png)

## 4. Bitcoin, weekly buys (4 a month)

| Rank | Venue | Plan | Basis | $50 | $100 | $250 | $500 | $1,000 | $2,500 | $5,000 | $10,000 |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| — | Crypto.com | app buy (US fee NOT PUBLISHED; spread NOT MEASURED) | LB | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% |
| 1 | Cash App | Auto Buy (Auto Invest, 0% fee, spread-free) | P | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| — | River | recurring buy (0% after first week) | LB | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% |
| 2 | Binance.US | Advanced taker (0.02%) | M | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% |
| 3 | Strike | recurring buy (0% after first purchase; spread target 0.21%) | P | 0.21% | 0.21% | 0.21% | 0.21% | 0.21% | 0.21% | 0.21% | 0.21% |
| — | OKX US | spot taker (0.35%) | LB | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% |
| 4 | Bitstamp USA | spot taker (0.40%) | M | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% |
| — | Crypto.com | Exchange taker (0.50%, 0.40% from $10k/mo) | LB | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.40% |
| 5 | Schwab Crypto | buy (0.75%, zero spread published) | P | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% |
| 6 | Kraken | Pro taker (tiered by 30-day volume) | M | 0.82% | 0.82% | 0.82% | 0.82% | 0.82% | 0.62% | 0.62% | 0.40% |
| 7 | Coinbase | Advanced taker (Intro 0.90%, 0.75% from $10k/mo) | M | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.76% |
| — | Robinhood | app, exchange routing standard fee (0.95%, 0.75% from $10k/mo) | LB | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.75% |
| 8 | Robinhood | app, market-maker routing (spread only) | P | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% |
| — | Crypto.com | Level Up Plus ($4.99): zero trading fees to $20k/mo; spread NOT MEASURED **[subscription]** | LB | ≥9.98% | ≥4.99% | ≥2.00% | ≥1.00% | ≥0.50% | ≥0.20% | ≥0.10% | ≥0.05% |
| — | eToro (US) | crypto buy (1.00% per position) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Fidelity Crypto | buy (1.00% fee) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Gemini | Standard Instant / Recurring (~1% convenience fee claim, spread unpublished) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | River | one-time buy (1.00%) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Swan | buy (1.00%; first $250 of a new client free) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| 9 | Webull | crypto buy (1.00% spread, no fee) | P | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% |
| 10 | Strike | instant buy (0.89%, 0.79% from $5k/mo; spread target 0.21%) | P | 1.10% | 1.10% | 1.10% | 1.10% | 1.10% | 1.10% | 1.00% | 1.00% |
| — | Public | recurring investment plan (1.25%) | LB | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% |
| 11 | Gemini | ActiveTrader taker (1.20%, 0.80% from $10k/mo) | M | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% | 0.89% |
| 12 | Coinbase | Coinbase One Basic annual ($49.99/yr) **[subscription]** | C | 8.83% | 4.67% | 2.17% | 1.33% | 1.66% | 1.86% | 1.92% | 1.96% |
| 13 | Coinbase | Coinbase One Basic ($4.99): zero fee up to $500/mo, spread stays **[subscription]** | C | 10.48% | 5.49% | 2.50% | 1.50% | 1.74% | 1.89% | 1.94% | 1.97% |
| — | eToro | Club subscription $4.99 (Platinum): 0.95% instead of 1.00% (international fee page) **[subscription]** | LB | ≥10.93% | ≥5.94% | ≥2.95% | ≥1.95% | ≥1.45% | ≥1.15% | ≥1.05% | ≥1.00% |
| 14 | Robinhood | Robinhood Gold ($5): no crypto fee change found; market-maker routing **[subscription]** | P | 10.96% | 5.96% | 2.96% | 1.96% | 1.46% | 1.16% | 1.06% | 1.01% |
| — | PayPal | buy / recurring (fee ladder 2.20-1.50%) | LB | ≥2.20% | ≥2.20% | ≥2.20% | ≥2.00% | ≥2.00% | ≥1.80% | ≥1.80% | ≥1.80% |
| 15 | SoFi | buy / recurring (1.90 / 1.50 / 1.25 / 0.90% by monthly volume + spread up to 0.10%) | P | 2.00% | 2.00% | 2.00% | 2.00% | 1.60% | 1.60% | 1.35% | 1.00% |
| 16 | Kraken | Kraken+ annual ($49.99/yr = $4.17/mo) **[subscription]** | C | 9.80% | 5.64% | 3.14% | 2.30% | 1.89% | 1.64% | 1.55% | 1.51% |
| 17 | Kraken | Kraken+ monthly ($4.99): app fee waived up to $10k/mo, spread stays **[subscription]** | C | 11.45% | 6.46% | 3.47% | 2.47% | 1.97% | 1.67% | 1.57% | 1.52% |
| 18 | Kraken | app Instant Buy / Recurring (1% + measured spread 1.47%) | C | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% |
| — | Public | manual order (flat ladder to $500, 1.25% above) | LB | ≥5.52% | ≥2.76% | ≥2.70% | ≥2.63% | ≥1.32% | ≥1.25% | ≥1.25% | ≥1.25% |
| 19 | Cash App | market buy (2.0/1.5/0.9/0% by order size + spread up to 0.75%) | P | 2.75% | 2.75% | 2.75% | 2.75% | 2.75% | 2.25% | 1.65% | 0.00% |
| 20 | Uphold | buy (all-in 2.05% low end of 2.05-2.20%, plus $0.99 under $500) | P | 9.97% | 6.01% | 3.63% | 2.84% | 2.45% | 2.05% | 2.05% | 2.05% |
| 21 | Coinbase | simple buy / recurring (claimed fees + 0.50% claimed spread) | C | 12.42% | 6.46% | 5.28% | 2.89% | 1.99% | 1.99% | 1.99% | 1.99% |
| 22 | SoFi | SoFi Plus ($10): 1% crypto match in points on SoFi Bank-funded buys (before withdrawals) **[subscription]** | P | 21.00% | 11.00% | 5.00% | 3.00% | 1.60% | 1.00% | 0.55% | 0.10% |
| — | Crypto.com | Level Up Pro annual ($299.90/yr = $24.99/mo) **[subscription]** | LB | ≥49.98% | ≥24.99% | ≥10.00% | ≥5.00% | ≥2.50% | ≥1.00% | ≥0.50% | ≥0.25% |
| — | Crypto.com | Level Up Pro ($29.99): zero trading fees to $50k/mo; spread NOT MEASURED **[subscription]** | LB | ≥59.98% | ≥29.99% | ≥12.00% | ≥6.00% | ≥3.00% | ≥1.20% | ≥0.60% | ≥0.30% |
| 23 | Coinbase | Coinbase One Preferred ($29.99): zero fee up to $10,000/mo **[subscription]** | C | 60.48% | 30.49% | 12.50% | 6.50% | 3.50% | 1.70% | 1.10% | 0.80% |
| 24 | Coinbase | Coinbase One Preferred ($29.99) + Advanced taker (25% rebate, max $100/mo) **[subscription]** | M | 60.67% | 30.68% | 12.68% | 6.68% | 3.68% | 1.88% | 1.29% | 0.87% |
| 25 | Coinbase | Coinbase One Premium ($299.99): zero fee, unlimited **[subscription]** | C | 600.48% | 300.49% | 120.50% | 60.50% | 30.50% | 12.50% | 6.50% | 3.50% |

Dollar cost per month, weekly buys:

| Plan | Basis | $50 | $100 | $250 | $500 | $1,000 | $2,500 | $5,000 | $10,000 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Cash App: Auto Buy (Auto Invest, 0% fee, spread-free) | P | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| Binance.US: Advanced taker (0.02%) | M | $0.03 | $0.07 | $0.17 | $0.33 | $0.67 | $1.68 | $3.35 | $6.70 |
| Strike: recurring buy (0% after first purchase; spread target 0.21%) | P | $0.10 | $0.21 | $0.53 | $1.05 | $2.10 | $5.25 | $10.50 | $21.00 |
| Bitstamp USA: spot taker (0.40%) | M | $0.21 | $0.42 | $1.06 | $2.12 | $4.24 | $10.60 | $21.20 | $42.40 |
| Schwab Crypto: buy (0.75%, zero spread published) | P | $0.38 | $0.75 | $1.88 | $3.75 | $7.50 | $18.75 | $37.50 | $75.00 |
| Kraken: Pro taker (tiered by 30-day volume) | M | $0.41 | $0.82 | $2.05 | $4.10 | $8.21 | $15.52 | $31.04 | $40.07 |
| Coinbase: Advanced taker (Intro 0.90%, 0.75% from $10k/mo) | M | $0.46 | $0.91 | $2.28 | $4.55 | $9.10 | $22.75 | $45.51 | $76.02 |
| Robinhood: app, market-maker routing (spread only) | P | $0.48 | $0.96 | $2.40 | $4.80 | $9.60 | $24.00 | $48.00 | $96.00 |
| Webull: crypto buy (1.00% spread, no fee) | P | $0.50 | $1.00 | $2.50 | $5.00 | $10.00 | $25.00 | $50.00 | $100.00 |
| Gemini: ActiveTrader taker (1.20%, 0.80% from $10k/mo) | M | $0.65 | $1.29 | $3.23 | $6.47 | $12.94 | $32.35 | $64.70 | $89.40 |
| SoFi: buy / recurring (1.90 / 1.50 / 1.25 / 0.90% by monthly volume + spread up to 0.10%) | P | $1.00 | $2.00 | $5.00 | $10.00 | $16.00 | $40.00 | $67.50 | $100.00 |
| Coinbase: simple buy / recurring (claimed fees + 0.50% claimed spread) | C | $6.21 | $6.46 | $13.21 | $14.46 | $19.90 | $49.75 | $99.50 | $199.00 |
| Uphold: buy (all-in 2.05% low end of 2.05-2.20%, plus $0.99 under $500) | P | $4.98 | $6.01 | $9.09 | $14.21 | $24.46 | $51.25 | $102.50 | $205.00 |
| Kraken: app Instant Buy / Recurring (1% + measured spread 1.47%) | C | $1.23 | $2.47 | $6.17 | $12.35 | $24.70 | $61.75 | $123.50 | $247.00 |
| Kraken: Kraken+ monthly ($4.99): app fee waived up to $10k/mo, spread stays | C | $5.73 | $6.46 | $8.66 | $12.34 | $19.69 | $41.74 | $78.49 | $151.99 |
| Kraken: Kraken+ annual ($49.99/yr = $4.17/mo) | C | $4.90 | $5.64 | $7.84 | $11.52 | $18.87 | $40.92 | $77.67 | $151.17 |
| Coinbase: Coinbase One Basic ($4.99): zero fee up to $500/mo, spread stays | C | $5.24 | $5.49 | $6.24 | $7.49 | $17.44 | $47.29 | $97.04 | $196.54 |
| Coinbase: Coinbase One Preferred ($29.99): zero fee up to $10,000/mo | C | $30.24 | $30.49 | $31.24 | $32.49 | $34.99 | $42.49 | $54.99 | $79.99 |
| SoFi: SoFi Plus ($10): 1% crypto match in points on SoFi Bank-funded buys (before withdrawals) | P | $10.50 | $11.00 | $12.50 | $15.00 | $16.00 | $25.00 | $27.50 | $10.00 |
| Robinhood: Robinhood Gold ($5): no crypto fee change found; market-maker routing | P | $5.48 | $5.96 | $7.40 | $9.80 | $14.60 | $29.00 | $53.00 | $101.00 |

## 5. One-time Bitcoin buys, $25 to $10,000 (new account, lowest tier, no subscription)

Sorted by the $100 column:

| Rank | Venue | Plan | Basis | $25 | $50 | $100 | $250 | $500 | $1,000 | $2,500 | $5,000 | $10,000 |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| — | Crypto.com | app buy (US fee NOT PUBLISHED; spread NOT MEASURED) | LB | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% |
| 1 | Binance.US | Advanced taker (0.02%) | M | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% | 0.07% |
| — | OKX US | spot taker (0.35%) | LB | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% |
| 2 | Bitstamp USA | spot taker (0.40%) | M | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% | 0.42% |
| — | Crypto.com | Exchange taker (0.50%, 0.40% from $10k/mo) | LB | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% |
| 3 | Schwab Crypto | buy (0.75%, zero spread published) | P | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% |
| 4 | Kraken | Pro taker (tiered by 30-day volume) | M | 0.82% | 0.82% | 0.82% | 0.82% | 0.82% | 0.82% | 0.82% | 0.82% | 0.82% |
| 5 | Coinbase | Advanced taker (Intro 0.90%, 0.75% from $10k/mo) | M | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% |
| — | Robinhood | app, exchange routing standard fee (0.95%, 0.75% from $10k/mo) | LB | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% |
| 6 | Robinhood | app, market-maker routing (spread only) | P | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% |
| — | eToro (US) | crypto buy (1.00% per position) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Fidelity Crypto | buy (1.00% fee) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Gemini | Standard Instant / Recurring (~1% convenience fee claim, spread unpublished) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | River | one-time buy (1.00%) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Swan | buy (1.00%; first $250 of a new client free) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| 7 | Webull | crypto buy (1.00% spread, no fee) | P | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% |
| 8 | Strike | instant buy (0.89%, 0.79% from $5k/mo; spread target 0.21%) | P | 1.10% | 1.10% | 1.10% | 1.10% | 1.10% | 1.10% | 1.10% | 1.00% | 1.00% |
| 9 | Gemini | ActiveTrader taker (1.20%, 0.80% from $10k/mo) | M | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% | 1.29% |
| — | Public | manual order (flat ladder to $500, 1.25% above) | LB | ≥2.76% | ≥2.38% | ≥1.69% | ≥1.32% | ≥1.26% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% |
| — | PayPal | buy / recurring (fee ladder 2.20-1.50%) | LB | ≥2.20% | ≥2.20% | ≥2.00% | ≥2.00% | ≥1.80% | ≥1.80% | ≥1.80% | ≥1.50% | ≥1.50% |
| 10 | SoFi | buy / recurring (1.90 / 1.50 / 1.25 / 0.90% by monthly volume + spread up to 0.10%) | P | 2.00% | 2.00% | 2.00% | 2.00% | 2.00% | 2.00% | 2.00% | 2.00% | 2.00% |
| — | Venmo | buy (fee ladder 2.20-1.50%) | LB | ≥2.20% | ≥2.20% | ≥2.00% | ≥2.00% | ≥1.80% | ≥1.80% | ≥1.80% | ≥1.50% | ≥1.50% |
| 11 | Kraken | app Instant Buy / Recurring (1% + measured spread 1.47%) | C | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% |
| 12 | Cash App | market buy (2.0/1.5/0.9/0% by order size + spread up to 0.75%) | P | 2.75% | 2.75% | 2.75% | 2.75% | 2.25% | 1.65% | 0.00% | 0.00% | 0.00% |
| 13 | Uphold | buy (all-in 2.05% low end of 2.05-2.20%, plus $0.99 under $500) | P | 6.01% | 4.03% | 3.04% | 2.45% | 2.05% | 2.05% | 2.05% | 2.05% | 2.05% |
| 14 | Coinbase | simple buy / recurring (claimed fees + 0.50% claimed spread) | C | 6.46% | 4.48% | 3.49% | 1.99% | 1.99% | 1.99% | 1.99% | 1.99% | 1.99% |
| — | Crypto.com | Level Up Plus ($4.99): zero trading fees to $20k/mo; spread NOT MEASURED **[subscription]** | LB | ≥19.96% | ≥9.98% | ≥4.99% | ≥2.00% | ≥1.00% | ≥0.50% | ≥0.20% | ≥0.10% | ≥0.05% |
| 15 | Coinbase | Coinbase One Basic ($4.99): zero fee up to $500/mo, spread stays **[subscription]** | C | 20.46% | 10.48% | 5.49% | 2.50% | 1.50% | 1.74% | 1.89% | 1.94% | 1.97% |
| — | eToro | Club subscription $4.99 (Platinum): 0.95% instead of 1.00% (international fee page) **[subscription]** | LB | ≥20.91% | ≥10.93% | ≥5.94% | ≥2.95% | ≥1.95% | ≥1.45% | ≥1.15% | ≥1.05% | ≥1.00% |
| 16 | Robinhood | Robinhood Gold ($5): no crypto fee change found; market-maker routing **[subscription]** | P | 20.96% | 10.96% | 5.96% | 2.96% | 1.96% | 1.46% | 1.16% | 1.06% | 1.01% |
| 17 | Kraken | Kraken+ monthly ($4.99): app fee waived up to $10k/mo, spread stays **[subscription]** | C | 21.43% | 11.45% | 6.46% | 3.47% | 2.47% | 1.97% | 1.67% | 1.57% | 1.52% |
| 18 | SoFi | SoFi Plus ($10): 1% crypto match in points on SoFi Bank-funded buys (before withdrawals) **[subscription]** | P | 41.00% | 21.00% | 11.00% | 5.00% | 3.00% | 2.00% | 1.40% | 1.20% | 1.10% |
| — | Crypto.com | Level Up Pro ($29.99): zero trading fees to $50k/mo; spread NOT MEASURED **[subscription]** | LB | ≥119.96% | ≥59.98% | ≥29.99% | ≥12.00% | ≥6.00% | ≥3.00% | ≥1.20% | ≥0.60% | ≥0.30% |
| 19 | Coinbase | Coinbase One Preferred ($29.99): zero fee up to $10,000/mo **[subscription]** | C | 120.46% | 60.48% | 30.49% | 12.50% | 6.50% | 3.50% | 1.70% | 1.10% | 0.80% |
| 20 | Coinbase | Coinbase One Preferred ($29.99) + Advanced taker (25% rebate, max $100/mo) **[subscription]** | M | 120.65% | 60.67% | 30.68% | 12.68% | 6.68% | 3.68% | 1.88% | 1.29% | 0.99% |
| 21 | Coinbase | Coinbase One Premium ($299.99): zero fee, unlimited **[subscription]** | C | 1200.46% | 600.48% | 300.49% | 120.50% | 60.50% | 30.50% | 12.50% | 6.50% | 3.50% |

At the larger sizes (sorted by the $10,000 column):

| Rank | Venue | Plan | Basis | $2,500 | $5,000 | $10,000 |
|---:|---|---|---|---:|---:|---:|
| — | Crypto.com | app buy (US fee NOT PUBLISHED; spread NOT MEASURED) | LB | ≥0.00% | ≥0.00% | ≥0.00% |
| 1 | Cash App | market buy (2.0/1.5/0.9/0% by order size + spread up to 0.75%) | P | 0.00% | 0.00% | 0.00% |
| — | Crypto.com | Level Up Plus ($4.99): zero trading fees to $20k/mo; spread NOT MEASURED **[subscription]** | LB | ≥0.20% | ≥0.10% | ≥0.05% |
| 2 | Binance.US | Advanced taker (0.02%) | M | 0.07% | 0.07% | 0.07% |
| — | Crypto.com | Level Up Pro ($29.99): zero trading fees to $50k/mo; spread NOT MEASURED **[subscription]** | LB | ≥1.20% | ≥0.60% | ≥0.30% |
| — | OKX US | spot taker (0.35%) | LB | ≥0.35% | ≥0.35% | ≥0.35% |
| 3 | Bitstamp USA | spot taker (0.40%) | M | 0.42% | 0.42% | 0.42% |
| — | Crypto.com | Exchange taker (0.50%, 0.40% from $10k/mo) | LB | ≥0.50% | ≥0.50% | ≥0.50% |
| 4 | Schwab Crypto | buy (0.75%, zero spread published) | P | 0.75% | 0.75% | 0.75% |
| 5 | Coinbase | Coinbase One Preferred ($29.99): zero fee up to $10,000/mo **[subscription]** | C | 1.70% | 1.10% | 0.80% |

Cash App publishes 0% fee and 0% spread on market buys of $2,000 or more, which puts it at the top for $2,500–$10,000 one-time buys; its smaller market buys (2.0% under $500, 1.5% to $1,000, 0.9% to $2,000, plus a spread up to 0.75%) rank in the middle of the table above.

## 6. Limit (maker) orders, Bitcoin, one buy a month

Resting orders; whether and when they fill isn't guaranteed, and no spread is crossed. Basis P (published fee).

| Rank | Venue | Plan | Basis | $50 | $100 | $250 | $500 | $1,000 | $2,500 | $5,000 | $10,000 |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Binance.US | Advanced maker (0%, limit order) | P | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| 2 | OKX US | spot maker (0.20%; limit order) | P | 0.20% | 0.20% | 0.20% | 0.20% | 0.20% | 0.20% | 0.20% | 0.20% |
| 3 | Crypto.com | Exchange maker (0.25%, 0.20% from $10k/mo; limit order) | P | 0.25% | 0.25% | 0.25% | 0.25% | 0.25% | 0.25% | 0.25% | 0.20% |
| 4 | Bitstamp USA | spot maker (0.30%; limit order) | P | 0.30% | 0.30% | 0.30% | 0.30% | 0.30% | 0.30% | 0.30% | 0.30% |
| 5 | Kraken | Pro maker (limit order) | P | 0.40% | 0.40% | 0.40% | 0.40% | 0.40% | 0.30% | 0.30% | 0.22% |
| 6 | Coinbase | Advanced maker (limit order) | P | 0.50% | 0.50% | 0.50% | 0.50% | 0.50% | 0.50% | 0.50% | 0.35% |
| 7 | Robinhood | app, exchange routing reduced fee (0.50%, 0.35% from $10k/mo; limit order) | P | 0.50% | 0.50% | 0.50% | 0.50% | 0.50% | 0.50% | 0.50% | 0.35% |
| 8 | Gemini | ActiveTrader maker (0.60%, 0.40% from $10k/mo; limit order) | P | 0.60% | 0.60% | 0.60% | 0.60% | 0.60% | 0.60% | 0.60% | 0.40% |

## 7. Ethereum and Solana

**Ethereum, one buy a month:**

| Rank | Venue | Plan | Basis | $50 | $100 | $250 | $500 | $1,000 | $2,500 | $5,000 | $10,000 |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| — | Crypto.com | app buy (US fee NOT PUBLISHED; spread NOT MEASURED) | LB | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% |
| 1 | Binance.US | Advanced taker (0.02%) | M | 0.08% | 0.08% | 0.08% | 0.08% | 0.08% | 0.08% | 0.08% | 0.08% |
| — | OKX US | spot taker (0.35%) | LB | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% |
| 2 | Bitstamp USA | spot taker (0.40%) | M | 0.41% | 0.41% | 0.41% | 0.41% | 0.41% | 0.41% | 0.41% | 0.41% |
| — | Crypto.com | Exchange taker (0.50%, 0.40% from $10k/mo) | LB | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.40% |
| 3 | Schwab Crypto | buy (0.75%, zero spread published) | P | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% |
| 4 | Kraken | Pro taker (tiered by 30-day volume) | M | 0.82% | 0.82% | 0.82% | 0.82% | 0.82% | 0.62% | 0.62% | 0.40% |
| 5 | Coinbase | Advanced taker (Intro 0.90%, 0.75% from $10k/mo) | M | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.91% | 0.76% |
| — | Robinhood | app, exchange routing standard fee (0.95%, 0.75% from $10k/mo) | LB | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.75% |
| 6 | Robinhood | app, market-maker routing (spread only) | P | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% |
| — | Crypto.com | Level Up Plus ($4.99): zero trading fees to $20k/mo; spread NOT MEASURED **[subscription]** | LB | ≥9.98% | ≥4.99% | ≥2.00% | ≥1.00% | ≥0.50% | ≥0.20% | ≥0.10% | ≥0.05% |
| — | eToro (US) | crypto buy (1.00% per position) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Fidelity Crypto | buy (1.00% fee) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Gemini | Standard Instant / Recurring (~1% convenience fee claim, spread unpublished) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| 7 | Webull | crypto buy (1.00% spread, no fee) | P | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% |
| 8 | Gemini | ActiveTrader taker (1.20%, 0.80% from $10k/mo) | M | 1.24% | 1.24% | 1.24% | 1.24% | 1.24% | 1.24% | 1.24% | 0.84% |
| — | Public | recurring investment plan (1.25%) | LB | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% |
| — | Public | manual order (flat ladder to $500, 1.25% above) | LB | ≥2.38% | ≥1.69% | ≥1.32% | ≥1.26% | ≥1.25% | ≥1.25% | ≥1.25% | ≥1.25% |
| 9 | Coinbase | Coinbase One Basic annual ($49.99/yr) **[subscription]** | C | 8.83% | 4.67% | 2.17% | 1.33% | 1.66% | 1.86% | 1.92% | 1.96% |
| 10 | Coinbase | Coinbase One Basic ($4.99): zero fee up to $500/mo, spread stays **[subscription]** | C | 10.48% | 5.49% | 2.50% | 1.50% | 1.74% | 1.89% | 1.94% | 1.97% |
| — | PayPal | buy / recurring (fee ladder 2.20-1.50%) | LB | ≥2.20% | ≥2.00% | ≥2.00% | ≥1.80% | ≥1.80% | ≥1.80% | ≥1.50% | ≥1.50% |
| — | eToro | Club subscription $4.99 (Platinum): 0.95% instead of 1.00% (international fee page) **[subscription]** | LB | ≥10.93% | ≥5.94% | ≥2.95% | ≥1.95% | ≥1.45% | ≥1.15% | ≥1.05% | ≥1.00% |
| 11 | Robinhood | Robinhood Gold ($5): no crypto fee change found; market-maker routing **[subscription]** | P | 10.96% | 5.96% | 2.96% | 1.96% | 1.46% | 1.16% | 1.06% | 1.01% |
| 12 | Coinbase | simple buy / recurring (claimed fees + 0.50% claimed spread) | C | 4.48% | 3.49% | 1.99% | 1.99% | 1.99% | 1.99% | 1.99% | 1.99% |
| 13 | SoFi | buy / recurring (1.90 / 1.50 / 1.25 / 0.90% by monthly volume + spread up to 0.10%) | P | 2.00% | 2.00% | 2.00% | 2.00% | 1.60% | 1.60% | 1.35% | 1.00% |
| 14 | Uphold | buy (all-in 2.05% low end of 2.05-2.20%, plus $0.99 under $500) | P | 4.03% | 3.04% | 2.45% | 2.05% | 2.05% | 2.05% | 2.05% | 2.05% |
| 15 | Kraken | Kraken+ annual ($49.99/yr = $4.17/mo) **[subscription]** | C | 9.80% | 5.64% | 3.14% | 2.30% | 1.89% | 1.64% | 1.55% | 1.51% |
| 16 | Kraken | Kraken+ monthly ($4.99): app fee waived up to $10k/mo, spread stays **[subscription]** | C | 11.45% | 6.46% | 3.47% | 2.47% | 1.97% | 1.67% | 1.57% | 1.52% |
| 17 | Kraken | app Instant Buy / Recurring (1% + measured spread 1.47%) | C | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% |
| 18 | SoFi | SoFi Plus ($10): 1% crypto match in points on SoFi Bank-funded buys (before withdrawals) **[subscription]** | P | 21.00% | 11.00% | 5.00% | 3.00% | 1.60% | 1.00% | 0.55% | 0.10% |
| — | Crypto.com | Level Up Pro annual ($299.90/yr = $24.99/mo) **[subscription]** | LB | ≥49.98% | ≥24.99% | ≥10.00% | ≥5.00% | ≥2.50% | ≥1.00% | ≥0.50% | ≥0.25% |
| — | Crypto.com | Level Up Pro ($29.99): zero trading fees to $50k/mo; spread NOT MEASURED **[subscription]** | LB | ≥59.98% | ≥29.99% | ≥12.00% | ≥6.00% | ≥3.00% | ≥1.20% | ≥0.60% | ≥0.30% |
| 19 | Coinbase | Coinbase One Preferred ($29.99): zero fee up to $10,000/mo **[subscription]** | C | 60.48% | 30.49% | 12.50% | 6.50% | 3.50% | 1.70% | 1.10% | 0.80% |
| 20 | Coinbase | Coinbase One Preferred ($29.99) + Advanced taker (25% rebate, max $100/mo) **[subscription]** | M | 60.67% | 30.68% | 12.68% | 6.68% | 3.69% | 1.89% | 1.29% | 0.87% |
| 21 | Coinbase | Coinbase One Premium ($299.99): zero fee, unlimited **[subscription]** | C | 600.48% | 300.49% | 120.50% | 60.50% | 30.50% | 12.50% | 6.50% | 3.50% |

**Solana, one buy a month** (no Solana order-book spread was measured, so order-book venues show "≥"):

| Rank | Venue | Plan | Basis | $50 | $100 | $250 | $500 | $1,000 | $2,500 | $5,000 | $10,000 |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| — | Crypto.com | app buy (US fee NOT PUBLISHED; spread NOT MEASURED) | LB | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% | ≥0.00% |
| — | OKX US | spot taker (0.35%) | LB | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% | ≥0.35% |
| — | Crypto.com | Exchange taker (0.50%, 0.40% from $10k/mo) | LB | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.50% | ≥0.40% |
| 1 | Schwab Crypto | buy (0.75%, zero spread published) | P | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% | 0.75% |
| — | Kraken | Pro taker (tiered by 30-day volume) | LB | ≥0.80% | ≥0.80% | ≥0.80% | ≥0.80% | ≥0.80% | ≥0.60% | ≥0.60% | ≥0.38% |
| — | Coinbase | Advanced taker (Intro 0.90%, 0.75% from $10k/mo) | LB | ≥0.90% | ≥0.90% | ≥0.90% | ≥0.90% | ≥0.90% | ≥0.90% | ≥0.90% | ≥0.75% |
| — | Robinhood | app, exchange routing standard fee (0.95%, 0.75% from $10k/mo) | LB | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.95% | ≥0.75% |
| 2 | Robinhood | app, market-maker routing (spread only) | P | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% | 0.96% |
| — | Crypto.com | Level Up Plus ($4.99): zero trading fees to $20k/mo; spread NOT MEASURED **[subscription]** | LB | ≥9.98% | ≥4.99% | ≥2.00% | ≥1.00% | ≥0.50% | ≥0.20% | ≥0.10% | ≥0.05% |
| — | eToro (US) | crypto buy (1.00% per position) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| — | Fidelity Crypto | buy (1.00% fee) | LB | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% | ≥1.00% |
| 3 | Webull | crypto buy (1.00% spread, no fee) | P | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% | 1.00% |
| 4 | Coinbase | Coinbase One Basic annual ($49.99/yr) **[subscription]** | C | 8.83% | 4.67% | 2.17% | 1.33% | 1.66% | 1.86% | 1.92% | 1.96% |
| 5 | Coinbase | Coinbase One Basic ($4.99): zero fee up to $500/mo, spread stays **[subscription]** | C | 10.48% | 5.49% | 2.50% | 1.50% | 1.74% | 1.89% | 1.94% | 1.97% |
| — | PayPal | buy / recurring (fee ladder 2.20-1.50%) | LB | ≥2.20% | ≥2.00% | ≥2.00% | ≥1.80% | ≥1.80% | ≥1.80% | ≥1.50% | ≥1.50% |
| — | eToro | Club subscription $4.99 (Platinum): 0.95% instead of 1.00% (international fee page) **[subscription]** | LB | ≥10.93% | ≥5.94% | ≥2.95% | ≥1.95% | ≥1.45% | ≥1.15% | ≥1.05% | ≥1.00% |
| 6 | Robinhood | Robinhood Gold ($5): no crypto fee change found; market-maker routing **[subscription]** | P | 10.96% | 5.96% | 2.96% | 1.96% | 1.46% | 1.16% | 1.06% | 1.01% |
| 7 | Coinbase | simple buy / recurring (claimed fees + 0.50% claimed spread) | C | 4.48% | 3.49% | 1.99% | 1.99% | 1.99% | 1.99% | 1.99% | 1.99% |
| 8 | SoFi | buy / recurring (1.90 / 1.50 / 1.25 / 0.90% by monthly volume + spread up to 0.10%) | P | 2.00% | 2.00% | 2.00% | 2.00% | 1.60% | 1.60% | 1.35% | 1.00% |
| 9 | Kraken | Kraken+ annual ($49.99/yr = $4.17/mo) **[subscription]** | C | 9.80% | 5.64% | 3.14% | 2.30% | 1.89% | 1.64% | 1.55% | 1.51% |
| 10 | Kraken | Kraken+ monthly ($4.99): app fee waived up to $10k/mo, spread stays **[subscription]** | C | 11.45% | 6.46% | 3.47% | 2.47% | 1.97% | 1.67% | 1.57% | 1.52% |
| 11 | Kraken | app Instant Buy / Recurring (1% + measured spread 1.47%) | C | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% | 2.47% |
| 12 | SoFi | SoFi Plus ($10): 1% crypto match in points on SoFi Bank-funded buys (before withdrawals) **[subscription]** | P | 21.00% | 11.00% | 5.00% | 3.00% | 1.60% | 1.00% | 0.55% | 0.10% |
| — | Crypto.com | Level Up Pro annual ($299.90/yr = $24.99/mo) **[subscription]** | LB | ≥49.98% | ≥24.99% | ≥10.00% | ≥5.00% | ≥2.50% | ≥1.00% | ≥0.50% | ≥0.25% |
| — | Crypto.com | Level Up Pro ($29.99): zero trading fees to $50k/mo; spread NOT MEASURED **[subscription]** | LB | ≥59.98% | ≥29.99% | ≥12.00% | ≥6.00% | ≥3.00% | ≥1.20% | ≥0.60% | ≥0.30% |
| 13 | Coinbase | Coinbase One Preferred ($29.99): zero fee up to $10,000/mo **[subscription]** | C | 60.48% | 30.49% | 12.50% | 6.50% | 3.50% | 1.70% | 1.10% | 0.80% |
| — | Coinbase | Coinbase One Preferred ($29.99) + Advanced taker (25% rebate, max $100/mo) **[subscription]** | LB | ≥60.65% | ≥30.66% | ≥12.67% | ≥6.67% | ≥3.67% | ≥1.87% | ≥1.27% | ≥0.86% |
| 14 | Coinbase | Coinbase One Premium ($299.99): zero fee, unlimited **[subscription]** | C | 600.48% | 300.49% | 120.50% | 60.50% | 30.50% | 12.50% | 6.50% | 3.50% |

Venues that carry Bitcoin only: Cash App, Strike, River, Swan.

## 8. Every subscription or membership, with sources

Prices as read from official pages on Dec 5, 2026 (about 12:50 PM–1:05 PM MST unless a page date is given).

| Venue | Subscription | Price | What it changes for crypto | Source and page date |
|---|---|---|---|---|
| Kraken | Kraken+ | $4.99/mo, $49.99/yr | Removes the 1% app trading fee on up to $10,000 a month of buys, sells and recurring buys; the spread stays; Kraken Pro and API are not covered | `2026-12-fees-venues-subscriptions.md` (Kraken support page read Dec 4, 2026) |
| Kraken | Kraken Pro | none | "Free with no subscription fee"; maker/taker tiers by 30-day volume | Kraken fee pages, Dec 4–5, 2026 |
| Coinbase | Coinbase One Basic | $4.99/mo, $49.99/yr | Zero trading fees up to $500 a month on simple buys; spread stays | coinbase.com/one, Dec 5, 2026 |
| Coinbase | Coinbase One Preferred | $29.99/mo | Zero fees up to $10,000 a month; 25% rebate on Advanced trading fees (up to $100 a month) | coinbase.com/one, Dec 5, 2026 |
| Coinbase | Coinbase One Premium | $299.99/mo | Zero fees, unlimited | coinbase.com/one, Dec 5, 2026 |
| Robinhood | Robinhood Gold | $5/mo | No crypto fee change found in the crypto fee schedule (document dated 20261102) or the pages read | `cdn.robinhood.com/assets/robinhood/legal/rhc-fee-schedule.pdf`, Dec 5, 2026 |
| Crypto.com | Level Up Plus | $4.99/mo (annual price not read) | "Zero trading fees" up to about $20,000 a month (inferred from the page's tier labels, which rendered unevenly); other fees and spread may apply | crypto.com/us Level Up page and help article (Oct 6, 2026), Dec 5, 2026 |
| Crypto.com | Level Up Pro | $29.99/mo, $299.90/yr | Zero trading fees up to about $50,000 a month (same caveat) | same |
| SoFi | SoFi Plus | $10/mo | 1% crypto match as reward points on net SoFi Bank-funded buys, up to a $250,000 lifetime cap | SoFi Plus page, Dec 5, 2026 |
| eToro | eToro Club subscription | $4.99/mo | International fee page: Platinum rate 0.95% instead of 1.00%; the US page shows a flat 1% and does not say the subscription applies. Treated as unconfirmed for US accounts | etoro.com fee pages, Dec 5, 2026 |
| Binance.US | none | — | The fee page states no subscription; fees are by 30-day volume | Binance.US fee page, Dec 5, 2026 |
| Gemini, Uphold, Webull, Public, Cash App, Strike, River, Swan, Schwab, Fidelity, Bitstamp, OKX US, PayPal, Venmo | none found on the pages read | — | Crypto fees on those pages are per transaction or spread only. "None found" means not seen on the fee, pricing and help pages read; it is not a statement from the venue | pages listed in section 13 |

Conflicts noted: Coinbase's help article "Member Month" lists different monthly limits than the main Coinbase One page; the main page's limits ($500 / $10,000 / unlimited) are used. Crypto.com's Level Up page text rendered garbled, so the Plus and Pro monthly zero-fee caps are inferred, not quoted.

![Subscription break-even](../findings/fees-venues-subscriptions/charts/c_subscription_break_even.png)

### Break-even detail

| Subscription | versus the same venue, one monthly buy | versus the same venue, weekly buys | versus the cheapest no-subscription option |
|---|---|---|---|
| Kraken+ monthly | about $499 | about $499 | none up to $60,000 a month |
| Kraken+ annual | about $417 | about $417 | none up to $60,000 a month |
| Coinbase One Basic | about $335 | about $45 | none |
| Coinbase One Basic annual | about $280 | about $45 | none |
| Coinbase One Preferred | about $2,015 (versus simple buy) | same | none |
| Coinbase One Premium | about $20,130 | same | none |
| Coinbase One Preferred + Advanced | about $16,000 | same | none |
| SoFi Plus | about $1,000–$1,025 | same | none |
| eToro Club | about $9,980 | same | none |
| Robinhood Gold | none | none | none |
| Crypto.com Level Up | not computable | not computable | a lower bound only: Level Up Plus's fee-only floor passes Binance.US Advanced's 0.067% above about $7,450 a month, but the spread is unmeasured, so this isn't a result |

## 9. Ease of use, per venue

Recurring = built-in recurring buy. Platform: app = simple buy screen; pro = order book. jurisdiction status carries the earlier catalog and head-to-head evidence; "unconfirmed" means no official state list was found.

| Venue | Built-in recurring | Platform | Coins | the Owner's jurisdiction | Withdrawal of Bitcoin to your own wallet |
|---|---|---|---|---|---|
| Cash App | yes (Auto Buy, Auto Invest) | app | Bitcoin only | unconfirmed (terms say any US resident, no list) | standard withdrawal $0; minimum 100,000 sats (about $44.86) on the page read Dec 5 (an earlier note said 5,000) |
| Binance.US | no on Advanced (Buy / Auto-Buy exist, spread unpublished) | app + pro | Bitcoin and Ethereum measured; Solana not verified | on the official supported-states list | fee varies by network and is shown before confirming; no fixed number read |
| Strike | yes | app | Bitcoin only | official: all 50 states, D.C. and Puerto Rico | on-chain fee shown at send; amount not read |
| River | yes | app | Bitcoin only | official help article (Dec 1, 2026) excludes only Nevada and New York | not read |
| Swan | yes (daily/weekly/monthly) | app | Bitcoin only | official: all US residents | Bitcoin and USD withdrawals free |
| Bitstamp USA | not verified | app + pro | Bitcoin, Ethereum | FAQ: all of the US except Hawaii and Nevada | not read |
| Schwab Crypto | not verified | brokerage | Bitcoin, Ethereum, Solana (per the head-to-head grid) | official evidence found (head-to-head addendum) | not read |
| Kraken | app: yes; Kraken Pro: no | app + pro | many, including Solana | confirmed earlier (venue status per owner) | 0.000015 BTC (about $0.67), per Kraken's page dated Dec 2, 2026 |
| Coinbase | simple buy: yes; Advanced: no | app + pro | many | no official state list found; venue status per owner | network-estimate fee shown at send |
| Gemini | Standard: yes; ActiveTrader: no | app + pro | many | official the Owner's jurisdiction page (gemini.com/areas-of-availability/jurisdiction-us) | network-based fee shown before confirming |
| Robinhood | yes | app | many | confirmed earlier | $0 from Robinhood plus the network fee |
| Crypto.com | yes (app) | app + Exchange | many tokens | official the Owner's jurisdiction help article (Sep 15, 2025) | asset- and network-specific; not read |
| OKX US | not verified | app + pro | Bitcoin, Ethereum, Solana | official evidence found (head-to-head addendum) | not read |
| eToro (US) | not verified | app | Bitcoin confirmed; list otherwise unverified | confirmed earlier | not read |
| Webull | not verified | app | Bitcoin, Ethereum, Solana and others | mixed official signals | not read |
| Fidelity Crypto | not verified | brokerage | Bitcoin, Ethereum, others | confirmed earlier | not read |
| Public | yes (recurring investment plan) | brokerage app | Bitcoin, Ethereum | official evidence found | not read |
| SoFi | yes | app | Bitcoin, Ethereum, Solana | official evidence found | not read; the Plus match is net of withdrawals |
| PayPal | yes | app | Bitcoin, Ethereum, Solana and others | unconfirmed (terms say any US resident) | network fee shown |
| Venmo | not verified | app | same family as PayPal | official evidence found | not read |
| Uphold | not verified for the US | app | many | official evidence found in the addendum; the catalog notes one third-party review says the Owner's jurisdiction is excluded, so treat as unsettled | network fee 0.00004 BTC (about $1.79), no Uphold fee |

## 10. Crypto.com detail (the gap this pass closed)

- **Exchange (order book):** maker 0.25% and taker 0.50% at the lowest tier, 0.20% / 0.40% from $10,000 a month; the fee page was dated Dec 5, 2026. The Exchange spread is NOT MEASURED, because the Crypto.com API isn't used (terms 13.2).
- **App:** the US terms say an administrative fee is shown in the trade preview and give no percentage; the spread isn't published. Both stay unmeasured, so the app row is a 0% lower bound.
- **Level Up:** Plus $4.99 and Pro $29.99 a month ($299.90 a year), which the page ties to zero trading fees up to about $20,000 and $50,000 a month; "other transaction fees and spread may still apply". Its dollar effect can't be computed without the non-subscriber US app fee.
- **Illustration only, not a US figure:** Crypto.com's non-US pages show 0.80% for the app's lowest tier. That isn't used in the rankings.

Binance.US note: The Owner approved a Binance.US fee row on Dec 4, 2026 (decisions.md, 10:26 PM MST) and keyless public data for descriptive use; its 0.067% uses the published 0.02% taker fee plus the measured 0.047% book cost from the Dec 5 snapshot. Binance.US's Buy and Auto-Buy screens use an unpublished spread, so they aren't ranked.

## 11. What changed from earlier files

- Binance.US Advanced now ranks second overall among measured/published costs (0.067%), just under Cash App Auto Buy; the head-to-head file had Bitstamp lowest for one-time buys because Binance.US's ranking wasn't finished then.
- Robinhood's own fee schedule (document 20261102) was read directly: exchange routing 0.95% (0.50% on limit orders), market-maker routing as spread; Gold doesn't change crypto fees.
- Uphold's official fee page was read (2.05–2.20% on Bitcoin and Ethereum).
- Cash App's minimum Bitcoin withdrawal reads 100,000 sats on the current page.
- eToro's US (flat 1%) and international (tiered) pages disagree; both are shown.

## 12. Gaps left

- Crypto.com: the US app fee percentage and spread, the Exchange spread, and the Level Up annual price for Plus.
- Spreads NOT MEASURED: River, Swan, OKX US, Crypto.com, eToro, Public, PayPal, Venmo, Fidelity, Gemini Standard, and every Solana order book. These stay lower bounds.
- Coinbase simple-buy fees and spread, and the Kraken app spread, rest on third-party claims (one measurement for Kraken).
- the Owner's jurisdiction: still unconfirmed for Cash App, PayPal, Coinbase (official list) and Webull.
- Recurring-buy availability not verified on several brokerages; withdrawal fees not read for about half the venues.
- Whether eToro Club and Platinum rates apply to US accounts; Level Up caps are inferred.
- Cash App Auto Buy purchase limits weren't read; the 0% figure assumes the amounts fit.

## 13. Sources read (all Dec 5, 2026, about 12:50–1:05 PM MST)

Also see `references/SOURCES.md` (entries appended the same day).

- Robinhood Crypto fee schedule: https://cdn.robinhood.com/assets/robinhood/legal/rhc-fee-schedule.pdf (saved in `-data/raw/rhc-fee-schedule.pdf`)
- Kraken withdrawal fees (saved in `-data/raw/kraken-withdrawal.html`)
- Uphold service fees: https://uphold.com/en-us/service-fees (read through Firecrawl, 1 call)
- Coinbase One: https://www.coinbase.com/one and the Coinbase help articles on Coinbase One and fees
- Crypto.com US Level Up page, help articles, Exchange fee page and US terms
- Kraken+ and Kraken Pro pages as saved in `2026-12-fees-venues-subscriptions.md`
- Binance.US, Gemini (ActiveTrader schedule Sep 1, 2026), Bitstamp, Schwab, OKX US, Cash App, Strike, River, Swan, SoFi, eToro, Public (help Sep 1, 2026), PayPal, Webull and Fidelity fee pages, as already listed in `2026-12-exchange-head-to-head.md` and its addendum, re-checked where a subscription was in question.

**Firecrawl log:** 1 call (Uphold service-fees page, 1 credit). Everything else came through WebFetch, search and curl on public pages.

**Older charts:** `findings/fees-venues-subscriptions/` didn't exist before this run, so nothing needed archiving; the three charts here are the first in that folder.
