# M-0027 FractalWave-length cycle windows

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **tested**

## CFO's note

This is the same cycle idea tuned to shorter 9–19 day waves, closer to lengths used by Winter’s FractalWave service, with a 5% stop. The idea is that those particular cycle lengths might fit crypto better than longer windows. One version had enough trades and did not pass (small losses after fees in both stretches). The pickier “phi” version barely traded at all (zero trades in the first stretch and one in the later), so it could not be judged. This hasn't worked in the version we could measure.

| Field | Detail |
|---|---|
| Also known as | WINTER-2 C; W2-C-FW-STRONG; W2-C-FW-PHI; short 9-19 day cycle windows |
| What it is | The same cycle method tuned to the 9–19 day cycles Winter's FractalWave service uses (roughly 40–90 day windows), with a 5% stop and a 3% projected-move filter. |
| Where the idea came from | FractalWave sample-signal lengths, the main untested difference from WINTER-CYCLE's longer windows. |
| Suggested by | the Owner, Dec 5, 2026, asking to try all five untested Winter readings |
| Pre-registered / locked | PREREG c854a44bad08 logged Dec 5, 2026 12:22 PM MST; CODE LOCK 67f5dcf0; guard passed (review 23af8ccf); backtest only |
| Run dates | Train 13:34-13:53 MST, holdout once 13:56-14:16 MST, final 14:20 MST; results.md written 2:22 PM MST Dec 5, 2026 (sha 3909ff208d1a...); WINTER-2 RUN COMPLETE logged 2:22 PM MST Dec 5, 2026 (PREREG c854a44bad08, CODE LOCK 67f5dcf0, DSR N = 371 on holdout) |
| PREREG file(s) | backtests/2026-12-05-winter-2/PREREG.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** UNDERPOWERED-BY-COUNT: FW-STRONG 102 / 240 trades (passes the n >= 100 count); FW-PHI 0 / 1 (INSUFFICIENT SAMPLE)
- **In plain words:** This hasn't worked, and one variant could not be judged. W2-C-FW-STRONG: FAIL (Block A 102 trades, mean net -0.00125, cluster t -0.97; Block B 240 trades, mean net -0.00143, t -1.39; Kraken pass/fail cost row). W2-C-FW-PHI: INSUFFICIENT SAMPLE, no verdict (Block A 0 trades, Block B 1 trade, mean -0.00656; n < 100). SCREEN / information-only (SURVIVORSHIP: 2026 coin list; Block A mixed); not eligible for paper. Source: backtests/2026-12-05-winter-2/results.md.
- **On disk now (backtests/2026-12-05-winter-2):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-05-winter-2/results.md; backtests/2026-12-05-winter-2/results-train.json; backtests/2026-12-05-winter-2/results-holdout.json; backtests/2026-12-05-winter-2/results.json; backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-05-winter-2/PREREG.md</summary>

**PREREG.md › 1. Labels; what a result may be called**

- Power labels from Appendix A (sec 12): UNDERPOWERED-BY-COUNT, AT-RISK, OK-BY-COUNT. Expected UNDERPOWERED: W2-C-FW-PHI (null phi-pair rate about 0 at W 40-90, sec 3c) and W2-E-COMP-4h. They still run; their results are labelled UNDERPOWERED.

**PREREG.md › 3. Variants (Holm family m = 10)**

| # | variant | idea | unit | rule (short) |
|---|---|---|---|---|
| 5 | W2-C-FW-STRONG | C | trade (1d) | windows 40-90 d, strong dominant cycle 9-19 d, turning up, 3% filter, hold one full cycle, 5% stop |
| 6 | W2-C-FW-PHI | C | trade (1d) | W2-C-FW-STRONG + phi pair in the firing window |

**PREREG.md › 3. Variants (Holm family m = 10) › 3c. W2-C-FW-STRONG and W2-C-FW-PHI (idea C, daily bars)**

- Synthetic null rates (null_tables_w2.json): strong dominant cycle with period 9-19 d per window: W40 0.01195, W50 0.0195, W60 0.0216, W70 0.03005, W80 0.03015, W90 0.04665; with a phi pair: W40 0.0, W50 0.0, W60 0.0, W70 5e-05, W80 5e-05, W90 5e-05. W2-C-FW-PHI is therefore expected UNDERPOWERED-BY-COUNT.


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
| W2-C-FW-PHI, M-0027 | $1,000.00 / $995.00 / $995.00 / $995.00 | $1,000.00 / $993.44 / $993.44 / $993.44 | $1,000.00 / $994.96 / $994.96 / $994.96 | $1,000.00 / $993.44 / $993.44 / $993.44 | $1,000.00 / $993.25 / $993.25 / $993.25 | $1,000.00 / $993.05 / $993.05 / $993.05 | $1,000.00 / $992.66 / $992.66 / $992.66 | $1,000.00 / $994.32 / $994.32 / $994.32 | $1,000.00 / $994.22 / $994.22 / $994.22 | $1,000.00 / $994.02 / $994.02 / $994.02 |
| W2-C-FW-STRONG, M-0027 | $934.68 / $983.02 / $997.12 / $1,079.61 | $776.69 / $670.13 / $594.49 / $599.65 | $930.86 / $975.50 / $987.40 / $1,068.01 | $781.99 / $682.19 / $608.54 / $615.58 | $762.90 / $644.59 / $559.96 / $557.57 | $743.81 / $606.98 / $511.39 / $499.57 | $705.64 / $531.78 / $414.24 / $383.56 | $867.88 / $851.40 / $827.11 / $876.60 | $858.33 / $832.60 / $802.83 / $847.60 | $839.25 / $795.00 / $754.25 / $789.59 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md`.

| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| W2-C-FW-STRONG | rule | $776.69 | $670.13 | $594.49 | $599.65 |
| W2-C-FW-STRONG | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| W2-C-FW-STRONG | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |
| W2-C-FW-PHI | rule | $1,000.00 | $993.44 | $993.44 | $993.44 |
| W2-C-FW-PHI | B&H BTC | $501.81 | $634.90 | $933.32 | $59,554.13 |
| W2-C-FW-PHI | B&H ETH | $461.18 | $364.38 | $343.72 | $210,205.16 |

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
| 2026-12-05 10:58 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L117` | 2026-12-05 10:58 MST — Pacing hold removed (the Owner) |
| 2026-12-05 12:14 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L122` | 2026-12-05 12:14 MST — WINTER-2 approved (the Owner) [logged 13:14] |
| ~2026-12-05 12:19 | Code lock / hashes | `backtests/2026-12-05-winter-2/prereg/WINTER-CYCLE-COPY-SHAS.txt` |  |
| ~2026-12-05 12:22 | PREREG / plan | `backtests/2026-12-05-winter-2/PREREG.md` | listed in the catalog (prereg_path); mentions 6 line(s): L7, L19, L43, L44, L62, L68; e.g. “- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (sha256 e85ea79990313fedf7bb26e298” |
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
| ~2026-12-05 13:12 | Review packet for Overseer 3 | `backtests/2026-12-05-winter-2/REVIEW-PACKET-for-O3.md` | mentions 3 line(s): L20, L31, L32; e.g. “- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (e85ea799...), sec 4 short list A-” |
| 2026-12-05 13:32 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L272` | winter-2 clearance: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY; PREREG prefix c854a44bad08; review sha prefix 23af8ccfdb220ec1; CODE LOCK 67f5dc (sha 23af8ccfdb22) |
| 2026-12-05 13:33 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L273` | winter-2 clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, conditions C1–C7 of the review accepted as binding (R:R-NON-COMPLIANT SCREEN labels; DCA-PHASE/F (sha 23af8ccfdb22) |
| ~2026-12-05 13:53 | Results | `backtests/2026-12-05-winter-2/results-train.json` | listed in the catalog (results_path) |
| ~2026-12-05 13:53 | Study folder (grouped) | `backtests/2026-12-05-winter-2/results/` | 60 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:56 | Holdout lock | `backtests/2026-12-05-winter-2/results-holdout.LOCK` |  |
| ~2026-12-05 14:16 | Results | `backtests/2026-12-05-winter-2/results-holdout.json` | listed in the catalog (results_path) |
| ~2026-12-05 14:20 | Study folder (grouped) | `backtests/2026-12-05-winter-2/logs/` | 16 files (code, logs, data, results csv, charts) |
| ~2026-12-05 14:20 | Results | `backtests/2026-12-05-winter-2/results.json` | listed in the catalog (results_path) |
| ~2026-12-05 14:22 | Amendment / addendum | `backtests/2026-12-05-winter-2/report/addendum.md` | mentions 15 line(s): L17, L18, L27, L28, L60, L61 (+9 more); e.g. “/ train / W2-C-FW-STRONG / 102 / 0.2255 / -0.1278 / -0.1969 / -0.34 / -0.97 (40) / R:R-NON-COMPLIANT SCREEN /” |
| ~2026-12-05 14:22 | Amendment / addendum | `backtests/2026-12-05-winter-2/report/build_addendum.py` |  |
| ~2026-12-05 14:22 | Results | `backtests/2026-12-05-winter-2/results.md` | listed in the catalog (results_path); mentions 27 line(s): L12, L13, L32, L33, L34, L35 (+21 more); e.g. “/ W2-C-FW-STRONG / UNDERPOWERED-BY-COUNT / 102 / -0.00125 / -0.97 / 240 / -0.00143 / -1.39 / FAIL /” |
| 2026-12-05 14:22 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L300` | winter-2 RUN COMPLETE (train 13:34-13:53 MST, holdout once 13:56-14:16 MST, final 14:20 MST; guard passed with --review 23af8ccf; DSR N = 359 train, 371 holdout and final (sha 3909ff208d1a) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-technical-analysis-strategies.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 4 line(s): L71, L72, L118, L119; e.g. “/ W2-C-FW-STRONG (M-0027) / $776.69 / $501.81 / $670.13 / $634.90 / $594.49 / $933.32 / $599.65 / $59,554.13 /” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L332; e.g. “- **WINTER-2 set (Dec 5, 2026)** — D. Winter ideas via the Dec 5 review (references/2026-12-05-d-winter-fra” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 4 line(s): L67, L259, L477, L478; e.g. “/ M-0027 / FractalWave-length cycle windows / tested; UNDERPOWERED-BY-COUNT: FW-STRONG 102 / 240 trades (passe” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L81; e.g. “- **M-0027 FractalWave-length cycle windows**: What-if $1,000 (W2-C-FW-STRONG, 1y/2.5y/5y/10y): rule $776.69/$” |

Trail size: 35 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×3; Appendix A (counts) ×1; Code lock / hashes ×2; Decision (Lead Brain / the Owner ruling) ×2; Holdout lock ×1; Idea / reference note ×1; Overseer review / clearance ×1; PREREG / plan ×1; PREREG-LOG: Appendix A ×1; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×1; PREREG-LOG: clearance ×2; PREREG-LOG: run complete ×1; README ×1; Results ×5; Review packet for Overseer 3 ×1; SOURCES.md line ×1; Study file ×4; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
