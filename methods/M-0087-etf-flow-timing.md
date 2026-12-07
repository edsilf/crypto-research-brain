# M-0087 ETF flow timing

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Timing** · Status: **descriptive only**

## CFO's note

This idea would time entries from ETF flow prints — reports of money moving into or out of Bitcoin or other crypto ETFs. The idea is that those flows might precede price moves. It hasn't been given a finished test; no dedicated results file was found. There is not enough data yet to say how it would have done.

| Field | Detail |
|---|---|
| Also known as | timing-etf-flow-timing |
| What it is | Time entries from ETF flow prints. |
| Where the idea came from | ETF-flow timing claims. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | not in files |
| Run dates | research note |
| PREREG file(s) | raw/research/2026-12-03-timing-etf-flow-timing.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data. No dedicated results.md was found.
- **Results files listed:** raw/research/2026-12-03-timing-etf-flow-timing.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-timing-etf-flow-timing.md (research note; first 40 lines)</summary>

# Timing idea 3: Spot BTC/ETH ETF flow timing (US market hours, daily flow reports, 4pm ET effects)

- **Date:** 2026-12-03
- **Topic:** Common crypto trading timings, batch 1, idea 3 of 6
- **Status:** revised-after-overseer-review
- **Author:** Crypto Researcher (for the Owner)
- **Evidence strength (overall):** MODERATE that BTC *activity* (volume/volatility) is anchored to the 15:00-16:00 ET ETF-valuation window; WEAK that daily ETF flows are a usable *leading* signal for price (the evidence I found says price leads flows). ETH-ETF-specific timing evidence: not found in this pass.
- NY 16:00 = 21:00 UTC (EST, until mid-March 2027) = 14:00 in Denver (MST).

## 1. Plain-English summary

US spot Bitcoin ETFs trade only during US exchange hours and value their holdings once a day at 16:00 New York time; the largest funds settle against a CME CF benchmark computed over 15:00-16:00 ET. A 2026 journal paper finds Bitcoin's intraday trading activity concentrates around that window and that the concentration is stronger after the ETFs launched in January 2024 (the daylight-saving interaction coefficient is -0.13 pre-launch vs -0.40 pooled across periods). But the same paper finds hour of day does not predict return direction. On flows as a signal: an early (2024) paper reports a strong level relationship between cumulative ETF flows and BTC price, while the DWF Labs primary study (2026-10-22) finds price usually moves first: flows correlate 0.54 with BTC's prior five-day return and 0.03 with the next five days. The current market is a live case: record November outflows and a ten-session outflow streak totalling $4.18 billion (17 Nov to 1 Dec, Bitfinex). The $314.4 million figure is the 1 Dec single-day net outflow (IBIT −$398.4 million plus the other 11 funds +$84.0 million), not the streak total. Glassnode and Bitfinex both treat the basis-unwind share as an upper bound — write "up to ~40%," not as a measured share. Do not cite Decrypt's sub-head ("roughly 40% of the record ETF outflows reflects hedge funds unwinding").

Daily flow numbers are published after the US close (flows are by US trading date; no weekend or US-holiday prints), so any "trade the flow number" idea is a next-session idea, not an intraday one. I did not measure the exact publication time of the aggregators.

## 2. Sources (with publication dates)

| # | Source | Date | Type |
|---|---|---|---|
| E1 | Schmidt & Kraft, "Trading to the fixing...", Finance Research Letters vol 113, 110932. https://www.sciencedirect.com/science/article/pii/S1544612326014601 DOI 10.1016/j.frl.2026.110932 | Online 2026-10-13 (DOI/DeepDyve); Dec 2026 is the issue date. I previously dated this 2026-12-01. | Peer-reviewed |
| E2 | Mazur & Polyzos, "Spot Bitcoin ETFs: The Effect of Fund Flows on Bitcoin Price Formation", Journal of Alternative Investments vol 27 issue 4, pp 110-123 (2025), DOI 10.3905/jai.2025.1.239. SSRN 5452994 (written 2024-05-01, posted 2025-09-24). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5452994 | Written 2024-05-01; published 2025 in JAI (I previously labelled this a working paper). Early sample, weeks after launch. | Peer-reviewed journal (early sample) |
| E3 | DWF Labs Research, "Do ETF Flows Predict Where Bitcoin Goes Next?" https://www.dwf-labs.com/research/do-etf-flows-predict-where-bitcoin-goes-next | 2026-10-22 | Primary study (market maker; disclosed). Also reported by Todd Shriber, The Motley Fool via Yahoo Finance, 2026-10-26, https://finance.yahoo.com/markets/crypto/articles/bitcoin-etf-flows-really-predict-030700297.html |
| E4 | Decrypt, "The Record Bitcoin ETF Exodus Isn't Entirely What It Looks Like, Analysts Say". https://decrypt.co/384446/record-bitcoin-etf-exodus-isnt-entirely-what-it-looks-like-analysts | 2026-12-02 | News summarizing two research desks. Use the body, not the sub-head. Secondary for November $6.2B vs June $4.51B and the ~$59,900 price print. |
| E4a | Glassnode, "Fear at the Floor" (The Week Onchain, Week 48, 2026). https://research.glassnode.com/the-week-onchain-week-48-2026/ (saved: `sources/2026-12-03-backup-glassnode-woc-week-48-2026.md`) | Published 2026-12-01 16:35:53 UTC (09:35 Denver MST) | Primary. Basis-unwind wording and average-holder figure. |
| E4b | Bitfinex Alpha, "Bitcoin's Range Holds Ahead of Two Major Tests". https://blog.bitfinex.com/bitfinex-alpha/bitcoins-range-holds-ahead-of-two-major-tests/ (saved: `sources/2026-12-03-backup-bitfinex-alpha-2026-12-02.txt`) | 02 December 2026 | Primary. 10-session streak total, 1 Dec issuer split, CFTC short-reduction window and counts. |
| E5 | CoinGlass Bitcoin ETF flows table. https://www.coinglass.com/etf/bitcoin ; CoinStats ETF tracker https://coinstats.app/etf/bitcoin/ ; Farside https://farside.co.uk/btc/ | Snapshots 2026-12-03 | Data aggregators. Intraday / same-day rows are preliminary and get revised after the US close. |
| E6 | My Coinbase BTC-USD hourly-volume sanity check (see idea 1, S10). | 2026-12-03 | Own measurement |

(E4 URL is now the Decrypt original, above.)

## 3. Evidence, classed

### (a) Measured results

- **E1:** Five-minute BTC data 2020-2026. Spot BTC ETFs "value their holdings once a day, at 16:00 New York time"; the largest funds settle against the CME CF Bitcoin Reference Rate - New York, calculated over 15:00-16:00 ET (the paper cites CF Benchmarks 2026). Volume concentrates in a New York-clock window; the winter 20:00 UTC fixing hour "loses most of its volume premium" when NY moves to daylight time. Interaction -0.13 pre-launch vs -0.40 pooled (difference p < 0.001); post-ETF Bitstamp 5-minute sample 2024-01-11 to 2026-06-30 gives a 20:00 UTC x DST coefficient of -0.403 (SE 0.047, 259,776 observations). Gradual strengthening (placebo break dates weaker the later the false date), replicated on a second exchange. Hour of day does NOT predict return direction.
- **E2:** Early sample of the US spot ETFs, now published in the Journal of Alternative Investments (2025); the early-sample and levels-regression cautions still stand. Findings listed by the authors: daily capital flows to the new ETFs exceed $500 million, roughly 10,000 BTC, and exceed mining production by a factor of 5; net ETF flows are "a strong positive predictor of bitcoin price levels with the R-squared of 95%"; **most bitcoin price changes occur outside ETF trading hours**; an increase in BTC price leads to abnormal ETF trading volume; ETF inflows correlate with gold-ETF outflows. *My caution (inference):* an R-squared of 95% on price *levels* with trending series is typical of spurious-regression artifacts; "price leads volume" in the same abstract points the same way.
- **E4 / E4a / E4b (current conditions; primaries now read):** Bitfinex: ten consecutive net-outflow sessions from 17 November to 1 December totalling **$4.18 billion**, the largest 10-session outflow since launch; IBIT $3.59 billion of that total (86%), though it holds about 61% of ETF-held bitcoin. On 1 December, IBIT recorded net outflows of **$398.4 million** while the other 11 funds combined took in **$84.0 million** — net **−$314.4 million** for that single day (arithmetic checks: 398.4 − 84.0 = 314.4). That $314.4 million is a one-day net, not the streak total. Decrypt's body says the 10-day streak "hitting $314.4 million on Dec. 1"; that wording is easy to misread as a streak total and should not be used that way. November ~$6.2 billion vs a prior high of $4.51 billion in June is in Decrypt only, not in the Glassnode or Bitfinex texts I have. Decrypt: Bitcoin around $59,900 on Tuesday, down roughly 25% over the month. Bitfinex: November closed at $59,610, down 23.2% on the month. Glassnode (section "Selling Without a View"): "The shorts closed since early October add up to around 40% of the coins the ETFs lost over the same weeks. **Up to that share of the outflow could be this trade unwinding.**" Glassnode does not give the dollar/BTC amounts or exact start/end dates behind the 40% (window only "since early October" / "the same weeks"). Bitfinex, citing CFTC data: leveraged funds cut CME bitcoin-futures shorts from **65,900 BTC on 6 October to 30,000 BTC on 24 November**, "the smallest since March 2023. That reduction of **35,900 BTC** is equal to about 41 percent of the **86,700 BTC** that left the ETFs over the same period. **Not every closed short was part of a basis trade, so 41 percent is an upper estimate.**" (35,900 / 86,700 ≈ 41.4%.) Write "**up to ~40%**," not as a measured share. Do not cite Decrypt's sub-head ("Glassnode and Bitfinex each estimate that roughly 40% of the record ETF outflows reflects hedge funds unwinding a market-neutral basis trade"). Glassnode: CME open interest "has fallen to the lowest since November 2023"; Bitfinex: "has fallen to 84,800 BTC, the lowest level since October 2023." DWF, over a different window, estimates that about a fifth of ETF flow appears to be hedged through the CME basis trade. Glassnode: average ETF holder is about 25% under water (confirmed in the primary). Bitfinex: "Realised losses totalled $8.1 billion in the seven days to 1 December."
- **E5:** CoinGlass table (updated Dec 3, 8:35 PM, timezone not stated) lists one row per US trading day (2026-12-03, 12-02, 12-01, 11-30, 11-27 ...), none for weekends or the Thanksgiving holiday; its Dec 3 daily total net flow is -$295.20M (-5.01K BTC) and Dec 2 is +3.19K BTC (the day the streak ended per a Yahoo Finance item dated Dec 3 titled "Bitcoin ETFs finally get a deposit after 10 days of outflows"). CoinStats shows -$423.5M on Nov 30 and -$6.2B over the last month. Different aggregators carry slightly different day assignments and BTC/USD conversions, so reconcile before backtesting. The 2026-12-03 CoinGlass row (updated "Dec 3, 8:35 PM", timezone unstated) is preliminary: a same-day flow print cannot be final before the US cash close, and other aggregators have revised early on-chain estimates after the close (a secondary report of a Dec 2 flip from a large estimated outflow to a final inflow). Treat same-day aggregator rows as unverified until they settle.
- **E6:** On Coinbase BTC-USD over 2026-11-06 to 2026-12-04, the 20:00 UTC bar (15:00-16:00 ET) ran 1.29x average hourly volume, similar to 17:00 UTC (1.30x) and below the 14:00-15:00 UTC peak (2.06x-2.31x). A 28-day Coinbase-only window; weaker than E1's multi-year 5-minute evidence.



</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0087.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0087.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 1 line(s): L21; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 1 line(s): L20; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-01-source-checks.md` | mentions 1 line(s): L96; e.g. “### Glassnode / Bitfinex / Decrypt (ETF outflow and basis unwind), cited in `timing-etf-flow-timing.md` (summa” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-01-trading-timings.md` | mentions 2 line(s): L20, L40; e.g. “/ 3 / ETF flow timing / SHRINK. Fixing window goes into the activity calendar. Trade-the-flow: REJECT. ETH-ETF” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 1 line(s): L20; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-timing-etf-flow-timing.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 1 line(s): L1; e.g. “# Timing idea 3: Spot BTC/ETH ETF flow timing (US market hours, daily flow reports, 4pm ET effects)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-01-trading-timings-verdict.md` | mentions 1 line(s): L19; e.g. “/ 3 / Spot BTC/ETH ETF flow timing / Fixing-window activity: measured (E1, same paper as item 1). Flows as a s” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-01-trading-timings-review.md` | mentions 1 line(s): L9; e.g. “- 2026-12-03-timing-etf-flow-timing.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-01-trading-timings-review.md` | mentions 3 line(s): L6, L16, L113; e.g. “- **Files reviewed:** `2026-12-03-batch-01-trading-timings.md` (index), `-timing-time-of-day-sessions.md`, `-t” |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 1 line(s): L21; e.g. “Already covered elsewhere (not repeated): time-of-day, funding windows, ETF flow timing, FOMC/CPI/NFP, Korean ” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L44, L50; e.g. “### ETF flow timing” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1210; e.g. “/ Timing / ETF flow timing / not enough data / — / raw/research/2026-12-03-timing-etf-flow-timing.md /” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L636; e.g. “/ M-0087 / ETF flow timing / descriptive only / descriptive-only entry: no locked rule set or code that opens ” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L154; e.g. “/ M-0087 / ETF flow timing / descriptive only / descriptive-only entry: no locked rule set or code that opens ” |

Trail size: 14 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Overseer review / clearance ×4; Research note ×4; Results ×1; Study file ×3.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
