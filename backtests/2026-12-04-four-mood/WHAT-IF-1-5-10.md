# What if I had started: four-mood regime switching (M-0082)

**What-if table (M-0082): what a starting $1,000 would be worth if started 1, 2.5, 5 and 10 years before Dec 6, 2026, after fees, next to plain buy-and-hold.**
Written 2026-12-06 by the Crypto Backtester under the Owner's standing rule of 2026-12-06 15:50 MST, with the 2.5-year window added 2026-12-06 (the Owner via Lead Brain) (RULES.md, "What if I had started" view). Descriptive table, not a new test: no PREREG-LOG key rows, no p-values, no edge claim. The locked rules were re-simulated unchanged (see `backtests/2026-12-06-what-if-1-5-10/code/` and `results.md` there for the exact modules and the validation against the locked results). Locked results files and preregs are not edited.

## Exact dates (true trailing windows, not calendar years)
All four windows end at the same instant: **2026-12-06 16:00 MST** (close of the latest closed Coinbase 1-hour bar when the data was frozen; BTC, ETH and SOL end on the same bar).

| Window | Start (America/Denver) | End |
|---|---|---|
| 1 year | 2025-12-06 00:00 MST | 2026-12-06 16:00 MST |
| 2.5 years | 2024-06-06 00:00 MDT | 2026-12-06 16:00 MST |
| 5 years | 2021-12-06 00:00 MST | 2026-12-06 16:00 MST |
| 10 years | 2016-12-06 00:00 MST for Bitcoin and Ethereum; **2021-06-17 00:00 MDT for Solana and the 3-coin basket** (first full Denver day after Coinbase's first SOL-USD hourly bar; earlier SOL history is not in the data, so their "10 years" column starts then and is about 5.47 years) | 2026-12-06 16:00 MST |

Cost rule: the team's Kraken-primary pass/fail row (`backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md`): round trip = max(1.60% + measured Kraken spread for that coin, 0.70%), half charged on each fill (so a buy costs half and the final sale at the latest close costs the other half). This is the cost row each of these studies used as primary; it is not the 10 bps + slippage rule in the Backtester's standing instructions.

The **"rule" columns** in every table below use that Kraken-primary cost row (not the 10 bps + slippage rule, and not a venue fee-only figure).

Start value: **$1,000** in every cell. "Value" = what the book is worth if sold at the latest close, after all fees. Buy-and-hold = the whole $1,000 bought at the open of the first 1-hour bar at or after the window start and sold at the latest close (one Kraken round trip), same dates.

**Active rules:** FM-FULL, FM-CALM, FM-RANGE, FM-NERV on one coin or on the 3-coin basket, fresh $1,000 book per window, locked four-mood CODE LOCK v3 modules (`fm_engine`, `fm_params.BASE`, `fm_regime`, `fm_pipeline.run_fm`), cost row KRK_PF (the study's primary row). Value = last daily mark (positions still open at the end are marked; open counts listed under the table). Buy-and-hold is the same asset or basket.

## Buy-and-hold

| Buy-and-hold (same dates) | Buy at (bar open) | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| Bitcoin | 1y 2025-12-06 00:00 MST; 2.5y 2024-06-06 00:00 MDT; 5y 2021-12-06 00:00 MST; 10y 2016-12-06 00:00 MST | $501.81 | $634.90 | $933.32 | $59,554.13 |
| Ethereum | 1y 2025-12-06 00:00 MST; 2.5y 2024-06-06 00:00 MDT; 5y 2021-12-06 00:00 MST; 10y 2016-12-06 00:00 MST | $461.18 | $364.38 | $343.72 | $210,205.16 |
| Solana | 1y 2025-12-06 00:00 MST; 2.5y 2024-06-06 00:00 MDT; 5y 2021-12-06 00:00 MST; 10y 2021-06-17 00:00 MDT | $448.04 | $345.66 | $317.29 | $1,471.13 |
| 3-coin basket (BTC+ETH+SOL, equal thirds) | 1y 2025-12-06 00:00 MST; 2.5y 2024-06-06 00:00 MDT; 5y 2021-12-06 00:00 MST; 10y 2021-06-17 00:00 MDT | $470.34 | $448.31 | $531.44 | $1,071.47 |

## Members

### BTC

| Member | Asset | 1 yr: rule (Kraken-primary) | 1 yr: buy-and-hold | 2.5 yr: rule (Kraken-primary) | 2.5 yr: buy-and-hold | 5 yr: rule (Kraken-primary) | 5 yr: buy-and-hold | 10 yr: rule (Kraken-primary) | 10 yr: buy-and-hold | Trades 1y/2.5y/5y/10y |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FM-FULL | Bitcoin | $723.60 | $501.81 | $367.64 | $634.90 | $157.92 | $933.32 | $64.17 | $59,554.13 | trades 29/82/167/336 |
| FM-CALM | Bitcoin | $906.74 | $501.81 | $666.89 | $634.90 | $541.77 | $933.32 | $376.05 | $59,554.13 | trades 8/38/63/169 |
| FM-RANGE | Bitcoin | $758.03 | $501.81 | $548.68 | $634.90 | $275.65 | $933.32 | $118.83 | $59,554.13 | trades 21/44/102/178 |
| FM-NERV | Bitcoin | $985.46 | $501.81 | $944.04 | $634.90 | $943.79 | $933.32 | $904.47 | $59,554.13 | trades 4/10/20/43 |

### ETH

| Member | Asset | 1 yr: rule (Kraken-primary) | 1 yr: buy-and-hold | 2.5 yr: rule (Kraken-primary) | 2.5 yr: buy-and-hold | 5 yr: rule (Kraken-primary) | 5 yr: buy-and-hold | 10 yr: rule (Kraken-primary) | 10 yr: buy-and-hold | Trades 1y/2.5y/5y/10y |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FM-FULL | Ethereum | $743.63 | $461.18 | $529.58 | $364.38 | $253.42 | $343.72 | $122.57 | $210,205.16 | trades 28/73/166/340 |
| FM-CALM | Ethereum | $918.87 | $461.18 | $855.77 | $364.38 | $758.45 | $343.72 | $668.39 | $210,205.16 | trades 8/24/53/142 |
| FM-RANGE | Ethereum | $763.21 | $461.18 | $552.07 | $364.38 | $336.10 | $343.72 | $180.63 | $210,205.16 | trades 23/58/110/193 |
| FM-NERV | Ethereum | $979.34 | $461.18 | $979.34 | $364.38 | $964.95 | $343.72 | $933.13 | $210,205.16 | trades 4/4/12/33 |

### SOL

| Member | Asset | 1 yr: rule (Kraken-primary) | 1 yr: buy-and-hold | 2.5 yr: rule (Kraken-primary) | 2.5 yr: buy-and-hold | 5 yr: rule (Kraken-primary) | 5 yr: buy-and-hold | 10 yr: rule (Kraken-primary) | 10 yr: buy-and-hold | Trades 1y/2.5y/5y/10y |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FM-FULL | Solana | $658.15 | $448.04 | $432.29 | $345.66 | $263.06 | $317.29 | $229.36 | $1,471.13 | trades 39/100/181/199 |
| FM-CALM | Solana | $917.56 | $448.04 | $786.41 | $345.66 | $720.41 | $317.29 | $719.98 | $1,471.13 | trades 12/36/67/69 |
| FM-RANGE | Solana | $717.37 | $448.04 | $544.11 | $345.66 | $342.68 | $317.29 | $308.71 | $1,471.13 | trades 27/66/117/125 |
| FM-NERV | Solana | $996.48 | $448.04 | $991.06 | $345.66 | $977.30 | $317.29 | $974.29 | $1,471.13 | trades 4/6/14/15 |

### 3-coin basket

| Member | Asset | 1 yr: rule (Kraken-primary) | 1 yr: buy-and-hold | 2.5 yr: rule (Kraken-primary) | 2.5 yr: buy-and-hold | 5 yr: rule (Kraken-primary) | 5 yr: buy-and-hold | 10 yr: rule (Kraken-primary) | 10 yr: buy-and-hold | Trades 1y/2.5y/5y/10y |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FM-FULL | 3-coin basket | $594.21 | $470.34 | $307.98 | $448.31 | $97.19 | $531.44 | $28.52 | $1,071.47 | trades 89/215/436/766 |
| FM-CALM | 3-coin basket | $849.86 | $470.34 | $605.37 | $448.31 | $436.83 | $531.44 | $317.05 | $1,071.47 | trades 24/81/162/340 |
| FM-RANGE | 3-coin basket | $711.61 | $470.34 | $431.65 | $448.31 | $187.19 | $531.44 | $83.02 | $1,071.47 | trades 57/144/270/419 |
| FM-NERV | 3-coin basket | $969.79 | $470.34 | $933.24 | $448.31 | $907.36 | $531.44 | $835.51 | $1,071.47 | trades 12/20/46/91 |

Positions still open at the end (1y/2.5y/5y/10y): none. Open-position exit fees at the valuation close: this book's end value does not deduct the exit-side fee on positions still open; those values are slightly high. Open counts are listed below.

## Before fees, after fees and venues
Added 2026-12-06 under the Owner's fee-reporting rule (RULES.md, 2026-12-06 16:16 MST): each result is shown before fees and after fees, with the cheapest venues the Owner can use from the Owner's jurisdiction ranked by fee, each with its net result.

**Which cost the strategy / "rule" / "After fees" column uses.** The main tables above, and the "After fees (Kraken-primary)" column below, use the team's Kraken-primary pass/fail row: round trip = max(1.60% + measured Kraken spread for the coin, 0.70%), half charged on each fill (`backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md`). That is Kraken Pro's 0.80% taker fee plus the measured spread, not a fee-only column and not the standing 10 bps + slippage rule.

**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades-*.csv` in `backtests/2026-12-06-what-if-1-5-10/`; quantities, entries and exits do not change). Only the fee charged on each fill changes: value = team-rule value + the sum over fills of (team fee on that fill - venue fee × the fill's notional), with open positions handled as each table above defines its end value. **Before fees** = no fee and no spread. **Venue columns** = the venue's published taker fee at its lowest tier, on every fill (fills are all treated as market orders; maker rates are listed but not used), with no spread added, so a venue column shows the fee alone. Recomputation and monotonicity checks (net must fall or stay as the fee rises; the team rule rebuilt from the logs equals the engine values) are in `outputs/venue_validation.log`. Coin availability at each venue (for example SOL) was not checked venue by venue. Robinhood, Cash App, Strike and the Kraken app price by spread or markup, or cover Bitcoin only, so they are not in this fee ranking.

**Ranking.** Venues the Owner can use from the Owner's jurisdiction (confirmed on an official list as of the team's 2026-12-04 catalog) are ranked first, by rising taker fee. (Dec 6, 2026 5:26 PM, the Owner via Lead Brain) **Binance.US Advanced is a full ranked jurisdiction row**, labelled "status per owner" (venue status per owner). Kraken Pro stays the pass/fail venue (the "After fees (Kraken-primary)" column). The Binance.US column is never used for selection or quoted as a gate. Three further venues are cheaper than most of that list but **the Owner's jurisdiction is not confirmed** for them, so they are listed and flagged, not ranked. Fee pages and checksums: `references/2026-12-06-what-if-fee-pages/` (`FETCH-LOG.md`, `SHA256SUMS.txt`); fee rows that could not be read today say so in the Fee source column.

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

Values are what a starting $1,000 would be worth, **1 year / 2.5 years / 5 years / 10 years** (windows and exact dates as in the tables above; 2.5-year start is 2024-06-06 00:00 MDT; SOL and basket 10-year start 2021-06-17). The "After fees (Kraken-primary)" column is the same value as the "rule" column in the tables above.

| Strategy / asset | Before fees | After fees (Kraken-primary: 0.80% + measured spread) | Binance.US Advanced (0.020%) (status per owner) | Kraken Pro (0.800%) | Coinbase Advanced (0.900%) | Fidelity Crypto (1.000%) | Gemini ActiveTrader (1.200%) | OKX US (0.350%) [jurisdiction not confirmed] | Bitstamp USA (0.400%) [jurisdiction not confirmed] | Crypto.com Exchange (0.500%) [jurisdiction not confirmed] |
|---|---|---|---|---|---|---|---|---|---|---|
| FM-CALM, BASKET | $966.44 / $922.52 / $967.51 / $1,425.03 | $849.86 / $605.37 / $436.83 / $317.05 | $963.59 / $914.79 / $954.56 / $1,398.05 | $852.49 / $613.34 / $449.50 / $345.70 | $838.24 / $574.69 / $384.75 / $210.79 | $824.00 / $536.04 / $320.00 / $75.87 | $795.51 / $458.74 / $190.49 / -$193.96* | $916.59 / $787.25 / $740.88 / $952.82 | $909.46 / $767.93 / $708.51 / $885.37 | $895.22 / $729.28 / $643.75 / $750.45 |
| FM-CALM, BTC | $980.66 / $939.61 / $931.28 / $1,202.44 | $906.74 / $666.89 / $541.77 / $376.05 | $978.88 / $933.02 / $921.88 / $1,182.49 | $909.28 / $676.24 / $555.13 / $404.39 | $900.36 / $643.32 / $508.11 / $304.64 | $891.43 / $610.40 / $461.09 / $204.88 | $873.59 / $544.56 / $367.06 / $5.37 | $949.43 / $824.38 / $766.72 / $853.29 | $944.97 / $807.92 / $743.21 / $803.42 | $936.05 / $775.00 / $696.19 / $703.66 |
| FM-CALM, ETH | $978.20 / $991.35 / $1,033.47 / $1,259.89 | $918.87 / $855.77 / $758.45 / $668.39 | $976.74 / $988.02 / $1,026.70 / $1,245.34 | $919.81 / $857.92 / $762.81 / $677.78 | $912.51 / $841.24 / $728.98 / $605.02 | $905.21 / $824.56 / $695.15 / $532.25 | $890.61 / $791.20 / $627.48 / $386.72 | $952.65 / $932.98 / $915.05 / $1,005.22 | $949.00 / $924.64 / $898.14 / $968.83 | $941.71 / $907.96 / $864.31 / $896.07 |
| FM-CALM, SOL | $986.05 / $937.36 / $964.23 / $964.49 | $917.56 / $786.41 / $720.41 / $719.98 | $984.37 / $933.66 / $958.25 / $958.49 | $918.82 / $789.17 / $724.87 / $724.45 | $910.41 / $770.65 / $694.95 / $694.45 | $902.01 / $752.12 / $665.03 / $664.44 | $885.20 / $715.08 / $605.19 / $604.43 | $956.64 / $872.53 / $859.51 / $859.47 | $952.44 / $863.27 / $844.55 / $844.47 | $944.03 / $844.74 / $814.63 / $814.47 |
| FM-FULL, BASKET | $955.33 / $957.60 / $915.76 / $1,260.88 | $594.21 / $307.98 / $97.19 / $28.52 | $946.51 / $941.73 / $895.78 / $1,230.86 | $602.35 / $322.74 / $116.38 / $59.94 | $558.23 / $243.38 / $16.46 / -$90.17* | $514.11 / $164.02 / -$83.46* / -$240.29* | $425.86 / $5.31 / -$283.31* / -$540.52* | $800.90 / $679.85 / $566.03 / $735.47 | $778.84 / $640.17 / $516.07 / $660.41 | $734.72 / $560.81 / $416.15 / $510.30 |
| FM-FULL, BTC | $978.39 / $903.12 / $929.71 / $1,186.87 | $723.60 / $367.64 / $157.92 / $64.17 | $972.24 / $890.19 / $911.08 / $1,159.76 | $732.34 / $386.00 / $184.39 / $102.68 | $701.58 / $321.37 / $91.22 / -$32.85* | $670.83 / $256.73 / -$1.94* / -$168.37* | $609.31 / $127.45 / -$188.28* / -$439.42* | $870.74 / $676.88 / $603.63 / $712.53 | $855.37 / $644.56 / $557.05 / $644.77 | $824.61 / $579.92 / $463.89 / $509.25 |
| FM-FULL, ETH | $962.16 / $996.54 / $985.09 / $1,232.68 | $743.63 / $529.58 / $253.42 / $122.57 | $956.78 / $985.05 / $967.08 / $1,205.37 | $747.10 / $536.99 / $265.03 / $140.19 | $720.21 / $479.55 / $175.03 / $3.63 | $693.33 / $422.10 / $85.02 / -$132.93* | $639.56 / $307.22 / -$94.99* / -$406.06* | $868.07 / $795.48 / $670.06 / $754.71 | $854.63 / $766.76 / $625.06 / $686.43 | $827.74 / $709.32 / $535.05 / $549.87 |
| FM-FULL, SOL | $914.48 / $901.68 / $881.62 / $836.02 | $658.15 / $432.29 / $263.06 / $229.36 | $908.19 / $890.16 / $866.44 / $821.13 | $662.84 / $440.89 / $274.39 / $240.47 | $631.39 / $383.29 / $198.48 / $166.02 | $599.94 / $325.69 / $122.58 / $91.58 | $537.03 / $210.49 / -$29.23* / -$57.31* | $804.39 / $700.08 / $615.96 / $575.47 | $788.66 / $671.28 / $578.00 / $538.24 | $757.21 / $613.68 / $502.10 / $463.80 |
| FM-NERV, BASKET | $1,000.12 / $980.12 / $1,008.13 / $1,011.31 | $969.79 / $933.24 / $907.36 / $835.51 | $999.38 / $978.98 / $1,005.68 / $1,007.03 | $970.49 / $934.48 / $909.97 / $840.12 | $966.79 / $928.78 / $897.70 / $818.72 | $963.08 / $923.07 / $885.43 / $797.32 | $955.68 / $911.66 / $860.89 / $754.52 | $987.16 / $960.15 / $965.19 / $936.41 | $985.31 / $957.30 / $959.05 / $925.71 | $981.60 / $951.60 / $946.78 / $904.31 |
| FM-NERV, BTC | $1,000.41 / $978.79 / $1,018.47 / $1,024.82 | $985.46 / $944.04 / $943.79 / $904.47 | $1,000.05 / $977.95 / $1,016.67 / $1,021.92 | $985.98 / $945.24 / $946.35 / $908.60 | $984.17 / $941.04 / $937.34 / $894.07 | $982.37 / $936.85 / $928.33 / $879.55 | $978.76 / $928.46 / $910.30 / $850.49 | $994.10 / $964.11 / $986.92 / $973.97 | $993.19 / $962.01 / $982.41 / $966.71 | $991.39 / $957.82 / $973.40 / $952.18 |
| FM-NERV, ETH | $989.36 / $989.36 / $995.58 / $998.10 | $979.34 / $979.34 / $964.95 / $933.13 | $989.11 / $989.11 / $994.83 / $996.50 | $979.50 / $979.50 / $965.44 / $934.16 | $978.27 / $978.27 / $961.67 / $926.17 | $977.03 / $977.03 / $957.90 / $918.18 | $974.57 / $974.57 / $950.36 / $902.19 | $985.05 / $985.05 / $982.39 / $970.13 | $984.43 / $984.43 / $980.51 / $966.13 | $983.20 / $983.20 / $976.74 / $958.14 |
| FM-NERV, SOL | $1,007.04 / $1,004.19 / $999.90 / $997.93 | $996.48 / $991.06 / $977.30 / $974.29 | $1,006.78 / $1,003.87 / $999.34 / $997.35 | $996.67 / $991.30 / $977.72 / $974.73 | $995.37 / $989.69 / $974.94 / $971.83 | $994.08 / $988.08 / $972.17 / $968.93 | $991.48 / $984.85 / $966.63 / $963.13 | $1,002.50 / $998.55 / $990.19 / $987.78 | $1,001.86 / $997.74 / $988.81 / $986.33 | $1,000.56 / $996.13 / $986.03 / $983.43 |
| FM-RANGE, BASKET | $978.39 / $965.81 / $879.16 / $914.13 | $711.61 / $431.65 / $187.19 / $83.02 | $971.87 / $952.75 / $862.26 / $893.86 | $717.48 / $443.32 / $203.48 / $103.24 | $684.87 / $378.01 / $119.02 / $1.87 | $652.25 / $312.70 / $34.56 / -$99.49* | $587.03 / $182.08 / -$134.36* / -$302.21* | $864.24 / $737.22 / $583.55 / $559.36 | $847.94 / $704.57 / $541.32 / $508.68 | $815.32 / $639.26 / $456.86 / $407.32 |
| FM-RANGE, BTC | $984.29 / $967.25 / $923.89 / $911.78 | $758.03 / $548.68 / $275.65 / $118.83 | $978.83 / $957.14 / $908.24 / $892.63 | $765.79 / $563.04 / $297.88 / $146.02 | $738.47 / $512.51 / $219.63 / $50.30 | $711.16 / $461.98 / $141.38 / -$45.41* | $656.53 / $360.93 / -$15.12* / -$236.85* | $888.70 / $790.40 / $650.01 / $576.76 | $875.04 / $765.14 / $610.88 / $528.90 | $847.73 / $714.61 / $532.63 / $433.18 |
| FM-RANGE, ETH | $973.17 / $986.35 / $960.42 / $1,013.16 | $763.21 / $552.07 / $336.10 / $180.63 | $968.00 / $975.66 / $945.06 / $992.68 | $766.55 / $558.96 / $346.01 / $193.84 | $740.72 / $505.53 / $269.21 / $91.42 | $714.89 / $452.11 / $192.40 / -$10.99* | $663.23 / $345.26 / $38.80 / -$215.82* | $882.77 / $799.36 / $691.62 / $654.71 | $869.86 / $772.65 / $653.22 / $603.50 | $844.03 / $719.23 / $576.41 / $501.08 |
| FM-RANGE, SOL | $946.62 / $956.10 / $861.11 / $843.33 | $717.37 / $544.11 / $342.68 / $308.71 | $940.99 / $945.98 / $848.39 / $830.21 | $721.57 / $551.65 / $352.17 / $318.49 | $693.43 / $501.10 / $288.55 / $252.89 | $665.30 / $450.54 / $224.93 / $187.28 | $609.04 / $349.43 / $97.70 / $56.07 | $848.16 / $779.15 / $638.45 / $613.72 | $834.09 / $753.87 / $606.64 / $580.91 | $805.96 / $703.32 / $543.02 / $515.31 |
| M-0003 buy-and-hold, BTC | $514.22 / $648.42 / $949.33 / $60,059.83 | $501.81 / $634.90 / $933.32 / $59,554.13 | $513.92 / $648.09 / $948.94 / $60,047.62 | $502.24 / $635.37 / $933.87 / $59,571.48 | $500.74 / $633.73 / $931.93 / $59,510.44 | $499.24 / $632.10 / $930.00 / $59,449.39 | $496.25 / $628.84 / $926.13 / $59,327.31 | $508.98 / $642.71 / $942.56 / $59,846.17 | $508.23 / $641.89 / $941.60 / $59,815.65 | $506.73 / $640.26 / $939.66 / $59,754.61 |
| M-0003 buy-and-hold, ETH | $473.02 / $375.42 / $354.60 / $211,935.98 | $461.18 / $364.38 / $343.72 / $210,205.16 | $472.73 / $375.15 / $354.33 / $211,893.40 | $461.37 / $364.55 / $343.89 / $210,232.62 | $459.91 / $363.19 / $342.55 / $210,019.70 | $458.45 / $361.83 / $341.21 / $209,806.78 | $455.54 / $359.11 / $338.54 / $209,380.94 | $467.92 / $370.67 / $349.91 / $211,190.76 | $467.19 / $369.99 / $349.25 / $211,084.30 | $465.74 / $368.63 / $347.91 / $210,871.38 |
| M-0003 buy-and-hold, SOL | $459.81 / $356.58 / $327.98 / $1,491.30 | $448.04 / $345.66 / $317.29 / $1,471.13 | $459.52 / $356.31 / $327.72 / $1,490.81 | $448.26 / $345.86 / $317.49 / $1,471.50 | $446.82 / $344.52 / $316.18 / $1,469.03 | $445.37 / $343.18 / $314.86 / $1,466.55 | $442.49 / $340.50 / $312.24 / $1,461.60 | $454.76 / $351.89 / $323.39 / $1,482.64 | $454.03 / $351.22 / $322.73 / $1,481.40 | $452.59 / $349.88 / $321.42 / $1,478.93 |
| M-0003 buy-and-hold, basket | $482.35 / $460.14 / $543.97 / $1,088.45 | $470.34 / $448.31 / $531.44 / $1,071.47 | $482.06 / $459.85 / $543.66 / $1,088.03 | $470.62 / $448.59 / $531.75 / $1,071.87 | $469.15 / $447.15 / $530.22 / $1,069.80 | $467.69 / $445.70 / $528.69 / $1,067.72 | $464.76 / $442.82 / $525.64 / $1,063.58 | $477.22 / $455.09 / $538.62 / $1,081.19 | $476.49 / $454.37 / $537.86 / $1,080.16 | $475.02 / $452.92 / $536.33 / $1,078.09 |
| M-0003 buy-and-hold, basket_btceth | $493.62 / $511.92 / $651.96 / $135,997.90 | $481.49 / $499.64 / $638.52 / $134,879.65 | $493.32 / $511.62 / $651.64 / $135,970.51 | $481.80 / $499.96 / $638.88 / $134,902.05 | $480.32 / $498.46 / $637.24 / $134,765.07 | $478.85 / $496.97 / $635.61 / $134,628.09 | $475.89 / $493.98 / $632.34 / $134,354.12 | $488.45 / $506.69 / $646.24 / $135,518.47 | $487.71 / $505.94 / $645.42 / $135,449.98 | $486.23 / $504.44 / $643.79 / $135,313.00 |

Binance.US is a full ranked jurisdiction row, labelled "status per owner" (Dec 6, 2026 5:26 PM, the Owner via Lead Brain). Kraken stays the pass/fail venue. The Binance.US column is never used for selection or quoted as a gate.

\* A value below $0 means the fixed trade log's fees exceed the whole $1,000 book at that venue's rate; a live book would have stopped trading earlier and the later fills would not exist. The figure is the arithmetic result on the fixed log, not a simulation of that stop (not measured).
