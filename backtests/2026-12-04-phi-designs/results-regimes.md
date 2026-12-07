# Market conditions split, descriptive only, not gated; no verdict change

Set: `2026-12-04-phi-designs`. Written 2026-12-05 12:58 PM MST. Report-layer only: this file reads saved per-trade outputs. No strategy was re-run and the holdout was not re-run. Verdicts in `results.md` are unchanged.

Rule: `findings/market-regimes/REGIME-RULE.md` (View 1: trailing 90-day mood of the coin itself). Rule file sha256 `eb9264e764b4a49bb4c2fd2a43208a7598625fb62dc74ebb1bd137b6a61d7225`.

- Price source: `raw/history10y/1d/<COIN>.parquet` (Coinbase daily closes; placeholder bars dropped).
- For coin C on UTC day D: R = close(D-1) / close(D-91) - 1 (closes up to the day before D).
- Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%.
- A trade gets the label of its own coin on its entry day (UTC date of the entry timestamp).
- Gross = return on the trade's own position size, before costs. Net = after the Kraken primary cost the backtest itself charged.
- Per-trade mean = average of those position-size returns. Regime total = those trades compounded on account equity (trade P&L / equity at entry), as if only those trades happened. Overlaps are ignored, so totals are a rough guide; means are the cleaner comparison.
- Win rate gross = share of trades with gross return > 0. Win rate net = share with net return > 0 (after Kraken costs).
- Cells with fewer than 30 trades are marked "too few to judge". Numbers in those cells are still the measured values, not estimates.
- Percentages in the tables are shown to 4 decimal places; full-precision values are in the stats CSV. Counts are exact integers.

Measured trades in the per-trade CSV: 4659.

## Main table (top-line variants)

### Train (Block A)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| PHI-TIME-4h | Rising | 386 | 156/386 (0.404145) | 139/386 (0.360104) | -0.2518% | -1.8883% | -9.4204% | -46.7519% |  |
| PHI-TIME-4h | Sideways | 306 | 145/306 (0.473856) | 125/306 (0.408497) | 0.7475% | -0.9035% | 15.5791% | -37.8417% |  |
| PHI-TIME-4h | Falling | 479 | 193/479 (0.402923) | 165/479 (0.344468) | -0.0311% | -1.6751% | -9.3648% | -60.3028% |  |
| PHI-TIME-1d | Rising | 76 | 30/76 (0.394737) | 28/76 (0.368421) | -1.6852% | -3.3106% | -2.3630% | -5.6803% |  |
| PHI-TIME-1d | Sideways | 41 | 14/41 (0.341463) | 14/41 (0.341463) | -1.9377% | -3.5574% | -2.0720% | -4.7290% |  |
| PHI-TIME-1d | Falling | 90 | 31/90 (0.344444) | 29/90 (0.322222) | -2.4797% | -4.1068% | -6.3185% | -10.8125% |  |
| PHI-SWING-4h-ST | Rising | 14 | 5/14 (0.357143) | 4/14 (0.285714) | -1.4288% | -3.0594% | -1.3707% | -3.9186% | too few to judge |
| PHI-SWING-4h-ST | Sideways | 8 | 1/8 (0.125000) | 1/8 (0.125000) | -2.2210% | -3.8583% | -2.2515% | -4.6375% | too few to judge |
| PHI-SWING-4h-ST | Falling | 14 | 4/14 (0.285714) | 4/14 (0.285714) | -0.8487% | -2.4881% | -2.0034% | -4.6972% | too few to judge |
| PHI-SWING-4h-S | Rising | 92 | 40/92 (0.434783) | 36/92 (0.391304) | -0.7872% | -2.4231% | -0.8586% | -15.7261% |  |
| PHI-SWING-4h-S | Sideways | 72 | 24/72 (0.333333) | 20/72 (0.277778) | -1.0843% | -2.7169% | -7.9465% | -23.6219% |  |
| PHI-SWING-4h-S | Falling | 73 | 33/73 (0.452055) | 33/73 (0.452055) | 0.7879% | -0.8554% | 5.8276% | -8.2142% |  |
| PHI-SWING-4h-T | Rising | 158 | 59/158 (0.373418) | 55/158 (0.348101) | -1.1484% | -2.7758% | -8.0804% | -28.1643% |  |
| PHI-SWING-4h-T | Sideways | 131 | 49/131 (0.374046) | 46/131 (0.351145) | -0.4018% | -2.0419% | -3.3775% | -26.9203% |  |
| PHI-SWING-4h-T | Falling | 198 | 87/198 (0.439394) | 83/198 (0.419192) | 0.1362% | -1.5079% | 8.7768% | -23.9855% |  |
| PHI-CONF-4h | Rising | 30 | 13/30 (0.433333) | 12/30 (0.400000) | 0.3876% | -1.2684% | 1.2699% | -3.0807% |  |
| PHI-CONF-4h | Sideways | 15 | 4/15 (0.266667) | 4/15 (0.266667) | -1.3730% | -3.0108% | -1.7403% | -4.2844% | too few to judge |
| PHI-CONF-4h | Falling | 21 | 10/21 (0.476190) | 8/21 (0.380952) | 0.9337% | -0.7148% | 0.6128% | -3.2792% | too few to judge |
| PHI-NEST-4h | Rising | 27 | 17/27 (0.629630) | 16/27 (0.592593) | 4.2822% | 2.6054% | 6.0548% | 1.5928% | too few to judge |
| PHI-NEST-4h | Sideways | 20 | 9/20 (0.450000) | 9/20 (0.450000) | 1.2392% | -0.4134% | 1.5860% | -3.2071% | too few to judge |
| PHI-NEST-4h | Falling | 20 | 8/20 (0.400000) | 5/20 (0.250000) | -0.6676% | -2.3086% | -1.2412% | -5.7274% | too few to judge |

### Holdout (Block B, information-only)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| PHI-TIME-4h | Rising | 320 | 139/320 (0.434375) | 119/320 (0.371875) | 0.2492% | -1.4055% | 6.1498% | -33.2801% |  |
| PHI-TIME-4h | Sideways | 297 | 119/297 (0.400673) | 105/297 (0.353535) | 0.0387% | -1.6072% | -0.1434% | -43.8926% |  |
| PHI-TIME-4h | Falling | 519 | 208/519 (0.400771) | 182/519 (0.350674) | 0.1602% | -1.4947% | -0.0673% | -60.7952% |  |
| PHI-TIME-1d | Rising | 69 | 22/69 (0.318841) | 22/69 (0.318841) | -3.4942% | -5.1207% | -4.5508% | -8.0615% |  |
| PHI-TIME-1d | Sideways | 54 | 14/54 (0.259259) | 13/54 (0.240741) | -4.7615% | -6.3701% | -9.6229% | -12.9731% |  |
| PHI-TIME-1d | Falling | 90 | 36/90 (0.400000) | 35/90 (0.388889) | -0.5254% | -2.1758% | -1.0455% | -6.0585% |  |
| PHI-SWING-4h-ST | Rising | 8 | 5/8 (0.625000) | 5/8 (0.625000) | 3.7827% | 2.1197% | 2.2573% | 0.9629% | too few to judge |
| PHI-SWING-4h-ST | Sideways | 11 | 3/11 (0.272727) | 3/11 (0.272727) | -1.2175% | -2.8489% | -2.2568% | -4.3397% | too few to judge |
| PHI-SWING-4h-ST | Falling | 13 | 5/13 (0.384615) | 5/13 (0.384615) | 0.2828% | -1.3771% | 0.7791% | -1.7265% | too few to judge |
| PHI-SWING-4h-S | Rising | 68 | 26/68 (0.382353) | 24/68 (0.352941) | -0.2587% | -1.8969% | -3.0454% | -13.3227% |  |
| PHI-SWING-4h-S | Sideways | 64 | 20/64 (0.312500) | 17/64 (0.265625) | -0.6008% | -2.2459% | -7.5767% | -18.3303% |  |
| PHI-SWING-4h-S | Falling | 117 | 39/117 (0.333333) | 36/117 (0.307692) | -0.9781% | -2.6178% | -10.2814% | -27.4919% |  |
| PHI-SWING-4h-T | Rising | 139 | 66/139 (0.474820) | 59/139 (0.424460) | 0.8266% | -0.8368% | 11.5704% | -10.7715% |  |
| PHI-SWING-4h-T | Sideways | 124 | 47/124 (0.379032) | 45/124 (0.362903) | -0.2741% | -1.9162% | -3.8641% | -25.9584% |  |
| PHI-SWING-4h-T | Falling | 235 | 103/235 (0.438298) | 94/235 (0.400000) | 0.2817% | -1.3771% | 7.1576% | -30.8326% |  |
| PHI-CONF-4h | Rising | 19 | 9/19 (0.473684) | 8/19 (0.421053) | -1.1794% | -2.8129% | -0.5570% | -3.1869% | too few to judge |
| PHI-CONF-4h | Sideways | 14 | 8/14 (0.571429) | 7/14 (0.500000) | 0.7007% | -0.9591% | 2.1077% | -0.5740% | too few to judge |
| PHI-CONF-4h | Falling | 33 | 19/33 (0.575758) | 17/33 (0.515152) | 0.6466% | -1.0036% | 4.2285% | -1.8301% |  |
| PHI-NEST-4h | Rising | 29 | 10/29 (0.344828) | 7/29 (0.241379) | -1.4040% | -3.0492% | -3.7961% | -7.8969% | too few to judge |
| PHI-NEST-4h | Sideways | 13 | 5/13 (0.384615) | 3/13 (0.230769) | -0.1974% | -1.8552% | -1.6966% | -4.5824% | too few to judge |
| PHI-NEST-4h | Falling | 16 | 5/16 (0.312500) | 5/16 (0.312500) | -1.3687% | -3.0156% | -1.3922% | -4.3591% | too few to judge |

## Unlabeled trades

Unlabeled trades (first 91 days of a coin's history, or a coin/day with no daily close) are left out of the regime tables and counted here only.

| variant | block | n | mean gross | mean net |
|---|---|---:|---:|---:|
| PHI-CONF-4h | train | 5 | -6.3386% | -7.9209% |
| PHI-SWING-4h-S | train | 13 | 2.3341% | 0.6943% |
| PHI-SWING-4h-S | holdout | 5 | 5.0270% | 3.2487% |
| PHI-SWING-4h-ST | holdout | 1 | -7.4685% | -9.0677% |
| PHI-SWING-4h-T | train | 24 | 1.2907% | -0.3557% |
| PHI-SWING-4h-T | holdout | 5 | -3.8652% | -5.5234% |
| PHI-TIME-1d | train | 4 | 11.2940% | 9.5676% |
| PHI-TIME-1d | holdout | 1 | -29.7155% | -31.2618% |
| PHI-TIME-4h | train | 68 | 2.6207% | 0.9546% |
| PHI-TIME-4h | holdout | 10 | -3.6613% | -5.3367% |

## Chart

`findings/market-regimes/charts/2026-12-04-phi-designs-regimes.png`

## Files

- Per-trade CSV: `backtests/2026-12-04-phi-designs/report/trades-2026-12-04-phi-designs.csv`
- Full-precision stats: `backtests/2026-12-04-phi-designs/report/regime-stats-2026-12-04-phi-designs.csv`
- Script: `findings/market-regimes/code/report_set_regimes.py` (report layer, outside the code locks; reads saved outputs only)
