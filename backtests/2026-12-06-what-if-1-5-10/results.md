# What if I had started: 1, 2.5, 5 and 10 year tables for the finished methods (backfill, 2026-12-06)

**Folder name.** This folder is still named `backtests/2026-12-06-what-if-1-5-10/` because the Owner asked that the name stay unchanged. The tables in it cover **1, 2.5, 5 and 10 year** trailing windows.

Written by the Crypto Backtester on 2026-12-06 (America/Denver) under the Owner's standing rule of 2026-12-06 15:50 MST (RULES.md, "What if I had started" view). These are descriptive tables, not new tests: no PREREG-LOG key rows, no p-values, no edge claims. Locked results files and preregistrations were not edited; each study got a new `WHAT-IF-1-5-10.md` beside its results.

## What is measured
For each finished method that has runnable locked rules, the locked rules were re-simulated unchanged over four true trailing windows, each starting with **$1,000** and ending at the latest closed Coinbase 1-hour bar (**2026-12-06 16:00 MST**): 1 year from 2025-12-06 00:00 MST, 2.5 years from 2024-06-06 00:00 MDT, 5 years from 2021-12-06 00:00 MST, 10 years from 2016-12-06 00:00 MST. Solana and the 3-coin basket have no Coinbase bars before 2021-06-17, so their "10 years" column starts 2021-06-17 00:00 MDT (about 5.47 years); this is stated in each table. Each table sits next to plain buy-and-hold (lump sum, same dates, same cost row).

## Cost rule (differs from the standing 10 bps + slippage rule)
Every table uses the cost row of the study it comes from, which is the team's Kraken-primary pass/fail row (`backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md`, code `lookback.rt_frac`): round trip = max(1.60% + measured Kraken spread for the coin, 0.70%), half charged on each fill, and the exit half at the final sale at the latest close. This is the cost row used by all the locked studies in the tables; it is more expensive than 10 bps plus slippage per fill and was not changed. Four-mood uses its `KRK_PF` row, which is the same rule.

## How the values are defined
- Recurring-buy rules (M-0001 to M-0010, M-0123): the $1,000 is the whole budget, split evenly over the scheduled buys in the window (locked M-0008 convention); undeployed cash earns 0; everything is sold at the latest close, so the exit half of the round trip is charged and there are no open trading positions at the valuation close.
- S1 / S2 style books (M-0011 to M-0018): last daily mark minus the exit fee owed on positions still open at the end (open-position exit fees ARE deducted at the valuation close). M-0011, M-0013, M-0015 and M-0018 are labeled NOT EXECUTABLE BY the Owner (they can go short; Binance.US spot has no shorts or perps).
- Round-2, winter, pulse and four-mood trading books (M-0019 to M-0029, M-0035 to M-0045, M-0082): equity marked at the last close; open-position exit fees are NOT deducted at the valuation close, so those values are slightly high, and the open counts are listed in the tables.
- Buy-and-hold: the whole $1,000 bought at the open of the first 1-hour bar at or after the window start, sold at the latest close.

## Data source
Locked ten-year Coinbase Exchange parquet files (the locked studies' own data), extended by `code/build_data.py` with closed public candles from the keyless Coinbase Exchange endpoint `GET https://api.exchange.coinbase.com/products/<COIN>-USD/candles` (1h to the bar opened 2026-12-06 22:00 UTC, 1d to the bar opened 2026-12-05 00:00 UTC; fetched 2026-12-06 16:06 MST). 27 coins, saved in `data/1h` and `data/1d`; per-series row counts in `data/fetch_info.json`. No Binance, no Firecrawl, no keys. The locked folders were not written to. Cross-check against the round-2 data snapshot (`round2-2026-12/data-snapshot/1h`): for all 27 coins, every bar present in both has identical open, high, low, close and volume (0 differences). One coverage difference: for XRP the snapshot lacks 14,538 hourly rows (2021-11-15 to 2023-07-13 UTC) that the locked ten-year file has; the locked suspension handling is applied by the engines, and the round-2 validation below matched the locked results.

## Validation (before any trailing window was run)
Each runner imports the locked engine unchanged and was first run over the locked study's own window and end date; full output in `outputs/validation.log`:
- DCA family: M1 equity and buy-and-hold for BTC, ETH, BTC+ETH, SOL ten-year match `lookback-2026/ten-year/dca/results.json` to 6 decimals (8 of 8 values).
- Weekly day-of-week: W-Mon and W-Fri net USD for BTC, ETH, SOL match `2026-12-05-weekly-dow/results/results-holdout.json` (6 of 6).
- S1 combined: 1,288 trades and equity 9.9402 match the locked file. S2 (V5): equity 848.1405 matches; the trade count is 419 here versus 415 in the locked JSON, and net USD is -166.74 versus -147.88, because of the data-gap exclusion list applied to current data. The equity figure is what the tables use.
- Round-2 W-1d, F-1d, P-1d: trade counts and win rates equal `results-train.json` (55, 146, 334).
- Winter-2: schedule check against `pairs-train.csv` (191 rows, 0 mismatches; fibgap-21 277 rows, 0 buys missing from the schedule); five trading variants equal on trade count and win rate.
- Winter-cycle and phi-designs: 13 variants equal on trade count and win rate.
- Pulse set (VS, QL, DV in 4h and 1d): 6 variants equal on trade count and win rate.
- Four-mood FM-CALM on the basket: 246 trades and net -455.7455 equal the locked train result.
Some methods in the tables (for example M-0123 variants other than W-Mon/W-Fri, M-0010 other lags, M-0020/21 and M-0036/37 timeframes beyond the 1d checks) were validated through the same engine and a neighboring variant, not each one separately.

## Locked modules used (read-only imports)
- `backtests/lookback-2026/lookback.py` (sha256 prefix 355ae3fb7b47), `backtests/lookback-2026/dca/engine.py` (eb29f94657e1), `backtests/lookback-2026/ten-year/bh10.py` (11513d90ffc5)
- round-2 engine and variants (`round2-2026-12/code`), winter-cycle (`2026-12-04-winter-cycle/code`), pulse-set (`2026-12-04-pulse-set/code/pulse_engine`), four-mood (`2026-12-04-four-mood/code/fm_*`), winter-2 schedules.
- `sys.dont_write_bytecode = True` in every runner so no `__pycache__` is created in locked folders.

## Before fees, after fees and venues (the Owner's fee-reporting rule, 2026-12-06 16:16 MST)
Every WHAT-IF-1-5-10.md ends with a section that shows each row before fees (no fee, no spread) and after fees under the team's Kraken-primary cost row (0.80% per fill plus the measured Kraken spread; this is the same cost as the "rule" column in the main tables), plus venue columns on the same trade log (only the fee changes). Ranked jurisdiction-usable venues, by rising taker fee, are Binance.US Advanced 0.02% (status per owner), Kraken Pro 0.80%, Coinbase Advanced 0.90%, Fidelity Crypto 1.00% and Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are cheaper than most of that list but the Owner's jurisdiction is not confirmed for them, so they are listed and flagged, not ranked. (Dec 6, 2026 5:26 PM, the Owner via Lead Brain) Binance.US is a full fee and net row, not a footnote. Kraken stays the pass/fail venue. The Binance.US column is never used for selection or quoted as a gate. An automated check confirms that, on every method and window, the net value falls or stays as the published taker fee rises (`outputs/venue_validation.log` and `outputs/validation.log`). Fee pages, sha256 and read-today status: `references/2026-12-06-what-if-fee-pages/FETCH-LOG.md` and `SHA256SUMS.txt`. Fees from Coinbase, Fidelity, OKX US, Bitstamp and Crypto.com Exchange could not be read from today's pages (script-rendered, 403, 400 or a browser check) and use the team's last saved value with its date. Code: `code/venue_tables.py`, `code/make_venue.py`; checks in `outputs/venue_validation.log`; values in `outputs/venue_values.json`.

## Per-trade and per-buy files
`outputs/per-buy-dca-family.csv`, `outputs/per-buy-calendar-extras.csv` (one row per scheduled buy and coin), `outputs/trades-active.csv`, `outputs/trades-r2.csv`, `outputs/trades-w2.csv`, `outputs/trades-wc.csv`, `outputs/trades-pulse.csv`, `outputs/trades-fourmood.csv` (one row per trade, plus rows flagged `still_open_at_end` for positions open at the end). Buy-and-hold is a single buy and sale per coin and window (prices in `outputs/dca_family.json`, key `bh`).

## Tables written (new files, one per study)

| File | Methods |
|---|---|
| `backtests/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md` | M-0001, M-0002, M-0003, M-0004, M-0005, M-0006, M-0007, M-0008 |
| `backtests/lookback-2026/ten-year/WHAT-IF-1-5-10.md` | M-0011, M-0012, M-0013, M-0014, M-0015, M-0016, M-0017, M-0018 (M-0011, M-0013, M-0015, M-0018: NOT EXECUTABLE BY the Owner) |
| `backtests/2026-12-05-weekly-dow/WHAT-IF-1-5-10.md` | M-0123 |
| `backtests/2026-12-05-winter-2/WHAT-IF-1-5-10.md` | M-0009, M-0010, M-0027, M-0028, M-0029 |
| `backtests/round2-2026-12/WHAT-IF-1-5-10.md` | M-0019, M-0020, M-0021, M-0035, M-0036, M-0037, M-0040, M-0041 |
| `backtests/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md` | M-0026 |
| `backtests/2026-12-04-phi-designs/WHAT-IF-1-5-10.md` | M-0022, M-0023, M-0024, M-0025 |
| `backtests/2026-12-04-pulse-set/WHAT-IF-1-5-10.md` | M-0043, M-0044, M-0045 |
| `backtests/2026-12-04-four-mood/WHAT-IF-1-5-10.md` | M-0082 |

## One-line results by method (BTC row first where a method runs per coin)
Rule value / buy-and-hold value, 1 year / 2.5 years / 5 years / 10 years, $1,000 start. Full tables, open counts and exact dates are in the files above.

- **M-0001 Monthly on the 1st**: What-if $1,000 (BTC, 1y/2.5y/5y/10y): rule $626.94/$566.02/$1,044.56/$4,870.15; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, 1y/2.5y/5y/10y): rule $657.80/$560.21/$644.10/$6,111.86; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (BTC+ETH, 1y/2.5y/5y/10y): rule $642.37/$563.11/$844.33/$5,491.00; B&H BTC+ETH: $481.49/$499.64/$638.52/$134,879.65
- **M-0002 1st and 15th**: What-if $1,000 (BTC, 1y/2.5y/5y/10y): rule $619.22/$562.55/$1,048.70/$5,086.46; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, 1y/2.5y/5y/10y): rule $649.20/$554.59/$643.54/$6,484.68; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (BTC+ETH, 1y/2.5y/5y/10y): rule $634.21/$558.57/$846.12/$5,785.57; B&H BTC+ETH: $481.49/$499.64/$638.52/$134,879.65
- **M-0003 Lump-sum buy-and-hold**: What-if $1,000 (BTC, 1y/2.5y/5y/10y): buy-and-hold $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, 1y/2.5y/5y/10y): buy-and-hold $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (BTC+ETH, 1y/2.5y/5y/10y): buy-and-hold $481.49/$499.64/$638.52/$134,879.65
- **M-0004 Popular timing, every other Friday 1 AM MST**: What-if $1,000 (BTC, 1y/2.5y/5y/10y): rule $614.65/$567.35/$1,046.51/$5,096.39; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, 1y/2.5y/5y/10y): rule $646.30/$556.28/$641.01/$6,574.05; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (BTC+ETH, 1y/2.5y/5y/10y): rule $630.48/$561.81/$843.76/$5,835.22; B&H BTC+ETH: $481.49/$499.64/$638.52/$134,879.65
- **M-0005 Popular timing, every other Friday 8:00 UTC**: What-if $1,000 (BTC, 1y/2.5y/5y/10y): rule $614.01/$567.62/$1,047.32/$5,090.42; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, 1y/2.5y/5y/10y): rule $645.73/$556.25/$641.08/$6,580.43; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (BTC+ETH, 1y/2.5y/5y/10y): rule $629.87/$561.93/$844.20/$5,835.43; B&H BTC+ETH: $481.49/$499.64/$638.52/$134,879.65
- **M-0006 Two buys every two weeks (Sun 5 PM + Fri 1 AM MST)**: What-if $1,000 (BTC, 1y/2.5y/5y/10y): rule $613.76/$560.85/$1,050.31/$5,063.98; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, 1y/2.5y/5y/10y): rule $643.77/$552.78/$644.31/$6,578.21; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (BTC+ETH, 1y/2.5y/5y/10y): rule $628.77/$556.82/$847.31/$5,821.10; B&H BTC+ETH: $481.49/$499.64/$638.52/$134,879.65
- **M-0007 Random-day plan**: What-if $1,000 (BTC, 1y/2.5y/5y/10y): rule $614.22/$560.49/$1,038.75/$5,107.12; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, 1y/2.5y/5y/10y): rule $642.67/$551.62/$638.25/$6,786.66; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (BTC+ETH, 1y/2.5y/5y/10y): rule $628.44/$556.05/$838.50/$5,946.89; B&H BTC+ETH: $481.49/$499.64/$638.52/$134,879.65
- **M-0008 DCA day-and-hour grid**: What-if $1,000 (BTC, 6 locked grid picks, lowest to highest): 1y $613.19 to $628.13; 2.5y $557.72 to $567.40; 5y $1,046.33 to $1,051.57; 10y $4,783.97 to $5,118.15; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, 6 locked grid picks, lowest to highest): 1y $642.00 to $660.89; 2.5y $553.03 to $562.21; 5y $643.19 to $647.39; 10y $5,668.91 to $6,643.79; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (BTC+ETH, 6 locked grid picks, lowest to highest): 1y $627.59 to $644.51; 2.5y $556.66 to $564.29; 5y $845.83 to $849.48; 10y $5,226.44 to $5,880.97; B&H BTC+ETH: $481.49/$499.64/$638.52/$134,879.65
- **M-0011 Trend-and-momentum, long and short**: What-if $1,000 (1y/2.5y/5y/10y): rule $13.93/$11.58/$9.88/$9.84; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 [NOT EXECUTABLE BY the Owner]
- **M-0012 Cross-section momentum, weekly**: What-if $1,000 (1y/2.5y/5y/10y): rule $846.58/$782.96/$672.84/$672.84; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0013 S1 short-only**: What-if $1,000 (1y/2.5y/5y/10y): rule $26.57/$14.89/$12.90/$11.64; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 [NOT EXECUTABLE BY the Owner]
- **M-0014 S1, skip small targets**: What-if $1,000 (1y/2.5y/5y/10y): rule $295.43/$63.80/$63.81/$63.46; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0015 S1, wider target, longer hold**: What-if $1,000 (1y/2.5y/5y/10y): rule $24.63/$12.28/$9.96/$9.99; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 [NOT EXECUTABLE BY the Owner]
- **M-0016 S1, fee cap**: What-if $1,000 (1y/2.5y/5y/10y): rule $159.67/$159.36/$158.94/$159.86; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0017 S2, ranked every other Sunday**: What-if $1,000 (1y/2.5y/5y/10y): rule $891.93/$813.64/$833.19/$833.19; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0018 Short-only plus skip small targets**: What-if $1,000 (1y/2.5y/5y/10y): rule $586.51/$94.53/$63.95/$63.68; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 [NOT EXECUTABLE BY the Owner]
- **M-0123 Weekly recurring buy by weekday (WEEKLY-DOW)**: What-if $1,000 (BTC, 7 weekly weekday rules, lowest to highest): 1y $613.72 to $623.35; 2.5y $559.99 to $564.80; 5y $1,046.93 to $1,050.71; 10y $5,043.95 to $5,107.74; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, 7 weekly weekday rules, lowest to highest): 1y $641.62 to $651.60; 2.5y $550.26 to $556.43; 5y $642.03 to $644.96; 10y $6,487.91 to $6,695.47; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0009 Cycle-phase DCA filter**: What-if $1,000 (BTC, 1y/2.5y/5y/10y): rule $611.70/$563.35/$1,036.06/$5,163.54; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, 1y/2.5y/5y/10y): rule $642.41/$571.92/$645.41/$5,648.82; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0010 Fibonacci-gap DCA**: What-if $1,000 (BTC, gap 13 days, 1y/2.5y/5y/10y): rule $610.54/$558.49/$1,045.05/$4,813.99; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (BTC, gap 21 days, 1y/2.5y/5y/10y): rule $622.48/$563.01/$1,052.19/$4,863.83; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (BTC, gap 34 days, 1y/2.5y/5y/10y): rule $608.87/$560.08/$1,051.03/$4,849.82; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (BTC, gap 55 days, 1y/2.5y/5y/10y): rule $596.14/$560.71/$1,059.54/$5,003.62; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (ETH, gap 13 days, 1y/2.5y/5y/10y): rule $636.34/$547.22/$638.02/$5,711.28; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (ETH, gap 21 days, 1y/2.5y/5y/10y): rule $658.48/$561.67/$649.29/$5,841.33; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (ETH, gap 34 days, 1y/2.5y/5y/10y): rule $637.35/$553.74/$646.52/$6,478.94; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (ETH, gap 55 days, 1y/2.5y/5y/10y): rule $625.56/$555.84/$643.91/$7,148.28; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0027 FractalWave-length cycle windows**: What-if $1,000 (W2-C-FW-STRONG, 1y/2.5y/5y/10y): rule $776.69/$670.13/$594.49/$599.65; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (W2-C-FW-PHI, 1y/2.5y/5y/10y): rule $1,000.00/$993.44/$993.44/$993.44; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0028 Cross-coin harmonic ranking**: What-if $1,000 (W2-D-RANK-TOP3, 1y/2.5y/5y/10y): rule $656.67/$464.92/$322.10/$468.08; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (W2-D-RANK-TOP5, 1y/2.5y/5y/10y): rule $727.74/$360.53/$210.24/$197.28; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0029 Shrinking-swing compression**: What-if $1,000 (W2-E-COMP-4h, 1y/2.5y/5y/10y): rule $968.23/$980.98/$989.84/$979.70; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0019 Winter phi on 4-hour bars**: What-if $1,000 (W-4h, 1y/2.5y/5y/10y): rule $811.77/$630.88/$380.63/$318.43; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0020 Winter phi on daily bars**: What-if $1,000 (W-1d, 1y/2.5y/5y/10y): rule $967.16/$924.52/$944.61/$916.09; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0021 Winter phi on weekly bars**: What-if $1,000 (W-1w, 1y/2.5y/5y/10y): rule $1,002.75/$1,011.59/$1,029.66/$1,050.76; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0035 61.8% retracement bounce, 4-hour**: What-if $1,000 (F-4h, 1y/2.5y/5y/10y): rule $421.27/$148.73/$38.74/$33.08; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0036 61.8% retracement bounce, daily**: What-if $1,000 (F-1d, 1y/2.5y/5y/10y): rule $981.51/$908.01/$794.81/$778.39; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0037 61.8% retracement bounce, weekly**: What-if $1,000 (F-1w, 1y/2.5y/5y/10y): rule $986.50/$992.49/$978.67/$975.34; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0040 Volume-and-range burst, 4-hour**: What-if $1,000 (P-4h, 1y/2.5y/5y/10y): rule $275.98/$126.44/$52.49/$49.84; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0041 Volume-and-range burst, daily**: What-if $1,000 (P-1d, 1y/2.5y/5y/10y): rule $916.43/$854.39/$820.17/$1,007.28; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0026 Winter cycle rules (FFT cycle forecast family)**: What-if $1,000 (WC-1d-200-PHI-HALF, 1y/2.5y/5y/10y): rule $909.69/$865.38/$824.71/$849.24; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (WC-1d-200-PHI-FULL, 1y/2.5y/5y/10y): rule $887.84/$903.80/$865.02/$873.91; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (WC-1d-200-STRONG-HALF, 1y/2.5y/5y/10y): rule $595.38/$249.54/$145.41/$185.35; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (WC-1d-200-PV-HALF, 1y/2.5y/5y/10y): rule $989.60/$1,012.19/$1,005.47/$991.24; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (WC-1d-200-AMP-HALF, 1y/2.5y/5y/10y): rule $951.69/$901.84/$900.64/$911.22; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (WC-1d-MULTI-HALF, 1y/2.5y/5y/10y): rule $1,000.00/$1,000.00/$997.68/$997.68; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0022 Turns at phi-spaced times**: What-if $1,000 (CX-PHI-TIME-4h, 1y/2.5y/5y/10y): rule $536.00/$191.55/$99.13/$99.07; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (CX-PHI-TIME-1d, 1y/2.5y/5y/10y): rule $864.78/$643.54/$446.55/$364.86; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0023 Phi spacing between swings**: What-if $1,000 (CX-PHI-SWING-4h-ST, 1y/2.5y/5y/10y): rule $949.46/$1,008.52/$970.66/$938.82; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (CX-PHI-SWING-4h-S, 1y/2.5y/5y/10y): rule $861.21/$702.98/$531.53/$428.38; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (CX-PHI-SWING-4h-T, 1y/2.5y/5y/10y): rule $656.33/$465.39/$261.27/$191.88; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0024 Phi flag plus 0.618 / 1.618 price levels**: What-if $1,000 (CX-PHI-CONF-4h, 1y/2.5y/5y/10y): rule $945.14/$923.74/$877.11/$851.93; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0025 Nested phi cycles on several timeframes**: What-if $1,000 (CX-PHI-NEST-4h, 1y/2.5y/5y/10y): rule $942.99/$863.98/$788.85/$797.20; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0043 Volume spike while price holds**: What-if $1,000 (VS-4h, 1y/2.5y/5y/10y): rule $660.26/$534.92/$281.23/$246.07; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (VS-1d, 1y/2.5y/5y/10y): rule $970.01/$990.89/$1,087.25/$1,152.16; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0044 Quiet then loud**: What-if $1,000 (QL-4h, 1y/2.5y/5y/10y): rule $883.05/$788.79/$759.49/$696.66; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (QL-1d, 1y/2.5y/5y/10y): rule $1,000.79/$1,016.63/$1,006.85/$1,010.76; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0045 Volume divergence**: What-if $1,000 (DV-4h, 1y/2.5y/5y/10y): rule $462.66/$217.73/$104.42/$94.77; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (DV-1d, 1y/2.5y/5y/10y): rule $916.12/$825.02/$699.54/$691.77; B&H BTC: $501.81/$634.90/$933.32/$59,554.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16
- **M-0082 Four-mood regime switching**: What-if $1,000 (FM-FULL on BTC, 1y/2.5y/5y/10y): rule $723.60/$367.64/$157.92/$64.17; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (FM-CALM on BTC, 1y/2.5y/5y/10y): rule $906.74/$666.89/$541.77/$376.05; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (FM-RANGE on BTC, 1y/2.5y/5y/10y): rule $758.03/$548.68/$275.65/$118.83; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (FM-NERV on BTC, 1y/2.5y/5y/10y): rule $985.46/$944.04/$943.79/$904.47; B&H BTC: $501.81/$634.90/$933.32/$59,554.13 | What-if $1,000 (FM-FULL on ETH, 1y/2.5y/5y/10y): rule $743.63/$529.58/$253.42/$122.57; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (FM-CALM on ETH, 1y/2.5y/5y/10y): rule $918.87/$855.77/$758.45/$668.39; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (FM-RANGE on ETH, 1y/2.5y/5y/10y): rule $763.21/$552.07/$336.10/$180.63; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (FM-NERV on ETH, 1y/2.5y/5y/10y): rule $979.34/$979.34/$964.95/$933.13; B&H ETH: $461.18/$364.38/$343.72/$210,205.16 | What-if $1,000 (FM-FULL on BASKET, 1y/2.5y/5y/10y): rule $594.21/$307.98/$97.19/$28.52; B&H basket: $470.34/$448.31/$531.44/$1,071.47 | What-if $1,000 (FM-CALM on BASKET, 1y/2.5y/5y/10y): rule $849.86/$605.37/$436.83/$317.05; B&H basket: $470.34/$448.31/$531.44/$1,071.47 | What-if $1,000 (FM-RANGE on BASKET, 1y/2.5y/5y/10y): rule $711.61/$431.65/$187.19/$83.02; B&H basket: $470.34/$448.31/$531.44/$1,071.47 | What-if $1,000 (FM-NERV on BASKET, 1y/2.5y/5y/10y): rule $969.79/$933.24/$907.36/$835.51; B&H basket: $470.34/$448.31/$531.44/$1,071.47

## Not measured, with the reason

| Method | Name | Catalog status | Not measured because |
|---|---|---|---|
| M-0030 | Phi / Fibonacci levels (Dec 3 pre-registered test) | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0031 | D. Winter phi-market claims (Dec 3 review) | tested | tested as a claims review; there are no trading rules to simulate |
| M-0032 | Fibonacci time cycles | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0033 | Elliott Wave | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0034 | Winter FFT phi-coherence | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0038 | Fibonacci Kraken alt swings | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass (the Kraken alt-swing data ends 2026-09-30, daily to 2026-12-02, before the window end) |
| M-0039 | Round-number levels | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0042 | Pulse as a skip filter on S1 | tested | tested as a paired veto-versus-no-veto comparison on S1 signals, with no standalone $1,000 book |
| M-0046 | Coinbase taker buy/sell imbalance | queued | queued; the sampled Coinbase taker data was fetched only for the locked bars and not extended to 2026-12-06 (the TK variants of M-0057 share this limit) |
| M-0047 | Gap regularity (clockwork flag) | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0048 | Ragged gaps as 'human' | tested | tested on a limited-period token-launch / on-chain cohort (not a continuous Coinbase or Kraken price series), so there is no 1-, 5- or 10-year book |
| M-0049 | Lengthening gaps = fading | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0050 | Hawkes intensity / bursts | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0051 | Unique-wallet growth | tested | tested on a limited-period token-launch / on-chain cohort (not a continuous Coinbase or Kraken price series), so there is no 1-, 5- or 10-year book |
| M-0052 | Wallet concentration | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0053 | 8no0x8 Pulse Desk demo | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0054 | Rush-order burst veto | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0055 | Jittered bot simulation | tested | tested as a simulation of bot timing patterns; there is no price-based $1,000 book |
| M-0056 | Pulse veto baseline (Dec 3 folder) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0057 | Kraken taker imbalance on BTC/ETH/SOL | forward paper | forward paper; the sampled Kraken/Coinbase taker data was not extended to 2026-12-06 and has no multi-year history |
| M-0058 | Smart-wallet filter | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0059 | Exchange net flows | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0060 | Wallet lineage | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0061 | Hyperliquid top traders | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0062 | Whale Alert posts on X | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0063 | Funding-source tracing | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0064 | Mixer / bridge hops | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0065 | Smart-money copying | tested | tested on a limited-period token-launch / on-chain cohort (not a continuous Coinbase or Kraken price series), so there is no 1-, 5- or 10-year book |
| M-0066 | Rug-dev graveyard | tested | tested on a limited-period token-launch / on-chain cohort (not a continuous Coinbase or Kraken price series), so there is no 1-, 5- or 10-year book |
| M-0067 | Launch-bundle screen | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0068 | Labeled-wallet bait and frontrunning | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0069 | 3-wallet rule | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0070 | Fresh-wallet alerts | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0071 | Pump-group copying | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0072 | X 'Grok + smart wallets' posts | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0073 | Wallet tools comparison | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0074 | Clean creator history | tested | tested on a limited-period token-launch / on-chain cohort (not a continuous Coinbase or Kraken price series), so there is no 1-, 5- or 10-year book |
| M-0075 | Low-fee 1-minute scalping | tested | tested on 1-minute data with its own harness (and Hyperliquid funding); no trailing-window book was built, and 1-minute history for 5 and 10 years was not fetched |
| M-0076 | Kraken+ subscription vs fee venues for recurring buys | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0077 | Exchange and swap head-to-head | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0078 | Shorts allowed (existing rules with shorts) | tested | tested with its own harness that pays real futures funding (OKX) and borrowing costs; the spot Kraken-primary book function does not represent that, and no trailing-window book was built |
| M-0079 | Funding carry | queued | queued: no locked result or finished code yet |
| M-0080 | Hedging a holding | queued | queued: no locked result or finished code yet |
| M-0081 | Prediction markets (crypto forward) | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0083 | Hour-of-day / sessions | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0084 | Hour-of-day directional entry | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass (study data starts 2019-01-01, so a 10-year window is not available) |
| M-0085 | CME weekend gap | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0086 | Funding-rate windows | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass (Kraken futures funding history is about one year) |
| M-0087 | ETF flow timing | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0088 | FOMC / CPI / NFP no-entry window | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0089 | FOMC / CPI / NFP fade | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0090 | Upbit / Bithumb listings | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0091 | Token unlocks | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0092 | Quiet-vol 4h breakout | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass (study data starts 2019-01-01) |
| M-0093 | Stablecoin supply growth | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0094 | Coinbase premium | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0095 | Cross-sectional momentum (Batch 07, long only) | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0096 | Fear & Greed extreme fear | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0097 | 15-minute reversal after taker flow | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass (15-minute data from 2023-01-01) |
| M-0098 | MSTR Monday purchase filing | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0099 | ETH/BTC rotation | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0100 | Liquidation proxy (SOL) | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0101 | Hash ribbons (miner stress) | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0102 | SOL DEX volume | tested | tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass |
| M-0103 | Order-book depth veto | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0104 | BTC stablecoin-supply filter | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0105 | Common veto-filter clauses | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0106 | Paper fleet (12 hourly books) | forward paper | forward paper only: needs live or forward data; no historical rule set to re-simulate |
| M-0107 | Linked-articles claims audit (13 items) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0108 | Anchored Fibonacci day counts (descriptive only) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0109 | Cepstrum-style coherence score | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0110 | Square-root-of-phi time steps | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0111 | Google Trends attention shock | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0112 | US-exchange listing announcements | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0113 | BTC options risk-reversal | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0114 | STH cost-basis (Glassnode) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0115 | Crowd-euphoria veto | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0116 | Polymarket odds lead-lag | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0117 | Fear & Greed spread multiplier | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0118 | Backup pulse sample run (what a pulse looks like on public trades) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0119 | Backup pulse scaled test (rush-order veto, forced-flow pause) | queued | queued: no locked result or finished code yet |
| M-0120 | Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) | tested | tested as a small pilot with its own code (BTC, ETH, SOL daily and 4h; holdout n 15 to 75); trailing-window runner not built in this pass |
| M-0121 | Results by market condition (rising / sideways / falling and calendar eras) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0122 | Venue cost ranking: fees, spreads and subscriptions, cheapest to most expensive | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0124 | Gross-positive six vs recurring controls (GROSS-SIX) | descriptive only | descriptive-only roll-up; its component rows are measured under their own method ids (S1 = M-0011, S2 = M-0012, V3 = M-0015, WC-PHI-FULL = M-0026, PHI-NEST = M-0025, FM-CALM = M-0082); its spacing variants and recurring controls were not re-simulated |
| M-0125 | Dow Theory confirmation (crypto analog) | queued | queued: no locked result or finished code yet |
| M-0126 | Failure swings (price) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0127 | Support and resistance with role reversal | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0128 | Trendline bounce and break | queued | queued: no locked result or finished code yet |
| M-0129 | Fan principle (third-line break) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0130 | Trendline slope and 45-degree lines | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0131 | Trend channels | queued | queued: no locked result or finished code yet |
| M-0132 | Classic percentage retracements (1/3, 1/2, 2/3) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0133 | Fibonacci retracement zone (38/50/62) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0134 | Speed resistance lines | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0135 | Internal trendlines | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0136 | Reversal days and selling climaxes | queued | queued: no locked result or finished code yet |
| M-0137 | Double tops and double bottoms | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0138 | Point-and-figure signals | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0139 | Multi-timeframe and degrees of trend | queued | queued: no locked result or finished code yet |
| M-0140 | Volume and open-interest confirmation | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0141 | Logarithmic-scale trendlines | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0142 | Four-gate permutation harness (CB-5) | queued | queued: no locked result or finished code yet (a permutation harness, not a trading rule) |
| M-0143 | EMA fast/slow cross, daily (incl. EMA 20/50) | queued | queued: no locked result or finished code yet |
| M-0144 | Donchian breakout, daily | queued | queued: no locked result or finished code yet |
| M-0145 | Time-series momentum with volatility targeting (TSMOM) | queued | queued: no locked result or finished code yet |
| M-0146 | Pulse taker-flow veto and fading set v2 (Kraken BTC/ETH) | tested | tested Dec 6, 2026 (CB-1): result INSUFFICIENT SAMPLE, counted as a failed result (no verdict); no $1,000 what-if because it is a 14-day Kraken BTC/ETH taker-flow veto screen (holdout 4.2 days) with no multi-year data and no standalone book |
| M-0147 | Throwaway funding-chain veto v2 (MELT dev wallets) | tested | tested Dec 6, 2026 (CB-1): result INSUFFICIENT SAMPLE (holdout flagged 46, needs 100), counted as a failed result (no verdict); no $1,000 what-if because it is a classification screen on a pump.fun DEX token cohort (NOT EXECUTABLE BY the Owner), not a continuous Coinbase or Kraken price series |
| M-0148 | Funding-carry train-block fast-check (cross-check, not official) | descriptive only | descriptive-only entry: no locked rule set or code that opens positions |
| M-0149 | FR-L0382 Fibonacci 0.382 retracement with trend gate (ByStock) | queued | queued: no locked result or finished code yet |
| M-0150 | FR-GP golden pocket 0.618-0.65 after a 6% impulse (Hedonist) | queued | queued: no locked result or finished code yet |
| M-0151 | Timing variants T1 / T2 of finished buy/sell strategies (draft prereg package) | queued | queued: no locked result or finished code yet |
| M-0152 | CB-23 widening extension: the seven CB-23 chart rules on 20 Coinbase coins, daily and 4h (separate from the BTC/ETH primaries) | queued | queued: no locked result or finished code yet |

The "no $1,000 book function" rows are a coverage gap in this pass, not a finding: those studies report per-trade returns or pooled statistics, and a trailing-window runner for each can be built if the Owner wants those backfilled.

## Code, rerun
```
cd <brain-root>/backtests/2026-12-06-what-if-1-5-10
python3 code/build_data.py            # fetch / extend data (the overlay is already saved; re-running moves the cut-off)
sh code/run_all.sh      # all runners in sequence (also writes the per-trade CSVs)
python3 code/validate_dca_weekly.py
python3 code/venue_tables.py ; python3 code/make_tables.py ; python3 code/make_venue.py ; python3 code/make_master.py
```
The runners are separate processes because several locked folders each define a module named `engine`. Outputs are JSON in `outputs/`. Re-fetching extends the data past 2026-12-06 16:00 MST, so the end date and every value will move; the frozen cut-off is in `data/fetch_info.json`.
