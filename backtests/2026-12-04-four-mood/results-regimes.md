# Market conditions split, descriptive only, not gated; no verdict change

Set: `2026-12-04-four-mood`. Written 2026-12-05 12:58 PM MST. Report-layer only: this file reads saved per-trade outputs. No strategy was re-run and the holdout was not re-run. Verdicts in `results.md` are unchanged.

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

Measured trades in the per-trade CSV: 8167.

## Not measured

- RF-HOLD (all universes, train and holdout) is not measured: the saved `trades_KRK_PF` rows have no coin, no entry/exit prices and no exit time, so a coin-level regime label and a gross return on position size cannot be formed. Logged row counts (all with 0 usable fields): RF-HOLD|BASKET train 968 / holdout 412; RF-HOLD|BTC 822 / 356; RF-HOLD|ETH 817 / 370; RF-HOLD|SOL 251 / 343.
- Four-mood 'source as written, not team limits' is not measured: the JSON report.source_as_written object has summary rows only, not a per-trade list with entry/exit time, coin, and gross and net return.

## Main table (top-line variants)

### Train (Block A)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| FM-FULL|BASKET | Rising | 231 | 78/231 (0.337662) | 57/231 (0.246753) | 0.0893% | -1.5528% | 17.7248% | -56.6045% |  |
| FM-FULL|BASKET | Sideways | 118 | 34/118 (0.288136) | 18/118 (0.152542) | 0.0494% | -1.5922% | 0.5475% | -43.5341% |  |
| FM-FULL|BASKET | Falling | 147 | 45/147 (0.306122) | 29/147 (0.197279) | -0.0575% | -1.6960% | 1.8193% | -49.4543% |  |
| FM-CALM|BASKET | Rising | 134 | 56/134 (0.417910) | 40/134 (0.298507) | 0.7280% | -0.9201% | 32.6738% | -26.5548% |  |
| FM-CALM|BASKET | Sideways | 64 | 28/64 (0.437500) | 16/64 (0.250000) | 0.8567% | -0.7925% | 17.3249% | -13.8759% |  |
| FM-CALM|BASKET | Falling | 48 | 20/48 (0.416667) | 11/48 (0.229167) | 0.3233% | -1.3150% | 4.4044% | -14.0466% |  |
| FM-RANGE|BASKET | Rising | 93 | 24/93 (0.258065) | 16/93 (0.172043) | -0.2976% | -1.9343% | -6.4265% | -42.0565% |  |
| FM-RANGE|BASKET | Sideways | 80 | 18/80 (0.225000) | 12/80 (0.150000) | -0.1439% | -1.7815% | -4.0983% | -37.4899% |  |
| FM-RANGE|BASKET | Falling | 89 | 21/89 (0.235955) | 15/89 (0.168539) | -0.1443% | -1.7854% | -3.5954% | -39.5748% |  |
| FM-NERV|BASKET | Rising | 41 | 14/41 (0.341463) | 13/41 (0.317073) | -0.2601% | -1.9000% | -0.1508% | -7.4840% |  |
| FM-NERV|BASKET | Sideways | 17 | 9/17 (0.529412) | 8/17 (0.470588) | 1.9303% | 0.2720% | 5.0954% | 0.8116% | too few to judge |
| FM-NERV|BASKET | Falling | 6 | 3/6 (0.500000) | 2/6 (0.333333) | -2.1662% | -3.7817% | -0.5368% | -1.4673% | too few to judge |
| S1+RF|BASKET | Rising | 546 | 263/546 (0.481685) | 235/546 (0.430403) | 0.3363% | -1.3070% | 70.9973% | -82.4768% |  |
| S1+RF|BASKET | Sideways | 264 | 125/264 (0.473485) | 87/264 (0.329545) | 0.2255% | -1.4196% | 25.8758% | -72.8165% |  |
| S1+RF|BASKET | Falling | 298 | 147/298 (0.493289) | 133/298 (0.446309) | 0.4815% | -1.1586% | 31.5929% | -66.1031% |  |
| S2+RF|U27 | Rising | 27 | 13/27 (0.481481) | 11/27 (0.407407) | -0.6333% | -2.2746% | -0.4480% | -2.1729% | too few to judge |
| S2+RF|U27 | Sideways | 44 | 17/44 (0.386364) | 12/44 (0.272727) | -1.4056% | -3.0405% | -4.3445% | -7.5009% |  |
| S2+RF|U27 | Falling | 37 | 19/37 (0.513514) | 18/37 (0.486486) | 6.0995% | 4.4082% | 6.6417% | 4.0585% |  |

### Holdout (Block B, information-only)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| FM-FULL|BASKET | Rising | 104 | 36/104 (0.346154) | 20/104 (0.192308) | -0.0888% | -1.7249% | -0.1121% | -40.3486% |  |
| FM-FULL|BASKET | Sideways | 65 | 16/65 (0.246154) | 9/65 (0.138462) | -0.0858% | -1.7259% | -3.6192% | -30.1697% |  |
| FM-FULL|BASKET | Falling | 77 | 18/77 (0.233766) | 10/77 (0.129870) | -0.3367% | -1.9677% | -6.5193% | -37.5762% |  |
| FM-CALM|BASKET | Rising | 49 | 21/49 (0.428571) | 8/49 (0.163265) | -0.0370% | -1.6741% | -0.0615% | -21.3229% |  |
| FM-CALM|BASKET | Sideways | 29 | 5/29 (0.172414) | 2/29 (0.068966) | -0.7390% | -2.3774% | -5.7530% | -18.7073% | too few to judge |
| FM-CALM|BASKET | Falling | 19 | 5/19 (0.263158) | 1/19 (0.052632) | -0.4423% | -2.0756% | -2.4637% | -11.3709% | too few to judge |
| FM-RANGE|BASKET | Rising | 63 | 13/63 (0.206349) | 8/63 (0.126984) | -0.3605% | -1.9946% | -7.0562% | -33.8737% |  |
| FM-RANGE|BASKET | Sideways | 41 | 10/41 (0.243902) | 4/41 (0.097561) | -0.1694% | -1.8083% | -2.7768% | -22.1296% |  |
| FM-RANGE|BASKET | Falling | 53 | 11/53 (0.207547) | 7/53 (0.132075) | -0.3414% | -1.9713% | -5.6072% | -29.1471% |  |
| FM-NERV|BASKET | Rising | 15 | 4/15 (0.266667) | 2/15 (0.133333) | -1.6107% | -3.2409% | -2.6865% | -5.8238% | too few to judge |
| FM-NERV|BASKET | Sideways | 8 | 3/8 (0.375000) | 3/8 (0.375000) | 1.2330% | -0.4199% | 1.2435% | -0.8551% | too few to judge |
| FM-NERV|BASKET | Falling | 4 | 0/4 (0.000000) | 0/4 (0.000000) | -2.3038% | -3.9119% | -1.4194% | -2.4243% | too few to judge |
| S1+RF|BASKET | Rising | 334 | 141/334 (0.422156) | 117/334 (0.350299) | 0.0630% | -1.5735% | 7.9059% | -79.4614% |  |
| S1+RF|BASKET | Sideways | 221 | 97/221 (0.438914) | 60/221 (0.271493) | 0.1185% | -1.5255% | 7.2428% | -71.2317% |  |
| S1+RF|BASKET | Falling | 213 | 86/213 (0.403756) | 67/213 (0.314554) | 0.0291% | -1.6047% | -1.7002% | -68.0997% |  |
| S2+RF|U27 | Rising | 57 | 23/57 (0.403509) | 20/57 (0.350877) | -0.0504% | -1.6989% | 0.4069% | -3.2755% |  |
| S2+RF|U27 | Sideways | 38 | 19/38 (0.500000) | 16/38 (0.421053) | 1.7157% | 0.0547% | 4.2312% | 0.8813% |  |
| S2+RF|U27 | Falling | 52 | 18/52 (0.346154) | 17/52 (0.326923) | -0.9011% | -2.5347% | -0.3794% | -4.1061% |  |

## Other variants in this set (same method, not top-line)

### Train (Block A)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| FM-CALM|BTC | Rising | 77 | 35/77 (0.454545) | 22/77 (0.285714) | 0.8051% | -0.8584% | 24.5970% | -20.7125% |  |
| FM-CALM|BTC | Sideways | 35 | 12/35 (0.342857) | 6/35 (0.171429) | -0.0570% | -1.7134% | 1.7626% | -21.7019% |  |
| FM-CALM|BTC | Falling | 15 | 6/15 (0.400000) | 3/15 (0.200000) | 0.2873% | -1.3719% | 1.9583% | -6.0227% | too few to judge |
| FM-CALM|ETH | Rising | 59 | 22/59 (0.372881) | 16/59 (0.271186) | 0.5812% | -1.0493% | 10.6984% | -13.5241% |  |
| FM-CALM|ETH | Sideways | 24 | 11/24 (0.458333) | 7/24 (0.291667) | 1.2876% | -0.3487% | 9.4137% | -1.7473% | too few to judge |
| FM-CALM|ETH | Falling | 27 | 14/27 (0.518519) | 7/27 (0.259259) | 0.7683% | -0.8638% | 4.9640% | -5.9782% | too few to judge |
| FM-CALM|SOL | Rising | 10 | 2/10 (0.200000) | 2/10 (0.200000) | -1.0577% | -2.6790% | -1.5260% | -4.8297% | too few to judge |
| FM-CALM|SOL | Sideways | 8 | 4/8 (0.500000) | 3/8 (0.375000) | 1.0326% | -0.6056% | 2.5138% | -1.0730% | too few to judge |
| FM-CALM|SOL | Falling | 9 | 3/9 (0.333333) | 3/9 (0.333333) | 0.2980% | -1.3343% | 0.3446% | -2.2030% | too few to judge |
| FM-FULL|BTC | Rising | 130 | 50/130 (0.384615) | 36/130 (0.276923) | 0.3270% | -1.3326% | 25.1478% | -46.5655% |  |
| FM-FULL|BTC | Sideways | 72 | 18/72 (0.250000) | 8/72 (0.111111) | -0.1468% | -1.8025% | 0.1627% | -48.9499% |  |
| FM-FULL|BTC | Falling | 46 | 12/46 (0.260870) | 6/46 (0.130435) | 0.0699% | -1.5875% | -0.8621% | -35.6512% |  |
| FM-FULL|ETH | Rising | 120 | 41/120 (0.341667) | 31/120 (0.258333) | 0.2679% | -1.3600% | 8.8188% | -44.6347% |  |
| FM-FULL|ETH | Sideways | 68 | 24/68 (0.352941) | 15/68 (0.220588) | 0.4209% | -1.2083% | 5.9133% | -35.4398% |  |
| FM-FULL|ETH | Falling | 58 | 23/58 (0.396552) | 16/58 (0.275862) | 0.4274% | -1.2018% | 7.0702% | -26.7076% |  |
| FM-FULL|SOL | Rising | 28 | 4/28 (0.142857) | 4/28 (0.142857) | -0.9177% | -2.5401% | -6.4573% | -17.6019% | too few to judge |
| FM-FULL|SOL | Sideways | 32 | 9/32 (0.281250) | 7/32 (0.218750) | -0.0462% | -1.6756% | -2.4615% | -20.3536% |  |
| FM-FULL|SOL | Falling | 18 | 1/18 (0.055556) | 1/18 (0.055556) | -2.3930% | -4.0033% | -5.8822% | -13.3507% | too few to judge |
| FM-NERV|BTC | Rising | 21 | 7/21 (0.333333) | 7/21 (0.333333) | -0.5672% | -2.2193% | 0.7901% | -3.7916% | too few to judge |
| FM-NERV|BTC | Sideways | 9 | 4/9 (0.444444) | 4/9 (0.444444) | 2.1577% | 0.4830% | 3.6621% | -0.0034% | too few to judge |
| FM-NERV|BTC | Falling | 1 | 1/1 (1.000000) | 1/1 (1.000000) | 4.7355% | 3.0394% | 0.6556% | 0.4208% | too few to judge |
| FM-NERV|ETH | Rising | 17 | 6/17 (0.352941) | 5/17 (0.294118) | -0.1923% | -1.8166% | -0.6793% | -3.4628% | too few to judge |
| FM-NERV|ETH | Sideways | 7 | 4/7 (0.571429) | 3/7 (0.428571) | 1.0717% | -0.5629% | 1.7869% | 0.1142% | too few to judge |
| FM-NERV|ETH | Falling | 2 | 1/2 (0.500000) | 0/2 (0.000000) | -1.2098% | -2.8258% | -0.4656% | -0.8914% | too few to judge |
| FM-NERV|SOL | Rising | 3 | 1/3 (0.333333) | 1/3 (0.333333) | 1.5052% | -0.1369% | 0.1728% | -0.1643% | too few to judge |
| FM-NERV|SOL | Sideways | 1 | 1/1 (1.000000) | 1/1 (1.000000) | 5.8946% | 4.2167% | 0.6736% | 0.4818% | too few to judge |
| FM-NERV|SOL | Falling | 3 | 1/3 (0.333333) | 1/3 (0.333333) | -5.1044% | -6.6927% | -0.7554% | -1.0454% | too few to judge |
| FM-RANGE|BTC | Rising | 34 | 9/34 (0.264706) | 7/34 (0.205882) | -0.1533% | -1.8089% | -2.1702% | -28.3996% |  |
| FM-RANGE|BTC | Sideways | 31 | 6/31 (0.193548) | 2/31 (0.064516) | -0.2094% | -1.8645% | -4.8478% | -35.1135% |  |
| FM-RANGE|BTC | Falling | 53 | 13/53 (0.245283) | 8/53 (0.150943) | -0.1534% | -1.8090% | -4.0497% | -42.2436% |  |
| FM-RANGE|ETH | Rising | 51 | 13/51 (0.254902) | 10/51 (0.196078) | -0.1603% | -1.7848% | -3.5949% | -35.8782% |  |
| FM-RANGE|ETH | Sideways | 37 | 11/37 (0.297297) | 6/37 (0.162162) | -0.1498% | -1.7744% | -2.8778% | -31.6631% |  |
| FM-RANGE|ETH | Falling | 42 | 15/42 (0.357143) | 13/42 (0.309524) | 0.3371% | -1.2914% | 4.0523% | -25.6691% |  |
| FM-RANGE|SOL | Rising | 16 | 1/16 (0.062500) | 1/16 (0.062500) | -1.4696% | -3.0874% | -5.4292% | -13.5274% | too few to judge |
| FM-RANGE|SOL | Sideways | 23 | 5/23 (0.217391) | 4/23 (0.173913) | -0.3517% | -1.9787% | -3.2140% | -17.8080% | too few to judge |
| FM-RANGE|SOL | Falling | 13 | 0/13 (0.000000) | 0/13 (0.000000) | -1.7403% | -3.3560% | -6.3085% | -13.1611% | too few to judge |
| S1+RF|BTC | Rising | 310 | 133/310 (0.429032) | 109/310 (0.351613) | -0.0188% | -1.6758% | 12.9849% | -74.4416% |  |
| S1+RF|BTC | Sideways | 195 | 79/195 (0.405128) | 48/195 (0.246154) | -0.0424% | -1.7000% | 4.5212% | -69.9069% |  |
| S1+RF|BTC | Falling | 167 | 76/167 (0.455090) | 64/167 (0.383234) | 0.2351% | -1.4222% | 11.6599% | -53.0800% |  |
| S1+RF|ETH | Rising | 345 | 176/345 (0.510145) | 165/345 (0.478261) | 0.5097% | -1.1186% | 55.2648% | -54.1576% |  |
| S1+RF|ETH | Sideways | 193 | 83/193 (0.430052) | 66/193 (0.341969) | 0.0195% | -1.6063% | 5.9424% | -56.2608% |  |
| S1+RF|ETH | Falling | 198 | 96/198 (0.484848) | 93/198 (0.469697) | 0.5027% | -1.1227% | 17.3231% | -44.0225% |  |
| S1+RF|SOL | Rising | 63 | 27/63 (0.428571) | 25/63 (0.396825) | 0.0731% | -1.5572% | 1.6986% | -15.4708% |  |
| S1+RF|SOL | Sideways | 63 | 31/63 (0.492063) | 27/63 (0.428571) | 0.3168% | -1.3096% | 4.7332% | -15.9872% |  |
| S1+RF|SOL | Falling | 95 | 36/95 (0.378947) | 36/95 (0.378947) | -0.0453% | -1.6769% | -1.5893% | -25.2048% |  |

### Holdout (Block B, information-only)

| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| FM-CALM|BTC | Rising | 17 | 7/17 (0.411765) | 0/17 (0.000000) | -0.2829% | -1.9374% | -1.5966% | -15.2860% | too few to judge |
| FM-CALM|BTC | Sideways | 19 | 3/19 (0.157895) | 1/19 (0.052632) | -0.6026% | -2.2544% | -5.5286% | -18.6650% | too few to judge |
| FM-CALM|BTC | Falling | 6 | 0/6 (0.000000) | 0/6 (0.000000) | -0.7130% | -2.3639% | -2.0318% | -7.4409% | too few to judge |
| FM-CALM|ETH | Rising | 18 | 10/18 (0.555556) | 4/18 (0.222222) | 0.7316% | -0.9001% | 4.0540% | -6.2191% | too few to judge |
| FM-CALM|ETH | Sideways | 3 | 0/3 (0.000000) | 0/3 (0.000000) | -1.1933% | -2.8094% | -1.4114% | -3.3137% | too few to judge |
| FM-CALM|ETH | Falling | 11 | 3/11 (0.272727) | 1/11 (0.090909) | -0.4530% | -2.0752% | -1.8668% | -8.9585% | too few to judge |
| FM-CALM|SOL | Rising | 18 | 5/18 (0.277778) | 4/18 (0.222222) | -0.4257% | -2.0521% | -1.9488% | -8.9267% | too few to judge |
| FM-CALM|SOL | Sideways | 15 | 2/15 (0.133333) | 1/15 (0.066667) | -1.0516% | -2.6729% | -3.1634% | -9.9796% | too few to judge |
| FM-CALM|SOL | Falling | 8 | 3/8 (0.375000) | 1/8 (0.125000) | -0.4124% | -2.0389% | -0.7470% | -4.4775% | too few to judge |
| FM-FULL|BTC | Rising | 43 | 14/43 (0.325581) | 3/43 (0.069767) | -0.2540% | -1.9087% | -5.8408% | -38.8990% |  |
| FM-FULL|BTC | Sideways | 37 | 10/37 (0.270270) | 4/37 (0.108108) | -0.1594% | -1.8149% | -5.2322% | -34.0741% |  |
| FM-FULL|BTC | Falling | 20 | 4/20 (0.200000) | 1/20 (0.050000) | -0.2567% | -1.9114% | -2.6510% | -21.2245% | too few to judge |
| FM-FULL|ETH | Rising | 47 | 20/47 (0.425532) | 13/47 (0.276596) | 0.4366% | -1.1927% | 13.2101% | -23.4371% |  |
| FM-FULL|ETH | Sideways | 17 | 4/17 (0.235294) | 3/17 (0.176471) | -0.1473% | -1.7719% | -2.5930% | -16.2643% | too few to judge |
| FM-FULL|ETH | Falling | 28 | 8/28 (0.285714) | 4/28 (0.142857) | -0.3919% | -2.0145% | -4.1238% | -24.5080% | too few to judge |
| FM-FULL|SOL | Rising | 52 | 16/52 (0.307692) | 14/52 (0.269231) | -0.2264% | -1.8544% | -0.7674% | -26.4175% |  |
| FM-FULL|SOL | Sideways | 27 | 4/27 (0.148148) | 3/27 (0.111111) | -0.2856% | -1.9131% | -4.9933% | -21.0468% | too few to judge |
| FM-FULL|SOL | Falling | 30 | 8/30 (0.266667) | 3/30 (0.100000) | -0.4677% | -2.0938% | -6.3287% | -26.7604% |  |
| FM-NERV|BTC | Rising | 8 | 2/8 (0.250000) | 0/8 (0.000000) | -1.5602% | -3.2041% | -2.1100% | -4.7018% | too few to judge |
| FM-NERV|BTC | Sideways | 4 | 1/4 (0.250000) | 1/4 (0.250000) | 0.2002% | -1.4582% | -0.2565% | -1.7598% | too few to judge |
| FM-NERV|BTC | Falling | 0 | not measured | not measured | not measured | not measured | not measured | not measured | no trades in this cell |
| FM-NERV|ETH | Rising | 3 | 1/3 (0.333333) | 1/3 (0.333333) | -0.5140% | -2.1357% | 0.1654% | -0.5265% | too few to judge |
| FM-NERV|ETH | Sideways | 1 | 1/1 (1.000000) | 1/1 (1.000000) | 2.5044% | 0.8583% | 0.3020% | 0.1035% | too few to judge |
| FM-NERV|ETH | Falling | 3 | 0/3 (0.000000) | 0/3 (0.000000) | -2.7902% | -4.3933% | -1.3637% | -2.1673% | too few to judge |
| FM-NERV|SOL | Rising | 4 | 1/4 (0.250000) | 1/4 (0.250000) | -2.5343% | -4.1435% | -0.9853% | -1.5050% | too few to judge |
| FM-NERV|SOL | Sideways | 3 | 1/3 (0.333333) | 1/3 (0.333333) | 2.1862% | 0.5385% | 0.8531% | 0.0470% | too few to judge |
| FM-NERV|SOL | Falling | 1 | 0/1 (0.000000) | 0/1 (0.000000) | -0.8447% | -2.4676% | -0.1366% | -0.3992% | too few to judge |
| FM-RANGE|BTC | Rising | 24 | 4/24 (0.166667) | 3/24 (0.125000) | -0.2758% | -1.9303% | -4.9953% | -30.1024% | too few to judge |
| FM-RANGE|BTC | Sideways | 19 | 5/19 (0.263158) | 1/19 (0.052632) | -0.1401% | -1.7958% | -1.7610% | -23.5129% | too few to judge |
| FM-RANGE|BTC | Falling | 12 | 3/12 (0.250000) | 1/12 (0.083333) | -0.2508% | -1.9056% | -2.2468% | -15.0769% | too few to judge |
| FM-RANGE|ETH | Rising | 25 | 9/25 (0.360000) | 7/25 (0.280000) | 0.2443% | -1.3835% | 3.5923% | -18.8872% | too few to judge |
| FM-RANGE|ETH | Sideways | 13 | 4/13 (0.307692) | 3/13 (0.230769) | 0.1400% | -1.4869% | -0.1860% | -11.9698% | too few to judge |
| FM-RANGE|ETH | Falling | 24 | 7/24 (0.291667) | 5/24 (0.208333) | 0.0186% | -1.6074% | -1.3720% | -22.4809% | too few to judge |
| FM-RANGE|SOL | Rising | 23 | 6/23 (0.260870) | 5/23 (0.217391) | -0.3213% | -1.9485% | -2.6108% | -18.5181% | too few to judge |
| FM-RANGE|SOL | Sideways | 21 | 7/21 (0.333333) | 5/21 (0.238095) | 0.2384% | -1.3934% | -0.2802% | -16.4993% | too few to judge |
| FM-RANGE|SOL | Falling | 22 | 1/22 (0.045455) | 1/22 (0.045455) | -0.8320% | -2.4550% | -8.9134% | -26.2561% | too few to judge |
| S1+RF|BTC | Rising | 143 | 59/143 (0.412587) | 34/143 (0.237762) | -0.0376% | -1.6944% | 0.2311% | -59.1504% |  |
| S1+RF|BTC | Sideways | 141 | 65/141 (0.460993) | 30/141 (0.212766) | 0.1431% | -1.5134% | 7.7313% | -56.4448% |  |
| S1+RF|BTC | Falling | 69 | 28/69 (0.405797) | 11/69 (0.159420) | -0.1671% | -1.8243% | -1.7759% | -38.0137% |  |
| S1+RF|ETH | Rising | 134 | 61/134 (0.455224) | 58/134 (0.432836) | 0.2617% | -1.3636% | 6.8944% | -42.9458% |  |
| S1+RF|ETH | Sideways | 54 | 23/54 (0.425926) | 19/54 (0.351852) | 0.3122% | -1.3135% | 1.4892% | -23.5475% |  |
| S1+RF|ETH | Falling | 126 | 54/126 (0.428571) | 47/126 (0.373016) | 0.1999% | -1.4240% | 5.3277% | -42.1206% |  |
| S1+RF|SOL | Rising | 127 | 50/127 (0.393701) | 50/127 (0.393701) | -0.0558% | -1.6800% | -1.3070% | -37.3401% |  |
| S1+RF|SOL | Sideways | 91 | 39/91 (0.428571) | 32/91 (0.351648) | -0.0341% | -1.6630% | 1.6903% | -31.3879% |  |
| S1+RF|SOL | Falling | 101 | 36/101 (0.356436) | 33/101 (0.326733) | -0.3105% | -1.9406% | -5.7195% | -37.5733% |  |

## Unlabeled trades

No unlabeled trades (every trade had a 90-day label on its coin and entry day).

## Chart

`findings/market-regimes/charts/2026-12-04-four-mood-regimes.png`

## Files

- Per-trade CSV: `backtests/2026-12-04-four-mood/report/trades-2026-12-04-four-mood.csv`
- Full-precision stats: `backtests/2026-12-04-four-mood/report/regime-stats-2026-12-04-four-mood.csv`
- Script: `findings/market-regimes/code/report_set_regimes.py` (report layer, outside the code locks; reads saved outputs only)
