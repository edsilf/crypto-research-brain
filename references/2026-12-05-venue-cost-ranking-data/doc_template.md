# Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive (Dec 5, 2026)

Written by the Crypto Researcher, Dec 5, 2026 (box time, MST). Research only: no accounts opened, no sign-ups, free sources only. Built on [`2026-12-exchange-head-to-head.md`](../2026-12-exchange-head-to-head.md) (+ addendum and `-data/`), [`2026-12-exchange-catalog.md`](../2026-12-exchange-catalog.md), and [`2026-12-fees-venues-subscriptions.md`](../2026-12-fees-venues-subscriptions.md). The Owner asked (message t335u) for one comparison of every venue's transaction fees and subscriptions, lined up best to worst, and whether a monthly subscription costs less than paying per trade.

Everything below is wording about what the numbers show; none of it is a recommendation. Cost is fee + spread + subscription, as a share of the money bought.

## 1. Short answer

![Ranked bars at $500 a month](../../findings/fees-venues-subscriptions/charts/b_ranked_bars_500_per_month.png)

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

{{btc_m1}}

Dollar cost per month for the main options (Bitcoin, one buy a month):

{{usd_m1}}

![Monthly dollar cost by budget](../../findings/fees-venues-subscriptions/charts/a_monthly_cost_by_budget.png)

## 4. Bitcoin, weekly buys (4 a month)

{{btc_w4}}

Dollar cost per month, weekly buys:

{{usd_w4}}

## 5. One-time Bitcoin buys, $25 to $10,000 (new account, lowest tier, no subscription)

Sorted by the $100 column:

{{btc_one}}

At the larger sizes (sorted by the $10,000 column):

{{btc_one_big}}

Cash App publishes 0% fee and 0% spread on market buys of $2,000 or more, which puts it at the top for $2,500–$10,000 one-time buys; its smaller market buys (2.0% under $500, 1.5% to $1,000, 0.9% to $2,000, plus a spread up to 0.75%) rank in the middle of the table above.

## 6. Limit (maker) orders, Bitcoin, one buy a month

Resting orders; whether and when they fill isn't guaranteed, and no spread is crossed. Basis P (published fee).

{{btc_lim}}

## 7. Ethereum and Solana

**Ethereum, one buy a month:**

{{eth_m1}}

**Solana, one buy a month** (no Solana order-book spread was measured, so order-book venues show "≥"):

{{sol_m1}}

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

![Subscription break-even](../../findings/fees-venues-subscriptions/charts/c_subscription_break_even.png)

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
