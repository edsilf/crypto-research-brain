# M-0124 Gross-positive six vs recurring controls (GROSS-SIX)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Active trading rules** · Status: **descriptive only**

## CFO's note

This is a descriptive comparison, not a pass-or-fail test: it lines up six strategies that were ahead before fees in the market-conditions report, plus quieter twins of those rules, against lump-sum buy-and-hold and the recurring-buy calendars. The idea was to see whether “looked good before fees” still looks good after costs next to simple holding and monthly buying. On the official fee row, none of the 12 books met even an information-only strength bar, and over the full window every book finished negative after fees, while a lump-sum Bitcoin buy from the earlier start date was far ahead. A few books were ahead of lump-sum in the later basket comparison, which is a note, not a pass. Being ahead before fees has not, in this cut, translated into beating simple holding after fees.

| Field | Detail |
|---|---|
| Also known as | GROSS-SIX; GROSS-SIX vs CONTROLS; S1-SP; S2-SP; V3-SP; WC-PHI-FULL-SP; PHI-NEST-SP; FM-CALM-SP |
| What it is | Descriptive comparison of six strategies that were positive before fees in the market-regimes report (S1, S2, V3, WC-1d-200-PHI-FULL, PHI-NEST-4h, FM-CALM) plus six fewer-trade SP twins, versus C3 buy-and-hold, M1, M2, and the WEEKLY-DOW Block A picks (W-Sun, B-Sun). No gate and no verdict. Kraken taker is the only basis row; BUS_TT and maker are sensitivity only. |
| Where the idea came from | the Owner's request, Dec 5, 2026, 1:12 PM MST (relayed by Brain Architect and Lead Brain): GROSS-SIX vs CONTROLS, descriptive comparison only. The six were named as positive before fees in findings/market-regimes/REPORT.md. |
| Suggested by | the Owner (via Brain Architect and Lead Brain), Dec 5, 2026, 1:12 PM MST |
| Pre-registered / locked | PREREG sha 08e2ba0e8d80… logged 1:22 PM MST Dec 5, 2026; CODE LOCK f36112d6 at 1:36 PM MST; Lead Brain key re-filed 1:47 PM MST and Overseer 3 re-filed 1:49 PM MST (review 3ad8e6f85b7a24fe), after the 1:46 PM MST WEEKLY-DOW hand-off |
| Run dates | results.md written 1:54 PM MST Dec 5, 2026 (sha b1afa6929be563ac…); ADDENDUM-C-LABELS.md sha 6fa7957054f40af2… |
| PREREG file(s) | backtests/2026-12-05-gross-six/PREREG.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** Information-only edge bar (n >= 100 and t > 3 on both blocks, Kraken taker) not met for any book. INSUFFICIENT SAMPLE (n < 100) on at least one block for WC-PHI-FULL (67/46), WC-PHI-FULL-SP (36/21), PHI-NEST (67/58), PHI-NEST-SP (49/42), FM-CALM Block B (97), FM-CALM-SP Block B (63).
- **In plain words:** DESCRIPTIVE COMPARISON (no gate, no verdict). On the Kraken taker row, the information-only edge bar was not met for any of the 12 books (highest Block A t is S2-SP 0.37 on 162 trades). DSR is 0.0000 for every book on Blocks A, B and full (N = 371). Block A total returns range from S1 −99.01% (1,414 trades) to S2-SP +2.49% (162 trades); on the full window every book is negative (S1 −99.01% to S2-SP −15.19%). Versus C3 BTC buy-and-hold (Block A +4236.48%, net 42364.80 on $1,000), every book's end-equity difference is negative; five Block B basket-minus-C3 differences are positive (S2-SP +17.27, WC-PHI-FULL +81.61, WC-PHI-FULL-SP +186.14, PHI-NEST +17.96, PHI-NEST-SP +47.52). S1, S2 and V3 are CONTAMINATED; the other three have Block B VIEWED and Block A MIXED. results.md sha b1afa6929be563ac6b23a2cfac038ec745dd19fc871844722e251f091efc093a; ADDENDUM-C-LABELS.md sha 6fa7957054f40af232ced687c7a171d81bebce370cf198fdaac298086a5f734b.
- **On disk now (backtests/2026-12-05-gross-six):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/2026-12-05-gross-six/results.md; backtests/2026-12-05-gross-six/report/ADDENDUM-C-LABELS.md; backtests/2026-12-05-gross-six/results-train.json; backtests/2026-12-05-gross-six/results-holdout.json; backtests/2026-12-05-gross-six/results.json
- **Charts:** findings/market-regimes/charts/2026-12-05-gross-six-regimes.png; findings/market-regimes/charts/2026-12-05-gross-six-eras.png; backtests/2026-12-05-gross-six/report/charts/
- **Related methods / re-tests:** [M-0011](M-0011-trend-and-momentum-long-and-short.md) Trend-and-momentum, long and short (tested); [M-0012](M-0012-cross-section-momentum-weekly.md) Cross-section momentum, weekly (tested); [M-0015](M-0015-s1-wider-target-longer-hold.md) S1, wider target, longer hold (tested); [M-0025](M-0025-nested-phi-cycles-on-several-timeframes.md) Nested phi cycles on several timeframes (tested); [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested); [M-0082](M-0082-four-mood-regime-switching.md) Four-mood regime switching (tested); [M-0001](M-0001-monthly-on-the-1st.md) Monthly on the 1st (tested); [M-0123](M-0123-weekly-recurring-buy-by-weekday.md) Weekly recurring buy by weekday (WEEKLY-DOW) (tested)

### Numbers pulled verbatim from the result files

<details><summary>results.md › ## Edge bar</summary>

**results.md › Edge bar (information only: n >= 100 and t > 3 on Block A, t > 3 on Block B, Kraken taker)**

| book | met | A n | A t | B n | B t |
|---|---|---:|---:|---:|---:|
| S1 | False | 1414 | -18.24 | 1052 | -22.58 |
| S1-SP | False | 1082 | -19.63 | 1018 | -21.07 |
| S2 | False | 296 | -0.72 | 469 | -1.57 |
| S2-SP | False | 162 | 0.37 | 252 | -1.17 |
| V3 | False | 1909 | -8.00 | 1188 | -15.04 |
| V3-SP | False | 1225 | -12.49 | 1068 | -14.13 |
| WC-PHI-FULL | False | 67 | -0.44 | 46 | -0.76 |
| WC-PHI-FULL-SP | False | 36 | -1.09 | 21 | 0.12 |
| PHI-NEST | False | 67 | -1.53 | 58 | -4.26 |
| PHI-NEST-SP | False | 49 | -1.10 | 42 | -4.00 |
| FM-CALM | False | 246 | -4.26 | 97 | -12.66 |
| FM-CALM-SP | False | 127 | -4.59 | 63 | -9.01 |



</details>

<details><summary>results.md › ## DSR</summary>

**results.md › DSR (Kraken taker daily returns, N = 371, var_sr across the books of the block)**

| book | A | B | full |
|---|---:|---:|---:|
| S1 | 0.0000 | 0.0000 | 0.0000 |
| S1-SP | 0.0000 | 0.0000 | 0.0000 |
| S2 | 0.0000 | 0.0000 | 0.0000 |
| S2-SP | 0.0000 | 0.0000 | 0.0000 |
| V3 | 0.0000 | 0.0000 | 0.0000 |
| V3-SP | 0.0000 | 0.0000 | 0.0000 |
| WC-PHI-FULL | 0.0000 | 0.0000 | 0.0000 |
| WC-PHI-FULL-SP | 0.0000 | 0.0000 | 0.0000 |
| PHI-NEST | 0.0000 | 0.0000 | 0.0000 |
| PHI-NEST-SP | 0.0000 | 0.0000 | 0.0000 |
| FM-CALM | 0.0000 | 0.0000 | 0.0000 |
| FM-CALM-SP | 0.0000 | 0.0000 | 0.0000 |



</details>

<details><summary>ADDENDUM-C-LABELS.md › ## 1. Kraken taker row</summary>

**ADDENDUM-C-LABELS.md › 1. Kraken taker row (the only basis): all 12 books, Blocks A (train), B (holdout), full**


Edge bar (information only, 1x Kraken taker row only, the 3.20% 2x row was not run): bar met / bar not met. Any n under 100 reads INSUFFICIENT SAMPLE (no verdict).

| book | block | trades | win rate | total return | max DD | Sharpe | t (net/eq) | sign-flip p (uncorrected) | DSR (N=371) | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| S1 | A | 1414 | 42.5% | -99.01% | -99.01% | -5.69 | -18.24 | 1.0000 | 0.0000 |  |
| S1 | B | 1052 | 32.3% | -98.89% | -98.89% | -8.22 | -22.58 | 1.0000 | 0.0000 |  |
| S1 | full | 1414 | 42.5% | -99.01% | -99.01% | -4.72 | -18.24 | 1.0000 | 0.0000 |  |
| S1-SP | A | 1082 | 39.0% | -98.75% | -98.75% | -5.77 | -19.63 | 1.0000 | 0.0000 |  |
| S1-SP | B | 1018 | 36.1% | -98.59% | -98.59% | -7.96 | -21.07 | 1.0000 | 0.0000 |  |
| S1-SP | full | 1095 | 38.5% | -98.95% | -98.96% | -4.91 | -20.10 | 1.0000 | 0.0000 |  |
| S2 | A | 296 | 36.1% | -9.34% | -19.64% | -0.21 | -0.72 | 0.7560 | 0.0000 |  |
| S2 | B | 469 | 33.5% | -22.98% | -29.21% | -0.71 | -1.57 | 0.9378 | 0.0000 |  |
| S2 | full | 768 | 34.2% | -31.66% | -35.63% | -0.44 | -1.78 | 0.9630 | 0.0000 |  |
| S2-SP | A | 162 | 37.0% | 2.49% | -15.83% | 0.09 | 0.37 | 0.3641 | 0.0000 |  |
| S2-SP | B | 252 | 32.9% | -16.05% | -26.01% | -0.50 | -1.17 | 0.8720 | 0.0000 |  |
| S2-SP | full | 418 | 34.2% | -15.19% | -26.01% | -0.18 | -0.65 | 0.7292 | 0.0000 |  |
| V3 | A | 1909 | 34.1% | -98.96% | -98.97% | -2.58 | -8.00 | 1.0000 | 0.0000 |  |
| V3 | B | 1188 | 28.0% | -98.80% | -98.82% | -5.94 | -15.04 | 1.0000 | 0.0000 |  |
| V3 | full | 1911 | 34.1% | -99.00% | -99.01% | -2.18 | -8.07 | 1.0000 | 0.0000 |  |
| V3-SP | A | 1225 | 30.5% | -98.25% | -98.27% | -3.84 | -12.49 | 1.0000 | 0.0000 |  |
| V3-SP | B | 1068 | 26.6% | -98.21% | -98.30% | -5.51 | -14.13 | 1.0000 | 0.0000 |  |
| V3-SP | full | 1248 | 30.3% | -98.72% | -98.72% | -3.40 | -13.18 | 1.0000 | 0.0000 |  |
| WC-PHI-FULL | A | 67 | 35.8% | -3.31% | -6.82% | -0.12 | -0.44 | 0.6739 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| WC-PHI-FULL | B | 46 | 13.0% | -9.62% | -19.66% | -0.57 | -0.76 | 0.6687 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| WC-PHI-FULL | full | 113 | 26.5% | -12.61% | -19.66% | -0.29 | -0.88 | 0.7743 | 0.0000 |  |
| WC-PHI-FULL-SP | A | 36 | 38.9% | -4.88% | -7.32% | -0.30 | -1.09 | 0.8584 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| WC-PHI-FULL-SP | B | 21 | 14.3% | 0.83% | -10.37% | 0.09 | 0.12 | 0.5021 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| WC-PHI-FULL-SP | full | 57 | 29.8% | -4.09% | -10.37% | -0.13 | -0.27 | 0.5311 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| PHI-NEST | A | 67 | 44.8% | -7.37% | -9.58% | -0.41 | -1.53 | 0.9341 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| PHI-NEST | B | 58 | 25.9% | -15.98% | -15.98% | -1.75 | -4.26 | 0.9999 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| PHI-NEST | full | 125 | 36.0% | -22.18% | -24.03% | -0.87 | -3.86 | 1.0000 | 0.0000 |  |
| PHI-NEST-SP | A | 49 | 46.9% | -4.70% | -6.24% | -0.32 | -1.10 | 0.8677 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| PHI-NEST-SP | B | 42 | 23.8% | -13.03% | -13.03% | -1.78 | -4.00 | 0.9999 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| PHI-NEST-SP | full | 91 | 36.3% | -17.11% | -18.46% | -0.82 | -3.33 | 0.9991 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| FM-CALM | A | 246 | 27.2% | -45.57% | -48.10% | -1.47 | -4.26 | 1.0000 | 0.0000 |  |
| FM-CALM | B | 97 | 11.3% | -43.30% | -43.68% | -3.73 | -12.66 | 1.0000 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| FM-CALM | full | 340 | 23.2% | -68.29% | -69.76% | -2.01 | -7.59 | 1.0000 | 0.0000 |  |
| FM-CALM-SP | A | 127 | 22.0% | -35.55% | -37.00% | -1.49 | -4.59 | 1.0000 | 0.0000 |  |
| FM-CALM-SP | B | 63 | 14.3% | -29.71% | -30.19% | -2.86 | -9.01 | 1.0000 | 0.0000 | INSUFFICIENT SAMPLE (no verdict) |
| FM-CALM-SP | full | 190 | 19.5% | -54.70% | -55.72% | -1.89 | -7.61 | 1.0000 | 0.0000 |  |



</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0124.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only roll-up; its component rows are measured under their own method ids (S1 = M-0011, S2 = M-0012, V3 = M-0015, WC-PHI-FULL = M-0026, PHI-NEST = M-0025, FM-CALM = M-0082); its spacing variants and recurring controls were not re-simulated

## Rising, Sideways and Falling markets

Source: `backtests/2026-12-05-gross-six/results.md`, section "Market conditions (REGIME-RULE View 1; descriptive only; trades of Blocks A and B pooled; Kraken-taker books; BUS_TT / maker / Binance.US-like = gross minus that round trip on the same trades)" (descriptive only; quoted as written).


| book | mood | n | before fees | after Kraken taker | after BUS_TT | after Kraken maker | after 0.10% (REGIME-RULE) | win rate (Kraken) | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| S1 | Rising | 1440 | +0.133% | -1.509% | +0.053% | -0.707% | +0.033% | +41.0% |  |
| S1 | Sideways | 540 | -0.022% | -1.663% | -0.103% | -0.863% | -0.122% | +30.9% |  |
| S1 | Falling | 439 | +0.165% | -1.475% | +0.084% | -0.676% | +0.065% | +37.6% |  |
| S1 | Unlabeled | 47 | +0.732% | -0.943% | +0.617% | -0.143% | +0.632% | +38.3% |  |
| S1 | buckets sum to total | 2466 | | | | | | | True |
| S1-SP | Rising | 794 | +0.148% | -1.493% | +0.066% | -0.694% | +0.048% | +40.1% |  |
| S1-SP | Sideways | 528 | +0.123% | -1.520% | +0.039% | -0.721% | +0.023% | +33.1% |  |
| S1-SP | Falling | 697 | +0.238% | -1.402% | +0.158% | -0.602% | +0.138% | +39.2% |  |
| S1-SP | Unlabeled | 81 | -0.663% | -2.317% | -0.756% | -1.516% | -0.763% | +29.6% |  |
| S1-SP | buckets sum to total | 2100 | | | | | | | True |
| S2 | Rising | 267 | +0.906% | -0.745% | +0.823% | +0.063% | +0.806% | +36.0% |  |
| S2 | Sideways | 220 | +0.653% | -0.999% | +0.567% | -0.193% | +0.553% | +30.5% |  |
| S2 | Falling | 278 | +0.161% | -1.490% | +0.072% | -0.688% | +0.061% | +36.3% |  |
| S2 | Unlabeled | 0 | | | | | | | |
| S2 | buckets sum to total | 765 | | | | | | | True |
| S2-SP | Rising | 146 | +0.650% | -1.001% | +0.564% | -0.196% | +0.550% | +36.3% |  |
| S2-SP | Sideways | 122 | +1.810% | +0.153% | +1.728% | +0.968% | +1.710% | +34.4% |  |
| S2-SP | Falling | 146 | -0.746% | -2.389% | -0.835% | -1.595% | -0.846% | +32.9% |  |
| S2-SP | Unlabeled | 0 | | | | | | | |
| S2-SP | buckets sum to total | 414 | | | | | | | True |
| V3 | Rising | 1338 | +0.341% | -1.304% | +0.259% | -0.501% | +0.241% | +32.5% |  |
| V3 | Sideways | 684 | +0.290% | -1.353% | +0.207% | -0.553% | +0.190% | +30.3% |  |
| V3 | Falling | 958 | +0.499% | -1.142% | +0.418% | -0.342% | +0.399% | +32.5% |  |
| V3 | Unlabeled | 117 | -0.489% | -2.132% | -0.575% | -1.335% | -0.589% | +26.5% |  |
| V3 | buckets sum to total | 3097 | | | | | | | True |
| V3-SP | Rising | 854 | +0.235% | -1.409% | +0.153% | -0.607% | +0.135% | +30.9% |  |
| V3-SP | Sideways | 610 | +0.024% | -1.616% | -0.057% | -0.817% | -0.076% | +27.9% |  |
| V3-SP | Falling | 738 | +0.088% | -1.551% | +0.008% | -0.752% | -0.012% | +26.4% |  |
| V3-SP | Unlabeled | 91 | +0.572% | -1.082% | +0.479% | -0.281% | +0.472% | +31.9% |  |
| V3-SP | buckets sum to total | 2293 | | | | | | | True |
| WC-PHI-FULL | Rising | 23 | -1.332% | -2.948% | -1.399% | -2.159% | -1.432% | +21.7% | too few to judge |
| WC-PHI-FULL | Sideways | 31 | +4.423% | +2.724% | +4.320% | +3.560% | +4.323% | +35.5% |  |
| WC-PHI-FULL | Falling | 59 | -0.752% | -2.381% | -0.827% | -1.587% | -0.852% | +23.7% |  |
| WC-PHI-FULL | Unlabeled | 0 | | | | | | | |
| WC-PHI-FULL | buckets sum to total | 113 | | | | | | | True |
| WC-PHI-FULL-SP | Rising | 11 | -0.194% | -1.817% | -0.259% | -1.019% | -0.294% | +27.3% | too few to judge |
| WC-PHI-FULL-SP | Sideways | 18 | +6.044% | +4.333% | +5.943% | +5.183% | +5.944% | +44.4% | too few to judge |
| WC-PHI-FULL-SP | Falling | 28 | -1.657% | -3.284% | -1.737% | -2.497% | -1.757% | +21.4% | too few to judge |
| WC-PHI-FULL-SP | Unlabeled | 0 | | | | | | | |
| WC-PHI-FULL-SP | buckets sum to total | 57 | | | | | | | True |
| PHI-NEST | Rising | 56 | +1.338% | -0.323% | +1.248% | +0.488% | +1.238% | +41.1% |  |
| PHI-NEST | Sideways | 33 | +0.673% | -0.981% | +0.584% | -0.176% | +0.573% | +36.4% |  |

_(first 45 of 115 lines; the rest is in the source file.)_

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-05 | Chart | `findings/market-regimes/charts/2026-12-05-gross-six-eras.png` | listed in the catalog (charts_path) |
| 2026-12-05 | Chart | `findings/market-regimes/charts/2026-12-05-gross-six-regimes.png` | listed in the catalog (charts_path) |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-gross-six-review.md` | mentions 5 line(s): L1, L36, L46, L67, L71; e.g. “# Overseer 3: GROSS-SIX vs CONTROLS review (PREREG 08e2ba0e8d80, CODE-HASHES f36112d6)” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-weekly-dow-review.md` | mentions 1 line(s): L65; e.g. “- **C4 Picks.** picks-train.json is chmod 444 and its full sha is logged in a PREREG-LOG row naming weekly-dow” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-winter-2-results-review.md` | mentions 1 line(s): L9; e.g. “GROSS-SIX correction (Backtester): S2-SP train +2.49% (162 trades) and WC-PHI-FULL-SP holdout +0.83% (21 trade” |
| ~2026-12-05 13:22 | PREREG / plan | `backtests/2026-12-05-gross-six/PREREG.md` | listed in the catalog (prereg_path); mentions 6 line(s): L1, L8, L10, L69, L70, L72; e.g. “# GROSS-SIX vs CONTROLS: pre-registration (BACKTEST ONLY; DESCRIPTIVE COMPARISON)” |
| 2026-12-05 13:22 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L267` | gross-six PREREG (GROSS-SIX vs CONTROLS, descriptive comparison: S1, S2, V3, WC-1d-200-PHI-FULL, PHI-NEST-4h, FM-CALM BASKET + six SP2 fewer-trade twins vs C3, M1, M2, be (sha 08e2ba0e8d80) |
| ~2026-12-05 13:27 | PREREG / plan | `backtests/2026-12-05-weekly-dow/PREREG.md` | mentions 3 line(s): L12, L75, L104; e.g. “- references/SOURCES.md, section "### the Owner requests, Dec 5, 2026, 1:12 PM MST (relayed via Brain Architect)"” |
| ~2026-12-05 13:29 | Review packet for Overseer 3 | `backtests/2026-12-05-weekly-dow/REVIEW-PACKET-for-O3.md` | mentions 1 line(s): L13; e.g. “/ SOURCES.md / references/SOURCES.md, 332 lines, lines 329-330 (header and the "Weekly recurring-buy by weekda” |
| ~2026-12-05 13:30 | Code lock / hashes | `backtests/2026-12-05-gross-six/prereg/COPIED-FILE-SHAS.txt` |  |
| ~2026-12-05 13:33 | Study folder (grouped) | `backtests/2026-12-05-gross-six/code/` | 26 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:34 | Study folder (grouped) | `backtests/2026-12-05-gross-six/selftest/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:36 | Code lock / hashes | `backtests/2026-12-05-gross-six/prereg/CODE-HASHES.sha256` |  |
| ~2026-12-05 13:36 | Study file | `backtests/2026-12-05-gross-six/prereg/lock_gs.sh` |  |
| 2026-12-05 13:36 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L275` | gross-six CODE LOCK (29 files chmod 444: 15 byte-identical copies (winter-cycle 7, four-mood 8 incl. synthetic.py as fm_synthetic.py) + 11 new code files + selftest-resul (sha f36112d603ca) |
| 2026-12-05 13:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L278` | gross-six NOTE (correction to the gross-six lock row at 13:36 MST; not a rule change, no outcome exists): the figure 371 written there double-counts. weekly-dow's 359 (13 (sha f36112d603ca) |
| ~2026-12-05 13:37 | README | `backtests/2026-12-05-gross-six/README.md` | mentions 1 line(s): L1; e.g. “# 2026-12-05-gross-six: GROSS-SIX vs CONTROLS (BACKTEST ONLY, descriptive)” |
| ~2026-12-05 13:37 | Review packet for Overseer 3 | `backtests/2026-12-05-gross-six/REVIEW-PACKET-for-O3.md` | mentions 3 line(s): L1, L14, L35; e.g. “# GROSS-SIX vs CONTROLS: review packet for Overseer 3 (CODE LOCK done, NOT CLEARED, BACKTEST ONLY)” |
| 2026-12-05 13:37 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L276` | weekly-dow clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, conditions C1–C9 of the review accepted as binding (accumulation screen label; months as unit, (sha fe9b184f679d) |
| 2026-12-05 13:37 | PREREG-LOG row | `backtests/PREREG-LOG.md#L279` | gross-six REVIEW PACKET for Overseer 3 (shas, definitions and sources, exact cost rows, SP2 twin values, labels, self-test 51/51 synthetic, guard, 9 disclosed points incl (sha 32b4572d8813) |
| 2026-12-05 13:44 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L283` | gross-six clearance: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, descriptive comparison; PREREG prefix 08e2ba0e8d80; review sha prefix 3ad8e6f85 (sha 3ad8e6f85b7a) |
| ~2026-12-05 13:46 | Study file | `backtests/2026-12-05-gross-six/prereg/build_handoff_gs.py` |  |
| 2026-12-05 13:46 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L284` | gross-six clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, DESCRIPTIVE (no pass, candidate or paper), all conditions of the review accepted as binding (DS (sha 3ad8e6f85b7a) |
| 2026-12-05 13:46 | PREREG-LOG row | `backtests/PREREG-LOG.md#L286` | gross-six WEEKLY-DOW HAND-OFF built mechanically (Overseer 3 condition C6; control inputs only, not a rule change, not an amendment, not a re-lock): best weekly = W-Sun,  (sha 0517d6a48e82) |
| 2026-12-05 13:47 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L290` | gross-six clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, DESCRIPTIVE (no pass, candidate or paper); re-filed after the 13:46 hand-off row; all review co (sha 3ad8e6f85b7a) |
| 2026-12-05 13:49 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L292` | gross-six clearance: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, descriptive comparison; re-filed after the 13:46 hand-off row; PREREG prefix 08 (sha 3ad8e6f85b7a) |
| 2026-12-05 13:50 | PREREG-LOG row | `backtests/PREREG-LOG.md#L285` | gross-six REPORT-ONLY PAPERWORK (per Overseer 3 review condition C10; review sha 3ad8e6f85b7a24fe4c6f049718ca3f69cc0b4267208cbacda6aee35a987fc60b; changes no rule, no cod (sha 3ad8e6f85b7a) |
| ~2026-12-05 13:51 | Holdout lock | `backtests/2026-12-05-gross-six/results-holdout.LOCK` |  |
| ~2026-12-05 13:51 | Results | `backtests/2026-12-05-gross-six/results-train.json` | listed in the catalog (results_path) |
| ~2026-12-05 13:52 | Results | `backtests/2026-12-05-gross-six/results-holdout.json` | listed in the catalog (results_path) |
| ~2026-12-05 13:53 | Study folder (grouped) | `backtests/2026-12-05-gross-six/logs/` | 7 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:54 | Chart | `backtests/2026-12-05-gross-six/report/charts/cost_rows.png` |  |
| ~2026-12-05 13:54 | Chart | `backtests/2026-12-05-gross-six/report/charts/equity_A_KRK_TAKER.png` |  |
| ~2026-12-05 13:54 | Chart | `backtests/2026-12-05-gross-six/report/charts/equity_B_KRK_TAKER.png` |  |
| ~2026-12-05 13:54 | Chart | `backtests/2026-12-05-gross-six/report/charts/equity_full_KRK_TAKER.png` |  |
| ~2026-12-05 13:54 | Results | `backtests/2026-12-05-gross-six/results.json` | listed in the catalog (results_path) |
| ~2026-12-05 13:54 | Results | `backtests/2026-12-05-gross-six/results.md` | listed in the catalog (results_path); mentions 301 line(s): L1, L41, L42, L43, L44, L49 (+295 more); e.g. “# GROSS-SIX vs CONTROLS: results (BACKTEST ONLY, DESCRIPTIVE COMPARISON)” |
| ~2026-12-05 13:54 | Study folder (grouped) | `backtests/2026-12-05-gross-six/results/` | 889 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:56 | Amendment / addendum | `backtests/2026-12-05-gross-six/report/ADDENDUM-C-LABELS.md` | listed in the catalog (results_path); spec file; mentions 121 line(s): L1, L34, L35, L36, L40, L41 (+115 more); e.g. “# GROSS-SIX: report-layer addendum (Overseer 3 conditions C1-C4, C7-C9)” |
| ~2026-12-05 13:56 | Amendment / addendum | `backtests/2026-12-05-gross-six/report/make_addendum.py` |  |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L331; e.g. “- **Gross-positive six vs recurring controls** — the Owner (via Brain Architect). Gist: V3, S1, S2, Winter PHI-FULL, phi-nest, ” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 5 line(s): L107, L109, L128, L581, L1314; e.g. “#### Gross-six vs controls (GROSS-SIX)” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L672; e.g. “/ M-0124 / Gross-positive six vs recurring controls (GROSS-SIX) / descriptive only / descriptive-only roll-up;” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L190; e.g. “/ M-0124 / Gross-positive six vs recurring controls (GROSS-SIX) / descriptive only / descriptive-only roll-up;” |

Trail size: 44 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×2; Chart ×6; Code lock / hashes ×2; FINDINGS.md section ×1; Holdout lock ×1; Overseer review / clearance ×3; PREREG / plan ×2; PREREG-LOG row ×4; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: clearance ×5; README ×1; Results ×5; Review packet for Overseer 3 ×2; SOURCES.md line ×1; Study file ×3; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
