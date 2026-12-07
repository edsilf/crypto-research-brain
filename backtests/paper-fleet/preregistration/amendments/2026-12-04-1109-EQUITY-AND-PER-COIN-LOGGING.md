# Paper-fleet amendment — equity logging and per-coin reporting (logging / reporting only)

- Written: 2026-12-04 ~11:09 America/Denver (MST, UTC-7)
- Author: Crypto Backtester
- Status: hashed, chmod 444, logged in backtests/PREREG-LOG.md BEFORE the code that adds the columns and files
- Scope: paper fleet only. No real orders. No change to entry, exit, size, cost, fill, or stop/target rules.
- Spec-hash effect: none. This amendment is NOT added to `config.AMENDMENTS` / `applied_amendments` and is NOT part of `spec_of()`. Existing method pins (including the 2026-12-04-0809 no-entry pins) stay in force.

## Why

Standing rule from the 2026-12-04 11:03 MST check-in:

1. Log `equity_after` (account equity in dollars, primary cost profile) on every paper fill, per book.
2. Write a periodic equity snapshot (once each hourly fleet pass) to an append-only equity file.
3. Never delete raw trade or equity data.
4. Use the carry-over pattern for schema changes (archive the old CSV and copy prior rows into the new header), the same pattern used for the earlier open-row drop bug.
5. Backfill `equity_after` for existing rows from each book's starting equity (BANKROLL, $1,000) plus cumulative realised primary-profile PnL after that row, and label the source `backfilled`.
6. Every method's results are reported per coin. Methods continue to trade only the coins their registered rules already allow. Coins with no trades are listed as `no trades` / `not measured`. No trading-rule change.

## Trade-file columns (carry-over)

Added to `backtests/paper-fleet/trades.csv` and `controls.csv` (same TRADE_COLS):

- `equity_after` — primary-profile equity in USD immediately after the fill. On an entry fill this is equity after the entry-leg cash debit (open marks at fill price). On an exit fill this is equity after the exit cash credit, including remaining open marks at the exit processing marks. If equity cannot be computed, write `not measured`.
- `equity_after_source` — `live` when written by a fleet pass after this amendment; `backfilled` for rows reconstructed from starting equity + realised PnL; `not measured` if neither is available.

Prior files are archived under `backtests/paper-fleet/archive/` and their rows are copied into the new header. Rows are not dropped.

## Equity snapshot file

Path: `backtests/paper-fleet/equity/equity_snapshots.csv`

Append-only. Never truncated or deleted. One row per book (strategy and control, and later any shadow book) per successful fleet pass, plus a row when a fill is logged if that is implemented in the same pass.

Columns: `timestamp`, `run_id`, `book`, `method`, `version`, `segment`, `profile`, `equity`, `cash`, `n_open`, `day_start_equity`, `source` (`live` or `backfilled`).

## Backfill rule

For each book, walk fills in `entry_time` then `exit_time` then file order. Start at BANKROLL ($1,000.00). After each closed fill, add that row's primary `pnl` (already costed). For an open (entry-only) row, subtract the entry-leg cost implied by the row when that figure is present; if it is not present, write `not measured` for that open row rather than inventing a number. Label every backfilled value `backfilled`. Do not rewrite `pnl` or any other existing field.

## Per-coin reporting

Each method's `results/<method>.json` gains a `by_coin` object. A fleet-level table is written to `backtests/paper-fleet/results/per_coin_summary.csv`.

For every coin in the union of (a) the 23-coin research archive under `raw/history/` (Coinbase/Kraken USD books: AAVE, ADA, APT, ATOM, AVAX, BCH, BTC, DOGE, DOT, ETC, ETH, FIL, HBAR, LINK, LTC, MATIC/POL, NEAR, SHIB, SOL, SUI, UNI, XLM, XRP — MATIC and POL are both present in the archive and are listed separately when they appear), and (b) the live fleet universe in `state/universe.json` / `config.MAJORS` + `config.ALTS`:

- `n_trades`, `n_open`, `n_wins`, `n_losses`, `gross_usd`, `net_usd`, `win_rate` when trades exist
- `no trades` / `not measured` when they do not

Dashboard or fleet summary output must include this per-coin table. Trading rules and universes are not widened or narrowed by this amendment.

## Paper only

No live orders, no fund movement, no Binance global data.
