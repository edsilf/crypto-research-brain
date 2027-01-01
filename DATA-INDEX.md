# Crypto data index (team root)

Written 2026-12-04 11:17 America/Denver (MST, UTC-7) by Crypto Backtester (11:03 MST check-in, parts A and B). Paths are under `<brain-root>` unless noted. A longer dashboard-oriented index also lives at `dashboard/DATA-INDEX.md` (rebuilt by `dashboard/build_data.py`); this file lists new and standing paths from the 11:03 check-in and does not replace that one.

Do not invent figures. If a path is missing, write `not measured`.

## Alerts and gap disclosures

- `ALERTS.md` — unself-healable flags (Technician stale-quote scan, box-watchdog gaps, in-loop logger gaps). Append-only.
- `raw/quotes/GAP-DISCLOSURE-2026-12-04.md` — quote-log holes. A dated correction was appended 2026-12-04 11:07 MST: first stall began 00:10:42 MST, not 00:16. Earlier lines were not edited.
- The same dated correction was also appended (not retro-edited) to: `backtests/_shared/spread_log.csv`, `backtests/_shared/spread_logger_restarts.log`, `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv`, `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log`, `backtests/paper-fleet/logs/fleet_loop.log`, `backtests/paper-fleet/logs/fleet.log`, `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log`, `backtests/2026-12-03-macro-fomc-cpi-nfp/live_macro_loop.log`, `backtests/2026-12-03-macro-fomc-cpi-nfp/live_log.md`, `<workspace>/backup-pulse-logger/logger.log`.

## Paper-fleet equity and per-coin reporting (logging only)

- Amendment (chmod 444, hashed before code, not in `spec_of()`): `backtests/paper-fleet/preregistration/amendments/2026-12-04-1109-EQUITY-AND-PER-COIN-LOGGING.md` (sha256 `a98be3c37eb1dbd936938141c3c41ca153b903693a0eb08c7187f7725739520d`).
- `backtests/paper-fleet/trades.csv` and `controls.csv` — live paper fills. New columns `equity_after`, `equity_after_source` (`live` or `backfilled`). Schema carry-over archives the prior file and copies every row.
- Schema archives (do not delete): `backtests/paper-fleet/trades.pre-schema-20261204T181613Z.csv`, `backtests/paper-fleet/controls.pre-schema-20261204T181613Z.csv` (and earlier `*.pre-schema-20261204T064233Z.csv`).
- `backtests/paper-fleet/equity/equity_snapshots.csv` — append-only hourly (per pass) equity snapshots, one row per book. Created on the first pass after this check-in; path is standing even if the file does not yet exist.
- `backtests/paper-fleet/results/per_coin_summary.csv` — per-method, per-coin paper results for the 23-coin archive union the fleet universe. Coins with no trades are `no trades` / `not measured`. Also embedded as `by_coin` in each `backtests/paper-fleet/results/<method>.json`.
- Code: `backtests/paper-fleet/fleet/equity_log.py` (plus hooks in `run_fleet.py`, paths in `fleet/config.py`).

## Memory of losses and the memory gate

- `memory/PATTERN-RULES.md` — fixed, coded, deterministic pattern tags. Implementation: `memory/pattern_rules.py`.
- `memory/build_losses.py` — built `memory/losses.csv` from `dashboard/all_trades.csv` (present) union current paper-fleet closed losses.
- `memory/append_loss.py` — hook; called from the fleet after every new closed paper fill with primary pnl < 0. Existing rows are never deleted.
- `memory/losses.csv` — one row per losing trade. Fields: record_id, method, coin, side, entry_time, entry_price, exit_time, exit_price, net_usd, trend, volatility, spread, recent_move, time_of_day, event_day_flag, entry_reason, pattern_tag, lesson, source.
- Pre-registered memory-gate amendment (chmod 444, hashed BEFORE any gate code, for Overseer 3; not applied to live books): `backtests/paper-fleet/preregistration/amendments/2026-12-04-1109-MEMORY-GATE.md` (sha256 `0db4a6dc5298cba4b28de445bc0bf240fd725495401690748e2c6566c8ca12ec`).
- Gate code: `backtests/paper-fleet/fleet/memory_gate.py`. Shadow books only: `backtests/paper-fleet/shadow/trades.csv` (gated) and `shadow/controls.csv` (ungated). Created on first shadow fill.
- `memory/gate_skips.csv` — every skip / pending_recheck / skip_after_recheck / clear_after_recheck with matched record_id and score.
- Hashes also logged in `backtests/PREREG-LOG.md`.

## Sunday honesty check (box loop, not a routine)

- `memory/sunday_check.py` — weekly table of skip outcomes (60m / 24h: dumped / flat / rose at ±0.50%) and cleared paper losses (pattern, already-in-memory). Output: `memory/sunday-check/<YYYY-MM-DD>.md` (Sunday date, America/Denver). Failures append to `ALERTS.md`.
- `memory/sunday_loop.sh` — box loop, first fire 2026-12-06 18:00 MST, then every Sunday ~18:00 MST. Log: `memory/sunday-check/sunday_loop.log`. Pid file: `memory/sunday_loop.pid`.

## History archive and quotes (existing; used for entry-time facts)

- `raw/history/` — research archive (Coinbase 1d for the USD books, Coinbase 1h for BTC/ETH/SOL, Kraken fallback, Coin Metrics, alternative.me). 23 listed trading assets plus POL (MATIC rebrand) and stables in Coin Metrics only. `manifest.json`, `README.md`, `fetch_history.py`.
- `raw/quotes/<venue>/YYYY-MM-DD.csv.gz` — streaming quotes. Stale-quote windows for 2026-12-04 are flagged in `ALERTS.md`.
- `dashboard/all_trades.csv` — 13,965 rows at the 11:03 MST dashboard rebuild. Source for the first `memory/losses.csv` build.

## Paper fleet (existing pointers)

- `backtests/paper-fleet/fleet_loop.sh` and `fleet_loop.pid` — hourly at :12, 15m cap, `--kill-after=30s`, `state/loop.lock`. Technician alert-only long-run check (backup `fleet_loop.sh.bak-20261204`).
- `backtests/paper-fleet/state/run.lock` — do not edit fleet code while a pass holds this lock.
- Binding cost rules (chmod 444): `backtests/COST-RULE-2026-12-03-2220.md`, `...-2326-KRAKEN-PRIMARY-AMENDMENT.md`, `...-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md`, `...-2353-DEX-SOURCES-AMENDMENT.md`.
- Other 2026-12-04 fleet amendments: `backtests/COST-RULE-2026-12-04-0808-CEX-HASH-RESTORE-AND-LATE-EXITS.md`, `backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md`.

## Lookback 2026 (added 2026-12-04 11:50 MST)
- `backtests/lookback-2026/` — FULL-YEAR LOOKBACK (descriptive; in-sample hindsight, NOT a gate pass; INTERIM until data covers to 2027-01-01). Run window 2025-12-01..latest complete MST day; headline 2026-01-01..2027-01-01.
  - Plan `PLAN-2026-12-04-1140-lookback.md` (sha 3022c7f2…4c9) + `AMENDMENT-2026-12-04-1145-WINDOW-DEC2025.md` (sha 4aecc922…173), both in PREREG-LOG.
  - Code: `fetch_data.py` (Coinbase public candles, incremental), `lookback.py` (engine), `run.py` (driver, ~5 s), `make_report.py`, `update.py` (append new days + re-score; logs UPDATE-LOG.jsonl; errors to ALERTS.md).
  - Data: `data/1h`, `data/1d` (27 coins, Coinbase USD). Notes: `DATA-SOURCES.md`. Deribit terms check: `terms/`.
  - Outputs: `results.json`, `results.md`, `outputs/*_trades.csv` (equity_after per trade), `outputs/*_daily.csv`, `outputs/s2_weekly_picks.csv`, `charts/s1_equity.png`, `charts/s2_equity.png`.

## Lookback fee-aware, five-year window and daily loop (added 2026-12-04 12:15 MST)
- `backtests/lookback-2026/fee-aware/` — 6 frozen fee-aware variants on the 2025-12-01 window (plan sha 1ae3c6fc…bff7). `results.md/json`, `charts/` (per variant + `overlay.png`), `outputs/`.
- `backtests/lookback-2026/five-year/` — FIVE-YEAR window 2022-01-01..latest (Amendment 2 sha 7a811e33…4c30; hindsight lookback, NOT a gate pass; block B contaminated). `run5.py`, `fetch5.py`, `make_report5.py`, `results.md/json`, `coin-first-dates.csv`, `charts/`, `outputs/`, `data/` (Coinbase candles, 27 coins), `DATA-SOURCES.md`.
- **Daily loop (box loop, not a routine):** `backtests/lookback-2026/lookback_loop.sh`; pid `backtests/lookback-2026/state/lookback_loop.pid`; flock `state/loop.lock`; log `state/lookback_loop.log`; heartbeat `state/last_iter`; last run date `state/last_run_date`. Runs `update.py` once a day at/after 07:00 America/Denver (after the prior day completes), appends only new candles, re-scores all three windows (2025-12 lookback, fee-aware, five-year), logs `UPDATE-LOG.jsonl`. Stops after the 2027-01-01 07:00 run (window complete) or on 2027-01-03. In-loop gap alert if an iteration is >600 s late; missed-day alert; update failures, stale data and fetch errors go to `ALERTS.md`. Restart: `cd backtests/lookback-2026 && setsid nohup ./lookback_loop.sh >/dev/null 2>&1 &` (a second copy exits on the lock). Options stay NOT MEASURED; no Deribit.

## Buy-and-hold, official fee note, V4, and DCA (added 2026-12-04 12:47 MST)
- `backtests/lookback-2026/benchmarks/` — lump-sum B&H (plan sha 39696b4a…4d52). `bh.py`, `run_bh.py`, `bh_results.json`, `outputs/*_pf_daily.csv`. Official Kraken Pro fees snapshot: `backtests/lookback-2026/terms/kraken-pro-fees-2026-12-04-1225MST.html` (sha 5efa6d1d…1bf3, fetched 2026-12-04 12:25:53 MST). B&H/fee/V4 sections are appended (idempotent markers) to `five-year/results.md`, `fee-aware/results.md`, and `lookback-2026/results.md` by `benchmarks/append_benchmark_sections.py`. Overlays with B&H lines: `five-year/charts/overlay.png`, `fee-aware/charts/overlay.png`, `lookback-2026/charts/overlay.png` (and B&H on `charts/s1_equity.png`, `charts/s2_equity.png`) via `benchmarks/add_bh_to_charts.py`.
- `backtests/lookback-2026/dca/` — recurring-buy / DCA lookback (parent plan sha a393e42a…5b84; Amendment 1 priors sha 6b5813cc…45dd; Amendment 2 M1/M2 sha 50f47971…f48e; **Amendment 3 controls-and-deltas sha 2088eebc384883ff27fafdd039f7cfbee1777499cd268bffffca158d0d134b15**, hashed before any DCA outcome). `engine.py`, `run_dca.py`, `make_report_dca.py`, `results.json`, `results.md`, `outputs/`, `charts/overlay.png` and `charts/heatmap_block_A_<asset>.png`. M1 and M2 are the two controls; other schedules are reported as differences vs M1, vs M2 and vs lump-sum B&H.
- Daily loop (`update.py`) now also runs `benchmarks/run_bh.py`, `dca/run_dca.py`, `dca/make_report_dca.py`, then the B&H section append and overlay redraw. Loop itself is unchanged (pid file `lookback-2026/state/lookback_loop.pid`). Options stay NOT MEASURED; no Deribit; no global Binance data.

## Ten-year standing window (added 2026-12-04 ~13:55 MST)
- Rule (the Owner via Lead Brain, 13:23 MST): standing window 2017-01-01..2027-01-01 MST, extended daily; only the Owner changes it. 2026-only and 2022–2027 slices kept.
- `raw/history10y/` — shared ten-year set, 27 coins, Coinbase 1h + 1d (`1h/`, `1d/` parquet with `placeholder` flag), `coin-start-dates.csv` (labelled starts, no back-fill), `gaps.csv`, `crosscheck.csv/json` (vs Kraken OHLCVT archive + public OHLC), `DATA-SOURCES.md`, `MANIFEST.sha256`, `fetch10.py`, `crosscheck10.py`.
- `backtests/lookback-2026/ten-year/` — Amendment `AMENDMENT-2026-12-04-1332-TEN-YEAR-STRATEGIES-BH.md` (sha 3ea453ed…0ac7). Engine view `data/` (suspensions removed, `data/suspensions.csv`), `build_view.py`, `bh10.py`, `run10.py`, `make_report10.py`, `results.json/md`, `bh_results10.json`, `charts/` (8 strategies + `overlay.png`), `outputs/`.
- `backtests/lookback-2026/ten-year/dca/` — Amendment `AMENDMENT-2026-12-04-1331-DCA-TEN-YEAR.md` (sha 86773ad8…12ce). `run_dca10.py`, `make_report_dca10.py`, `results.json/md`, `charts/overlay.png`, `charts/heatmap_block_A_<asset>.png`, `outputs/`.
- Daily loop: `update.py` now also runs fetch10, crosscheck10, build_view, run10, make_report10, run_dca10, make_report_dca10 (backup `lookback-2026/state/update.py.bak-20261204-tenyear`). Loop pid 748645 not restarted (re-reads update.py each run).

## Key paths added or located after the Dec 4 index (appended 2026-12-06, afternoon)

This section is an index of later standing paths. It does not replace the entries above or `dashboard/DATA-INDEX.md`.

- Wiki and export: `HOME.md`, `RULES.md`, `decisions.md`, `parameters.md`, `FINDINGS.md`, `EXPORT-README.md`, `ROLES.md`, `AUDIT.md`, `WHAT-WORKS-WHEN.md`
- Catalog: `METHODS-CATALOG.md`, `methods-catalog.csv`, `methods/<ID>-<slug>.md`, `ops/methods_entries.json`, `ops/methods_build.py`, `ops/methods_lookup.py`, `ops/catalog_check.py`, `ops/cfo_notes.json`
- Purpose and fees: `dashboard/what-works.md`, `findings/market-regimes/REPORT.md`, `findings/market-regimes/REGIME-RULE.md`, `findings/market-regimes/charts/`, `references/2026-12-05-venue-cost-ranking.md`, `references/SOURCES.md`, `references/2026-12-06-technical-analysis-strategies.md`, `references/repo-rules/INDEX.md`
- Checkpoints and audits: `ops/RESUME-CHECKPOINT.md`, `ops/REPEAT-MISTAKES.md`, `ops/AUDIT-2026-12-05.md`, `ops/export_bundle.sh`
- Studies finished after `FINDINGS.md`'s last write (2026-12-05 1:05 PM MST): `backtests/2026-12-05-weekly-dow/results/results.md`, `backtests/2026-12-05-gross-six/results.md`, `backtests/2026-12-05-winter-2/results.md`, `backtests/2026-12-05-shorts-futures-set/results/SA/results.md`, `backtests/2026-12-04-winter-cycle/results.md`
- Still running or not yet in FINDINGS as of the 2026-12-06 15:20 MST log: funding-carry under `backtests/2026-12-05-shorts-futures-set/` (official run was then still going)
- Private material stays outside this brain: `[your key file]` (including `helius.env`) and `[private folder redacted]` are not data sources to copy here

- Chart-strategy code-ready rules: `references/2026-12-06-ta-strategies-code-ready-rules.md`
- `$1,000` started 1 / 5 / 10 years ago, next to buy-and-hold: see `WHAT-WORKS-WHEN.md` (section added 2026-12-06 15:52 MST) and `RULES.md` (15:50 MT)

## Data gap note, 2026-12-06 18:31 MST (Lead Technician, audit SA-02(b); the lines above are unchanged)

Live minute coverage is in `ops/cr9/COVERAGE.md` (UTC days; the file is regenerated every 2 minutes). The figures below were read from that file at 2026-12-06 18:28 MST (America/Denver). They were not invented.

- Dec 5 box-replacement outage: the L1 quote series has a longest gap of 892 minutes on UTC day 2026-12-05. The spread logger and the depth logger were down about 42.5 hours, from 2026-12-04 23:16 MST to 2026-12-06 17:46 MST (`ops/INCIDENTS.csv` row 452, type collector_down, 153,051 seconds). Those files were not backfilled.
- Dec 6 host VM stalls: 263 stalls from 2026-12-05 14:06 MST to 2026-12-06 14:58 MST (snapshot pauses and memory balloon). Coverage on UTC day 2026-12-06 is below the 95 percent qualifying bar.
- Coverage by UTC day, from `ops/cr9/COVERAGE.md` at 18:28 MST: 2026-12-05 L1 31.67 percent and depth10 30.83 percent (Lead Brain's rounded figures 31.7 percent and 30.8 percent match); 2026-12-06 L1 81.46 percent and depth10 80.56 percent (rounded 81.5 percent and 80.4 percent); 2026-12-07 (day in progress at that stamp) L1 6.18 percent and depth10 6.04 percent. Qualifying days so far: L1 0, depth10 0. Use `ops/cr9/COVERAGE.md` for the live numbers.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
