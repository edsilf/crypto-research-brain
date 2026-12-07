# M-0080 Hedging a holding

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Shorting, futures and bets** · Status: **queued**

## CFO's note

This would temporarily protect a Bitcoin, Ethereum, or Solana holding with a short during bad market moods, then measure how much of a drop it saved against what the hedge cost. The idea is insurance: give up some upside to reduce damage in a fall. No results file is in yet, so it hasn't been tested in this catalog. There is no profit-or-loss figure to report.

| Field | Detail |
|---|---|
| Also known as | HEDGE; HG-NF; HG-FF |
| What it is | Temporarily protect a BTC, ETH or SOL holding with a short during bad market moods, measuring how much of the drop it saves against what it costs. Eight variants (Holm m = 8). |
| Where the idea came from | the Owner's shorts / futures / bets track. |
| Suggested by | the Owner, Dec 4, 2026, 11:56 PM MST |
| Pre-registered / locked | v1: PREREG-HEDGE sha aea3a93c in the Dec 5 00:49-00:51 MST lock (never run). v2: base PREREG-HEDGE-V2 sha 95379f7b filed Dec 6 15:15 MST; R1 (817eafc6135d, 17:28 MST) and R2 venue wording (8bea19f937fb) filed Dec 6 MST in backtests/2026-12-06-hedge-v2/; no CODE LOCK row yet. |
| Run dates | not run yet (no results.md) |
| PREREG file(s) | backtests/2026-12-05-shorts-futures-set/prereg/PREREG-HEDGE.md; backtests/2026-12-05-shorts-futures-set/prereg/hedge-v2/PREREG-HEDGE-V2.md; backtests/2026-12-06-hedge-v2/PREREG-HEDGE-V2-R1.md; backtests/2026-12-06-hedge-v2/PREREG-HEDGE-V2-R2-VENUE.md |

## Results at a glance

- **Status:** queued (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not yet measured
- **In plain words:** No results file yet. HEDGE v2 is pre-registered (O3 CLEARED-WITH-CONDITIONS, backtest run only; NOT EXECUTABLE BY the Owner, research only). R1 fixes HV1-HV4: no funding received on the short (paid-only), new study folder, what-if for 1/2.5/5/10 years (5y and 10y not applicable), conversion-order sensitivity. R2: Binance.US shown as a full row labelled status per owner. Code and synthetic self-test (40/40) are in the new folder; CODE LOCK and both keys are still to come.
- **On disk now (backtests/2026-12-05-shorts-futures-set):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **On disk now (backtests/2026-12-06-hedge-v2):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** not in files (no results.md)
- **Charts:** not in files
- **Related methods / re-tests:** [M-0078](M-0078-shorts-allowed.md) Shorts allowed (existing rules with shorts) (tested)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0080.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): queued: no locked result or finished code yet

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0080.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading. Rows marked set-wide belong to the whole study set this method is part of.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-04 | Idea / reference note | `references/2026-12-04-us-derivatives-prediction-markets-access.md` | mentions 1 line(s): L8; e.g. “Authority: The Owner via Lead Brain, decisions.md 2026-12-04 23:56 MST (t293u): shorting, futures and bets track (SHORT-” |
| 2026-12-04 23:56 | Decision (Lead Brain / the Owner ruling) | `decisions.md#L97` | 2026-12-04 23:56 MST — the Owner approves a shorting, futures and betting research track (t293u) |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md` | mentions 1 line(s): L18; e.g. “- Used by FUNDING-CARRY only (FC-2 units BTC-BN, ETH-BN, TOP25-BN). SHORT-ALLOWED and HEDGE do not read these ” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 3 line(s): L5, L56, L59; e.g. “- the Owner, Lead Brain's chat, 2026-12-05 00:57:37 MST (t310u): "More history and more coins it is, then." The request,” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 3 line(s): L2, L19, L35; e.g. “STATUS: DRAFT, NOT LOCKED, NOT RUN. Written 2026-12-05 13:41 MST (America/Denver) by the Crypto Backtester exe” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md` | mentions 1 line(s): L18; e.g. “- Used by FUNDING-CARRY only (FC-2 units BTC-BN, ETH-BN, TOP25-BN). SHORT-ALLOWED and HEDGE do not read these ” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 3 line(s): L5, L56, L59; e.g. “- the Owner, Lead Brain's chat, 2026-12-05 00:57:37 MST (t310u): "More history and more coins it is, then." The request,” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/drafts/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 3 line(s): L2, L19, L35; e.g. “STATUS: DRAFT, NOT LOCKED, NOT RUN. Written 2026-12-05 13:41 MST (America/Denver) by the Crypto Backtester exe” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md` | mentions 1 line(s): L18; e.g. “- Used by FUNDING-CARRY only (FC-2 units BTC-BN, ETH-BN, TOP25-BN). SHORT-ALLOWED and HEDGE do not read these ” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md` | mentions 3 line(s): L5, L56, L59; e.g. “- the Owner, Lead Brain's chat, 2026-12-05 00:57:37 MST (t310u): "More history and more coins it is, then." The request,” |
| 2026-12-05 | Amendment / addendum | `backtests/2026-12-06-fc-fastcheck/prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md` | mentions 3 line(s): L2, L19, L35; e.g. “STATUS: DRAFT, NOT LOCKED, NOT RUN. Written 2026-12-05 13:41 MST (America/Denver) by the Crypto Backtester exe” |
| 2026-12-05 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-review.md` | mentions 11 line(s): L1, L10, L19, L54, L66, L83 (+5 more); e.g. “# Overseer 3: shorts-futures set v2 review (SHORT-ALLOWED, FUNDING-CARRY, HEDGE; CODE LOCK v2 d0a2d135)” |
| ~2026-12-05 00:07 | Code lock / hashes | `backtests/2026-12-05-shorts-futures-set/prereg/COPY-SHAS.txt` |  |
| ~2026-12-05 00:29 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/data/` | 1957 files (code, logs, data, results csv, charts) |
| ~2026-12-05 00:29 | Study folder (grouped) | `backtests/2026-12-06-hedge-v2/data/` | 1957 files (code, logs, data, results csv, charts) |
| ~2026-12-05 00:36 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/_bodies.py` |  |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-FUNDING-CARRY.md` | mentions 5 line(s): L25, L27, L53, L55, L70; e.g. “- Prices (SHORT-ALLOWED signals and marks, HEDGE spot leg and regime): Coinbase Exchange public USD candles th” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-HEDGE.md` | listed in the catalog (prereg_path); mentions 10 line(s): L1, L2, L15, L25, L27, L51 (+4 more); e.g. “# PREREG HEDGE: short perp against a BTC/ETH/SOL holding only in four-mood NERVOUS / FREE FALL (8 variants)” |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/PREREG-SHORT-ALLOWED.md` | mentions 5 line(s): L26, L28, L74, L76, L91; e.g. “- Prices (SHORT-ALLOWED signals and marks, HEDGE spot leg and regime): Coinbase Exchange public USD candles th” |
| ~2026-12-05 00:48 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/_compose.py` |  |
| ~2026-12-05 00:48 | PREREG / plan | `backtests/2026-12-06-fc-fastcheck/prereg/PREREG-FUNDING-CARRY.md` | mentions 5 line(s): L25, L27, L53, L55, L70; e.g. “- Prices (SHORT-ALLOWED signals and marks, HEDGE spot leg and regime): Coinbase Exchange public USD candles th” |
| ~2026-12-05 00:49 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/lock_sf.sh` |  |
| 2026-12-05 00:49 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L230` | shorts-futures PREREG SHORT-ALLOWED (20 variants, Holm m = 20, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) (sha 45fd6b1c928b) |
| 2026-12-05 00:49 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L231` | shorts-futures PREREG FUNDING-CARRY (12 variants, Holm m = 12, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) (sha fbc6676a33da) |
| 2026-12-05 00:49 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L232` | shorts-futures PREREG HEDGE (8 variants, Holm m = 8, DSR n_trials 314; BACKTEST ONLY; OKX data-only, no OKX fee row) (sha aea3a93cbea6) |
| 2026-12-05 00:50 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L233` | shorts-futures CODE LOCK (40 files chmod 444) after synthetic self-test 37 / 37 PASS (sha ec86e12f817c) |
| ~2026-12-05 00:51 | Appendix A (counts) | `backtests/2026-12-05-shorts-futures-set/APPENDIX-A-counts.json` |  |
| 2026-12-05 00:51 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L234` | shorts-futures APPENDIX A: Block A counts only (no return/P&L/stop outcome), power flags at POWER_N = 67 (sha f2d3309ae017) |
| ~2026-12-05 00:52 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/REVIEW-PACKET-for-O3.md` | mentions 8 line(s): L10, L23, L40, L47, L55, L100 (+2 more); e.g. “- prereg/PREREG-SHORT-ALLOWED.md, PREREG-FUNDING-CARRY.md, PREREG-HEDGE.md (chmod 444)” |
| ~2026-12-05 01:00 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/terms/` | 43 files (code, logs, data, results csv, charts) |
| ~2026-12-05 01:23 | README | `backtests/2026-12-05-shorts-futures-set/README.md` | mentions 3 line(s): L1, L12, L40; e.g. “# shorts-futures set — SHORT-ALLOWED, FUNDING-CARRY, HEDGE” |
| ~2026-12-05 01:23 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/SOURCES-WORDING-FC-AMENDMENTS.md` |  |
| ~2026-12-05 13:07 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/data-binance/` | 59949 files (code, logs, data, results csv, charts) |
| ~2026-12-05 13:08 | Appendix A (counts) | `backtests/2026-12-05-shorts-futures-set/APPENDIX-FC-W-counts-prelock.json` |  |
| ~2026-12-05 13:41 | Amendment / addendum | `backtests/2026-12-05-shorts-futures-set/prereg/AMENDMENT-DRAFT-SHAS.txt` |  |
| ~2026-12-05 13:46 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/lock_fc_amend.sh` |  |
| ~2026-12-05 13:46 | Study file | `backtests/2026-12-05-shorts-futures-set/prereg/lock_fc_amend_chain.sh` |  |
| 2026-12-05 13:46 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L287` | shorts-futures FC AMENDMENT FC-1 (Binance funding/kline data admitted as DATA ONLY under the 00:58 MST rule change; separate data-binance/ MANIFEST; BACKTEST ONLY) (sha dd402a973db8) |
| 2026-12-05 13:46 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L288` | shorts-futures FC AMENDMENT FC-2 (FUNDING-CARRY widened: Binance Vision history from 2020-01, BitMEX not measured; point-in-time monthly top-25 USDT perps by 30-day quote (sha a0360da28df1) |
| 2026-12-05 13:46 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L289` | shorts-futures FC AMENDMENT FC-3 (set-wide DESCRIPTIVE per-trade output + Rising/Sideways/Falling market-conditions split per findings/market-regimes/REGIME-RULE.md, the Owner' (sha cd9ed33adb0c) |
| ~2026-12-05 13:49 | Code lock / hashes | `backtests/2026-12-05-shorts-futures-set/prereg/CODE-HASHES.sha256` |  |
| ~2026-12-05 13:49 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/selftest/` | 2379 files (code, logs, data, results csv, charts) |
| 2026-12-05 13:49 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L291` | shorts-futures CODE LOCK v2 (49 files chmod 444) after synthetic self-test 52 / 52 PASS (FC amendments FC-1, FC-2) (sha d0a2d13530a3) |
| ~2026-12-05 13:50 | Appendix A (counts) | `backtests/2026-12-05-shorts-futures-set/APPENDIX-FC-W-counts.json` |  |
| ~2026-12-05 13:50 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/REVIEW-PACKET-for-O3-v2.md` | mentions 4 line(s): L31, L58, L66, L115; e.g. “/ prereg/PREREG-HEDGE.md / aea3a93cbea67883abca24b5a5f8206e984edfe86d63d8e7bd7d8d46fd5d251f /” |
| 2026-12-05 13:50 | PREREG-LOG: Appendix A | `backtests/PREREG-LOG.md#L293` | shorts-futures APPENDIX FC-W: Block A counts only for 21 FC variants (n, N_eff cluster/weeks, power flags at POWER_N 67 OKX / 138 BN; no return/P&L/funding-level statisti (sha 64111adfac31) |
| 2026-12-05 14:03 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L297` | short-allowed clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, NOT EXECUTABLE BY the Owner, research only; all review conditions accepted as binding (OKX proxy  (sha eed0a9f8482a) |
| 2026-12-05 14:03 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L298` | funding-carry clearance: LEAD-BRAIN (CFO) key — status CLEARED, BACKTEST RUN ONLY, effectively descriptive, NOT EXECUTABLE BY the Owner; all review conditions accepted as binding ( (sha eed0a9f8482a) |
| 2026-12-05 14:06 | PREREG-LOG row | `backtests/PREREG-LOG.md#L299` | shorts-futures log correction, report only: the notes field of the 13:49 MST shorts-futures lock row holds pasted text from another set's row, which adds extra pipe chara (sha 88bea476b407) |
| ~2026-12-05 14:28 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/results/` | 88 files (code, logs, data, results csv, charts) |
| ~2026-12-05 14:30 | Study file | `backtests/2026-12-05-shorts-futures-set/report/make_report.py` |  |
| 2026-12-06 | Study file | `backtests/2026-12-05-shorts-futures-set/raw/sources/NOTES-2026-12-06.md` | mentions 4 line(s): L3, L13, L15, L31; e.g. “Fetched by the Crypto Backtester with curl (HTTP 200) after WebFetch confirmed the text. Research only; no acc” |
| 2026-12-06 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-06-hedgev2-cb5-cb23-prereg-review.md` | mentions 9 line(s): L1, L7, L8, L9, L36, L46 (+3 more); e.g. “# Overseer 3 review: HEDGE-V2, CB-5 trend harness, CB-23 TA/Fib preregs (prereg review, NOT a key)” |
| 2026-12-06 15:03 | PREREG-LOG: run complete | `backtests/PREREG-LOG.md#L302` | shorts-futures SA RUN COMPLETE (short-allowed; train 14:22:30-14:25:02 MST, holdout once 14:25:03-14:28:40 MST on 2026-12-05, after the 14:03 MST second key; driver run_s (sha ea3e154b9867) |
| ~2026-12-06 15:09 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/code/` | 50 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:12 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/raw/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:12 | Study folder (grouped) | `backtests/2026-12-06-hedge-v2/raw/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:15 | Study folder (grouped) | `backtests/2026-12-05-shorts-futures-set/logs/` | 57 files (code, logs, data, results csv, charts) |
| ~2026-12-06 15:15 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/logs/hedge-v2-prereg-row.txt` | mentions 1 line(s): L1; e.g. “/ 2026-12-06 15:15 MST / shorts-futures HEDGE-V2 prereg draft filed (not locked, not run; answers Overseer 3 H” |
| ~2026-12-06 15:15 | PREREG / plan | `backtests/2026-12-05-shorts-futures-set/prereg/hedge-v2/PREREG-HEDGE-V2.md` | listed in the catalog (prereg_path); mentions 5 line(s): L1, L2, L15, L68, L71; e.g. “# PREREG HEDGE v2: stopped, risk-sized short perp hedge inside a 1x book, only in four-mood NERVOUS / FREE FAL” |
| ~2026-12-06 15:15 | Review packet for Overseer 3 | `backtests/2026-12-05-shorts-futures-set/prereg/hedge-v2/REVIEW-PACKET-HEDGE-V2-for-O3.md` | mentions 6 line(s): L1, L2, L5, L7, L18, L24; e.g. “# Review packet for Overseer 3: HEDGE v2 draft (shorts-futures set)” |
| 2026-12-06 15:15 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L316` | shorts-futures HEDGE-V2 prereg draft filed (not locked, not run; answers Overseer 3 H1-H5; liquidation at 40% margin level with a 2% fee, conversion fees if a deficiency  (sha 95379f7bbae1) |
| 2026-12-06 17:21 | PREREG-LOG: clearance | `backtests/PREREG-LOG.md#L362` | shorts-futures HEDGE-V2 O3 PREREG REVIEW, NOT a key (status CLEARED-WITH-CONDITIONS, BACKTEST RUN ONLY; NOT EXECUTABLE BY the Owner / research only; PREREG 95379f7bbae11314, pa (sha 79e41e2f1a2c) |
| ~2026-12-06 17:27 | PREREG / plan | `backtests/2026-12-06-hedge-v2/PREREG-HEDGE-V2-R1.md` | listed in the catalog (prereg_path); mentions 8 line(s): L1, L6, L7, L9, L30, L48 (+2 more); e.g. “# PREREG HEDGE v2, REVISION 1 (R1): fixes for Overseer 3 HV1-HV4 and conditions 1-7, new study folder” |
| ~2026-12-06 17:28 | Study folder (grouped) | `backtests/2026-12-06-hedge-v2/data-meta/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-06 17:28 | Study folder (grouped) | `backtests/2026-12-06-hedge-v2/results/` | 0 files (code, logs, data, results csv, charts) |
| 2026-12-06 17:28 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L381` | hedge-v2 PREREG R1 filed (fixes for Overseer 3 HV1-HV4 and conditions 1-7; BACKTEST RUN ONLY; NOT EXECUTABLE BY the Owner, research only; base prereg 95379f7bbae11314, review p (sha 817eafc6135d) |
| ~2026-12-06 17:29 | PREREG / plan | `backtests/2026-12-06-hedge-v2/PREREG-HEDGE-V2-R2-VENUE.md` | listed in the catalog (prereg_path); mentions 2 line(s): L1, L3; e.g. “# PREREG HEDGE v2, REVISION 2 (R2): Binance.US venue wording (replaces R1 sec 7.3 footnote rule and the "data-” |
| 2026-12-06 17:29 | PREREG-LOG: PREREG | `backtests/PREREG-LOG.md#L383` | hedge-v2 PREREG R2 filed (venue wording: Binance.US full fee and net row labelled status per owner, ranked by fee with the jurisdiction venues; Kraken stays the pa (sha 8bea19f937fb) |
| ~2026-12-06 17:36 | Study folder (grouped) | `backtests/2026-12-06-hedge-v2/code/` | 34 files (code, logs, data, results csv, charts) |
| ~2026-12-06 17:37 | Study file | `backtests/2026-12-06-hedge-v2/run.sh` |  |
| ~2026-12-06 17:37 | Study folder (grouped) | `backtests/2026-12-06-hedge-v2/selftest/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-06 17:42 | Code lock / hashes | `backtests/2026-12-06-hedge-v2/CODE-HASHES.sha256` |  |
| ~2026-12-06 17:45 | README | `backtests/2026-12-06-hedge-v2/README.md` | mentions 4 line(s): L1, L5, L6, L19; e.g. “# HEDGE v2 study folder (backtests/2026-12-06-hedge-v2/)” |
| ~2026-12-06 17:45 | Study folder (grouped) | `backtests/2026-12-06-hedge-v2/logs/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-06 17:45 | Study file | `backtests/2026-12-06-hedge-v2/logs/guard-test-codelock.md` | mentions 2 line(s): L4, L10; e.g. “Result: no other study's keys were voided. Every guard that returned valid keys on the live log still returned” |
| 2026-12-06 17:45 | PREREG-LOG: CODE LOCK | `backtests/PREREG-LOG.md#L388` | hedge-v2 CODE LOCK (code/*.py and code/*/*.py, chmod 444) after synthetic self-test 40/40 PASS (sha 083478a375fa) |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 5 line(s): L283, L623, L625, L629, L631; e.g. “3. **HEDGE.** Gist: short a perp or future against a BTC/ETH/SOL holding only during bad four-mood regimes (NE” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L979; e.g. “3. **Hedging a holding:** temporarily protecting a Bitcoin, Ethereum or Solana holding with a short during bad” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L630; e.g. “/ M-0080 / Hedging a holding / queued / queued: no locked result or finished code yet /” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L148; e.g. “/ M-0080 / Hedging a holding / queued / queued: no locked result or finished code yet /” |

Trail size: 81 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×11; Appendix A (counts) ×3; Code lock / hashes ×3; Decision (Lead Brain / the Owner ruling) ×1; FINDINGS.md section ×1; Idea / reference note ×1; Overseer review / clearance ×2; PREREG / plan ×8; PREREG-LOG row ×1; PREREG-LOG: Appendix A ×2; PREREG-LOG: CODE LOCK ×3; PREREG-LOG: PREREG ×6; PREREG-LOG: amendment ×3; PREREG-LOG: clearance ×3; PREREG-LOG: run complete ×1; README ×2; Results ×1; Review packet for Overseer 3 ×3; SOURCES.md line ×1; Study file ×10; Study folder (grouped) ×15.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
