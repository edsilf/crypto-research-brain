CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT

**Label for every figure in this file:** CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT. **Label for every short-side figure in this file (funding-carry is a perp short plus a spot hedge; every variant here):** NOT EXECUTABLE BY the Owner. These numbers are not an official FC result. No gate verdicts count. `report/compare_to_official.py` will run once the official `results/FC/results-train.json` exists; it is not run now. Any difference voids this copy, and the official file governs.

# FUNDING-CARRY TRAIN-BLOCK CROSS-CHECK (fast-check copy) BACKTEST ONLY

**CROSS-CHECK, NOT OFFICIAL; descriptive only; differs from locked code d0a2d135 in the files listed in README.md (fc_pipeline.py changed twice; fc_wide.py also differs) (mtm_daily running-sum, member_days cache, mtm_daily_rows); proven bit-identical on synthetic cases in report/equiv2 and report/fc-runtime-fix; no gate verdicts count.** The 'status' column is the locked report layer's label printed for comparability only; it is not a verdict. The official FC result is the one in 2026-12-05-shorts-futures-set/results/FC/. Train block only (Block A, first 70%); the holdout was not run and this copy's driver refuses it.

Run finished 2026-12-06 16:54:37 MST; block epoch [1642377600, 1704128400]; cross-check CODE-HASHES 2a04d2d2 (locked: d0a2d135); data manifest b6c3b733; prereg fbc6676a; n_trials 371; B_CTRL 1000; seed base 26261205.

- NOT EXECUTABLE BY the Owner (perp short + spot carry unavailable on Binance.US). Research only.
- FUNDING PROXY: OKX USDT-perp funding, not a US venue's funding (OKX units); HL row sensitivity; Kraken Futures row descriptive (2025-12-03 on). Nothing OKX-funded counts toward any tradable use.
- RISK-RULE-NON-COMPLIANT SCREEN (no per-trade stop or 0.5% risk sizing; no R:R target; TOP25 may hold more than 5 pairs). Exchange liquidation and margin funding NOT MODELLED; forced exit at 80% of perp collateral is a proxy (margin_exit counts in the JSON).
- Coverage: Binance funding before 2020-01 NOT MEASURED; BitMEX NOT MEASURED; 13 of 236 TOP25 member coins NOT MEASURED (XMR, XPL, XRP, XTZ, YFII, YFI, ZBT, ZEC, ZEN, ZIL, ZRO, ZRX, 币安人生), never filled. SURVIVORSHIP: membership point-in-time from Binance Vision; venue listing survivorship remains. Coins missing from the spread CSV: cost LOWER BOUND.
- Block A entry counts were seen before the lock (counts only; FC-1/FC-2 design frozen 01:27 MST before the 13:08 counts). Binance data is DATA ONLY under the Owner's typed message of 00:58:22 MST; FC rows quote FC-1 dd402a97, FC-2 a0360da2, FC-3 cd9ed33a.
- Binance Vision Dataset Terms v1.0 s4.1 allow personal historical backtesting; s4.2 bars live proprietary trading, so any paper or live step using anything derived from this data needs a fresh terms check. Block B information-only.

## Block A (train) CROSS-CHECK, NOT OFFICIAL

| variant | n | win rate | total return | max DD | Sharpe (ann) | t (cluster) | t (trade) | Holm-adj p | DSR (n=371) | N_eff cluster | N_eff weeks | entry weeks | status |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FC-SIGN|BTC | 20 | 0.0% | -18.90% | -18.90% | -4.12 | -23.16 | -22.57 | 1.000 | 3.38e-291 | 8 | 20 | 20 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 8 < 100 |
| FC-SIGN|ETH | 19 | 0.0% | -17.66% | -17.66% | -4.05 | -16.64 | -16.33 | 0.065 | 3.77e-295 | 13 | 18 | 18 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 13 < 100 |
| FC-SIGN|SOL | 24 | 0.0% | -22.02% | -22.25% | -4.30 | -21.46 | -20.85 | 0.021 | 8.07e-242 | 14 | 23 | 23 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 14 < 100 |
| FC-SIGN|MAJORS3 | 63 | 0.0% | -19.51% | -19.59% | -6.89 | -31.04 | -34.46 | 0.021 | 0.000 | 6 | 47 | 47 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 6 < 100 |
| FC-BE30|BTC | 0 | not measured | 0.00% | 0.00% | not measured | not measured | not measured | 1.000 | not measured | 0 | 0 | 0 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 0 < 100 |
| FC-BE30|ETH | 0 | not measured | 0.00% | 0.00% | not measured | not measured | not measured | 1.000 | not measured | 0 | 0 | 0 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 0 < 100 |
| FC-BE30|SOL | 1 | 0.0% | -0.47% | -1.05% | -0.28 | not measured | not measured | 0.072 | 2.15e-79 | 1 | 1 | 1 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 1 < 100 |
| FC-BE30|MAJORS3 | 1 | 0.0% | -0.15% | -0.35% | -0.28 | not measured | not measured | 0.021 | 2.15e-79 | 1 | 1 | 1 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 1 < 100 |
| FC-BE15|BTC | 0 | not measured | 0.00% | 0.00% | not measured | not measured | not measured | 1.000 | not measured | 0 | 0 | 0 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 0 < 100 |
| FC-BE15|ETH | 0 | not measured | 0.00% | 0.00% | not measured | not measured | not measured | 1.000 | not measured | 0 | 0 | 0 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 0 < 100 |
| FC-BE15|SOL | 0 | not measured | 0.00% | 0.00% | not measured | not measured | not measured | 1.000 | not measured | 0 | 0 | 0 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 0 < 100 |
| FC-BE15|MAJORS3 | 0 | not measured | 0.00% | 0.00% | not measured | not measured | not measured | 1.000 | not measured | 0 | 0 | 0 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 0 < 100 |
| FC-SIGN|BTC-BN | 24 | 33.3% | 5.87% | -8.36% | 0.62 | 0.56 | 0.57 | 0.953 | 2.14e-88 | 8 | 22 | 22 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 8 < 100 |
| FC-SIGN|ETH-BN | 23 | 43.5% | 16.48% | -10.38% | 1.53 | 1.34 | 1.34 | 1.000 | 1.29e-62 | 6 | 22 | 22 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 6 < 100 |
| FC-SIGN|TOP25-BN | 797 | 26.7% | 7.64% | -10.32% | 1.57 | 1.30 | 2.48 | 0.021 | 1.81e-84 | 1 | 179 | 179 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 1 < 100 |
| FC-BE30|BTC-BN | 5 | 100.0% | 23.27% | -1.58% | 3.89 | 1.67 | 1.50 | 0.021 | 2.39e-19 | 4 | 5 | 5 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 4 < 100 |
| FC-BE30|ETH-BN | 7 | 100.0% | 31.37% | -1.70% | 3.73 | 2.65 | 2.45 | 0.021 | 6.59e-25 | 3 | 7 | 7 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 3 < 100 |
| FC-BE30|TOP25-BN | 237 | 67.9% | 21.57% | -0.68% | 5.30 | 6.27 | 9.14 | 0.021 | 2.13e-64 | 2 | 68 | 68 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 2 < 100 |
| FC-BE15|BTC-BN | 4 | 100.0% | 16.44% | -1.63% | 3.06 | 1.48 | 1.28 | 0.165 | 2.92e-22 | 3 | 4 | 4 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 3 < 100 |
| FC-BE15|ETH-BN | 6 | 83.3% | 25.39% | -1.96% | 3.08 | 1.77 | 1.61 | 0.569 | 4.28e-25 | 2 | 6 | 6 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 2 < 100 |
| FC-BE15|TOP25-BN | 190 | 70.5% | 19.38% | -0.69% | 5.07 | 5.58 | 8.86 | 0.021 | 3.19e-95 | 3 | 45 | 45 | INSUFFICIENT SAMPLE (no verdict): N_eff(cluster) = 3 < 100 |

All figures in the table above: CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT. All short-side figures (every row): NOT EXECUTABLE BY the Owner. TOP25-BN returns and Sharpe are to be read with N_eff (cluster) of 1, 2 or 3 in the same row.

Control p-values (random / shift / direction controls, from the locked code) and the equal-weight buy-and-hold baseline over the same block. A negative t means a negative mean trade return:

| variant | ctrl random | ctrl shift | ctrl direction | buy-and-hold total return | B&H max DD | B&H Sharpe |
|---|---:|---:|---:|---:|---:|---:|
| FC-SIGN|BTC | 0.607 | 0.333 | not measured | -3.44% | -66.73% | 0.24 |
| FC-SIGN|ETH | 0.005 | 0.000999 | not measured | -32.92% | -71.75% | 0.06 |
| FC-SIGN|SOL | 0.000999 | 0.000999 | not measured | -32.38% | -93.54% | 0.37 |
| FC-SIGN|MAJORS3 | 0.000999 | 0.000999 | not measured | -22.91% | -74.55% | 0.13 |
| FC-BE30|BTC | 1.000 | 1.000 | not measured | -3.44% | -66.73% | 0.24 |
| FC-BE30|ETH | 1.000 | 1.000 | not measured | -32.92% | -71.75% | 0.06 |
| FC-BE30|SOL | 0.006 | 0.003 | not measured | -32.38% | -93.54% | 0.37 |
| FC-BE30|MAJORS3 | 0.000999 | 0.000999 | not measured | -22.91% | -74.55% | 0.13 |
| FC-BE15|BTC | 1.000 | 1.000 | not measured | -3.44% | -66.73% | 0.24 |
| FC-BE15|ETH | 1.000 | 1.000 | not measured | -32.92% | -71.75% | 0.06 |
| FC-BE15|SOL | 1.000 | 1.000 | not measured | -32.38% | -93.54% | 0.37 |
| FC-BE15|MAJORS3 | 1.000 | 1.000 | not measured | -22.91% | -74.55% | 0.13 |
| FC-SIGN|BTC-BN | 0.106 | 0.107 | not measured | 477.52% | -76.63% | 1.00 |
| FC-SIGN|ETH-BN | 0.393 | 0.390 | not measured | 1617.35% | -79.30% | 1.26 |
| FC-SIGN|TOP25-BN | 0.000999 | 0.000999 | not measured | not measured | not measured | not measured |
| FC-BE30|BTC-BN | 0.000999 | 0.000999 | not measured | 477.52% | -76.63% | 1.00 |
| FC-BE30|ETH-BN | 0.000999 | 0.000999 | not measured | 1617.35% | -79.30% | 1.26 |
| FC-BE30|TOP25-BN | 0.000999 | 0.000999 | not measured | not measured | not measured | not measured |
| FC-BE15|BTC-BN | 0.015 | 0.003 | not measured | 477.52% | -76.63% | 1.00 |
| FC-BE15|ETH-BN | 0.057 | 0.042 | not measured | 1617.35% | -79.30% | 1.26 |
| FC-BE15|TOP25-BN | 0.000999 | 0.000999 | not measured | not measured | not measured | not measured |


All figures in the table above: CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT. All short-side figures (every row): NOT EXECUTABLE BY the Owner.

Family: Holm m = 21; DSR n_trials = 371 (log max at launch = 371); PBO = {"pbo": 0.45617715617715615, "n_splits": 12870, "K": 21, "S": 16, "median_logit": 0.1823215567939544}.

## Market conditions, Block A (train): Rising / Sideways / Falling (FC-3, descriptive) CROSS-CHECK, NOT OFFICIAL

CROSS-CHECK, NOT OFFICIAL

## Market conditions (FC, train; descriptive only, never a gate)

Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means; 'n < 30' cells are marked too few to judge. Label price sources used: binance-spot-1h 714 trades, coinbase-snapshot 707 trades.

| variant | regime | n | mean gross | mean net (Kraken) | mean Binance.US-like | win rate net | judge |
|---|---|---:|---:|---:|---:|---:|---|
| FC-SIGN|BTC | Rising | 3 | 0.119% | -1.075% | 0.019% | 0.000% | too few to judge |
| FC-SIGN|BTC | Sideways | 8 | 0.072% | -1.084% | -0.028% | 0.000% | too few to judge |
| FC-SIGN|BTC | Falling | 9 | 0.175% | -0.993% | 0.075% | 0.000% | too few to judge |
| FC-SIGN|BTC | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-SIGN|BTC | check | 20 | buckets sum to total: True | | | | |
| FC-SIGN|ETH | Rising | 4 | 0.106% | -1.047% | 0.006% | 0.000% | too few to judge |
| FC-SIGN|ETH | Sideways | 7 | 0.074% | -1.035% | -0.026% | 0.000% | too few to judge |
| FC-SIGN|ETH | Falling | 8 | 0.141% | -0.986% | 0.041% | 0.000% | too few to judge |
| FC-SIGN|ETH | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-SIGN|ETH | check | 19 | buckets sum to total: True | | | | |
| FC-SIGN|SOL | Rising | 6 | 0.359% | -0.936% | 0.259% | 0.000% | too few to judge |
| FC-SIGN|SOL | Sideways | 7 | 0.056% | -1.053% | -0.044% | 0.000% | too few to judge |
| FC-SIGN|SOL | Falling | 11 | 0.087% | -1.068% | -0.013% | 0.000% | too few to judge |
| FC-SIGN|SOL | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-SIGN|SOL | check | 24 | buckets sum to total: True | | | | |
| FC-SIGN|MAJORS3 | Rising | 13 | 0.226% | -1.002% | 0.126% | 0.000% | too few to judge |
| FC-SIGN|MAJORS3 | Sideways | 22 | 0.068% | -1.059% | -0.032% | 0.000% | too few to judge |
| FC-SIGN|MAJORS3 | Falling | 28 | 0.131% | -1.021% | 0.031% | 0.000% | too few to judge |
| FC-SIGN|MAJORS3 | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-SIGN|MAJORS3 | check | 63 | buckets sum to total: True | | | | |
| FC-BE30|BTC | Rising | 0 | - | - | - | - | too few to judge |
| FC-BE30|BTC | Sideways | 0 | - | - | - | - | too few to judge |
| FC-BE30|BTC | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE30|BTC | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE30|BTC | check | 0 | buckets sum to total: True | | | | |
| FC-BE30|ETH | Rising | 0 | - | - | - | - | too few to judge |
| FC-BE30|ETH | Sideways | 0 | - | - | - | - | too few to judge |
| FC-BE30|ETH | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE30|ETH | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE30|ETH | check | 0 | buckets sum to total: True | | | | |
| FC-BE30|SOL | Rising | 1 | 1.181% | -0.466% | 1.081% | 0.000% | too few to judge |
| FC-BE30|SOL | Sideways | 0 | - | - | - | - | too few to judge |
| FC-BE30|SOL | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE30|SOL | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE30|SOL | check | 1 | buckets sum to total: True | | | | |
| FC-BE30|MAJORS3 | Rising | 1 | 1.181% | -0.466% | 1.081% | 0.000% | too few to judge |
| FC-BE30|MAJORS3 | Sideways | 0 | - | - | - | - | too few to judge |
| FC-BE30|MAJORS3 | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE30|MAJORS3 | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE30|MAJORS3 | check | 1 | buckets sum to total: True | | | | |
| FC-BE15|BTC | Rising | 0 | - | - | - | - | too few to judge |
| FC-BE15|BTC | Sideways | 0 | - | - | - | - | too few to judge |
| FC-BE15|BTC | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE15|BTC | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE15|BTC | check | 0 | buckets sum to total: True | | | | |
| FC-BE15|ETH | Rising | 0 | - | - | - | - | too few to judge |
| FC-BE15|ETH | Sideways | 0 | - | - | - | - | too few to judge |
| FC-BE15|ETH | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE15|ETH | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE15|ETH | check | 0 | buckets sum to total: True | | | | |
| FC-BE15|SOL | Rising | 0 | - | - | - | - | too few to judge |
| FC-BE15|SOL | Sideways | 0 | - | - | - | - | too few to judge |
| FC-BE15|SOL | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE15|SOL | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE15|SOL | check | 0 | buckets sum to total: True | | | | |
| FC-BE15|MAJORS3 | Rising | 0 | - | - | - | - | too few to judge |
| FC-BE15|MAJORS3 | Sideways | 0 | - | - | - | - | too few to judge |
| FC-BE15|MAJORS3 | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE15|MAJORS3 | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE15|MAJORS3 | check | 0 | buckets sum to total: True | | | | |
| FC-SIGN|BTC-BN | Rising | 5 | 3.594% | 2.240% | 3.494% | 80.000% | too few to judge |
| FC-SIGN|BTC-BN | Sideways | 9 | 1.015% | -0.142% | 0.915% | 22.222% | too few to judge |
| FC-SIGN|BTC-BN | Falling | 10 | 0.839% | -0.364% | 0.739% | 20.000% | too few to judge |
| FC-SIGN|BTC-BN | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-SIGN|BTC-BN | check | 24 | buckets sum to total: True | | | | |
| FC-SIGN|ETH-BN | Rising | 10 | 2.691% | 1.475% | 2.591% | 50.000% | too few to judge |
| FC-SIGN|ETH-BN | Sideways | 4 | 1.805% | 0.441% | 1.705% | 50.000% | too few to judge |
| FC-SIGN|ETH-BN | Falling | 9 | 1.198% | -0.062% | 1.098% | 33.333% | too few to judge |
| FC-SIGN|ETH-BN | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-SIGN|ETH-BN | check | 23 | buckets sum to total: True | | | | |
| FC-SIGN|TOP25-BN | Rising | 331 | 2.030% | 0.826% | 1.930% | 35.650% | ok |
| FC-SIGN|TOP25-BN | Sideways | 125 | 1.055% | -0.156% | 0.955% | 18.400% | ok |
| FC-SIGN|TOP25-BN | Falling | 232 | 0.602% | -0.571% | 0.502% | 13.793% | ok |
| FC-SIGN|TOP25-BN | Unlabeled | 109 | 1.962% | 0.677% | 1.862% | 36.697% | ok |
| FC-SIGN|TOP25-BN | check | 797 | buckets sum to total: True | | | | |
| FC-BE30|BTC-BN | Rising | 4 | 6.207% | 4.940% | 6.107% | 100.000% | too few to judge |
| FC-BE30|BTC-BN | Sideways | 1 | 3.365% | 2.406% | 3.265% | 100.000% | too few to judge |
| FC-BE30|BTC-BN | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE30|BTC-BN | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE30|BTC-BN | check | 5 | buckets sum to total: True | | | | |
| FC-BE30|ETH-BN | Rising | 5 | 6.071% | 4.621% | 5.971% | 100.000% | too few to judge |
| FC-BE30|ETH-BN | Sideways | 2 | 3.931% | 2.623% | 3.831% | 100.000% | too few to judge |
| FC-BE30|ETH-BN | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE30|ETH-BN | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE30|ETH-BN | check | 7 | buckets sum to total: True | | | | |
| FC-BE30|TOP25-BN | Rising | 145 | 3.876% | 2.579% | 3.776% | 66.897% | ok |
| FC-BE30|TOP25-BN | Sideways | 24 | 3.645% | 2.358% | 3.545% | 79.167% | too few to judge |
| FC-BE30|TOP25-BN | Falling | 14 | 4.144% | 2.940% | 4.044% | 78.571% | too few to judge |
| FC-BE30|TOP25-BN | Unlabeled | 54 | 3.333% | 1.937% | 3.233% | 62.963% | ok |
| FC-BE30|TOP25-BN | check | 237 | buckets sum to total: True | | | | |
| FC-BE15|BTC-BN | Rising | 3 | 6.180% | 4.857% | 6.080% | 100.000% | too few to judge |
| FC-BE15|BTC-BN | Sideways | 1 | 2.417% | 1.484% | 2.317% | 100.000% | too few to judge |
| FC-BE15|BTC-BN | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE15|BTC-BN | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE15|BTC-BN | check | 4 | buckets sum to total: True | | | | |
| FC-BE15|ETH-BN | Rising | 5 | 5.612% | 4.061% | 5.512% | 80.000% | too few to judge |
| FC-BE15|ETH-BN | Sideways | 1 | 4.539% | 3.598% | 4.439% | 100.000% | too few to judge |
| FC-BE15|ETH-BN | Falling | 0 | - | - | - | - | too few to judge |
| FC-BE15|ETH-BN | Unlabeled | 0 | - | - | - | - | too few to judge |
| FC-BE15|ETH-BN | check | 6 | buckets sum to total: True | | | | |
| FC-BE15|TOP25-BN | Rising | 132 | 3.980% | 2.692% | 3.880% | 68.939% | ok |
| FC-BE15|TOP25-BN | Sideways | 8 | 5.543% | 4.278% | 5.443% | 75.000% | too few to judge |
| FC-BE15|TOP25-BN | Falling | 7 | 3.868% | 2.536% | 3.768% | 42.857% | too few to judge |
| FC-BE15|TOP25-BN | Unlabeled | 43 | 3.956% | 2.557% | 3.856% | 79.070% | ok |
| FC-BE15|TOP25-BN | check | 190 | buckets sum to total: True | | | | |

CROSS-CHECK, NOT OFFICIAL

## What if I had started ($1,000, train block only) CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT

Every figure in this what-if section: CROSS-CHECK, NOT OFFICIAL, TRAIN ONLY, INSUFFICIENT. Every short-side figure (every strategy column): NOT EXECUTABLE BY the Owner.

Requested starts are 00:00 America/Denver on 2016-12-06, 2021-12-06 and 2025-12-06. If the requested date is before this unit's train/data start, the earliest train date is used and stated. If the requested date is on or after the train-block end, the cell is not measured (this copy does not run holdout, so Dec 6 2025 cannot be valued). The strategy value is $1,000 grown by the already-written train daily equity from the first UTC-midnight decision day on or after the start, to the last train decision day, after PF fees. Buy-and-hold uses the locked `buy_hold` function on the same coins and spot PF costs, over the same dates.

### Requested start: 2016-12-06 00:00 America/Denver (2016-12-06 07:00 UTC)

| variant | start actually used | valued at (last train mark) | $1,000 in the strategy (after PF fees) | strategy total return | $1,000 buy-and-hold (after spot PF fees) | B&H total return | note |
|---|---|---|---:|---:|---:|---:|---|
| FC-SIGN|BTC | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $810.99 | -18.90% | $965.55 | -3.44% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-SIGN|ETH | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $823.44 | -17.66% | $670.79 | -32.92% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-SIGN|SOL | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $779.79 | -22.02% | $676.25 | -32.38% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-SIGN|MAJORS3 | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $804.89 | -19.51% | $770.86 | -22.91% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE30|BTC | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $965.55 | -3.44% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE30|ETH | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $670.79 | -32.92% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE30|SOL | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $995.34 | -0.47% | $676.25 | -32.38% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE30|MAJORS3 | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $998.46 | -0.15% | $770.86 | -22.91% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE15|BTC | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $965.55 | -3.44% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE15|ETH | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $670.79 | -32.92% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE15|SOL | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $676.25 | -32.38% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE15|MAJORS3 | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $770.86 | -22.91% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-SIGN|BTC-BN | 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,058.71 | 5.87% | $5,775.20 | 477.52% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) |
| FC-SIGN|ETH-BN | 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,164.75 | 16.48% | $17,173.52 | 1617.35% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) |
| FC-SIGN|TOP25-BN | 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,076.44 | 7.64% | not measured | not measured | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC); buy-and-hold had no coins with a bar in the first 7 days |
| FC-BE30|BTC-BN | 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,232.73 | 23.27% | $5,775.20 | 477.52% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) |
| FC-BE30|ETH-BN | 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,313.66 | 31.37% | $17,173.52 | 1617.35% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) |
| FC-BE30|TOP25-BN | 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,215.70 | 21.57% | not measured | not measured | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC); buy-and-hold had no coins with a bar in the first 7 days |
| FC-BE15|BTC-BN | 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,164.37 | 16.44% | $5,775.20 | 477.52% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) |
| FC-BE15|ETH-BN | 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,253.92 | 25.39% | $17,173.52 | 1617.35% | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) |
| FC-BE15|TOP25-BN | 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,193.81 | 19.38% | not measured | not measured | requested 2016-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2020-01-01 17:00 America/Denver (2020-01-02 00:00 UTC); buy-and-hold had no coins with a bar in the first 7 days |

### Requested start: 2021-12-06 00:00 America/Denver (2021-12-06 07:00 UTC)

| variant | start actually used | valued at (last train mark) | $1,000 in the strategy (after PF fees) | strategy total return | $1,000 buy-and-hold (after spot PF fees) | B&H total return | note |
|---|---|---|---:|---:|---:|---:|---|
| FC-SIGN|BTC | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $810.99 | -18.90% | $965.55 | -3.44% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-SIGN|ETH | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $823.44 | -17.66% | $670.79 | -32.92% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-SIGN|SOL | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $779.79 | -22.02% | $676.25 | -32.38% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-SIGN|MAJORS3 | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $804.89 | -19.51% | $770.86 | -22.91% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE30|BTC | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $965.55 | -3.44% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE30|ETH | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $670.79 | -32.92% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE30|SOL | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $995.34 | -0.47% | $676.25 | -32.38% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE30|MAJORS3 | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $998.46 | -0.15% | $770.86 | -22.91% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE15|BTC | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $965.55 | -3.44% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE15|ETH | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $670.79 | -32.92% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE15|SOL | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $676.25 | -32.38% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-BE15|MAJORS3 | 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $770.86 | -22.91% | requested 2021-12-06 00:00 America/Denver is before this unit's train/data start; used earliest train date 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) |
| FC-SIGN|BTC-BN | 2021-12-06 17:00 America/Denver (2021-12-07 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $922.46 | -7.75% | $824.43 | -17.56% | — |
| FC-SIGN|ETH-BN | 2021-12-06 17:00 America/Denver (2021-12-07 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $944.99 | -5.50% | $516.36 | -48.36% | — |
| FC-SIGN|TOP25-BN | 2021-12-06 17:00 America/Denver (2021-12-07 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $897.07 | -10.29% | $319.81 | -68.02% | — |
| FC-BE30|BTC-BN | 2021-12-06 17:00 America/Denver (2021-12-07 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.95 | 0.10% | $824.43 | -17.56% | — |
| FC-BE30|ETH-BN | 2021-12-06 17:00 America/Denver (2021-12-07 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,001.04 | 0.10% | $516.36 | -48.36% | — |
| FC-BE30|TOP25-BN | 2021-12-06 17:00 America/Denver (2021-12-07 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $996.93 | -0.31% | $319.81 | -68.02% | — |
| FC-BE15|BTC-BN | 2021-12-06 17:00 America/Denver (2021-12-07 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $824.43 | -17.56% | — |
| FC-BE15|ETH-BN | 2021-12-06 17:00 America/Denver (2021-12-07 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $1,000.00 | 0.00% | $516.36 | -48.36% | — |
| FC-BE15|TOP25-BN | 2021-12-06 17:00 America/Denver (2021-12-07 00:00 UTC) | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | $998.56 | -0.14% | $319.81 | -68.02% | — |

### Requested start: 2025-12-06 00:00 America/Denver (2025-12-06 07:00 UTC)

| variant | start actually used | valued at (last train mark) | $1,000 in the strategy (after PF fees) | strategy total return | $1,000 buy-and-hold (after spot PF fees) | B&H total return | note |
|---|---|---|---:|---:|---:|---:|---|
| FC-SIGN|BTC | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-SIGN|ETH | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-SIGN|SOL | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-SIGN|MAJORS3 | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE30|BTC | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE30|ETH | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE30|SOL | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE30|MAJORS3 | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE15|BTC | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE15|ETH | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE15|SOL | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE15|MAJORS3 | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-SIGN|BTC-BN | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-SIGN|ETH-BN | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-SIGN|TOP25-BN | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE30|BTC-BN | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE30|ETH-BN | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE30|TOP25-BN | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE15|BTC-BN | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE15|ETH-BN | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |
| FC-BE15|TOP25-BN | not measured | 2023-12-31 17:00 America/Denver (2024-01-01 00:00 UTC) | not measured | not measured | not measured | not measured | not measured: 2025-12-06 00:00 America/Denver is on or after the train-block end (2024-01-01 10:00 America/Denver (2024-01-01 17:00 UTC)); this copy does not run holdout |

