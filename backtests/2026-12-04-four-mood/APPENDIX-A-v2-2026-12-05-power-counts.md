# APPENDIX A v2: four-mood Block A (train) signal counts and power flags under Amendment 4 (counts only, no outcomes)

Written 2026-12-05 by the Crypto Backtester executor from code/count_signals.py (CODE-HASHES v3 sha 27cb20c9661a120560bf9326ab894d4b2e7c664262c425d41a71c98b3001e285), run 2026-12-05T11:19:27-07:00 on data-snapshot (MANIFEST sha 914c5ad0...25ff). COUNTS-train-v2.json sha 35912313c1d2fbb1b0a616c4073c189bc89bafc1c5aaa0641cc9d1a690ada12b. v1 (APPENDIX-A-2026-12-04-power-counts.md, a12045bf...97e3, COUNTS-train.json bb977fb3...a183) is kept as history.

Rule (PREREG section 12, unchanged): threshold = ceil(100 / 0.41761) = 240 Block A trades. UNDERPOWERED-BY-COUNT if UPPER < 240; AT-RISK if LOWER < 240 <= UPPER. What changed under Amendment 4: RANGING entries are dropped when (target - E) / (E - stop) < 1.5 - 1e-9 at the actual fill E (column 'RANGE skipped by R:R'). The 0.5% sizing does not change counts. The 2% daily stop can only add outcome-dependent kill-switch pauses, which these bounds ignore (as in v1), so both bounds are optimistic. No return, P&L, stop or target outcome was read or computed.

| member | raw signals | UPPER | LOWER | expected holdout (UPPER / LOWER) | flag v2 | v1 UPPER / LOWER, flag | RANGE skipped by R:R (raw signals) |
|---|---|---|---|---|---|---|---|
| FM-FULL|BTC | 991 | 412 | 169 | 172.06 / 70.58 | AT-RISK | 412 / 169, AT-RISK | 0 |
| FM-CALM|BTC | 395 | 200 | 72 | 83.52 / 30.07 | UNDERPOWERED-BY-COUNT | 200 / 72, UNDERPOWERED-BY-COUNT | 0 |
| FM-RANGE|BTC | 517 | 180 | 107 | 75.17 / 44.68 | UNDERPOWERED-BY-COUNT | 180 / 107, UNDERPOWERED-BY-COUNT | 0 |
| FM-NERV|BTC | 79 | 33 | 28 | 13.78 / 11.69 | UNDERPOWERED-BY-COUNT | 33 / 28, UNDERPOWERED-BY-COUNT | 0 |
| S1+RF|BTC | 1129 | 1129 | 399 | 471.48 / 166.63 | OK-BY-COUNT | 1129 / 399, OK-BY-COUNT | n/a |
| RF-HOLD|BTC | 823 | 823 | 823 | 343.69 / 343.69 | OK-BY-COUNT | 823 / 823, OK-BY-COUNT | n/a |
| FM-FULL|ETH | 925 | 370 | 167 | 154.52 / 69.74 | AT-RISK | 371 / 168, AT-RISK | 2 |
| FM-CALM|ETH | 318 | 162 | 58 | 67.65 / 24.22 | UNDERPOWERED-BY-COUNT | 162 / 58, UNDERPOWERED-BY-COUNT | 0 |
| FM-RANGE|ETH | 531 | 181 | 115 | 75.59 / 48.03 | UNDERPOWERED-BY-COUNT | 182 / 116, UNDERPOWERED-BY-COUNT | 2 |
| FM-NERV|ETH | 76 | 27 | 24 | 11.28 / 10.02 | UNDERPOWERED-BY-COUNT | 27 / 24, UNDERPOWERED-BY-COUNT | 0 |
| S1+RF|ETH | 1201 | 1201 | 398 | 501.55 / 166.21 | OK-BY-COUNT | 1201 / 398, OK-BY-COUNT | n/a |
| RF-HOLD|ETH | 817 | 817 | 817 | 341.19 / 341.19 | OK-BY-COUNT | 817 / 817, OK-BY-COUNT | n/a |
| FM-FULL|SOL | 374 | 126 | 52 | 52.62 / 21.72 | UNDERPOWERED-BY-COUNT | 126 / 52, UNDERPOWERED-BY-COUNT | 2 |
| FM-CALM|SOL | 56 | 34 | 18 | 14.2 / 7.52 | UNDERPOWERED-BY-COUNT | 34 / 18, UNDERPOWERED-BY-COUNT | 0 |
| FM-RANGE|SOL | 307 | 85 | 38 | 35.5 / 15.87 | UNDERPOWERED-BY-COUNT | 85 / 38, UNDERPOWERED-BY-COUNT | 2 |
| FM-NERV|SOL | 11 | 7 | 6 | 2.92 / 2.51 | UNDERPOWERED-BY-COUNT | 7 / 6, UNDERPOWERED-BY-COUNT | 0 |
| S1+RF|SOL | 361 | 361 | 135 | 150.76 / 56.38 | AT-RISK | 361 / 135, AT-RISK | n/a |
| RF-HOLD|SOL | 251 | 251 | 251 | 104.82 / 104.82 | OK-BY-COUNT | 251 / 251, OK-BY-COUNT | n/a |
| FM-FULL|BASKET | 2290 | 908 | 388 | 379.19 / 162.03 | OK-BY-COUNT | 909 / 389, OK-BY-COUNT | 4 |
| FM-CALM|BASKET | 769 | 396 | 148 | 165.37 / 61.81 | AT-RISK | 396 / 148, AT-RISK | 0 |
| FM-RANGE|BASKET | 1355 | 446 | 260 | 186.25 / 108.58 | OK-BY-COUNT | 447 / 261, OK-BY-COUNT | 4 |
| FM-NERV|BASKET | 166 | 67 | 58 | 27.98 / 24.22 | UNDERPOWERED-BY-COUNT | 67 / 58, UNDERPOWERED-BY-COUNT | 0 |
| S1+RF|BASKET | 2691 | 2691 | 932 | 1123.79 / 389.21 | OK-BY-COUNT | 2691 / 932, OK-BY-COUNT | n/a |
| RF-HOLD|BASKET | 949 | 949 | 949 | 396.31 / 396.31 | OK-BY-COUNT | 949 / 949, OK-BY-COUNT | n/a |
| S2+RF|U27 | n/a (weekly picks) | 118 | 109 | 49.28 / 45.52 | UNDERPOWERED-BY-COUNT | 118 / 109, UNDERPOWERED-BY-COUNT | n/a |

Totals v2: 12 UNDERPOWERED-BY-COUNT, 4 AT-RISK, 9 OK-BY-COUNT (of 25). Flags changed vs v1: none. The R:R rule removed 4 distinct raw RANGE signals (BTC 0, ETH 2, SOL 2). The column shows them on each row that contains them: FM-FULL and FM-RANGE share the same RANGE signals, and BASKET repeats the ETH and SOL ones.
Underpowered members (UPPER < 240) are expected to read INSUFFICIENT SAMPLE or enter Holm with p = 1. RF-HOLD rows are NON-COMPLIANT SCREEN (Amendment 4 item 5; Holm p = 1 forced), whatever their count. The source-as-written descriptive book has no power flag (no gate); its RANGE counts equal the v1 counts (no R:R check).
References outside m (from COUNTS-train-v2.json): S1 unfiltered|BTC: UPPER 3115 / LOWER 800; S1 unfiltered|ETH: UPPER 3179 / LOWER 803; S1 unfiltered|SOL: UPPER 1157 / LOWER 306; S1 unfiltered|BASKET: UPPER 7451 / LOWER 1909; S2 unfiltered|U27: UPPER 392 / LOWER 292.
