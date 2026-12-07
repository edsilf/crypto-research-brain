# Regime rule (written before any results were looked at) — Dec 5, 2026, 12:47 PM MST

Descriptive analysis only. Not a signal, not a gate, no trades. No backtest was re-run; only existing outputs under backtests/ were read.

## View 1: trailing 90-day mood of the coin itself
- Price source: raw/history10y/1d/<COIN>.parquet (Coinbase daily closes, same 10-year set the backtests use). Placeholder bars dropped.
- For coin C on UTC day D: R = close(D-1) / close(D-91) - 1 (closes up to the day BEFORE D, so the label was knowable at the time).
- Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%.
- First 91 days of a coin's history: "Unlabeled" (left out of regime tables, counted separately).
- A trade gets the label of its own coin on its entry day. Weekly multi-coin books (xs-momentum, ETH/BTC rotation) use BTC's label for that week.
- Buy-and-hold comparison: each coin's own daily return on the days carrying each label.

## View 2: calendar eras (hindsight boundaries, by entry date, UTC)
- 2017 bull: 2017-01-01 .. 2017-12-17
- 2018 bear: 2017-12-18 .. 2018-12-15
- 2019-20 chop: 2018-12-16 .. 2020-09-30
- 2020-21 bull: 2020-10-01 .. 2021-11-10
- 2022 bear: 2021-11-11 .. 2022-11-21
- 2023-24 recovery: 2022-11-22 .. 2024-12-31
- 2025-26: 2025-01-01 .. end of data

## Cost views (per trade, on the trade's own size)
- Gross: no costs.
- Net (Kraken): the cost the backtest itself charged (Kraken taker + measured spread, ~1.6% round trip on the main row; Dec 3 screens use their own PF row).
- "Binance.US-like": gross minus 0.10% round trip (BUS_TT is ~0.07-0.10% for BTC/ETH/SOL per COST-RULE amendments; 0.10% used as a round upper figure).
- Zero fees: same as gross.

## Totals
- Per-trade mean = average of each trade's return on its own position size.
- Regime total = trades in that regime compounded on account equity (trade P&L / equity at entry), as if only those trades happened. Overlaps are ignored, so totals are a rough guide; per-trade means are the cleaner comparison.
- Cells with fewer than 30 trades are marked "too few to judge".
- Win rate = share of trades that made money after Kraken costs.
