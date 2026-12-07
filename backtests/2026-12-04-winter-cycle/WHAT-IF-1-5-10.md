# What if I had started: WINTER-CYCLE (M-0026) and its phi twins

**What-if table (M-0026/M-0022/M-0023/M-0024/M-0025): what a starting $1,000 would be worth if started 1, 2.5, 5 and 10 years before Dec 6, 2026, after fees, next to plain buy-and-hold.**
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
| WC-1d-200-PHI-HALF (M-0026) | $909.69 | $501.81 | $865.38 | $634.90 | $824.71 | $933.32 | $849.24 | $59,554.13 | 21/41/59/103 |
| WC-1d-200-PHI-FULL (M-0026) | $887.84 | $501.81 | $903.80 | $634.90 | $865.02 | $933.32 | $873.91 | $59,554.13 | 23/46/65/113 |
| WC-1d-200-STRONG-HALF (M-0026) | $595.38 | $501.81 | $249.54 | $634.90 | $145.41 | $933.32 | $185.35 | $59,554.13 | 212/532/814/1088 |
| WC-1d-200-PV-HALF (M-0026) | $989.60 | $501.81 | $1,012.19 | $634.90 | $1,005.47 | $933.32 | $991.24 | $59,554.13 | 2/5/6/9 |
| WC-1d-200-AMP-HALF (M-0026) | $951.69 | $501.81 | $901.84 | $634.90 | $900.64 | $933.32 | $911.22 | $59,554.13 | 8/18/29/44 |
| WC-1d-MULTI-HALF (M-0026) | $1,000.00 | $501.81 | $1,000.00 | $634.90 | $997.68 | $933.32 | $997.68 | $59,554.13 | 0/0/1/1 |
| CX-PHI-TIME-4h (M-0022) | $536.00 | $501.81 | $191.55 | $634.90 | $99.13 | $933.32 | $99.07 | $59,554.13 | 438/1041/1421/1675 |
| CX-PHI-TIME-1d (M-0022) | $864.78 | $501.81 | $643.54 | $634.90 | $446.55 | $933.32 | $364.86 | $59,554.13 | 85/228/375/481 |
| CX-PHI-SWING-4h-ST (M-0023) | $949.46 | $501.81 | $1,008.52 | $634.90 | $970.66 | $933.32 | $938.82 | $59,554.13 | 15/29/53/69 |
| CX-PHI-SWING-4h-S (M-0023) | $861.21 | $501.81 | $702.98 | $634.90 | $531.53 | $933.32 | $428.38 | $59,554.13 | 94/221/370/503 |
| CX-PHI-SWING-4h-T (M-0023) | $656.33 | $501.81 | $465.39 | $634.90 | $261.27 | $933.32 | $191.88 | $59,554.13 | 185/433/749/1017 |
| CX-PHI-CONF-4h (M-0024) | $945.14 | $501.81 | $923.74 | $634.90 | $877.11 | $933.32 | $851.93 | $59,554.13 | 19/59/97/139 |
| CX-PHI-NEST-4h (M-0025) | $942.99 | $501.81 | $863.98 | $634.90 | $788.85 | $933.32 | $797.20 | $59,554.13 | 19/46/91/126 |

Positions still open at the end (1y/2.5y/5y/10y): WC-1d-200-STRONG-HALF: 2/2/2/2; CX-PHI-TIME-4h: 2/2/0/0; CX-PHI-TIME-1d: 1/1/1/1. Open-position exit fees at the valuation close: this book's end value does not deduct the exit-side fee on positions still open; those values are slightly high. Open counts are listed below.

Map: WC-* = Winter cycle rules (M-0026). CX-* are the phi-designs variants run through the winter-cycle code copy (`phi_signals.py` is byte-identical in both folders, sha d3219df6): CX-PHI-TIME = M-0022, CX-PHI-SWING = M-0023, CX-PHI-CONF = M-0024, CX-PHI-NEST = M-0025.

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
| WC-1d-200-AMP-HALF, M-0026 | $964.10 / $929.39 / $946.47 / $982.59 | $951.69 / $901.84 / $900.64 / $911.22 | $963.79 / $928.71 / $945.36 / $980.86 | $951.85 / $902.47 / $901.87 / $913.09 | $950.32 / $899.11 / $896.29 / $904.40 | $948.79 / $895.74 / $890.72 / $895.71 | $945.73 / $889.01 / $879.57 / $878.34 | $958.74 / $917.61 / $926.96 / $952.18 | $957.98 / $915.93 / $924.17 / $947.84 | $956.44 / $912.56 / $918.60 / $939.15 |
| WC-1d-200-PHI-FULL, M-0026 | $922.29 / $979.89 / $968.63 / $1,058.88 | $887.84 / $903.80 / $865.02 / $873.91 | $921.43 / $978.02 / $966.09 / $1,054.37 | $888.15 / $905.32 / $867.02 / $878.59 | $883.89 / $896.00 / $854.32 / $856.06 | $879.62 / $886.67 / $841.62 / $833.52 | $871.09 / $868.03 / $816.22 / $788.45 | $907.35 / $947.26 / $924.18 / $980.00 | $905.22 / $942.60 / $917.83 / $968.73 | $900.95 / $933.28 / $905.13 / $946.20 |
| WC-1d-200-PHI-HALF, M-0026 | $941.57 / $928.41 / $913.67 / $1,014.92 | $909.69 / $865.38 / $824.71 / $849.24 | $940.77 / $926.86 / $911.49 / $1,010.89 | $909.91 / $866.57 / $826.38 / $853.41 | $905.95 / $858.85 / $815.46 / $833.22 | $901.99 / $851.12 / $804.55 / $813.03 | $894.08 / $835.66 / $782.73 / $772.65 | $927.72 / $901.36 / $875.48 / $944.26 | $925.74 / $897.49 / $870.02 / $934.17 | $921.78 / $889.76 / $859.11 / $913.98 |
| WC-1d-200-PV-HALF, M-0026 | $992.77 / $1,020.66 / $1,015.53 / $1,006.15 | $989.60 / $1,012.19 / $1,005.47 / $991.24 | $992.69 / $1,020.46 / $1,015.28 / $1,005.79 | $989.63 / $1,012.37 / $1,005.73 / $991.79 | $989.24 / $1,011.34 / $1,004.51 / $989.99 | $988.85 / $1,010.30 / $1,003.28 / $988.19 | $988.06 / $1,008.23 / $1,000.84 / $984.60 | $991.39 / $1,017.04 / $1,011.24 / $999.87 | $991.20 / $1,016.52 / $1,010.63 / $998.97 | $990.81 / $1,015.48 / $1,009.41 / $997.17 |
| WC-1d-200-STRONG-HALF, M-0026 | $882.40 / $728.81 / $790.66 / $1,516.05 | $595.38 / $249.54 / $145.41 / $185.35 | $875.49 / $717.25 / $774.98 / $1,483.65 | $605.83 / $266.49 / $163.41 / $220.05 | $571.25 / $208.70 / $85.00 / $58.05 | $536.68 / $150.91 / $6.60 / -$103.95* | $467.54 / $35.33 / -$150.21* / -$427.96* | $761.40 / $526.55 / $516.24 / $949.05 | $744.11 / $497.65 / $477.04 / $868.05 | $709.54 / $439.86 / $398.63 / $706.05 |
| WC-1d-MULTI-HALF, M-0026 | $1,000.00 / $1,000.00 / $999.36 / $999.36 | $1,000.00 / $1,000.00 / $997.68 / $997.68 | $1,000.00 / $1,000.00 / $999.32 / $999.32 | $1,000.00 / $1,000.00 / $997.76 / $997.76 | $1,000.00 / $1,000.00 / $997.56 / $997.56 | $1,000.00 / $1,000.00 / $997.36 / $997.36 | $1,000.00 / $1,000.00 / $996.96 / $996.96 | $1,000.00 / $1,000.00 / $998.66 / $998.66 | $1,000.00 / $1,000.00 / $998.56 / $998.56 | $1,000.00 / $1,000.00 / $998.36 / $998.36 |
| M-0003 buy-and-hold, BTC | $514.22 / $648.42 / $949.33 / $60,059.83 | $501.81 / $634.90 / $933.32 / $59,554.13 | $513.92 / $648.09 / $948.94 / $60,047.62 | $502.24 / $635.37 / $933.87 / $59,571.48 | $500.74 / $633.73 / $931.93 / $59,510.44 | $499.24 / $632.10 / $930.00 / $59,449.39 | $496.25 / $628.84 / $926.13 / $59,327.31 | $508.98 / $642.71 / $942.56 / $59,846.17 | $508.23 / $641.89 / $941.60 / $59,815.65 | $506.73 / $640.26 / $939.66 / $59,754.61 |
| M-0003 buy-and-hold, ETH | $473.02 / $375.42 / $354.60 / $211,935.98 | $461.18 / $364.38 / $343.72 / $210,205.16 | $472.73 / $375.15 / $354.33 / $211,893.40 | $461.37 / $364.55 / $343.89 / $210,232.62 | $459.91 / $363.19 / $342.55 / $210,019.70 | $458.45 / $361.83 / $341.21 / $209,806.78 | $455.54 / $359.11 / $338.54 / $209,380.94 | $467.92 / $370.67 / $349.91 / $211,190.76 | $467.19 / $369.99 / $349.25 / $211,084.30 | $465.74 / $368.63 / $347.91 / $210,871.38 |
| M-0003 buy-and-hold, SOL | $459.81 / $356.58 / $327.98 / $1,491.30 | $448.04 / $345.66 / $317.29 / $1,471.13 | $459.52 / $356.31 / $327.72 / $1,490.81 | $448.26 / $345.86 / $317.49 / $1,471.50 | $446.82 / $344.52 / $316.18 / $1,469.03 | $445.37 / $343.18 / $314.86 / $1,466.55 | $442.49 / $340.50 / $312.24 / $1,461.60 | $454.76 / $351.89 / $323.39 / $1,482.64 | $454.03 / $351.22 / $322.73 / $1,481.40 | $452.59 / $349.88 / $321.42 / $1,478.93 |
| M-0003 buy-and-hold, basket | $482.35 / $460.14 / $543.97 / $1,088.45 | $470.34 / $448.31 / $531.44 / $1,071.47 | $482.06 / $459.85 / $543.66 / $1,088.03 | $470.62 / $448.59 / $531.75 / $1,071.87 | $469.15 / $447.15 / $530.22 / $1,069.80 | $467.69 / $445.70 / $528.69 / $1,067.72 | $464.76 / $442.82 / $525.64 / $1,063.58 | $477.22 / $455.09 / $538.62 / $1,081.19 | $476.49 / $454.37 / $537.86 / $1,080.16 | $475.02 / $452.92 / $536.33 / $1,078.09 |
| M-0003 buy-and-hold, basket_btceth | $493.62 / $511.92 / $651.96 / $135,997.90 | $481.49 / $499.64 / $638.52 / $134,879.65 | $493.32 / $511.62 / $651.64 / $135,970.51 | $481.80 / $499.96 / $638.88 / $134,902.05 | $480.32 / $498.46 / $637.24 / $134,765.07 | $478.85 / $496.97 / $635.61 / $134,628.09 | $475.89 / $493.98 / $632.34 / $134,354.12 | $488.45 / $506.69 / $646.24 / $135,518.47 | $487.71 / $505.94 / $645.42 / $135,449.98 | $486.23 / $504.44 / $643.79 / $135,313.00 |

Binance.US is a full ranked jurisdiction row, labelled "status per owner" (Dec 6, 2026 5:26 PM, the Owner via Lead Brain). Kraken stays the pass/fail venue. The Binance.US column is never used for selection or quoted as a gate.

\* A value below $0 means the fixed trade log's fees exceed the whole $1,000 book at that venue's rate; a live book would have stopped trading earlier and the later fills would not exist. The figure is the arithmetic result on the fixed log, not a simulation of that stop (not measured).
