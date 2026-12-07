# Results: time-of-day / weekday effects (Coinbase hourly BTC-USD, ETH-USD)

Run: 2026-12-04 04:56 UTC. Plan: `test_plan.md` (written before results). Rerun: `python3 run_backtest.py` (data via `python3 fetch_data.py`).

## Hypothesis
Volume and volatility cluster by hour (NY-clock anchored) and weekday; and some hour/weekday cell has a directional return edge that survives costs. Source note: `raw/research/2026-12-03-timing-time-of-day-sessions.md` (tests 1A-1C); Overseer 1 verdict (SHRINK; activity calendar allowed, directional entry rejected) and Overseer 3 review of Batch 01.

## Data
Coinbase Exchange `GET https://api.exchange.coinbase.com/products/{BTC-USD,ETH-USD}/candles?granularity=3600&start=..&end=..` (300 bars/call), bars 2018-01-01 00:00 UTC to 2026-12-03 23:00 UTC = 78216 hourly bars per asset, missing bars: BTC 0, ETH 0. No Binance data. Train = 2018-01-01 to 2024-03-31 (exclusive, first 70% by time, 54751 bars); holdout = 2024-03-31 to 2026-12-03 (23465 bars).

## Method
Entry at the open of the scheduled bar, exit at the open of the bar k hours later (no lookahead: schedule = clock + train-chosen parameters). Costs 10 bps fee + 5 bps slippage per fill (30 bps round trip). Sharpe = daily closed-trade-equity returns, mean/std x sqrt(365). t-stat = mean net trade return / standard error. Max drawdown on the daily closed-trade equity curve. Random-entry baseline: same trade count and hold, 5,000 uniform draws from eligible bars in the same segment; permutation p on mean net return. Multiple testing: Bonferroni within each cell family (24 hours, 7 weekdays, 168 hour-by-weekday cells) at alpha 0.05, normal-approx p-values, plus a family-wise permutation p on the largest abs t (labels shuffled within day for hours, within week for weekdays and 168 cells; 2,000 shuffles); 10 holdout strategy runs reported, Bonferroni alpha 0.005 per run.

## 1A. Activity profile (descriptive)

### BTC-USD: volume share by hour
| sample | bars | peak vol hour (NY) | peak vol hour (UTC) | trough hour (NY) | peak/trough volume |
|---|---|---|---|---|---|
| all | 78216 | 10:00 ET | 14:00 UTC | 02:00 ET | 2.70 |
| winter(Dec-Feb) | 18816 | 10:00 ET | 15:00 UTC | 02:00 ET | 2.73 |
| summer(Jun-Aug) | 19872 | 10:00 ET | 14:00 UTC | 05:00 ET | 2.56 |
| pre 2024-01-11 | 52824 | 10:00 ET | 16:00 UTC | 02:00 ET | 2.38 |
| post 2024-01-11 | 25392 | 10:00 ET | 14:00 UTC | 01:00 ET | 4.19 |

Winter vs summer profile alignment (24-hour volume-share profile): aligned on NY hour, correlation 0.973, sum sq diff 0.000265; aligned on UTC hour, correlation 0.905, sum sq diff 0.000867. Weekend/weekday mean daily volume ratio 0.516; mean absolute hourly return ratio 0.723.

BTC-USD by NY hour (hour starting):
| NY hour | volume share (all) | mean abs hourly return bps (all) | vol share winter | vol share summer |
|---|---|---|---|---|
| 00 | 2.89% | 33.5 | 2.82% | 2.93% |
| 01 | 2.58% | 33.1 | 2.61% | 2.65% |
| 02 | 2.57% | 34.7 | 2.54% | 2.71% |
| 03 | 2.77% | 39.2 | 2.61% | 2.83% |
| 04 | 2.70% | 38.9 | 2.73% | 2.64% |
| 05 | 2.59% | 36.7 | 2.55% | 2.61% |
| 06 | 2.75% | 36.9 | 2.63% | 2.76% |
| 07 | 3.28% | 38.5 | 3.48% | 3.08% |
| 08 | 4.43% | 46.4 | 4.31% | 4.42% |
| 09 | 6.06% | 51.1 | 6.13% | 5.75% |
| 10 | 6.93% | 56.6 | 6.95% | 6.67% |
| 11 | 6.36% | 49.5 | 6.49% | 6.16% |
| 12 | 5.86% | 45.9 | 5.47% | 6.13% |
| 13 | 5.38% | 42.1 | 5.31% | 5.44% |
| 14 | 5.31% | 40.8 | 5.36% | 5.26% |
| 15 | 6.06% | 42.7 | 6.74% | 5.76% |
| 16 | 4.81% | 43.6 | 4.78% | 4.97% |
| 17 | 3.71% | 40.8 | 3.81% | 3.88% |
| 18 | 4.13% | 41.5 | 4.16% | 4.13% |
| 19 | 4.19% | 42.9 | 4.55% | 4.21% |
| 20 | 4.27% | 45.6 | 3.93% | 4.49% |
| 21 | 3.77% | 40.7 | 3.60% | 3.92% |
| 22 | 3.46% | 37.4 | 3.34% | 3.51% |
| 23 | 3.14% | 33.3 | 3.07% | 3.07% |

BTC-USD by UTC weekday:
| weekday | daily volume share | mean abs hourly return bps |
|---|---|---|
| Mon | 16.08% | 45.3 |
| Tue | 16.45% | 44.5 |
| Wed | 17.05% | 45.4 |
| Thu | 16.82% | 44.7 |
| Fri | 16.50% | 44.6 |
| Sat | 8.41% | 30.5 |
| Sun | 8.70% | 34.5 |

### ETH-USD: volume share by hour
| sample | bars | peak vol hour (NY) | peak vol hour (UTC) | trough hour (NY) | peak/trough volume |
|---|---|---|---|---|---|
| all | 78216 | 10:00 ET | 16:00 UTC | 05:00 ET | 2.50 |
| winter(Dec-Feb) | 18816 | 11:00 ET | 16:00 UTC | 05:00 ET | 2.59 |
| summer(Jun-Aug) | 19872 | 10:00 ET | 14:00 UTC | 05:00 ET | 2.43 |
| pre 2024-01-11 | 52824 | 10:00 ET | 16:00 UTC | 05:00 ET | 2.25 |
| post 2024-01-11 | 25392 | 10:00 ET | 14:00 UTC | 01:00 ET | 3.41 |

Winter vs summer profile alignment (24-hour volume-share profile): aligned on NY hour, correlation 0.961, sum sq diff 0.000282; aligned on UTC hour, correlation 0.909, sum sq diff 0.000652. Weekend/weekday mean daily volume ratio 0.581; mean absolute hourly return ratio 0.767.

ETH-USD by NY hour (hour starting):
| NY hour | volume share (all) | mean abs hourly return bps (all) | vol share winter | vol share summer |
|---|---|---|---|---|
| 00 | 3.02% | 44.7 | 2.97% | 3.08% |
| 01 | 2.70% | 44.6 | 2.77% | 2.76% |
| 02 | 2.64% | 46.1 | 2.59% | 2.81% |
| 03 | 2.81% | 51.1 | 2.80% | 2.68% |
| 04 | 2.83% | 51.7 | 2.76% | 2.77% |
| 05 | 2.61% | 49.2 | 2.52% | 2.60% |
| 06 | 2.74% | 49.1 | 2.66% | 2.71% |
| 07 | 3.27% | 50.1 | 3.38% | 3.11% |
| 08 | 4.32% | 60.6 | 4.11% | 4.30% |
| 09 | 5.77% | 66.1 | 5.82% | 5.58% |
| 10 | 6.53% | 73.4 | 6.50% | 6.33% |
| 11 | 6.22% | 65.0 | 6.54% | 5.86% |
| 12 | 5.80% | 61.4 | 5.20% | 6.21% |
| 13 | 5.29% | 56.6 | 5.10% | 5.39% |
| 14 | 5.20% | 55.0 | 5.25% | 5.17% |
| 15 | 5.42% | 54.5 | 5.77% | 5.43% |
| 16 | 4.73% | 57.3 | 4.76% | 4.74% |
| 17 | 3.80% | 54.9 | 4.03% | 3.86% |
| 18 | 4.29% | 56.6 | 4.31% | 4.36% |
| 19 | 4.34% | 58.1 | 4.83% | 4.20% |
| 20 | 4.63% | 63.1 | 4.39% | 4.90% |
| 21 | 4.02% | 55.2 | 3.83% | 4.24% |
| 22 | 3.69% | 50.6 | 3.74% | 3.68% |
| 23 | 3.34% | 43.6 | 3.36% | 3.25% |

ETH-USD by UTC weekday:
| weekday | daily volume share | mean abs hourly return bps |
|---|---|---|
| Mon | 16.16% | 59.9 |
| Tue | 16.03% | 58.6 |
| Wed | 16.67% | 59.5 |
| Thu | 16.25% | 58.7 |
| Fri | 16.02% | 57.5 |
| Sat | 9.08% | 42.5 |
| Sun | 9.78% | 47.8 |

## 1B. Directional cells (gross mean open-to-open return, bps; t-stat; Bonferroni within family)

### BTC-USD: train family-wise permutation tests (max abs t)
| family | max abs t train | perm p (family-wise) | Bonferroni threshold p |
|---|---|---|---|
| H24 | 2.91 | 0.1209 | 0.05/24 = 0.00208 |
| W7 | 1.69 | 0.7591 | 0.05/7 = 0.00714 |
| HW168 | 3.54 | 0.0510 | 0.05/168 = 0.000298 |

BTC-USD UTC hour (1h hold):
| UTC hour | train n | train mean bps | train t | train p | Bonf. signif. train | holdout n | holdout mean bps | holdout t | holdout p | replicates in holdout |
|---|---|---|---|---|---|---|---|---|---|---|
| 00 | 2282 | 1.44 | 0.80 | 0.4231 | no | 977 | -0.82 | -0.53 | 0.5939 | no |
| 01 | 2282 | -1.12 | -0.68 | 0.4946 | no | 977 | -1.62 | -0.92 | 0.3592 | no |
| 02 | 2282 | -2.29 | -1.39 | 0.1654 | no | 977 | 0.81 | 0.52 | 0.6018 | no |
| 03 | 2282 | -3.89 | -2.91 | 0.0036 | no | 977 | 0.94 | 0.70 | 0.4815 | no |
| 04 | 2282 | -1.37 | -0.93 | 0.3545 | no | 977 | 0.07 | 0.06 | 0.9535 | no |
| 05 | 2282 | 0.90 | 0.70 | 0.4832 | no | 977 | -0.70 | -0.57 | 0.5681 | no |
| 06 | 2282 | 2.03 | 1.50 | 0.1331 | no | 977 | -0.41 | -0.28 | 0.7758 | no |
| 07 | 2281 | 0.86 | 0.61 | 0.5406 | no | 978 | -0.76 | -0.60 | 0.5499 | no |
| 08 | 2281 | -0.34 | -0.21 | 0.8336 | no | 978 | 2.17 | 1.55 | 0.1216 | no |
| 09 | 2281 | -0.51 | -0.33 | 0.7429 | no | 978 | 0.81 | 0.61 | 0.5406 | no |
| 10 | 2281 | 0.01 | 0.00 | 0.9973 | no | 978 | -1.02 | -0.91 | 0.3648 | no |
| 11 | 2281 | 2.90 | 1.96 | 0.0502 | no | 978 | 1.66 | 1.43 | 0.1514 | no |
| 12 | 2281 | 2.15 | 1.20 | 0.2297 | no | 978 | -0.78 | -0.56 | 0.5765 | no |
| 13 | 2281 | 3.12 | 1.78 | 0.0755 | no | 978 | -1.97 | -0.94 | 0.3447 | no |
| 14 | 2281 | -2.16 | -1.11 | 0.2682 | no | 978 | -0.09 | -0.03 | 0.9724 | no |
| 15 | 2281 | 2.48 | 1.37 | 0.1692 | no | 978 | 0.76 | 0.32 | 0.7472 | no |
| 16 | 2281 | 0.80 | 0.42 | 0.6747 | no | 978 | -1.51 | -0.89 | 0.3743 | no |
| 17 | 2281 | -1.68 | -1.05 | 0.2931 | no | 978 | 1.59 | 0.85 | 0.3962 | no |
| 18 | 2281 | 1.25 | 0.83 | 0.4044 | no | 978 | -1.88 | -1.13 | 0.2590 | no |
| 19 | 2281 | 2.06 | 1.29 | 0.1968 | no | 978 | -1.41 | -0.84 | 0.4020 | no |
| 20 | 2281 | 1.08 | 0.61 | 0.5448 | no | 978 | 0.50 | 0.32 | 0.7484 | no |
| 21 | 2281 | 4.28 | 2.50 | 0.0123 | no | 978 | 3.69 | 2.45 | 0.0142 | no |
| 22 | 2281 | 3.69 | 2.32 | 0.0205 | no | 978 | 2.95 | 1.93 | 0.0536 | no |
| 23 | 2281 | -1.26 | -0.72 | 0.4685 | no | 977 | -2.72 | -2.15 | 0.0315 | no |

BTC-USD UTC weekday (24h hold from 00:00 UTC):
| weekday | train n | train mean bps | train t | train p | Bonf. signif. train | holdout n | holdout mean bps | holdout t | holdout p | replicates in holdout |
|---|---|---|---|---|---|---|---|---|---|---|
| Mon | 326 | 33.4 | 1.40 | 0.1609 | no | 140 | 26.5 | 1.18 | 0.2387 | no |
| Tue | 326 | 8.5 | 0.42 | 0.6777 | no | 140 | -23.4 | -1.16 | 0.2481 | no |
| Wed | 326 | 36.9 | 1.69 | 0.0915 | no | 140 | 23.7 | 1.09 | 0.2747 | no |
| Thu | 326 | -29.1 | -1.19 | 0.2340 | no | 139 | -33.5 | -1.46 | 0.1448 | no |
| Fri | 326 | 30.2 | 1.49 | 0.1369 | no | 139 | 4.7 | 0.21 | 0.8368 | no |
| Sat | 326 | 18.6 | 1.33 | 0.1835 | no | 139 | 0.1 | 0.00 | 0.9961 | no |
| Sun | 325 | -0.3 | -0.02 | 0.9862 | no | 139 | 7.7 | 0.45 | 0.6517 | no |

BTC-USD 168 hour-by-weekday cells: 13 nominal p<0.05 in train (expected by chance 8.4), 0 survive Bonferroni (p<0.000298), 0 of those replicate in holdout. Top 8 train cells by |t|:
| cell (UTC) | train n | train mean bps | train t | train p | holdout n | holdout mean bps | holdout t | holdout p |
|---|---|---|---|---|---|---|---|---|
| Thu 03:00 | 326 | -14.54 | -3.53 | 0.00042 | 140 | -0.45 | -0.12 | 0.9048 |
| Sat 00:00 | 326 | 15.94 | 3.44 | 0.00058 | 139 | -1.94 | -0.82 | 0.4130 |
| Sat 16:00 | 326 | 9.49 | 2.94 | 0.00328 | 139 | -3.93 | -1.66 | 0.0978 |
| Wed 06:00 | 326 | 8.68 | 2.44 | 0.01461 | 140 | 1.98 | 0.74 | 0.4622 |
| Fri 21:00 | 326 | 9.87 | 2.41 | 0.01605 | 139 | 5.82 | 1.83 | 0.0679 |
| Sun 02:00 | 326 | -6.66 | -2.40 | 0.01655 | 139 | 2.73 | 0.69 | 0.4922 |
| Wed 13:00 | 326 | 12.88 | 2.30 | 0.02132 | 140 | -4.69 | -0.78 | 0.4354 |
| Sun 12:00 | 325 | -8.00 | -2.22 | 0.02636 | 140 | -4.47 | -1.73 | 0.0842 |

### ETH-USD: train family-wise permutation tests (max abs t)
| family | max abs t train | perm p (family-wise) | Bonferroni threshold p |
|---|---|---|---|
| H24 | 2.63 | 0.2604 | 0.05/24 = 0.00208 |
| W7 | 2.17 | 0.3748 | 0.05/7 = 0.00714 |
| HW168 | 4.45 | 0.0025 | 0.05/168 = 0.000298 |

ETH-USD UTC hour (1h hold):
| UTC hour | train n | train mean bps | train t | train p | Bonf. signif. train | holdout n | holdout mean bps | holdout t | holdout p | replicates in holdout |
|---|---|---|---|---|---|---|---|---|---|---|
| 00 | 2282 | 4.92 | 2.01 | 0.0443 | no | 977 | -2.05 | -0.93 | 0.3514 | no |
| 01 | 2282 | -2.42 | -1.17 | 0.2439 | no | 977 | -1.90 | -0.69 | 0.4874 | no |
| 02 | 2282 | -3.30 | -1.76 | 0.0792 | no | 977 | 1.00 | 0.47 | 0.6356 | no |
| 03 | 2282 | -4.83 | -2.63 | 0.0087 | no | 977 | 3.15 | 1.73 | 0.0843 | no |
| 04 | 2282 | -1.07 | -0.61 | 0.5386 | no | 977 | 1.31 | 0.82 | 0.4101 | no |
| 05 | 2282 | 1.51 | 0.89 | 0.3740 | no | 977 | -0.07 | -0.04 | 0.9690 | no |
| 06 | 2282 | 1.29 | 0.77 | 0.4435 | no | 977 | -1.57 | -0.80 | 0.4224 | no |
| 07 | 2281 | 0.49 | 0.28 | 0.7773 | no | 978 | -0.34 | -0.18 | 0.8550 | no |
| 08 | 2281 | -1.46 | -0.74 | 0.4604 | no | 978 | 2.02 | 1.04 | 0.3006 | no |
| 09 | 2281 | -2.44 | -1.24 | 0.2135 | no | 978 | 1.84 | 1.09 | 0.2774 | no |
| 10 | 2281 | 0.48 | 0.23 | 0.8143 | no | 978 | -2.19 | -1.36 | 0.1749 | no |
| 11 | 2281 | 3.00 | 1.65 | 0.0980 | no | 978 | 2.17 | 1.23 | 0.2185 | no |
| 12 | 2281 | 2.73 | 1.25 | 0.2105 | no | 978 | -0.32 | -0.16 | 0.8743 | no |
| 13 | 2281 | 3.89 | 1.74 | 0.0814 | no | 978 | -4.21 | -1.55 | 0.1212 | no |
| 14 | 2281 | -3.73 | -1.54 | 0.1243 | no | 978 | -2.73 | -0.86 | 0.3881 | no |
| 15 | 2281 | 3.94 | 1.72 | 0.0859 | no | 978 | -1.72 | -0.55 | 0.5821 | no |
| 16 | 2281 | 3.13 | 1.27 | 0.2043 | no | 978 | -0.62 | -0.25 | 0.8036 | no |
| 17 | 2281 | -2.48 | -1.27 | 0.2033 | no | 978 | 1.67 | 0.62 | 0.5381 | no |
| 18 | 2281 | 0.54 | 0.27 | 0.7862 | no | 978 | -4.57 | -2.03 | 0.0420 | no |
| 19 | 2281 | 2.02 | 0.99 | 0.3212 | no | 978 | 1.52 | 0.63 | 0.5260 | no |
| 20 | 2281 | 1.47 | 0.68 | 0.4966 | no | 978 | -0.65 | -0.27 | 0.7841 | no |
| 21 | 2281 | 5.43 | 2.62 | 0.0088 | no | 978 | 5.96 | 2.57 | 0.0102 | no |
| 22 | 2281 | 4.20 | 2.05 | 0.0399 | no | 978 | 3.85 | 1.73 | 0.0843 | no |
| 23 | 2281 | 1.15 | 0.55 | 0.5856 | no | 977 | -3.82 | -2.30 | 0.0212 | no |

ETH-USD UTC weekday (24h hold from 00:00 UTC):
| weekday | train n | train mean bps | train t | train p | Bonf. signif. train | holdout n | holdout mean bps | holdout t | holdout p | replicates in holdout |
|---|---|---|---|---|---|---|---|---|---|---|
| Mon | 326 | 16.1 | 0.56 | 0.5760 | no | 140 | 34.6 | 1.03 | 0.3044 | no |
| Tue | 326 | 3.5 | 0.14 | 0.8888 | no | 140 | -47.2 | -1.63 | 0.1028 | no |
| Wed | 326 | 33.6 | 1.18 | 0.2383 | no | 140 | 50.6 | 1.56 | 0.1194 | no |
| Thu | 326 | -23.4 | -0.76 | 0.4459 | no | 139 | -68.6 | -2.02 | 0.0434 | no |
| Fri | 326 | 35.8 | 1.39 | 0.1656 | no | 139 | -0.5 | -0.02 | 0.9863 | no |
| Sat | 326 | 42.2 | 2.17 | 0.0302 | no | 139 | 18.4 | 0.93 | 0.3545 | no |
| Sun | 325 | 19.8 | 0.84 | 0.4002 | no | 139 | -1.1 | -0.04 | 0.9672 | no |

ETH-USD 168 hour-by-weekday cells: 14 nominal p<0.05 in train (expected by chance 8.4), 1 survive Bonferroni (p<0.000298), 0 of those replicate in holdout. Top 8 train cells by |t|:
| cell (UTC) | train n | train mean bps | train t | train p | holdout n | holdout mean bps | holdout t | holdout p |
|---|---|---|---|---|---|---|---|---|
| Sat 00:00 | 326 | 24.36 | 4.45 | 0.00001 | 139 | -1.15 | -0.34 | 0.7340 |
| Thu 03:00 | 326 | -17.62 | -3.17 | 0.00151 | 140 | -0.86 | -0.17 | 0.8684 |
| Fri 23:00 | 326 | 13.46 | 3.09 | 0.00199 | 139 | -1.63 | -0.46 | 0.6422 |
| Sun 12:00 | 325 | -13.43 | -2.71 | 0.00672 | 140 | -3.20 | -0.87 | 0.3864 |
| Thu 00:00 | 326 | 17.80 | 2.60 | 0.00944 | 140 | 5.25 | 1.18 | 0.2361 |
| Mon 23:00 | 326 | 12.71 | 2.33 | 0.01963 | 140 | -4.52 | -1.04 | 0.2978 |
| Tue 15:00 | 326 | 12.45 | 2.29 | 0.02195 | 140 | 1.25 | 0.13 | 0.8937 |
| Fri 12:00 | 326 | 12.16 | 2.28 | 0.02256 | 139 | 0.65 | 0.10 | 0.9169 |

## 1B. Strategies (long only; 15 bps per fill)
Selected on train: BTC-USD: S1 hour 21 UTC, S2 start 20 UTC, S3 Wed, S4 Sat 00:00; ETH-USD: S1 hour 21 UTC, S2 start 20 UTC, S3 Sat, S4 Sat 00:00.

### TRAIN (in-sample, tuning)
| asset | strategy | trades | win rate | net total return | gross total return (no costs) | mean net bps/trade | max DD | Sharpe (daily, x sqrt365) | t-stat (net) | buy&hold (same segment) | random-entry mean bps/trade | random-entry total return (mean of draws) | permutation p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC-USD | S0 popular 21->23 UTC (pre-registered) | 2281 | 32.7% | -99.4% | 435.4% | -22.1 | -99.5% | -4.12 | -10.30 | 405.2% | -28.8 | -99.9% | 0.0026 |
| BTC-USD | S1 best UTC hour (train-selected) | 2281 | 25.3% | -99.7% | 146.4% | -25.7 | -99.7% | -6.03 | -15.05 | 405.2% | -29.4 | -99.9% | 0.0114 |
| BTC-USD | S2 best 3h window start | 2281 | 36.5% | -99.3% | 530.7% | -21.1 | -99.4% | -3.29 | -8.20 | 405.2% | -28.2 | -99.8% | 0.0050 |
| BTC-USD | S3 best weekday (24h) | 326 | 50.0% | -3.0% | 158.0% | 6.8 | -57.7% | 0.13 | 0.31 | 405.2% | -15.4 | -39.0% | 0.1438 |
| BTC-USD | S4 best hour x weekday cell | 326 | 31.3% | -37.5% | 66.2% | -14.1 | -41.0% | -1.21 | -3.05 | 405.2% | -29.4 | -61.7% | 0.0008 |
| ETH-USD | S0 popular 21->23 UTC (pre-registered) | 2281 | 37.3% | -99.2% | 621.3% | -20.5 | -99.2% | -2.99 | -7.49 | 386.4% | -28.4 | -99.8% | 0.0038 |
| ETH-USD | S1 best UTC hour (train-selected) | 2281 | 31.6% | -99.7% | 208.4% | -24.5 | -99.7% | -4.76 | -11.89 | 386.4% | -29.1 | -99.9% | 0.0090 |
| ETH-USD | S2 best 3h window start | 2281 | 40.7% | -99.0% | 793.6% | -19.1 | -99.1% | -2.33 | -5.81 | 386.4% | -27.8 | -99.8% | 0.0058 |
| ETH-USD | S3 best weekday (24h) | 326 | 47.2% | 21.7% | 223.7% | 12.2 | -43.6% | 0.25 | 0.63 | 386.4% | -11.4 | -31.2% | 0.1858 |
| ETH-USD | S4 best hour x weekday cell | 326 | 37.7% | -18.2% | 117.6% | -5.7 | -31.2% | -0.42 | -1.04 | 386.4% | -29.2 | -61.4% | 0.0004 |

### HOLDOUT (final out-of-sample run, once)
| asset | strategy | trades | win rate | net total return | gross total return (no costs) | mean net bps/trade | max DD | Sharpe (daily, x sqrt365) | t-stat (net) | buy&hold (same segment) | random-entry mean bps/trade | random-entry total return (mean of draws) | permutation p | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC-USD | S0 popular 21->23 UTC (pre-registered) | 978 | 26.9% | -90.0% | 87.2% | -23.3 | -90.9% | -6.76 | -11.06 | -25.1% | -30.0 | -94.7% | 0.0010 | FAIL |
| BTC-USD | S1 best UTC hour (train-selected) | 978 | 18.3% | -92.5% | 41.9% | -26.3 | -92.6% | -10.71 | -17.54 | -25.1% | -29.9 | -94.7% | 0.0106 | FAIL |
| BTC-USD | S2 best 3h window start | 978 | 32.3% | -89.7% | 94.3% | -22.9 | -90.3% | -5.53 | -9.06 | -25.1% | -29.9 | -94.7% | 0.0062 | FAIL |
| BTC-USD | S3 best weekday (24h) | 140 | 45.0% | -12.5% | 33.2% | -6.3 | -25.9% | -0.18 | -0.29 | -25.1% | -29.4 | -33.8% | 0.1234 | FAIL |
| BTC-USD | S4 best hour x weekday cell | 139 | 10.1% | -35.9% | -2.7% | -31.9 | -35.9% | -5.67 | -13.52 | -25.1% | -30.0 | -34.1% | 0.6801 | FAIL |
| ETH-USD | S0 popular 21->23 UTC (pre-registered) | 978 | 33.5% | -86.8% | 148.4% | -20.2 | -87.8% | -3.96 | -6.49 | -55.6% | -30.2 | -94.8% | 0.0014 | FAIL |
| ETH-USD | S1 best UTC hour (train-selected) | 978 | 26.3% | -90.7% | 74.6% | -24.0 | -90.8% | -6.33 | -10.38 | -55.6% | -30.1 | -94.7% | 0.0036 | FAIL |
| ETH-USD | S2 best 3h window start | 978 | 36.4% | -87.9% | 126.9% | -20.9 | -88.5% | -3.40 | -5.58 | -55.6% | -30.2 | -94.8% | 0.0088 | FAIL |
| ETH-USD | S3 best weekday (24h) | 139 | 50.4% | -18.1% | 24.3% | -11.6 | -31.9% | -0.36 | -0.58 | -55.6% | -32.2 | -36.1% | 0.2474 | FAIL |
| ETH-USD | S4 best hour x weekday cell | 139 | 18.7% | -35.2% | -1.7% | -31.1 | -35.2% | -4.58 | -9.23 | -55.6% | -30.0 | -34.2% | 0.5701 | FAIL |

### Walk-forward (S1, expanding window: re-select UTC hour each Jan 1 from all prior data, trade that year, 2021-2026)

BTC-USD: | year | selected UTC hour | trades | net return |
|---|---|---|---|
| 2021 | 11 | 365 | -67.0% |
| 2022 | 21 | 365 | -71.7% |
| 2023 | 21 | 365 | -66.5% |
| 2024 | 21 | 366 | -60.0% |
| 2025 | 21 | 365 | -61.7% |
| 2026 | 21 | 337 | -62.6% |
Chained: 2163 trades, win rate 20.4%, net total -99.8%, t -21.97, Sharpe -9.03, max DD -99.8%.

ETH-USD: | year | selected UTC hour | trades | net return |
|---|---|---|---|
| 2021 | 21 | 365 | -38.3% |
| 2022 | 21 | 365 | -75.4% |
| 2023 | 21 | 365 | -68.7% |
| 2024 | 21 | 366 | -54.4% |
| 2025 | 21 | 365 | -57.4% |
| 2026 | 21 | 337 | -60.2% |
Chained: 2163 trades, win rate 28.1%, net total -99.6%, t -14.20, Sharpe -5.83, max DD -99.6%.

## 1C. Weekend volatility -> Monday NY-session volatility (OLS on logs, Newey-West t, 4 lags)

| asset | sample | Mondays | slope | NW t |
|---|---|---|---|---|
| BTC-USD | all | 465 | 0.553 | 11.58 |
| BTC-USD | pre 2024 | 312 | 0.631 | 11.29 |
| BTC-USD | post 2024 | 153 | 0.571 | 5.66 |
| ETH-USD | all | 465 | 0.605 | 13.75 |
| ETH-USD | pre 2024 | 312 | 0.680 | 14.32 |
| ETH-USD | post 2024 | 153 | 0.488 | 5.53 |

## Verdict

- Directional strategies: 0 of 10 holdout runs pass the stated bar (100+ trades, t > 3, net return > 0, permutation p < 0.05, and train-cell significance after Bonferroni). No strategy passes.

- Primary (BTC-USD S1, UTC hour 21): holdout 978 trades, net total -92.5%, t -17.54, permutation p 0.0106: FAIL.

- BTC-USD selected hour 21 UTC: gross mean 4.28 bps/trade in train (t 2.50, p 0.0123; Bonferroni-24 threshold 0.00208) and 3.69 bps in holdout (t 2.45, p 0.0142); round-trip cost is 30 bps.

- ETH-USD selected hour 21 UTC: gross mean 5.43 bps/trade in train (t 2.62, p 0.0088; Bonferroni-24 threshold 0.00208) and 5.96 bps in holdout (t 2.57, p 0.0102); round-trip cost is 30 bps.

- Activity profile (1A) and weekend->Monday volatility (1C) are descriptive calendars; see tables above for peak hours, DST alignment and regression coefficients. They are not tradable signals and carry no pass/fail.
