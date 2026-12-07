# Market conditions split, descriptive only, not gated; no verdict change

Set: `2026-12-04-pulse-set`. Written 2026-12-05 12:58 PM MST. Report-layer only: this file reads saved per-trade outputs. No strategy was re-run and the holdout was not re-run. Verdicts in `results.md` are unchanged.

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

Measured trades in the per-trade CSV: 2854.

## Not measured

- PULSE-TAKER (TK-4h, TK-1d) is not measured: no taker trade files were written in this run (no data/taker/MANIFEST.tsv; TK was already marked NOT MEASURED in results.md).

## Main table (top-line variants)

### Train (Block A)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| VS-4h | Rising | 146 | 67/146 (0.458904) | 62/146 (0.424658) | 0.7926% | -0.8451% | 2.9234% | -13.2854% |  |
| VS-4h | Sideways | 155 | 75/155 (0.483871) | 68/155 (0.438710) | 0.8772% | -0.7665% | 18.0856% | -10.0836% |  |
| VS-4h | Falling | 202 | 81/202 (0.400990) | 74/202 (0.366337) | -0.9802% | -2.6024% | -8.4273% | -34.4897% |  |
| VS-1d | Rising | 16 | 9/16 (0.562500) | 9/16 (0.562500) | 6.8310% | 5.1497% | 2.2082% | 1.3794% | too few to judge |
| VS-1d | Sideways | 23 | 16/23 (0.695652) | 16/23 (0.695652) | 8.5914% | 6.8972% | 9.2005% | 7.3305% | too few to judge |
| VS-1d | Falling | 19 | 9/19 (0.473684) | 9/19 (0.473684) | -0.5237% | -2.1637% | 0.7812% | -0.0727% | too few to judge |
| QL-4h | Rising | 36 | 20/36 (0.555556) | 20/36 (0.555556) | 2.0168% | 0.3678% | 6.1886% | 0.3787% |  |
| QL-4h | Sideways | 29 | 14/29 (0.482759) | 14/29 (0.482759) | 0.7935% | -0.8470% | 2.5282% | -3.1820% | too few to judge |
| QL-4h | Falling | 30 | 12/30 (0.400000) | 12/30 (0.400000) | -0.6249% | -2.2517% | -0.0561% | -5.9363% |  |
| QL-1d | Rising | 5 | 1/5 (0.200000) | 1/5 (0.200000) | -11.1496% | -12.7056% | -1.2499% | -1.5293% | too few to judge |
| QL-1d | Sideways | 5 | 2/5 (0.400000) | 2/5 (0.400000) | 1.0657% | -0.5629% | -0.0094% | -0.3616% | too few to judge |
| QL-1d | Falling | 1 | 1/1 (1.000000) | 1/1 (1.000000) | 21.9922% | 20.1298% | 0.7500% | 0.6865% | too few to judge |
| DV-4h | Rising | 106 | 41/106 (0.386792) | 39/106 (0.367925) | 0.2293% | -1.4055% | -1.9351% | -16.0308% |  |
| DV-4h | Sideways | 125 | 56/125 (0.448000) | 50/125 (0.400000) | 0.8974% | -0.7543% | 3.3301% | -19.5983% |  |
| DV-4h | Falling | 210 | 93/210 (0.442857) | 86/210 (0.409524) | 0.4170% | -1.2254% | 5.4214% | -26.2908% |  |
| DV-1d | Rising | 23 | 9/23 (0.391304) | 8/23 (0.347826) | -2.6029% | -4.2139% | -2.0187% | -3.1571% | too few to judge |
| DV-1d | Sideways | 36 | 11/36 (0.305556) | 10/36 (0.277778) | -2.7398% | -4.3688% | -5.5007% | -7.6464% |  |
| DV-1d | Falling | 82 | 38/82 (0.463415) | 33/82 (0.402439) | 1.0818% | -0.5746% | 0.6375% | -3.9611% |  |

### Holdout (Block B, information-only)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| VS-4h | Rising | 131 | 57/131 (0.435115) | 53/131 (0.404580) | 0.0637% | -1.5778% | 2.6349% | -14.8014% |  |
| VS-4h | Sideways | 129 | 51/129 (0.395349) | 45/129 (0.348837) | -0.6648% | -2.3017% | -4.3783% | -23.4226% |  |
| VS-4h | Falling | 246 | 117/246 (0.475610) | 111/246 (0.451220) | 0.8378% | -0.8240% | 21.2040% | -18.8932% |  |
| VS-1d | Rising | 31 | 15/31 (0.483871) | 15/31 (0.483871) | 5.2954% | 3.6111% | 5.1708% | 3.4770% |  |
| VS-1d | Sideways | 15 | 4/15 (0.266667) | 4/15 (0.266667) | -3.9378% | -5.5795% | -1.4183% | -2.3844% | too few to judge |
| VS-1d | Falling | 26 | 14/26 (0.538462) | 14/26 (0.538462) | 2.0699% | 0.3863% | 1.5723% | 0.0841% | too few to judge |
| QL-4h | Rising | 21 | 9/21 (0.428571) | 7/21 (0.333333) | -0.8030% | -2.4515% | -1.3439% | -5.0160% | too few to judge |
| QL-4h | Sideways | 26 | 7/26 (0.269231) | 7/26 (0.269231) | -0.9732% | -2.6255% | -3.7555% | -8.8133% | too few to judge |
| QL-4h | Falling | 41 | 13/41 (0.317073) | 13/41 (0.317073) | -1.3190% | -2.9646% | -3.5138% | -11.5734% |  |
| QL-1d | Rising | 2 | 1/2 (0.500000) | 1/2 (0.500000) | -0.8596% | -2.5059% | 0.2463% | 0.0847% | too few to judge |
| QL-1d | Sideways | 1 | 1/1 (1.000000) | 1/1 (1.000000) | 15.3746% | 13.5581% | 0.7500% | 0.6614% | too few to judge |
| QL-1d | Falling | 6 | 4/6 (0.666667) | 4/6 (0.666667) | 7.8212% | 6.1042% | 2.0062% | 1.5716% | too few to judge |
| DV-4h | Rising | 170 | 60/170 (0.352941) | 48/170 (0.282353) | -0.8566% | -2.5081% | -12.8871% | -31.9354% |  |
| DV-4h | Sideways | 179 | 56/179 (0.312849) | 53/179 (0.296089) | -0.8463% | -2.4834% | -13.7075% | -39.7531% |  |
| DV-4h | Falling | 297 | 102/297 (0.343434) | 94/297 (0.316498) | -0.6342% | -2.2829% | -17.3233% | -52.2586% |  |
| DV-1d | Rising | 30 | 14/30 (0.466667) | 14/30 (0.466667) | 1.0256% | -0.6321% | 0.7663% | -0.7431% |  |
| DV-1d | Sideways | 32 | 9/32 (0.281250) | 8/32 (0.250000) | -5.2042% | -6.8167% | -6.5042% | -8.4524% |  |
| DV-1d | Falling | 81 | 29/81 (0.358025) | 27/81 (0.333333) | -1.0135% | -2.6616% | -2.4045% | -6.9675% |  |

## Unlabeled trades

Unlabeled trades (first 91 days of a coin's history, or a coin/day with no daily close) are left out of the regime tables and counted here only.

| variant | block | n | mean gross | mean net |
|---|---|---:|---:|---:|
| DV-1d | train | 9 | -3.8699% | -5.4644% |
| DV-1d | holdout | 2 | -20.3427% | -21.8712% |
| DV-4h | train | 43 | -0.2940% | -1.9282% |
| DV-4h | holdout | 14 | -0.6808% | -2.3998% |
| QL-4h | train | 7 | -0.6972% | -2.3033% |
| QL-4h | holdout | 2 | -0.3920% | -2.1231% |
| VS-1d | train | 9 | 25.3005% | 23.4641% |
| VS-1d | holdout | 2 | 3.9670% | 2.3069% |
| VS-4h | train | 42 | 1.3625% | -0.2656% |
| VS-4h | holdout | 11 | -3.0619% | -4.7604% |

## Chart

`findings/market-regimes/charts/2026-12-04-pulse-set-regimes.png`

## Files

- Per-trade CSV: `backtests/2026-12-04-pulse-set/report/trades-2026-12-04-pulse-set.csv`
- Full-precision stats: `backtests/2026-12-04-pulse-set/report/regime-stats-2026-12-04-pulse-set.csv`
- Script: `findings/market-regimes/code/report_set_regimes.py` (report layer, outside the code locks; reads saved outputs only)
