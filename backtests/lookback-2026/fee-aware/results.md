# FEE-AWARE PASS — hindsight lookback, NOT a gate pass

**INTERIM until data covers to 2027-01-01.** Run 2026-12-04T12:14:14-07:00. Plan `fee-aware/PLAN-2026-12-04-1205-fee-aware.md` sha256 1ae3c6fcffa7b4bf4a7374ade0656e5913d87d4b9b8676d334b01be3523abff7.

- Window 2025-12-01 00:00 MST to 2026-12-04 00:00 MST (exclusive). Headline year starts 2026-01-01 00:00 MST. 70/30 split at 2026-08-15 15:00 MDT; block B (holdout) = 2026-08-15 15:00 MDT to 2026-12-04 00:00 MST. $1,000 start. Equity carried continuously from 2025-12-01; the 2026 headline is also rebased to a fresh $1,000 at 2026-01-01; Dec 2025 is its own line.
- **DISCLOSURE:** Motivation (S1 short-side gross +$476, t 2.36) was seen on the full window including the holdout block. Short-only variants (V1, V6) are holdout-informed; V2-V5 were chosen with knowledge of the full window too. Block B results are a time-split report, NOT clean out-of-sample evidence.
- Cost rows: {'pf': 'Kraken taker pass/fail (MAIN)', 'pf2x': '2x pf (hurdle)', 'maker': 'Kraken maker-maker 0.80% RT + measured spread proxy: SENSITIVITY ONLY, maker fills not demonstrated', 'gross': 'no costs'}
- n_trials = 6 (Holm across all 6). Options: NOT MEASURED (Deribit terms; no data pulled).

## Gate check summary (block B holdout = fresh $1,000 run, pf taker row; mechanical, NOT clean evidence)

| variant | block B trades | net $ | t | raw p | **Holm p (6)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |
|---|---:|---:|---:|---:|---:|---|---|---|---|---|---|
| V1_S1_short_only | 336 | -632.53 | -8.89 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V2_S1_min_move_3x | 341 | -532.83 | -6.76 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V3_S1_wide_slow | 410 | -680.14 | -6.65 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V4_S1_fee_cap_0.1pct | 799 | -532.63 | -13.42 | 1.000000 | 1.0 | True | False | False | False | False | FAIL |
| V5_S2_biweekly | 24 | 47.95 | 0.93 | 0.181802 | 1.0 | False | False | True | False | True | FAIL (insufficient sample: n < 100) |
| V6_S1_short_only_min_move_3x | 146 | -296.56 | -4.85 | 0.999998 | 1.0 | True | False | False | False | False | FAIL |

No variant passes. V1 and V6 (short-only) are holdout-informed. Holm over the full-window p-values (hindsight context): V1_S1_short_only 1.0, V2_S1_min_move_3x 1.0, V3_S1_wide_slow 1.0, V4_S1_fee_cap_0.1pct 1.0, V5_S2_biweekly 1.0, V6_S1_short_only_min_move_3x 1.0

## V1_S1_short_only: S1 short-only, registered rules
**HOLDOUT-INFORMED: short-only choice came from a result seen on the full window incl. block B.**

Chart: charts/V1_S1_short_only.png. Trades CSV (equity_after per trade): outputs/V1_S1_short_only_pf_trades.csv

### Full run, continuous book from 2025-12-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 866 | 35.5% | 95.77 | -972.64 | 27.36 | -97.26 | -13.57 | -20.07 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 1195 | 41.8% | 137.87 | -873.42 | 126.11 | -87.71 | -6.98 | -10.32 | not measured |
| pf 2x hurdle | 494 | 15.8% | 45.70 | -986.10 | 13.90 | -98.61 | -14.06 | -25.51 | not measured |
| gross | 1287 | 43.2% | 383.78 | 383.78 | 1,380.22 | -18.34 | 1.15 | 1.95 | not measured |

### Dec 2025 line (continuous book)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 95 | 34.7% | 0.29 | -300.97 | 713.70 | -28.63 | -14.10 | -6.46 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 101 | 37.6% | -10.55 | -185.76 | 828.62 | -18.19 | -8.04 | -3.71 | not measured |
| pf 2x hurdle | 88 | 15.9% | 4.25 | -488.37 | 521.12 | -47.89 | -22.42 | -11.05 | not measured |
| gross | 112 | 35.7% | -61.22 | -61.22 | 952.02 | -12.21 | -1.67 | -1.07 | not measured |

### 2026 headline slice of the continuous book

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 771 | 35.5% | 95.47 | -671.67 | 27.36 | -96.17 | -13.51 | -19.00 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 1094 | 42.2% | 148.42 | -687.66 | 126.11 | -85.16 | -6.89 | -9.67 | not measured |
| pf 2x hurdle | 406 | 15.8% | 41.45 | -497.72 | 13.90 | -97.33 | -13.41 | -23.11 | not measured |
| gross | 1175 | 43.9% | 445.00 | 445.00 | 1,380.22 | -18.34 | 1.40 | 2.35 | not measured |

### 2026 headline rebased to fresh $1,000 on 2026-01-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 855 | 36.3% | 147.28 | -967.34 | 32.66 | -96.73 | -14.17 | -19.23 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 1106 | 42.8% | 199.74 | -839.09 | 160.32 | -84.64 | -6.71 | -9.46 | 1.0000 |
| pf 2x hurdle | 477 | 14.3% | 82.47 | -985.44 | 14.56 | -98.54 | -14.76 | -25.38 | 1.0000 |
| gross | 1177 | 44.0% | 475.98 | 475.98 | 1,472.18 | -18.25 | 1.45 | 2.36 | 0.0093 |

### Block A first 70% (fresh $1,000)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 788 | 35.8% | 96.18 | -955.15 | 44.64 | -95.54 | -15.42 | -18.32 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 857 | 40.4% | 115.53 | -797.63 | 201.77 | -79.82 | -7.75 | -9.63 | 1.0000 |
| pf 2x hurdle | 492 | 15.9% | 45.66 | -985.27 | 14.73 | -98.53 | -19.08 | -25.62 | 1.0000 |
| gross | 913 | 42.1% | 148.24 | 148.24 | 1,146.97 | -18.34 | 0.75 | 1.07 | 0.1420 |

### **Block B last 30% holdout (fresh $1,000; time split, not clean)**

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 336 | 43.5% | 77.46 | -632.53 | 365.72 | -63.43 | -11.88 | -8.89 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 356 | 45.2% | 90.01 | -388.47 | 609.28 | -40.24 | -5.56 | -4.37 | 1.0000 |
| pf 2x hurdle | 290 | 25.5% | 60.42 | -847.02 | 152.98 | -84.70 | -19.93 | -15.61 | 1.0000 |
| gross | 374 | 45.7% | 175.24 | 175.24 | 1,172.21 | -15.08 | 1.79 | 1.66 | 0.0492 |

Per-coin (pf, continuous): top 3 [('SUI', 10, -1.5587), ('SHIB', 13, -5.1057), ('BONK', 11, -7.5949)]; bottom 3 [('ETH', 71, -65.0219), ('DOGE', 37, -67.6055), ('BTC', 99, -105.4622)]. Entry skips (pf): {'max_open': 1426, 'already_open_on_coin': 576, 'exposure_cap_full_or_min_notional': 3707, 'daily_loss_stop': 353}.

## V2_S1_min_move_3x: S1 long+short, skip if target distance < 3x pf round-trip cost


Chart: charts/V2_S1_min_move_3x.png. Trades CSV (equity_after per trade): outputs/V2_S1_min_move_3x_pf_trades.csv

### Full run, continuous book from 2025-12-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 653 | 40.6% | 72.02 | -727.83 | 272.17 | -72.78 | -6.71 | -8.38 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 664 | 40.7% | 19.18 | -509.86 | 490.14 | -50.99 | -3.52 | -4.51 | not measured |
| pf 2x hurdle | 610 | 38.0% | 46.85 | -920.66 | 79.34 | -92.07 | -12.00 | -16.95 | not measured |
| gross | 669 | 40.8% | -38.21 | -38.21 | 961.08 | -24.00 | -0.08 | -0.12 | not measured |

### Dec 2025 line (continuous book)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 32 | 28.1% | -36.01 | -104.86 | 895.14 | -10.95 | -8.53 | -3.40 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 37 | 24.3% | -59.70 | -101.15 | 898.85 | -10.68 | -6.02 | -3.19 | not measured |
| pf 2x hurdle | 32 | 28.1% | -35.43 | -168.61 | 831.39 | -17.16 | -12.39 | -5.60 | not measured |
| gross | 37 | 29.7% | -60.69 | -60.69 | 939.31 | -6.77 | -4.18 | -1.88 | not measured |

### 2026 headline slice of the continuous book

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 621 | 41.2% | 108.03 | -622.97 | 272.17 | -69.80 | -6.59 | -7.84 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 627 | 41.6% | 78.89 | -408.71 | 490.14 | -46.68 | -3.28 | -3.92 | not measured |
| pf 2x hurdle | 578 | 38.6% | 82.28 | -752.05 | 79.34 | -90.46 | -11.98 | -16.13 | not measured |
| gross | 632 | 41.5% | 22.48 | 22.48 | 961.08 | -24.00 | 0.22 | 0.29 | not measured |

### 2026 headline rebased to fresh $1,000 on 2026-01-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 621 | 41.2% | 120.68 | -695.94 | 304.06 | -69.80 | -6.59 | -7.84 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 627 | 41.6% | 87.77 | -454.70 | 545.30 | -46.68 | -3.28 | -3.92 | 1.0000 |
| pf 2x hurdle | 577 | 38.8% | 101.01 | -902.16 | 97.84 | -90.22 | -12.13 | -15.97 | 1.0000 |
| gross | 632 | 41.5% | 23.93 | 23.93 | 1,023.18 | -24.00 | 0.22 | 0.29 | 0.3845 |

### Block A first 70% (fresh $1,000)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 312 | 42.0% | 73.07 | -417.41 | 582.59 | -41.84 | -5.22 | -5.05 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 321 | 42.1% | 39.78 | -249.76 | 750.24 | -25.18 | -2.47 | -2.62 | 0.9954 |
| pf 2x hurdle | 312 | 39.4% | 52.96 | -692.37 | 307.63 | -69.24 | -10.50 | -11.04 | 1.0000 |
| gross | 322 | 42.5% | 46.08 | 46.08 | 1,046.08 | -8.56 | 0.45 | 0.51 | 0.3066 |

### **Block B last 30% holdout (fresh $1,000; time split, not clean)**

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 341 | 39.3% | -1.82 | -532.83 | 467.17 | -53.28 | -9.64 | -6.76 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 343 | 39.4% | -27.45 | -346.69 | 653.31 | -35.75 | -5.32 | -3.73 | 0.9999 |
| pf 2x hurdle | 301 | 37.5% | -8.78 | -733.12 | 266.88 | -73.31 | -16.86 | -12.54 | 1.0000 |
| gross | 347 | 39.2% | -80.58 | -80.58 | 918.75 | -24.00 | -0.87 | -0.64 | 0.7398 |

Per-coin (pf, continuous): top 3 [('XLM', 20, 10.2895), ('ETH', 7, 1.8585), ('DOGE', 13, 1.113)]; bottom 3 [('FIL', 46, -92.9588), ('NEAR', 89, -94.1131), ('APT', 57, -111.2552)]. Entry skips (pf): {'min_move_filter': 10393, 'already_open_on_coin': 466, 'max_open': 1003, 'daily_loss_stop': 131}.

## V3_S1_wide_slow: S1 long+short, stop 2 ATR, target 6 ATR, time stop 96 h


Chart: charts/V3_S1_wide_slow.png. Trades CSV (equity_after per trade): outputs/V3_S1_wide_slow_pf_trades.csv

### Full run, continuous book from 2025-12-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 922 | 26.5% | 31.81 | -975.35 | 24.65 | -97.53 | -10.30 | -14.79 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 1320 | 27.7% | 99.02 | -879.18 | 121.57 | -88.39 | -5.19 | -7.29 | not measured |
| pf 2x hurdle | 497 | 21.5% | -3.91 | -988.08 | 11.92 | -98.81 | -12.92 | -20.41 | not measured |
| gross | 1376 | 28.1% | 345.87 | 345.87 | 1,356.34 | -26.35 | 0.97 | 1.33 | not measured |

### Dec 2025 line (continuous book)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 99 | 21.2% | -81.28 | -349.31 | 687.52 | -32.92 | -12.44 | -6.57 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 100 | 20.0% | -79.39 | -226.33 | 811.20 | -21.50 | -7.24 | -3.89 | not measured |
| pf 2x hurdle | 89 | 14.6% | -94.33 | -538.18 | 490.48 | -51.95 | -24.77 | -11.38 | not measured |
| gross | 102 | 23.5% | -93.92 | -93.92 | 945.95 | -9.97 | -1.80 | -1.41 | not measured |

### 2026 headline slice of the continuous book

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 823 | 27.1% | 113.08 | -626.04 | 24.65 | -96.41 | -10.09 | -13.54 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 1220 | 28.3% | 178.41 | -652.86 | 121.57 | -85.98 | -5.03 | -6.57 | not measured |
| pf 2x hurdle | 408 | 23.0% | 90.42 | -449.90 | 11.92 | -97.57 | -12.05 | -17.73 | not measured |
| gross | 1274 | 28.4% | 439.79 | 439.79 | 1,356.34 | -26.35 | 1.19 | 1.73 | not measured |

### 2026 headline rebased to fresh $1,000 on 2026-01-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 958 | 28.2% | 187.48 | -967.43 | 32.57 | -96.93 | -9.83 | -13.21 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 1232 | 28.2% | 234.78 | -848.66 | 152.29 | -86.41 | -4.94 | -6.70 | 1.0000 |
| pf 2x hurdle | 490 | 23.3% | 216.42 | -987.70 | 12.30 | -98.78 | -13.70 | -20.38 | 1.0000 |
| gross | 1281 | 28.9% | 551.07 | 551.07 | 1,563.13 | -26.40 | 1.42 | 1.89 | 0.0297 |

### Block A first 70% (fresh $1,000)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 828 | 25.7% | 26.07 | -960.03 | 39.97 | -96.00 | -11.61 | -14.03 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 907 | 26.5% | 56.95 | -800.19 | 199.25 | -80.19 | -6.06 | -7.01 | 1.0000 |
| pf 2x hurdle | 493 | 21.7% | -3.65 | -986.24 | 13.76 | -98.62 | -16.67 | -20.40 | 1.0000 |
| gross | 932 | 27.4% | 94.44 | 94.44 | 1,095.42 | -26.35 | 0.53 | 0.60 | 0.2741 |

### **Block B last 30% holdout (fresh $1,000; time split, not clean)**

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 410 | 29.8% | 188.95 | -680.14 | 319.86 | -68.01 | -9.20 | -6.65 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 426 | 29.3% | 106.37 | -446.69 | 556.80 | -46.67 | -4.44 | -3.43 | 0.9997 |
| pf 2x hurdle | 362 | 29.0% | 180.93 | -882.35 | 117.65 | -88.24 | -16.97 | -12.37 | 1.0000 |
| gross | 445 | 29.9% | 269.65 | 269.65 | 1,279.53 | -21.49 | 2.05 | 1.60 | 0.0553 |

Per-coin (pf, continuous): top 3 [('BONK', 8, 5.0341), ('ADA', 35, -4.2169), ('SUI', 7, -7.9386)]; bottom 3 [('LTC', 43, -75.0996), ('ETH', 77, -100.286), ('BTC', 116, -159.6347)]. Entry skips (pf): {'max_open': 2987, 'daily_loss_stop': 1446, 'already_open_on_coin': 963, 'exposure_cap_full_or_min_notional': 6328}.

## V4_S1_fee_cap_0.1pct: S1 long+short, position notional capped so pf round-trip fee <= 0.1% of equity


Chart: charts/V4_S1_fee_cap_0.1pct.png. Trades CSV (equity_after per trade): outputs/V4_S1_fee_cap_0.1pct_pf_trades.csv

### Full run, continuous book from 2025-12-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 1803 | 34.1% | 3.50 | -840.07 | 159.93 | -84.01 | -14.41 | -26.10 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 2593 | 40.0% | 12.59 | -730.49 | 269.06 | -73.09 | -9.72 | -14.52 | not measured |
| pf 2x hurdle | 926 | 15.2% | 23.24 | -840.31 | 159.69 | -84.03 | -11.88 | -34.59 | not measured |
| gross | 2596 | 41.1% | 13.94 | 13.94 | 1,012.76 | -11.03 | 0.16 | 0.26 | not measured |

### Dec 2025 line (continuous book)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 202 | 32.7% | -20.46 | -202.09 | 802.93 | -19.71 | -16.80 | -9.75 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 203 | 36.0% | -22.43 | -120.94 | 883.70 | -12.03 | -10.41 | -5.57 | not measured |
| pf 2x hurdle | 183 | 14.8% | -12.50 | -318.05 | 687.67 | -31.23 | -27.28 | -17.17 | not measured |
| gross | 204 | 36.8% | -25.33 | -25.33 | 978.77 | -4.90 | -1.90 | -1.08 | not measured |

### 2026 headline slice of the continuous book

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 1601 | 34.2% | 23.96 | -637.99 | 159.93 | -80.08 | -14.21 | -24.24 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 2390 | 40.3% | 35.02 | -609.55 | 269.06 | -69.86 | -9.64 | -13.55 | not measured |
| pf 2x hurdle | 743 | 15.3% | 35.75 | -522.26 | 159.69 | -76.78 | -10.80 | -30.17 | not measured |
| gross | 2392 | 41.5% | 39.27 | 39.27 | 1,012.76 | -11.03 | 0.34 | 0.56 | not measured |

### 2026 headline rebased to fresh $1,000 on 2026-01-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 1916 | 36.2% | 43.37 | -840.05 | 159.95 | -84.01 | -15.60 | -23.84 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 2390 | 40.3% | 35.97 | -694.57 | 304.92 | -69.86 | -9.62 | -13.58 | 1.0000 |
| pf 2x hurdle | 924 | 13.4% | 44.85 | -840.22 | 159.78 | -84.02 | -12.58 | -36.07 | 1.0000 |
| gross | 2392 | 41.4% | 36.42 | 36.42 | 1,035.21 | -11.03 | 0.34 | 0.51 | 0.3037 |

### Block A first 70% (fresh $1,000)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 1791 | 34.1% | 3.47 | -838.17 | 161.71 | -83.83 | -19.56 | -25.96 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 1795 | 38.8% | -6.73 | -612.96 | 386.64 | -61.34 | -10.55 | -13.50 | 1.0000 |
| pf 2x hurdle | 926 | 15.2% | 23.24 | -840.31 | 159.69 | -84.03 | -15.52 | -34.59 | 1.0000 |
| gross | 1798 | 40.1% | -33.21 | -33.21 | 966.56 | -10.47 | -0.30 | -0.40 | 0.6553 |

### **Block B last 30% holdout (fresh $1,000; time split, not clean)**

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 799 | 39.3% | 43.72 | -532.63 | 466.36 | -53.36 | -16.25 | -13.42 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 799 | 42.6% | 49.17 | -304.49 | 694.35 | -30.56 | -8.09 | -6.41 | 1.0000 |
| pf 2x hurdle | 756 | 20.4% | 48.01 | -771.86 | 227.83 | -77.22 | -28.46 | -27.16 | 1.0000 |
| gross | 799 | 43.3% | 48.04 | 48.04 | 1,046.82 | -11.03 | 1.07 | 0.90 | 0.1843 |

Per-coin (pf, continuous): top 3 [('SUI', 18, 0.3882), ('SHIB', 33, -6.4014), ('BONK', 23, -10.9797)]; bottom 3 [('BTC', 152, -63.1249), ('ETH', 144, -67.8377), ('SOL', 145, -69.0884)]. Entry skips (pf): {'max_open': 6479, 'already_open_on_coin': 536, 'daily_loss_stop': 18, 'exposure_cap_full_or_min_notional': 3810}.

## V5_S2_biweekly: S2 J1K1 (2xATR stop overlay) ranked every 2nd Sunday (anchor 2025-12-07 UTC)


Chart: charts/V5_S2_biweekly.png. Trades CSV (equity_after per trade): outputs/V5_S2_biweekly_pf_trades.csv

### Full run, continuous book from 2025-12-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 87 | 28.7% | -25.46 | -87.88 | 907.86 | -14.88 | -0.81 | -1.26 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 87 | 32.2% | -25.13 | -57.81 | 938.32 | -13.05 | -0.52 | -0.78 | not measured |
| pf 2x hurdle | 87 | 24.1% | -26.11 | -147.03 | 848.00 | -18.54 | -1.39 | -2.27 | not measured |
| gross | 87 | 32.2% | -24.78 | -24.78 | 971.79 | -11.07 | -0.20 | -0.27 | not measured |

### Dec 2025 line (continuous book)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 7 | 42.9% | -1.77 | -6.16 | 986.05 | -1.98 | -3.22 | -0.76 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 7 | 42.9% | -1.76 | -4.04 | 987.45 | -1.90 | -2.91 | -0.49 | not measured |
| pf 2x hurdle | 7 | 28.6% | -1.77 | -10.54 | 983.14 | -2.17 | -3.82 | -1.35 | not measured |
| gross | 7 | 42.9% | -1.76 | -1.76 | 988.97 | -1.80 | -2.55 | -0.21 | not measured |

### 2026 headline slice of the continuous book

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 80 | 27.5% | -23.70 | -81.72 | 907.86 | -14.88 | -0.72 | -1.17 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 80 | 31.2% | -23.37 | -53.76 | 938.32 | -13.05 | -0.42 | -0.72 | not measured |
| pf 2x hurdle | 80 | 23.8% | -24.35 | -136.49 | 848.00 | -18.54 | -1.31 | -2.13 | not measured |
| gross | 80 | 31.2% | -23.01 | -23.01 | 971.79 | -11.07 | -0.11 | -0.25 | not measured |

### 2026 headline rebased to fresh $1,000 on 2026-01-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 80 | 27.5% | -23.84 | -82.23 | 913.48 | -14.88 | -0.79 | -1.17 | 0.8780 |
| maker 0.80% RT (SENSITIVITY only) | 80 | 31.2% | -23.46 | -53.98 | 942.13 | -13.05 | -0.51 | -0.72 | 0.7635 |
| pf 2x hurdle | 80 | 23.8% | -24.61 | -137.95 | 857.04 | -18.54 | -1.37 | -2.13 | 0.9817 |
| gross | 80 | 31.2% | -23.05 | -23.05 | 973.51 | -11.07 | -0.20 | -0.25 | 0.5976 |

### Block A first 70% (fresh $1,000)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 60 | 26.7% | -83.06 | -124.80 | 873.23 | -14.22 | -2.12 | -3.64 | 0.9997 |
| maker 0.80% RT (SENSITIVITY only) | 60 | 30.0% | -83.88 | -105.62 | 892.90 | -12.54 | -1.77 | -3.03 | 0.9982 |
| pf 2x hurdle | 60 | 20.0% | -81.38 | -163.15 | 833.93 | -17.61 | -2.81 | -4.91 | 1.0000 |
| gross | 60 | 30.0% | -84.78 | -84.78 | 914.30 | -10.71 | -1.39 | -2.39 | 0.9899 |

### **Block B last 30% holdout (fresh $1,000; time split, not clean)**

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 24 | 37.5% | 69.23 | 47.95 | 1,043.06 | -8.82 | 1.00 | 0.93 | 0.1818 |
| maker 0.80% RT (SENSITIVITY only) | 24 | 37.5% | 69.02 | 58.04 | 1,053.69 | -8.39 | 1.22 | 1.09 | 0.1431 |
| pf 2x hurdle | 24 | 37.5% | 69.63 | 27.45 | 1,021.47 | -9.71 | 0.53 | 0.58 | 0.2845 |
| gross | 24 | 37.5% | 68.81 | 68.81 | 1,065.05 | -7.93 | 1.46 | 1.26 | 0.1095 |

Per-coin (pf, continuous): top 3 [('NEAR', 6, 39.8727), ('SOL', 3, 14.655), ('DOGE', 5, 12.9122)]; bottom 3 [('PEPE', 5, -12.9218), ('LTC', 3, -16.4622), ('BCH', 6, -17.6395)]. Entry skips (pf): {}.

## V6_S1_short_only_min_move_3x: V1 + V2 combined
**HOLDOUT-INFORMED: short-only choice came from a result seen on the full window incl. block B.**

Chart: charts/V6_S1_short_only_min_move_3x.png. Trades CSV (equity_after per trade): outputs/V6_S1_short_only_min_move_3x_pf_trades.csv

### Full run, continuous book from 2025-12-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 307 | 41.7% | 37.67 | -458.29 | 541.71 | -45.83 | -4.21 | -5.82 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 313 | 42.5% | 8.50 | -283.70 | 713.67 | -30.77 | -2.12 | -3.10 | not measured |
| pf 2x hurdle | 302 | 37.4% | 37.62 | -711.68 | 288.32 | -71.17 | -7.78 | -11.88 | not measured |
| gross | 313 | 43.5% | 8.39 | 8.39 | 1,005.79 | -16.56 | 0.11 | 0.20 | not measured |

### Dec 2025 line (continuous book)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 21 | 28.6% | -19.29 | -65.99 | 934.01 | -7.08 | -5.87 | -2.57 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 26 | 23.1% | -43.39 | -73.26 | 926.74 | -7.91 | -4.47 | -2.74 | not measured |
| pf 2x hurdle | 21 | 28.6% | -19.07 | -110.52 | 889.48 | -11.37 | -8.85 | -4.35 | not measured |
| gross | 26 | 30.8% | -44.02 | -44.02 | 955.98 | -5.28 | -3.24 | -1.63 | not measured |

### 2026 headline slice of the continuous book

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 286 | 42.7% | 56.96 | -392.30 | 541.71 | -42.00 | -4.06 | -5.34 | not measured |
| maker 0.80% RT (SENSITIVITY only) | 287 | 44.3% | 51.89 | -210.44 | 713.67 | -28.72 | -1.85 | -2.47 | not measured |
| pf 2x hurdle | 281 | 38.1% | 56.69 | -601.16 | 288.32 | -67.59 | -7.67 | -11.14 | not measured |
| gross | 287 | 44.6% | 52.41 | 52.41 | 1,005.79 | -16.56 | 0.42 | 0.66 | not measured |

### 2026 headline rebased to fresh $1,000 on 2026-01-01

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 286 | 42.7% | 60.98 | -420.01 | 579.99 | -42.00 | -4.06 | -5.34 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 287 | 44.3% | 55.99 | -227.08 | 770.08 | -28.72 | -1.85 | -2.47 | 0.9929 |
| pf 2x hurdle | 281 | 38.1% | 63.74 | -675.85 | 324.15 | -67.59 | -7.67 | -11.14 | 1.0000 |
| gross | 287 | 44.6% | 54.83 | 54.83 | 1,052.11 | -16.56 | 0.42 | 0.66 | 0.2554 |

### Block A first 70% (fresh $1,000)

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 161 | 44.1% | 65.61 | -229.91 | 770.09 | -23.13 | -3.14 | -3.43 | 0.9996 |
| maker 0.80% RT (SENSITIVITY only) | 167 | 44.9% | 39.15 | -127.64 | 872.36 | -13.05 | -1.35 | -1.73 | 0.9570 |
| pf 2x hurdle | 161 | 38.5% | 56.31 | -449.52 | 550.48 | -44.95 | -6.92 | -7.83 | 1.0000 |
| gross | 167 | 46.1% | 43.28 | 43.28 | 1,043.28 | -6.47 | 0.48 | 0.65 | 0.2589 |

### **Block B last 30% holdout (fresh $1,000; time split, not clean)**

| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pf taker (MAIN) | 146 | 39.0% | -36.28 | -296.56 | 703.44 | -29.97 | -6.09 | -4.85 | 1.0000 |
| maker 0.80% RT (SENSITIVITY only) | 146 | 39.7% | -35.13 | -178.89 | 818.09 | -21.50 | -3.52 | -2.69 | 0.9960 |
| pf 2x hurdle | 141 | 36.2% | -33.95 | -476.24 | 523.76 | -47.62 | -9.92 | -9.04 | 1.0000 |
| gross | 146 | 40.4% | -33.44 | -33.44 | 964.06 | -14.22 | -0.55 | -0.39 | 0.6527 |

Per-coin (pf, continuous): top 3 [('DOGE', 9, 4.7842), ('SHIB', 2, 4.3272), ('XLM', 6, 3.6246)]; bottom 3 [('NEAR', 31, -51.204), ('DOT', 15, -53.6745), ('APT', 29, -57.1427)]. Entry skips (pf): {'min_move_filter': 5582, 'already_open_on_coin': 240, 'max_open': 746, 'daily_loss_stop': 53}.

<!-- BEGIN BH-FEE-V4 -->
## Buy-and-hold benchmarks (same window as this file; $1,000; pf taker MAIN)

Compared with the fee-aware variants' 2026-rebased $1,000 book and with the Dec 2025–onward lump-sum B&H book. Continuous variant paths from 2025-12-01 are a different start and are not side-by-side with a Jan-1 B&H in the 2026 table.

### Headline 2026, fresh $1,000 at 2026-01-01, pf taker MAIN

| line | net $ | end equity $ | max DD % | Sharpe |
|---|---:|---:|---:|---:|
| S1 combined (lookback, 2026 rebased) | -985.51 | 14.49 | -98.56 | -15.2790 |
| S2 J1K1 + stop (lookback, 2026 rebased) | -139.91 | 862.49 | -19.36 | -1.3692 |
| V5 S2 biweekly (2026 rebased) | -82.23 | 913.48 | -14.88 | -0.7928 |
| B&H BTC (2026 window) | -422.80 | 577.20 | -47.08 | -1.1487 |
| B&H ETH (2026 window) | -485.83 | 514.17 | -53.80 | -0.9617 |
| B&H SOL (2026 window) | -466.42 | 533.58 | -56.74 | -0.7947 |
| B&H basket (2026 window) | -458.35 | 541.65 | -51.41 | -1.0324 |

### Dec 2025 onward lump-sum B&H (2025-12-01 to 2026-12-04 00:00 MST)

| line | net $ | end equity $ | max DD % | Sharpe |
|---|---:|---:|---:|---:|
| B&H BTC | -414.37 | 585.63 | -47.08 | -1.0096 |
| B&H ETH | -459.20 | 540.80 | -53.80 | -0.7620 |
| B&H SOL | -475.01 | 524.99 | -56.74 | -0.7217 |
| B&H basket | -449.53 | 550.47 | -51.42 | -0.8883 |
| V5 continuous from 2025-12-01 (not a lump-sum) | -87.88 | 907.86 | -14.88 | -0.8069 |
| S1 combined continuous from 2025-12-01 (lookback) | -986.06 | 13.94 | -98.61 | -14.5447 |
| S2 continuous from 2025-12-01 (lookback) | -142.49 | 859.90 | -19.36 | -1.3162 |

## Official Kraken Pro fee note (sensitivity, not a pass/fail change)

Quoted from the official Kraken Pro fees page [https://www.kraken.com/pro/fees](https://www.kraken.com/pro/fees), fetched 2026-12-04 12:25:53 MST (local snapshot sha256 `5efa6d1d377df3018863322addc42438ea1d85987fdc3af1327cae47d3c11bf3`, file `lookback-2026/terms/kraken-pro-fees-2026-12-04-1225MST.html`). JSON-LD / page quote: Spot fees, Tier 1: "0.40% maker, 0.80% taker".

The Owner's actual fee tier is unknown and is not assumed. Pass/fail stays on the registered COST-RULE-2026-12-03-2326 row: max(2 × 0.80% taker + measured Kraken spread, 0.70% floor). The official base-tier taker (0.80%/side both legs) plus the same measured spread **equals that MAIN row by construction**. The official base-tier maker (0.40%/side both legs) plus the same spread is a **sensitivity only** (0.80% RT + spread; maker fills were not demonstrated, and stop exits would still be taker).

| book | MAIN: 2326 / official taker both legs + spread, net $ | (a) official maker both legs + same spread, net $ | (b) official taker both legs + spread, net $ | note |
|---|---:|---:|---:|---|
| V5, 2026 rebased $1,000 | -82.23 | -53.98 | -82.23 | (b) equals MAIN by construction |
| V5, continuous from 2025-12-01 | -87.88 | -57.81 | -87.88 | (b) equals MAIN by construction |
| S1 combined, 2026 rebased (lookback book has no maker row) | -985.51 | not measured | -985.51 | (b) equals MAIN by construction |
| S2, 2026 rebased (lookback book has no maker row) | -139.91 | not measured | -139.91 | (b) equals MAIN by construction |
| B&H BTC, 2026 window | -422.80 | -418.16 | -422.80 | (b) equals MAIN by construction |
| B&H BTC, Dec 2025 onward | -414.37 | -409.67 | -414.37 | (b) equals MAIN by construction |
| B&H ETH, 2026 window | -485.83 | -481.70 | -485.83 | (b) equals MAIN by construction |
| B&H ETH, Dec 2025 onward | -459.20 | -454.85 | -459.20 | (b) equals MAIN by construction |
| B&H SOL, 2026 window | -466.42 | -462.13 | -466.42 | (b) equals MAIN by construction |
| B&H SOL, Dec 2025 onward | -475.01 | -470.79 | -475.01 | (b) equals MAIN by construction |
| B&H basket, 2026 window | -458.35 | -454.00 | -458.35 | (b) equals MAIN by construction |
| B&H basket, Dec 2025 onward | -449.53 | -445.10 | -449.53 | (b) equals MAIN by construction |

S1 and S2 maker-both-legs nets on the Dec 2025 lookback books: not measured (those runs stored pf / pf2x / gross only). Five-year and fee-aware V-series have maker rows.

## V4 fee-cap (this window)

V4 2026-rebased pf ends at 159.95 (net −840.05), the same sizing-floor intersection described in the five-year V4 note. Not a code bug; no fix.
<!-- END BH-FEE-V4 -->

## Charts
- charts/overlay.png (all variants), charts/<variant>.png
## Not measured
- options (Deribit terms); historical Kraken spread/slippage (2026-12-03 snapshot proxy; fee-only lower bound for POL, ATOM, NEAR, SHIB, APT, FIL, ETC, HBAR); short borrow/funding; maker fill rates (the maker row assumes every leg fills as a maker; stops would be taker); DSR/PBO/permutation.
