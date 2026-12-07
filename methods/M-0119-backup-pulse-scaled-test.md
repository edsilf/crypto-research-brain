# M-0119 Backup pulse scaled test (rush-order veto, forced-flow pause)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **queued**

## CFO's note

This is a planned, not-yet-run test that would use pulse features (rush-order spikes, forced-flow scores, lagged imbalance, same-size drips) only as vetoes or pauses, not as entry signals, on public trades from approved venues. The idea is that those flags might help a book stand aside at poor moments. It hasn't been tested yet. A feasibility note said trades are free to pull, but there are no free historical top-of-book quotes, so at least 20 days of live quote logging would be needed before the later check can run once. There are no results yet.

| Field | Detail |
|---|---|
| Also known as | backup-pulse-scaled; rush-order z; forced-flow z; live mid-quote logger |
| What it is | A frozen prereg to score pulse signals (rush-order z, forced-flow z, lagged flow imbalance, same-size drip) only as vetoes or pauses on Binance.US, Coinbase and Kraken public trades, needing at least 20 sessions of live-logged mid quotes. |
| Where the idea came from | Scale-up of the pulse sample run (M-0118) after Overseers 1/2/3 SHRINK. |
| Suggested by | Backup Crypto Researcher; logger approved via Lead Brain |
| Pre-registered / locked | PREREG frozen Dec 3, 2026 22:28:06 MST (sha a960772f504d...); amendments COST 22:42, LOGGER 22:43, HOLM 22:48, DEPTH10 23:10, VENUES 23:21 MST |
| Run dates | Live logger started Dec 3, 2026 22:44:01 MST (PREREG-LOG row); the scaled test itself has not been run |
| PREREG file(s) | raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md |

## Results at a glance

- **Status:** queued (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not measured
- **In plain words:** Not run. FEASIBILITY.md: trades are free to pull on all three venues, but no free historical top-of-book (mid) quotes exist, so at least 20 UTC days of live logging are needed before the holdout can run once; BONKUSD showed 0 trades in a sampled Binance.US hour. The prereg limits every signal to veto or pause use.
- **On disk now (raw/research/backup-pulse-scaled):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** raw/research/backup-pulse-scaled/FEASIBILITY.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0118](M-0118-backup-pulse-sample-run.md) Backup pulse sample run (what a pulse looks like on public trades) (descriptive only); [M-0103](M-0103-order-book-depth-veto.md) Order-book depth veto (forward paper)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0119.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): queued: no locked result or finished code yet

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0119.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-pulse-deep.md` | mentions 3 line(s): L8, L28, L65; e.g. “tools: ReadTranscript (the Owner ↔ Lead Brain chat), x API (posts, user timeline), arXiv API + full-text PDFs (pdftote” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-bots-fake-the-heartbeat.md` | mentions 1 line(s): L41; e.g. “3. **CEX check.** Size-repetition streams (like the ~$10 BTC drip, counted on taker events so aggregated fills” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-liquidation-bursts.md` | mentions 1 line(s): L33; e.g. “1. **Forced-flow burst pause (D1).** On Binance.US spot, with Coinbase/Kraken spot as proxies, compute a 1-min” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-rush-orders-coordinated-pumps.md` | mentions 1 line(s): L54; e.g. “1. **Pre-register first** (see `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md`): chunk size, wi” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-sample-run.md` | mentions 2 line(s): L19, L32; e.g. “- Framing: any trading use of these numbers is REJECTED. The scale-up plan moved to a frozen prereg (`backup-p” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-signed-flow-imbalance.md` | mentions 1 line(s): L41; e.g. “1. Pre-register in `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md` before any code.” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-tool-stack-devices.md` | mentions 2 line(s): L13, L42; e.g. “- Added Binance.US public `/api/v3/trades` (O1's measurement): fields id, price, qty, quoteQty, time (ms), isB” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-whale-execution-footprints.md` | mentions 1 line(s): L41; e.g. “1. **Same-size drip feature vs gap-CV** on Binance.US (venue), with Coinbase/Kraken as proxies, over 20+ sessi” |
| 2026-12-03 | Research note | `raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled-amendment-20261203-2242-COST.md` |  |
| 2026-12-03 | Research note | `raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled-amendment-20261203-2243-LOGGER.md` |  |
| 2026-12-03 | Research note | `raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled-amendment-20261203-2248-HOLM.md` |  |
| 2026-12-03 | Research note | `raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled-amendment-20261203-2310-DEPTH10.md` |  |
| 2026-12-03 | Research note | `raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled-amendment-20261203-2321-VENUES.md` |  |
| 2026-12-03 | Research note | `raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md` | listed in the catalog (prereg_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md` | mentions 2 line(s): L124, L172; e.g. “- Prereg `<brain-root>/raw/research/backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md`:” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 4 line(s): L146, L158, L187, L189; e.g. “8. Suggested test order: (1) multi-session taker-event + TFI logger on Coinbase/Kraken, (2) same-size drip vs ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 2 line(s): L92, L319; e.g. “- Paper and later live use as a **veto / stay-out alarm** only: if a rush-order z-score is elevated on a small” |
| 2026-12-03 22:31 | PREREG-LOG row | `backtests/PREREG-LOG.md#L59` | backup-pulse-scaled (Backup Researcher) (sha a960772f504d) |
| 2026-12-03 22:42 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L60` | backup-pulse-scaled AMENDMENT — cost (Backup Researcher) (sha beff8a85f119) |
| 2026-12-03 22:43 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L61` | backup-pulse-scaled AMENDMENT — logger spec (Backup Researcher) (sha bac8f95691b5) |
| 2026-12-03 22:44 | PREREG-LOG row | `backtests/PREREG-LOG.md#L62` | backup-pulse-scaled LIVE LOGGER START (Backup Researcher) — backup pulse scaled test logger (sha a960772f504d) |
| 2026-12-03 22:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L63` | backup-pulse-scaled AMENDMENT — Holm family (Backup Researcher) (sha 2064ea600f55) |
| 2026-12-03 23:10 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L86` | backup-pulse-scaled AMENDMENT — Binance.US depth10 collection (Backup Researcher) (sha 6cf0457ce6b4) |
| 2026-12-03 23:21 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L89` | backup-pulse-scaled AMENDMENT — secondary venues Bitstamp/Gemini/OKX US (Backup Researcher) (sha 093efb80e8d2) |
| 2026-12-04 | Study file | `backtests/paper-fleet/preregistration/amendments/2026-12-04-1252-GAP-RULE.md` | mentions 2 line(s): L69, L86; e.g. “Ruling R2: rows flagged stale by the pulse-logger clock-jump guard or the Technician stale-quote scan are excl” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-binanceus-depth-veto-prereg.md` | mentions 1 line(s): L18; e.g. “/ collector: Binance.US `<sym>depth10@1000ms` snapshots, one stored per pair per 15 s, BTCUSD, ETHUSD, SOLUSD” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-fng-spread-context-prereg.md` | mentions 1 line(s): L18; e.g. “/ L1 quote log (Binance.US bookTicker) and its day-qualification rule / amendment `raw/research/backup-pulse-s” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions/2026-12-04-1110-lead-brain-rulings.md` | mentions 1 line(s): L4; e.g. “R2. Stale quotes: rows flagged stale by the pulse-logger clock-jump guard or the Technician stale-quote scan a” |
| 2026-12-04 | Decision (Lead Brain / the Owner ruling) | `decisions/2026-12-04-1135-technician-note-to-backtester-R1-gap-intervals.md` | mentions 1 line(s): L11; e.g. “Things to know: (1) second precision, use `--pad-s 2`; (2) default is conservative, `--tight` uses data-derive” |
| 2026-12-04 | Research note | `raw/research/backup-pulse-scaled/PREREG-2026-12-04-backup-pulse-scaled-amendment-20261204-1130-LOGGER-CLOCK-GUARD.md` |  |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-midday-window-review.md` | mentions 2 line(s): L87, L107; e.g. “- SHRINK 1: the pulse logger (`backup-pulse-logger/logger.py`) was changed (clock_check drops cached quotes af” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md` | mentions 1 line(s): L137; e.g. “- LANDED: raw/research/backup-pulse-scaled/PREREG-2026-12-04-backup-pulse-scaled-amendment-20261204-1130-LOGGE” |
| 2026-12-04 11:30 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L139` | pulse-logger AMENDMENT — clock-jump guard (no keepalives from pre-gap quotes), silent-stream reconnect for binanceus/okxus, venue-silence status field; collection-code on (sha efb56cc1685a) |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-pulse-scaled/FEASIBILITY.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `raw/seed-plan.md` | mentions 1 line(s): L129; e.g. “**Watchdog and incidents.** `ops/box-watchdog/README.md` describes the box-health check (cron every 2 minutes,” |
| 2026-12-06 | Study file | `ALERTS-archive-2026-12-06.md` | mentions 51 line(s): L17, L20, L25, L27, L36, L40 (+45 more); e.g. “- 2026-12-04 08:44:13 MST [Technician pulse-logger] quotes logger clock gap 69s since 08:43:04 (event-loop sta” |
| ~2026-12-06 15:05 | Review packet for Overseer 3 | `backtests/2026-12-06-pulse-taker-flow/REVIEW-PACKET-for-O3.md` | mentions 1 line(s): L26; e.g. “6. Overlap: S1 BUY_BURST resembles the Backup Researcher's rush-order z (M-0119). Separate data and Holm famil” |
| ~2026-12-06 18:31 | Study file | `DATA-INDEX.md` | mentions 1 line(s): L11; e.g. “- The same dated correction was also appended (not retro-edited) to: `backtests/_shared/spread_log.csv`, `back” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/DATA-INDEX.md` | mentions 2 line(s): L45, L54; e.g. “- Live logger process and notes: `<workspace>/backup-pulse-logger/` (started 22:44 MST Dec 3, 2026; venues adde” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L668; e.g. “/ M-0119 / Backup pulse scaled test (rush-order veto, forced-flow pause) / queued / queued: no locked result o” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L186; e.g. “/ M-0119 / Backup pulse scaled test (rush-order veto, forced-flow pause) / queued / queued: no locked result o” |

Trail size: 41 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; Decision (Lead Brain / the Owner ruling) ×2; Overseer review / clearance ×5; PREREG / plan ×2; PREREG-LOG row ×2; PREREG-LOG: amendment ×6; Research note ×16; Results ×1; Review packet for Overseer 3 ×1; Study file ×5.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
