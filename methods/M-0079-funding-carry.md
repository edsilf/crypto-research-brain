# M-0079 Funding carry

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Shorting, futures and bets** · Status: **queued**

## CFO's note

This idea collects the regular funding payments on perpetual futures while trying to hedge out the price risk, so the book aims to earn the funding rather than a directional bet. The idea is that if funding stays in your favor, that stream might add up. No results file is in yet, so it hasn't been judged. A preliminary count found that every version would likely have too few independent clusters for a verdict under the review conditions, but that is a sample-size note, not a profit-or-loss result. A test has been in the works; until results are filed, there is nothing to score.

| Field | Detail |
|---|---|
| Also known as | FUNDING-CARRY; FC-SIGN; FC-BE30; FC-BE15; FC widened |
| What it is | Collect regular funding payments on perpetual futures while hedging out the price risk. Original Holm m = 12 (three rules × BTC/ETH/SOL/MAJORS3); widening adds history and coins. |
| Where the idea came from | Funding-rate carry. The Owner approved more history and more coins on Dec 5, and later opened Binance data for research. |
| Suggested by | the Owner, Dec 4–5, 2026 (t310u, t312u) |
| Pre-registered / locked | PREREG-FUNDING-CARRY fbc6676a (00:49 MST Dec 5); FC-1 dd402a97, FC-2 a0360da2, FC-3 cd9ed33a locked 13:46 MST; CODE LOCK v2 d0a2d135 13:49 MST; O3 CLEARED-WITH-CONDITIONS 14:00 (review eed0a9f8482a1d42, F1-F12); Lead Brain key 14:03 MST |
| Run dates | train started Dec 5, 2026 14:28 MST and is still running (slow control loop on the TOP25-BN variants); holdout not run yet |
| PREREG file(s) | backtests/2026-12-05-shorts-futures-set/prereg/PREREG-FUNDING-CARRY.md; AMENDMENT-FC-1 and FC-2 drafts in prereg/ |

## Results at a glance

- **Status:** queued (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** all 21 variants N_eff(cluster) < 100 in Block A counts (INSUFFICIENT SAMPLE by condition F3)
- **In plain words:** No results file yet. Block A counts before the run (APPENDIX-FC-W 64111adf): every one of the 21 variants has N_eff(cluster) under 100, so under O3's condition F3 every variant will read INSUFFICIENT SAMPLE (no verdict) whatever its returns; FC-SIGN|TOP25-BN has 680 entries but N_eff 1. 13 of 236 TOP25 member coins (incl. XRP), BitMEX and pre-2020 funding NOT MEASURED. Not executable by the Owner.
- **On disk now (backtests/2026-12-05-shorts-futures-set):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** not in files (no results.md)
- **Charts:** not in files
- **Related methods / re-tests:** [M-0078](M-0078-shorts-allowed.md) Shorts allowed (existing rules with shorts) (tested); [M-0086](M-0086-funding-rate-windows.md) Funding-rate windows (tested); [M-0148](M-0148-funding-carry-train-block-fast-check.md) Funding-carry train-block fast-check (cross-check, not official) (descriptive only)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0079.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): queued: no locked result or finished code yet

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0079.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-01-trading-timings-review.md` | mentions 1 line(s): L92; e.g. “- Delta-neutral funding carry (Test 2C): out of scope. The Owner has no perps on Binance.US.” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access.md` | mentions 3 line(s): L8, L26, L145; e.g. “Authority: The Owner via Lead Brain, decisions.md 2026-12-04 23:56 MST (t293u): shorting, futures and bets track (SHORT-” |
| 2026-12-04 23:56 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L97` | 2026-12-04 23:56 MST — the Owner approves a shorting, futures and betting research track (t293u) |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-04-phi-designs/AMENDMENT-1-2026-12-05-O3-REPORTING.md` | mentions 1 line(s): L13; e.g. “N* = the highest cumulative n_trials stated in any PREREG-LOG row or logged prereg/amendment on the report dat” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-04-winter-cycle/AMENDMENT-1-2026-12-05-O3-REPORTING.md` | mentions 1 line(s): L64; e.g. “N* = the highest cumulative n_trials stated in any PREREG-LOG row or logged prereg/amendment on the report dat” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md` | mentions 8 line(s): L1, L2, L8, L17, L18, L25 (+2 more); e.g. “# AMENDMENT FC-1 to PREREG-FUNDING-CARRY.md — Binance public data as DATA ONLY (the Owner's 00:58 MST rule change)” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 14 line(s): L1, L2, L5, L6, L7, L10 (+8 more); e.g. “# AMENDMENT FC-2 to PREREG-FUNDING-CARRY.md — wider history and more coins (data, not design)” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 8 line(s): L1, L2, L7, L17, L31, L32 (+2 more); e.g. “# AMENDMENT FC-3 to the shorts-futures set — per-trade output and market-conditions split (descriptive), DSR t” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md` | mentions 8 line(s): L1, L2, L8, L17, L18, L25 (+2 more); e.g. “# AMENDMENT FC-1 to PREREG-FUNDING-CARRY.md — Binance public data as DATA ONLY (the Owner's 00:58 MST rule change)” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 14 line(s): L1, L2, L5, L6, L7, L10 (+8 more); e.g. “# AMENDMENT FC-2 to PREREG-FUNDING-CARRY.md — wider history and more coins (data, not design)” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 8 line(s): L1, L2, L7, L17, L31, L32 (+2 more); e.g. “# AMENDMENT FC-3 to the shorts-futures set — per-trade output and market-conditions split (descriptive), DSR t” |
| 2026-12-05 | Study file | `backtests/2026-12-05-shorts-futures-set/terms/TERMS-US-ACCESS-2026-12-05.md` | mentions 1 line(s): L20; e.g. “- Kraken Futures public `historicalfundingrates` (descriptive only; serves 2025-12-03 onward). **Not checked**” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md` | mentions 1 line(s): L1; e.g. “# Terms and access facts for FUNDING-CARRY amendments FC-1 (Binance data) and FC-2 (wider history and coins) —” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md` | mentions 8 line(s): L1, L2, L8, L17, L18, L25 (+2 more); e.g. “# AMENDMENT FC-1 to PREREG-FUNDING-CARRY.md — Binance public data as DATA ONLY (the Owner's 00:58 MST rule change)” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 14 line(s): L1, L2, L5, L6, L7, L10 (+8 more); e.g. “# AMENDMENT FC-2 to PREREG-FUNDING-CARRY.md — wider history and more coins (data, not design)” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 8 line(s): L1, L2, L7, L17, L31, L32 (+2 more); e.g. “# AMENDMENT FC-3 to the shorts-futures set — per-trade output and market-conditions split (descriptive), DSR t” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-phi-designs-review.md` | mentions 2 line(s): L70, L80; e.g. “- DSR counts: phi-designs gates at n_trials 209 (76 earlier + 126 scalping + 7) and reports 7. Winter-cycle ga” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-review.md` | mentions 22 line(s): L1, L9, L12, L19, L20, L21 (+16 more); e.g. “# Overseer 3: shorts-futures set v2 review (SHORT-ALLOWED, FUNDING-CARRY, HEDGE; CODE LOCK v2 d0a2d135)” |
| ~2026-12-05 00:07 | Code lock / hashes | `backtests/2026-12-05-shorts-futures-set/prereg/COPY-SHAS.txt` |  |
| ~2026-12-05 00:29 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/data/` | 1957 files (code, logs, data, results csv, charts) |
| ~2026-12-05 00:36 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/_bodies.py` |  |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-FUNDING-CARRY.md` | listed in the catalog (prereg_path); mentions 10 line(s): L1, L2, L9, L15, L27, L37 (+4 more); e.g. “# PREREG FUNDING-CARRY: spot long + short perpetual, entered and exited on realized funding (12 variants)” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-HEDGE.md` | mentions 5 line(s): L9, L27, L51, L53, L68; e.g. “- What the author read of outcomes: headline lines only, as relayed in chat and decisions.md (round-2 W/F/P no” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md` | mentions 5 line(s): L9, L28, L74, L76, L91; e.g. “- What the author read of outcomes: headline lines only, as relayed in chat and decisions.md (round-2 W/F/P no” |
| ~2026-12-05 00:48 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/_compose.py` |  |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-06-fc-fastcheck/prereg/PREREG-FUNDING-CARRY.md` | mentions 10 line(s): L1, L2, L9, L15, L27, L37 (+4 more); e.g. “# PREREG FUNDING-CARRY: spot long + short perpetual, entered and exited on realized funding (12 variants)” |
| ~2026-12-05 00:49 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/lock_sf.sh` |  |
| 2026-12-05 00:49 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L230` | shorts-futures PREREG SHORT-ALLOWED (20 variants, Holm m = 20, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) (sha 45fd6b1c928b) |
| 2026-12-05 00:49 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L231` | shorts-futures PREREG FUNDING-CARRY (12 variants, Holm m = 12, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) (sha fbc6676a33da) |
| 2026-12-05 00:49 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L232` | shorts-futures PREREG HEDGE (8 variants, Holm m = 8, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) (sha aea3a93cbea6) |
| 2026-12-05 00:50 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L233` | shorts-futures CODE LOCK (40 files chmod 444) after synthetic self-test 37 / 37 PASS (sha ec86e12f817c) |
| ~2026-12-05 00:51 | Appendix A (counts) | `backtests/2026-12-05-shorts-futures-set/APPENDIX-A-counts.json` |  |
| 2026-12-05 00:51 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L234` | shorts-futures APPENDIX A: Block A counts only (no return/P&L/stop outcome), power flags at POWER_N = 67 (sha f2d3309ae017) |
| ~2026-12-05 00:52 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/REVIEW-PACKET-for-O3.md` | mentions 11 line(s): L10, L22, L39, L47, L54, L64 (+5 more); e.g. “- prereg/PREREG-SHORT-ALLOWED.md, PREREG-FUNDING-CARRY.md, PREREG-HEDGE.md (chmod 444)” |
| 2026-12-05 00:58 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L107` | 2026-12-05 00:58 MST — FUNDING-CARRY widened before running (the Owner) |
| 2026-12-05 00:58 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L110` | 2026-12-05 00:58 MST — Binance global funding exception (the Owner) |
| 2026-12-05 00:59 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L113` | 2026-12-05 00:59 MST — Binance data opened team-wide (the Owner) |
| ~2026-12-05 01:00 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/terms/` | 43 files (code, logs, data, results csv, charts) |
| ~2026-12-05 01:23 | README | `backtests/2026-12-05-shorts-futures-set/README.md` | mentions 10 line(s): L1, L11, L39, L46, L47, L48 (+4 more); e.g. “# shorts-futures set — SHORT-ALLOWED, FUNDING-CARRY, HEDGE” |
| ~2026-12-05 01:23 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/SOURCES-WORDING-FC-AMENDMENTS.md` | mentions 7 line(s): L1, L10, L12, L13, L15, L18 (+1 more); e.g. “# Proposed SOURCES.md text for FC AMENDMENTS FC-1 and FC-2 (for Brain Architect; the Backtester did not edit SOURCES.md)” |
| ~2026-12-05 13:07 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/data-binance/` | 59949 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:07 | Study file | `backtests/2026-12-05-shorts-futures-set/data-binance/COVERAGE-BN.md` | mentions 1 line(s): L1; e.g. “# Binance Vision coverage (AMENDMENT FC-1/FC-2; metadata only, no funding statistic)” |
| ~2026-12-05 13:08 | Appendix A (counts) | `backtests/2026-12-05-shorts-futures-set/APPENDIX-FC-W-counts-prelock.json` |  |
| ~2026-12-05 13:41 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-DRAFT-SHAS.txt` | mentions 11 line(s): L1, L3, L4, L8, L9, L11 (+5 more); e.g. “# frozen amendment drafts (before any FC-W count); only sec 0b may differ at lock. Re-frozen once at 01:10 MST” |
| ~2026-12-05 13:46 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/lock_fc_amend.sh` |  |
| ~2026-12-05 13:46 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/lock_fc_amend_chain.sh` |  |
| 2026-12-05 13:46 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L287` | shorts-futures FC AMENDMENT FC-1 (Binance funding/kline data admitted as DATA ONLY under the 00:58 MST rule change; separate data-binance/ MANIFEST; BACKTEST ONLY) (sha dd402a973db8) |
| 2026-12-05 13:46 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L288` | shorts-futures FC AMENDMENT FC-2 (FUNDING-CARRY widened: Binance Vision history from 2020-01, BitMEX not measured; point-in-time monthly top-25 USDT perps by 30-day quote (sha a0360da28df1) |
| 2026-12-05 13:46 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L289` | shorts-futures FC AMENDMENT FC-3 (set-wide DESCRIPTIVE per-trade output + Rising/Sideways/Falling market-conditions split per findings/market-regimes/REGIME-RULE.md, the Owner' (sha cd9ed33adb0c) |
| ~2026-12-05 13:49 | Code lock / hashes | `backtests/2026-12-05-shorts-futures-set/prereg/CODE-HASHES.sha256` |  |
| ~2026-12-05 13:49 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/selftest/` | 2379 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:49 | Study file | `backtests/2026-12-05-shorts-futures-set/selftest/regime_out/regime-split-train.md` | mentions 10 line(s): L7, L8, L9, L10, L11, L12 (+4 more); e.g. “/ FC-SIGN/BTC-BN / Rising / 4 / 0.236% / -0.050% / 0.136% / 25.000% / too few to judge /” |
| 2026-12-05 13:49 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L291` | shorts-futures CODE LOCK v2 (49 files chmod 444) after synthetic self-test 52 / 52 PASS (FC amendments FC-1, FC-2) (sha d0a2d13530a3) |
| ~2026-12-05 13:50 | Appendix A (counts) | `backtests/2026-12-05-shorts-futures-set/APPENDIX-FC-W-counts.json` |  |
| ~2026-12-05 13:50 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/REVIEW-PACKET-for-O3-v2.md` | mentions 47 line(s): L1, L3, L12, L17, L21, L23 (+41 more); e.g. “# Overseer 3 review packet v2 — shorts-futures set, FC amendments FC-1 and FC-2 (BACKTEST ONLY, not run)” |
| 2026-12-05 13:50 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L293` | shorts-futures APPENDIX FC-W: Block A counts only for 21 FC variants (n, N_eff cluster/weeks, power flags at POWER_N 67 OKX / 138 BN; no return/P&L/funding-level statisti (sha 64111adfac31) |
| 2026-12-05 14:00 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L295` | funding-carry clearance: OVERSEER 3 REVIEW (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY, effectively descriptive; NOT EXECUTABLE BY the Owner; PREREG prefix fbc6676a; FC- (sha eed0a9f8482a) |
| 2026-12-05 14:03 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L297` | short-allowed clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, NOT EXECUTABLE BY the Owner, research only; all review conditions accepted as binding (OKX proxy  (sha eed0a9f8482a) |
| 2026-12-05 14:03 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L298` | funding-carry clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, effectively descriptive, NOT EXECUTABLE BY the Owner; all review conditions accepted as binding ( (sha eed0a9f8482a) |
| 2026-12-05 14:06 | PREREG-LOG row | `backtests/PREREG-LOG.md#L299` | shorts-futures log correction, report only: the notes field of the 13:49 MST shorts-futures lock row holds pasted text from another set's row, which adds extra pipe chara (sha 88bea476b407) |
| ~2026-12-05 14:28 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/results/` | 88 files (code, logs, data, results csv, charts) |
| ~2026-12-05 14:30 | Study file | `backtests/2026-12-05-shorts-futures-set/report/make_report.py` |  |
| ~2026-12-05 14:30 | Results | `backtests/2026-12-05-shorts-futures-set/results/SA/results.md` | mentions 3 line(s): L10, L118, L229; e.g. “- Gate bar: >= 100 trades and t > 3 (cluster), Holm-adjusted p <= 0.05, controls, DSR >= 0.95, 2x-cost row > 0” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-cb1-results-whatif-fc-review.md` | mentions 4 line(s): L85, L90, L93, L94; e.g. “A key-less, train-block-only copy of the shorts-futures FUNDING-CARRY run, created 15:13 MST on Lead Brain's instr” |
| 2026-12-06 15:03 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L302` | shorts-futures SA RUN COMPLETE (short-allowed; train 14:22:30-14:25:02 MST, holdout once 14:25:03-14:28:40 MST on 2026-12-05, after the 14:03 MST second key; driver run_s (sha ea3e154b9867) |
| ~2026-12-06 15:09 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/code/` | 50 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:12 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/raw/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:15 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/logs/` | 57 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:15 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/hedge-v2/PREREG-HEDGE-V2.md` | mentions 2 line(s): L65, L71; e.g. “1 gross exposure <= 1.0x at every hedge open on random synthetic paths; 2 stop fires at F0 (1 + s) and fills a” |
| 2026-12-06 15:15 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L316` | shorts-futures HEDGE-V2 prereg draft filed (not locked, not run; answers Overseer 3 H1-H5; liquidation at 40% margin level with a 2% fee, conversion fees if a deficiency  (sha 95379f7bbae1) |
| ~2026-12-06 16:54 | Study file | `backtests/2026-12-06-fc-fastcheck/results/FC/regime-split-train.md` | mentions 105 line(s): L9, L10, L11, L12, L13, L14 (+99 more); e.g. “/ FC-SIGN/BTC / Rising / 3 / 0.119% / -1.075% / 0.019% / 0.000% / too few to judge /” |
| ~2026-12-06 16:59 | Results | `backtests/2026-12-06-fc-fastcheck/results-crosscheck-whatif.md` | mentions 63 line(s): L11, L12, L13, L14, L15, L16 (+57 more); e.g. “/ FC-SIGN/BTC / 2022-01-16 17:00 America/Denver (2022-01-17 00:00 UTC) / 2023-12-31 17:00 America/Denver (2024” |
| ~2026-12-06 17:26 | README | `backtests/2026-12-06-fc-fastcheck/README.md` | mentions 2 line(s): L22, L34; e.g. “- A key-less, train-block-only copy of the locked shorts-futures FUNDING-CARRY run, made so results could be s” |
| ~2026-12-06 17:26 | Results | `backtests/2026-12-06-fc-fastcheck/results-crosscheck-train.md` | mentions 213 line(s): L5, L15, L22, L23, L24, L25 (+207 more); e.g. “# FUNDING-CARRY TRAIN-BLOCK CROSS-CHECK (fast-check copy) BACKTEST ONLY” |
| ~2026-12-06 17:27 | PREREG / plan | `backtests/2026-12-06-hedge-v2/PREREG-HEDGE-V2-R1.md` | mentions 1 line(s): L79; e.g. “It does not run anything, does not add a CODE LOCK, does not touch the FC run or the shorts-futures folder, do” |
| ~2026-12-06 18:31 | Study file | `RULES.md` | mentions 1 line(s): L164; e.g. “FUNDING-CARRY uses more history and more coins: older free funding data (BitMEX back to ~2016, Binance from 20” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 7 line(s): L282, L294, L296, L297, L299, L302 (+1 more); e.g. “2. **FUNDING-CARRY.** Gist: hold spot long and short a perpetual future to collect funding payments while stay” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L162, L584, L978; e.g. “#### Funding carry (FC)” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L629; e.g. “/ M-0079 / Funding carry / queued / queued: no locked result or finished code yet /” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L147; e.g. “/ M-0079 / Funding carry / queued / queued: no locked result or finished code yet /” |

Trail size: 80 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×14; Appendix A (counts) ×3; Code lock / hashes ×2; Decision (Lead Brain / the Owner ruling) ×4; FINDINGS.md section ×1; Idea / reference note ×1; Overseer review / clearance ×4; PREREG / plan ×6; PREREG-LOG row ×1; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×2; PREREG-LOG: PREREG ×4; PREREG-LOG: amendment ×3; PREREG-LOG: clearance ×3; PREREG-LOG: run complete ×1; README ×2; Results ×4; Review packet for Overseer 3 ×2; SOURCES.md line ×1; Study file ×12; Study folder (grouped) ×8.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
