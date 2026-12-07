# APPENDIX A — four-mood Block A (train) signal counts and power flags (counts only, no outcomes)
Written 2026-12-04T22:00:15-07:00 by the Crypto Backtester executor from code/count_signals.py (locked; sha in prereg/CODE-HASHES.sha256) on data-snapshot (MANIFEST sha 914c5ad0...25ff). COUNTS-train.json sha bb977fb3c8cfa14b4aa7592f1265a09a36bcafc74a7ee7bab947e49fbaeea183.
Rule (PREREG section 12): threshold = ceil(100 / 0.41761) = 240 Block A trades. UNDERPOWERED-BY-COUNT if UPPER < 240; AT-RISK if LOWER < 240 <= UPPER. UPPER = 1-bar trades with cooldowns/spacing; LOWER = every trade runs its full time stop (BASKET: 3-slot cap). Kill-switch pauses (outcome-dependent) are ignored, so both bounds are optimistic. No return, P&L, stop or target outcome was read or computed.

| member | raw signals | UPPER | LOWER | expected holdout (UPPER / LOWER) | flag |
|---|---|---|---|---|---|
| FM-FULL|BTC | 991 | 412 | 169 | 172.06 / 70.58 | AT-RISK |
| FM-CALM|BTC | 395 | 200 | 72 | 83.52 / 30.07 | UNDERPOWERED-BY-COUNT |
| FM-RANGE|BTC | 517 | 180 | 107 | 75.17 / 44.68 | UNDERPOWERED-BY-COUNT |
| FM-NERV|BTC | 79 | 33 | 28 | 13.78 / 11.69 | UNDERPOWERED-BY-COUNT |
| S1+RF|BTC | 1129 | 1129 | 399 | 471.48 / 166.63 | OK-BY-COUNT |
| RF-HOLD|BTC | 823 | 823 | 823 | 343.69 / 343.69 | OK-BY-COUNT |
| FM-FULL|ETH | 927 | 371 | 168 | 154.93 / 70.16 | AT-RISK |
| FM-CALM|ETH | 318 | 162 | 58 | 67.65 / 24.22 | UNDERPOWERED-BY-COUNT |
| FM-RANGE|ETH | 533 | 182 | 116 | 76.01 / 48.44 | UNDERPOWERED-BY-COUNT |
| FM-NERV|ETH | 76 | 27 | 24 | 11.28 / 10.02 | UNDERPOWERED-BY-COUNT |
| S1+RF|ETH | 1201 | 1201 | 398 | 501.55 / 166.21 | OK-BY-COUNT |
| RF-HOLD|ETH | 817 | 817 | 817 | 341.19 / 341.19 | OK-BY-COUNT |
| FM-FULL|SOL | 376 | 126 | 52 | 52.62 / 21.72 | UNDERPOWERED-BY-COUNT |
| FM-CALM|SOL | 56 | 34 | 18 | 14.2 / 7.52 | UNDERPOWERED-BY-COUNT |
| FM-RANGE|SOL | 309 | 85 | 38 | 35.5 / 15.87 | UNDERPOWERED-BY-COUNT |
| FM-NERV|SOL | 11 | 7 | 6 | 2.92 / 2.51 | UNDERPOWERED-BY-COUNT |
| S1+RF|SOL | 361 | 361 | 135 | 150.76 / 56.38 | AT-RISK |
| RF-HOLD|SOL | 251 | 251 | 251 | 104.82 / 104.82 | OK-BY-COUNT |
| FM-FULL|BASKET | 2294 | 909 | 389 | 379.61 / 162.45 | OK-BY-COUNT |
| FM-CALM|BASKET | 769 | 396 | 148 | 165.37 / 61.81 | AT-RISK |
| FM-RANGE|BASKET | 1359 | 447 | 261 | 186.67 / 109.0 | OK-BY-COUNT |
| FM-NERV|BASKET | 166 | 67 | 58 | 27.98 / 24.22 | UNDERPOWERED-BY-COUNT |
| S1+RF|BASKET | 2691 | 2691 | 932 | 1123.79 / 389.21 | OK-BY-COUNT |
| RF-HOLD|BASKET | 949 | 949 | 949 | 396.31 / 396.31 | OK-BY-COUNT |
| S2+RF|U27 | 365 | 118 | 109 | 49.28 / 45.52 | UNDERPOWERED-BY-COUNT |

Notes: RF-HOLD counts are the exact number of exposure segments (outcome-free), so UPPER = LOWER. S1+RF: S1 signals passing the regime filter (UPPER 1-bar hold, LOWER S1's 48-bar max hold, cap 5). S2+RF: column 2 = Sundays in Block A; UPPER = filtered pick-weeks, LOWER = new filtered picks; 257 of 365 Sundays had fewer than 10 eligible coins (S2 ranking starts about 2021-12).
FM sub-strategy split of UPPER: FM-FULL|BTC: {'CALM': 200, 'NERV': 32, 'RANGE': 180}; FM-FULL|ETH: {'CALM': 162, 'NERV': 27, 'RANGE': 182}; FM-FULL|SOL: {'RANGE': 85, 'CALM': 34, 'NERV': 7}; FM-FULL|BASKET: {'CALM': 396, 'NERV': 66, 'RANGE': 447}

References outside m (counts only): S1 unfiltered|BTC: UPPER 3115, LOWER 800; S1 unfiltered|ETH: UPPER 3179, LOWER 803; S1 unfiltered|SOL: UPPER 1157, LOWER 306; S1 unfiltered|BASKET: UPPER 7451, LOWER 1909; S2 unfiltered|U27: UPPER 392, LOWER 292

Confirmed-regime time shares in Block A from each coin's first eligible bar (bars): BTC (from 2017-03-01 14:00 UTC, 59931 bars): CALM 8671, RANGING 6812, NERVOUS 4848, FREE FALL 3960, UNKNOWN 35640; ETH (from 2017-03-01 14:00 UTC, 59931 bars): CALM 8620, RANGING 7804, NERVOUS 4224, FREE FALL 4444, UNKNOWN 34839; SOL (from 2021-09-15 14:00 UTC, 20115 bars): CALM 3389, RANGING 2839, NERVOUS 1078, FREE FALL 1274, UNKNOWN 11535

Structural reading (counts, not outcomes): 12 of 25 members are UNDERPOWERED-BY-COUNT (FM-CALM, FM-RANGE and FM-NERV on BTC and on ETH; all four FM variants on SOL; FM-NERV|BASKET; S2+RF|U27). 4 are AT-RISK (FM-FULL|BTC, FM-FULL|ETH, FM-CALM|BASKET, S1+RF|SOL). 9 are OK-BY-COUNT (S1+RF on BTC, ETH and BASKET; RF-HOLD on all four units; FM-FULL|BASKET; FM-RANGE|BASKET). Underpowered members stay in m = 25 (p = 1 if Block A n < 100) and are reported as 'insufficient sample', not as failures of the idea.
