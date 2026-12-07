# Results: extreme funding -> next-24h BTC/ETH returns (non-Binance data)

Run: 2026-12-04 05:04 UTC. Plan: `test_plan.md` (written before results). Rerun: `python3 run_backtest.py` (data: `python3 fetch_data.py`).

## Hypothesis
After extreme-negative perpetual funding (bottom decile of the trailing window) the next-24h return is positive (source F6: +0.506% on Binance data); extreme-positive funding precedes reversals (weaker claim); the up-day/down-day split (F7) can be made tradable with the prior-24h return. Source note: `raw/research/2026-12-03-timing-funding-rate-windows.md`; Overseer 1 verdict (REJECT as trade idea; research replication only).

## Data
- Kraken Futures `GET https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD|PF_ETHUSD`: 8770 hourly rows, 2025-12-03 09:00 to 2026-12-03 23:00 UTC used (the API returns only about the last 365 days). Split: train 2025-12-03 to 2026-08-16; holdout 2026-08-16 to 2026-12-03.
- Hyperliquid `POST https://api.hyperliquid.xyz/info {"type":"fundingHistory","coin":"BTC"|"ETH","startTime":..}`: 30678 valid hourly bars, 2023-05-12 to 2026-12-03. Split: train 2023-05-12 to 2025-11-08; holdout 2025-11-08 to 2026-12-03.
- Spot: Coinbase Exchange `GET /products/{BTC-USD,ETH-USD}/candles?granularity=3600`, 2023-05-01 to 2026-12-03 (no Binance data).

## Method
Funding stamp T known after T+1h; entry at the open of the bar starting T+2h, exit 24h later at the open (no lookahead); one position at a time. Percentile vs the trailing L days (mid-rank, >= 50% of the window valid). Costs 10 bps fee + 5 bps slippage per fill. Sharpe: daily closed-trade equity (flat days included) x sqrt(365). t-stat: mean net trade return / SE. Random-entry baseline: same count, 5,000 draws from eligible hours of the segment; permutation p. Short family adds the hourly funding cash flow earned over the hold. Bonferroni: 0.05/18 (long grid), 0.05/6 (short grid).

## Dataset B  Hyperliquid (2023-05 to 2026-12)

### BTC
#### Event study (F6 replication; extreme = decile of the trailing L days; next-24h gross return from entry at T+2h; excess vs all other hours; NW t, 48 lags; overlapping)

| segment | L (days) | group | hours in segment | unconditional mean 24h bps | extreme hours | mean 24h bps after extreme | excess bps (NW t) |
|---|---|---|---|---|---|---|---|
| train | 30 | extreme-negative | 20888 | 17.2 | 1950 | 26.8 | 10.5 (t 0.74) |
| train | 30 | extreme-positive | 20888 | 17.2 | 2235 | 27.0 | 11.0 (t 0.61) |
| train | 90 | extreme-negative | 19950 | 17.9 | 1941 | 25.2 | 8.1 (t 0.51) |
| train | 90 | extreme-positive | 19950 | 17.9 | 2148 | 35.7 | 19.9 (t 1.08) |
| train | 180 | extreme-negative | 17791 | 17.8 | 1486 | 36.6 | 20.6 (t 1.06) |
| train | 180 | extreme-positive | 17791 | 17.8 | 2098 | 41.4 | 26.7 (t 1.49) |
| holdout | 30 | extreme-negative | 9348 | -13.1 | 1106 | 18.4 | 35.7 (t 1.67) |
| holdout | 30 | extreme-positive | 9348 | -13.1 | 313 | -3.7 | 9.7 (t 0.37) |
| holdout | 90 | extreme-negative | 9348 | -13.1 | 1137 | 33.5 | 53.1 (t 2.36) |
| holdout | 90 | extreme-positive | 9348 | -13.1 | 222 | 19.4 | 33.2 (t 1.52) |
| holdout | 180 | extreme-negative | 9348 | -13.1 | 1282 | 27.8 | 47.4 (t 2.13) |
| holdout | 180 | extreme-positive | 9348 | -13.1 | 66 | 40.0 | 53.5 (t 1.07) |

#### LONG family: train grid
| L days | q % | prior-24h cond | trades | mean net bps | t | win rate |
|---|---|---|---|---|---|---|
| 30 | 5 | none | 178 | 2.2 | 0.12 | 47.2% |
| 30 | 5 | up | 116 | 0.6 | 0.03 | 41.4% |
| 30 | 5 | down | 120 | -2.6 | -0.11 | 47.5% |
| 30 | 10 | none | 237 | -10.1 | -0.65 | 45.6% |
| 30 | 10 | up | 162 | -3.5 | -0.19 | 45.7% |
| 30 | 10 | down | 163 | -3.1 | -0.16 | 49.1% |
| 90 | 5 | none | 168 | -2.2 | -0.11 | 47.0% |
| 90 | 5 | up | 108 | 0.9 | 0.04 | 43.5% |
| 90 | 5 | down | 111 | 1.2 | 0.05 | 47.7% |
| 90 | 10 | none | 213 | -5.9 | -0.35 | 47.9% |
| 90 | 10 | up | 146 | 2.4 | 0.12 | 47.3% |
| 90 | 10 | down | 148 | -14.1 | -0.70 | 44.6% |
| 180 | 5 | none | 140 | -9.0 | -0.39 | 49.3% |
| 180 | 5 | up | 97 | 5.2 | 0.20 | 49.5% |
| 180 | 5 | down | 89 | 5.5 | 0.18 | 50.6% |
| 180 | 10 | none | 173 | 0.1 | 0.00 | 53.2% |
| 180 | 10 | up | 120 | 6.4 | 0.27 | 51.7% |
| 180 | 10 | down | 112 | -5.4 | -0.21 | 49.1% |

Chosen on train: L=180d, q=10%, cond=up; train n=120, mean 6.4 bps, t 0.27, unadjusted p 0.7863; Bonferroni (0.05/18) fail.

BTC long strategy:
| segment | trades | win rate | net total return | gross total (no costs) | mean net bps/trade | max DD | Sharpe | t-stat | buy&hold spot (segment) | random-entry mean bps | random-entry total (mean) | permutation p | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | 120 | 51.7% | 3.73% | 48.68% | 6.4 | -25.54% | 0.17 | 0.27 | 278.2% | -12.4 | -13.9% | 0.1874 |  |
| holdout | 90 | 47.8% | -9.97% | 17.94% | -9.3 | -24.16% | -0.39 | -0.40 | -48.6% | -43.4 | -32.4% | 0.0768 | FAIL |

Walk-forward (91-day folds, from 50% of span):
| fold start | chosen | trades | net return |
|---|---|---|---|
| 2025-02-21 | (180, 10, 'up') | 39 | -11.63% |
| 2025-05-23 | (180, 5, 'down') | 6 | 2.70% |
| 2025-08-22 | (180, 5, 'down') | 9 | -5.51% |
| 2025-11-21 | (180, 10, 'up') | 32 | -5.19% |
| 2026-02-20 | (90, 5, 'down') | 14 | 15.25% |
| 2026-05-22 | (90, 5, 'down') | 5 | 4.03% |
| 2026-08-21 | (90, 5, 'down') | 15 | -14.03% |
| 2026-11-20 | (180, 5, 'down') | 6 | -4.84% |
Chained: 126 trades, win rate 46.0%, net total -20.25%, t -0.61.

#### SHORT family: train grid
| L days | q % | prior-24h cond | trades | mean net bps | t | win rate |
|---|---|---|---|---|---|---|
| 30 | 5 | none | 173 | -48.0 | -2.38 | 43.9% |
| 30 | 10 | none | 244 | -49.2 | -3.00 | 43.0% |
| 90 | 5 | none | 149 | -59.5 | -2.74 | 41.6% |
| 90 | 10 | none | 206 | -39.1 | -2.27 | 47.1% |
| 180 | 5 | none | 138 | -51.3 | -2.15 | 46.4% |
| 180 | 10 | none | 200 | -53.8 | -3.14 | 44.5% |

Chosen on train: L=180d, q=5%, cond=none; train n=138, mean -51.3 bps, t -2.15, unadjusted p 0.0317; Bonferroni (0.05/6) fail.

BTC short strategy:
| segment | trades | win rate | net total return | gross total (no costs) | mean net bps/trade | max DD | Sharpe | t-stat | buy&hold spot (segment) | random-entry mean bps | random-entry total (mean) | permutation p | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | 138 | 46.4% | -53.43% | -29.35% | -51.3 | -58.90% | -1.34 | -2.15 | 278.2% | -42.6 | -44.5% | 0.6711 |  |
| holdout | 8 | 37.5% | -1.23% | 1.17% | -14.4 | -3.23% | -0.28 | -0.27 | -48.6% | -13.4 | -1.1% | 0.5015 | FAIL |

Walk-forward (91-day folds, from 50% of span):
| fold start | chosen | trades | net return |
|---|---|---|---|
| 2025-02-21 | (180, 5, 'none') | 6 | -5.96% |
| 2025-05-23 | (180, 5, 'none') | 19 | 6.98% |
| 2025-08-22 | (180, 5, 'none') | 5 | 3.00% |
| 2025-11-21 | (180, 5, 'none') | 1 | 2.07% |
| 2026-02-20 | (180, 5, 'none') | 0 | 0.00% |
| 2026-05-22 | (180, 5, 'none') | 1 | -1.56% |
| 2026-08-21 | (180, 5, 'none') | 6 | -1.70% |
| 2026-11-20 | (180, 5, 'none') | 0 | 0.00% |
Chained: 38 trades, win rate 55.3%, net total 2.35%, t 0.25.

### ETH
#### Event study (F6 replication; extreme = decile of the trailing L days; next-24h gross return from entry at T+2h; excess vs all other hours; NW t, 48 lags; overlapping)

| segment | L (days) | group | hours in segment | unconditional mean 24h bps | extreme hours | mean 24h bps after extreme | excess bps (NW t) |
|---|---|---|---|---|---|---|---|
| train | 30 | extreme-negative | 20888 | 12.7 | 2225 | 19.8 | 7.9 (t 0.32) |
| train | 30 | extreme-positive | 20888 | 12.7 | 1885 | 70.6 | 63.6 (t 2.37) |
| train | 90 | extreme-negative | 19950 | 13.0 | 2070 | -10.2 | -25.9 (t -0.94) |
| train | 90 | extreme-positive | 19950 | 13.0 | 2070 | 69.6 | 63.2 (t 2.47) |
| train | 180 | extreme-negative | 17791 | 15.0 | 1771 | -23.6 | -42.9 (t -1.43) |
| train | 180 | extreme-positive | 17791 | 15.0 | 1921 | 60.0 | 50.4 (t 1.94) |
| holdout | 30 | extreme-negative | 9348 | -14.6 | 1093 | 11.0 | 29.0 (t 1.22) |
| holdout | 30 | extreme-positive | 9348 | -14.6 | 218 | -23.5 | -9.1 (t -0.24) |
| holdout | 90 | extreme-negative | 9348 | -14.6 | 1025 | -5.2 | 10.5 (t 0.39) |
| holdout | 90 | extreme-positive | 9348 | -14.6 | 49 | -105.5 | -91.4 (t -1.30) |
| holdout | 180 | extreme-negative | 9348 | -14.6 | 1008 | -0.9 | 15.3 (t 0.55) |
| holdout | 180 | extreme-positive | 9348 | -14.6 | 44 | -114.2 | -100.1 (t -1.37) |

#### LONG family: train grid
| L days | q % | prior-24h cond | trades | mean net bps | t | win rate |
|---|---|---|---|---|---|---|
| 30 | 5 | none | 193 | -20.3 | -0.81 | 46.6% |
| 30 | 5 | up | 97 | -7.2 | -0.26 | 44.3% |
| 30 | 5 | down | 139 | -13.7 | -0.43 | 53.2% |
| 30 | 10 | none | 266 | -34.4 | -1.62 | 46.2% |
| 30 | 10 | up | 144 | -2.6 | -0.11 | 45.1% |
| 30 | 10 | down | 205 | -40.0 | -1.56 | 50.7% |
| 90 | 5 | none | 177 | -36.9 | -1.39 | 45.2% |
| 90 | 5 | up | 93 | -19.8 | -0.63 | 44.1% |
| 90 | 5 | down | 136 | -28.8 | -0.91 | 50.0% |
| 90 | 10 | none | 245 | -49.0 | -2.24 | 44.9% |
| 90 | 10 | up | 140 | -26.0 | -1.07 | 44.3% |
| 90 | 10 | down | 180 | -45.9 | -1.65 | 46.1% |
| 180 | 5 | none | 153 | -26.4 | -0.90 | 47.7% |
| 180 | 5 | up | 77 | -36.7 | -1.00 | 45.5% |
| 180 | 5 | down | 114 | -14.9 | -0.45 | 50.0% |
| 180 | 10 | none | 218 | -54.9 | -2.16 | 45.9% |
| 180 | 10 | up | 126 | -10.2 | -0.38 | 50.8% |
| 180 | 10 | down | 158 | -49.5 | -1.50 | 48.1% |

Chosen on train: L=30d, q=10%, cond=up; train n=144, mean -2.6 bps, t -0.11, unadjusted p 0.9163; Bonferroni (0.05/18) fail.

ETH long strategy:
| segment | trades | win rate | net total return | gross total (no costs) | mean net bps/trade | max DD | Sharpe | t-stat | buy&hold spot (segment) | random-entry mean bps | random-entry total (mean) | permutation p | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | 144 | 45.1% | -9.62% | 39.22% | -2.6 | -39.21% | -0.07 | -0.11 | 91.8% | -17.5 | -22.5% | 0.2905 |  |
| holdout | 63 | 55.6% | 24.20% | 50.04% | 39.1 | -10.27% | 0.95 | 0.98 | -53.5% | -44.9 | -24.7% | 0.0168 | FAIL |

Walk-forward (91-day folds, from 50% of span):
| fold start | chosen | trades | net return |
|---|---|---|---|
| 2025-02-21 | (30, 5, 'down') | 22 | -3.40% |
| 2025-05-23 | (30, 5, 'down') | 16 | -14.80% |
| 2025-08-22 | (30, 5, 'down') | 18 | -24.24% |
| 2025-11-21 | (30, 10, 'up') | 16 | -0.79% |
| 2026-02-20 | (30, 10, 'up') | 11 | 2.88% |
| 2026-05-22 | (30, 10, 'up') | 20 | 24.74% |
| 2026-08-21 | (30, 10, 'up') | 13 | -1.41% |
| 2026-11-20 | (30, 10, 'up') | 2 | 0.70% |
Chained: 118 trades, win rate 54.2%, net total -21.19%, t -0.35.

#### SHORT family: train grid
| L days | q % | prior-24h cond | trades | mean net bps | t | win rate |
|---|---|---|---|---|---|---|
| 30 | 5 | none | 156 | -60.3 | -2.28 | 45.5% |
| 30 | 10 | none | 223 | -87.9 | -4.05 | 41.3% |
| 90 | 5 | none | 146 | -88.0 | -3.03 | 43.2% |
| 90 | 10 | none | 200 | -99.8 | -4.22 | 39.0% |
| 180 | 5 | none | 135 | -77.4 | -2.81 | 43.7% |
| 180 | 10 | none | 189 | -79.5 | -3.32 | 48.7% |

Chosen on train: L=30d, q=5%, cond=none; train n=156, mean -60.3 bps, t -2.28, unadjusted p 0.0227; Bonferroni (0.05/6) fail.

ETH short strategy:
| segment | trades | win rate | net total return | gross total (no costs) | mean net bps/trade | max DD | Sharpe | t-stat | buy&hold spot (segment) | random-entry mean bps | random-entry total (mean) | permutation p | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | 156 | 45.5% | -64.37% | -42.89% | -60.3 | -66.18% | -1.43 | -2.28 | 91.8% | -38.3 | -45.1% | 0.8054 |  |
| holdout | 8 | 37.5% | -3.92% | -1.57% | -46.8 | -7.37% | -0.51 | -0.51 | -53.5% | -14.6 | -1.2% | 0.6253 | FAIL |

Walk-forward (91-day folds, from 50% of span):
| fold start | chosen | trades | net return |
|---|---|---|---|
| 2025-02-21 | (30, 5, 'none') | 7 | -22.25% |
| 2025-05-23 | (30, 5, 'none') | 16 | -17.42% |
| 2025-08-22 | (30, 5, 'none') | 6 | -6.23% |
| 2025-11-21 | (30, 5, 'none') | 1 | 4.46% |
| 2026-02-20 | (30, 5, 'none') | 0 | 0.00% |
| 2026-05-22 | (30, 5, 'none') | 1 | -3.59% |
| 2026-08-21 | (30, 5, 'none') | 5 | -3.67% |
| 2026-11-20 | (30, 5, 'none') | 0 | 0.00% |
Chained: 36 trades, win rate 41.7%, net total -41.59%, t -2.19.

## Dataset A  Kraken Futures (latest ~365 days)

### BTC
#### Event study (F6 replication; extreme = decile of the trailing L days; next-24h gross return from entry at T+2h; excess vs all other hours; NW t, 48 lags; overlapping)

| segment | L (days) | group | hours in segment | unconditional mean 24h bps | extreme hours | mean 24h bps after extreme | excess bps (NW t) |
|---|---|---|---|---|---|---|---|
| train | 30 | extreme-negative | 5753 | -10.8 | 615 | -27.7 | -18.8 (t -0.90) |
| train | 30 | extreme-positive | 5753 | -10.8 | 748 | -16.0 | -6.0 (t -0.28) |
| train | 90 | extreme-negative | 5033 | -17.0 | 734 | -0.4 | 19.5 (t 0.90) |
| train | 90 | extreme-positive | 5033 | -17.0 | 632 | -8.7 | 9.4 (t 0.41) |
| train | 180 | extreme-negative | 3953 | -3.3 | 567 | 25.5 | 33.5 (t 1.63) |
| train | 180 | extreme-positive | 3953 | -3.3 | 445 | 2.7 | 6.7 (t 0.30) |
| holdout | 30 | extreme-negative | 2605 | -9.3 | 287 | -23.3 | -15.7 (t -0.47) |
| holdout | 30 | extreme-positive | 2605 | -9.3 | 324 | 7.1 | 18.8 (t 0.75) |
| holdout | 90 | extreme-negative | 2605 | -9.3 | 205 | -14.2 | -5.2 (t -0.14) |
| holdout | 90 | extreme-positive | 2605 | -9.3 | 421 | 1.8 | 13.3 (t 0.50) |
| holdout | 180 | extreme-negative | 2605 | -9.3 | 118 | 16.9 | 27.5 (t 0.55) |
| holdout | 180 | extreme-positive | 2605 | -9.3 | 649 | 8.5 | 23.8 (t 1.10) |

#### LONG family: train grid
| L days | q % | prior-24h cond | trades | mean net bps | t | win rate |
|---|---|---|---|---|---|---|
| 30 | 5 | none | 61 | -66.6 | -2.44 | 37.7% |
| 30 | 5 | up | 41 | -74.3 | -1.94 | 39.0% |
| 30 | 5 | down | 31 | -94.0 | -2.62 | 29.0% |
| 30 | 10 | none | 89 | -35.1 | -1.28 | 46.1% |
| 30 | 10 | up | 55 | -52.0 | -1.72 | 43.6% |
| 30 | 10 | down | 54 | -26.6 | -0.69 | 48.1% |
| 90 | 5 | none | 61 | -18.5 | -0.58 | 52.5% |
| 90 | 5 | up | 40 | -30.6 | -0.77 | 45.0% |
| 90 | 5 | down | 34 | -31.8 | -0.63 | 52.9% |
| 90 | 10 | none | 94 | -53.6 | -2.00 | 43.6% |
| 90 | 10 | up | 62 | -32.4 | -1.05 | 50.0% |
| 90 | 10 | down | 57 | -28.8 | -0.77 | 45.6% |
| 180 | 5 | none | 51 | -25.3 | -0.82 | 47.1% |
| 180 | 5 | up | 34 | -23.5 | -0.68 | 47.1% |
| 180 | 5 | down | 28 | -40.7 | -0.86 | 39.3% |
| 180 | 10 | none | 72 | -21.2 | -0.80 | 41.7% |
| 180 | 10 | up | 49 | -20.1 | -0.70 | 51.0% |
| 180 | 10 | down | 40 | 10.2 | 0.26 | 42.5% |

Chosen on train: L=180d, q=10%, cond=down; train n=40, mean 10.2 bps, t 0.26, unadjusted p 0.7964; Bonferroni (0.05/18) fail.

BTC long strategy:
| segment | trades | win rate | net total return | gross total (no costs) | mean net bps/trade | max DD | Sharpe | t-stat | buy&hold spot (segment) | random-entry mean bps | random-entry total (mean) | permutation p | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | 40 | 42.5% | 2.90% | 16.02% | 10.2 | -17.25% | 0.31 | 0.26 | -32.3% | -43.3 | -16.0% | 0.0550 |  |
| holdout | 20 | 35.0% | -10.46% | -4.93% | -52.6 | -17.22% | -1.87 | -1.02 | -16.5% | -40.5 | -7.8% | 0.5941 | FAIL |

Walk-forward (91-day folds, from 50% of span):
| fold start | chosen | trades | net return |
|---|---|---|---|
| 2026-06-04 | (180, 10, 'down') | 18 | -7.03% |
| 2026-09-03 | (180, 10, 'down') | 18 | -10.24% |
Chained: 36 trades, win rate 36.1%, net total -16.55%, t -1.46.

#### SHORT family: train grid
| L days | q % | prior-24h cond | trades | mean net bps | t | win rate |
|---|---|---|---|---|---|---|
| 30 | 5 | none | 76 | 10.9 | 0.41 | 48.7% |
| 30 | 10 | none | 99 | 4.8 | 0.22 | 45.5% |
| 90 | 5 | none | 60 | 22.8 | 0.75 | 53.3% |
| 90 | 10 | none | 76 | 9.7 | 0.34 | 43.4% |
| 180 | 5 | none | 38 | -22.5 | -0.80 | 47.4% |
| 180 | 10 | none | 52 | -18.9 | -0.75 | 42.3% |

Chosen on train: L=90d, q=5%, cond=none; train n=60, mean 22.8 bps, t 0.75, unadjusted p 0.4503; Bonferroni (0.05/6) fail.

BTC short strategy:
| segment | trades | win rate | net total return | gross total (no costs) | mean net bps/trade | max DD | Sharpe | t-stat | buy&hold spot (segment) | random-entry mean bps | random-entry total (mean) | permutation p | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | 60 | 53.3% | 12.87% | 35.00% | 22.8 | -14.89% | 0.90 | 0.75 | -32.3% | -17.5 | -10.0% | 0.0810 |  |
| holdout | 37 | 37.8% | -14.54% | -4.47% | -39.8 | -17.87% | -1.93 | -1.06 | -16.5% | -17.3 | -6.2% | 0.7193 | FAIL |

Walk-forward (91-day folds, from 50% of span):
| fold start | chosen | trades | net return |
|---|---|---|---|
| 2026-06-04 | (90, 5, 'none') | 49 | -19.10% |
| 2026-09-03 | (90, 5, 'none') | 29 | -4.71% |
Chained: 78 trades, win rate 44.9%, net total -22.91%, t -1.32.

### ETH
#### Event study (F6 replication; extreme = decile of the trailing L days; next-24h gross return from entry at T+2h; excess vs all other hours; NW t, 48 lags; overlapping)

| segment | L (days) | group | hours in segment | unconditional mean 24h bps | extreme hours | mean 24h bps after extreme | excess bps (NW t) |
|---|---|---|---|---|---|---|---|
| train | 30 | extreme-negative | 5753 | -13.2 | 612 | -9.1 | 4.6 (t 0.10) |
| train | 30 | extreme-positive | 5753 | -13.2 | 767 | -53.5 | -46.5 (t -1.98) |
| train | 90 | extreme-negative | 5033 | -22.0 | 706 | 11.2 | 38.6 (t 0.98) |
| train | 90 | extreme-positive | 5033 | -22.0 | 753 | -75.7 | -63.2 (t -2.21) |
| train | 180 | extreme-negative | 3953 | 0.1 | 531 | 31.5 | 36.2 (t 1.25) |
| train | 180 | extreme-positive | 3953 | 0.1 | 680 | -68.5 | -82.9 (t -3.04) |
| holdout | 30 | extreme-negative | 2605 | -10.7 | 312 | 26.6 | 42.4 (t 1.63) |
| holdout | 30 | extreme-positive | 2605 | -10.7 | 259 | 14.6 | 28.1 (t 0.94) |
| holdout | 90 | extreme-negative | 2605 | -10.7 | 309 | -40.4 | -33.7 (t -0.84) |
| holdout | 90 | extreme-positive | 2605 | -10.7 | 259 | 21.3 | 35.5 (t 1.08) |
| holdout | 180 | extreme-negative | 2605 | -10.7 | 244 | -24.1 | -14.8 (t -0.36) |
| holdout | 180 | extreme-positive | 2605 | -10.7 | 423 | 51.4 | 74.2 (t 1.58) |

#### LONG family: train grid
| L days | q % | prior-24h cond | trades | mean net bps | t | win rate |
|---|---|---|---|---|---|---|
| 30 | 5 | none | 56 | -74.5 | -1.59 | 37.5% |
| 30 | 5 | up | 30 | -59.9 | -1.07 | 36.7% |
| 30 | 5 | down | 40 | -61.6 | -1.02 | 45.0% |
| 30 | 10 | none | 94 | -70.2 | -2.05 | 42.6% |
| 30 | 10 | up | 56 | -34.5 | -0.86 | 41.1% |
| 30 | 10 | down | 63 | -69.3 | -1.48 | 44.4% |
| 90 | 5 | none | 66 | -41.9 | -0.97 | 48.5% |
| 90 | 5 | up | 38 | -8.7 | -0.17 | 44.7% |
| 90 | 5 | down | 43 | -46.0 | -0.75 | 53.5% |
| 90 | 10 | none | 96 | -57.2 | -1.68 | 45.8% |
| 90 | 10 | up | 60 | -10.6 | -0.25 | 45.0% |
| 90 | 10 | down | 62 | -75.1 | -1.56 | 46.8% |
| 180 | 5 | none | 55 | -17.8 | -0.47 | 50.9% |
| 180 | 5 | up | 34 | -37.6 | -0.94 | 41.2% |
| 180 | 5 | down | 34 | 0.6 | 0.01 | 55.9% |
| 180 | 10 | none | 78 | -12.8 | -0.35 | 43.6% |
| 180 | 10 | up | 49 | -5.0 | -0.12 | 40.8% |
| 180 | 10 | down | 46 | -30.7 | -0.63 | 43.5% |

Chosen on train: L=180d, q=5%, cond=down; train n=34, mean 0.6 bps, t 0.01, unadjusted p 0.9901; Bonferroni (0.05/18) fail.

ETH long strategy:
| segment | trades | win rate | net total return | gross total (no costs) | mean net bps/trade | max DD | Sharpe | t-stat | buy&hold spot (segment) | random-entry mean bps | random-entry total (mean) | permutation p | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | 34 | 55.9% | -1.17% | 9.45% | 0.6 | -16.53% | 0.01 | 0.01 | -38.6% | -45.2 | -14.3% | 0.1838 |  |
| holdout | 24 | 54.2% | -5.09% | 1.99% | -17.9 | -12.60% | -0.58 | -0.31 | -14.5% | -42.1 | -9.6% | 0.3235 | FAIL |

Walk-forward (91-day folds, from 50% of span):
| fold start | chosen | trades | net return |
|---|---|---|---|
| 2026-06-04 | (180, 5, 'down') | 24 | -8.51% |
| 2026-09-03 | (180, 10, 'up') | 14 | -17.15% |
Chained: 38 trades, win rate 52.6%, net total -24.20%, t -1.49.

#### SHORT family: train grid
| L days | q % | prior-24h cond | trades | mean net bps | t | win rate |
|---|---|---|---|---|---|---|
| 30 | 5 | none | 82 | 12.7 | 0.39 | 53.7% |
| 30 | 10 | none | 109 | -12.0 | -0.42 | 45.9% |
| 90 | 5 | none | 70 | 64.9 | 2.00 | 58.6% |
| 90 | 10 | none | 95 | 25.7 | 0.86 | 49.5% |
| 180 | 5 | none | 63 | 30.3 | 0.98 | 49.2% |
| 180 | 10 | none | 78 | 34.2 | 1.18 | 53.8% |

Chosen on train: L=90d, q=5%, cond=none; train n=70, mean 64.9 bps, t 2.00, unadjusted p 0.0454; Bonferroni (0.05/6) fail.

ETH short strategy:
| segment | trades | win rate | net total return | gross total (no costs) | mean net bps/trade | max DD | Sharpe | t-stat | buy&hold spot (segment) | random-entry mean bps | random-entry total (mean) | permutation p | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | 70 | 58.6% | 53.42% | 88.82% | 64.9 | -16.48% | 2.35 | 2.00 | -38.6% | -14.3 | -9.6% | 0.0124 |  |
| holdout | 33 | 39.4% | -13.13% | -4.05% | -39.0 | -19.66% | -1.51 | -0.82 | -14.5% | -17.0 | -5.5% | 0.6685 | FAIL |

Walk-forward (91-day folds, from 50% of span):
| fold start | chosen | trades | net return |
|---|---|---|---|
| 2026-06-04 | (90, 5, 'none') | 46 | -2.87% |
| 2026-09-03 | (90, 5, 'none') | 25 | -7.11% |
Chained: 71 trades, win rate 45.1%, net total -9.78%, t -0.34.

## Verdict

- B  Hyperliquid BTC long: holdout 90 trades (bar 100+), t -0.40 (bar > 3), net total -9.97%, permutation p 0.0768: FAIL.

- B  Hyperliquid BTC short: holdout 8 trades (bar 100+), t -0.27 (bar > 3), net total -1.23%, permutation p 0.5015: FAIL.

- B  Hyperliquid ETH long: holdout 63 trades (bar 100+), t 0.98 (bar > 3), net total 24.20%, permutation p 0.0168: FAIL.

- B  Hyperliquid ETH short: holdout 8 trades (bar 100+), t -0.51 (bar > 3), net total -3.92%, permutation p 0.6253: FAIL.

- A  Kraken Futures BTC long: holdout 20 trades (bar 100+), t -1.02 (bar > 3), net total -10.46%, permutation p 0.5941: FAIL.

- A  Kraken Futures BTC short: holdout 37 trades (bar 100+), t -1.06 (bar > 3), net total -14.54%, permutation p 0.7193: FAIL.

- A  Kraken Futures ETH long: holdout 24 trades (bar 100+), t -0.31 (bar > 3), net total -5.09%, permutation p 0.3235: FAIL.

- A  Kraken Futures ETH short: holdout 33 trades (bar 100+), t -0.82 (bar > 3), net total -13.13%, permutation p 0.6685: FAIL.

- Event study (descriptive, overlapping hours, F6 replication): largest holdout excess by dataset/asset (group, L): hyperliquid BTC: neg L=90d excess 53.1 bps, NW t 2.36; hyperliquid ETH: pos L=180d excess -100.1 bps, NW t -1.37; kraken BTC: pos L=180d excess 23.8 bps, NW t 1.10; kraken ETH: neg L=30d excess 42.4 bps, NW t 1.63. No cell reaches |t| > 3; 6 cells are examined per dataset/asset/segment (Bonferroni 0.05/6 needs about |t| > 2.64 with normal approximation).
