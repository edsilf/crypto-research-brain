# Results (v1): macro windows around FOMC / CPI / NFP (spec Test 2)

Run 2026-12-04 05:18 UTC. Pre-registration `test_plan.md` + `test_plan-amendment-20261203-2215.md` (hash in `../PREREG-LOG.md`; no macro return was computed before it was logged). **No result here authorizes a trade, a no-entry rule or any sizing. Verdict = result against the bar, pending Overseer review (never self-approved).**

## Hypothesis and source
Volatility and direction around scheduled releases differ from matched non-event windows (2A), a no-new-entry window around releases would avoid a worse loss/stop rate (2B), and the 5-minute reaction fades over the next hours (2C). Source note `raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md`; spec `raw/research/2026-12-03-timing-backtest-specs.md` (Test 2).

## Data and venue
Event dates: federalreserve.gov FOMC calendar and press releases; bls.gov schedule pages (`data/events.csv`, source URL per row; {'CPI': 82, 'FOMC': 54, 'NFP': 82}). 2020-01-01..2026-12-03 (the spec asks for 2019; 2019 not fetched: deviation). FOMC 2026-12-09 14:00 ET is a future meeting (time from the spec; verify before the event). Prices: Coinbase Exchange `GET https://api.exchange.coinbase.com/products/{BTC-USD,ETH-USD}/candles?granularity=60` for [t-2h, t+4h30m) per event (218 events) and up to 4 same-weekday same-ET-clock non-event controls (872 control windows); hourly candles for buy-and-hold. Deviation: spec names Binance.US prices; no Binance data used. Missing 1-minute bars (no trades) are forward-filled: BTC 0.00%, ETH 0.00% of minutes.

**venue**: Coinbase prices (proxy) with cost rows BUS (Binance.US taker 0.04% RT) and KT1 (Kraken Pro T1 1.60% RT), each + measured p90 spread + 2 x p90 slippage at the $10,000 clip (Kraken book; BUS spread is a proxy). **cost_model**: FAKE. Round-trip bps: BTC BUS 4.300; BTC KT1 160.300; ETH BUS 4.300; ETH KT1 160.300.

## 2A: multipliers (mean over events / mean over paired controls; cluster bootstrap by event, 5,000; pooled excludes same-ET-day clustered releases)
Holdout CI excluding 1 is the only reading that 'informs' a no-entry window; no trade is authorized. Windows [t+60m,t+24h] = not measured (windows end t+4h30m); the [t+60m,t+4h] row is a labelled substitute. The half-spread proxy is a last-resort stand-in (the historical book is not available); event-minute spread is not measured.

### BTC-USD
| window | release | 2020-2025 multiplier [95% CI] | 2026 holdout multiplier [95% CI] | holdout reading |
|---|---|---|---|---|
| pre60 [t-60m,t] | FOMC | 1.41 [0.96, 1.98] (n=47) | 1.14 [0.71, 1.97] (n=7) | CI includes 1 |
| pre60 [t-60m,t] | CPI | 1.06 [0.88, 1.28] (n=71) | 0.71 [0.41, 1.13] (n=11) | CI includes 1 |
| pre60 [t-60m,t] | NFP | 0.94 [0.70, 1.19] (n=71) | 0.59 [0.35, 0.92] (n=11) | CI excludes 1 |
| pre60 [t-60m,t] | pooled (unclustered) | 1.12 [0.94, 1.32] (n=185) | 0.79 [0.58, 1.05] (n=29) | CI includes 1 |
| [t,t+30m] | FOMC | 2.49 [1.88, 3.17] (n=47) | 2.00 [0.54, 5.43] (n=7) | CI includes 1 |
| [t,t+30m] | CPI | 3.27 [2.24, 4.58] (n=71) | 2.14 [1.10, 3.29] (n=11) | CI excludes 1 |
| [t,t+30m] | NFP | 2.35 [1.87, 2.91] (n=71) | 2.42 [1.27, 4.07] (n=11) | CI excludes 1 |
| [t,t+30m] | pooled (unclustered) | 2.73 [2.24, 3.30] (n=185) | 2.22 [1.44, 3.16] (n=29) | CI excludes 1 |
| [t,t+60m] | FOMC | 2.91 [2.19, 3.70] (n=47) | 1.46 [0.58, 3.47] (n=7) | CI includes 1 |
| [t,t+60m] | CPI | 2.57 [1.76, 3.63] (n=71) | 1.55 [0.92, 2.28] (n=11) | CI includes 1 |
| [t,t+60m] | NFP | 1.47 [1.15, 1.88] (n=71) | 2.19 [1.14, 3.44] (n=11) | CI excludes 1 |
| [t,t+60m] | pooled (unclustered) | 2.21 [1.82, 2.68] (n=185) | 1.76 [1.22, 2.42] (n=29) | CI excludes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | FOMC | 1.90 [1.43, 2.44] (n=47) | 1.06 [0.45, 1.72] (n=7) | CI includes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | CPI | 1.24 [0.96, 1.57] (n=71) | 0.78 [0.50, 1.11] (n=11) | CI includes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | NFP | 0.88 [0.64, 1.20] (n=71) | 0.73 [0.45, 1.10] (n=11) | CI includes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | pooled (unclustered) | 1.20 [1.00, 1.42] (n=185) | 0.80 [0.60, 1.02] (n=29) | CI includes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | FOMC | 2.54 [2.09, 3.04] (n=47) | 2.11 [1.44, 3.17] (n=7) | CI excludes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | CPI | 1.77 [1.42, 2.18] (n=71) | 1.46 [1.19, 1.78] (n=11) | CI excludes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | NFP | 1.43 [1.28, 1.59] (n=71) | 1.72 [1.39, 2.07] (n=11) | CI excludes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | pooled (unclustered) | 1.82 [1.62, 2.03] (n=185) | 1.71 [1.46, 2.01] (n=29) | CI excludes 1 |
| volume sum [t,t+60m) (supplement) | FOMC | 3.19 [2.57, 3.84] (n=47) | 1.44 [0.90, 2.36] (n=7) | CI includes 1 |
| volume sum [t,t+60m) (supplement) | CPI | 2.32 [1.81, 2.90] (n=71) | 1.37 [0.94, 1.91] (n=11) | CI includes 1 |
| volume sum [t,t+60m) (supplement) | NFP | 1.60 [1.40, 1.82] (n=71) | 1.70 [1.19, 2.24] (n=11) | CI excludes 1 |
| volume sum [t,t+60m) (supplement) | pooled (unclustered) | 2.26 [1.98, 2.57] (n=185) | 1.50 [1.19, 1.85] (n=29) | CI excludes 1 |

### ETH-USD
| window | release | 2020-2025 multiplier [95% CI] | 2026 holdout multiplier [95% CI] | holdout reading |
|---|---|---|---|---|
| pre60 [t-60m,t] | FOMC | 1.40 [0.94, 2.05] (n=47) | 1.27 [0.60, 1.86] (n=7) | CI includes 1 |
| pre60 [t-60m,t] | CPI | 1.09 [0.86, 1.37] (n=71) | 0.73 [0.41, 1.20] (n=11) | CI includes 1 |
| pre60 [t-60m,t] | NFP | 0.84 [0.65, 1.05] (n=71) | 1.34 [0.76, 2.28] (n=11) | CI includes 1 |
| pre60 [t-60m,t] | pooled (unclustered) | 1.08 [0.92, 1.28] (n=185) | 1.07 [0.75, 1.46] (n=29) | CI includes 1 |
| [t,t+30m] | FOMC | 2.39 [1.77, 3.11] (n=47) | 2.06 [0.57, 5.79] (n=7) | CI includes 1 |
| [t,t+30m] | CPI | 3.22 [2.27, 4.39] (n=71) | 3.13 [1.38, 4.91] (n=11) | CI excludes 1 |
| [t,t+30m] | NFP | 2.05 [1.65, 2.52] (n=71) | 2.19 [0.87, 4.45] (n=11) | CI includes 1 |
| [t,t+30m] | pooled (unclustered) | 2.59 [2.14, 3.10] (n=185) | 2.47 [1.44, 3.78] (n=29) | CI excludes 1 |
| [t,t+60m] | FOMC | 2.38 [1.73, 3.18] (n=47) | 1.22 [0.33, 3.65] (n=7) | CI includes 1 |
| [t,t+60m] | CPI | 2.67 [1.87, 3.66] (n=71) | 2.40 [1.12, 4.57] (n=11) | CI excludes 1 |
| [t,t+60m] | NFP | 1.43 [1.12, 1.79] (n=71) | 2.19 [1.16, 3.78] (n=11) | CI excludes 1 |
| [t,t+60m] | pooled (unclustered) | 2.13 [1.74, 2.57] (n=185) | 1.99 [1.21, 3.07] (n=29) | CI excludes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | FOMC | 1.64 [1.13, 2.25] (n=47) | 0.72 [0.38, 1.30] (n=7) | CI includes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | CPI | 1.09 [0.84, 1.39] (n=71) | 0.86 [0.50, 1.29] (n=11) | CI includes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | NFP | 0.97 [0.72, 1.25] (n=71) | 0.83 [0.37, 1.61] (n=11) | CI includes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | pooled (unclustered) | 1.14 [0.96, 1.34] (n=185) | 0.82 [0.56, 1.15] (n=29) | CI includes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | FOMC | 2.34 [1.88, 2.88] (n=47) | 2.10 [1.34, 3.30] (n=7) | CI excludes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | CPI | 1.66 [1.30, 2.04] (n=71) | 1.50 [1.15, 1.93] (n=11) | CI excludes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | NFP | 1.35 [1.21, 1.49] (n=71) | 1.73 [1.41, 2.10] (n=11) | CI excludes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | pooled (unclustered) | 1.70 [1.50, 1.92] (n=185) | 1.74 [1.45, 2.07] (n=29) | CI excludes 1 |
| volume sum [t,t+60m) (supplement) | FOMC | 2.98 [2.22, 3.81] (n=47) | 2.15 [1.17, 3.87] (n=7) | CI excludes 1 |
| volume sum [t,t+60m) (supplement) | CPI | 2.14 [1.65, 2.68] (n=71) | 1.68 [1.02, 2.69] (n=11) | CI excludes 1 |
| volume sum [t,t+60m) (supplement) | NFP | 1.57 [1.37, 1.76] (n=71) | 1.70 [1.10, 2.38] (n=11) | CI excludes 1 |
| volume sum [t,t+60m) (supplement) | pooled (unclustered) | 2.14 [1.84, 2.47] (n=185) | 1.82 [1.36, 2.42] (n=29) | CI excludes 1 |

Historical base rates (all events 2020-2026; context for the live predictions): prediction V = |ret(t,t+30m)| above the paired-control mean; R = sign(ret(t+5m,t+4h)) opposite sign(ret(t,t+5m)).
| asset | release | n (V) | V hit rate | n (R) | R hit rate |
|---|---|---|---|---|---|
| BTC | FOMC | 54 | 0.704 | 54 | 0.500 |
| BTC | CPI | 82 | 0.659 | 82 | 0.476 |
| BTC | NFP | 82 | 0.756 | 82 | 0.549 |
| BTC | all | 218 | 0.706 | 218 | 0.509 |
| ETH | FOMC | 54 | 0.685 | 54 | 0.407 |
| ETH | CPI | 82 | 0.707 | 82 | 0.415 |
| ETH | NFP | 82 | 0.695 | 82 | 0.537 |
| ETH | all | 218 | 0.697 | 218 | 0.459 |

## 2B: no-new-entry window around releases (dummy process; 2026 events only)
Dummy process: a long every 15 minutes, 4h hold, stop when a 1-minute open print is <= entry x 0.99 (exit at that open). Evaluated slots: entries at t, t+15m, t+30m (3 of the 5 slots in [t,t+60m]); slots t+45m and t+60m need prices beyond t+4h30m: not measured. Difference = event-window entries minus the same slots in controls (per event, cluster bootstrap by event, 5,000). **2B cannot pass**: event-minute spread is not measured.

| asset | row | events | event entries blocked by the rule | control entries | event net bps/trade | control net bps/trade | diff bps [95% CI] | stop-out rate event vs control | stop diff [CI] |
|---|---|---|---|---|---|---|---|---|---|
| BTC | BUS | 29 | 87 | 348 | -14.5 | 5.3 | -19.8 [-61.9, 23.6] | 44.8% vs 40.8% | 4.0 pp [-16.7, 23.6] |
| BTC | KT1 | 29 | 87 | 348 | -170.5 | -150.7 | -19.8 [-62.4, 23.5] | 44.8% vs 40.8% | 4.0 pp [-15.8, 24.1] |
| ETH | BUS | 29 | 87 | 348 | -6.3 | 25.9 | -32.2 [-89.0, 26.8] | 54.0% vs 42.0% | 12.1 pp [-6.9, 30.2] |
| ETH | KT1 | 29 | 87 | 348 | -162.3 | -130.1 | -32.2 [-90.7, 26.3] | 54.0% vs 42.0% | 12.1 pp [-6.6, 30.7] |

## 2C (exploratory, cannot pass): FOMC reaction regression and fixed fade rule
Regression ret(t+5m,t+4h) on ret(t,t+5m), HC1 t:
| asset | sample | FOMC n | slope | t |
|---|---|---|---|---|
| BTC | all | 54 | -0.105 | -0.23 |
| BTC | 2020-2025 | 47 | -0.142 | -0.29 |
| BTC | 2026 | 7 | not measured | not measured |
| ETH | all | 54 | -0.431 | -0.55 |
| ETH | 2020-2025 | 47 | -0.483 | -0.58 |
| ETH | 2026 | 7 | not measured | not measured |

Fixed fade rule (pooled unclustered releases; reaction = ret(t,t+5m); enter at open of minute t+6, exit at open of minute t+246, side opposite the reaction; no tuning; placebo = random sign x control-window returns, 5,000 draws). Sharpe = daily closed-trade equity curve x sqrt(365).

| asset | row | segment | n | gross bps | net bps | net t | week-block CI (net bps) | win | total return | max DD | Sharpe | placebo p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC | BUS | 2020-2025 (fit/description) | 185 | 22.4 | 18.1 | 1.17 | -13.2 to 49.7 | 54.1% | 34.2% | -21.2% | 0.48 | 0.032 |
| BTC | BUS | 2026 holdout | 29 | -21.6 | -25.9 | -1.15 | -64.3 to 16.2 | 31.0% | -7.4% | -10.0% | -1.15 | 0.768 |
| BTC | BUS | all | 214 | 16.4 | 12.1 | 0.88 | -14.3 to 39.8 | 50.9% | 24.2% | -21.2% | 0.34 | 0.066 |
| BTC | KT1 | 2020-2025 (fit/description) | 185 | 22.4 | -137.9 | -8.91 | -169.2 to -106.3 | 20.0% | -92.7% | -92.8% | -3.09 | 0.032 |
| BTC | KT1 | 2026 holdout | 29 | -21.6 | -181.9 | -8.10 | -220.3 to -139.8 | 10.3% | -41.4% | -41.4% | -4.64 | 0.760 |
| BTC | KT1 | all | 214 | 16.4 | -143.9 | -10.46 | -170.3 to -116.2 | 18.7% | -95.7% | -95.7% | -3.29 | 0.069 |
| ETH | BUS | 2020-2025 (fit/description) | 185 | 4.1 | -0.2 | -0.01 | -38.9 to 41.0 | 48.1% | -7.0% | -35.5% | -0.00 | 0.383 |
| ETH | BUS | 2026 holdout | 29 | -41.0 | -45.3 | -1.31 | -105.0 to 17.1 | 31.0% | -12.8% | -14.8% | -1.30 | 0.856 |
| ETH | BUS | all | 214 | -2.0 | -6.3 | -0.35 | -39.4 to 29.0 | 45.8% | -18.9% | -42.3% | -0.13 | 0.551 |
| ETH | KT1 | 2020-2025 (fit/description) | 185 | 4.1 | -156.2 | -7.73 | -194.9 to -115.0 | 22.7% | -94.9% | -95.2% | -2.78 | 0.400 |
| ETH | KT1 | 2026 holdout | 29 | -41.0 | -201.3 | -5.81 | -261.0 to -138.9 | 13.8% | -44.8% | -44.8% | -4.07 | 0.855 |
| ETH | KT1 | all | 214 | -2.0 | -162.3 | -8.96 | -195.4 to -127.0 | 21.5% | -97.2% | -97.3% | -2.94 | 0.558 |

Walk-forward by year (fixed rule, per-year net):
| asset | row | year | n | net bps | t |
|---|---|---|---|---|---|
| BTC | BUS | 2020 | 29 | 7.6 | 0.26 |
| BTC | BUS | 2021 | 32 | -1.2 | -0.03 |
| BTC | BUS | 2022 | 32 | 51.4 | 0.98 |
| BTC | BUS | 2023 | 32 | 24.8 | 0.76 |
| BTC | BUS | 2024 | 30 | -58.8 | -1.44 |
| BTC | BUS | 2025 | 30 | 83.0 | 3.05 |
| BTC | BUS | 2026 | 29 | -25.9 | -1.15 |
| BTC | KT1 | 2020 | 29 | -148.4 | -5.11 |
| BTC | KT1 | 2021 | 32 | -157.2 | -4.41 |
| BTC | KT1 | 2022 | 32 | -104.6 | -2.00 |
| BTC | KT1 | 2023 | 32 | -131.2 | -4.04 |
| BTC | KT1 | 2024 | 30 | -214.8 | -5.27 |
| BTC | KT1 | 2025 | 30 | -73.0 | -2.69 |
| BTC | KT1 | 2026 | 29 | -181.9 | -8.10 |
| ETH | BUS | 2020 | 29 | 30.1 | 0.84 |
| ETH | BUS | 2021 | 32 | 3.3 | 0.08 |
| ETH | BUS | 2022 | 32 | 36.2 | 0.47 |
| ETH | BUS | 2023 | 32 | 14.4 | 0.39 |
| ETH | BUS | 2024 | 30 | -53.9 | -1.19 |
| ETH | BUS | 2025 | 30 | -34.1 | -0.75 |
| ETH | BUS | 2026 | 29 | -45.3 | -1.31 |
| ETH | KT1 | 2020 | 29 | -125.9 | -3.51 |
| ETH | KT1 | 2021 | 32 | -152.7 | -3.50 |
| ETH | KT1 | 2022 | 32 | -119.8 | -1.55 |
| ETH | KT1 | 2023 | 32 | -141.6 | -3.88 |
| ETH | KT1 | 2024 | 30 | -209.9 | -4.65 |
| ETH | KT1 | 2025 | 30 | -190.1 | -4.21 |
| ETH | KT1 | 2026 | 29 | -201.3 | -5.81 |

## Gates, DSR, PBO, verdict (fixed fade rule is the gated candidate; 2A/2B are measurements)
G1 = placebo permutation on the 2020-2025 events (no selection exists in the fixed rule); G2 = net mean over all out-of-sample years > 0; G3 = placebo permutation over all years; G4 = holdout bar (n >= 100, t > 3, net > 0, placebo p < 0.05). n_trials = 36. PBO over 8 variants (fade/momentum x FOMC/CPI/NFP/pooled).
| asset | row | holdout n | net bps | net t | placebo p | G1 | G2 | G3 | G4 | DSR | PBO | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC | BUS | 29 | -25.9 | -1.15 | 0.768 | True | True | False | False | 0.0000 | 0.367 | **FAIL** |
| BTC | KT1 | 29 | -181.9 | -8.10 | 0.760 | True | False | False | False | 0.0000 | 0.021 | **FAIL** |
| ETH | BUS | 29 | -45.3 | -1.31 | 0.856 | False | False | False | False | 0.0000 | 0.553 | **FAIL** |
| ETH | KT1 | 29 | -201.3 | -5.81 | 0.855 | False | False | False | False | 0.0000 | 0.118 | **FAIL** |

Buy-and-hold over 2026-01-01..2026-12-03 (hourly closes, no cost): BTC -39.71%; ETH -45.68%.

Not measured: [t+60m,t+24h] window (substitute above); event-minute bid-ask spread; hourly spread profile; 2019 events; 2B slots t+45m and t+60m; Coinbase Advanced costs.
