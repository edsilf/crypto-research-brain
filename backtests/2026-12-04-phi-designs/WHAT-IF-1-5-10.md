# What if I had started: phi-designs (M-0022, M-0023, M-0024, M-0025)

**What-if table (M-0022/M-0023/M-0024/M-0025): what a starting $1,000 would be worth if started 1, 2.5, 5 and 10 years before Dec 6, 2026, after fees, next to plain buy-and-hold.**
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

These are the CX-* twins of the phi-designs variants, run with the winter-cycle code copy whose `phi_signals.py` and `phi_common.py` are byte-identical to `2026-12-04-phi-designs/code/` (same sha). The table is the same numbers as the CX rows in the winter-cycle file.

## Buy-and-hold (same dates)

| Buy-and-hold (same dates) | Buy at (bar open) | 1 year | 2.5 years | 5 years | 10 years |
|---|---|---:|---:|---:|---:|
| Bitcoin | 1y 2025-12-06 00:00 MST; 2.5y 2024-06-06 00:00 MDT; 5y 2021-12-06 00:00 MST; 10y 2016-12-06 00:00 MST | $501.81 | $634.90 | $933.32 | $59,554.13 |
| Ethereum | 1y 2025-12-06 00:00 MST; 2.5y 2024-06-06 00:00 MDT; 5y 2021-12-06 00:00 MST; 10y 2016-12-06 00:00 MST | $461.18 | $364.38 | $343.72 | $210,205.16 |
| Bitcoin+Ethereum (equal halves) | 1y 2025-12-06 00:00 MST; 2.5y 2024-06-06 00:00 MDT; 5y 2021-12-06 00:00 MST; 10y 2016-12-06 00:00 MST | $481.49 | $499.64 | $638.52 | $134,879.65 |

## Rules

| Rule | 1 yr: rule (Kraken-primary) | 1 yr: BTC buy-and-hold | 2.5 yr: rule (Kraken-primary) | 2.5 yr: BTC buy-and-hold | 5 yr: rule (Kraken-primary) | 5 yr: BTC buy-and-hold | 10 yr: rule (Kraken-primary) | 10 yr: BTC buy-and-hold | Trades 1y/2.5y/5y/10y |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| PHI-TIME-4h (M-0022) | $536.00 | $501.81 | $191.55 | $634.90 | $99.13 | $933.32 | $99.07 | $59,554.13 | 438/1041/1421/1675 |
| PHI-TIME-1d (M-0022) | $864.78 | $501.81 | $643.54 | $634.90 | $446.55 | $933.32 | $364.86 | $59,554.13 | 85/228/375/481 |
| PHI-SWING-4h-ST (M-0023) | $949.46 | $501.81 | $1,008.52 | $634.90 | $970.66 | $933.32 | $938.82 | $59,554.13 | 15/29/53/69 |
| PHI-SWING-4h-S (M-0023) | $861.21 | $501.81 | $702.98 | $634.90 | $531.53 | $933.32 | $428.38 | $59,554.13 | 94/221/370/503 |
| PHI-SWING-4h-T (M-0023) | $656.33 | $501.81 | $465.39 | $634.90 | $261.27 | $933.32 | $191.88 | $59,554.13 | 185/433/749/1017 |
| PHI-CONF-4h (M-0024) | $945.14 | $501.81 | $923.74 | $634.90 | $877.11 | $933.32 | $851.93 | $59,554.13 | 19/59/97/139 |
| PHI-NEST-4h (M-0025) | $942.99 | $501.81 | $863.98 | $634.90 | $788.85 | $933.32 | $797.20 | $59,554.13 | 19/46/91/126 |

Positions still open at the end (1y/2.5y/5y/10y): CX-PHI-TIME-4h: 2/2/0/0; CX-PHI-TIME-1d: 1/1/1/1. Open-position exit fees at the valuation close: this book's end value does not deduct the exit-side fee on positions still open; those values are slightly high. Open counts are listed below.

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
| CX-PHI-CONF-4h, M-0024 | $975.60 / $1,017.76 / $1,027.77 / $1,067.77 | $945.14 / $923.74 / $877.11 / $851.93 | $974.85 / $1,015.48 / $1,024.10 / $1,062.53 | $945.95 / $926.41 / $881.33 / $858.00 | $942.25 / $914.99 / $863.02 / $831.78 | $938.54 / $903.58 / $844.72 / $805.56 | $931.13 / $880.74 / $808.11 / $753.11 | $962.63 / $977.80 / $963.70 / $975.99 | $960.77 / $972.09 / $954.55 / $962.88 | $957.07 / $960.67 / $936.24 / $936.66 |
| CX-PHI-NEST-4h, M-0025 | $973.64 / $934.41 / $924.63 / $992.65 | $942.99 / $863.98 / $788.85 / $797.20 | $972.90 / $932.71 / $921.35 / $987.92 | $944.14 / $866.54 / $793.25 / $803.17 | $940.45 / $858.06 / $776.82 / $779.48 | $936.76 / $849.57 / $760.40 / $755.79 | $929.39 / $832.61 / $727.55 / $708.42 | $960.73 / $904.72 / $867.15 / $909.75 | $958.89 / $900.48 / $858.94 / $897.91 | $955.20 / $891.99 / $842.52 / $874.22 |
| CX-PHI-SWING-4h-S, M-0023 | $1,010.04 / $1,012.42 / $987.14 / $989.06 | $861.21 / $702.98 / $531.53 / $428.38 | $1,006.43 / $1,004.92 / $976.06 / $975.41 | $865.84 / $712.11 / $544.18 / $442.88 | $847.81 / $674.58 / $488.81 / $374.61 | $829.79 / $637.04 / $433.44 / $306.34 | $793.74 / $561.96 / $322.70 / $169.79 | $946.95 / $881.04 / $793.34 / $750.11 | $937.94 / $862.27 / $765.66 / $715.97 | $919.91 / $824.73 / $710.29 / $647.70 |
| CX-PHI-SWING-4h-ST, M-0023 | $973.51 / $1,058.61 / $1,058.37 / $1,049.67 | $949.46 / $1,008.52 / $970.66 / $938.82 | $972.92 / $1,057.39 / $1,056.25 / $1,046.98 | $950.12 / $1,010.00 / $973.29 / $941.97 | $947.19 / $1,003.92 / $962.65 / $928.50 | $944.27 / $997.84 / $952.01 / $915.04 | $938.42 / $985.69 / $930.74 / $888.12 | $963.28 / $1,037.34 / $1,021.15 / $1,002.55 | $961.81 / $1,034.30 / $1,015.83 / $995.82 | $958.89 / $1,028.23 / $1,005.19 / $982.35 |
| CX-PHI-SWING-4h-T, M-0023 | $905.26 / $989.06 / $922.72 / $1,074.15 | $656.33 / $465.39 / $261.27 / $191.88 | $899.24 / $976.39 / $906.68 / $1,052.69 | $664.26 / $482.06 / $280.96 / $215.50 | $634.13 / $418.68 / $200.74 / $108.17 | $604.01 / $355.31 / $120.52 / $0.84 | $543.75 / $228.56 / -$39.92* / -$213.83* | $799.82 / $767.25 / $641.95 / $698.49 | $784.76 / $735.56 / $601.84 / $644.83 | $754.64 / $672.18 / $521.62 / $537.49 |
| CX-PHI-TIME-1d, M-0022 | $992.96 / $936.10 / $849.29 / $859.06 | $864.78 / $643.54 / $446.55 / $364.86 | $989.85 / $929.04 / $839.55 / $847.06 | $868.66 / $653.64 / $459.42 / $379.02 | $853.13 / $618.34 / $410.69 / $319.01 | $837.59 / $583.03 / $361.96 / $259.01 | $806.52 / $512.42 / $264.49 / $139.00 | $938.58 / $812.53 / $678.73 / $649.04 | $930.81 / $794.87 / $654.36 / $619.04 | $915.27 / $759.57 / $605.63 / $559.03 |
| CX-PHI-TIME-4h, M-0022 | $1,078.12 / $973.98 / $1,074.49 / $1,368.48 | $536.00 / $191.55 / $99.13 / $99.07 | $1,065.00 / $955.04 / $1,050.77 / $1,337.55 | $553.58 / $216.31 / $125.98 / $131.36 | $488.01 / $121.60 / $7.41 / -$23.28* | $422.45 / $26.89 / -$111.15* / -$177.92* | $291.31 / -$162.53* / -$348.28* / -$487.19* | $848.63 / $642.50 / $659.51 / $827.24 | $815.85 / $595.14 / $600.23 / $749.92 | $750.28 / $500.44 / $481.67 / $595.28 |
| M-0003 buy-and-hold, BTC | $514.22 / $648.42 / $949.33 / $60,059.83 | $501.81 / $634.90 / $933.32 / $59,554.13 | $513.92 / $648.09 / $948.94 / $60,047.62 | $502.24 / $635.37 / $933.87 / $59,571.48 | $500.74 / $633.73 / $931.93 / $59,510.44 | $499.24 / $632.10 / $930.00 / $59,449.39 | $496.25 / $628.84 / $926.13 / $59,327.31 | $508.98 / $642.71 / $942.56 / $59,846.17 | $508.23 / $641.89 / $941.60 / $59,815.65 | $506.73 / $640.26 / $939.66 / $59,754.61 |
| M-0003 buy-and-hold, ETH | $473.02 / $375.42 / $354.60 / $211,935.98 | $461.18 / $364.38 / $343.72 / $210,205.16 | $472.73 / $375.15 / $354.33 / $211,893.40 | $461.37 / $364.55 / $343.89 / $210,232.62 | $459.91 / $363.19 / $342.55 / $210,019.70 | $458.45 / $361.83 / $341.21 / $209,806.78 | $455.54 / $359.11 / $338.54 / $209,380.94 | $467.92 / $370.67 / $349.91 / $211,190.76 | $467.19 / $369.99 / $349.25 / $211,084.30 | $465.74 / $368.63 / $347.91 / $210,871.38 |
| M-0003 buy-and-hold, SOL | $459.81 / $356.58 / $327.98 / $1,491.30 | $448.04 / $345.66 / $317.29 / $1,471.13 | $459.52 / $356.31 / $327.72 / $1,490.81 | $448.26 / $345.86 / $317.49 / $1,471.50 | $446.82 / $344.52 / $316.18 / $1,469.03 | $445.37 / $343.18 / $314.86 / $1,466.55 | $442.49 / $340.50 / $312.24 / $1,461.60 | $454.76 / $351.89 / $323.39 / $1,482.64 | $454.03 / $351.22 / $322.73 / $1,481.40 | $452.59 / $349.88 / $321.42 / $1,478.93 |
| M-0003 buy-and-hold, basket | $482.35 / $460.14 / $543.97 / $1,088.45 | $470.34 / $448.31 / $531.44 / $1,071.47 | $482.06 / $459.85 / $543.66 / $1,088.03 | $470.62 / $448.59 / $531.75 / $1,071.87 | $469.15 / $447.15 / $530.22 / $1,069.80 | $467.69 / $445.70 / $528.69 / $1,067.72 | $464.76 / $442.82 / $525.64 / $1,063.58 | $477.22 / $455.09 / $538.62 / $1,081.19 | $476.49 / $454.37 / $537.86 / $1,080.16 | $475.02 / $452.92 / $536.33 / $1,078.09 |
| M-0003 buy-and-hold, basket_btceth | $493.62 / $511.92 / $651.96 / $135,997.90 | $481.49 / $499.64 / $638.52 / $134,879.65 | $493.32 / $511.62 / $651.64 / $135,970.51 | $481.80 / $499.96 / $638.88 / $134,902.05 | $480.32 / $498.46 / $637.24 / $134,765.07 | $478.85 / $496.97 / $635.61 / $134,628.09 | $475.89 / $493.98 / $632.34 / $134,354.12 | $488.45 / $506.69 / $646.24 / $135,518.47 | $487.71 / $505.94 / $645.42 / $135,449.98 | $486.23 / $504.44 / $643.79 / $135,313.00 |

Binance.US is a full ranked jurisdiction row, labelled "status per owner" (Dec 6, 2026 5:26 PM, the Owner via Lead Brain). Kraken stays the pass/fail venue. The Binance.US column is never used for selection or quoted as a gate.

\* A value below $0 means the fixed trade log's fees exceed the whole $1,000 book at that venue's rate; a live book would have stopped trading earlier and the later fills would not exist. The figure is the arithmetic result on the fixed log, not a simulation of that stop (not measured).
