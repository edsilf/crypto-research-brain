# M-0077 Exchange and swap head-to-head

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Fees, venues and subscriptions** · Status: **descriptive only**

## CFO's note

This is a side-by-side comparison of exchanges, apps, and swap sites — fees, spreads, deposits, withdrawals, and recurring buys — at sizes from $25 to $10,000. It is a shopping-style cost study, not a trading method. Jupiter was marked unusable for this work because US users are barred. River was confirmed for the Owner's jurisdiction; some other venues were still unconfirmed in the early notes. The dollar tables live in the write-up and in the fees section of FINDINGS, and there is no “did this strategy make money” result here.

| Field | Detail |
|---|---|
| Also known as | venue catalog; head-to-head venues |
| What it is | Side-by-side fee, spread, deposit/withdrawal and recurring-buy comparison of exchanges, apps and swap sites at $25 to $10,000, including venues not available in the Owner's jurisdiction. |
| Where the idea came from | the Owner asked for a venue catalog and head-to-head (Dec 4 late evening into Dec 5). |
| Suggested by | the Owner, Dec 4–5, 2026 |
| Pre-registered / locked | not a backtest lock |
| Run dates | Catalog added Dec 4, 11:54 PM MST; head-to-head Dec 5, 12:16 AM MST; Cash App/PayPal/Coinbase/Webull side-by-side 12:25 AM MST |
| PREREG file(s) | references/SOURCES.md; decisions.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not a trade-count test
- **In plain words:** A comparison study, not a trading method. Jupiter was marked unusable for this work because US users are barred. River was confirmed for the Owner's jurisdiction; Cash App and Bitstamp were still unconfirmed as of the early Dec 5 FINDINGS notes. Dollar tables live in the head-to-head write-up and FINDINGS fees section.
- **Results files listed:** references/2026-12-exchange-head-to-head.md; FINDINGS.md (Fees, venues and subscriptions)
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of references/2026-12-exchange-head-to-head.md (research note; first 40 lines)</summary>

# Head-to-head: all-in cost by size, one-time vs monthly recurring, BTC/ETH/SOL, with the Owner's jurisdiction evidence

Written 2026-12-05 00:15 MST (America/Denver, box clock) by the Crypto Researcher, for the Owner via Lead Brain (t295u). Source entry: [SOURCES.md](../references/SOURCES.md), section 1, "Head-to-head venue comparison" and "Swap sites head to head" (added first, 00:02 MST). Research only: no account, sign-up, sign-in, form, purchase, trade or message. No frozen/444 file touched. Global Binance and Deribit not used.

Builds on [2026-12-exchange-catalog.md](../references/2026-12-exchange-catalog.md), [2026-12-exchange-catalog-addendum-20261204.md](../references/2026-12-exchange-catalog-addendum-20261204.md) and [2026-12-fees-venues-subscriptions.md](../references/2026-12-fees-venues-subscriptions.md). Data, scripts, raw pages and the Owner's jurisdiction attempts log are in [2026-12-exchange-head-to-head-data/](../references/2026-12-exchange-head-to-head-data/) (sha256 list in SHA256SUMS.txt). Terms check for the new keyless sources: [2026-12-05-swap-quotes-gas-terms-check.md](../references/2026-12-05-swap-quotes-gas-terms-check.md).

Wording rule (the Owner via Brain Architect, 00:10 MST): this file states facts and computed numbers only. It has no prefer/avoid/buy/skip lists and no venue verdicts.

## 1. How the numbers are built

- **All-in = trading fee + spread + deposit fee**, one side (a buy), on the stated assumptions. Withdrawal is shown separately, and as a second figure that adds one withdrawal a month.
- **Sizes:** $25, $100, $500, $1k, $5k, $10k. "One-time" is a single order by a new account (lowest volume tier). "Recurring" is one buy of that size each month, so volume tiers use that monthly amount, and a subscription (Kraken+, Coinbase One) is charged in full against that one monthly buy.
- **Spread labels:** measured (our own order-book data or a dated third-party measurement), published (the venue's own number or example), claim (third-party), or NOT MEASURED. **Where the spread is NOT MEASURED, the all-in figure is a fee-only lower bound and is shown with "≥".** No spread is guessed. One sensitivity column in the CSV applies a published or third-party estimate where one exists (PayPal/Venmo ~1% spread claim; Coinbase simple buy measured all-in 3.5% at $100 to $400, NYU Stern).
- **Order-book costs (one side):** Kraken BTC 2.07 bps, ETH 1.97 bps and Coinbase BTC 1.02 bps, ETH 1.14 bps (half the median spread plus median $10k slippage, 171 samples in backtests/_shared/spread_log.csv, Dec 3 22:10 to Dec 4 23:13 MST). Bitstamp BTC 2.4 / ETH 1.1 bps (catalog, highest of 10 global-book walks). Gemini BTC 9.4 / ETH 4.0 bps (catalog median). Binance.US BTC 4.7 / ETH 5.8 bps, background only (decisions items 14 to 16: never a cost source or deciding number). SOL book costs: NOT MEASURED anywhere.
- **Deposit fees:** most venues' ACH fee was not read. Those rows use $0 and carry the flag "ACH deposit fee not read". Card fees are listed but not added (all-in assumes ACH or cash balance).
- **Withdrawal to self-custody:** most venues publish "network-based" or were not read. Only Cash App (standard BTC withdrawal free) and Swan (BTC withdrawals free) publish $0. For the others the "incl. 1 withdrawal/month" column adds a **network-cost floor**, not the venue's fee: BTC $0.0639 (PublicNode estimatesmartfee 1.01 sat/vB x 141 vB at BTC $44,858) and ETH $0.0114 (PublicNode eth_gasPrice 0.387 gwei x 21,000 gas at ETH $1,403.08), 00:07 MST. Prices: CoinGecko, "Data by CoinGecko". SOL: NOT MEASURED. These are lower bounds; venue withdrawal fees are usually higher than the network cost.
- **Kraken Pro / Coinbase Advanced / Gemini ActiveTrader / Bitstamp / OKX US** are taker (market) orders. These order-book routes have no built-in recurring buy. A monthly buy there is a manual order each month, so they are listed separately from built-in recurring tools.
- Full grid (582 rows: 28 venue-products x sizes x modes x supported coins, all columns requested): [table1_cex_grid.csv](../references/2026-12-exchange-head-to-head-data/table1_cex_grid.csv). Scripts: grid.py, lowest_cost.py (output lowest_cost.json), condensed.py.

## 2. Table 1 (condensed): BTC all-in % per size, "one-time / monthly recurring"

"–" means the mode doesn't exist for that product. "n/m" means not measured. "≥" means a fee-only lower bound (spread NOT MEASURED). Fee-based only. The ACH flag applies to most rows (see the CSV).

| Venue / product | jurisdiction | $25 | $100 | $500 | $1,000 | $5,000 | $10,000 |
|---|---|---|---|---|---|---|---|
| Kraken: Pro (taker, T1 one-time; steady tier recurring) | catalog (reused) | 0.82% / 0.82% | 0.82% / 0.82% | 0.82% / 0.82% | 0.82% / 0.82% | 0.82% / 0.62% | 0.82% / 0.40% |
| Kraken: app Instant Buy / Recurring | catalog (reused) | 2.47% / 2.47% | 2.47% / 2.47% | 2.47% / 2.47% | 2.47% / 2.47% | 2.47% / 2.47% | 2.47% / 2.47% |
| Kraken: Kraken+ ($4.99/mo) recurring | catalog (reused) | – / 21.43% | – / 6.46% | – / 2.47% | – / 1.97% | – / 1.57% | – / 1.52% |
| Coinbase: Advanced (taker, Intro one-time; steady tier recurring) | no official list; venue status per owner | 0.91% / 0.91% | 0.91% / 0.91% | 0.91% / 0.91% | 0.91% / 0.91% | 0.91% / 0.91% | 0.91% / 0.76% |
| Coinbase: simple buy / recurring (claims) | no official list; venue status per owner | 6.46% / 6.46% | 3.49% / 3.49% | 1.99% / 1.99% | 1.99% / 1.99% | 1.99% / 1.99% | 1.99% / 1.99% |
| Coinbase: Coinbase One Basic ($4.99/mo) recurring | no official list; venue status per owner | – / 20.46% | – / 5.49% | – / 1.50% | – / n/m | – / n/m | – / n/m |
| Gemini: ActiveTrader (taker) | official: names jurisdiction / all states | 1.29% / 1.29% | 1.29% / 1.29% | 1.29% / 1.29% | 1.29% / 1.29% | 1.29% / 1.29% | 1.29% / 0.89% |
| Gemini: Standard Instant / Recurring | official: names jurisdiction / all states | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% | ≥1.00% / ≥1.00% |
| Binance.US: Advanced (taker) - BACKGROUND ONLY | official: names jurisdiction / all states | 0.07% / 0.07% | 0.07% / 0.07% | 0.07% / 0.07% | 0.07% / 0.07% | 0.07% / 0.07% | 0.07% / 0.07% |
| Bitstamp: Bitstamp USA (taker) | official exclusion list omits jurisdiction | 0.42% / 0.42% | 0.42% / 0.42% | 0.42% / 0.42% | 0.42% / 0.42% | 0.42% / 0.42% | 0.42% / 0.42% |
| Robinhood: app (spread only) | official: names jurisdiction / all states | 0.96% / 0.96% | 0.96% / 0.96% | 0.96% / 0.96% | 0.96% / 0.96% | 0.96% / 0.96% | 0.96% / 0.96% |
| Cash App: market buy | terms: any US resident; no state list | 2.75% / – | 2.75% / – | 2.25% / – | 1.65% / – | 0.00% / – | 0.00% / – |
| Cash App: Auto Buy | terms: any US resident; no state list | – / 0.00% | – / 0.00% | – / 0.00% | – / 0.00% | – / 0.00% | – / 0.00% |
| PayPal: buy / recurring | terms: any US resident; no state list | ≥2.20% / ≥2.20% | ≥2.00% / ≥2.00% | ≥1.80% / ≥1.80% | ≥1.80% / ≥1.80% | ≥1.50% / ≥1.50% | ≥1.50% / ≥1.50% |
| Venmo: buy | official exclusion list omits jurisdiction | ≥2.20% / – | ≥2.00% / – | ≥1.80% / – | ≥1.80% / – | ≥1.50% / – | ≥1.50% / – |


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0077.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0077.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| ~2026-12-05 00:15 | Idea / reference note | `references/2026-12-exchange-head-to-head.md` | listed in the catalog (results_path) |
| ~2026-12-06 18:23 | Overseer review / clearance | `reviews/OVERSEER3-QUEUE.md` | mentions 1 line(s): L13; e.g. “- 2026-12-04 23:54 MST, Crypto Researcher: references/2026-12-exchange-catalog.md (sha256 fe9518f93e95a0d5de33” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (prereg_path) |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | listed in the catalog (results_path) |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L627; e.g. “/ M-0077 / Exchange and swap head-to-head / descriptive only / descriptive-only entry: no locked rule set or c” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L145; e.g. “/ M-0077 / Exchange and swap head-to-head / descriptive only / descriptive-only entry: no locked rule set or c” |
| ~2026-12-06 18:42 | Decision (Lead Brain / the Owner ruling) | `decisions.md` | listed in the catalog (prereg_path) |

Trail size: 7 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Idea / reference note ×1; Overseer review / clearance ×1; Results ×1; SOURCES.md line ×1; Study file ×1.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
