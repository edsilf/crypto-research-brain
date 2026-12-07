# M-0089 FOMC / CPI / NFP fade

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Timing** · Status: **tested**

## CFO's note

This rule tries to fade the move around FOMC, CPI, or NFP — betting that a sharp reaction will snap back. The idea is that event spikes are often overdone. The set-aside check did not pass, and there were only 7 trades (about a 14% win rate and a −4.4% return). That is far too few trades to tell much, and it still did not pass the official check. Buy-and-hold was also down in that comparison, but this fade rule has not shown a working edge.

| Field | Detail |
|---|---|
| Also known as | macro-fomc-cpi-nfp fade |
| What it is | A pre-registered fade of the move around FOMC, CPI or NFP. |
| Where the idea came from | Macro event fade. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | Dec 3, 2026 |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | backtests/2026-12-03-macro-fomc-cpi-nfp/README.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** underpowered (n=7)
- **In plain words:** The pre-registered holdout did not pass. 7 trades; win rate 14.3%; return −4.38%; buy-and-hold −39.71%; drawdown −4.38%; Sharpe −1.78; t=−2.21.
- **On disk now (backtests/2026-12-03-macro-fomc-cpi-nfp):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-macro-fomc-cpi-nfp/results.md; results.json
- **Charts:** not in files
- **Related methods / re-tests:** [M-0088](M-0088-fomc-cpi-nfp-no-entry-window.md) FOMC / CPI / NFP no-entry window (forward paper)

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-03-macro-fomc-cpi-nfp/results.md</summary>

# Results (v1): macro windows around FOMC / CPI / NFP (spec Test 2)

Run 2026-12-04 05:27 UTC. Pre-registration `test_plan.md` + `test_plan-amendment-20261203-2215.md` + `test_plan-amendment-20261203-2225.md` + `test_plan-amendment-20261203-2252.md` (Amendment 3) + `test_plan-amendment-20261203-2259.md` (Amendment 4: Overseer 1 and Overseer 3; hashes in `../PREREG-LOG.md`). Amendment 1 was logged before any macro return was computed; this folder has no `results_v0_legacy.*` (the copied v0 disclosure in earlier common-terms blocks is retracted by Amendment 3). **No result here authorizes a trade or any sizing. No paper promotion. Overseer 1 and Overseer 3: no passing path, uninformative on profitability.**


## Headline (Amendment 3 / Overseer 2)
- **2A volatility multipliers: ACCEPTED as a tighten-only no-entry veto.** The pre-declared window remains [t, t+60m]: no new entries in that window; do not widen stops; do not size up. Holdout 2026, pooled unclustered: [t,t+30m] multiplier 2.22 [1.44, 3.16] (n=29, CI excludes 1); [t,t+60m] multiplier 1.76 [1.22, 2.42] (n=29, CI excludes 1). This is not an entry.
- **2B cannot pass** (event-minute spread is not measured).
- **2C is context only** (FOMC only; no pass line as a trade). The sign-switch / “persistence” figure is mechanical: the N-hour return is measured from t and therefore includes the first 5-minute move. The FOMC fade supplement is **REJECT as an entry** (status `rejected-for-money`; holdout n=7). There is **no passing path**, and the result is **uninformative on profitability**.
- S_BA14 (Binance.US Advanced 14 bps RT) is shown beside the fade pass/fail rows so the FAIL is visible at the adopted Advanced default, not only at the 70 bps floor. S_BA14 is sensitivity only and never decides pass/fail.
- FOMC Wednesday 2026-12-09 statement time is **14:00 ET (2:00 p.m. ET; 12:00 MST; 19:00 UTC), marked verified** (Overseer 3: Fed calendar JSON; press conference 2:30 p.m. ET). The `data/events.csv` note for that row was updated in Amendment 4; the clock time itself is unchanged.
- Live OOS prints (NFP 2026-12-04 08:30 ET, FOMC 2026-12-09 14:00 ET, CPI 2026-12-10 08:30 ET) are a pre-registered **record-only** log (`live_event_check.py` writes only `live_log.md`). n=3 cannot validate or **relax any gate**.

FOMC fade supplement (enter t+6m, exit t+246m, side opposite the 5-minute reaction; unclustered FOMC only):

| asset | segment | n | gross bps | BUS net bps | BUS t | S_BA14 net bps (sensitivity) | S_BA14 t (sensitivity) | KT1 net bps | KT1 t | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| BTC | 2020-2025 (fit) | 45 | 17.0 | -53.0 | -1.30 | 3.0 | 0.07 | -144.3 | -3.54 | (no pass line; n<100) |
| BTC | 2026 holdout | 7 | 6.4 | -63.6 | -2.21 | -7.6 | -0.26 | -158.5 | -5.52 | REJECT |
| ETH | 2020-2025 (fit) | 45 | 13.8 | -56.2 | -1.01 | -0.2 | 0.00 | -147.5 | -2.65 | (no pass line; n<100) |
| ETH | 2026 holdout | 7 | 4.2 | -65.8 | -2.28 | -9.8 | -0.34 | -158.4 | -5.49 | REJECT |

## Hypothesis and source
Volatility and direction around scheduled releases differ from matched non-event windows (2A), a no-new-entry window around releases would avoid a worse loss/stop rate (2B), and the 5-minute reaction fades over the next hours (2C). Source note `raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md`; spec `raw/research/2026-12-03-timing-backtest-specs.md` (Test 2).

## Data and venue
Event dates: federalreserve.gov FOMC calendar and press releases; bls.gov schedule pages (`data/events.csv`, source URL per row; {'CPI': 82, 'FOMC': 54, 'NFP': 82}). 2020-01-01..2026-12-03 (the spec asks for 2019; 2019 not fetched: deviation). FOMC 2026-12-09 14:00 ET is a future meeting (time from the spec; verify before the event). Prices: Coinbase Exchange `GET https://api.exchange.coinbase.com/products/{BTC-USD,ETH-USD}/candles?granularity=60` for [t-2h, t+4h30m) per event (218 events) and up to 4 same-weekday same-ET-clock non-event controls (872 control windows); hourly candles for buy-and-hold. Deviation: spec names Binance.US prices; no Binance data used. Missing 1-minute bars (no trades) are forward-filled: BTC 0.00%, ETH 0.00% of minutes.

**venue**: Coinbase prices (proxy). Pass/fail cost (COST AMENDMENT 2): BUS = max(Binance.US taker 0.04% RT + measured p90 spread + 2 x p90 slippage at $10k [Kraken book proxy], 0.70% RT); KT1 = max(Kraken Pro T1 taker 1.60% RT + same measurement, 0.70% RT); result must also pass at 2x; sensitivity rows (Binance.US Advanced 0.14%, Kraken maker/mixed, Coinbase Advanced Intro, Buy/Convert null) never decide pass/fail. **cost_model**: 2026-12-03T22:18:27.479971-07:00. Round-trip bps: BTC BUS 70.000; BTC KT1 164.956; ETH BUS 70.000; ETH KT1 162.596.

## 2A: multipliers (mean over events / mean over paired controls; cluster bootstrap by event, 5,000; pooled excludes same-ET-day clustered releases)
Holdout CI excluding 1 is the only reading that 'informs' a no-entry window; no trade is authorized. Windows [t+60m,t+24h] = not measured (windows end t+4h30m); the [t+60m,t+4h] row is a labelled substitute. The half-spread proxy is a last-resort stand-in (the historical book is not available); event-minute spread is not measured.

### BTC-USD
| window | release | 2020-2025 multiplier [95% CI] | 2026 holdout multiplier [95% CI] | holdout reading |
|---|---|---|---|---|
| pre60 [t-60m,t] | FOMC | 1.41 [0.96, 1.98] (n=47) | 1.14 [0.71, 1.97] (n=7) | CI includes 1 |
| pre60 [t-60m,t] | CPI | 1.06 [0.88, 1.28] (n=71) | 0.71 [0.41, 1.13] (n=11) | CI includes 1 |
| pre60 [t-60m,t] | NFP | 0.94 [0.70, 1.19] (n=71) | 0.59 [0.35, 0.92] (n=11) | CI excludes 1 |
| pre60 [t-60m,t] | pooled (unclustered) | 1.12 [0.94, 1.32] (n=185) | 0.79 [0.58, 1.05] (n=29) | CI includes 1 |
| [t,t+30m] | FOMC | 2.49 [1.88, 3.17] (n=47) | 2.00 [0.54, 5.43] (n=7) | CI includes 1 |
| [t,t+30m] | CPI | 3.27 [2.24, 4.58] (n=71) | 2.14 [1.10, 3.29] (n=11) | CI excludes 1 |
| [t,t+30m] | NFP | 2.35 [1.87, 2.91] (n=71) | 2.42 [1.27, 4.07] (n=11) | CI excludes 1 |
| [t,t+30m] | pooled (unclustered) | 2.73 [2.24, 3.30] (n=185) | 2.22 [1.44, 3.16] (n=29) | CI excludes 1 |
| [t,t+60m] | FOMC | 2.91 [2.19, 3.70] (n=47) | 1.46 [0.58, 3.47] (n=7) | CI includes 1 |
| [t,t+60m] | CPI | 2.57 [1.76, 3.63] (n=71) | 1.55 [0.92, 2.28] (n=11) | CI includes 1 |
| [t,t+60m] | NFP | 1.47 [1.15, 1.88] (n=71) | 2.19 [1.14, 3.44] (n=11) | CI excludes 1 |
| [t,t+60m] | pooled (unclustered) | 2.21 [1.82, 2.68] (n=185) | 1.76 [1.22, 2.42] (n=29) | CI excludes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | FOMC | 1.90 [1.43, 2.44] (n=47) | 1.06 [0.45, 1.72] (n=7) | CI includes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | CPI | 1.24 [0.96, 1.57] (n=71) | 0.78 [0.50, 1.11] (n=11) | CI includes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | NFP | 0.88 [0.64, 1.20] (n=71) | 0.73 [0.45, 1.10] (n=11) | CI includes 1 |
| [t+60m,t+4h] (substitute for t+24h, not measured) | pooled (unclustered) | 1.20 [1.00, 1.42] (n=185) | 0.80 [0.60, 1.02] (n=29) | CI includes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | FOMC | 2.54 [2.09, 3.04] (n=47) | 2.11 [1.44, 3.17] (n=7) | CI excludes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | CPI | 1.77 [1.42, 2.18] (n=71) | 1.46 [1.19, 1.78] (n=11) | CI excludes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | NFP | 1.43 [1.28, 1.59] (n=71) | 1.72 [1.39, 2.07] (n=11) | CI excludes 1 |
| half-spread proxy mean(high-low)/mid [t,t+60m) | pooled (unclustered) | 1.82 [1.62, 2.03] (n=185) | 1.71 [1.46, 2.01] (n=29) | CI excludes 1 |
| volume sum [t,t+60m) (supplement) | FOMC | 3.19 [2.57, 3.84] (n=47) | 1.44 [0.90, 2.36] (n=7) | CI includes 1 |
| volume sum [t,t+60m) (supplement) | CPI | 2.32 [1.81, 2.90] (n=71) | 1.37 [0.94, 1.91] (n=11) | CI includes 1 |
| volume sum [t,t+60m) (supplement) | NFP | 1.60 [1.40, 1.82] (n=71) | 1.70 [1.19, 2.24] (n=11) | CI excludes 1 |
| volume sum [t,t+60m) (supplement) | pooled (unclustered) | 2.26 [1.98, 2.57] (n=185) | 1.50 [1.19, 1.85] (n=29) | CI excludes 1 |

### ETH-USD
| window | release | 2020-2025 multiplier [95% CI] | 2026 holdout multiplier [95% CI] | holdout reading |
|---|---|---|---|---|
| pre60 [t-60m,t] | FOMC | 1.40 [0.94, 2.05] (n=47) | 1.27 [0.60, 1.86] (n=7) | CI includes 1 |
| pre60 [t-60m,t] | CPI | 1.09 [0.86, 1.37] (n=71) | 0.73 [0.41, 1.20] (n=11) | CI includes 1 |
| pre60 [t-60m,t] | NFP | 0.84 [0.65, 1.05] (n=71) | 1.34 [0.76, 2.28] (n=11) | CI includes 1 |
| pre60 [t-60m,t] | pooled (unclustered) | 1.08 [0.92, 1.28] (n=185) | 1.07 [0.75, 1.46] (n=29) | CI includes 1 |
| [t,t+30m] | FOMC | 2.39 [1.77, 3.11] (n=47) | 2.06 [0.57, 5.79] (n=7) | CI includes 1 |
| [t,t+30m] | CPI | 3.22 [2.27, 4.39] (n=71) | 3.13 [1.38, 4.91] (n=11) | CI excludes 1 |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0089.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the study kept window multiplier tables and an equity curve, not per-trade gross returns.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested, but its own harness reports per-trade returns / pooled statistics and has no $1,000 book function; a trailing-window book runner was not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0089.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the FOMC / CPI / NFP study kept window multiplier tables and an equity curve only, with no per-trade rows (Dec 5 regime REPORT).

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-macro-fomc-cpi-nfp/test_plan-amendment-20261203-2215.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-macro-fomc-cpi-nfp/test_plan-amendment-20261203-2225.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-macro-fomc-cpi-nfp/test_plan-amendment-20261203-2252.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-macro-fomc-cpi-nfp/test_plan-amendment-20261203-2259.md` |  |
| 2026-12-03 | Study file | `backtests/paper-fleet/notes/2026-12-03-2353-FOMC-DEC9-CALENDAR-VERIFICATION.md` | mentions 1 line(s): L5; e.g. “- `backtests/2026-12-03-macro-fomc-cpi-nfp/data/events.csv` row FOMC,2026-12-09,14:00, source https://www.fede” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-01-trading-timings.md` | mentions 1 line(s): L41; e.g. “/ 4 / FOMC / CPI / NFP / A short-lived volatility lift is reported around these releases (M2: vol/volume effec” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-01-trading-timings-review.md` | mentions 1 line(s): L10; e.g. “- 2026-12-03-timing-macro-fomc-cpi-nfp.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-timing-backtests-review.md` | mentions 1 line(s): L7; e.g. “- <brain-root>/backtests/2026-12-03-macro-fomc-cpi-nfp/ (results.md, results.json, amendments, liv” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-01-trading-timings-review.md` | mentions 1 line(s): L6; e.g. “- **Files reviewed:** `2026-12-03-batch-01-trading-timings.md` (index), `-timing-time-of-day-sessions.md`, `-t” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-timing-backtests-review.md` | mentions 1 line(s): L5; e.g. “- Scope: `<brain-root>/backtests/2026-12-03-{time-of-day, macro-fomc-cpi-nfp, funding-rate-windows” |
| 2026-12-03 | Idea / reference note | `references/snapshots/2026-12-03-2351MST-federalreserve-fomccalendars.meta.txt` | mentions 1 line(s): L8; e.g. “purpose: verify Dec 9 2026 FOMC statement time for paper-fleet/macro_calendar.csv and 2026-12-03-macro-fomc-cp” |
| 2026-12-03 22:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L32` | macro FOMC/CPI/NFP windows (original plan) (sha 69a081eb909e) |
| 2026-12-03 22:10 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L33` | macro FOMC/CPI/NFP windows amendment 1 (sha 07419490da29) |
| 2026-12-03 22:21 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L45` | macro FOMC/CPI/NFP (Test 2) AMENDMENT 2 (sha 472e0542bfe6) |
| 2026-12-03 22:53 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L68` | macro FOMC/CPI/NFP (Test 2) AMENDMENT 3 (sha 3db5eadca3a5) |
| 2026-12-03 22:55 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L70` | macro live_event_check.py (Amendment 3 protocol) (sha 219b47796cfa) |
| 2026-12-03 23:00 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L73` | macro FOMC/CPI/NFP (Test 2) AMENDMENT 4 (sha 90d2fc80eb42) |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-macro-no-entry-windows-prereg.md` | mentions 1 line(s): L17; e.g. “/ macro plan (4A-4D) / `backtests/2026-12-03-macro-fomc-cpi-nfp/test_plan.md` / `69a081eb909eee1b6ce50a3b50e52” |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-macro-fomc-cpi-nfp/README.md` | listed in the catalog (prereg_path) |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/fetch_candles.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/live_macro_loop.pid` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/live_macro_loop.sh` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-macro-fomc-cpi-nfp/results.json` | listed in the catalog (results_path) |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-macro-fomc-cpi-nfp/results.md` | listed in the catalog (results_path); mentions 1 line(s): L24; e.g. “Volatility and direction around scheduled releases differ from matched non-event windows (2A), a no-new-entry ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/bt_common.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/bt_stats.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/cost_model.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-macro-fomc-cpi-nfp/exports/` | 14 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/fetch_events.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/live_event_check.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/live_log.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/run.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/run_backtest.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/run_legacy_helpers.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-macro-fomc-cpi-nfp/test_plan.md` | mentions 1 line(s): L2; e.g. “Written 2026-12-03 (America/Denver) BEFORE results were computed. Source note: `raw/research/2026-12-03-timing” |
| ~2026-12-04 23:15 | Study file | `memory/PATTERN-RULES.md` | mentions 1 line(s): L13; e.g. “- Event calendar: `backtests/2026-12-03-macro-fomc-cpi-nfp/data/events.csv` (FOMC / CPI / NFP). Each row's `da” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-macro-fomc-cpi-nfp/data/` | 71 files (code, logs, data, results csv, charts) |
| ~2026-12-05 14:08 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/live_macro_loop.nohup.log` |  |
| 2026-12-06 | Study file | `ALERTS-archive-2026-12-06.md` | mentions 19 line(s): L18, L23, L28, L31, L44, L47 (+13 more); e.g. “- 2026-12-04 08:54:43 MST [Crypto Backtester] live_macro_loop gap 210s (>2x 60s interval), see backtests/2026-” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block4.md` | listed in the catalog (research_path); mentions 3 line(s): L21, L223, L536; e.g. “Scope of this block: the 16 catalog methods with status "tested" from M-0084 to M-0102 in catalog order: M-008” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 14:58 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/live_macro_loop.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 3 line(s): L16, L17, L26; e.g. “/ 2026-12-04 05:27 UTC / Macro FOMC fixed 5m-reaction fade (supplement) (BTC; BUS/KT1; exploratory; 2A/2B meas” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L31; e.g. “/ 21 / M-0089-T2 / M-0089 / FOMC / CPI / NFP fade / tested / single cell (Researcher label kept: M-0089-T2); T” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L26; e.g. “- M-0089 FOMC / CPI / NFP fade (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-EVENT.md` | mentions 2 line(s): L18, L19; e.g. “### M-0089-T2 (parent M-0089 FOMC / CPI / NFP fade)” |
| ~2026-12-06 18:31 | Study file | `DATA-INDEX.md` | mentions 1 line(s): L11; e.g. “- The same dated correction was also appended (not retro-edited) to: `backtests/_shared/spread_log.csv`, `back” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 3 line(s): L59, L78, L85; e.g. “- Source: raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L33; e.g. “/ 21 / M-0089-T2 / M-0089 / FOMC / CPI / NFP fade / tested / single cell (Researcher label kept: M-0089-T2); T” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L28; e.g. “- M-0089 FOMC / CPI / NFP fade (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-EVENT.md` | mentions 2 line(s): L21, L22; e.g. “### M-0089-T2 (parent M-0089 FOMC / CPI / NFP fade)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L1211, L1214, L1304; e.g. “/ Timing / FOMC / CPI / NFP / not enough data / Overseers kept a no-entry window around NFP, FOMC and CPI as a” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L133, L638; e.g. “/ M-0089 / FOMC / CPI / NFP fade / tested; underpowered (n=7) / The pre-registered holdout did not pass. 7 tra” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L33; e.g. “/ 21 / M-0089-T2 / M-0089 / FOMC / CPI / NFP fade / tested / single cell (Researcher label kept: M-0089-T2); T” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L28; e.g. “- M-0089 FOMC / CPI / NFP fade (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-EVENT.md` | mentions 2 line(s): L21, L22; e.g. “### M-0089-T2 (parent M-0089 FOMC / CPI / NFP fade)” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L156; e.g. “/ M-0089 / FOMC / CPI / NFP fade / tested / tested, but its own harness reports per-trade returns / pooled sta” |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-macro-fomc-cpi-nfp/live_macro_loop.last_iter` |  |

Trail size: 59 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×4; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×3; Overseer review / clearance ×4; PREREG / plan ×5; PREREG-LOG row ×1; PREREG-LOG: amendment ×5; README ×1; Research note ×1; Results ×3; Study file ×28; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
