# Results (v1): extreme funding -> next-24h spot return (spec Test 3) + RohOnChain (a) funding fade

Run 2026-12-04 05:15 UTC. Pre-registration: `test_plan.md` + `test_plan-amendment-20261203-2215.md` (hashes in `../PREREG-LOG.md`). Legacy v0 = `results_v0_legacy.md`. **Research only (cannot enter paper trading without a new Overseer review). Verdict = result against the bar, pending Overseer review (never self-approved).**

## Hypothesis and source
After extreme-negative perp funding the next-24h spot return is positive after costs (Memon et al. F6; spec Test 3), and a 24h fade after extreme funding works (RohOnChain (a), batch 05). Source note `raw/research/2026-12-03-timing-funding-rate-windows.md`; spec `raw/research/2026-12-03-timing-backtest-specs.md`.

## Data, venue, costs
- Funding A: Kraken Futures `GET https://futures.kraken.com/derivatives/api/v4/historicalfundingrates?symbol=PF_XBTUSD|PF_ETHUSD` (8770 hourly rows from 2025-12-03 09:00 UTC; endpoint serves ~365 days only). Funding B: Hyperliquid `POST https://api.hyperliquid.xyz/info {"type":"fundingHistory","coin":"BTC"|"ETH"}` (30678 hourly rows from 2023-05-12). Spot: Coinbase Exchange `GET /products/{BTC-USD,ETH-USD}/candles?granularity=3600`, 2023-05-01..2026-12-03. Deviation: spec prefers Binance USD-M funding / Binance.US spot; no Binance data used.
- **venue**: Coinbase spot prices (proxy), funding from Kraken Futures / Hyperliquid; cost rows BUS (Binance.US taker 0.04% RT) and KT1 (Kraken Pro T1 taker 1.60% RT), each + measured p90 spread + 2 x p90 slippage ($10k clip) from the live Kraken book. **cost_model** measured FAKE; Coinbase Advanced unknown. Shorts: same round-trip cost plus actual hourly funding received; no borrow.

| asset | row | total RT bps (fee + spread + 2 x slippage) |
|---|---|---|
| BTC | BUS | 4.300 |
| BTC | KT1 | 160.300 |
| ETH | BUS | 4.300 |
| ETH | KT1 | 160.300 |

Method: percentile = mid-rank of the funding rate at T within the preceding L days of rates (strictly prior). Entry open of the bar T+2h, exit after the hold at that bar's open; non-overlapping blocks (first event kept). Net = gross - round-trip cost (+ funding for shorts). t = mean net / SE; CI = week-block bootstrap (1,000). Placebo = random entries from segment hours (2,000 draws). Fit = through 2025-12-31, holdout = 2026-01-01.., also 2026-09-01...

## Dataset B Hyperliquid funding (2023-05..2026-12)

### BTC
Split for RohOnChain (a): first 70% of the funding span = 2023-05-12 to 2025-11-08; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 1795 | 0.4 | -3.9 | -2.89 | -6.7 to -1.0 | 46.0% | -51.79% | -54.73% | -1.60 |
| 1h (supplement) | BUS | holdout 2026 | 986 | 0.1 | -4.2 | -2.27 | -6.4 to -2.3 | 43.2% | -35.08% | -35.32% | -2.44 |
| 1h (supplement) | BUS | 2026-09+ | 189 | -1.6 | -5.9 | -1.22 | -10.6 to -0.2 | 41.3% | -10.91% | -12.01% | -2.82 |
| 1h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 1795 | 0.4 | -159.9 | -118.48 | -162.7 to -157.0 | 1.1% | -100.00% | -100.00% | -8.20 |
| 1h (supplement) | KT1 | holdout 2026 | 986 | 0.1 | -160.2 | -86.47 | -162.4 to -158.3 | 1.0% | -100.00% | -100.00% | -11.31 |
| 1h (supplement) | KT1 | 2026-09+ | 189 | -1.6 | -161.9 | -33.60 | -166.6 to -156.2 | 1.6% | -95.45% | -95.45% | -10.11 |
| 4h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 637 | 3.5 | -0.8 | -0.17 | -8.9 to 8.1 | 46.5% | -8.72% | -25.01% | -0.11 |
| 4h (supplement) | BUS | holdout 2026 | 360 | 2.7 | -1.6 | -0.27 | -11.0 to 6.0 | 47.2% | -7.98% | -14.66% | -0.35 |
| 4h (supplement) | BUS | 2026-09+ | 73 | -8.9 | -13.2 | -0.68 | -33.9 to 4.1 | 42.5% | -10.06% | -12.18% | -2.52 |
| 4h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 637 | 3.5 | -156.8 | -34.44 | -164.9 to -147.9 | 6.1% | -100.00% | -100.00% | -8.29 |
| 4h (supplement) | KT1 | holdout 2026 | 360 | 2.7 | -157.6 | -25.75 | -167.0 to -150.0 | 6.7% | -99.68% | -99.68% | -11.93 |
| 4h (supplement) | KT1 | 2026-09+ | 73 | -8.9 | -169.2 | -8.79 | -189.9 to -151.9 | 9.6% | -71.51% | -71.51% | -11.34 |
| 8h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 409 | 9.9 | 5.6 | 0.74 | -6.8 to 17.8 | 51.8% | 19.97% | -17.39% | 0.46 |
| 8h (supplement) | BUS | holdout 2026 | 228 | 6.9 | 2.6 | 0.29 | -12.3 to 15.0 | 46.9% | 3.93% | -13.48% | 0.31 |
| 8h (supplement) | BUS | 2026-09+ | 49 | -13.9 | -18.2 | -0.88 | -58.9 to 13.3 | 46.9% | -8.99% | -13.48% | -2.29 |
| 8h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 409 | 9.9 | -150.4 | -19.62 | -162.8 to -138.2 | 12.5% | -99.81% | -99.81% | -7.59 |
| 8h (supplement) | KT1 | holdout 2026 | 228 | 6.9 | -153.4 | -17.18 | -168.3 to -141.0 | 8.8% | -97.12% | -97.12% | -10.99 |
| 8h (supplement) | KT1 | 2026-09+ | 49 | -13.9 | -174.2 | -8.47 | -214.9 to -142.7 | 6.1% | -57.95% | -57.95% | -11.55 |
| 24h (primary) | BUS | fit 2019..2025 (signals from warm-up) | 201 | 31.1 | 26.8 | 1.41 | -0.5 to 56.8 | 58.7% | 59.34% | -23.85% | 0.86 |
| 24h (primary) | BUS | holdout 2026 | 119 | 2.9 | -1.4 | -0.07 | -43.3 to 33.4 | 48.7% | -4.89% | -30.54% | -0.07 |
| 24h (primary) | BUS | 2026-09+ | 30 | -75.6 | -79.9 | -1.74 | -193.7 to 7.9 | 50.0% | -22.13% | -26.46% | -3.38 |
| 24h (primary) | KT1 | fit 2019..2025 (signals from warm-up) | 201 | 31.1 | -129.2 | -6.77 | -156.5 to -99.2 | 26.9% | -93.20% | -93.20% | -3.84 |
| 24h (primary) | KT1 | holdout 2026 | 119 | 2.9 | -157.4 | -7.25 | -199.3 to -122.6 | 21.0% | -85.38% | -85.38% | -6.67 |
| 24h (primary) | KT1 | 2026-09+ | 30 | -75.6 | -235.9 | -5.15 | -349.7 to -148.1 | 6.7% | -51.61% | -51.61% | -8.11 |

24h holdout placebo p (random entries): 0.244. Overlapping-hours robustness (excess bps vs other hours, NW t): fit 33.5 bps, t 1.78, 1795 extreme hours; holdout 23.1 bps, t 1.03, 982 extreme hours.

Exploratory only (prior-24h return ending at entry; cannot pass):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| up | BUS | 139 | 37.0 | 1.69 | 71 | 3.4 | 0.13 |
| up | KT1 | 139 | -119.0 | -5.43 | 71 | -152.6 | -5.99 |
| down | BUS | 133 | 29.2 | 1.24 | 84 | 3.2 | 0.11 |
| down | KT1 | 133 | -126.8 | -5.40 | 84 | -152.8 | -5.21 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=213, mean 19.7 bps, t 1.16; q=5%: n=169, mean 23.6 bps, t 1.24; q=1%: n=57, mean 41.4 bps, t 1.17.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=5% | BUS | fit | 169 | 27.9 | 23.6 | 1.24 | -13.7 to 58.7 | 41.59% | -17.44% |
| q=5% | BUS | holdout | 101 | 13.4 | 9.1 | 0.37 | -45.3 to 63.0 | 6.36% | -27.55% |
| q=5% | KT1 | fit | 169 | 27.9 | -132.4 | -6.95 | -169.7 to -97.3 | -90.02% | -90.02% |
| q=5% | KT1 | holdout | 101 | 13.4 | -146.9 | -6.01 | -201.3 to -93.0 | -78.26% | -78.53% |
Holdout placebo p 0.134; selection-aware in-sample permutation p 0.497.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=206, mean -13.4 bps, t -0.78; q=5%: n=149, mean -33.9 bps, t -1.56; q=1%: n=66, mean -43.6 bps, t -1.21.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=10% | BUS | fit | 206 | -9.1 | -13.4 | -0.78 | -46.2 to 18.8 | -28.84% | -44.87% |
| q=10% | BUS | holdout | 25 | 2.2 | -2.1 | -0.10 | -31.7 to 39.1 | -0.66% | -3.23% |
| q=10% | KT1 | fit | 206 | -9.1 | -169.4 | -9.83 | -202.2 to -137.2 | -97.23% | -97.23% |
| q=10% | KT1 | holdout | 25 | 2.2 | -158.1 | -7.67 | -187.7 to -116.9 | -32.96% | -32.96% |
Holdout placebo p 0.620; selection-aware in-sample permutation p 0.728.

### ETH
Split for RohOnChain (a): first 70% of the funding span = 2023-05-12 to 2025-11-08; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 1841 | 0.0 | -4.3 | -2.16 | -6.9 to -1.4 | 47.4% | -57.42% | -59.18% | -1.26 |
| 1h (supplement) | BUS | holdout 2026 | 944 | 0.4 | -3.9 | -1.45 | -7.1 to 0.4 | 46.3% | -32.65% | -37.74% | -1.59 |
| 1h (supplement) | BUS | 2026-09+ | 212 | 2.1 | -2.2 | -0.33 | -11.2 to 7.1 | 46.2% | -5.40% | -12.99% | -0.71 |
| 1h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 1841 | 0.0 | -160.3 | -80.97 | -162.9 to -157.4 | 2.4% | -100.00% | -100.00% | -8.58 |
| 1h (supplement) | KT1 | holdout 2026 | 944 | 0.4 | -159.9 | -59.98 | -163.1 to -155.6 | 3.0% | -100.00% | -100.00% | -10.57 |
| 1h (supplement) | KT1 | 2026-09+ | 212 | 2.1 | -158.2 | -24.30 | -167.2 to -148.9 | 3.3% | -96.63% | -96.63% | -10.01 |
| 4h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 695 | -0.7 | -5.0 | -0.72 | -14.5 to 4.3 | 49.6% | -37.21% | -53.03% | -0.51 |
| 4h (supplement) | BUS | holdout 2026 | 350 | 5.9 | 1.6 | 0.21 | -8.4 to 12.8 | 49.7% | 1.92% | -18.18% | 0.21 |
| 4h (supplement) | BUS | 2026-09+ | 88 | 6.5 | 2.2 | 0.14 | -20.0 to 26.1 | 47.7% | 0.96% | -11.96% | 0.28 |
| 4h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 695 | -0.7 | -161.0 | -23.25 | -170.5 to -151.7 | 9.4% | -100.00% | -100.00% | -8.29 |
| 4h (supplement) | KT1 | holdout 2026 | 350 | 5.9 | -154.4 | -19.66 | -164.4 to -143.2 | 9.4% | -99.58% | -99.59% | -10.37 |
| 4h (supplement) | KT1 | 2026-09+ | 88 | 6.5 | -153.8 | -9.69 | -176.0 to -129.9 | 10.2% | -74.69% | -74.69% | -10.08 |
| 8h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 449 | -2.7 | -7.0 | -0.58 | -25.9 to 10.7 | 51.7% | -37.08% | -50.79% | -0.43 |
| 8h (supplement) | BUS | holdout 2026 | 232 | 12.1 | 7.8 | 0.67 | -15.5 to 29.6 | 48.7% | 15.60% | -15.27% | 0.69 |
| 8h (supplement) | BUS | 2026-09+ | 61 | 0.6 | -3.7 | -0.23 | -44.5 to 33.0 | 47.5% | -2.66% | -14.54% | -0.45 |
| 8h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 449 | -2.7 | -163.0 | -13.55 | -181.9 to -145.3 | 19.8% | -99.95% | -99.95% | -6.83 |
| 8h (supplement) | KT1 | holdout 2026 | 232 | 12.1 | -148.2 | -12.57 | -171.5 to -126.4 | 14.2% | -96.98% | -97.01% | -8.87 |
| 8h (supplement) | KT1 | 2026-09+ | 61 | 0.6 | -159.7 | -10.01 | -200.5 to -123.0 | 8.2% | -62.71% | -62.71% | -10.14 |
| 24h (primary) | BUS | fit 2019..2025 (signals from warm-up) | 228 | -24.7 | -29.0 | -1.18 | -71.4 to 14.3 | 50.9% | -56.14% | -68.93% | -0.73 |
| 24h (primary) | BUS | holdout 2026 | 114 | 7.1 | 2.8 | 0.10 | -52.7 to 59.3 | 50.0% | -2.01% | -25.35% | 0.10 |
| 24h (primary) | BUS | 2026-09+ | 30 | -16.5 | -20.8 | -0.51 | -124.2 to 61.6 | 46.7% | -6.72% | -17.22% | -1.03 |
| 24h (primary) | KT1 | fit 2019..2025 (signals from warm-up) | 228 | -24.7 | -185.0 | -7.53 | -227.4 to -141.7 | 23.7% | -98.80% | -98.83% | -4.25 |
| 24h (primary) | KT1 | holdout 2026 | 114 | 7.1 | -153.2 | -5.37 | -208.7 to -96.7 | 27.2% | -83.70% | -83.90% | -5.20 |
| 24h (primary) | KT1 | 2026-09+ | 30 | -16.5 | -176.8 | -4.37 | -280.2 to -94.4 | 26.7% | -41.87% | -41.87% | -7.28 |

24h holdout placebo p (random entries): 0.230. Overlapping-hours robustness (excess bps vs other hours, NW t): fit -37.8 bps, t -1.31, 1841 extreme hours; holdout 13.0 bps, t 0.44, 944 extreme hours.

Exploratory only (prior-24h return ending at entry; cannot pass):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| up | BUS | 130 | 15.2 | 0.58 | 55 | 17.4 | 0.48 |
| up | KT1 | 130 | -140.8 | -5.34 | 55 | -138.6 | -3.87 |
| down | BUS | 165 | -25.9 | -0.81 | 87 | -10.8 | -0.30 |
| down | KT1 | 165 | -181.9 | -5.70 | 87 | -166.8 | -4.64 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=245, mean -23.4 bps, t -1.07; q=5%: n=178, mean -9.9 bps, t -0.37; q=1%: n=82, mean 20.4 bps, t 0.44.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 82 | 24.7 | 20.4 | 0.44 | -44.1 to 90.0 | 9.71% | -34.28% |
| q=1% | BUS | holdout | 33 | 24.5 | 20.2 | 0.35 | -64.3 to 90.6 | 4.98% | -18.35% |
| q=1% | KT1 | fit | 82 | 24.7 | -135.6 | -2.90 | -200.1 to -66.0 | -69.77% | -71.32% |
| q=1% | KT1 | holdout | 33 | 24.5 | -135.8 | -2.33 | -220.3 to -65.4 | -37.48% | -38.71% |
Holdout placebo p 0.219; selection-aware in-sample permutation p 0.702.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=200, mean -74.0 bps, t -3.13; q=5%: n=148, mean -63.1 bps, t -2.20; q=1%: n=65, mean -67.0 bps, t -1.42.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 65 | -62.7 | -67.0 | -1.42 | -168.8 to 25.5 | -38.45% | -40.09% |
| q=1% | BUS | holdout | 7 | -20.6 | -24.9 | -0.25 | -156.6 to 212.1 | -1.93% | -6.15% |
| q=1% | KT1 | fit | 65 | -62.7 | -223.0 | -4.74 | -324.8 to -130.5 | -78.04% | -78.09% |
| q=1% | KT1 | holdout | 7 | -20.6 | -180.9 | -1.84 | -312.6 to 56.1 | -12.18% | -14.23% |
Holdout placebo p 0.642; selection-aware in-sample permutation p 0.974.

## Dataset A Kraken Futures funding (latest ~365 days)

### BTC
Split for RohOnChain (a): first 70% of the funding span = 2025-12-03 to 2026-08-16; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 1h (supplement) | BUS | holdout 2026 | 693 | 1.0 | -3.3 | -1.62 | -7.0 to 0.6 | 40.5% | -21.18% | -26.45% | -2.03 |
| 1h (supplement) | BUS | 2026-09+ | 89 | 4.6 | 0.3 | 0.04 | -13.5 to 14.9 | 32.6% | -0.00% | -4.78% | 0.06 |
| 1h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 1h (supplement) | KT1 | holdout 2026 | 693 | 1.0 | -159.3 | -78.36 | -163.0 to -155.4 | 2.0% | -100.00% | -100.00% | -10.42 |
| 1h (supplement) | KT1 | 2026-09+ | 89 | 4.6 | -155.7 | -17.97 | -169.5 to -141.1 | 4.5% | -75.33% | -75.33% | -10.25 |
| 4h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | BUS | holdout 2026 | 273 | 2.8 | -1.5 | -0.25 | -14.4 to 11.8 | 47.6% | -5.21% | -19.96% | -0.28 |
| 4h (supplement) | BUS | 2026-09+ | 47 | 12.2 | 7.9 | 0.42 | -33.2 to 58.1 | 51.1% | 3.37% | -7.42% | 0.75 |
| 4h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | KT1 | holdout 2026 | 273 | 2.8 | -157.5 | -26.81 | -170.4 to -144.2 | 4.8% | -98.71% | -98.74% | -11.07 |
| 4h (supplement) | KT1 | 2026-09+ | 47 | 12.2 | -148.1 | -7.80 | -189.2 to -97.9 | 10.6% | -50.61% | -51.93% | -9.25 |
| 8h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | BUS | holdout 2026 | 188 | 2.3 | -2.0 | -0.18 | -21.3 to 17.5 | 46.8% | -5.68% | -22.89% | -0.18 |
| 8h (supplement) | BUS | 2026-09+ | 38 | -2.9 | -7.2 | -0.21 | -39.8 to 23.7 | 42.1% | -3.50% | -10.94% | -0.42 |
| 8h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | KT1 | holdout 2026 | 188 | 2.3 | -158.0 | -14.22 | -177.3 to -138.5 | 9.0% | -95.10% | -95.18% | -9.70 |
| 8h (supplement) | KT1 | 2026-09+ | 38 | -2.9 | -163.2 | -4.71 | -195.8 to -132.3 | 13.2% | -46.94% | -46.94% | -7.98 |
| 24h (primary) | BUS | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | BUS | holdout 2026 | 106 | -2.1 | -6.4 | -0.27 | -54.7 to 39.1 | 50.0% | -9.32% | -27.06% | -0.28 |
| 24h (primary) | BUS | 2026-09+ | 27 | -79.1 | -83.4 | -1.85 | -149.3 to -18.3 | 40.7% | -20.82% | -24.36% | -3.55 |
| 24h (primary) | KT1 | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | KT1 | holdout 2026 | 106 | -2.1 | -162.4 | -6.93 | -210.7 to -116.9 | 23.6% | -82.91% | -84.27% | -6.32 |
| 24h (primary) | KT1 | 2026-09+ | 27 | -79.1 | -239.4 | -5.31 | -305.3 to -174.3 | 11.1% | -48.41% | -49.76% | -8.01 |

24h holdout placebo p (random entries): 0.336. Overlapping-hours robustness (excess bps vs other hours, NW t): fit not measured; holdout 32.1 bps, t 1.65, 690 extreme hours.

Exploratory only (prior-24h return ending at entry; cannot pass):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| up | BUS | 0 | not measured | not measured | 68 | 6.1 | 0.21 |
| up | KT1 | 0 | not measured | not measured | 68 | -149.9 | -5.12 |
| down | BUS | 0 | not measured | not measured | 60 | 14.3 | 0.45 |
| down | KT1 | 0 | not measured | not measured | 60 | -141.7 | -4.48 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=94, mean -28.0 bps, t -1.04; q=5%: n=61, mean 6.5 bps, t 0.20; q=1%: n=19, mean -59.7 bps, t -1.11.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=5% | BUS | fit | 61 | 10.8 | 6.5 | 0.20 | -57.6 to 61.8 | 2.09% | -13.03% |
| q=5% | BUS | holdout | 26 | -44.9 | -49.2 | -0.99 | -130.0 to 51.3 | -12.76% | -21.70% |
| q=5% | KT1 | fit | 61 | 10.8 | -149.5 | -4.68 | -213.6 to -94.2 | -60.88% | -60.88% |
| q=5% | KT1 | holdout | 26 | -44.9 | -205.2 | -4.12 | -286.0 to -104.7 | -42.16% | -44.81% |
Holdout placebo p 0.753; selection-aware in-sample permutation p 0.350.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=76, mean 35.4 bps, t 1.25; q=5%: n=60, mean 48.5 bps, t 1.60; q=1%: n=25, mean -7.3 bps, t -0.18.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=5% | BUS | fit | 60 | 52.8 | 48.5 | 1.60 | -0.1 to 115.6 | 31.58% | -10.80% |
| q=5% | BUS | holdout | 37 | -9.8 | -14.1 | -0.37 | -81.7 to 35.5 | -5.98% | -13.26% |
| q=5% | KT1 | fit | 60 | 52.8 | -107.5 | -3.56 | -156.1 to -40.4 | -48.57% | -50.89% |
| q=5% | KT1 | holdout | 37 | -9.8 | -170.1 | -4.52 | -237.7 to -120.5 | -47.51% | -47.51% |
Holdout placebo p 0.708; selection-aware in-sample permutation p 0.167.

### ETH
Split for RohOnChain (a): first 70% of the funding span = 2025-12-03 to 2026-08-16; last 30% afterwards.

#### Test 3 locked rule: long spot after extreme-negative funding (L=180d, bottom decile), non-overlapping blocks
| horizon | row | segment | n | gross bps | net bps | net t | week-block 95% CI (net bps) | win | total return | max DD | Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 1h (supplement) | BUS | holdout 2026 | 777 | 1.7 | -2.6 | -1.14 | -5.5 to 0.6 | 45.8% | -19.77% | -27.48% | -1.25 |
| 1h (supplement) | BUS | 2026-09+ | 237 | 5.1 | 0.8 | 0.16 | -3.9 to 5.3 | 47.3% | 1.20% | -9.25% | 0.33 |
| 1h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 1h (supplement) | KT1 | holdout 2026 | 777 | 1.7 | -158.6 | -68.92 | -161.5 to -155.4 | 1.9% | -100.00% | -100.00% | -10.29 |
| 1h (supplement) | KT1 | 2026-09+ | 237 | 5.1 | -155.2 | -31.87 | -159.9 to -150.7 | 2.5% | -97.56% | -97.56% | -11.38 |
| 4h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | BUS | holdout 2026 | 304 | 2.7 | -1.6 | -0.26 | -10.4 to 8.6 | 51.0% | -6.37% | -13.89% | -0.27 |
| 4h (supplement) | BUS | 2026-09+ | 96 | 3.8 | -0.5 | -0.04 | -20.0 to 21.1 | 50.0% | -1.12% | -7.95% | -0.13 |
| 4h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 4h (supplement) | KT1 | holdout 2026 | 304 | 2.7 | -157.6 | -25.74 | -166.4 to -147.4 | 6.9% | -99.21% | -99.21% | -11.05 |
| 4h (supplement) | KT1 | 2026-09+ | 96 | 3.8 | -156.5 | -13.08 | -176.0 to -134.9 | 9.4% | -78.15% | -78.15% | -12.29 |
| 8h (supplement) | BUS | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | BUS | holdout 2026 | 213 | 4.9 | 0.6 | 0.05 | -15.9 to 17.6 | 47.4% | -1.41% | -15.61% | 0.07 |
| 8h (supplement) | BUS | 2026-09+ | 70 | -9.7 | -14.0 | -0.72 | -43.9 to 22.9 | 45.7% | -10.13% | -10.71% | -1.52 |
| 8h (supplement) | KT1 | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 8h (supplement) | KT1 | holdout 2026 | 213 | 4.9 | -155.4 | -14.31 | -171.9 to -138.4 | 12.2% | -96.54% | -96.58% | -9.50 |
| 8h (supplement) | KT1 | 2026-09+ | 70 | -9.7 | -170.0 | -8.79 | -199.9 to -133.1 | 14.3% | -70.16% | -70.16% | -11.51 |
| 24h (primary) | BUS | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | BUS | holdout 2026 | 120 | 4.9 | 0.6 | 0.02 | -53.3 to 53.9 | 53.3% | -4.80% | -27.05% | 0.02 |
| 24h (primary) | BUS | 2026-09+ | 38 | -61.1 | -65.4 | -1.67 | -130.7 to 1.5 | 50.0% | -22.91% | -23.69% | -3.26 |
| 24h (primary) | KT1 | fit 2019..2025 (signals from warm-up) | 0 | not measured | not measured | not measured | not measured to not measured | not measured% | 0.00% | 0.00% | not measured |
| 24h (primary) | KT1 | holdout 2026 | 120 | 4.9 | -155.4 | -5.50 | -209.3 to -102.1 | 23.3% | -85.60% | -86.74% | -5.33 |
| 24h (primary) | KT1 | 2026-09+ | 38 | -61.1 | -221.4 | -5.66 | -286.7 to -154.5 | 13.2% | -57.77% | -57.77% | -9.19 |

24h holdout placebo p (random entries): 0.259. Overlapping-hours robustness (excess bps vs other hours, NW t): fit not measured; holdout 20.5 bps, t 0.85, 775 extreme hours.

Exploratory only (prior-24h return ending at entry; cannot pass):
| split | row | fit n | fit net bps | fit t | holdout n | holdout net bps | holdout t |
|---|---|---|---|---|---|---|---|
| up | BUS | 0 | not measured | not measured | 65 | 13.1 | 0.32 |
| up | KT1 | 0 | not measured | not measured | 65 | -142.9 | -3.53 |
| down | BUS | 0 | not measured | not measured | 77 | -13.9 | -0.43 |
| down | KT1 | 0 | not measured | not measured | 77 | -169.9 | -5.23 |

#### RohOnChain (a) long (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=96, mean -31.6 bps, t -0.92; q=5%: n=66, mean -16.3 bps, t -0.37; q=1%: n=24, mean -4.0 bps, t -0.04.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=1% | BUS | fit | 24 | 0.3 | -4.0 | -0.04 | -146.9 to 123.7 | -3.38% | -19.52% |
| q=1% | BUS | holdout | 13 | -49.6 | -53.9 | -0.60 | -180.3 to 75.4 | -7.38% | -10.80% |
| q=1% | KT1 | fit | 24 | 0.3 | -160.0 | -1.68 | -302.9 to -32.3 | -33.82% | -35.81% |
| q=1% | KT1 | holdout | 13 | -49.6 | -209.9 | -2.35 | -336.3 to -80.6 | -24.60% | -24.60% |
Holdout placebo p 0.652; selection-aware in-sample permutation p 0.587.

#### RohOnChain (a) short (L=90d; tail chosen on first 70%)
Tuning table (BUS net on first 70%): q=10%: n=95, mean 50.5 bps, t 1.70; q=5%: n=70, mean 92.8 bps, t 2.85; q=1%: n=36, mean 78.6 bps, t 1.64.

| tail | row | segment | n | gross bps | net bps | net t | CI (net bps) | total return | max DD |
|---|---|---|---|---|---|---|---|---|---|
| q=5% | BUS | fit | 70 | 97.1 | 92.8 | 2.85 | 21.7 to 184.8 | 86.23% | -13.37% |
| q=5% | BUS | holdout | 34 | -5.4 | -9.7 | -0.21 | -77.2 to 55.8 | -4.37% | -13.97% |
| q=5% | KT1 | fit | 70 | 97.1 | -63.2 | -1.94 | -134.3 to 28.8 | -37.46% | -47.63% |
| q=5% | KT1 | holdout | 34 | -5.4 | -165.7 | -3.60 | -233.2 to -100.2 | -44.02% | -44.04% |
Holdout placebo p 0.646; selection-aware in-sample permutation p 0.037.

## Gates, DSR, PBO and verdicts

Test 3 locked rule, 24h, per dataset / asset / cost row (G1 = signal-shift permutation on the fit period [no selection in the locked rule], G2 = net mean over the whole out-of-sample post-warm-up sample > 0, G3 = signal-shift permutation on the whole post-warm-up sample, G4 = holdout bar; n_trials = 124):
| dataset | asset | row | holdout n | net bps | net t | placebo p | G1 | G2 | G3 | G4 | DSR | PBO | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hyperliquid | BTC | BUS | 119 | -1.4 | -0.07 | 0.244 | False | True | False | False | 0.0530 | 0.776 | **FAIL** |
| hyperliquid | BTC | KT1 | 119 | -157.4 | -7.25 | 0.244 | False | False | False | False | 0.0000 | 0.041 | **FAIL** |
| hyperliquid | ETH | BUS | 114 | 2.8 | 0.10 | 0.230 | False | False | False | False | 0.0219 | 0.161 | **FAIL** |
| hyperliquid | ETH | KT1 | 114 | -153.2 | -5.37 | 0.230 | False | False | False | False | 0.0000 | 0.009 | **FAIL** |
| kraken | BTC | BUS | 106 | -6.4 | -0.27 | 0.336 | None | False | False | False | 0.0029 | 0.449 | **FAIL** |
| kraken | BTC | KT1 | 106 | -162.4 | -6.93 | 0.336 | None | False | False | False | 0.0000 | 0.269 | **FAIL** |
| kraken | ETH | BUS | 120 | 0.6 | 0.02 | 0.259 | None | True | False | False | 0.0098 | 0.546 | **FAIL** |
| kraken | ETH | KT1 | 120 | -155.4 | -5.50 | 0.259 | None | False | False | False | 0.0000 | 0.123 | **FAIL** |

RohOnChain (a) bar (holdout net mean > 0, t > 3, n >= 100, placebo p < 0.05; Holm across 4 tests recorded in results.json):
| dataset | asset | side | tail | row | holdout n | net bps | net t | placebo p | bar |
|---|---|---|---|---|---|---|---|---|---|
| hyperliquid | BTC | long | q=5% | BUS | 101 | 9.1 | 0.37 | 0.134 | FAIL |
| hyperliquid | BTC | long | q=5% | KT1 | 101 | -146.9 | -6.01 | 0.134 | FAIL |
| hyperliquid | BTC | short | q=10% | BUS | 25 | -2.1 | -0.10 | 0.620 | FAIL |
| hyperliquid | BTC | short | q=10% | KT1 | 25 | -158.1 | -7.67 | 0.620 | FAIL |
| hyperliquid | ETH | long | q=1% | BUS | 33 | 20.2 | 0.35 | 0.219 | FAIL |
| hyperliquid | ETH | long | q=1% | KT1 | 33 | -135.8 | -2.33 | 0.219 | FAIL |
| hyperliquid | ETH | short | q=1% | BUS | 7 | -24.9 | -0.25 | 0.642 | FAIL |
| hyperliquid | ETH | short | q=1% | KT1 | 7 | -180.9 | -1.84 | 0.642 | FAIL |
| kraken | BTC | long | q=5% | BUS | 26 | -49.2 | -0.99 | 0.753 | FAIL |
| kraken | BTC | long | q=5% | KT1 | 26 | -205.2 | -4.12 | 0.753 | FAIL |
| kraken | BTC | short | q=5% | BUS | 37 | -14.1 | -0.37 | 0.708 | FAIL |
| kraken | BTC | short | q=5% | KT1 | 37 | -170.1 | -4.52 | 0.708 | FAIL |
| kraken | ETH | long | q=1% | BUS | 13 | -53.9 | -0.60 | 0.652 | FAIL |
| kraken | ETH | long | q=1% | KT1 | 13 | -209.9 | -2.35 | 0.652 | FAIL |
| kraken | ETH | short | q=5% | BUS | 34 | -9.7 | -0.21 | 0.646 | FAIL |
| kraken | ETH | short | q=5% | KT1 | 34 | -165.7 | -3.60 | 0.646 | FAIL |
