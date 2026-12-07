# Crypto data index

Generated Dec 6, 2026, 6:32 PM (Mountain Time). This is the central list of team data so it is easy to chart later. Paths are under `<brain-root>` unless noted.

## Dashboard outputs (rebuild with `python3 dashboard/build_data.py`)

- `dashboard/data.json` — compiled scoreboard: methods, overseer verdicts, backtests, paper fleet, batch 07, cost rules, and the hypothetical-$ board.
- `dashboard/what-works.md` — plain-text ledger of every method.
- `dashboard/all_trades.csv` — tidy per-trade file (14,025 rows this run). Columns: strategy, method_id, source (backtest or paper), variant, asset, side, entry_time, exit_time, gross_usd, net_usd_kraken, equity_after, cost_basis, status (`open` = paper position still open, gross/net blank and not counted in P&L; `closed` = realized trade; filter on status before counting or averaging). Rebuilt every run from holdout trades of each test's primary variant and from the paper-fleet strategy book. Full variant trees stay in the export folders below.
- `dashboard/DATA-INDEX.md` — this file.
- `dashboard/page_template.tsx` and `dashboard/make_page.py` — rebuild the Scoreboard Page from `data.json`.

## Hypothetical $ board

- 26 methods currently have a measured dollar result in `data.json` under `money`.
- Account paths start at $1,000. Batch 07 figures are at the Kraken-primary cost. Some earlier tests still use their original 0.70% floor path; that is labelled. A Kraken T1 ending $ is included when the results file reports it, without inventing a new path.

## Cost rules

- `backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md` — CEX pass/fail (Kraken Pro 0.80%/side + measured spread/slippage, 0.70% RT floor, 2x hurdle at least 3.20% RT).
- `backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` — DEX measured components, 2%/side floor.
- `backtests/COST-RULE-2026-12-03-2220.md` — superseded CEX line; kept as a reference.
- `backtests/_shared/cost_model.json` and `spread_log.csv` — measured book snapshots.
- `backtests/PREREG-LOG.md` — frozen plan and amendment hashes.

## Paper fleet

- `backtests/paper-fleet/results/*.json` — one file per method: returns, equity curve, verdict, blocked reasons.
- `backtests/paper-fleet/trades.csv` — live paper fills (strategy and control books).
- `backtests/paper-fleet/state/fleet_state.json` — open positions and cash by cost profile.
- `backtests/paper-fleet/rescore/` — old vs new cost-rule marks for trades that were open at the Kraken amendment.
- `backtests/paper-fleet/dex_cost_model.json` and `data/dex_cost_measurements.csv` — DEX cost components.
- `backtests/paper-fleet/runs.csv`, `logs/` — run times. The loop is hourly at :12 (`fleet_loop.sh`).
- `backtests/paper-fleet/archive/` — frozen copies from before later amendments. Do not mix with the live book.

## Backtests

- Each folder `backtests/2026-12-03-<test>/` holds `results.json` / `results.md`, and often `exports/` (trade lists, equity curves, gates).
- Batch 07 holdout trades: `backtests/2026-12-03-b07-<name>/exports/trades_all_variants.csv` (variant, segment, entry/exit, gross_bps, net_bps_PF). Weekly tests use `exports/weeks_*.csv`.
- Batch 07 summary: `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md`.
- Filter tests (no dollar path): `2026-12-03-launch-bundle-screen`, `2026-12-03-rug-deployer-graveyard`.

## Quote logger and history archive

- Live logger process and notes: `<workspace>/backup-pulse-logger/` (started 22:44 MST Dec 3, 2026; venues added 23:23 MST).
- **Known holes:** Dec 4 VM pauses and Dec 4 21:26:51 to Dec 5 14:06:54 MST (box replaced); not backfilled; see GAP-DISCLOSURE-2026-12-04.md. Do not chart or average quotes across these holes without showing the gap.
- **Data gap (2026-12-06 18:31 MST, Lead Technician, SA-02(b)):** Dec 5 box-replacement outage: L1 longest gap 892 minutes on UTC day 2026-12-05; spread and depth loggers down about 42.5 hours, 2026-12-04 23:16 MST to 2026-12-06 17:46 MST (INCIDENTS.csv row 452). Dec 6 host VM stalls: 263 stalls from 2026-12-05 14:06 MST to 2026-12-06 14:58 MST (snapshot pauses and memory balloon). Coverage at 18:28 MST from ops/cr9/COVERAGE.md (UTC days): 2026-12-05 L1 31.67 percent and depth10 30.83 percent; 2026-12-06 L1 81.46 percent and depth10 80.56 percent; 2026-12-07 (in progress) L1 6.18 percent and depth10 6.04 percent; qualifying days so far L1 0 and depth10 0. Live numbers: `ops/cr9/COVERAGE.md`. Not backfilled. Do not chart or average across these holes without showing the gap.
- Quote files: `raw/quotes/<venue>/YYYY-MM-DD.csv.gz` (coinbase, kraken, binanceus, gemini, bitstamp, okxus).
- `raw/quotes/GAP-DISCLOSURE-2026-12-04.md` — disclosed holes in the quote logs.
- History archive: `raw/history/` (`coinbase`, `kraken`, `alternative_me`, `manifest.json`, `fetch_history.py`). Coin Metrics files that used to live in `raw/history/coinmetrics/` were quarantined under Lead Brain ruling R3 on 2026-12-04 to `<brain-root>/quarantine/2026-12-04-coinmetrics/raw/history/coinmetrics/` (see that folder's MANIFEST.md). Also quarantined the same day: `raw/coinmetrics-vintages/` and `raw/research/daily/2026-12-04/coinmetrics-btc-eth.json`.

## Research, reviews, and preregs

- Research notes: `raw/research/` (including `backup-pulse-scaled/` preregs and venue amendments).
- Overseer reviews: `raw/reviews/overseer-1/`, `overseer-2/`, `overseer-3/`.
- Veto and filter preregs: `backtests/preregs/`.
- Venue and fee notes: `references/`.
- Written decisions: `decisions/`.

Do not invent figures. If a path or a cost is missing from these files, it is not on the scoreboard.
