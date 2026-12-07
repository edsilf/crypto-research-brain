# M-0008 DCA day-and-hour grid

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Recurring buys and buy-and-hold** · Status: **tested**

## CFO's note

This is a large grid of other biweekly and monthly days and hours. The idea is to search the earlier years for a “best” calendar slot and see whether that slot still looks good later. Picks that looked good on the earlier stretch did not beat the plain monthly and twice-monthly plans after the official check, and none held up on the later period. The row-by-row grid lives in the recurring-buy results file. Changing the day or hour has not produced a reliable edge so far.

| Field | Detail |
|---|---|
| Also known as | biweekly and monthly day/hour grid; heatmap picks |
| What it is | A grid of other biweekly and monthly days and hours, with picks chosen on the earlier training stretch. |
| Where the idea came from | Search for a better calendar day or hour than M1. |
| Suggested by | Team lookback |
| Pre-registered / locked | Lookback plan 2026-12-04 |
| Run dates | Dec 4, 2026 |
| PREREG file(s) | backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files (grid is large; see the results file)
- **In plain words:** The training-stretch picks did not beat the controls after the official correction, and none passed the holdout. Row-by-row grid numbers are in the DCA results file, not repeated in FINDINGS.
- **On disk now (backtests/lookback-2026/ten-year/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/lookback-2026/dca):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/lookback-2026/ten-year/dca/results.md; findings/recurring-buys/charts/five-year-control-heatmap_*.png; backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md
- **Charts:** findings/recurring-buys/charts/five-year-control-heatmap_BTC.png; ETH; SOL; basket (no BTC+ETH heatmap in the files)

### Numbers pulled verbatim from the result files

<details><summary>Rows for this method in backtests/lookback-2026/ten-year/dca/results.md</summary>

**results.md › HOLDOUT block B (2024-01-01 17:00 UTC onward; CONTAMINATED) — Holm-adjusted p (family of 15 per column)**

- monthly_K1_BTC (D01_18UTC): block-B net -316.86, raw p 0.0899, Holm 1.0000
- biweekly_K1_BTC (Sun12UTC): block-B net -331.35, raw p 0.1768, Holm 1.0000
- monthly_K1_basket_btceth (D01_18UTC): block-B net -359.61, raw p 0.2587, Holm 1.0000
- biweekly_K3_basket (Tue12UTC): block-B net -402.37, raw p 0.2957, Holm 1.0000
- biweekly_K1_basket (Mon18UTC): block-B net -402.19, raw p 0.3447, Holm 1.0000
- biweekly_K2_BTC (Sun12UTC): block-B net -333.49, raw p 0.3546, Holm 1.0000
- biweekly_K1_basket_btceth (Sun12UTC): block-B net -371.39, raw p 0.3626, Holm 1.0000
- biweekly_K3_SOL (Tue12UTC): block-B net -465.45, raw p 0.4406, Holm 1.0000
- biweekly_K1_SOL (Mon18UTC): block-B net -465.15, raw p 0.4525, Holm 1.0000
- biweekly_K2_basket_btceth (Sun12UTC): block-B net -372.47, raw p 0.4715, Holm 1.0000
- biweekly_K2_SOL (Wed18UTC): block-B net -465.46, raw p 0.4815, Holm 1.0000
- monthly_K2_BTC (D01_18UTC): block-B net -325.69, raw p 0.4815, Holm 1.0000
- monthly_K1_ETH (D01_18UTC): block-B net -402.35, raw p 0.5405, Holm 1.0000
- biweekly_K2_basket (Mon18UTC): block-B net -404.02, raw p 0.5674, Holm 1.0000
- biweekly_K1_ETH (Sun12UTC): block-B net -411.44, raw p 0.5884, Holm 1.0000
- biweekly_K2_ETH (Sun12UTC): block-B net -411.45, raw p 0.6154, Holm 1.0000
- biweekly_K3_BTC (Mon12UTC): block-B net -335.13, raw p 0.6374, Holm 1.0000
- monthly_K2_basket_btceth (D01_18UTC): block-B net -366.55, raw p 0.6703, Holm 1.0000
- biweekly_K3_basket_btceth (Mon12UTC): block-B net -373.53, raw p 0.7143, Holm 1.0000
- biweekly_K3_ETH (Mon12UTC): block-B net -411.92, raw p 0.7303, Holm 1.0000
- monthly_K3_BTC (D01_18UTC): block-B net -330.10, raw p 0.8452, Holm 1.0000
- monthly_K2_ETH (D01_18UTC): block-B net -407.40, raw p 0.8531, Holm 1.0000
- monthly_K3_basket_btceth (D01_18UTC): block-B net -370.78, raw p 0.9451, Holm 1.0000
- monthly_K2_basket (D22_12UTC): block-B net -404.67, raw p 0.9800, Holm 1.0000
- monthly_K1_SOL (D22_12UTC): block-B net -472.26, raw p 0.9860, Holm 1.0000
- monthly_K2_SOL (D22_12UTC): block-B net -467.17, raw p 0.9900, Holm 1.0000
- monthly_K3_ETH (D01_18UTC): block-B net -411.45, raw p 0.9920, Holm 1.0000
- monthly_K1_basket (D22_12UTC): block-B net -410.46, raw p 0.9930, Holm 1.0000
- monthly_K3_basket (D22_12UTC): block-B net -406.64, raw p 0.9990, Holm 1.0000
- monthly_K3_SOL (D22_12UTC): block-B net -468.28, raw p 1.0000, Holm 1.0000

**results.md › Grid picks (best timing on block A per schedule/K/asset), pf net USD**

| pick | timing | block A | block B | ten_year | y2022_2027 | y2026 | Δ vs M1 ten_year | Δ vs C3 ten_year |
|---|---|---:|---:|---:|---:|---:|---|---|
| biweekly_K1_BTC | Sun12UTC | 5,161.49 | -331.35 | 4,425.80 | 179.37 | -303.59 | -37.49 [-138.97, 68.40] p=0.482 | -46,665.87 [-200,147.32, 90,612.05] p=0.534 |
| biweekly_K1_ETH | Sun12UTC | 11,901.07 | -411.44 | 5,299.64 | -295.08 | -287.93 | -359.52 [-2,469.28, 1,688.48] p=0.756 | -174,270.15 [-1,228,760.31, 855,166.69] p=0.736 |
| biweekly_K1_SOL | Mon18UTC | 2,275.16 | -465.15 | 246.24 | 275.38 | -256.06 | 7.48 [-65.18, 79.49] p=0.859 | -396.40 [-8,779.13, 7,491.61] p=0.923 |
| biweekly_K1_basket | Mon18UTC | 974.44 | -402.19 | 34.31 | 51.94 | -285.90 | 5.38 [-34.13, 48.45] p=0.804 | -158.86 [-3,838.69, 3,641.70] p=0.936 |
| biweekly_K1_basket_btceth | Sun12UTC | 8,531.28 | -371.39 | 4,862.72 | -57.86 | -295.76 | -198.51 [-1,251.29, 862.98] p=0.716 | -110,468.01 [-631,666.37, 501,082.70] p=0.714 |
| biweekly_K2_BTC | Sun12UTC | 5,091.60 | -333.49 | 4,365.85 | 178.85 | -301.13 | -97.43 [-387.82, 195.87] p=0.531 | -46,725.81 [-192,158.86, 93,875.41] p=0.489 |
| biweekly_K2_ETH | Sun12UTC | 11,328.49 | -411.45 | 5,027.71 | -295.81 | -282.55 | -631.46 [-4,297.98, 3,005.84] p=0.738 | -174,542.09 [-1,275,103.97, 889,563.97] p=0.742 |
| biweekly_K2_SOL | Wed18UTC | 2,263.61 | -465.46 | 245.17 | 282.42 | -241.50 | 6.41 [-54.98, 66.33] p=0.838 | -397.46 [-7,999.34, 6,879.48] p=0.924 |
| biweekly_K2_basket | Mon18UTC | 968.65 | -404.02 | 32.84 | 53.96 | -280.15 | 3.91 [-34.13, 45.27] p=0.837 | -160.33 [-3,757.10, 3,401.27] p=0.922 |
| biweekly_K2_basket_btceth | Sun12UTC | 8,210.04 | -372.47 | 4,696.78 | -58.48 | -291.84 | -364.44 [-2,453.15, 1,450.80] p=0.720 | -110,633.95 [-696,365.45, 503,882.40] p=0.713 |
| biweekly_K3_BTC | Mon12UTC | 5,054.72 | -335.13 | 4,326.23 | 178.97 | -302.20 | -137.06 [-551.68, 258.68] p=0.521 | -46,765.44 [-195,503.25, 96,835.84] p=0.527 |
| biweekly_K3_ETH | Mon12UTC | 11,135.05 | -411.92 | 4,926.10 | -295.38 | -284.72 | -733.07 [-4,835.10, 3,289.48] p=0.760 | -174,643.70 [-1,238,504.72, 922,049.17] p=0.752 |
| biweekly_K3_SOL | Tue12UTC | 2,264.46 | -465.45 | 246.26 | 280.70 | -238.07 | 7.50 [-58.17, 72.44] p=0.841 | -396.38 [-8,403.41, 6,690.55] p=0.938 |
| biweekly_K3_basket | Tue12UTC | 967.77 | -402.37 | 33.79 | 54.81 | -271.29 | 4.86 [-37.18, 43.21] p=0.816 | -159.38 [-3,693.98, 3,600.51] p=0.928 |
| biweekly_K3_basket_btceth | Mon12UTC | 8,094.88 | -373.53 | 4,626.16 | -58.20 | -293.46 | -435.06 [-2,749.31, 1,928.22] p=0.709 | -110,704.57 [-665,183.75, 478,213.28] p=0.702 |
| monthly_K1_BTC | D01_18UTC | 5,229.24 | -316.86 | 4,442.93 | 173.76 | -295.37 | -20.36 [-83.74, 44.27] p=0.540 | -46,648.74 [-173,525.88, 103,060.67] p=0.502 |
| monthly_K1_ETH | D01_18UTC | 12,864.37 | -402.35 | 5,702.55 | -296.75 | -279.93 | 43.39 [-216.53, 306.16] p=0.743 | -173,867.24 [-1,213,687.22, 772,049.90] p=0.750 |
| monthly_K1_SOL | D22_12UTC | 2,335.99 | -472.26 | 273.15 | 290.64 | -255.31 | 34.39 [-261.99, 322.20] p=0.805 | -369.49 [-7,817.20, 6,508.04] p=0.932 |
| monthly_K1_basket | D22_12UTC | 1,005.59 | -410.46 | 47.61 | 60.48 | -287.21 | 18.68 [-120.75, 149.45] p=0.788 | -145.56 [-3,837.27, 3,380.26] p=0.944 |
| monthly_K1_basket_btceth | D01_18UTC | 9,046.81 | -359.61 | 5,072.74 | -61.49 | -287.65 | 11.51 [-93.67, 115.43] p=0.826 | -110,257.99 [-706,475.57, 473,829.26] p=0.724 |
| monthly_K2_BTC | D01_18UTC | 5,206.80 | -325.69 | 4,441.27 | 177.01 | -297.31 | -22.02 [-89.72, 53.70] p=0.551 | -46,650.40 [-188,722.86, 101,022.90] p=0.522 |
| monthly_K2_ETH | D01_18UTC | 11,825.22 | -407.40 | 5,235.62 | -294.94 | -282.49 | -423.54 [-2,938.63, 1,968.87] p=0.749 | -174,334.17 [-1,115,954.28, 950,002.31] p=0.751 |
| monthly_K2_SOL | D22_12UTC | 2,247.21 | -467.17 | 244.59 | 280.56 | -234.92 | 5.83 [-73.64, 87.92] p=0.895 | -398.05 [-8,222.36, 7,203.64] p=0.926 |
| monthly_K2_basket | D22_12UTC | 962.04 | -404.67 | 34.63 | 56.84 | -270.56 | 5.70 [-41.84, 52.43] p=0.825 | -158.54 [-3,640.35, 3,372.50] p=0.929 |
| monthly_K2_basket_btceth | D01_18UTC | 8,516.01 | -366.55 | 4,838.44 | -58.96 | -289.90 | -222.78 [-1,507.46, 966.62] p=0.729 | -110,492.29 [-691,727.06, 459,533.09] p=0.715 |
| monthly_K3_BTC | D01_18UTC | 5,112.18 | -330.10 | 4,366.61 | 179.64 | -302.90 | -96.68 [-380.34, 204.44] p=0.497 | -46,725.06 [-183,625.90, 98,482.18] p=0.532 |
| monthly_K3_ETH | D01_18UTC | 11,686.24 | -411.45 | 5,176.55 | -294.63 | -286.15 | -482.61 [-3,364.32, 2,276.51] p=0.754 | -174,393.24 [-1,194,813.31, 864,093.11] p=0.744 |
| monthly_K3_SOL | D22_12UTC | 2,323.28 | -468.28 | 260.40 | 300.03 | -235.09 | 21.64 [-136.36, 173.01] p=0.806 | -382.23 [-8,533.87, 7,090.27] p=0.913 |
| monthly_K3_basket | D22_12UTC | 994.68 | -406.64 | 40.72 | 64.26 | -268.25 | 11.79 [-61.58, 79.64] p=0.739 | -152.45 [-3,845.68, 3,181.57] p=0.926 |
| monthly_K3_basket_btceth | D01_18UTC | 8,399.21 | -370.78 | 4,771.58 | -57.49 | -294.53 | -289.64 [-1,776.92, 1,260.12] p=0.719 | -110,559.15 [-719,905.66, 423,718.76] p=0.703 |


</details>

## Fees: before and after, five cheapest venues

Source: `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 8 methods, so its rows are keyed by strategy cell, not by method ID.

Venues ranked by fee (as written in that file):

| Rank among jurisdiction-usable venues | Venue | Taker fee used | Maker fee (not used) | Tier | Fee source and date | the Owner's jurisdiction |
|---|---|---:|---:|---|---|---|
| 1 | Binance.US Advanced (status per owner) | 0.020% | 0.000% | all VIP levels below $500M; other pairs | binance.us/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 2 | Kraken Pro (pass/fail venue) | 0.800% | 0.400% | Tier 1 ($0+ spot) | kraken.com/pro/fees, fetched 2026-12-06 16:27 MST | yes (official list) |
| 3 | Coinbase Advanced | 0.900% | 0.500% | Intro ($0+) | coinbase.com/advanced-fees saved page of 2026-12-04 23:28 MST (not readable today) | yes (from the team fees study; no jurisdiction list found) |
| 4 | Fidelity Crypto | 1.000% | 1.000% | single rate, 1% buy and sell | team catalog entry 2026-12-04 (page returned HTTP 400 today) | yes (official list) |
| 5 | Gemini ActiveTrader | 1.200% | 0.600% | lowest tier (>= $0) | gemini.com ActiveTrader schedule, fetched 2026-12-06 16:27 MST | yes (official list) |
| not ranked: the Owner's jurisdiction not confirmed | OKX US | 0.350% | 0.200% | Regular tier | team catalog entry 2026-12-04 (page has no figures in HTML) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Bitstamp USA | 0.400% | 0.300% | base tier (schedule valid from 2026-12-01) | team catalog entry 2026-12-04 (browser check today) | NOT CONFIRMED |
| not ranked: the Owner's jurisdiction not confirmed | Crypto.com Exchange | 0.500% | 0.250% | base tier | team ranking file 2026-12-05 (page has no figures in HTML) | app confirmed; Exchange product NOT CONFIRMED |

Values are what a starting $1,000 would be worth, 1 year / 2.5 years / 5 years / 10 years, before fees and after fees on each venue:

| Strategy / asset | Before fees | After fees (Kraken-primary: 0.80% + measured spread) | Binance.US Advanced (0.020%) (status per owner) | Kraken Pro (0.800%) | Coinbase Advanced (0.900%) | Fidelity Crypto (1.000%) | Gemini ActiveTrader (1.200%) | OKX US (0.350%) [jurisdiction not confirmed] | Bitstamp USA (0.400%) [jurisdiction not confirmed] | Crypto.com Exchange (0.500%) [jurisdiction not confirmed] |
|---|---|---|---|---|---|---|---|---|---|---|
| M-0008 grid pick biweekly_K1_BTC, BTC | $639.90 / $580.36 / $1,064.86 / $5,169.12 | $626.45 / $567.40 / $1,047.89 / $5,118.15 | $639.57 / $580.05 / $1,064.45 / $5,167.89 | $626.91 / $567.85 / $1,048.47 / $5,119.89 | $625.29 / $566.28 / $1,046.42 / $5,113.74 | $623.66 / $564.72 / $1,044.37 / $5,107.59 | $620.42 / $561.59 / $1,040.28 / $5,095.28 | $634.22 / $574.88 / $1,057.69 / $5,147.58 | $633.40 / $574.10 / $1,056.66 / $5,144.51 | $631.78 / $572.54 / $1,054.62 / $5,138.35 |
| M-0008 grid pick biweekly_K1_ETH, ETH | $665.77 / $570.57 / $657.12 / $6,706.30 | $652.36 / $557.93 / $643.78 / $6,643.79 | $665.44 / $570.25 / $656.79 / $6,704.76 | $652.57 / $558.13 / $643.99 / $6,644.78 | $650.92 / $556.58 / $642.35 / $6,637.09 | $649.27 / $555.02 / $640.71 / $6,629.40 | $645.97 / $551.91 / $637.43 / $6,614.02 | $660.00 / $565.13 / $651.37 / $6,679.39 | $659.17 / $564.35 / $650.55 / $6,675.54 | $657.52 / $562.79 / $648.91 / $6,667.85 |
| M-0008 grid pick biweekly_K1_SOL, SOL | $663.37 / $487.30 / $1,147.21 / $1,133.37 | $649.95 / $475.32 / $1,129.84 / $1,116.12 | $663.04 / $487.01 / $1,146.78 / $1,132.95 | $650.19 / $475.54 / $1,130.16 / $1,116.44 | $648.55 / $474.06 / $1,128.03 / $1,114.32 | $646.90 / $472.59 / $1,125.90 / $1,112.20 | $643.60 / $469.65 / $1,121.63 / $1,107.97 | $657.61 / $482.16 / $1,139.75 / $1,125.96 | $656.78 / $481.42 / $1,138.68 / $1,124.91 | $655.13 / $479.95 / $1,136.55 / $1,122.79 |
| M-0008 grid pick biweekly_K1_basket, basket | $643.81 / $540.41 / $955.44 / $945.57 | $630.49 / $527.93 / $939.55 / $929.77 | $643.49 / $540.10 / $955.05 / $945.19 | $630.79 / $528.22 / $939.93 / $930.14 | $629.17 / $526.69 / $937.99 / $928.21 | $627.54 / $525.17 / $936.05 / $926.28 | $624.28 / $522.12 / $932.17 / $922.42 | $638.12 / $535.07 / $948.65 / $938.82 | $637.30 / $534.31 / $947.68 / $937.86 | $635.68 / $532.79 / $945.74 / $935.93 |
| M-0008 grid pick biweekly_K1_basket_btceth, basket_btceth | $652.83 / $575.46 / $860.99 / $5,937.71 | $639.40 / $562.67 / $845.83 / $5,880.97 | $652.51 / $575.15 / $860.62 / $5,936.32 | $639.74 / $562.99 / $846.23 / $5,882.34 | $638.10 / $561.43 / $844.39 / $5,875.42 | $636.47 / $559.87 / $842.54 / $5,868.49 | $633.19 / $556.75 / $838.85 / $5,854.65 | $647.11 / $570.00 / $854.53 / $5,913.48 | $646.29 / $569.23 / $853.61 / $5,910.02 | $644.65 / $567.67 / $851.76 / $5,903.10 |
| M-0008 grid pick biweekly_K2_BTC, BTC | $634.82 / $576.58 / $1,066.21 / $5,120.33 | $621.42 / $563.65 / $1,049.23 / $5,069.76 | $634.50 / $576.27 / $1,065.80 / $5,119.11 | $621.88 / $564.10 / $1,049.81 / $5,071.50 | $620.26 / $562.54 / $1,047.76 / $5,065.39 | $618.64 / $560.98 / $1,045.71 / $5,059.29 | $615.40 / $557.86 / $1,041.61 / $5,047.08 | $629.16 / $571.12 / $1,059.04 / $5,098.96 | $628.35 / $570.34 / $1,058.01 / $5,095.91 | $626.73 / $568.78 / $1,055.96 / $5,089.81 |
| M-0008 grid pick biweekly_K2_ETH, ETH | $663.71 / $568.35 / $657.61 / $6,599.03 | $650.32 / $555.73 / $644.26 / $6,537.39 | $663.38 / $568.04 / $657.28 / $6,597.52 | $650.53 / $555.93 / $644.47 / $6,538.37 | $648.88 / $554.38 / $642.83 / $6,530.79 | $647.23 / $552.83 / $641.19 / $6,523.20 | $643.94 / $549.72 / $637.91 / $6,508.04 | $657.94 / $562.92 / $651.86 / $6,572.49 | $657.12 / $562.14 / $651.04 / $6,568.70 | $655.47 / $560.59 / $649.40 / $6,561.12 |
| M-0008 grid pick biweekly_K2_SOL, SOL | $676.84 / $493.81 / $1,153.47 / $1,132.41 | $663.31 / $481.77 / $1,136.05 / $1,115.17 | $676.51 / $493.52 / $1,153.04 / $1,131.99 | $663.56 / $481.99 / $1,136.37 / $1,115.48 | $661.90 / $480.51 / $1,134.23 / $1,113.37 | $660.24 / $479.04 / $1,132.10 / $1,111.25 | $656.92 / $476.08 / $1,127.82 / $1,107.02 | $671.03 / $488.64 / $1,145.99 / $1,125.01 | $670.20 / $487.90 / $1,144.92 / $1,123.95 | $668.54 / $486.42 / $1,142.78 / $1,121.83 |
| M-0008 grid pick biweekly_K2_basket, basket | $649.46 / $543.25 / $957.12 / $944.24 | $636.09 / $530.75 / $941.22 / $928.45 | $649.14 / $542.94 / $956.73 / $943.86 | $636.40 / $531.03 / $941.60 / $928.82 | $634.76 / $529.51 / $939.65 / $926.89 | $633.13 / $527.98 / $937.71 / $924.96 | $629.86 / $524.92 / $933.83 / $921.11 | $643.75 / $537.90 / $950.33 / $937.50 | $642.93 / $537.14 / $949.36 / $936.53 | $641.30 / $535.61 / $947.42 / $934.60 |
| M-0008 grid pick biweekly_K2_basket_btceth, basket_btceth | $649.27 / $572.47 / $861.91 / $5,859.68 | $635.87 / $559.69 / $846.75 / $5,803.58 | $648.94 / $572.15 / $861.54 / $5,858.31 | $636.20 / $560.02 / $847.14 / $5,804.93 | $634.57 / $558.46 / $845.30 / $5,798.09 | $632.94 / $556.90 / $843.45 / $5,791.25 | $629.67 / $553.79 / $839.76 / $5,777.56 | $643.55 / $567.02 / $855.45 / $5,835.73 | $642.73 / $566.24 / $854.53 / $5,832.31 | $641.10 / $564.68 / $852.68 / $5,825.46 |
| M-0008 grid pick biweekly_K3_BTC, BTC | $626.53 / $573.19 / $1,066.08 / $5,055.95 | $613.19 / $560.29 / $1,049.10 / $5,005.92 | $626.21 / $572.88 / $1,065.67 / $5,054.74 | $613.65 / $560.73 / $1,049.68 / $5,007.63 | $612.04 / $559.18 / $1,047.63 / $5,001.60 | $610.43 / $557.62 / $1,045.58 / $4,995.56 | $607.21 / $554.51 / $1,041.48 / $4,983.48 | $620.89 / $567.74 / $1,058.90 / $5,034.81 | $620.09 / $566.96 / $1,057.88 / $5,031.79 | $618.48 / $565.40 / $1,055.83 / $5,025.75 |
| M-0008 grid pick biweekly_K3_ETH, ETH | $655.32 / $565.62 / $656.53 / $6,439.50 | $642.00 / $553.03 / $643.19 / $6,379.15 | $654.99 / $565.31 / $656.20 / $6,438.01 | $642.21 / $553.23 / $643.41 / $6,380.11 | $640.57 / $551.68 / $641.77 / $6,372.69 | $638.93 / $550.13 / $640.13 / $6,365.26 | $635.65 / $547.03 / $636.84 / $6,350.42 | $649.58 / $560.20 / $650.79 / $6,413.52 | $648.76 / $559.43 / $649.97 / $6,409.80 | $647.12 / $557.88 / $648.33 / $6,402.38 |
| M-0008 grid pick biweekly_K3_SOL, SOL | $679.80 / $494.96 / $1,151.47 / $1,133.14 | $666.24 / $482.91 / $1,134.07 / $1,115.89 | $679.47 / $494.67 / $1,151.05 / $1,132.72 | $666.49 / $483.13 / $1,134.39 / $1,116.21 | $664.83 / $481.65 / $1,132.26 / $1,114.09 | $663.16 / $480.18 / $1,130.12 / $1,111.97 | $659.84 / $477.22 / $1,125.85 / $1,107.74 | $673.98 / $489.79 / $1,144.00 / $1,125.73 | $673.15 / $489.05 / $1,142.93 / $1,124.67 | $671.48 / $487.57 / $1,140.80 / $1,122.56 |
| M-0008 grid pick biweekly_K3_basket, basket | $657.16 / $545.47 / $957.94 / $945.30 | $643.72 / $532.95 / $942.04 / $929.50 | $656.83 / $545.17 / $957.55 / $944.91 | $644.03 / $533.24 / $942.41 / $929.87 | $642.39 / $531.71 / $940.47 / $927.94 | $640.75 / $530.18 / $938.53 / $926.01 | $637.47 / $527.12 / $934.64 / $922.15 | $651.42 / $540.12 / $951.15 / $938.55 | $650.59 / $539.36 / $950.18 / $937.58 | $648.95 / $537.83 / $948.23 / $935.65 |
| M-0008 grid pick biweekly_K3_basket_btceth, basket_btceth | $640.92 / $569.41 / $861.30 / $5,747.72 | $627.59 / $556.66 / $846.15 / $5,692.54 | $640.60 / $569.10 / $860.93 / $5,746.38 | $627.93 / $556.98 / $846.54 / $5,693.87 | $626.30 / $555.43 / $844.70 / $5,687.14 | $624.68 / $553.87 / $842.85 / $5,680.41 | $621.43 / $550.77 / $839.16 / $5,666.95 | $635.24 / $563.97 / $854.84 / $5,724.16 | $634.43 / $563.19 / $853.92 / $5,720.80 | $632.80 / $561.64 / $852.08 / $5,714.07 |
| M-0008 grid pick monthly_K1_BTC, BTC | $641.60 / $579.32 / $1,063.29 / $4,900.75 | $628.13 / $566.38 / $1,046.33 / $4,852.00 | $641.27 / $579.01 / $1,062.88 / $4,899.57 | $628.59 / $566.82 / $1,046.91 / $4,853.67 | $626.97 / $565.26 / $1,044.87 / $4,847.79 | $625.34 / $563.69 / $1,042.82 / $4,841.90 | $622.09 / $560.57 / $1,038.73 / $4,830.13 | $635.91 / $573.85 / $1,056.12 / $4,880.15 | $635.10 / $573.07 / $1,055.10 / $4,877.21 | $633.47 / $571.51 / $1,053.05 / $4,871.32 |
| M-0008 grid pick monthly_K1_ETH, ETH | $674.37 / $574.88 / $658.80 / $6,210.16 | $660.89 / $562.21 / $645.45 / $6,151.68 | $674.04 / $574.57 / $658.47 / $6,208.72 | $661.11 / $562.41 / $645.66 / $6,152.61 | $659.45 / $560.85 / $644.02 / $6,145.42 | $657.79 / $559.30 / $642.38 / $6,138.22 | $654.47 / $556.18 / $639.09 / $6,123.83 | $668.57 / $569.43 / $653.05 / $6,184.98 | $667.74 / $568.65 / $652.23 / $6,181.39 | $666.08 / $567.09 / $650.59 / $6,174.19 |
| M-0008 grid pick monthly_K1_SOL, SOL | $663.90 / $486.47 / $1,159.44 / $1,157.68 | $650.47 / $474.49 / $1,141.97 / $1,140.23 | $663.57 / $486.18 / $1,159.01 / $1,157.25 | $650.72 / $474.71 / $1,142.29 / $1,140.55 | $649.07 / $473.24 / $1,140.15 / $1,138.40 | $647.42 / $471.77 / $1,138.01 / $1,136.26 | $644.12 / $468.83 / $1,133.72 / $1,131.98 | $658.13 / $481.33 / $1,151.94 / $1,150.18 | $657.31 / $480.59 / $1,150.87 / $1,149.11 | $655.66 / $479.12 / $1,148.72 / $1,146.97 |
| M-0008 grid pick monthly_K1_basket, basket | $642.12 / $536.80 / $962.25 / $957.61 | $628.81 / $524.35 / $946.31 / $941.71 | $641.79 / $536.50 / $961.86 / $957.22 | $629.11 / $524.64 / $946.68 / $942.08 | $627.49 / $523.12 / $944.74 / $940.14 | $625.86 / $521.60 / $942.79 / $938.20 | $622.61 / $518.56 / $938.90 / $934.32 | $636.43 / $531.48 / $955.44 / $950.82 | $635.62 / $530.72 / $954.47 / $949.85 | $633.99 / $529.20 / $952.52 / $947.91 |
| M-0008 grid pick monthly_K1_basket_btceth, basket_btceth | $657.98 / $577.10 / $861.05 / $5,555.45 | $644.51 / $564.29 / $845.89 / $5,501.84 | $657.66 / $576.79 / $860.68 / $5,554.15 | $644.85 / $564.62 / $846.29 / $5,503.14 | $643.21 / $563.06 / $844.44 / $5,496.60 | $641.57 / $561.50 / $842.60 / $5,490.06 | $638.28 / $558.37 / $838.91 / $5,476.98 | $652.24 / $571.64 / $854.59 / $5,532.57 | $651.42 / $570.86 / $853.67 / $5,529.30 | $649.78 / $569.30 / $851.82 / $5,522.76 |
| M-0008 grid pick monthly_K2_BTC, BTC | $639.85 / $573.37 / $1,066.21 / $4,899.26 | $626.40 / $560.47 / $1,049.23 / $4,850.52 | $639.53 / $573.06 / $1,065.80 / $4,898.08 | $626.87 / $560.92 / $1,049.81 / $4,852.19 | $625.24 / $559.36 / $1,047.76 / $4,846.31 | $623.62 / $557.80 / $1,045.71 / $4,840.43 | $620.37 / $554.69 / $1,041.61 / $4,828.66 | $634.17 / $567.92 / $1,059.03 / $4,878.67 | $633.36 / $567.14 / $1,058.01 / $4,875.72 | $631.74 / $565.59 / $1,055.96 / $4,869.84 |
| M-0008 grid pick monthly_K2_ETH, ETH | $672.00 / $571.50 / $660.48 / $5,778.10 | $658.54 / $558.86 / $647.11 / $5,723.13 | $671.67 / $571.19 / $660.15 / $5,776.74 | $658.75 / $559.06 / $647.32 / $5,724.00 | $657.10 / $557.50 / $645.68 / $5,717.24 | $655.44 / $555.95 / $644.04 / $5,710.48 | $652.13 / $552.84 / $640.75 / $5,696.95 | $666.20 / $566.06 / $654.72 / $5,754.43 | $665.37 / $565.28 / $653.90 / $5,751.05 | $663.72 / $563.73 / $652.26 / $5,744.29 |
| M-0008 grid pick monthly_K2_SOL, SOL | $677.93 / $495.49 / $1,151.02 / $1,131.88 | $664.39 / $483.43 / $1,133.62 / $1,114.64 | $677.60 / $495.19 / $1,150.59 / $1,131.46 | $664.64 / $483.65 / $1,133.94 / $1,114.96 | $662.97 / $482.17 / $1,131.80 / $1,112.84 | $661.31 / $480.69 / $1,129.67 / $1,110.73 | $657.99 / $477.73 / $1,125.40 / $1,106.49 | $672.11 / $490.31 / $1,143.54 / $1,124.48 | $671.28 / $489.57 / $1,142.48 / $1,123.42 | $669.62 / $488.09 / $1,140.34 / $1,121.30 |
| M-0008 grid pick monthly_K2_basket, basket | $653.86 / $546.27 / $959.70 / $945.87 | $640.45 / $533.74 / $943.79 / $930.06 | $653.53 / $545.96 / $959.32 / $945.48 | $640.76 / $534.03 / $944.16 / $930.43 | $639.12 / $532.50 / $942.21 / $928.50 | $637.48 / $530.97 / $940.27 / $926.57 | $634.21 / $527.91 / $936.38 / $922.71 | $648.13 / $540.91 / $952.90 / $939.11 | $647.31 / $540.15 / $951.93 / $938.15 | $645.67 / $538.62 / $949.99 / $936.22 |
| M-0008 grid pick monthly_K2_basket_btceth, basket_btceth | $655.93 / $572.44 / $863.34 / $5,338.68 | $642.47 / $559.67 / $848.17 / $5,286.82 | $655.60 / $572.13 / $862.97 / $5,337.41 | $642.81 / $559.99 / $848.57 / $5,288.10 | $641.17 / $558.43 / $846.72 / $5,281.77 | $639.53 / $556.87 / $844.87 / $5,275.45 | $636.25 / $553.76 / $841.18 / $5,262.81 | $650.19 / $566.99 / $856.88 / $5,316.55 | $649.37 / $566.21 / $855.95 / $5,313.39 | $647.73 / $564.66 / $854.11 / $5,307.06 |
| M-0008 grid pick monthly_K3_BTC, BTC | $634.82 / $570.60 / $1,068.57 / $4,832.15 | $621.41 / $557.72 / $1,051.57 / $4,783.97 | $634.50 / $570.29 / $1,068.16 / $4,830.98 | $621.87 / $558.16 / $1,052.15 / $4,785.62 | $620.25 / $556.61 / $1,050.10 / $4,779.81 | $618.64 / $555.06 / $1,048.05 / $4,773.99 | $615.40 / $551.95 / $1,043.95 / $4,762.36 | $629.16 / $565.16 / $1,061.39 / $4,811.79 | $628.35 / $564.38 / $1,060.36 / $4,808.88 | $626.73 / $562.83 / $1,058.31 / $4,803.07 |
| M-0008 grid pick monthly_K3_ETH, ETH | $668.61 / $569.09 / $660.76 / $5,723.44 | $655.18 / $556.46 / $647.39 / $5,668.91 | $668.28 / $568.78 / $660.43 / $5,722.09 | $655.39 / $556.66 / $647.61 / $5,669.78 | $653.74 / $555.11 / $645.96 / $5,663.07 | $652.08 / $553.56 / $644.32 / $5,656.36 | $648.78 / $550.45 / $641.03 / $5,642.95 | $662.82 / $563.65 / $655.01 / $5,699.96 | $662.00 / $562.87 / $654.19 / $5,696.61 | $660.35 / $561.32 / $652.54 / $5,689.90 |
| M-0008 grid pick monthly_K3_SOL, SOL | $678.80 / $494.61 / $1,168.37 / $1,146.17 | $665.25 / $482.56 / $1,150.83 / $1,128.81 | $678.47 / $494.32 / $1,167.94 / $1,145.74 | $665.50 / $482.79 / $1,151.15 / $1,129.13 | $663.84 / $481.31 / $1,149.00 / $1,127.00 | $662.18 / $479.83 / $1,146.85 / $1,124.87 | $658.85 / $476.87 / $1,142.54 / $1,120.61 | $672.98 / $489.44 / $1,160.84 / $1,138.71 | $672.15 / $488.70 / $1,159.76 / $1,137.65 | $670.49 / $487.22 / $1,157.61 / $1,135.52 |
| M-0008 grid pick monthly_K3_basket, basket | $657.00 / $544.75 / $966.33 / $951.38 | $643.56 / $532.24 / $950.35 / $935.53 | $656.67 / $544.45 / $965.94 / $950.99 | $643.87 / $532.52 / $950.73 / $935.90 | $642.23 / $531.00 / $948.77 / $933.96 | $640.59 / $529.47 / $946.82 / $932.03 | $637.31 / $526.41 / $942.92 / $928.15 | $651.25 / $539.40 / $959.50 / $944.60 | $650.43 / $538.64 / $958.53 / $943.64 | $648.79 / $537.11 / $956.58 / $941.70 |
| M-0008 grid pick monthly_K3_basket_btceth, basket_btceth | $651.71 / $569.84 / $864.67 / $5,277.79 | $638.29 / $557.09 / $849.48 / $5,226.44 | $651.39 / $569.53 / $864.30 / $5,276.54 | $638.63 / $557.41 / $849.88 / $5,227.70 | $637.00 / $555.86 / $848.03 / $5,221.44 | $635.36 / $554.31 / $846.18 / $5,215.18 | $632.09 / $551.20 / $842.49 / $5,202.65 | $645.99 / $564.40 / $858.20 / $5,255.88 | $645.17 / $563.63 / $857.27 / $5,252.75 | $643.54 / $562.07 / $855.43 / $5,246.48 |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Source: `backtests/2026-12-06-what-if-1-5-10/results.md`, "One-line results by method" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold. Full table: `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md`.

- What-if $1,000 (BTC, 6 locked grid picks, lowest to highest): 1y $613.19 to $628.13; 2.5y $557.72 to $567.40; 5y $1,046.33 to $1,051.57; 10y $4,783.97 to $5,118.15; B&H BTC: $501.81/$634.90/$933.32/$59,554.13
- What-if $1,000 (ETH, 6 locked grid picks, lowest to highest): 1y $642.00 to $660.89; 2.5y $553.03 to $562.21; 5y $643.19 to $647.39; 10y $5,668.91 to $6,643.79; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- What-if $1,000 (BTC+ETH, 6 locked grid picks, lowest to highest): 1y $627.59 to $644.51; 2.5y $556.66 to $564.29; 5y $845.83 to $849.48; 10y $5,226.44 to $5,880.97; B&H BTC+ETH: $481.49/$499.64/$638.52/$134,879.65

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0008.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the ten-year DCA study kept daily account-value files only for the named schedules (M1, M2, B1, B1u, B2, C0, C3); the day-and-hour grid cells have no daily equity file and no per-buy file in the locked folder (`backtests/lookback-2026/ten-year/dca/outputs/`).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` | spec file |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/PLAN-2026-12-04-1140-lookback.md` | listed in the catalog (prereg_path); spec file |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1233-DCA-PRIORS.md` | mentions 1 line(s): L7; e.g. “These are PRIORS, reported separately from the 24 grid picks that are selected on the first 70% of the five-ye” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1237-DCA-PRIORS-M1-M2.md` | mentions 1 line(s): L7; e.g. “M1 and M2 are PRIORS, reported with B1, B1u and B2, separate from the 24 grid picks selected on the first 70% ” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/dca/AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md` | mentions 4 line(s): L10, L18, L29, L32; e.g. “- the 24 grid picks selected on the first 70% of the five-year window (S × K × asset)” |
| 2026-12-04 | Study file | `backtests/lookback-2026/dca/NOTE-2026-12-04-C3-LABEL.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/lookback-2026/dca/PLAN-2026-12-04-1232-DCA.md` | mentions 1 line(s): L34; e.g. “lookback-2026/dca/: results.md, results.json, outputs/, charts (DCA lines on the overlay charts; a timing heat” |
| 2026-12-04 | Amendment / addendum | `backtests/lookback-2026/ten-year/dca/AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` | mentions 3 line(s): L35, L37, L38; e.g. “- Every non-control schedule (B1, B1u, B2, C0, random median, grid picks) is reported as Δ net $ and Δ% vs M1,” |
| 2026-12-04 12:32 | PREREG-LOG row | `backtests/PREREG-LOG.md#L145` | LOOKBACK DCA PLAN (descriptive, not a gate pass): biweekly/monthly × K=1,2,3 × 4 assets, 528 series; select timing on five-year first 70% only; holdout vs median and vs 1 (sha a393e42ad3e3) |
| 2026-12-04 12:32 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L146` | LOOKBACK DCA AMENDMENT 1: Researcher out-of-sample priors B1 (Fri 01:00 America/Denver q14d), B1u (Fri 08:00 UTC q14d), B2 (Mon 00:00 UTC + Fri 01:00 Denver, 2 buys / 14d (sha 6b5813cc47eb) |
| 2026-12-04 12:36 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L147` | LOOKBACK DCA AMENDMENT 2: named monthly priors M1 (1st of month 01:00 America/Denver) and M2 (1st and 15th 01:00 America/Denver, half each); no selection; Holm family is  (sha 50f47971e35e) |
| 2026-12-04 12:38 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L148` | LOOKBACK DCA AMENDMENT 3: M1 and M2 are the two CONTROLS; all other schedules (B1, B1u, B2, 70%-selected grid picks, C0/random) reported as delta net $ and delta % vs M1, (sha 2088eebc3848) |
| 2026-12-04 13:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L163` | LOOKBACK DCA NOTE: lump-sum buy-and-hold is labelled C3 (lump-sum B&H) as the formal third control alongside M1 and M2; labelling only, no numbers/rules/tests change; exi (sha 0498599389b3) |
| 2026-12-04 13:27 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L167` | LOOKBACK DCA AMENDMENT 4: ten-year window 2017-01-01..2027-01-01 (the Owner standing rule via Lead Brain 13:23); FIXED split 2024-01-01 17:00 UTC; controls M1, M2, C3 (lump-sum B&H (sha 86773ad80d79) |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/LEAD-BRAIN-NOTIFY.md` | spec file |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/make_report_dca.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/dca/results.json` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/dca/run_dca.py` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/make_report_dca10.py` |  |
| ~2026-12-04 23:14 | Results | `backtests/lookback-2026/ten-year/dca/results.md` | listed in the catalog (results_path); mentions 3 line(s): L541, L596, L635; e.g. “Grid picks (selected on block A) vs K-matched random on block B, Holm over 30:” |
| ~2026-12-04 23:14 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.log` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/controls_C3_M1_M2_ten_year_log.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_ETH.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_BTC.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_SOL.png` |  |
| ~2026-12-04 23:14 | Chart | `findings/recurring-buys/charts/heatmap_block_A_basket.png` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/dca/charts/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/dca/results.md` | mentions 2 line(s): L8, L719; e.g. “- Every other schedule (B1, B1u, B2, the 24 grid picks selected on block A only, and C0 / the random-day refer” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/lookback-2026/ten-year/dca/charts/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_ETH.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/dca/charts/heatmap_block_A_basket_btceth.png` |  |
| ~2026-12-04 23:15 | Chart | `backtests/lookback-2026/ten-year/dca/charts/overlay.png` |  |
| ~2026-12-04 23:15 | Results | `backtests/lookback-2026/ten-year/dca/results.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/lookback-2026/ten-year/dca/run_dca10.py` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/controls_C3_M1_M2_ten_year.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/dca-schedules-overlay.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/five-year-control-dca-overlay.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_BTC.png` | listed in the catalog (charts_path) |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_SOL.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/five-year-control-heatmap_basket.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/heatmap_block_A_ETH.png` |  |
| ~2026-12-04 23:15 | Chart | `findings/recurring-buys/charts/heatmap_block_A_basket_btceth.png` |  |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/dca/outputs/` | 120 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/lookback-2026/ten-year/dca/outputs/` | 245 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1-errata.md` | listed in the catalog (research_path) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block1.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:31 | Study file | `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md` | listed in the catalog (results_path); mentions 31 line(s): L90, L193, L194, L195, L196, L197 (+25 more); e.g. “## M-0008 day-and-hour grid (the 30 picks the locked run chose on Block A)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 4 line(s): L235, L614, L1052, L1259; e.g. “Five-year day-and-hour heatmaps (training stretch of that window only, not proof of a better day): [Bitcoin](f” |

Trail size: 52 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×5; Chart ×19; FINDINGS.md section ×1; Idea / reference note ×2; PREREG / plan ×2; PREREG-LOG row ×2; PREREG-LOG: amendment ×4; Results ×4; Study file ×9; Study folder (grouped) ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
