# Results (v1): macro windows around FOMC / CPI / NFP (spec Test 2)

Run 2026-12-04 05:25 UTC. Pre-registration `test_plan.md` + `test_plan-amendment-20261203-2215.md` (hash in `../PREREG-LOG.md`) + `test_plan-amendment-20261203-2225.md` (cost rule, 2C revision; hash logged; no macro return was computed before it was logged). **No result here authorizes a trade, a no-entry rule or any sizing. Verdict = result against the bar, pending Overseer review (never self-approved).**

## Hypothesis and source
Volatility and direction around scheduled releases differ from matched non-event windows (2A), a no-new-entry window around releases would avoid a worse loss/stop rate (2B), and the 5-minute reaction fades over the next hours (2C). Source note `raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md`; spec `raw/research/2026-12-03-timing-backtest-specs.md` (Test 2).

## Data and venue
Event dates: federalreserve.gov FOMC calendar and press releases; bls.gov schedule pages (`data/events.csv`, source URL per row; {'CPI': 82, 'FOMC': 54, 'NFP': 82}). 2020-01-01..2026-12-03 (the spec asks for 2019; 2019 not fetched: deviation). FOMC 2026-12-09 14:00 ET is a future meeting (time from the spec; verify before the event). Prices: Coinbase Exchange `GET https://api.exchange.coinbase.com/products/{BTC-USD,ETH-USD}/candles?granularity=60` for [t-2h, t+4h30m) per event (218 events) and up to 4 same-weekday same-ET-clock non-event controls (872 control windows); hourly candles for buy-and-hold. Deviation: spec names Binance.US prices; no Binance data used. Missing 1-minute bars (no trades) are forward-filled: BTC 0.00%, ETH 0.00% of minutes.

**venue**: Coinbase prices (proxy). Pass/fail cost (COST AMENDMENT 2): BUS = max(Binance.US taker 0.04% RT + measured p90 spread + 2 x p90 slippage at $10k [Kraken book proxy], 0.70% RT); KT1 = max(Kraken Pro T1 taker 1.60% RT + same measurement, 0.70% RT); result must also pass at 2x; sensitivity rows (Binance.US Advanced 0.14%, Kraken maker/mixed, Coinbase Advanced Intro, Buy/Convert null) never decide pass/fail. **cost_model**: FAKE. Round-trip bps: BTC BUS 70.000; BTC KT1 161.300; ETH BUS 70.000; ETH KT1 161.300.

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
| BTC | BUS | 29 | 87 | 348 | -80.2 | -60.4 | -19.8 [-61.9, 23.6] | 44.8% vs 40.8% | 4.0 pp [-16.7, 23.6] |
| BTC | KT1 | 29 | 87 | 348 | -171.5 | -151.7 | -19.8 [-62.4, 23.5] | 44.8% vs 40.8% | 4.0 pp [-15.8, 24.1] |
| ETH | BUS | 29 | 87 | 348 | -72.0 | -39.8 | -32.2 [-89.0, 26.8] | 54.0% vs 42.0% | 12.1 pp [-6.9, 30.2] |
| ETH | KT1 | 29 | 87 | 348 | -163.3 | -131.1 | -32.2 [-90.7, 26.3] | 54.0% vs 42.0% | 12.1 pp [-6.6, 30.7] |

## 2C (exploratory, FOMC only, no pass line as a trade; CPI/NFP are not in 2C)
PRIMARY (M2 method): initial 5-minute return r5 = ret(t, t+5m); 'switched' at t+Nh if sign(ret(t, t+Nh)) differs from sign(r5). Fraction switched vs 0.5: exact two-sided binomial p and permutation p (initial signs shuffled across events, 10,000). Reference only: M2's 4h fraction 0.63 of N=30 (about 19/30), binomial p about 0.20 (Researcher's calculation). Low power: about 8 meetings a year; 2026 n is tiny.

Reading: a fraction below 0.5 means the initial 5-minute direction persisted (fewer sign switches); above 0.5 means reversal. The N-hour return includes the initial move, so low fractions at 1h are partly mechanical. Multiple tests: 8 binomial tests per sample (4 horizons x 2 assets); Bonferroni threshold 0.05/8 = 0.00625 (2020-2025 BTC 1h binomial p 0.0079, ETH 1h p 0.0011). These are description-sample figures; 2026 n = 7 per asset has no power.

| asset | sample | N hours | FOMC n | switched | fraction | binomial p | permutation p | sign-aligned cumulative return t..t+Nh, mean bps [95% CI] |
|---|---|---|---|---|---|---|---|---|
| BTC | 2020-2025 | 1 | 47 | 14/47 | 0.298 | 0.008 | 0.008 | 58.8 [18.8, 100.4] |
| BTC | 2020-2025 | 2 | 47 | 17/47 | 0.362 | 0.079 | 0.081 | 61.7 [-3.3, 127.9] |
| BTC | 2020-2025 | 3 | 47 | 18/47 | 0.383 | 0.144 | 0.147 | 59.7 [-7.3, 125.3] |
| BTC | 2020-2025 | 4 | 47 | 20/47 | 0.426 | 0.382 | 0.382 | 53.2 [-19.8, 124.6] |
| BTC | 2026 holdout | 1 | 7 | 3/7 | 0.429 | 1.000 | 1.000 | 19.4 [-20.8, 58.1] |
| BTC | 2026 holdout | 2 | 7 | 3/7 | 0.429 | 1.000 | 1.000 | 38.5 [-44.1, 135.8] |
| BTC | 2026 holdout | 3 | 7 | 3/7 | 0.429 | 1.000 | 1.000 | 36.8 [-39.1, 122.6] |
| BTC | 2026 holdout | 4 | 7 | 3/7 | 0.429 | 1.000 | 1.000 | 40.4 [-26.0, 127.1] |
| BTC | all | 1 | 54 | 17/54 | 0.315 | 0.009 | 0.012 | 53.7 [17.1, 91.3] |
| BTC | all | 2 | 54 | 20/54 | 0.370 | 0.076 | 0.100 | 58.7 [1.4, 117.6] |
| BTC | all | 3 | 54 | 21/54 | 0.389 | 0.134 | 0.168 | 56.7 [-1.0, 115.6] |
| BTC | all | 4 | 54 | 23/54 | 0.426 | 0.341 | 0.410 | 51.5 [-14.1, 118.8] |
| ETH | 2020-2025 | 1 | 47 | 12/47 | 0.255 | 0.001 | 0.002 | 80.6 [28.8, 130.4] |
| ETH | 2020-2025 | 2 | 47 | 16/47 | 0.340 | 0.040 | 0.045 | 72.7 [3.3, 143.0] |
| ETH | 2020-2025 | 3 | 47 | 18/47 | 0.383 | 0.144 | 0.170 | 68.5 [-16.7, 152.1] |
| ETH | 2020-2025 | 4 | 47 | 16/47 | 0.340 | 0.040 | 0.054 | 83.0 [-16.5, 179.1] |
| ETH | 2026 holdout | 1 | 7 | 1/7 | 0.143 | 0.125 | 0.144 | 43.3 [-21.0, 106.1] |
| ETH | 2026 holdout | 2 | 7 | 3/7 | 0.429 | 1.000 | 1.000 | 69.7 [-33.7, 178.2] |
| ETH | 2026 holdout | 3 | 7 | 2/7 | 0.286 | 0.453 | 0.431 | 52.6 [-43.3, 144.8] |
| ETH | 2026 holdout | 4 | 7 | 2/7 | 0.286 | 0.453 | 0.419 | 68.4 [-8.4, 155.7] |
| ETH | all | 1 | 54 | 13/54 | 0.241 | 0.000 | 0.001 | 75.8 [30.6, 120.8] |
| ETH | all | 2 | 54 | 19/54 | 0.352 | 0.040 | 0.047 | 72.3 [11.5, 136.4] |
| ETH | all | 3 | 54 | 20/54 | 0.370 | 0.076 | 0.100 | 66.5 [-6.1, 140.5] |
| ETH | all | 4 | 54 | 18/54 | 0.333 | 0.020 | 0.034 | 81.1 [-2.7, 160.6] |

SUPPLEMENT 1: regression ret(t+5m,t+4h) on ret(t,t+5m), HC1 t (all FOMC):
| asset | sample | FOMC n | slope | t |
|---|---|---|---|---|
| BTC | all | 54 | -0.105 | -0.23 |
| BTC | 2020-2025 | 47 | -0.142 | -0.29 |
| BTC | 2026 | 7 | not measured | not measured |
| ETH | all | 54 | -0.431 | -0.55 |
| ETH | 2020-2025 | 47 | -0.483 | -0.58 |
| ETH | 2026 | 7 | not measured | not measured |

SUPPLEMENT 2: fixed fade rule on FOMC statements only (unclustered; reaction = ret(t,t+5m); enter at open of minute t+6, exit at open of minute t+246, side opposite the reaction; no tuning; placebo = random sign x control-window returns, 5,000 draws). n < 100 so it cannot meet the bar. Sharpe = daily closed-trade equity curve x sqrt(365).

| asset | row | segment | n | gross bps | net bps | net t | week-block CI (net bps) | win | total return | max DD | Sharpe | placebo p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC | BUS | 2020-2025 (fit/description) | 45 | 17.0 | -53.0 | -1.30 | -131.6 to 26.0 | 35.6% | -22.5% | -24.4% | -0.53 | 0.248 |
| BTC | BUS | 2026 holdout | 7 | 6.4 | -63.6 | -2.21 | -118.1 to -14.3 | 14.3% | -4.4% | -4.4% | -1.78 | 0.459 |
| BTC | BUS | all | 52 | 15.6 | -54.4 | -1.54 | -119.7 to 16.8 | 32.7% | -25.9% | -27.7% | -0.58 | 0.241 |
| BTC | KT1 | 2020-2025 (fit/description) | 45 | 17.0 | -144.3 | -3.54 | -222.9 to -65.3 | 24.4% | -48.9% | -48.9% | -1.29 | 0.240 |
| BTC | KT1 | 2026 holdout | 7 | 6.4 | -154.9 | -5.39 | -209.4 to -105.6 | 0.0% | -10.4% | -10.4% | -2.43 | 0.449 |
| BTC | KT1 | all | 52 | 15.6 | -145.7 | -4.12 | -211.0 to -74.5 | 21.2% | -54.2% | -54.2% | -1.37 | 0.257 |
| ETH | BUS | 2020-2025 (fit/description) | 45 | 13.8 | -56.2 | -1.01 | -157.1 to 55.2 | 28.9% | -24.7% | -30.1% | -0.41 | 0.338 |
| ETH | BUS | 2026 holdout | 7 | 4.2 | -65.8 | -2.28 | -115.3 to -12.5 | 28.6% | -4.5% | -4.5% | -1.81 | 0.481 |
| ETH | BUS | all | 52 | 12.5 | -57.5 | -1.19 | -142.2 to 41.8 | 28.8% | -28.1% | -33.3% | -0.45 | 0.324 |
| ETH | KT1 | 2020-2025 (fit/description) | 45 | 13.8 | -147.5 | -2.65 | -248.4 to -36.1 | 20.0% | -50.3% | -50.3% | -1.02 | 0.325 |
| ETH | KT1 | 2026 holdout | 7 | 4.2 | -157.1 | -5.44 | -206.6 to -103.8 | 0.0% | -10.5% | -10.5% | -2.43 | 0.487 |
| ETH | KT1 | all | 52 | 12.5 | -148.8 | -3.09 | -233.5 to -49.5 | 17.3% | -55.5% | -55.5% | -1.09 | 0.330 |

Walk-forward by year (fixed rule, per-year net):
| asset | row | year | n | net bps | t |
|---|---|---|---|---|---|
| BTC | BUS | 2020 | 6 | -50.7 | -0.53 |
| BTC | BUS | 2021 | 8 | -102.2 | -1.34 |
| BTC | BUS | 2022 | 8 | 79.0 | 0.52 |
| BTC | BUS | 2023 | 8 | -40.5 | -0.38 |
| BTC | BUS | 2024 | 7 | -202.1 | -2.21 |
| BTC | BUS | 2025 | 8 | -19.4 | -0.56 |
| BTC | BUS | 2026 | 7 | -63.6 | -2.21 |
| BTC | KT1 | 2020 | 6 | -142.0 | -1.48 |
| BTC | KT1 | 2021 | 8 | -193.5 | -2.54 |
| BTC | KT1 | 2022 | 8 | -12.3 | -0.08 |
| BTC | KT1 | 2023 | 8 | -131.8 | -1.22 |
| BTC | KT1 | 2024 | 7 | -293.4 | -3.21 |
| BTC | KT1 | 2025 | 8 | -110.7 | -3.22 |
| BTC | KT1 | 2026 | 7 | -154.9 | -5.39 |
| ETH | BUS | 2020 | 6 | -132.4 | -2.97 |
| ETH | BUS | 2021 | 8 | -86.9 | -1.62 |
| ETH | BUS | 2022 | 8 | 186.3 | 0.71 |
| ETH | BUS | 2023 | 8 | -19.8 | -0.18 |
| ETH | BUS | 2024 | 7 | -237.9 | -2.07 |
| ETH | BUS | 2025 | 8 | -87.9 | -2.25 |
| ETH | BUS | 2026 | 7 | -65.8 | -2.28 |
| ETH | KT1 | 2020 | 6 | -223.7 | -5.02 |
| ETH | KT1 | 2021 | 8 | -178.2 | -3.32 |
| ETH | KT1 | 2022 | 8 | 95.0 | 0.36 |
| ETH | KT1 | 2023 | 8 | -111.1 | -1.02 |
| ETH | KT1 | 2024 | 7 | -329.2 | -2.87 |
| ETH | KT1 | 2025 | 8 | -179.2 | -4.59 |
| ETH | KT1 | 2026 | 7 | -157.1 | -5.44 |

## Gates, DSR, PBO, verdict (FOMC fade supplement is the gated candidate; 2A/2B are measurements)
G1 = placebo permutation on the 2020-2025 events (no selection exists in the fixed rule); G2 = net mean over all out-of-sample years > 0; G3 = placebo permutation over all years; G4 = holdout bar (n >= 100, t > 3, net > 0, placebo p < 0.05). n_trials = 44. PBO over 8 variants (fade/momentum x FOMC/CPI/NFP/pooled).
| asset | row | holdout n | net bps | net t | placebo p | G1 | G2 | G3 | G4 | G5 (2x) | DSR | PBO | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC | BUS | 7 | -63.6 | -2.21 | 0.459 | False | False | False | False | False | 0.0000 | 0.188 | **FAIL** |
| BTC | KT1 | 7 | -154.9 | -5.39 | 0.449 | False | False | False | False | False | 0.0000 | 0.020 | **FAIL** |
| ETH | BUS | 7 | -65.8 | -2.28 | 0.481 | False | False | False | False | False | 0.0000 | 0.275 | **FAIL** |
| ETH | KT1 | 7 | -157.1 | -5.44 | 0.487 | False | False | False | False | False | 0.0000 | 0.116 | **FAIL** |

Hurdle and sensitivity rows for the FOMC fade supplement (re-costed from gross mean and SD):
| asset | row | kind | RT bps | segment | n | net bps | net t |
|---|---|---|---|---|---|---|---|
| BTC | BUS2x | 2x hurdle | 140.00 | fit | 45 | -123.0 | -3.02 |
| BTC | BUS2x | 2x hurdle | 140.00 | holdout | 7 | -133.6 | -4.65 |
| BTC | KT12x | 2x hurdle | 322.60 | fit | 45 | -305.6 | -7.50 |
| BTC | KT12x | 2x hurdle | 322.60 | holdout | 7 | -316.2 | -11.00 |
| BTC | S_BA14 | sensitivity only | 14.00 | fit | 45 | 3.0 | 0.07 |
| BTC | S_BA14 | sensitivity only | 14.00 | holdout | 7 | -7.6 | -0.26 |
| BTC | S_KT1_maker | sensitivity only | 81.30 | fit | 45 | -64.3 | -1.58 |
| BTC | S_KT1_maker | sensitivity only | 81.30 | holdout | 7 | -74.9 | -2.60 |
| BTC | S_KT1_mixed | sensitivity only | 121.30 | fit | 45 | -104.3 | -2.56 |
| BTC | S_KT1_mixed | sensitivity only | 121.30 | holdout | 7 | -114.9 | -4.00 |
| BTC | S_CBA_intro | sensitivity only | 181.30 | fit | 45 | -164.3 | -4.03 |
| BTC | S_CBA_intro | sensitivity only | 181.30 | holdout | 7 | -174.9 | -6.08 |
| BTC | S_BCONV | sensitivity only | null (not measured) | fit | 45 | not measured | not measured |
| BTC | S_BCONV | sensitivity only | null (not measured) | holdout | 7 | not measured | not measured |
| ETH | BUS2x | 2x hurdle | 140.00 | fit | 45 | -126.2 | -2.27 |
| ETH | BUS2x | 2x hurdle | 140.00 | holdout | 7 | -135.8 | -4.71 |
| ETH | KT12x | 2x hurdle | 322.60 | fit | 45 | -308.8 | -5.56 |
| ETH | KT12x | 2x hurdle | 322.60 | holdout | 7 | -318.4 | -11.03 |
| ETH | S_BA14 | sensitivity only | 14.00 | fit | 45 | -0.2 | -0.00 |
| ETH | S_BA14 | sensitivity only | 14.00 | holdout | 7 | -9.8 | -0.34 |
| ETH | S_KT1_maker | sensitivity only | 81.30 | fit | 45 | -67.5 | -1.21 |
| ETH | S_KT1_maker | sensitivity only | 81.30 | holdout | 7 | -77.1 | -2.67 |
| ETH | S_KT1_mixed | sensitivity only | 121.30 | fit | 45 | -107.5 | -1.93 |
| ETH | S_KT1_mixed | sensitivity only | 121.30 | holdout | 7 | -117.1 | -4.06 |
| ETH | S_CBA_intro | sensitivity only | 181.30 | fit | 45 | -167.5 | -3.01 |
| ETH | S_CBA_intro | sensitivity only | 181.30 | holdout | 7 | -177.1 | -6.14 |
| ETH | S_BCONV | sensitivity only | null (not measured) | fit | 45 | not measured | not measured |
| ETH | S_BCONV | sensitivity only | null (not measured) | holdout | 7 | not measured | not measured |

Buy-and-hold over 2026-01-01..2026-12-03 (hourly closes, no cost): BTC -39.71%; ETH -45.68%.

Not measured: [t+60m,t+24h] window (substitute above); event-minute bid-ask spread; hourly spread profile; 2019 events; 2B slots t+45m and t+60m; Coinbase Advanced costs.
