# M-0108 Anchored Fibonacci day counts (descriptive only)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **descriptive only**

## CFO's note

This would count the number of days since chosen anchor dates in Fibonacci numbers, as a descriptive calendar, and it was never meant to place trades. The idea is that those special day counts might cluster around turning points. It was filed as descriptive only inside the Winter-2 test plan and has not been run, so no numbers exist yet. It hasn't been tested as a trading rule, and it is not supposed to be one under that plan.

| Field | Detail |
|---|---|
| Also known as | WINTER-2 section 3f; anchored day counts |
| What it is | Descriptive table of days since anchor points counted in Fibonacci numbers, reported inside the WINTER-2 set; never traded and never part of its Holm family. |
| Where the idea came from | WINTER-2 PREREG section 3f. |
| Suggested by | the Owner, Dec 5, 2026 (the five Winter ideas) |
| Pre-registered / locked | PREREG locked, logged Dec 5, 2026 12:22 PM MST (sha c854a44bad08...); no CODE LOCK, Overseer 3 or Lead Brain clearance rows yet (NOT CLEARED) |
| Run dates | not run yet |
| PREREG file(s) | backtests/2026-12-05-winter-2/PREREG.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not applicable (descriptive)
- **In plain words:** Not run. The PREREG says anchored Fibonacci day counts are DESCRIPTIVE ONLY; no numbers exist yet.
- **On disk now (backtests/2026-12-05-winter-2):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** not in files (no results yet)
- **Charts:** not in files
- **Related methods / re-tests:** [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/2026-12-05-winter-2/PREREG.md</summary>

**PREREG.md › 0. Inputs and authority**

- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (sha256 e85ea79990313fedf7bb26e298d4c891401c472aaf5d396dfa203675806359d3 at 12:19 MST), section 4 short list (A cycle-phase DCA filter, B Fibonacci-gap DCA, C FractalWave-length windows, D cross-coin harmonic ranking, E phi-damped compression run) and section 3 (their descriptions); anchored Fibonacci day counts (section 3, "Other") are DESCRIPTIVE ONLY here.

**PREREG.md › 1. Labels; what a result may be called**

- Descriptive only (no gate, no Holm, no DSR, never a verdict): anchored Fibonacci day counts (sec 3f), every book-level DCA dollar figure, the 2022-2027 and 2026 windows, BUS rows, maker and gross rows.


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

The per-venue value rows for this set are in `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md` (rows are keyed by strategy cell, none carries this method's ID or alias).

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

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
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-winter-2-review.md` | mentions 2 line(s): L27, L58; e.g. “- FIBGAP: a pure calendar schedule from A0 = 2017-01-01 00:00 UTC. It reads no data and has no pivot anchor. T” |
| 2026-12-05 | Overseer review / clearance | `references/2026-12-05-d-winter-fractal-economics-review.md` | mentions 1 line(s): L85; e.g. “- **Anchored Fibonacci day counts from major tops/bottoms or halvings** (21, 34, 55, 89, 144, 233, 377 days): ” |
| 2026-12-05 10:58 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L117` | 2026-12-05 10:58 MST — Pacing hold removed (the Owner) |
| 2026-12-05 12:14 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L122` | 2026-12-05 12:14 MST — WINTER-2 approved (the Owner) [logged 13:14] |
| ~2026-12-05 12:19 | Code lock / hashes | `backtests/2026-12-05-winter-2/prereg/WINTER-CYCLE-COPY-SHAS.txt` |  |
| ~2026-12-05 12:22 | PREREG / plan | `backtests/2026-12-05-winter-2/PREREG.md` | listed in the catalog (prereg_path); mentions 3 line(s): L7, L21, L84; e.g. “- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (sha256 e85ea79990313fedf7bb26e298” |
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
| ~2026-12-05 13:12 | Review packet for Overseer 3 | `backtests/2026-12-05-winter-2/REVIEW-PACKET-for-O3.md` | mentions 3 line(s): L20, L36, L63; e.g. “- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (e85ea799...), sec 4 short list A-” |
| 2026-12-05 13:32 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L272` | winter-2 clearance: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY; PREREG prefix c854a44bad08; review sha prefix 23af8ccfdb220ec1; CODE LOCK 67f5dc (sha 23af8ccfdb22) |
| 2026-12-05 13:33 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L273` | winter-2 clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, conditions C1–C7 of the review accepted as binding (R:R-NON-COMPLIANT SCREEN labels; DCA-PHASE/F (sha 23af8ccfdb22) |
| ~2026-12-05 13:53 | Results | `backtests/2026-12-05-winter-2/results-train.json` |  |
| ~2026-12-05 13:53 | Study folder (grouped) | `backtests/2026-12-05-winter-2/results/` | 60 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:56 | Holdout lock | `backtests/2026-12-05-winter-2/results-holdout.LOCK` |  |
| ~2026-12-05 14:16 | Results | `backtests/2026-12-05-winter-2/results-holdout.json` |  |
| ~2026-12-05 14:20 | Study folder (grouped) | `backtests/2026-12-05-winter-2/logs/` | 16 files (code, logs, data, results csv, charts) |
| ~2026-12-05 14:20 | Results | `backtests/2026-12-05-winter-2/results.json` |  |
| ~2026-12-05 14:22 | Amendment / addendum | `backtests/2026-12-05-winter-2/report/addendum.md` |  |
| ~2026-12-05 14:22 | Amendment / addendum | `backtests/2026-12-05-winter-2/report/build_addendum.py` |  |
| ~2026-12-05 14:22 | Results | `backtests/2026-12-05-winter-2/results.md` | mentions 1 line(s): L135; e.g. “## Anchored Fibonacci day counts (DESCRIPTIVE ONLY)” |
| 2026-12-05 14:22 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L300` | winter-2 RUN COMPLETE (train 13:34-13:53 MST, holdout once 13:56-14:16 MST, final 14:20 MST; guard passed with --review 23af8ccf; DSR N = 359 train, 371 holdout and final (sha 3909ff208d1a) |
| ~2026-12-06 17:31 | Study file | `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md` |  |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L332; e.g. “- **WINTER-2 set (Dec 5, 2026)** — D. Winter ideas via the Dec 5 review (references/2026-12-05-d-winter-fra” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L657; e.g. “/ M-0108 / Anchored Fibonacci day counts (descriptive only) / descriptive only / descriptive-only entry: no lo” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L175; e.g. “/ M-0108 / Anchored Fibonacci day counts (descriptive only) / descriptive only / descriptive-only entry: no lo” |

Trail size: 34 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×3; Appendix A (counts) ×1; Code lock / hashes ×2; Decision (Lead Brain / the Owner ruling) ×2; Holdout lock ×1; Overseer review / clearance ×2; PREREG / plan ×1; PREREG-LOG: Appendix A ×1; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×1; PREREG-LOG: clearance ×2; PREREG-LOG: run complete ×1; README ×1; Results ×5; Review packet for Overseer 3 ×1; SOURCES.md line ×1; Study file ×3; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
