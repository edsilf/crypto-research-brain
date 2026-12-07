# Test plan: time-of-day / weekday effects (BTC-USD, ETH-USD, Coinbase hourly)
Written 2026-12-03 (America/Denver) BEFORE any results were computed. Source note: `raw/research/2026-12-03-timing-time-of-day-sessions.md` (Tests 1A, 1B, 1C; 1D CME gap not run: gaps no longer form, and Coinbase candles cannot recreate CME levels). Overseer 1 verdict (SHRINK) and Overseer 3 review of Batch 01 read; their requirements (multiple-testing correction, fees+slippage, holdout, NY-clock anchoring, 100+ trades & t>3) are built in below.

## Data (no Binance)
Coinbase Exchange public candles, granularity 3600, BTC-USD and ETH-USD, 2018-01-01T00:00Z to 2026-12-04T00:00Z (exclusive). Row = bar open time (UTC). `fetch_data.py` caches to `data/`.

## Split
Chronological, by time: first 70% of the sample span = tuning/train; last 30% = holdout, touched once at the end by `run_backtest.py` (selection functions only see train rows). A trade belongs to train if entry >= start and exit <= split, to holdout if entry >= split.

## Execution / costs
Every trade enters at the OPEN of a scheduled bar and exits at the OPEN of the bar k hours later (k = hold). The schedule uses only the clock (and parameters chosen on train), so no lookahead. 10 bps fee + 5 bps slippage on each fill (30 bps round trip). Long only for strategies (spot, the Owner buys manually); cell statistics are reported two-sided.

## Part 1A: activity profile (descriptive, no trading)
Volume share and mean absolute hourly return by NY-clock hour (America/New_York) and by weekday; winter (Dec-Feb, EST) vs summer (Jun-Aug, EDT); pre/post 2024-01-11; correlation of the winter and summer profiles when aligned on NY hour vs aligned on UTC hour (NY-anchoring check). Output is a calendar, not a signal.

## Part 1B: direction (return) edge: cells and strategies
Return unit = open-to-open return over the hold period.
Cell families (Bonferroni within family, alpha 0.05, two-sided normal-approx p from t-stat; plus a permutation max-|t| family-wise p with 2,000 within-day (24 hourly cells) or within-week (168 cells) label shuffles):
- H24: 24 UTC hours (1h hold); W7: 7 UTC weekdays (24h hold from 00:00 UTC); HW168: 168 hour-by-weekday cells (1h hold).
Strategies (long only, 1 trade per day/week as stated), per asset:
- S0 (pre-registered from source note S3, no tuning): long 21:00 UTC, exit 23:00 UTC daily (2h hold). BTC and ETH.
- S1: best single UTC hour chosen on train by max t-stat of mean gross return (1h hold, daily).
- S2: best 3-hour start hour chosen on train (3h hold, daily).
- S3: best weekday chosen on train (24h hold from 00:00 UTC, weekly).
- S4: best hour-by-weekday cell of 168 chosen on train (1h hold, weekly).
Primary strategy for results.json / ledger: S1 on BTC-USD (declared now). All 12 holdout strategy runs (S0 x2, S1-S4 x2 = 10, shown in one table; Bonferroni factor 10 for the holdout strategy family, i.e. per-test alpha 0.005) are reported; none is dropped.
## Baselines
(a) Buy-and-hold of the same asset over the same segment (one round trip of costs). (b) Random entry: same trade count, same hold, entries drawn uniformly from all eligible bars of the segment, 5,000 draws, permutation p-value on mean net return. (c) Zero-cost gross figures also shown.
## Walk-forward
Expanding-window: for each calendar year from 2021 on, re-select the S1 hour on all prior data (from 2018), trade that year, chain the yearly results. Reported alongside; not used for the headline.
## Part 1C: weekend -> Monday
OLS of log realized variance of the Monday NY-session (09:30-16:00 ET hourly bars, sum of squared hourly log returns) on log realized variance of the preceding Saturday+Sunday (UTC days), Newey-West t (4 lags), pre/post 2024-01-01, BTC and ETH.
## Pass bar (stated before running)
A strategy PASSES only if holdout trades >= 100 AND holdout net t-stat > 3 AND holdout net total return > 0 AND beats random-entry permutation p < 0.05 AND (for train-selected cells) the selected cell is significant in train after the family Bonferroni correction. Otherwise FAIL. Cells: a cell is "significant" only if its Bonferroni-adjusted p < 0.05 in train AND the same sign with unadjusted p < 0.05 in holdout.
## Not in scope
Kraken candles (the public OHLC endpoint returns only the latest 720 bars, not usable for a 70/30 multi-year test); CME gap; 5-min/quarter-hour effects.
