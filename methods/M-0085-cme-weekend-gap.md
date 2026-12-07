# M-0085 CME weekend gap

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Timing** · Status: **tested**

## CFO's note

This rule tries to trade the weekend gap in Bitcoin after the CME futures close — the idea being that the gap often “fills” when the next week begins. In our test the gap-fill rule lost to a simple mirror-level comparison (the gap level won 161 of 392 decided races, or 41%). The weekend gap itself also ended when CME went to 24/7 trading on May 29, 2026. This hasn't worked so far, and the setup no longer exists in the same form.

| Field | Detail |
|---|---|
| Also known as | gap-fill; weekend gap |
| What it is | Trade the weekend gap-fill after CME close, versus a mirror-level placebo. |
| Where the idea came from | Classic weekend-gap claim. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | not in files as a later lock |
| Run dates | Dec 3, 2026 research |
| PREREG file(s) | raw/research/2026-12-03-timing-time-of-day-sessions.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** The gap-fill rule lost to a mirror-level placebo (gap level first in 161 of 392 decided races vs 231 for the mirror, 41%), and the weekend gap itself ended when CME went 24/7 on May 29, 2026. Ledger: doesn't.
- **Results files listed:** raw/research/2026-12-03-timing-time-of-day-sessions.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-timing-time-of-day-sessions.md (research note; first 40 lines)</summary>

# Timing idea 1: Time-of-day effects, trading sessions, weekend/Monday effects, CME gap

- **Date:** 2026-12-03
- **Topic:** Common crypto trading timings, batch 1, idea 1 of 6
- **Status:** revised-after-overseer-review
- **Author:** Crypto Researcher (for the Owner)
- **Evidence strength (overall):** MODERATE that activity (volume/volatility) clusters by hour; WEAK/NOT CONFIRMED that any hour or weekday gives a return edge; the CME gap is now structurally dead (CME went 24/7 on 2026-05-29) and was never shown to beat a placebo.
- Times below are UTC unless stated. Denver is UTC-7 in winter (MST). New York is UTC-5 in winter (EST), UTC-4 in summer (EDT). US DST ended 2026-11-01, so NY 09:30 = 14:30 UTC and NY 16:00 = 21:00 UTC until mid-March 2027.

## 1. Plain-English summary

Bitcoin trades 24/7, but activity is not flat. Volume and volatility are highest when US markets are open, and the best recent paper says the peaks are tied to the New York clock (10:00 ET and the 15:00-16:00 ET ETF-valuation window), not to a fixed UTC hour. Weekends are quieter. What the evidence does NOT show is that any particular hour, session or weekday has a reliable directional return. The popular "buy 21:00 UTC, sell 23:00 UTC" idea comes from an in-sample backtest; a one-year hourly table from a third-party stats site (Dec 2025 to Dec 2026) shows no statistically confirmed hourly pattern for BTC. The "CME gap always fills" idea is both stale (CME stopped closing on weekends) and, per a 427-weekend test, no better than a made-up placebo level.

Practical use today: time-of-day knowledge is useful for **execution** (when books are deep, when slippage is lower, when stops are more likely to get run) and for **volatility sizing**, not as a standalone directional signal.

## 2. Sources (with publication dates)

| # | Source | Date | Type |
|---|---|---|---|
| S1 | Schmidt & Kraft, "Trading to the fixing: Bitcoin's intraday volume and the New York benchmark window after the spot ETFs", Finance Research Letters vol 113, art. 110932 (Elsevier, open access). https://www.sciencedirect.com/science/article/pii/S1544612326014601 DOI 10.1016/j.frl.2026.110932 | Online 2026-10-13 (DOI/DeepDyve); December 2026 is the issue date (vol 113). I previously dated this 2026-12-01. | Peer-reviewed journal |
| S2 | SignalTrack, "When does BTC rise and fall? Hourly and weekly returns" (Binance spot hourly candles, snapshot 2026-12-03). https://signaltrack.io/crypto/session-heatmap | Snapshot 2026-12-03 | Third-party stats page (methodology stated on page, not independently audited) |
| S3 | Vojtko & Javorská, "The Seasonality of Bitcoin", International Journal of Cryptocurrency Research 3(2) 2023, pp 26-35 (accepted 30 Oct 2023); summarized by Quantpedia (dated 2023-09-13) https://quantpedia.com/the-seasonality-of-bitcoin/ and QuantifiedStrategies https://www.quantifiedstrategies.com/bitcoin-intraday-seasonality-trading-strategy-backtest-results/ | Paper 2023; Quantpedia 2023-09-13 | Paper + strategy-blog write-ups (Gemini data) |
| S4 | Ebadollahyvahed & Umeorah, "Weekend Crypto Volatility and Monday Market Risk", arXiv:2610.35702 (preprint, not peer-reviewed). https://arxiv.org/pdf/2610.35702 | 2026-10-26 | Preprint |
| S5 | Chan Kim and Peter Reinhard Hansen (two authors, not "et al."), "The Quarter-Hour Effect: Periodic Algorithmic Trading and Return Predictability in Cryptocurrency Futures", arXiv:2607.09426v2. https://arxiv.org/abs/2607.09426 | Official arXiv: v1 submitted 2026-07-10, v2 last revised 2026-07-16 19:00:40 UTC (API). The HTML full text I read is headed "August 24, 2026"; I follow the arXiv timestamps. | Preprint. The "independent replication" is only an acknowledgment (thanks to Wade Kimbrough), not a published result I read. |
| S6 | TradeWize (Pavel Penev), "How to Read the CME Gap" (427 weekends tested). https://tradewize.io/blog/how-to-read-the-cme-gap | 2026-09-26 (page date; I previously wrote "~Oct 2026, exact date not shown"). The page states no fees are counted. | Educational-vendor blog with its own method |
| S7 | SignalPilotLabs on TradingView, "Bitcoin's CME gaps: 96% filled, 14 are still open". https://www.tradingview.com/chart/BTC1!/Zyos408K-Bitcoin-s-CME-gaps-96-filled-14-are-still-open/ | Posted "Oct 22" (data through Oct 2026) | Retail chart post |
| S8 | CME Group press release, "CME Group Announces Launch of 24/7 Cryptocurrency Futures and Options Trading". https://www.cmegroup.com/media-room/press-releases/2026/6/01/cme-group-announceslaunchof247cryptocurrencyfuturesandoptionstra | 2026-06-01 (live from Friday 2026-05-29) | Primary (exchange) |
| S9 | Ledger (journal), "On the Intraday Behavior of Bitcoin" (seasonal coefficients by weekday/hour). https://ledgerjournal.org/ojs/ledger/article/download/213/212/1232 | Year not captured in what I read; pre-ETF-era sample | Academic |
| S10 | My own Coinbase sanity check, see section 3(a). Script and CSV: `batch-01-timing-data/s10_hourly_profile.py` and `coinbase_btc_usd_1h.csv`. | 2026-12-03 | Own measurement (small sample); now reproducible |
| S11 | CoinMarketCap Academy, Phemex Academy, X post by TheChartArtist on CME gap fill rates. https://coinmarketcap.com/academy/article/what-are-bitcoin-cme-gaps-and-how-to-trade-them ; https://phemex.com/academy/cme-futures-gap ; https://x.com/TheChartArtist/status/1944695183867576359 | Undated / X post id suggests 2025 | Claims |

## 3. Evidence, classed

### (a) Measured results (with sample / period)

- **S1 (strongest):** Five-minute BTC data 2020 to 2026. Hour of day "predicts trading volume and volatility but not return direction." After US spot ETFs launched (Jan 2024) activity concentrates in a narrow block; two peaks at 10:00 ET and at 15:00-16:00 ET. Identification trick: both peaks move one UTC hour with US daylight saving, so they are anchored to New York time. In the post-ETF sample (Bitstamp BTC/USD five-minute, 2024-01-11 to 2026-06-30, 259,776 observations) the 20:00 UTC (EST fixing hour) x daylight-saving interaction is -0.403 (SE 0.047), and the 15:00 UTC (10:00 ET in winter) interaction is -0.359 (SE 0.052). The authors say the DST interaction for the fixing hour is "weak before the launch and roughly three times larger after it (interaction -0.13 versus -0.40; pooled difference p < 0.001)", persists beyond the April 2024 halving, and replicates on a second exchange. Intro cites Mueller (2024): no robust return anomalies across ~500 coins, but trading volume is reliably lower at weekends (I did not read Mueller directly).
- **S2:** Binance BTC spot, 8,760 hourly bars, 2025-12-03 to 2026-12-02, 100% coverage. Headline: "No statistically confirmed hourly pattern for BTC in this window." Session windows (8h blocks, overlaps counted in each): Tokyo 00:00-08:00 UTC median return +0.013%, volatility 1.007%, 29.4% of daily volume; London 08:00-16:00 median -0.014%, volatility 1.473%, 38.7%; New York 13:00-21:00 median -0.017%, volatility 1.586%, 42.1%. For the 21:00/22:00/23:00 UTC hours (the Vojtko window) the BTC row shows +0.002% / -0.010% / +0.008% (I read these as the page's per-hour return statistic; none flagged significant). This is a recent, roughly out-of-sample look at the older 21-23 UTC claim and it does not reproduce it.
- **S4:** Daily range-based variance, BTC/ETH/XRP vs S&P 500, gold, a Treasury ETF, 2017-2026. A common weekend-crypto-volatility factor has weak predictive content for Monday variance before 2024 and significant content afterwards: +1 standard deviation in the factor is associated with 27-54% higher fitted Monday variance; out-of-sample QLIKE loss falls 11-22% (evidence varies by market). Estimated structural break in late 2023. Authors say the mechanism is unresolved (ETF-flow interactions do not explain it). This is about volatility spill-over into traditional markets on Monday, not about BTC return direction.
- **S5:** Binance perpetuals (BTC, ETH, XRP, SOL, DOGE, ADA), 2021-01-01 to 2024-10-31: trading activity and absolute returns spike at the top of each hour and, smaller, at :15/:30/:45; trade-size "roundness" falls there, consistent with algorithmic order flow. Order imbalance at quarter-hour openings forecasts 4-12h returns (weaker at finer marks) and the result is unchanged when the three quarter-hours coinciding with funding settlement are dropped (Appendix A.7: "essentially unchanged"). Preprint. The paper's own out-of-sample cost table (Lag+TI28 forecast of the first-10-second quarter-hour return, walk-forward July 1, 2021 to October 31, 2024) gives a gross edge of 0.375 bps per trade for BTC and a six-asset mean of 0.510 bps, against a 5.0 bps standard-tier taker fee and 2.0 bps maker fee on Binance USDT-margined perps (a round trip pays two fees). The authors write that the average gross of about 0.5 bps "is roughly one-tenth of a single taker fee" and should be read as an execution input, not a standalone strategy. This is a 10-second effect on perps, not a hand-tradable spot rule. The thanks line acknowledges Wade Kimbrough for "an independent data validation and replication study"; that is an acknowledgment only, not a published replication I read.
- **S6:** 427 CME weekends (Dec 2017 to May 2026), measured on Binance BTCUSDT hourly bars at CME close/open times: 55% of gaps filled within a day, 80% within a week, 89% within a month, 97% by the check date. But a made-up "mirror" level the same distance from the reopen but on the other side was reached 65% / 83% / 90% / 99% of the time. Race test: gap level reached first 161 times, mirror level first 231 times, 35 same-hour; gap won 41% of decided races (a coin gives 50%). Median weekend moved BTC 1.2%; 186 of 427 gaps were under 1%. Only the 3-5% gap band beat the mirror (n=56; gap first 33 vs 23; filled within a week 71% vs 52%). Split at March 2022: gap won 90 / lost 106 before, won 71 / lost 125 after. Unfilled gaps are mostly "gap up" levels far below today's price (13 of 14 open gaps are below the current price).


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0085.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: research write-up only, no trade log.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0085.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the CME weekend gap idea has a research write-up (`raw/research/2026-12-03-timing-time-of-day-sessions.md`) and no trade log.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-timing-time-of-day-sessions.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 8 line(s): L21, L45, L47, L161, L172, L174 (+2 more); e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L30; e.g. “/ 20 / M-0085-T2 / M-0085 / CME weekend gap / tested / single cell (Researcher label kept: M-0085-T2); T2: non” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L25; e.g. “- M-0085 CME weekend gap (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-EVENT.md` | mentions 1 line(s): L12; e.g. “### M-0085-T2 (parent M-0085 CME weekend gap)” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L26, L28; e.g. “### CME weekend gap” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L664; e.g. “- **Hour-of-day, CME gap and funding windows** — [SwoleCharts hour table](https://swolecharts.com/seasonality/” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L32; e.g. “/ 20 / M-0085-T2 / M-0085 / CME weekend gap / tested / single cell (Researcher label kept: M-0085-T2); T2: non” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L27; e.g. “- M-0085 CME weekend gap (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-EVENT.md` | mentions 1 line(s): L14; e.g. “### M-0085-T2 (parent M-0085 CME weekend gap)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 4 line(s): L205, L480, L481, L1208; e.g. “/ [C-24](#c-24) / CURRENT / Dec 4, 2026 / Timing / The CME weekend-gap idea is done: the gap-fill rule lost to” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L131, L634; e.g. “/ M-0085 / CME weekend gap / tested / The gap-fill rule lost to a mirror-level placebo (gap level first in 161” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L32; e.g. “/ 20 / M-0085-T2 / M-0085 / CME weekend gap / tested / single cell (Researcher label kept: M-0085-T2); T2: non” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L27; e.g. “- M-0085 CME weekend gap (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-EVENT.md` | mentions 1 line(s): L14; e.g. “### M-0085-T2 (parent M-0085 CME weekend gap)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L152; e.g. “/ M-0085 / CME weekend gap / tested / tested, but its own harness reports per-trade returns / pooled statistic” |

Trail size: 18 items. FINDINGS.md conclusion IDs mentioning this method: C-24.

By type: Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×2; PREREG / plan ×3; Research note ×1; Results ×1; SOURCES.md line ×1; Study file ×8.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
