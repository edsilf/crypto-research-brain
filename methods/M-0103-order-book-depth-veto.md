# M-0103 Order-book depth veto

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Filters and vetoes** · Status: **forward paper**

## CFO's note

This is a tighten-only liquidity veto: it may skip or shrink a trade when the order book looks thin, and it is being logged forward rather than used as an entry. The idea is that a thin book can mean worse fills, so standing aside might reduce slippage. There is not enough data yet for a verdict. A warm-up and a frozen 60-day window were planned, and the official bar is applied only after that window closes.

| Field | Detail |
|---|---|
| Also known as | binanceus-depth-veto; F1 depth logger |
| What it is | A tighten-only depth veto, with forward logging. Warm-up through Dec 10, 2026, 11:24 PM MST, then a frozen 60-day window to Feb 8, 2027. |
| Where the idea came from | Depth as a liquidity veto, not an entry. |
| Suggested by | Dec 3–4 overseer / veto preregs |
| Pre-registered / locked | backtests/preregs/2026-12-04-binanceus-depth-veto-prereg.md (DESCRIPTIVE-ONLY amendment 23:48 Dec 3) |
| Run dates | forward-logging; F1 remains record-only until warm-up and the frozen window close |
| PREREG file(s) | backtests/preregs/2026-12-04-binanceus-depth-veto-prereg.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data / forward log
- **In plain words:** Ledger: not enough data. The Dec 3 amendment marks it descriptive only. B07-SUMMARY: F1 is record-only until the warm-up and frozen 60-day window close and the pre-registered bar is applied once.
- **On disk now (backtests/2026-12-03-b07-_batch):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md; dashboard/what-works.md
- **Charts:** not in files

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0103.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0103.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.DRAFT-2958bbcc.md` | mentions 1 line(s): L42; e.g. “/ 17 / Order-book depth veto / measured (no return test) / no (forward collection) / history /” |
| 2026-12-03 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/2026-12-03-batch-07-broad-sweep.LIVE-at-archive.md` | mentions 2 line(s): L60, L97; e.g. “/ 17 / Order-book depth veto / Safe (veto only) / ACCEPT (veto only; Binance.US book) / ACCEPT (veto only) /” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2326-KRAKEN-COST.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2342-FIT-SELECTION-ORDER.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F1-LOGGER-AND-BINANCEUS.md` | mentions 1 line(s): L12; e.g. “The stored Binance.US depth10 files keep 10 levels, measured in the Researcher's prereg `2026-12-04-binanceus-” |
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/test_plan-amendment-20261203-2348-F2-SHELVED.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/preregs/binanceus-depth-veto-prereg-amendment-20261203-2348-DESCRIPTIVE-ONLY.md` | mentions 4 line(s): L2, L3, L4, L19; e.g. “id: binanceus-depth-veto-amendment-20261203-2348-DESCRIPTIVE-ONLY” |
| 2026-12-03 | Amendment / addendum | `backtests/preregs/common-veto-filter-clauses-prereg-amendment-20261203-2348-ALLOWLIST-COSTS-BINANCE.md` | mentions 2 line(s): L21, L40; e.g. “- **Disclosure of the cost-model sample:** the p90 values above come from 20 snapshots taken 5 seconds apart (” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-07-broad-sweep.md` | mentions 2 line(s): L60, L97; e.g. “/ 17 / Order-book depth veto / Safe (veto only) / ACCEPT (veto only; Binance.US book) / ACCEPT (veto only) /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backtest-b07-verdict.md` | mentions 2 line(s): L147, L151; e.g. “**F1 depth logger** (`forward/depth_logger.py`): read-only public REST only — Kraken `GET /0/public/Depth` and” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-07-broad-sweep-verdict.md` | mentions 1 line(s): L114; e.g. “- 17 Order-book depth veto: safe (veto only, can only tighten), useful for cost model; forward collection of p” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-07-broad-sweep-review.md` | mentions 1 line(s): L114; e.g. “/ 17 / Order-book depth veto / ACCEPT (veto only) / It can only block trades, so it tightens. Needs forward lo” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-b07-backtests-review.md` | mentions 2 line(s): L74, L81; e.g. “- `_shared/spread_logger.py` is also keyless public REST but has `MAX_HOURS = 72` (started 22:10 on 12-03; sto” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-07-broad-sweep-review.md` | mentions 2 line(s): L205, L215; e.g. “/ 17 Order-book depth veto / ACCEPT (veto only) / It can only block entries and shrink size, never loosen. For” |
| 2026-12-03 23:10 | PREREG-LOG row | `backtests/PREREG-LOG.md#L75` | B07 batch common rules (sha 49aca66bb29d) |
| 2026-12-03 23:23 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L90` | B07 batch AMENDMENT 1 (Kraken PF binding) (sha 52139e3f5089) |
| 2026-12-03 23:23 | PREREG-LOG row | `backtests/PREREG-LOG.md#L91` | B07 forward windows F1 depth veto, F2 item1 frozen, F3 item9, F4 item8 context (sha eba36322b078) |
| 2026-12-03 23:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L100` | veto spec (f) Binance.US depth10 veto, item 17: V1/V2 x BTC/ETH/SOL m=6 (sha 82dfa5e6330a) |
| 2026-12-03 23:43 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L103` | B07 batch AMENDMENT 2 (fit_selection.json before holdout print) (sha f0260a298095) |
| 2026-12-03 23:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L113` | DATED AMENDMENT (f): Amendment to (f) Binance.US depth veto: descriptive only, lower_bound handling, level-span column, FREEZE status (sha 735a54a4e210) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L116` | B07 AMENDMENT 3 F2 USDC_BTC SHELVED; (g) is the single item-1 forward filter (sha c83e166b1e7a) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L119` | B07 AMENDMENT 4 F1: Binance.US depth descriptive only (not a veto yet); logger 72h stop removed; gap checks (sha 908a07b2ec61) |
| 2026-12-04 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv.bak-20261204-notes` |  |
| 2026-12-04 | Study file | `backtests/paper-fleet/preregistration/amendments/2026-12-04-1252-GAP-RULE.md` | mentions 2 line(s): L94, L100; e.g. “The '#' disclosure/comment lines in `backtests/_shared/spread_log.csv` and `backtests/2026-12-03-b07-_batch/fo” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-binanceus-depth-veto-prereg.md` | listed in the catalog (prereg_path); mentions 2 line(s): L2, L3; e.g. “id: binanceus-depth-veto” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md` | mentions 1 line(s): L20; e.g. “/ binanceus-depth-veto (Binance.US arm; the Kraken/Coinbase arm is the Backtester's F1) / top-10-level dollar ” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-fng-spread-context-prereg.md` | mentions 1 line(s): L20; e.g. “/ companion forward spec (same data and window) / `backtests/preregs/2026-12-04-binanceus-depth-veto-prereg.md” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/binanceus-narrowing-background-sources-amendment-20261204-0810.md` |  |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions/2026-12-04-lead-brain-written-approvals.md` | mentions 1 line(s): L10; e.g. “F1 depth veto primary runs on Kraken+Coinbase depth. COMMON line 10 and the Kraken amendment should be” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` | mentions 1 line(s): L124; e.g. “C1 (all, S1; common). State p90 spread and 2 x p90 slippage at $10k explicitly in S1; state that the 2x hurdle” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md` | mentions 1 line(s): L28; e.g. “/ (f) binanceus-depth-veto / 2026-12-04-binanceus-depth-veto-prereg.md / 82dfa5e6330aa558e677128091f0567f7a545” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` | listed in the catalog (results_path); mentions 2 line(s): L16, L46; e.g. “/ (f) binanceus-depth-veto / 82dfa5e6330aa558e677128091f0567f / match /” |
| 2026-12-04 08:12 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L136` | DATED AMENDMENT: Binance.US narrowing of COMMON line 10 / Kraken line 14 to GLOBAL Binance only; background-source rule items 14–16 (sha c5e165ee87b8) |
| 2026-12-04 12:54 | PREREG-LOG row | `backtests/PREREG-LOG.md#L152` | SIDECAR: depth10_log.csv # disclosure lines moved to depth10_log.notes.md (sha 88dcaa3e157d) |
| ~2026-12-04 23:14 | README | `backtests/2026-12-03-b07-_batch/archived-spec/README.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07engine.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/b07port.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.dryrun.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item9_monday.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py` |  |
| ~2026-12-04 23:14 | Overseer review / clearance | `raw/reviews/overseer-1/batch-07-audit/index-snapshot-2958bbcc.md` | mentions 1 line(s): L42; e.g. “/ 17 / Order-book depth veto / measured (no return test) / no (forward collection) / history /” |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-b07-_batch/B07-SUMMARY.md` | mentions 1 line(s): L20; e.g. “Not measured, needs forward collection: items 8 (context logging only; Deribit out, ToS), 16, 17 (F1 depth log” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/archived-spec/SHA256SUMS.txt` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/b07lib.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/batch_holm.json` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/batch_holm.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_edgar.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_kraken_trades.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_other.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/fetch_prices.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item1_daily.dryrun.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/collect_item1_daily.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.pid` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md` | mentions 1 line(s): L6; e.g. “The spread and depth loggers append data rows only; they were not restarted.” |
| ~2026-12-04 23:15 | Amendment / addendum | `backtests/2026-12-03-b07-_batch/forward/depth_logger.py.pre-amendment-4` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-_batch/test_plan-COMMON.md` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-b07-_batch/test_plan-FORWARD-WINDOWS.md` | mentions 1 line(s): L3; e.g. “## F1. Order-book depth veto (spec item 17), forward” |
| ~2026-12-04 23:15 | Research note | `raw/research/ideas-backlog.md` | mentions 1 line(s): L22; e.g. “/ 17 / Order-book depth veto / Safe (veto only) / ACCEPT (veto only) / ACCEPT (veto only) / Only ACCEPT. Forwa” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-b07-_batch/data/` | 767 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:16 | Study file | `backtests/_shared/spread_log.notes.md` | mentions 1 line(s): L6; e.g. “The spread and depth loggers append data rows only; they were not restarted.” |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md.bak-20261206` |  |
| 2026-12-06 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md.bak-20261206` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.log` |  |
| ~2026-12-06 15:02 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.nohup.log` |  |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 1 line(s): L37; e.g. “/ 2026-12-03 23:33 MST / NOTE (batch 07) / 2026-12-03-b07-* / - / - / Items 8, 16, 17, 19 not measured, need f” |
| ~2026-12-06 17:46 | Holdout lock | `backtests/2026-12-03-b07-_batch/forward/depth_logger.lock` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.out` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger.pid` |  |
| ~2026-12-06 17:46 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth_logger_restarts.log` |  |
| ~2026-12-06 18:31 | Study file | `DATA-INDEX.md` | mentions 1 line(s): L94; e.g. “- Dec 5 box-replacement outage: the L1 quote series has a longest gap of 892 minutes on UTC day 2026-12-05. Th” |
| ~2026-12-06 18:31 | Study file | `backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md` | mentions 1 line(s): L21; e.g. “- Dec 5 box-replacement outage: the L1 quote series has a longest gap of 892 minutes on UTC day 2026-12-05. Th” |
| ~2026-12-06 18:31 | README | `backtests/2026-12-03-time-of-day/README.md` | mentions 1 line(s): L12; e.g. “- Dec 5 box-replacement outage: the L1 quote series has a longest gap of 892 minutes on UTC day 2026-12-05. Th” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/DATA-INDEX.md` | mentions 1 line(s): L47; e.g. “- **Data gap (2026-12-06 18:31 MST, Lead Technician, SA-02(b)):** Dec 5 box-replacement outage: L1 longest gap” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | listed in the catalog (results_path); mentions 3 line(s): L414, L458, L572; e.g. “### Order-book depth veto” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1252, L1270; e.g. “/ Other / Order-book depth veto / not enough data / — / raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L652; e.g. “/ M-0103 / Order-book depth veto / forward paper / forward paper only: needs live or forward data; no historic” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L170; e.g. “/ M-0103 / Order-book depth veto / forward paper / forward paper only: needs live or forward data; no historic” |
| ~2026-12-06 18:47 | Study file | `backtests/2026-12-03-b07-_batch/forward/depth10_log.csv` |  |
| ~2026-12-06 18:48 | Study file | `backtests/2026-12-03-b07-_batch/forward/collectors_loop.last_iter` |  |

Trail size: 80 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×8; Dashboard row ×2; Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Holdout lock ×1; Overseer review / clearance ×9; PREREG / plan ×5; PREREG-LOG row ×4; PREREG-LOG: amendment ×6; README ×2; Research note ×2; Results ×2; Study file ×36; Study folder (grouped) ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
