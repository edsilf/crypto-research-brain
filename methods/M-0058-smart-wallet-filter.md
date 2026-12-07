# M-0058 Smart-wallet filter

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **forward paper**

## CFO's note

This is a forward-only filter that watches wallets labelled “smart” and uses that label going forward, not by rewriting the past. The idea is that some wallets may have a better record, so their activity could be a filter. It is not a backtest, and it was flagged as underpowered; a related Coin Metrics data source was dropped after a terms check. Measured copy-follow tests in this catalog (M-0065) lost money out of sample. This filter itself has no finished historical verdict.

| Field | Detail |
|---|---|
| Also known as | round-2 B3; smart-money copying (filter) |
| What it is | Forward-only smart-wallet filter (Round 2 B3). Coin Metrics book B2 was dropped after a terms check. |
| Where the idea came from | Follow or filter by labelled 'smart' wallets. |
| Suggested by | Team Round 2 design |
| Pre-registered / locked | Round 2 prereg 2026-12-04 |
| Run dates | not a backtest; paper tracking |
| PREREG file(s) | backtests/round2-2026-12/PREREG-round2-2026-12-04.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** underpowered (flagged in Round 2)
- **In plain words:** Not a backtest. Flagged underpowered. Coin Metrics (round-2 B2) was dropped after a terms check and quarantined. Related copy-follow research (M-0065) lost money out of sample in measured tests.
- **On disk now (backtests/round2-2026-12):** results.md: yes; results-train: yes; results-holdout: yes; holdout LOCK: yes
- **Results files listed:** backtests/round2-2026-12/results.md
- **Charts:** not in files

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

Source: `backtests/round2-2026-12/WHAT-IF-1-5-10.md`, section "Before fees, after fees and venues" (Backtester's what-if file; read only). Set-wide: this file covers 8 methods, so its rows are keyed by strategy cell, not by method ID.

Venues ranked by fee (as written in that file):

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

The per-venue value rows for this set are in `backtests/round2-2026-12/WHAT-IF-1-5-10.md` (rows are keyed by strategy cell, none carries this method's ID or alias).

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0058.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/ADDENDUM-2026-12-04-2150-results-md-condition-3-gaps.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-1-2026-12-04-PVETO-SIGNAL-LEVEL-BASE.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-2-2026-12-04-1320-O3-FIXES.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-3-2026-12-04-1325-TEN-YEAR-WINDOW.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-4-2026-12-04-1420-SPLIT-1700UTC-SNAPSHOT10Y.md` |  |
| 2026-12-04 | Amendment / addendum | `backtests/round2-2026-12/AMENDMENT-5-2026-12-04-2150-TWO-KEY-GUARD.md` |  |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-A-2026-12-04-signal-counts-and-power.md` |  |
| 2026-12-04 | Appendix A (counts) | `backtests/round2-2026-12/APPENDIX-B-2026-12-04-blockA-10y-counts-and-power.md` |  |
| 2026-12-04 | PREREG / plan | `backtests/round2-2026-12/PREREG-round2-2026-12-04.md` | listed in the catalog (prereg_path) |
| 2026-12-04 13:05 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L153` | round 2 MASTER pre-registration (m=9 historical, Holm gate at m=12) (sha 2041b0ebea18) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L154` | round 2 variant W (Winter phi: W-4h, W-1d, W-1w) (sha d9fe01cef9cc) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L155` | round 2 variant F (Fib 61.8%: F-4h, F-1d, F-1w) (sha bec22fc426cc) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L156` | round 2 variant P (pulse: P-4h, P-1d entries BACKTEST-ONLY, P-veto skip-only) (sha 944582cd6fd3) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L157` | round 2 variant B (B1, B3 forward-only; B2 dropped; forward-confirmation protocol) (sha 4359a4852fb0) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L158` | round 2 data snapshot manifest (54 parquet files truncated at 2026-12-03 23:59:59 UTC) (sha bc6d429ab31e) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L159` | round 2 aux manifest (S1 code, spread CSV, first dates, fee meta) (sha a3e36afc1ed2) |
| 2026-12-04 13:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L160` | round 2 inventory (coins, bar counts, missing counts) (sha c862a26f4fd8) |
| 2026-12-04 13:07 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L161` | round 2 AMENDMENT 1: P-veto base series is S1 signal-level (not continuous book) (sha 7d79354bd8d6) |
| 2026-12-04 13:08 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L162` | round 2 APPENDIX A: TRAIN signal counts, power flags (<245), compute estimates (sha 9db736b737fc) |
| 2026-12-04 13:18 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L165` | round 2 AMENDMENT 2: Overseer 3 fixes D1-D5 (holdout mask >=, per-block vol deciles, P-veto RC re-run pre-spec, zero-trade p=1 and R:R epsilon 1e-9, rename UNDERPOWERED-B (sha 2349cf272495) |
| 2026-12-04 13:26 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L166` | round 2 AMENDMENT 3: TEN-YEAR standing window 2017-01-01..2027-01-01 cap, split 2024-01-01 00:00 UTC (70% = 2023-12-31 09:36 UTC rounded to nearest Monday), Block A/B, co (sha b5739a106b20) |
| 2026-12-04 14:16 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L169` | round 2 AMENDMENT 4: split 2024-01-01 17:00 UTC (10:00 MST, = DCA/lookback A5), MST-anchored window 2017-01-01 07:00 UTC..cap 2027-01-01 07:00 UTC, END_EXCL 2026-12-04 07 (sha b61b8e29536e) |
| 2026-12-04 14:17 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L170` | round 2 TEN-YEAR RE-SNAPSHOT (Amendment 4 sec 4): data-snapshot-10y/ from raw/history10y (source MANIFEST.sha256 verified, 62 files OK), suspensions removed (8 runs: XRP  (sha 4fdab7a784e4) |
| 2026-12-04 14:17 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L171` | round 2 CODE LOCK (engine, controls, stats, pipeline, variants, common_v2, synthetic, self_test, parity_s1, run_round2), all chmod 444, replacing the stubs (stubs untouch (sha 8010891c728d) |
| 2026-12-04 14:17 | PREREG-LOG row | `backtests/PREREG-LOG.md#L172` | round 2 SYNTHETIC SELF-TEST run 2 (locked code above; SYNTHETIC DATA ONLY, no real price): 78/80 PASS. FAIL x2 = W-4h planted (moderate, strong): primary-placebo p 0.0229 (sha 7ea538548ceb) |
| 2026-12-04 14:17 | PREREG-LOG row | `backtests/PREREG-LOG.md#L173` | round 2 S1 SIGNAL PARITY on the five-year snapshot (signals only): 53,689 vs 53,689 signals, 0 differences, max rel ATR diff 5.1e-16; all 1,288 earlier five-year S1 execu (sha aa62b2e0de71) |
| 2026-12-04 14:21 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L174` | round 2 AMENDMENT-4 CODE LOCK (overrides module + guarded driver + v4 runners), chmod 444: round2_v4 2f538c7c...baa0, run_round2_v4 ab1a6079...8c42, parity_s1_v4 a031ea72 (sha 144ab5e10862) |
| 2026-12-04 14:21 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L175` | round 2 APPENDIX B: ten-year Block A signal counts and power flags (threshold 240): W-4h 372/281 ok; W-1d 69/49 UNDERPOWERED-BY-COUNT; W-1w 30/20 UNDERPOWERED-BY-COUNT; F (sha 39cfa4aa841a) |
| 2026-12-04 14:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L176` | round 2 S1 SIGNAL PARITY on the TEN-YEAR snapshot (signals only): 69,831 vs 69,831, 0 differences, max rel ATR diff 5.4e-16; 1,288/1,288 earlier five-year S1 trades found (sha e43124a6ab1f) |
| 2026-12-04 14:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L177` | round 2 SYNTHETIC SELF-TEST v4 (Amendment-4 config; locked code + round2_v4 overrides; SYNTHETIC DATA ONLY): 86/86 PASS. W-4h planted moderate: n 3163, net +0.00191/trade (sha 63e5e5e0770b) |
| 2026-12-04 15:00 | PREREG-LOG row | `backtests/PREREG-LOG.md#L180` | round 2 RUN LAUNCH: run_round2_v4.py train (Block A) started 14:59:53 MST, exactly as locked (code-hashes 8010891c + code-hashes-v4 144ab5e1 re-verified, 24 round-2 log r (sha ab1a60797995) |
| 2026-12-04 15:02 | PREREG-LOG row | `backtests/PREREG-LOG.md#L181` | round 2 REPORTING ADDENDUM: code/report_round2_v4.py (descriptive stats, DSR9/DSR76, PBO-CSCV, gates via locked stats.gates, verdict text, charts, slices). Written and lo (sha 7eb9ef6ba677) |
| 2026-12-04 15:49 | PREREG-LOG row | `backtests/PREREG-LOG.md#L182` | round 2 STATE CHECK after executor-session interruption: train process PID 854293 (started 14:59:53 MST, cmd 'run_round2_v4.py train') still alive and unchanged; NOT rest (sha n/a (no new ) |
| 2026-12-04 16:39 | PREREG-LOG row | `backtests/PREREG-LOG.md#L184` | round 2 RUN CHAIN armed (orchestration only, no analysis code): run-logs/chain.sh waits for train PID 854293, requires exit_code=0 + results-train.json, runs locked repor (sha e3171952856e) |
| 2026-12-04 21:47 | PREREG-LOG row | `backtests/PREREG-LOG.md#L194` | round 2 TRAIN RESULTS LOCK (holdout in progress): chmod 444 + sha256 of results-train.json, results-train-report.json, results-train-report.md, and results-holdout.LOCK ( (sha fe345763b847) |
| 2026-12-04 21:48 | PREREG-LOG row | `backtests/PREREG-LOG.md#L195` | round 2 COMPLETION: chmod 444 + sha256 of all result files (train, train-report, holdout, final results, charts). BACKTEST ONLY: no paper, no live, no orders, no funds. (sha results-trai) |
| 2026-12-04 21:51 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L196` | round 2 AMENDMENT 5 (two-key guard): code/run_round2_v5.py locked. Future runs require two distinct CLEARED rows (Lead Brain and Overseer 3) for --review <sha prefix>. Does n (sha 3efcaba64611) |
| 2026-12-04 21:51 | PREREG-LOG row | `backtests/PREREG-LOG.md#L197` | round 2 ADDENDUM: results.md vs O3 condition 3 gaps (results.md not edited). Block B verdicts omit the required Block A mixed phrase; P-veto verdicts omit BTC/ETH/SOL (no (sha 67e7528125eb) |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-F-1w.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-F-4h.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-P-4h.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-W-1d.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-W-1w.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-W-4h.csv` |  |
| ~2026-12-04 23:14 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train.tsv` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/count_signals.run.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/round2-2026-12/drafts/run_round2_v5.py` |  |
| ~2026-12-04 23:14 | Holdout lock | `backtests/round2-2026-12/results-holdout.LOCK` |  |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train-report.md` |  |
| ~2026-12-04 23:14 | Results | `backtests/round2-2026-12/results-train.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Pp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ps.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wn.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Wp.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-Ws.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-log-rest.txt` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-Wp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-part-engine.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pn.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Pp.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ps.json` |  |
| ~2026-12-04 23:14 | Self-test | `backtests/round2-2026-12/selftest-v4-part-engine.json` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.json` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-blockA-10y.tsv` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-F-1d.csv` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-entries-P-1d.csv` |  |
| ~2026-12-04 23:15 | Counts (Appendix A input) | `backtests/round2-2026-12/COUNTS-train-veto.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/INVENTORY.tsv` |  |
| ~2026-12-04 23:15 | Overseer review / clearance | `backtests/round2-2026-12/PLAN-DRAFT-for-review.md` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/charts/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/round2-2026-12/code-hashes-v4.txt` |  |
| ~2026-12-04 23:15 | Code lock / hashes | `backtests/round2-2026-12/code-hashes.txt` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/data-snapshot-10y/` | 65 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/data-snapshot/` | 61 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/parity-s1-results-10y-snapshot.txt` |  |
| ~2026-12-04 23:15 | Study file | `backtests/round2-2026-12/parity-s1-results-5y-snapshot.txt` |  |
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results-holdout.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results-train-report.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/round2-2026-12/results.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-log-Pn.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-log-engine.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Pp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Ps.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-part-rest.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/selftest-run1-SUPERSEDED/` | 12 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-run2-results.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Pn.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Pp.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Ps.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Wn.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Wp.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-Ws.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-engine.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-rest.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-log-v4.txt` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wn.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Wp.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-Ws.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-rest.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-part-v4.json` |  |
| ~2026-12-04 23:15 | Self-test | `backtests/round2-2026-12/selftest-v4-results.json` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/round2-2026-12/variants/` | 4 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/round2-2026-12/run-logs/` | 9 files (code, logs, data, results csv, charts) |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | mentions 3 line(s): L16, L279, L293; e.g. “Scope of this block: the 15 catalog methods with status "tested" from M-0040 to M-0082 in catalog order: M-004” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | mentions 1 line(s): L346; e.g. “### M-0065 Smart-money copying” |
| 2026-12-06 15:21 | PREREG-LOG row | `backtests/PREREG-LOG.md#L317` | cb5 HARNESS FILE HASHES (backtests/_harness: hx_core, hx_gates, hx_guard, hx_pool, hx_synth, r2_stats_copy, selftest, README, tests/CONTROLS-FROZEN.json, calibration log, (sha 5eed63b3beba) |
| ~2026-12-06 17:31 | Study file | `backtests/round2-2026-12/WHAT-IF-1-5-10.md` |  |
| ~2026-12-06 18:32 | Study folder (grouped) | `backtests/round2-2026-12/code/` | 27 files (code, logs, data, results csv, charts) |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L201, L475; e.g. “### Smart-money copying” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 4 line(s): L489, L573, L800, L1228; e.g. “- **Evidence:** `dashboard/what-works.md` (Smart-money copying; Unique-wallet growth; X 'Grok + smart wallets'” |

Trail size: 114 items. FINDINGS.md conclusion IDs mentioning this method: C-25.

By type: Amendment / addendum ×6; Appendix A (counts) ×2; Code lock / hashes ×2; Counts (Appendix A input) ×12; Dashboard row ×1; FINDINGS.md section ×1; Holdout lock ×1; Idea / reference note ×2; Overseer review / clearance ×1; PREREG / plan ×1; PREREG-LOG row ×18; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×1; PREREG-LOG: PREREG ×1; PREREG-LOG: amendment ×8; Results ×6; Self-test ×36; Study file ×6; Study folder (grouped) ×7.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
