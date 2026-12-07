# FIVE-YEAR LOOKBACK — hindsight lookback, NOT a gate pass

**INTERIM until data covers to 2027-01-01.** Run 2026-12-04T12:14:36-07:00. Amendment `five-year/AMENDMENT-2026-12-04-1200-FIVE-YEAR-WINDOW.md` sha256 7a811e3355b6f2dc87e27b0193bcca92036b9bd1e58a341c7bdf7c37ebaa4c30.

- Window 2022-01-01 00:00 MST to 2026-12-04 00:00 MST (exclusive). 70/30 split 2025-06-12 15:00 MDT: **block A (first 70%, less-contaminated in-sample)** = 2022-01-01 00:00 MST to 2025-06-12 15:00 MDT; **block B (last 30%, CONTAMINATED holdout)** = 2025-06-12 15:00 MDT to 2026-12-04 00:00 MST.
- **DISCLOSURE:** S1, S2 and the six fee-aware variants were chosen after seeing 2025-12 to 2026-12 data, which falls inside block B (the new 30% holdout). Block B is CONTAMINATED by that selection (reported mechanically, not clean evidence). Block A (2022 to mid-2025) is the less-contaminated evidence. Universe is a frozen 2026 snapshot (survivorship bias); Kraken spread proxy is the 2026-12-03 snapshot for all years.
- $1,000 start at 2022-01-01 (continuous book). Per-year and block rows are FRESH $1,000 books started at that date (primary, because the S1 books lose most equity within months at Kraken taker cost). Cost rows: {'pf': 'Kraken taker pass/fail (MAIN)', 'pf2x': '2x hurdle', 'maker': 'maker 0.80% RT + spread proxy: SENSITIVITY ONLY', 'gross': 'no costs'}. n_trials 8; Holm across all 8. Options: NOT MEASURED (Deribit terms; no data pulled).

## Gate check (pf row, fresh $1,000 per block; mechanical)

### Block B: 30% holdout, CONTAMINATED by selection (gate family)

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| S1_combined | 1044 | 34.4% | -987.75 | -21.71 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| S2_J1K1_stop2ATR | 235 | 32.8% | -168.52 | -1.94 | 0.973124 | 1.0 | True | False | False | False | False | FAIL |
| V1_S1_short_only | 1025 | 34.8% | -983.94 | -20.76 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V2_S1_min_move_3x | 1073 | 41.3% | -860.37 | -9.86 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V3_S1_wide_slow | 1085 | 26.6% | -985.98 | -15.40 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V4_S1_fee_cap_0.1pct | 1974 | 38.3% | -841.16 | -21.57 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V5_S2_biweekly | 123 | 35.0% | -87.46 | -1.06 | 0.854109 | 1.0 | True | False | False | False | False | FAIL |
| V6_S1_short_only_min_move_3x | 557 | 40.4% | -661.90 | -7.63 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |

### Block A: first 70%, less-contaminated in-sample block (Holm over its own 8 p-values)

| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| S1_combined | 1280 | 38.1% | -988.89 | -19.00 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| S2_J1K1_stop2ATR | 513 | 33.9% | -244.64 | -1.39 | 0.917767 | 1.0 | True | False | False | False | False | FAIL |
| V1_S1_short_only | 1205 | 38.3% | -984.59 | -18.75 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V2_S1_min_move_3x | 1460 | 40.4% | -936.36 | -11.78 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V3_S1_wide_slow | 1176 | 26.1% | -988.32 | -14.64 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V4_S1_fee_cap_0.1pct | 1867 | 39.6% | -840.78 | -16.89 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V5_S2_biweekly | 277 | 33.9% | -54.22 | -0.15 | 0.560351 | 1.0 | True | False | False | False | False | FAIL |
| V6_S1_short_only_min_move_3x | 1364 | 39.4% | -935.84 | -12.25 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |

Holm over full-window p-values (context only): S1_combined 1.0, S2_J1K1_stop2ATR 1.0, V1_S1_short_only 1.0, V2_S1_min_move_3x 1.0, V3_S1_wide_slow 1.0, V4_S1_fee_cap_0.1pct 1.0, V5_S2_biweekly 1.0, V6_S1_short_only_min_move_3x 1.0

## Five-year headline (continuous book from $1,000 on 2022-01-01)

### S1_combined: S1 trend_momentum v1 long+short, registered


| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 1288 | 37.9% | 95.17 | -990.06 | 9.94 | -99.01 | -5.45 | -19.28 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 2167 | 39.9% | 72.93 | -988.10 | 11.90 | -98.88 | -4.64 | -15.50 | 1.0000 |
| pf 2x hurdle | 631 | 26.9% | 17.71 | -990.28 | 9.72 | -99.03 | -5.61 | -22.86 | 1.0000 |
| gross | 10509 | 41.6% | 614.24 | 614.24 | 1,610.08 | -49.58 | 0.44 | 1.51 | 0.0657 |

### S2_J1K1_stop2ATR: S2 xs-momentum J1K1 long, lookback 2xATR14 stop overlay


| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 750 | 33.6% | 131.89 | -369.88 | 631.87 | -39.48 | -0.76 | -2.10 | 0.9821 |
| maker 0.80% RT (SENSITIVITY only) | 750 | 35.6% | 154.39 | -143.53 | 859.18 | -22.60 | -0.22 | -0.57 | 0.7148 |
| pf 2x hurdle | 733 | 29.9% | 97.77 | -658.30 | 341.10 | -66.25 | -1.76 | -4.92 | 1.0000 |
| gross | 750 | 39.1% | 181.44 | 181.44 | 1,185.66 | -17.09 | 0.37 | 1.07 | 0.1422 |

### V1_S1_short_only: S1 short-only (holdout-informed)
**Short-only choice is holdout-informed (seen on 2025-12..2026-12).**

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 1221 | 37.8% | 189.06 | -987.09 | 12.91 | -98.76 | -5.43 | -19.23 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 2142 | 41.9% | 241.00 | -984.00 | 16.00 | -98.52 | -4.49 | -14.81 | 1.0000 |
| pf 2x hurdle | 663 | 29.3% | 104.59 | -990.11 | 9.89 | -99.01 | -5.72 | -21.93 | 1.0000 |
| gross | 5354 | 43.0% | 1,472.38 | 1,472.38 | 2,466.01 | -22.23 | 0.72 | 2.84 | 0.0023 |

### V2_S1_min_move_3x: S1, skip if target distance < 3x pf RT cost


| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 1460 | 40.4% | 242.07 | -936.36 | 63.64 | -93.96 | -3.64 | -11.78 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 2561 | 40.4% | 154.62 | -936.11 | 63.89 | -94.25 | -2.87 | -8.85 | 1.0000 |
| pf 2x hurdle | 771 | 42.2% | 200.80 | -936.05 | 63.95 | -93.66 | -4.37 | -15.97 | 1.0000 |
| gross | 4595 | 41.5% | 30.77 | 30.77 | 1,030.01 | -42.60 | 0.16 | 0.51 | 0.3048 |

### V3_S1_wide_slow: S1, target 6 ATR, hold 96 h


| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 1187 | 25.9% | 71.48 | -990.20 | 9.80 | -99.07 | -4.12 | -15.02 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 2180 | 27.5% | 213.66 | -986.58 | 13.42 | -98.78 | -3.20 | -10.83 | 1.0000 |
| pf 2x hurdle | 681 | 27.5% | 109.14 | -990.20 | 9.80 | -99.02 | -4.62 | -17.01 | 1.0000 |
| gross | 6465 | 29.2% | 4,105.52 | 4,105.52 | 5,145.22 | -26.99 | 0.99 | 3.32 | 0.0005 |

### V4_S1_fee_cap_0.1pct: S1, notional capped so pf RT fee <= 0.1% equity


| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 1867 | 39.6% | 47.91 | -840.78 | 159.22 | -84.19 | -4.66 | -16.89 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 3446 | 39.6% | 24.22 | -840.56 | 159.44 | -84.49 | -4.08 | -14.03 | 1.0000 |
| pf 2x hurdle | 924 | 31.3% | 32.06 | -840.18 | 159.82 | -84.02 | -4.67 | -23.84 | 1.0000 |
| gross | 11725 | 41.7% | 40.32 | 40.32 | 1,039.11 | -25.98 | 0.13 | 0.44 | 0.3291 |

### V5_S2_biweekly: S2 J1K1 ranked every 2nd Sunday


| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 403 | 34.0% | 159.37 | -153.05 | 842.99 | -26.01 | -0.26 | -0.68 | 0.7515 |
| maker 0.80% RT (SENSITIVITY only) | 403 | 37.0% | 170.59 | -3.10 | 992.80 | -22.27 | 0.04 | 0.19 | 0.4240 |
| pf 2x hurdle | 402 | 30.3% | 137.18 | -394.67 | 601.81 | -41.49 | -0.86 | -2.42 | 0.9920 |
| gross | 403 | 37.7% | 182.79 | 182.79 | 1,178.63 | -18.09 | 0.36 | 1.11 | 0.1344 |

### V6_S1_short_only_min_move_3x: V1+V2 (holdout-informed)
**Short-only choice is holdout-informed (seen on 2025-12..2026-12).**

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 1366 | 39.4% | 152.48 | -936.00 | 64.00 | -93.93 | -3.57 | -12.25 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 2209 | 41.2% | 145.72 | -890.11 | 109.48 | -90.43 | -2.20 | -7.61 | 1.0000 |
| pf 2x hurdle | 705 | 37.4% | 160.24 | -936.64 | 63.36 | -93.82 | -4.45 | -16.97 | 1.0000 |
| gross | 2218 | 42.7% | 132.76 | 132.76 | 1,129.84 | -32.97 | 0.22 | 0.86 | 0.1956 |

## 2026-only slice (fresh $1,000 at 2026-01-01 through the latest day)

| strategy / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S1_combined / pf taker (MAIN) | 917 | 34.4% | 188.16 | -985.51 | 14.49 | -98.56 | -15.28 | -22.28 | 1.0000 |
| S1_combined / maker 0.80% RT (SENSITIVITY only) | 1775 | 42.1% | 234.40 | -954.64 | 45.36 | -95.74 | -9.71 | -12.69 | 1.0000 |
| S1_combined / gross | 2107 | 42.2% | 248.42 | 248.42 | 1,245.20 | -27.50 | 0.79 | 1.18 | 0.1186 |
| S2_J1K1_stop2ATR / pf taker (MAIN) | 148 | 29.1% | -37.39 | -139.91 | 862.49 | -19.36 | -1.37 | -1.91 | 0.9711 |
| S2_J1K1_stop2ATR / maker 0.80% RT (SENSITIVITY only) | 148 | 32.4% | -36.92 | -91.15 | 911.73 | -16.13 | -0.84 | -1.17 | 0.8790 |
| S2_J1K1_stop2ATR / gross | 148 | 36.5% | -36.40 | -36.40 | 967.04 | -12.57 | -0.27 | -0.40 | 0.6543 |
| V1_S1_short_only / pf taker (MAIN) | 855 | 36.3% | 147.28 | -967.34 | 32.66 | -96.73 | -14.17 | -19.23 | 1.0000 |
| V1_S1_short_only / maker 0.80% RT (SENSITIVITY only) | 1106 | 42.8% | 199.74 | -839.09 | 160.32 | -84.64 | -6.71 | -9.46 | 1.0000 |
| V1_S1_short_only / gross | 1177 | 44.0% | 475.98 | 475.98 | 1,472.18 | -18.25 | 1.45 | 2.36 | 0.0093 |
| V2_S1_min_move_3x / pf taker (MAIN) | 621 | 41.2% | 120.68 | -695.94 | 304.06 | -69.80 | -6.59 | -7.84 | 1.0000 |
| V2_S1_min_move_3x / maker 0.80% RT (SENSITIVITY only) | 627 | 41.6% | 87.77 | -454.70 | 545.30 | -46.68 | -3.28 | -3.92 | 1.0000 |
| V2_S1_min_move_3x / gross | 632 | 41.5% | 23.93 | 23.93 | 1,023.18 | -24.00 | 0.22 | 0.29 | 0.3845 |
| V3_S1_wide_slow / pf taker (MAIN) | 958 | 28.2% | 187.48 | -967.43 | 32.57 | -96.93 | -9.83 | -13.21 | 1.0000 |
| V3_S1_wide_slow / maker 0.80% RT (SENSITIVITY only) | 1232 | 28.2% | 234.78 | -848.66 | 152.29 | -86.41 | -4.94 | -6.70 | 1.0000 |
| V3_S1_wide_slow / gross | 1281 | 28.9% | 551.07 | 551.07 | 1,563.13 | -26.40 | 1.42 | 1.89 | 0.0297 |
| V4_S1_fee_cap_0.1pct / pf taker (MAIN) | 1916 | 36.2% | 43.37 | -840.05 | 159.95 | -84.01 | -15.60 | -23.84 | 1.0000 |
| V4_S1_fee_cap_0.1pct / maker 0.80% RT (SENSITIVITY only) | 2390 | 40.3% | 35.97 | -694.57 | 304.92 | -69.86 | -9.62 | -13.58 | 1.0000 |
| V4_S1_fee_cap_0.1pct / gross | 2392 | 41.4% | 36.42 | 36.42 | 1,035.21 | -11.03 | 0.34 | 0.51 | 0.3037 |
| V5_S2_biweekly / pf taker (MAIN) | 80 | 27.5% | -23.84 | -82.23 | 913.48 | -14.88 | -0.79 | -1.17 | 0.8780 |
| V5_S2_biweekly / maker 0.80% RT (SENSITIVITY only) | 80 | 31.2% | -23.46 | -53.98 | 942.13 | -13.05 | -0.51 | -0.72 | 0.7635 |
| V5_S2_biweekly / gross | 80 | 31.2% | -23.05 | -23.05 | 973.51 | -11.07 | -0.20 | -0.25 | 0.5976 |
| V6_S1_short_only_min_move_3x / pf taker (MAIN) | 286 | 42.7% | 60.98 | -420.01 | 579.99 | -42.00 | -4.06 | -5.34 | 1.0000 |
| V6_S1_short_only_min_move_3x / maker 0.80% RT (SENSITIVITY only) | 287 | 44.3% | 55.99 | -227.08 | 770.08 | -28.72 | -1.85 | -2.47 | 0.9929 |
| V6_S1_short_only_min_move_3x / gross | 287 | 44.6% | 54.83 | 54.83 | 1,052.11 | -16.56 | 0.42 | 0.66 | 0.2554 |

## Per-year table (each year a fresh $1,000 book; net after Kraken taker fees = pf)

| strategy | year | trades | win rate | pf net $ | pf end equity $ | pf max DD % | pf Sharpe | maker net $ (SENSITIVITY) | gross $ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| S1_combined | 2022 | 1239 | 39.4% | -980.23 | 19.62 | -98.05 | -12.30 | -943.01 | -95.88 |
| S1_combined | 2023 | 890 | 32.2% | -984.03 | 15.97 | -98.40 | -15.80 | -970.53 | -81.02 |
| S1_combined | 2024 | 991 | 33.7% | -980.37 | 19.63 | -98.05 | -14.85 | -954.03 | 297.10 |
| S1_combined | 2025 | 1157 | 38.4% | -979.54 | 20.46 | -97.95 | -12.68 | -944.52 | 322.45 |
| S1_combined | 2026 (to date) | 917 | 34.4% | -985.51 | 14.49 | -98.56 | -15.28 | -954.64 | 248.42 |
| S2_J1K1_stop2ATR | 2022 | 124 | 30.6% | -196.64 | 807.35 | -19.71 | -2.15 | -123.49 | -41.42 |
| S2_J1K1_stop2ATR | 2023 | 152 | 36.8% | 28.15 | 1,028.73 | -13.07 | 0.29 | 93.16 | 166.03 |
| S2_J1K1_stop2ATR | 2024 | 157 | 36.3% | -5.67 | 986.62 | -19.92 | -0.05 | 45.47 | 101.89 |
| S2_J1K1_stop2ATR | 2025 | 156 | 32.1% | -115.36 | 878.95 | -13.68 | -1.08 | -70.42 | -20.08 |
| S2_J1K1_stop2ATR | 2026 (to date) | 148 | 29.1% | -139.91 | 862.49 | -19.36 | -1.37 | -91.15 | -36.40 |
| V1_S1_short_only | 2022 | 942 | 42.1% | -921.77 | 77.63 | -92.52 | -8.54 | -692.77 | 363.41 |
| V1_S1_short_only | 2023 | 743 | 33.4% | -961.41 | 38.44 | -96.16 | -15.06 | -859.61 | -110.20 |
| V1_S1_short_only | 2024 | 938 | 39.3% | -955.29 | 44.71 | -95.60 | -11.57 | -818.12 | 244.05 |
| V1_S1_short_only | 2025 | 997 | 39.6% | -954.55 | 45.17 | -95.48 | -10.18 | -789.86 | 151.41 |
| V1_S1_short_only | 2026 (to date) | 855 | 36.3% | -967.34 | 32.66 | -96.73 | -14.17 | -839.09 | 475.98 |
| V2_S1_min_move_3x | 2022 | 978 | 41.5% | -812.58 | 187.42 | -82.33 | -6.14 | -569.38 | 202.71 |
| V2_S1_min_move_3x | 2023 | 647 | 38.8% | -739.08 | 259.94 | -74.89 | -6.43 | -524.30 | -94.62 |
| V2_S1_min_move_3x | 2024 | 1131 | 38.6% | -909.64 | 90.29 | -90.97 | -8.97 | -760.85 | -209.27 |
| V2_S1_min_move_3x | 2025 | 1038 | 41.3% | -845.66 | 154.34 | -85.05 | -6.55 | -598.48 | 186.93 |
| V2_S1_min_move_3x | 2026 (to date) | 621 | 41.2% | -695.94 | 304.06 | -69.80 | -6.59 | -454.70 | 23.93 |
| V3_S1_wide_slow | 2022 | 1044 | 26.3% | -963.44 | 36.71 | -96.53 | -7.26 | -790.62 | 426.79 |
| V3_S1_wide_slow | 2023 | 864 | 26.3% | -975.41 | 24.49 | -97.55 | -11.26 | -915.14 | -90.71 |
| V3_S1_wide_slow | 2024 | 1046 | 27.8% | -964.11 | 35.89 | -96.47 | -8.50 | -814.06 | 610.38 |
| V3_S1_wide_slow | 2025 | 1107 | 27.5% | -966.90 | 32.88 | -96.84 | -7.92 | -818.67 | 388.73 |
| V3_S1_wide_slow | 2026 (to date) | 958 | 28.2% | -967.43 | 32.57 | -96.93 | -9.83 | -848.66 | 551.07 |
| V4_S1_fee_cap_0.1pct | 2022 | 1867 | 39.6% | -840.78 | 159.22 | -84.19 | -11.80 | -648.05 | 28.95 |
| V4_S1_fee_cap_0.1pct | 2023 | 1748 | 33.3% | -841.01 | 158.99 | -84.10 | -14.83 | -736.95 | -115.12 |
| V4_S1_fee_cap_0.1pct | 2024 | 1874 | 38.7% | -840.52 | 159.48 | -84.07 | -13.00 | -712.20 | 39.75 |
| V4_S1_fee_cap_0.1pct | 2025 | 1917 | 39.2% | -840.63 | 159.37 | -84.26 | -11.43 | -673.36 | 74.78 |
| V4_S1_fee_cap_0.1pct | 2026 (to date) | 1916 | 36.2% | -840.05 | 159.95 | -84.01 | -15.60 | -694.57 | 36.42 |
| V5_S2_biweekly | 2022 | 57 | 28.1% | -115.46 | 883.18 | -12.17 | -1.48 | -79.40 | -40.77 |
| V5_S2_biweekly | 2023 | 87 | 41.4% | 137.00 | 1,128.06 | -12.95 | 1.00 | 179.13 | 225.25 |
| V5_S2_biweekly | 2024 | 86 | 33.7% | 43.32 | 1,037.03 | -14.54 | 0.40 | 72.97 | 104.96 |
| V5_S2_biweekly | 2025 | 79 | 32.9% | -133.86 | 863.74 | -13.74 | -1.38 | -112.98 | -90.28 |
| V5_S2_biweekly | 2026 (to date) | 80 | 27.5% | -82.23 | 913.48 | -14.88 | -0.79 | -53.98 | -23.05 |
| V6_S1_short_only_min_move_3x | 2022 | 573 | 42.6% | -597.04 | 402.96 | -62.01 | -3.74 | -293.55 | 262.43 |
| V6_S1_short_only_min_move_3x | 2023 | 234 | 31.2% | -482.17 | 515.89 | -48.41 | -5.23 | -343.68 | -160.86 |
| V6_S1_short_only_min_move_3x | 2024 | 521 | 38.4% | -670.66 | 329.34 | -67.35 | -5.59 | -460.80 | -66.60 |
| V6_S1_short_only_min_move_3x | 2025 | 587 | 39.5% | -672.28 | 327.72 | -68.54 | -4.99 | -424.98 | 97.02 |
| V6_S1_short_only_min_move_3x | 2026 (to date) | 286 | 42.7% | -420.01 | 579.99 | -42.00 | -4.06 | -227.08 | 54.83 |

## Blocks (fresh $1,000)

| strategy / block / row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S1_combined / A / pf taker (MAIN) | 1280 | 38.1% | 94.94 | -988.89 | 11.11 | -98.89 | -6.49 | -19.00 | 1.0000 |
| S1_combined / A / maker 0.80% RT (SENSITIVITY only) | 2136 | 40.2% | 72.51 | -985.44 | 14.56 | -98.64 | -5.38 | -14.95 | 1.0000 |
| S1_combined / A / pf 2x hurdle | 631 | 26.9% | 17.71 | -990.28 | 9.72 | -99.03 | -6.83 | -22.86 | 1.0000 |
| S1_combined / B contaminated / pf taker (MAIN) | 1044 | 34.4% | 152.73 | -987.75 | 12.25 | -98.79 | -11.93 | -21.71 | 1.0000 |
| S1_combined / B contaminated / maker 0.80% RT (SENSITIVITY only) | 1995 | 40.1% | 212.95 | -982.48 | 17.52 | -98.29 | -8.86 | -15.46 | 1.0000 |
| S1_combined / B contaminated / pf 2x hurdle | 522 | 18.6% | 120.73 | -989.03 | 10.97 | -98.90 | -10.83 | -24.45 | 1.0000 |
| S2_J1K1_stop2ATR / A / pf taker (MAIN) | 513 | 33.9% | 132.45 | -244.64 | 770.10 | -31.53 | -0.61 | -1.39 | 0.9178 |
| S2_J1K1_stop2ATR / A / maker 0.80% RT (SENSITIVITY only) | 513 | 35.7% | 156.42 | -58.06 | 961.08 | -17.70 | -0.05 | -0.15 | 0.5608 |
| S2_J1K1_stop2ATR / A / pf 2x hurdle | 506 | 29.8% | 92.23 | -519.68 | 488.91 | -53.48 | -1.65 | -3.68 | 0.9999 |
| S2_J1K1_stop2ATR / B contaminated / pf taker (MAIN) | 235 | 32.8% | -6.36 | -168.52 | 833.79 | -27.45 | -1.01 | -1.94 | 0.9731 |
| S2_J1K1_stop2ATR / B contaminated / maker 0.80% RT (SENSITIVITY only) | 235 | 35.3% | -7.76 | -94.75 | 908.12 | -22.60 | -0.51 | -0.99 | 0.8378 |
| S2_J1K1_stop2ATR / B contaminated / pf 2x hurdle | 235 | 30.2% | -3.51 | -302.47 | 698.93 | -36.52 | -2.00 | -3.93 | 0.9999 |
| V1_S1_short_only / A / pf taker (MAIN) | 1205 | 38.3% | 188.57 | -984.59 | 15.41 | -98.52 | -6.37 | -18.75 | 1.0000 |
| V1_S1_short_only / A / maker 0.80% RT (SENSITIVITY only) | 2055 | 41.8% | 240.07 | -976.37 | 23.63 | -97.81 | -4.95 | -13.75 | 1.0000 |
| V1_S1_short_only / A / pf 2x hurdle | 659 | 29.4% | 104.66 | -988.64 | 11.36 | -98.86 | -6.86 | -22.10 | 1.0000 |
| V1_S1_short_only / B contaminated / pf taker (MAIN) | 1025 | 34.8% | 6.86 | -983.94 | 16.06 | -98.41 | -11.07 | -20.76 | 1.0000 |
| V1_S1_short_only / B contaminated / maker 0.80% RT (SENSITIVITY only) | 1587 | 40.8% | 28.02 | -942.55 | 57.45 | -94.64 | -6.76 | -12.19 | 1.0000 |
| V1_S1_short_only / B contaminated / pf 2x hurdle | 504 | 18.3% | -22.84 | -986.82 | 13.18 | -98.68 | -11.09 | -25.91 | 1.0000 |
| V2_S1_min_move_3x / A / pf taker (MAIN) | 1460 | 40.4% | 242.07 | -936.36 | 63.64 | -93.96 | -4.38 | -11.78 | 1.0000 |
| V2_S1_min_move_3x / A / maker 0.80% RT (SENSITIVITY only) | 2561 | 40.4% | 154.62 | -936.11 | 63.89 | -94.25 | -3.44 | -8.85 | 1.0000 |
| V2_S1_min_move_3x / A / pf 2x hurdle | 771 | 42.2% | 200.80 | -936.05 | 63.95 | -93.66 | -5.28 | -15.97 | 1.0000 |
| V2_S1_min_move_3x / B contaminated / pf taker (MAIN) | 1073 | 41.3% | 226.66 | -860.37 | 139.63 | -86.38 | -6.26 | -9.86 | 1.0000 |
| V2_S1_min_move_3x / B contaminated / maker 0.80% RT (SENSITIVITY only) | 1087 | 41.8% | 214.47 | -621.05 | 378.95 | -64.58 | -2.88 | -4.75 | 1.0000 |
| V2_S1_min_move_3x / B contaminated / pf 2x hurdle | 733 | 41.7% | 176.69 | -935.91 | 64.09 | -93.65 | -9.68 | -16.68 | 1.0000 |
| V3_S1_wide_slow / A / pf taker (MAIN) | 1176 | 26.1% | 71.41 | -988.32 | 11.68 | -98.90 | -4.81 | -14.64 | 1.0000 |
| V3_S1_wide_slow / A / maker 0.80% RT (SENSITIVITY only) | 2121 | 27.3% | 212.07 | -982.27 | 17.73 | -98.40 | -3.61 | -10.31 | 1.0000 |
| V3_S1_wide_slow / A / pf 2x hurdle | 681 | 27.5% | 109.14 | -990.20 | 9.80 | -99.02 | -5.59 | -17.01 | 1.0000 |
| V3_S1_wide_slow / B contaminated / pf taker (MAIN) | 1085 | 26.6% | 41.35 | -985.98 | 14.02 | -98.63 | -8.13 | -15.40 | 1.0000 |
| V3_S1_wide_slow / B contaminated / maker 0.80% RT (SENSITIVITY only) | 1832 | 28.2% | 149.23 | -946.48 | 53.93 | -94.93 | -4.78 | -8.49 | 1.0000 |
| V3_S1_wide_slow / B contaminated / pf 2x hurdle | 518 | 21.2% | 8.29 | -989.23 | 10.77 | -98.94 | -10.16 | -20.84 | 1.0000 |
| V4_S1_fee_cap_0.1pct / A / pf taker (MAIN) | 1867 | 39.6% | 47.91 | -840.78 | 159.22 | -84.19 | -5.64 | -16.89 | 1.0000 |
| V4_S1_fee_cap_0.1pct / A / maker 0.80% RT (SENSITIVITY only) | 3446 | 39.6% | 24.22 | -840.56 | 159.44 | -84.49 | -4.92 | -14.03 | 1.0000 |
| V4_S1_fee_cap_0.1pct / A / pf 2x hurdle | 924 | 31.3% | 32.06 | -840.18 | 159.82 | -84.02 | -5.65 | -23.84 | 1.0000 |
| V4_S1_fee_cap_0.1pct / B contaminated / pf taker (MAIN) | 1974 | 38.3% | 100.00 | -841.16 | 158.84 | -84.20 | -9.93 | -21.57 | 1.0000 |
| V4_S1_fee_cap_0.1pct / B contaminated / maker 0.80% RT (SENSITIVITY only) | 3673 | 40.7% | 117.07 | -824.51 | 175.20 | -82.64 | -8.47 | -15.45 | 1.0000 |
| V4_S1_fee_cap_0.1pct / B contaminated / pf 2x hurdle | 977 | 21.7% | 78.26 | -841.24 | 158.76 | -84.12 | -9.65 | -30.02 | 1.0000 |
| V5_S2_biweekly / A / pf taker (MAIN) | 277 | 33.9% | 172.84 | -54.22 | 962.54 | -15.08 | -0.05 | -0.15 | 0.5604 |
| V5_S2_biweekly / A / maker 0.80% RT (SENSITIVITY only) | 277 | 37.2% | 186.08 | 62.91 | 1,082.59 | -13.52 | 0.27 | 0.54 | 0.2956 |
| V5_S2_biweekly / A / pf 2x hurdle | 276 | 30.1% | 147.26 | -256.24 | 755.72 | -26.26 | -0.68 | -1.52 | 0.9350 |
| V5_S2_biweekly / B contaminated / pf taker (MAIN) | 123 | 35.0% | 2.72 | -87.46 | 908.28 | -20.96 | -0.52 | -1.06 | 0.8541 |
| V5_S2_biweekly / B contaminated / maker 0.80% RT (SENSITIVITY only) | 123 | 37.4% | 2.39 | -45.08 | 950.99 | -18.23 | -0.24 | -0.47 | 0.6818 |
| V5_S2_biweekly / B contaminated / pf 2x hurdle | 123 | 31.7% | 3.43 | -169.15 | 826.01 | -26.31 | -1.06 | -2.29 | 0.9881 |
| V6_S1_short_only_min_move_3x / A / pf taker (MAIN) | 1364 | 39.4% | 152.32 | -935.84 | 64.16 | -93.91 | -4.29 | -12.25 | 1.0000 |
| V6_S1_short_only_min_move_3x / A / maker 0.80% RT (SENSITIVITY only) | 1651 | 40.9% | 132.98 | -810.19 | 190.81 | -83.16 | -2.21 | -6.60 | 1.0000 |
| V6_S1_short_only_min_move_3x / A / pf 2x hurdle | 705 | 37.4% | 160.24 | -936.64 | 63.36 | -93.82 | -5.37 | -16.97 | 1.0000 |
| V6_S1_short_only_min_move_3x / B contaminated / pf taker (MAIN) | 557 | 40.4% | 75.90 | -661.90 | 338.10 | -67.01 | -4.82 | -7.63 | 1.0000 |
| V6_S1_short_only_min_move_3x / B contaminated / maker 0.80% RT (SENSITIVITY only) | 563 | 41.9% | 73.02 | -415.63 | 582.22 | -45.29 | -2.21 | -3.70 | 0.9999 |
| V6_S1_short_only_min_move_3x / B contaminated / pf 2x hurdle | 543 | 37.6% | 45.72 | -896.27 | 103.73 | -89.72 | -9.26 | -16.19 | 1.0000 |

## S1 combined: long vs short trades (pf, continuous book; trade-level split)

| side | slice | trades | win rate | gross $ | net $ | t |
|---|---|---:|---:|---:|---:|---:|
| long | full_run | 688 | 36.0% | 12.16 | -576.14 | -15.55 |
| long | y2022 | 655 | 37.9% | 11.96 | -569.69 | -14.11 |
| long | y2023 | 26 | 0.0% | -0.08 | -5.52 | -10.29 |
| long | y2024 | 0 | not measured | 0 | 0 | not measured |
| long | y2025 | 4 | 0.0% | 0.31 | -0.40 | -11.88 |
| long | y2026 | 3 | 0.0% | -0.02 | -0.53 | -4.90 |
| long | block_A_first70 | 682 | 36.4% | 11.96 | -575.30 | -15.27 |
| long | block_B_last30 | 6 | 0.0% | 0.20 | -0.84 | -5.83 |
| short | full_run | 600 | 40.0% | 83.01 | -413.92 | -11.65 |
| short | y2022 | 585 | 41.0% | 83.21 | -410.85 | -10.88 |
| short | y2023 | 12 | 0.0% | -0.31 | -2.65 | -7.29 |
| short | y2024 | 1 | 0.0% | 0.08 | -0.09 | not measured |
| short | y2025 | 1 | 0.0% | 0.08 | -0.09 | not measured |
| short | y2026 | 1 | 0.0% | -0.05 | -0.23 | not measured |
| short | block_A_first70 | 598 | 40.1% | 82.98 | -413.60 | -11.55 |
| short | block_B_last30 | 2 | 0.0% | 0.03 | -0.32 | not measured |

## Per-coin (pf, continuous book): top 3 and bottom 3 by net $

- S1_combined: top [('AAVE', 46, 10.084), ('SHIB', 25, 2.1597), ('NEAR', 1, -0.362)]; bottom [('SOL', 109, -91.5435), ('ETH', 143, -119.0844), ('BTC', 189, -193.7082)]
- S2_J1K1_stop2ATR: top [('BCH', 49, 16.5682), ('ADA', 27, 16.473), ('NEAR', 27, 16.1716)]; bottom [('BTC', 54, -49.5226), ('LTC', 47, -64.6286), ('XRP', 39, -121.0292)]

## Coin first dates (Coinbase USD; coins enter when history starts)

A first daily date of 2020-10-01 is the start of the fetched window (the coin listed earlier; archive start dates are in raw/history/README.md), not its listing date. Hourly rows are contiguous from the first hourly bar (no missing hours).

| coin | first daily bar (UTC) | daily rows | first hourly bar used (UTC) | hourly rows |
|---|---|---:|---|---:|
| BTC | 2020-10-01 | 2255 | 2021-11-15 00:00 | 44299 |
| ETH | 2020-10-01 | 2255 | 2021-11-15 00:00 | 44299 |
| SOL | 2021-06-17 | 1996 | 2021-11-15 00:00 | 44299 |
| XRP | 2020-10-01 | 2255 | 2021-11-15 00:00 | 44299 |
| DOGE | 2021-06-03 | 2010 | 2021-11-15 00:00 | 44299 |
| ADA | 2021-03-18 | 2087 | 2021-11-15 00:00 | 44299 |
| AVAX | 2021-09-30 | 1891 | 2021-11-15 00:00 | 44299 |
| LINK | 2020-10-01 | 2255 | 2021-11-15 00:00 | 44299 |
| DOT | 2021-06-16 | 1997 | 2021-11-15 00:00 | 44299 |
| LTC | 2020-10-01 | 2255 | 2021-11-15 00:00 | 44299 |
| BCH | 2020-10-01 | 2255 | 2021-11-15 00:00 | 44299 |
| POL | 2024-09-04 | 821 | 2024-09-04 00:00 | 19723 |
| UNI | 2020-10-01 | 2255 | 2021-11-15 00:00 | 44299 |
| ATOM | 2020-10-01 | 2255 | 2021-11-15 00:00 | 44299 |
| XLM | 2020-10-01 | 2255 | 2021-11-15 00:00 | 44299 |
| AAVE | 2020-12-15 | 2180 | 2021-11-15 00:00 | 44299 |
| NEAR | 2022-09-01 | 1555 | 2022-09-01 00:00 | 37339 |
| SHIB | 2021-09-09 | 1912 | 2021-11-15 00:00 | 44299 |
| APT | 2022-10-19 | 1507 | 2022-10-19 00:00 | 36187 |
| SUI | 2023-05-18 | 1296 | 2023-05-18 00:00 | 31123 |
| FIL | 2020-12-09 | 2186 | 2021-11-15 00:00 | 44299 |
| ETC | 2020-10-01 | 2255 | 2021-11-15 00:00 | 44299 |
| HBAR | 2022-10-13 | 1513 | 2022-10-13 00:00 | 36331 |
| BONK | 2023-12-14 | 1086 | 2023-12-14 00:00 | 26083 |
| WIF | 2024-11-13 | 751 | 2024-11-13 00:00 | 18043 |
| TRUMP | 2025-01-21 | 682 | 2025-01-21 00:00 | 16387 |
| PEPE | 2024-11-13 | 751 | 2024-11-13 00:00 | 18043 |

## Not measured / caveats
- Options (Deribit terms). Historical Kraken spreads and fee tiers (2026-12-03 snapshot proxy for all years; fee-only lower bound for POL, ATOM, NEAR, SHIB, APT, FIL, ETC, HBAR). Short borrow/funding. Maker fill rates (maker row assumes every leg fills as maker).
- Survivorship: universe is a frozen 2026 snapshot (MATIC and other delisted coins absent). Coinbase hours with no trades are not filled; S1 needs 300 contiguous bars. S2 needs >=10 eligible names with 365 daily bars (early 2022 uses fewer coins).
- DSR/PBO/permutation not computed (descriptive).

<!-- BEGIN BH-FEE-V4 -->
## Buy-and-hold benchmarks (lump-sum; $1,000; Kraken taker MAIN)

One buy at the OPEN of the first Coinbase 1h bar at or after the window start; one sell at the CLOSE of the last 1h bar that closes at or before window end. Basket is equal-weight BTC/ETH/SOL (1/3 each at the buy; no rebalancing). Same daily Sharpe method as the strategies (mean daily simple equity return / sample SD × √365, rf 0).

SOL listing date is 2021-06-17. The five-year hourly file's first bar is 2021-11-14 17:00 MST (2021-11-15 00:00 UTC). The first bar actually used for the five-year window is 2022-01-01 00:00 MST for BTC (open 46,982.82), ETH (open 3,710.33) and SOL (open 172.42).

### Five-year continuous (2022-01-01 00:00 MST to 2026-12-04 00:00 MST), pf taker MAIN, start $1,000

| line | net $ | end equity $ | max DD % | Sharpe |
|---|---:|---:|---:|---:|
| S1 combined (continuous) | -990.06 | 9.94 | -99.01 | -5.4524 |
| S2 J1K1 + 2×ATR14 stop (continuous) | -369.88 | 631.87 | -39.48 | -0.7563 |
| V5 S2 biweekly (continuous) | -153.05 | 842.99 | -26.01 | -0.2646 |
| B&H BTC | 74.87 | 1,074.87 | -67.14 | 0.2819 |
| B&H ETH | -588.28 | 411.72 | -75.26 | 0.0803 |
| B&H SOL | -614.16 | 385.84 | -94.65 | 0.2759 |
| B&H basket | -375.86 | 624.14 | -77.17 | 0.1439 |

### 2026-only fresh $1,000 (2026-01-01 to 2026-12-04 00:00 MST), pf taker MAIN

| line | net $ | end equity $ | max DD % | Sharpe |
|---|---:|---:|---:|---:|
| S1 combined (fresh 2026) | -985.51 | 14.49 | -98.56 | -15.2790 |
| S2 (fresh 2026) | -139.91 | 862.49 | -19.36 | -1.3692 |
| V5 (fresh 2026) | -82.23 | 913.48 | -14.88 | -0.7928 |
| B&H BTC | -422.80 | 577.20 | -47.08 | -1.1487 |
| B&H ETH | -485.83 | 514.17 | -53.80 | -0.9617 |
| B&H SOL | -466.42 | 533.58 | -56.74 | -0.7947 |
| B&H basket | -458.35 | 541.65 | -51.41 | -1.0324 |

### Per-year fresh $1,000, pf taker MAIN (net $)

| line | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|
| S1 combined | -980.23 | -984.03 | -980.37 | -979.54 | -985.51 |
| S2 | -196.64 | 28.15 | -5.67 | -115.36 | -139.91 |
| V5 | -115.46 | 137.00 | 43.32 | -133.86 | -82.23 |
| B&H BTC | -653.91 | 1,522.66 | 1,170.09 | -80.12 | -422.80 |
| B&H ETH | -683.42 | 880.37 | 439.87 | -124.61 | -485.83 |
| B&H SOL | -944.20 | 9,297.05 | 825.57 | -353.92 | -466.42 |
| B&H basket | -760.51 | 3,900.03 | 811.84 | -186.22 | -458.35 |

### 70/30 fresh $1,000, pf taker MAIN

| line | net $ | end equity $ | max DD % | Sharpe |
|---|---:|---:|---:|---:|
| S1 block A (less-contaminated) | -988.89 | 11.11 | -98.89 | -6.4938 |
| S1 block B (CONTAMINATED holdout) | -987.75 | 12.25 | -98.79 | -11.9344 |
| S2 block A (less-contaminated) | -244.64 | 770.10 | -31.53 | -0.6066 |
| S2 block B (CONTAMINATED holdout) | -168.52 | 833.79 | -27.45 | -1.0109 |
| V5 block A (less-contaminated) | -54.22 | 962.54 | -15.08 | -0.0511 |
| V5 block B (CONTAMINATED holdout) | -87.46 | 908.28 | -20.96 | -0.5152 |

Block B is contaminated for S1, S2 and the fee-aware variants (those rules were chosen after seeing 2025-12 to 2026-12). B&H has no selection step.

## Official Kraken Pro fee note (sensitivity, not a pass/fail change)

Quoted from the official Kraken Pro fees page [https://www.kraken.com/pro/fees](https://www.kraken.com/pro/fees), fetched 2026-12-04 12:25:53 MST (local snapshot sha256 `5efa6d1d377df3018863322addc42438ea1d85987fdc3af1327cae47d3c11bf3`, file `lookback-2026/terms/kraken-pro-fees-2026-12-04-1225MST.html`). JSON-LD / page quote: Spot fees, Tier 1: "0.40% maker, 0.80% taker".

The Owner's actual fee tier is unknown and is not assumed. Pass/fail stays on the registered COST-RULE-2026-12-03-2326 row: max(2 × 0.80% taker + measured Kraken spread, 0.70% floor). The official base-tier taker (0.80%/side both legs) plus the same measured spread **equals that MAIN row by construction**. The official base-tier maker (0.40%/side both legs) plus the same spread is a **sensitivity only** (0.80% RT + spread; maker fills were not demonstrated, and stop exits would still be taker).

| book | MAIN: 2326 / official taker both legs + spread, net $ | (a) official maker both legs + same spread, net $ | (b) official taker both legs + spread, net $ | note |
|---|---:|---:|---:|---|
| S1 combined, five-year continuous | -990.06 | -988.10 | -990.06 | (b) equals MAIN by construction |
| S2, five-year continuous | -369.88 | -143.53 | -369.88 | (b) equals MAIN by construction |
| V5, five-year continuous | -153.05 | -3.10 | -153.05 | (b) equals MAIN by construction |
| B&H BTC, five-year | 74.87 | 83.50 | 74.87 | (b) equals MAIN by construction |
| B&H ETH, five-year | -588.28 | -584.97 | -588.28 | (b) equals MAIN by construction |
| B&H SOL, five-year | -614.16 | -611.06 | -614.16 | (b) equals MAIN by construction |
| B&H basket, five-year | -375.86 | -370.84 | -375.86 | (b) equals MAIN by construction |

## V4 fee-cap investigation (five-year)

V4 (S1 with a 0.1% of equity fee cap) ends at almost the same equity in every fresh $1,000 year of the five-year run: pf end equity 159.22 (2022), 158.99 (2023), 159.48 (2024), 159.37 (2025), 159.95 (2026); nets about −$841. The continuous five-year book also ends at 159.22 (net −840.78, 1,867 trades).

This is the mechanical intersection of the 0.1% fee cap and the $10 minimum notional, not a code bug. Notional is capped at 0.001 × equity / round-trip, so the cap meets the $10 floor when equity ≈ 10 × RT / 0.001. With RT near 1.63%, that floor is about $163; the observed minimum equity_after in the continuous pf trade file is 159.217. The last trade of the continuous book is APT, 2022-11-27 17:00 MST, stop exit, equity 159.22; after that the book cannot open a new position. Each fresh year bleeds independently to the same floor. No code change was made and no amendment was filed (the rule is doing what the plan described).

On the fee-aware (Dec 2025 onward) 2026-rebased book, V4 pf also ends at 159.95 (net −840.05), the same floor.
<!-- END BH-FEE-V4 -->

## Charts
- charts/overlay.png; charts/<strategy>.png
