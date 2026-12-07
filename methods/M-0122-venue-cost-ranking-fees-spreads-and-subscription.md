# M-0122 Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Fees, venues and subscriptions** · Status: **descriptive only**

## CFO's note

This ranks venues by all-in cost — fee plus spread plus any subscription — for Bitcoin, Ethereum, and Solana at monthly budgets from $50 to $10,000 and for one-time buys, and it also checks break-even sizes for several plus plans. It is a cost comparison, not a trading method. The lowest measured or published Bitcoin costs in that write-up included Cash App Auto Buy, Binance.US Advanced taker, Strike recurring, Bitstamp USA taker, and Schwab. No subscription cost less than the cheapest no-subscription option at the budgets that were modelled; against the same venue, some plus plans broke even only at several hundred to a few thousand dollars a month. Unmeasured spreads are shown as lower bounds, not as invented numbers.

| Field | Detail |
|---|---|
| Also known as | fee ranking; subscription break-even; Kraken+ vs Coinbase One vs Cash App; cheapest way to buy bitcoin |
| What it is | Ranks every venue's all-in cost (fee + spread + subscription) for Bitcoin, Ethereum and Solana at monthly budgets of $50 to $10,000 (one buy and weekly buys) and one-time buys of $25 to $10,000, with break-even budgets for Kraken+, Coinbase One, SoFi Plus, eToro Club, Robinhood Gold and Crypto.com Level Up. Unmeasured spreads are shown as lower bounds. |
| Where the idea came from | the Owner's request (t335u, Dec 5, 2026): one comparison of all transaction fees and subscriptions, best to worst, including whether a subscription costs less than paying per trade. |
| Suggested by | the Owner (t335u), via Lead Brain |
| Pre-registered / locked | not a backtest lock |
| Run dates | Dec 5, 2026, about 12:50 PM to 1:05 PM MST |
| PREREG file(s) | references/SOURCES.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a trade-count test
- **In plain words:** Cash App Auto Buy (0%), Binance.US Advanced taker (0.067%), Strike recurring (0.21%), Bitstamp USA taker (0.42%) and Schwab (0.75%) are the lowest measured or published Bitcoin costs. No subscription costs less than the cheapest no-subscription option at any budget from $10 to $60,000 a month. Against the same venue, Kraken+ breaks even near $499 a month, Coinbase One Basic near $335, Preferred near $2,015, SoFi Plus near $1,000.
- **Results files listed:** references/2026-12-05-venue-cost-ranking.md; FINDINGS.md (Fees, venues and subscriptions)
- **Charts:** findings/fees-venues-subscriptions/charts/

### Numbers pulled verbatim from the result files

<details><summary>Top of references/2026-12-05-venue-cost-ranking.md (research note; first 40 lines)</summary>

# Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive (Dec 5, 2026)

Written by the Crypto Researcher, Dec 5, 2026 (box time, MST). Research only: no accounts opened, no sign-ups, free sources only. Built on [`2026-12-exchange-head-to-head.md`](../references/2026-12-exchange-head-to-head.md) (+ addendum and `-data/`), [`2026-12-exchange-catalog.md`](../references/2026-12-exchange-catalog.md), and [`2026-12-fees-venues-subscriptions.md`](../references/2026-12-fees-venues-subscriptions.md). The Owner asked (message t335u) for one comparison of every venue's transaction fees and subscriptions, lined up best to worst, and whether a monthly subscription costs less than paying per trade.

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


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0122.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0122.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-06-venue-fees-review.md` | mentions 6 line(s): L20, L49, L135, L137, L139, L210; e.g. “- **The flagged gaps stay real, and one of them can now be filled for the Owner only.** Coinbase Advanced's public n” |
| 2026-12-05 | Idea / reference note | `references/2026-12-05-venue-cost-ranking.md` | listed in the catalog (results_path); mentions 2 line(s): L1, L379; e.g. “# Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive (Dec 5, 2026)” |
| ~2026-12-05 13:05 | Idea / reference note | `references/2026-12-05-venue-cost-ranking-data/doc_template.md` | mentions 2 line(s): L1, L129; e.g. “# Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive (Dec 5, 2026)” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-four-mood/WHAT-IF-1-5-10.md` | mentions 1 line(s): L78; e.g. “**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md` | mentions 1 line(s): L53; e.g. “**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md` | mentions 1 line(s): L52; e.g. “**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md` | mentions 1 line(s): L59; e.g. “**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-05-weekly-dow/WHAT-IF-1-5-10.md` | mentions 1 line(s): L94; e.g. “**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md` | mentions 1 line(s): L84; e.g. “**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades” |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md` | mentions 1 line(s): L53; e.g. “**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades” |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md` | mentions 1 line(s): L154; e.g. “**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades” |
| ~2026-12-06 17:31 | Study file | `backtests/round2-2026-12/WHAT-IF-1-5-10.md` | mentions 1 line(s): L54; e.g. “**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (prereg_path) |
| ~2026-12-06 18:39 | Idea / reference note | `references/fees.md` | mentions 2 line(s): L29, L480; e.g. “/ **Overseer 2** / `<brain-root>/raw/reviews/overseer-2/2026-12-03-batch-06-venue-fees-review.md` ” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | listed in the catalog (results_path); mentions 1 line(s): L890; e.g. “![Subscription break-even](../findings/fees-venues-subscriptions/charts/c_subscription_break_even.png)” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L671; e.g. “/ M-0122 / Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive / descriptive only ” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L189; e.g. “/ M-0122 / Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive / descriptive only ” |

Trail size: 17 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: FINDINGS.md section ×1; Idea / reference note ×3; Overseer review / clearance ×1; Results ×1; SOURCES.md line ×1; Study file ×10.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
