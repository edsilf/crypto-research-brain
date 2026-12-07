# What if I had started: round-2 variants (M-0019, M-0020, M-0021, M-0035, M-0036, M-0037, M-0040, M-0041)

**What-if table (M-0019/M-0020/M-0021/M-0035/M-0036/M-0037/M-0040/M-0041): what a starting $1,000 would be worth if started 1, 2.5, 5 and 10 years before Dec 6, 2026, after fees, next to plain buy-and-hold.**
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

**Active rules (round-2 engine):** fresh $1,000 book per window with the locked signals and the locked round-2 engine (`round2-2026-12/code/engine.py run_book`, Amendment-4 overrides), 27-coin universe (survivorship: 2026 coin list, eligibility point-in-time), 0.5% equity risk per trade, max 5 open, daily loss stop 2%, 'pf' cost row. Value is the book's equity marked at the latest close; positions still open at the end are marked and their exit-side fee is not deducted (open counts are listed under the table).

## Buy-and-hold (same dates)

| Buy-and-hold (same dates) | Buy at (bar open) | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| Bitcoin | 1y 2025-12-06 00:00 MST; 2.5y 2024-06-06 00:00 MDT; 5y 2021-12-06 00:00 MST; 10y 2016-12-06 00:00 MST | $501.81 | $634.90 | $933.32 | $59,554.13 |
| Ethereum | 1y 2025-12-06 00:00 MST; 2.5y 2024-06-06 00:00 MDT; 5y 2021-12-06 00:00 MST; 10y 2016-12-06 00:00 MST | $461.18 | $364.38 | $343.72 | $210,205.16 |
| Bitcoin+Ethereum (equal halves) | 1y 2025-12-06 00:00 MST; 2.5y 2024-06-06 00:00 MDT; 5y 2021-12-06 00:00 MST; 10y 2016-12-06 00:00 MST | $481.49 | $499.64 | $638.52 | $134,879.65 |

## Rules

| Rule | 1 yr: rule (Kraken-primary) | 1 yr: BTC buy-and-hold | 2.5 yr: rule (Kraken-primary) | 2.5 yr: BTC buy-and-hold | 5 yr: rule (Kraken-primary) | 5 yr: BTC buy-and-hold | 10 yr: rule (Kraken-primary) | 10 yr: BTC buy-and-hold | Trades 1y/2.5y/5y/10y |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| W-4h (M-0019) | $811.77 | $501.81 | $630.88 | $634.90 | $380.63 | $933.32 | $318.43 | $59,554.13 | 104/274/474/619 |
| W-1d (M-0020) | $967.16 | $501.81 | $924.52 | $634.90 | $944.61 | $933.32 | $916.09 | $59,554.13 | 26/53/84/115 |
| W-1w (M-0021) | $1,002.75 | $501.81 | $1,011.59 | $634.90 | $1,029.66 | $933.32 | $1,050.76 | $59,554.13 | 3/7/28/32 |
| F-4h (M-0035) | $421.27 | $501.81 | $148.73 | $634.90 | $38.74 | $933.32 | $33.08 | $59,554.13 | 272/687/1120/1427 |
| F-1d (M-0036) | $981.51 | $501.81 | $908.01 | $634.90 | $794.81 | $933.32 | $778.39 | $59,554.13 | 63/141/227/308 |
| F-1w (M-0037) | $986.50 | $501.81 | $992.49 | $634.90 | $978.67 | $933.32 | $975.34 | $59,554.13 | 6/16/25/34 |
| P-4h (M-0040) | $275.98 | $501.81 | $126.44 | $634.90 | $52.49 | $933.32 | $49.84 | $59,554.13 | 495/1169/1569/2115 |
| P-1d (M-0041) | $916.43 | $501.81 | $854.39 | $634.90 | $820.17 | $933.32 | $1,007.28 | $59,554.13 | 73/186/356/559 |

Positions still open at the end (1y/2.5y/5y/10y): F-1w: 1/1/1/1; P-4h: 3/0/0/0; P-1d: 3/3/3/3. Open-position exit fees at the valuation close: this book's end value does not deduct the exit-side fee on positions still open; those values are slightly high. Open counts are listed below.

Variant map: W = Winter phi (M-0019 4h, M-0020 1d, M-0021 1w); F = 61.8% retracement bounce (M-0035 4h, M-0036 1d, M-0037 1w); P = volume-and-range burst (M-0040 4h, M-0041 1d).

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
| F-1d, M-0036 | $1,053.15 / $1,039.45 / $979.63 / $1,019.57 | $981.51 / $908.01 / $794.81 / $778.39 | $1,051.41 / $1,036.25 / $975.13 / $1,013.70 | $983.56 / $911.50 / $799.61 / $784.69 | $974.86 / $895.51 / $777.11 / $755.34 | $966.17 / $879.51 / $754.60 / $725.98 | $948.77 / $847.53 / $709.60 / $667.26 | $1,022.71 / $983.47 / $900.87 / $916.81 | $1,018.36 / $975.47 / $889.62 / $902.13 | $1,009.66 / $959.48 / $867.12 / $872.77 |
| F-1w, M-0037 | $989.14 / $999.04 / $988.05 / $987.13 | $986.50 / $992.49 / $978.67 / $975.34 | $989.08 / $998.88 / $987.82 / $986.84 | $986.56 / $992.68 / $978.91 / $975.64 | $986.24 / $991.88 / $977.76 / $974.20 | $985.92 / $991.09 / $976.62 / $972.77 | $985.28 / $989.50 / $974.33 / $969.90 | $988.02 / $996.26 / $984.05 / $982.10 | $987.85 / $995.86 / $983.48 / $981.39 | $987.53 / $995.06 / $982.33 / $979.95 |
| F-4h, M-0035 | $956.10 / $1,030.06 / $1,035.31 / $1,472.10 | $421.27 / $148.73 / $38.74 / $33.08 | $943.14 / $1,008.67 / $1,011.07 / $1,437.02 | $437.70 / $174.61 / $65.66 / $68.79 | $372.90 / $67.67 / -$55.55* / -$106.62* | $308.10 / -$39.26* / -$176.75* / -$282.03* | $178.51 / -$253.12* / -$419.17* / -$632.86* | $729.30 / $655.80 / $611.09 / $858.15 | $696.90 / $602.33 / $550.49 / $770.45 | $632.10 / $495.40 / $429.28 / $595.03 |
| P-1d, M-0041 | $969.24 / $968.78 / $1,035.68 / $1,413.27 | $916.43 / $854.39 / $820.17 / $1,007.28 | $967.96 / $966.01 / $1,030.44 / $1,403.39 | $918.16 / $857.92 / $826.30 / $1,018.06 | $911.78 / $844.07 / $800.12 / $968.66 | $905.39 / $830.21 / $773.95 / $919.25 | $892.62 / $802.49 / $721.60 / $820.45 | $946.89 / $920.28 / $944.07 / $1,240.36 | $943.70 / $913.35 / $930.99 / $1,215.66 | $937.31 / $899.49 / $904.81 / $1,166.26 |
| P-4h, M-0040 | $784.18 / $1,144.43 / $951.20 / $1,497.45 | $275.98 / $126.44 / $52.49 / $49.84 | $771.90 / $1,119.77 / $929.32 / $1,462.12 | $293.32 / $157.69 / $75.95 / $84.12 | $231.97 / $34.35 / -$33.45* / -$92.55* | $170.61 / -$88.99* / -$142.86* / -$269.22* | $47.90 / -$335.68* / -$361.67* / -$622.55* | $569.43 / $712.74 / $568.28 / $879.12 | $538.75 / $651.06 / $513.58 / $790.79 | $477.39 / $527.72 / $404.17 / $614.12 |
| W-1d, M-0020 | $989.34 / $961.91 / $1,007.05 / $991.45 | $967.16 / $924.52 / $944.61 / $916.09 | $988.80 / $961.00 / $1,005.53 / $989.62 | $967.77 / $925.60 / $946.43 / $918.26 | $965.08 / $921.06 / $938.85 / $909.11 | $962.38 / $916.52 / $931.27 / $899.96 | $956.99 / $907.45 / $916.12 / $881.66 | $979.90 / $946.02 / $980.53 / $959.43 | $978.56 / $943.75 / $976.74 / $954.85 | $975.86 / $939.22 / $969.16 / $945.70 |
| W-1w, M-0021 | $1,003.40 / $1,013.38 / $1,038.36 / $1,060.91 | $1,002.75 / $1,011.59 / $1,029.66 / $1,050.76 | $1,003.39 / $1,013.34 / $1,038.15 / $1,060.67 | $1,002.76 / $1,011.66 / $1,029.92 / $1,051.05 | $1,002.68 / $1,011.44 / $1,028.86 / $1,049.81 | $1,002.60 / $1,011.22 / $1,027.81 / $1,048.58 | $1,002.44 / $1,010.79 / $1,025.70 / $1,046.11 | $1,003.12 / $1,012.63 / $1,034.67 / $1,056.60 | $1,003.08 / $1,012.52 / $1,034.14 / $1,055.98 | $1,003.00 / $1,012.30 / $1,033.09 / $1,054.75 |
| W-4h, M-0019 | $1,011.75 / $1,041.83 / $918.16 / $974.39 | $811.77 / $630.88 / $380.63 / $318.43 | $1,006.90 / $1,031.86 / $905.10 / $958.44 | $817.72 / $642.97 / $395.68 / $336.26 | $793.46 / $593.11 / $330.37 / $256.50 | $769.21 / $543.25 / $265.07 / $176.73 | $720.70 / $443.54 / $134.45 / $17.20 | $926.86 / $867.33 / $689.58 / $695.21 | $914.73 / $842.40 / $656.92 / $655.33 | $890.48 / $792.54 / $591.61 / $575.56 |
| M-0003 buy-and-hold, BTC | $514.22 / $648.42 / $949.33 / $60,059.83 | $501.81 / $634.90 / $933.32 / $59,554.13 | $513.92 / $648.09 / $948.94 / $60,047.62 | $502.24 / $635.37 / $933.87 / $59,571.48 | $500.74 / $633.73 / $931.93 / $59,510.44 | $499.24 / $632.10 / $930.00 / $59,449.39 | $496.25 / $628.84 / $926.13 / $59,327.31 | $508.98 / $642.71 / $942.56 / $59,846.17 | $508.23 / $641.89 / $941.60 / $59,815.65 | $506.73 / $640.26 / $939.66 / $59,754.61 |
| M-0003 buy-and-hold, ETH | $473.02 / $375.42 / $354.60 / $211,935.98 | $461.18 / $364.38 / $343.72 / $210,205.16 | $472.73 / $375.15 / $354.33 / $211,893.40 | $461.37 / $364.55 / $343.89 / $210,232.62 | $459.91 / $363.19 / $342.55 / $210,019.70 | $458.45 / $361.83 / $341.21 / $209,806.78 | $455.54 / $359.11 / $338.54 / $209,380.94 | $467.92 / $370.67 / $349.91 / $211,190.76 | $467.19 / $369.99 / $349.25 / $211,084.30 | $465.74 / $368.63 / $347.91 / $210,871.38 |
| M-0003 buy-and-hold, SOL | $459.81 / $356.58 / $327.98 / $1,491.30 | $448.04 / $345.66 / $317.29 / $1,471.13 | $459.52 / $356.31 / $327.72 / $1,490.81 | $448.26 / $345.86 / $317.49 / $1,471.50 | $446.82 / $344.52 / $316.18 / $1,469.03 | $445.37 / $343.18 / $314.86 / $1,466.55 | $442.49 / $340.50 / $312.24 / $1,461.60 | $454.76 / $351.89 / $323.39 / $1,482.64 | $454.03 / $351.22 / $322.73 / $1,481.40 | $452.59 / $349.88 / $321.42 / $1,478.93 |
| M-0003 buy-and-hold, basket | $482.35 / $460.14 / $543.97 / $1,088.45 | $470.34 / $448.31 / $531.44 / $1,071.47 | $482.06 / $459.85 / $543.66 / $1,088.03 | $470.62 / $448.59 / $531.75 / $1,071.87 | $469.15 / $447.15 / $530.22 / $1,069.80 | $467.69 / $445.70 / $528.69 / $1,067.72 | $464.76 / $442.82 / $525.64 / $1,063.58 | $477.22 / $455.09 / $538.62 / $1,081.19 | $476.49 / $454.37 / $537.86 / $1,080.16 | $475.02 / $452.92 / $536.33 / $1,078.09 |
| M-0003 buy-and-hold, basket_btceth | $493.62 / $511.92 / $651.96 / $135,997.90 | $481.49 / $499.64 / $638.52 / $134,879.65 | $493.32 / $511.62 / $651.64 / $135,970.51 | $481.80 / $499.96 / $638.88 / $134,902.05 | $480.32 / $498.46 / $637.24 / $134,765.07 | $478.85 / $496.97 / $635.61 / $134,628.09 | $475.89 / $493.98 / $632.34 / $134,354.12 | $488.45 / $506.69 / $646.24 / $135,518.47 | $487.71 / $505.94 / $645.42 / $135,449.98 | $486.23 / $504.44 / $643.79 / $135,313.00 |

Binance.US is a full ranked jurisdiction row, labelled "status per owner" (Dec 6, 2026 5:26 PM, the Owner via Lead Brain). Kraken stays the pass/fail venue. The Binance.US column is never used for selection or quoted as a gate.

\* A value below $0 means the fixed trade log's fees exceed the whole $1,000 book at that venue's rate; a live book would have stopped trading earlier and the later fills would not exist. The figure is the arithmetic result on the fixed log, not a simulation of that stop (not measured).
