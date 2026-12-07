# M-0009 Cycle-phase DCA filter

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This keeps the same monthly budget as buying on the 1st, but inside a one-week window it tries to buy on the first day a rebuilt Winter price cycle is turning up, or on the last day of the window if that never happens. The idea is that a cycle “turn up” might be a slightly better moment than a fixed calendar day. In our test it did not beat the plain monthly buy in either the earlier or the later stretch. This hasn't worked so far as a timing filter on top of monthly buying.

| Field | Detail |
|---|---|
| Also known as | WINTER-2 A; W2-A-DCA-PHASE; cycle-timed monthly buy |
| What it is | Keep the same monthly budget as M1, but within a one-week window each month buy on the first day the rebuilt Winter cycle is turning up; otherwise buy on the last day of the window. |
| Where the idea came from | D. Winter cycle method used as a DCA timing filter vs M1/M2/C3, from the Dec 5 fractal-economics review. |
| Suggested by | the Owner, Dec 5, 2026, asking to try all five untested Winter readings |
| Pre-registered / locked | PREREG c854a44bad08 logged Dec 5, 2026 12:22 PM MST; CODE LOCK 67f5dcf0; guard passed (review 23af8ccf); backtest only |
| Run dates | Train 13:34-13:53 MST, holdout once 13:56-14:16 MST, final 14:20 MST; results.md written 2:22 PM MST Dec 5, 2026 (sha 3909ff208d1a...); WINTER-2 RUN COMPLETE logged 2:22 PM MST Dec 5, 2026 (PREREG c854a44bad08, CODE LOCK 67f5dcf0, DSR N = 371 on holdout) |
| PREREG file(s) | backtests/2026-12-05-winter-2/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** OK-BY-COUNT (784 / 870 paired buys; both blocks n >= 100)
- **In plain words:** This hasn't worked. W2-A-DCA-PHASE: FAIL. Block A (2017-01..2023-12): 784 paired buys, mean ln(P_M1 / P_X) -0.01389, month-cluster t -1.60. Block B (2024-01..2026-11): 870, mean -0.00089, t -0.08. Needs t > 3 and DSR >= 0.95; neither met (holdout DSR 0.0867, Holm p 1.0000). Phase-timed buying did not beat the plain monthly buy (M1). SCREEN / information-only (SURVIVORSHIP: 2026 coin list; Block A mixed); not eligible for paper. Source: backtests/2026-12-05-winter-2/results.md.
- **On disk now (backtests/2026-12-05-winter-2):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-05-winter-2/results.md; backtests/2026-12-05-winter-2/results-train.json; backtests/2026-12-05-winter-2/results-holdout.json; backtests/2026-12-05-winter-2/results.json; backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-05-winter-2/PREREG.md</summary>

**PREREG.md › 3. Variants (Holm family m = 10)**

| # | variant | idea | unit | rule (short) |
|---|---|---|---|---|
| 0 | W2-A-DCA-PHASE | A | paired monthly buy vs M1 | first UTC day d in 1..7 whose 200-day rebuilt wave is turning up; else day 7 |


</details>

## Fees: before and after, five cheapest venues

Source: `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 5 methods, so its rows are keyed by strategy cell, not by method ID.

Venues ranked by fee (as written in that file):

| Rank among jurisdiction-usable venues | Venue | Taker fee used | Maker fee (not used) | Tier | Fee source and date | the Owner's jurisdiction |
|---|---|---:|---:|---|---|---|
| 1 | Binance.US Advanced (status per owner) | 0.020% | 0.000% | all VIP levels below $500M; other pairs | binance.us/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 2 | Kraken Pro (pass/fail venue) | 0.800% | 0.400% | Tier 1 ($0+ spot) | kraken.com/pro/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 3 | Coinbase Advanced | 0.900% | 0.500% | Intro ($0+) | coinbase.com/advanced-fees saved page of 2026-12-04 23:28 MST (not readable today) | yes (from the team fees study; no jurisdiction list found) |
| 4 | Fidelity Crypto | 1.000% | 1.000% | single rate, 1% buy and sell | team catalog entry 2026-12-04 (page returned HTTP 400 today) | yes (official list) |
| 5 | Gemini ActiveTrader | 1.200% | 0.600% | lowest tier (>= $0) | gemini.com ActiveTrader schedule, fetched 2026-12-06 16:27 MST | yes (official list) |
| not ranked: the Owner's jurisdiction not confirmed | OKX US | 0.350% | 0.200% | Regular tier | team catalog entry 2026-12-04 (page has no figures in HTML) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Bitstamp USA | 0.400% | 0.300% | base tier (schedule valid from 2026-12-01) | team catalog entry 2026-12-04 (browser check today) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Crypto.com Exchange | 0.500% | 0.250% | base tier | team ranking file 2026-12-05 (page has no figures in HTML) | app confirmed; Exchange product NOT CONFIRMED |

Values are what a starting $1,000 would be worth, 1 year / 2.5 years / 5 years / 10 years, before fees and after fees on each venue:

| Strategy / asset | Before fees | After fees (Kraken-primary: 0.80% + measured spread) | Binance.US Advanced (0.020%) (status per owner) | Kraken Pro (0.800%) | Coinbase Advanced (0.900%) | Fidelity Crypto (1.000%) | Gemini ActiveTrader (1.200%) | OKX US (0.350%) [jurisdiction not confirmed] | Bitstamp USA (0.400%) [jurisdiction not confirmed] | Crypto.com Exchange (0.500%) [jurisdiction not confirmed] |
|---|---|---|---|---|---|---|---|---|---|---|
| W2-A-DCA-PHASE, BTC | $625.03 / $576.27 / $1,052.93 / $5,214.89 | $611.70 / $563.35 / $1,036.06 / $5,163.54 | $624.70 / $575.96 / $1,052.52 / $5,213.65 | $612.16 / $563.79 / $1,036.63 / $5,165.30 | $610.55 / $562.23 / $1,034.60 / $5,159.10 | $608.94 / $560.67 / $1,032.56 / $5,152.90 | $605.72 / $557.55 / $1,028.49 / $5,140.50 | $619.40 / $570.81 / $1,045.80 / $5,193.19 | $618.59 / $570.03 / $1,044.78 / $5,190.09 | $616.98 / $568.47 / $1,042.74 / $5,183.89 |
| W2-A-DCA-PHASE, ETH | $655.74 / $584.68 / $658.76 / $5,703.18 | $642.41 / $571.92 / $645.41 / $5,648.82 | $655.42 / $584.36 / $658.43 / $5,701.84 | $642.63 / $572.13 / $645.62 / $5,649.68 | $640.99 / $570.56 / $643.98 / $5,642.99 | $639.35 / $568.99 / $642.34 / $5,636.31 | $636.07 / $565.85 / $639.05 / $5,622.93 | $650.00 / $579.19 / $653.01 / $5,679.77 | $649.18 / $578.40 / $652.19 / $5,676.43 | $647.55 / $576.83 / $650.55 / $5,669.74 |
| W2-A-DCA-PHASE, SOL | $669.00 / $500.17 / $1,145.48 / $1,145.48 | $655.53 / $488.08 / $1,128.13 / $1,128.13 | $668.67 / $499.87 / $1,145.05 / $1,145.05 | $655.78 / $488.30 / $1,128.44 / $1,128.44 | $654.13 / $486.81 / $1,126.32 / $1,126.32 | $652.47 / $485.33 / $1,124.19 / $1,124.19 | $649.17 / $482.36 / $1,119.93 / $1,119.93 | $663.22 / $494.97 / $1,138.03 / $1,138.03 | $662.39 / $494.23 / $1,136.96 / $1,136.96 | $660.74 / $492.75 / $1,134.83 / $1,134.83 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| BTC | rule | $611.70 | $563.35 | $1,036.06 | $5,163.54 |
| BTC | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| ETH | rule | $642.41 | $571.92 | $645.41 | $5,648.82 |
| ETH | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-05-winter-2/results.md`, section "Market conditions (Rising / Sideways / Falling), DESCRIPTIVE ONLY" (descriptive only; quoted as written). Set-wide: this study folder serves several methods.


Rule: findings/market-regimes/REGIME-RULE.md View 1 (own coin, close(D-1)/close(D-91) - 1, +-15%). Train + holdout together; per-block tables are in results.json. Never changes a verdict. Trading: mean return per trade on its own size. DCA: each buy held to the block-end sale (gross / after Kraken fees). Cells under 30 trades: too few to judge. Chart: <brain-root>/findings/market-regimes/charts/winter-2_regime_split.png

| variant | Rising n | Rising gross | Rising net | Sideways n | Sideways gross | Sideways net | Falling n | Falling gross | Falling net | Unlabeled n | sums to total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W2-A-DCA-PHASE | 530 | 1.0012 | 0.9685 | 458 | 0.7895 | 0.7603 | 663 | 0.6238 | 0.5973 | 3 | True |
| W2-B-FIBGAP-13 | 1260 | 0.9886 | 0.9561 | 1047 | 0.7980 | 0.7686 | 1560 | 0.6650 | 0.6379 | 7 | True |
| W2-B-FIBGAP-21 | 759 | 0.9225 | 0.8911 | 622 | 1.0619 | 1.0283 | 1014 | 0.6129 | 0.5865 | 5 | True |
| W2-B-FIBGAP-34 | 490 | 1.0777 | 1.0438 | 396 | 0.9271 | 0.8957 | 593 | 0.7454 | 0.7169 | 2 | True |
| W2-B-FIBGAP-55 | 286 | 1.4776 | 1.4372 | 262 | 0.2441 | 0.2238 | 359 | 1.1700 | 1.1346 | 1 | True |
| W2-C-FW-STRONG | 134 | 0.0051 | -0.0116 | 81 | 0.0111 | -0.0055 | 127 | -0.0049 | -0.0214 | 0 | True |
| W2-C-FW-PHI | 0 | - | - | 0 | - | - | 1 | too few to judge | too few to judge | 0 | True |
| W2-D-RANK-TOP3 | 213 | 0.0157 | -0.0009 | 133 | 0.0164 | -0.0002 | 247 | -0.0076 | -0.0240 | 0 | True |
| W2-D-RANK-TOP5 | 244 | -0.0072 | -0.0236 | 168 | 0.0083 | -0.0083 | 321 | -0.0091 | -0.0255 | 0 | True |
| W2-E-COMP-4h | 16 | too few to judge | too few to judge | 6 | too few to judge | too few to judge | 11 | too few to judge | too few to judge | 1 | True |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-winter-2/prereg/AMENDMENT-1-2026-12-05-REGIME-SPLIT.md` |  |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-winter-2-review.md` | mentions 1 line(s): L58; e.g. “- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md, sha e85ea799...359d3, unchanged f” |
| 2026-12-05 | Overseer review / clearance | `references/2026-12-05-d-winter-fractal-economics-review.md` | listed in the catalog (research_path); mentions 1 line(s): L89; e.g. “1. A (cycle-phase DCA filter vs M1): fits DCA, low hindsight risk, about 120 buys per coin.” |
| 2026-12-05 10:58 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L117` | 2026-12-05 10:58 MST — Pacing hold removed (the Owner) |
| 2026-12-05 12:14 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L122` | 2026-12-05 12:14 MST — WINTER-2 approved (the Owner) [logged 13:14] |
| ~2026-12-05 12:19 | Code lock / hashes | `backtests/2026-12-05-winter-2/prereg/WINTER-CYCLE-COPY-SHAS.txt` |  |
| ~2026-12-05 12:22 | PREREG / plan | `backtests/2026-12-05-winter-2/PREREG.md` | listed in the catalog (prereg_path); mentions 3 line(s): L7, L38, L49; e.g. “- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (sha256 e85ea79990313fedf7bb26e298” |
| 2026-12-05 12:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L258` | winter-2 PREREG (WINTER-2: 10 variants from the Owner's five Winter ideas A-E, Holm m = 10, DSR N_CUM 340 raise-only, power threshold 240 trading / 100+100 DCA pairs, SPLIT 202 (sha c854a44bad08) |
| ~2026-12-05 12:55 | Study folder (grouped) | `backtests/2026-12-05-winter-2/code/` | 17 files (code, logs, data, results csv, charts) |
| ~2026-12-05 12:57 | Study file | `backtests/2026-12-05-winter-2/prereg/lock_w2.sh` |  |
| 2026-12-05 12:57 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L260` | winter-2 AMENDMENT 1 (descriptive only: per-trade output file every run + market-conditions split Rising / Sideways / Falling per findings/market-regimes/REGIME-RULE.md,  (sha 1bfccdebf069) |
| ~2026-12-05 13:09 | Study folder (grouped) | `backtests/2026-12-05-winter-2/selftest/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:11 | Appendix A (counts) | `backtests/2026-12-05-winter-2/APPENDIX-A-counts.json` |  |
| ~2026-12-05 13:11 | Code lock / hashes | `backtests/2026-12-05-winter-2/prereg/CODE-HASHES.sha256` |  |
| 2026-12-05 13:11 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L265` | winter-2 CODE LOCK (18 files chmod 444: 6 byte-identical winter-cycle copies + 11 new code files incl. w2_regime.py (Amendment 1) + selftest-results.json) after synthetic (sha 67f5dcf0185d) |
| 2026-12-05 13:11 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L266` | winter-2 APPENDIX A: Block A counts only (no return, P&L, stop outcome or g), power flags (trading 240; DCA 100 Block A pairs + 100 Block B calendar pairs) (sha 393d9f13146a) |
| ~2026-12-05 13:12 | README | `backtests/2026-12-05-winter-2/README.md` |  |
| ~2026-12-05 13:12 | Review packet for Overseer 3 | `backtests/2026-12-05-winter-2/REVIEW-PACKET-for-O3.md` | mentions 2 line(s): L20, L26; e.g. “- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (e85ea799...), sec 4 short list A-” |
| 2026-12-05 13:32 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L272` | winter-2 clearance: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY; PREREG prefix c854a44bad08; review sha prefix 23af8ccfdb220ec1; CODE LOCK 67f5dc (sha 23af8ccfdb22) |
| 2026-12-05 13:33 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L273` | winter-2 clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, conditions C1–C7 of the review accepted as binding (R:R-NON-COMPLIANT SCREEN labels; DCA-PHASE/F (sha 23af8ccfdb22) |
| ~2026-12-05 13:53 | Results | `backtests/2026-12-05-winter-2/results-train.json` | listed in the catalog (results_path) |
| ~2026-12-05 13:53 | Study folder (grouped) | `backtests/2026-12-05-winter-2/results/` | 60 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:56 | Holdout lock | `backtests/2026-12-05-winter-2/results-holdout.LOCK` |  |
| ~2026-12-05 14:16 | Results | `backtests/2026-12-05-winter-2/results-holdout.json` | listed in the catalog (results_path) |
| ~2026-12-05 14:20 | Study folder (grouped) | `backtests/2026-12-05-winter-2/logs/` | 16 files (code, logs, data, results csv, charts) |
| ~2026-12-05 14:20 | Results | `backtests/2026-12-05-winter-2/results.json` | listed in the catalog (results_path) |
| ~2026-12-05 14:22 | Amendment / addendum | `backtests/2026-12-05-winter-2/report/addendum.md` | mentions 9 line(s): L12, L22, L37, L42, L55, L65 (+3 more); e.g. “/ train / W2-A-DCA-PHASE / 784 / 0.3776 / 2.1042 / -0.9114 / 0.297 (monthly) / -1.60 (84) / DCA TIMING STUDY /” |
| ~2026-12-05 14:22 | Amendment / addendum | `backtests/2026-12-05-winter-2/report/build_addendum.py` |  |
| ~2026-12-05 14:22 | Results | `backtests/2026-12-05-winter-2/results.md` | listed in the catalog (results_path); mentions 15 line(s): L7, L22, L23, L45, L58, L124 (+9 more); e.g. “/ W2-A-DCA-PHASE / OK-BY-COUNT / 784 / -0.01389 / -1.60 / 870 / -0.00089 / -0.08 / FAIL /” |
| 2026-12-05 14:22 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L300` | winter-2 RUN COMPLETE (train 13:34-13:53 MST, holdout once 13:56-14:16 MST, final 14:20 MST; guard passed with --review 23af8ccf; DSR N = 359 train, 371 holdout and final (sha 3909ff208d1a) |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 6 line(s): L38, L49, L60, L103, L104, L105; e.g. “/ W2-A-DCA-PHASE (M-0009) / Bitcoin / $611.70 / $501.81 / $563.35 / $634.90 / $1,036.06 / $933.32 / $5,163.54 ” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | listed in the catalog (research_path); mentions 1 line(s): L332; e.g. “- **WINTER-2 set (Dec 5, 2026)** — D. Winter ideas via the Dec 5 review (references/2026-12-05-d-winter-fra” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 5 line(s): L38, L257, L462, L463, L464; e.g. “/ M-0009 / Cycle-phase DCA filter / tested; OK-BY-COUNT (784 / 870 paired buys; both blocks n >= 100) / This h” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L79; e.g. “- **M-0009 Cycle-phase DCA filter**: What-if $1,000 (BTC, 1y/2.5y/5y/10y): rule $611.70/$563.35/$1,036.06/$5,1” |

Trail size: 34 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×3; Appendix A (counts) ×1; Code lock / hashes ×2; Decision (Lead Brain / the Owner ruling) ×2; Holdout lock ×1; Overseer review / clearance ×2; PREREG / plan ×1; PREREG-LOG: Appendix A ×1; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×1; PREREG-LOG: clearance ×2; PREREG-LOG: run complete ×1; README ×1; Results ×5; Review packet for Overseer 3 ×1; SOURCES.md line ×1; Study file ×3; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
