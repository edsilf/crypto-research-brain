# Addendum: Binance.US ranked in the head-to-head (same assumptions as the main file)

Written 2026-12-05 00:17 MST (America/Denver, box clock) by the Crypto Researcher, for the Owner via Lead Brain. This addendum is a supplement to [2026-12-exchange-head-to-head.md](2026-12-exchange-head-to-head.md) (sha256 fcb19148257679df25e9b54de44626a1c72c54f25ec71df7b3f76904a895e945), which is left unchanged. Research only: no account, sign-up, sign-in, form, purchase, trade or message. No Firecrawl. No frozen or 444 file touched.

Wording rule (the Owner via Brain Architect, 00:10 MST): facts and computed numbers only. No prefer/avoid/buy/skip lists and no venue verdicts.

## 1. Reason and citation

The main file did not rank Binance.US in "lowest computed all-in cost at each size", treating it as background only under the catalog's reading of decisions items 14–16.

Lead Brain, 00:16 MST Dec 5: rank Binance.US alongside the others in this head-to-head. The Owner asked for every venue to be compared, and approved Binance.US fees on Dec 4 at 22:26 MST, so the background-only restriction does not apply to this comparison.

The approval, from [decisions.md](../decisions.md), entry **"2026-12-04 22:26 MST — the Owner approves Binance.US fees as a cost row (t278 widget)"**:

> Add a Binance.US cost row to backtests (current published fee schedule, verified from Binance.US's own page with date and source filed). Kraken stays the primary pass/fail row; Binance.US is an extra row. Binance.US keyless public data remains allowed for background and descriptive use. Global Binance (incl. data.binance.vision) is still banned. No account, card or trading.

This addendum uses only numbers already in [table1_cex_grid.csv](2026-12-exchange-head-to-head-data/table1_cex_grid.csv). Assumptions, spread labels and the rule that unmeasured-spread rows are not ranked are the same as in the main file, section 1. Global Binance is still not used.

## 2. Binance.US rows from the existing grid

Product in the grid: "Advanced (taker) - BACKGROUND ONLY". Fee is the official Advanced taker rate, 0.02% (https://www.binance.us/fees, read 2026-12-04 23:30 MST). Spread is the catalog's measured buy-walk on the public book, 2026-12-04 23:46:49–23:47:58 MST: BTC 3.1–4.7 bps and ETH 3.4–5.8 bps across $100–$10k. The grid applied the high end of that range at every size (BTC 4.7 bps, ETH 5.8 bps). ACH deposit fee was not read ($0 used, flagged). Withdrawal fee was not read. the Owner's jurisdiction evidence (catalog / fees study): official supported-states list, https://support.binance.us/en/articles/9842798-list-of-supported-and-unsupported-states-and-regions, read 2026-12-04 23:30 MST (the page text had no visible update date). SOL was not verified, so the grid has no SOL rows.

The grid also stores the same Advanced figures under mode "recurring". That is a manual market order each month, not Auto-Buy. Advanced has no built-in recurring buy (same treatment as Kraken Pro and Coinbase Advanced in the main file). The 0.02% taker rate does not change with monthly volume in the published schedule (the next step, 0.01%, is at $500M+ 30-day volume). So the recurring-mode Advanced numbers equal the one-time numbers.

| Coin | Mode in the grid | Size | Trading fee | Spread | Spread status | All-in | All-in % |
|---|---|---:|---:|---:|---|---:|---:|
| BTC | one-time and recurring (manual Advanced) | $25 | $0.005 (0.02%) | 0.047% | measured (catalog high end) | $0.0168 | 0.0672% |
| BTC | same | $100 | $0.02 | 0.047% | measured (catalog high end) | $0.067 | 0.067% |
| BTC | same | $500 | $0.10 | 0.047% | measured (catalog high end) | $0.335 | 0.067% |
| BTC | same | $1,000 | $0.20 | 0.047% | measured (catalog high end) | $0.67 | 0.067% |
| BTC | same | $5,000 | $1.00 | 0.047% | measured (catalog high end) | $3.35 | 0.067% |
| BTC | same | $10,000 | $2.00 | 0.047% | measured (catalog high end) | $6.70 | 0.067% |
| ETH | one-time and recurring (manual Advanced) | $25 | $0.005 (0.02%) | 0.058% | measured (catalog high end) | $0.0195 | 0.078% |
| ETH | same | $100 | $0.02 | 0.058% | measured (catalog high end) | $0.078 | 0.078% |
| ETH | same | $500 | $0.10 | 0.058% | measured (catalog high end) | $0.39 | 0.078% |
| ETH | same | $1,000 | $0.20 | 0.058% | measured (catalog high end) | $0.78 | 0.078% |
| ETH | same | $5,000 | $1.00 | 0.058% | measured (catalog high end) | $3.90 | 0.078% |
| ETH | same | $10,000 | $2.00 | 0.058% | measured (catalog high end) | $7.80 | 0.078% |
| SOL | — | every size | — | — | not verified; no grid row | — | — |

**Auto-Buy (built-in recurring).** The catalog records Auto-Buy as a built-in recurring product (ACH or USD balance; https://support.binance.us/en/articles/9842926-auto-buy-recurring-buy-faqs, Oct 20, 2026). Official fee page: Buy/Sell/Convert and Auto-Buy use a spread built into the price, not published; Advanced rates do not apply to those screens. The existing grid did not compute an Auto-Buy all-in, because that spread is NOT MEASURED. Auto-Buy is therefore not ranked below (same rule as other unmeasured-spread products in the main file).

## 3. Lowest computed all-in cost at each size (on these assumptions), with Binance.US included

Same ranking rules as the main file, section 3, except Binance.US Advanced (measured spread) is now ranked. Rows with a NOT MEASURED spread remain unranked. Built-in recurring still excludes manual order-book tickets. "Venues with official the Owner's jurisdiction evidence" is the same set as the main file, plus Binance.US from the official supported-states list (catalog).

### BTC
| Size | One-time, all venues | One-time, official the Owner's jurisdiction evidence | Built-in recurring, all venues | Built-in recurring, official the Owner's jurisdiction evidence | Lowest manual monthly order (no built-in recurring) |
|---|---|---|---|---|---|
| $25 | Binance.US Advanced (taker) 0.0672% ($0.0168) | Binance.US Advanced (taker) 0.0672% | Cash App Auto Buy 0.00% | Strike recurring 0.21% ($0.05) | Binance.US Advanced (taker) 0.0672% |
| $100 | Binance.US Advanced (taker) 0.067% ($0.067) | Binance.US Advanced (taker) 0.067% | Cash App Auto Buy 0.00% | Strike recurring 0.21% ($0.21) | Binance.US Advanced (taker) 0.067% |
| $500 | Binance.US Advanced (taker) 0.067% ($0.335) | Binance.US Advanced (taker) 0.067% | Cash App Auto Buy 0.00% | Strike recurring 0.21% ($1.05) | Binance.US Advanced (taker) 0.067% |
| $1,000 | Binance.US Advanced (taker) 0.067% ($0.67) | Binance.US Advanced (taker) 0.067% | Cash App Auto Buy 0.00% | Strike recurring 0.21% ($2.10) | Binance.US Advanced (taker) 0.067% |
| $5,000 | Cash App market buy 0.00% (published 0% fee and 0% spread from $2k) | Binance.US Advanced (taker) 0.067% ($3.35) | Cash App Auto Buy 0.00% | Strike recurring 0.21% ($10.50) | Binance.US Advanced (taker) 0.067% |
| $10,000 | Cash App market buy 0.00% | Binance.US Advanced (taker) 0.067% ($6.70) | Cash App Auto Buy 0.00% | Strike recurring 0.21% ($21.00) | Binance.US Advanced (taker) 0.067% |

Cash App's the Owner's jurisdiction evidence remains terms-only (main file, section 5). Binance.US Auto-Buy all-in is NOT MEASURED and is not in the recurring columns. River recurring remains a fee-only lower bound (≥0.00%; spread NOT MEASURED) against Strike's 0.21%. OKX US taker ≥0.35% (spread NOT MEASURED) sits above Binance.US Advanced's computed 0.067%, so it is no longer listed as a lower bound below the one-time figure.

### ETH
- One-time, every size, all venues and official the Owner's jurisdiction evidence: Binance.US Advanced (taker) 0.078%.
- Built-in recurring, every size: Robinhood 0.96% (published example spread; official, all states). Unchanged: Binance.US Auto-Buy is NOT MEASURED.
- Manual monthly order, every size: Binance.US Advanced (taker) 0.078%.

### SOL
No change from the main file. Binance.US SOL support was not verified, and the grid has no SOL rows for it.
- One-time, every size: Schwab Crypto 0.75% (published 0.75% fee, zero spread; official exclusion list omits jurisdiction). Lower bound below that figure: OKX US ≥0.35%.
- Built-in recurring, every size: Robinhood 0.96%. Lower bounds below that figure: OKX US ≥0.35%, Kraken Pro ≥0.80% and Coinbase Advanced ≥0.90% (manual orders; SOL book cost NOT MEASURED).
