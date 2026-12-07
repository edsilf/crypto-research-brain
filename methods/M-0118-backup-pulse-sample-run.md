# M-0118 Backup pulse sample run (what a pulse looks like on public trades)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **descriptive only**

## CFO's note

This is a read-only sample of about 90,000 public Coinbase and Kraken trade prints, showing what “pulse” features look like in raw trades: clustered timestamps, 10-second rhythm, same-size streams, and one-minute buy/sell imbalance. It is a method demonstration, not a trading test; reviewers accepted the demo and rejected using those sample numbers for trading. One illustration: most Bitcoin prints shared a timestamp or sat in a multi-print stamp, and 10-second labels were almost all “ragged,” not clockwork. Burst scores in that sample used the full-sample average, so they are not evidence of an edge. This has not been shown to make money.

| Field | Detail |
|---|---|
| Also known as | backup-pulse-sample; pulse sample run; same-size rhythm; TFI sample |
| What it is | A read-only pull of about 90,000 public Coinbase and Kraken trade prints measuring taker-event grouping, 10-second rhythm labels, same-size streams, buy bursts and one-minute trade-flow imbalance. |
| Where the idea came from | Pulse Desk measurements plus the literature's better versions; Backup Researcher deep dive H. |
| Suggested by | Backup Crypto Researcher (revised after Overseers 1/2/3, Dec 3, 2026) |
| Pre-registered / locked | No prereg for the sample; the scaled follow-up prereg is M-0119 |
| Run dates | Pulled about 9:49-9:51 PM MST, Dec 3, 2026; revision filed about 10:27 PM MST |
| PREREG file(s) | raw/research/2026-12-03-backup-pulse-sample-run.md; raw/research/backup-pulse-sample/README.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** tiny single sample, in-sample illustration, not an edge test
- **In plain words:** Method demo only (Overseers: method demo ACCEPTED; any trading use of the numbers REJECTED). Coinbase BTC: 57.0% of prints share a timestamp with the previous print (Kraken BTC 53.1%); 78.3% of prints sit in a multi-print timestamp; 40,000 BTC prints = 17,200 taker events (2.326x). 10-second rhythm labels: BTC 152 of 165 windows ragged, 0 clockwork. Same-minute flow imbalance correlated +0.22 to +0.32 on all five series; next adjacent minute: BTC -0.165, ETH +0.046, Kraken -0.210, WIF -0.027, BONK -0.184. Burst thresholds used full-sample mean + 3 sd (look-ahead), so the burst t-stats are not evidence.
- **On disk now (raw/research/backup-pulse-sample):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** raw/research/backup-pulse-sample/results.json; raw/research/2026-12-03-backup-pulse-sample-run.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0119](M-0119-backup-pulse-scaled-test.md) Backup pulse scaled test (rush-order veto, forced-flow pause) (queued); [M-0048](M-0048-ragged-gaps-as-human.md) Ragged gaps as 'human' (tested)

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-backup-pulse-sample-run.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
topic: Pulse deep-dive H — sample run: measuring "pulse" on public Coinbase/Kraken trades (code + data in backup-pulse-sample/)
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: H1 ACCEPT as a method demo (batching, event grouping, explain ≠ predict). H2 REJECT — no trading use of any sample number.
evidence_strength: measured but tiny and in-sample (illustration of method, not an edge test)
---

# Change log (revision 2026-12-03)
- 57% wording tightened: it is the share of prints that **share a timestamp with the previous print**. Added the share of prints sitting in a multi-print timestamp: **78.3% Coinbase BTC, 71.25% Kraken BTC** (O2 #1).
- Inflation stated both ways: **2.326x all prints** (40,000 / 17,200) and **2.55x for buys** (20,948 buy prints / 8,221 buy events; 2.548 exactly). 50.4% of Coinbase BTC taker events are a single print (O2, O3).
- Burst test disclosure: the threshold was the **full-sample mean + 3 sd, which is look-ahead**. BONK's threshold is 1.76 buys/10 s (mean 0.111) and WIF's 2.78, so almost any activity on a quiet book counts. The BONK/WIF burst t-stats are not evidence. BTC had 1 episode (O1 #3, O2, O3).
- TFI next-minute: BONK and WIF re-reported on **adjacent minutes only**. v1 paired non-adjacent minutes: 1,183 of BONK's and 341 of WIF's v1 pairs were not adjacent. Adjacent: BONK −0.184 (n = 1,307), WIF −0.027 (n = 1,600). BTC/ETH/Kraken had no gaps, so they are unchanged (O1 code audit).
- $20/$30 BTC drips re-labelled as aggregated $10 fills (O3).
- Kraken: 9 duplicate trade_ids noted; negligible effect (53.03% vs 53.07% same-timestamp share) (O3).
- `results.json` mtime is **2026-12-03 22:05:21 MST**. My last write in this folder was 21:56–21:58 MST. I did not write it at 22:05; it was most likely an Overseer rerun in place. O1 reports its rerun output is identical as parsed JSON. I have not modified it. Corrections live in `verify_overseer_numbers.py` / `verify_overseer_numbers.json` (written 22:22 MST).
- Framing: any trading use of these numbers is REJECTED. The scale-up plan moved to a frozen prereg (`backup-pulse-scaled/`).

# Plain-English summary
I pulled ~90k public trade prints (no keys, no trading) from Coinbase (BTC, ETH, WIF, BONK) and Kraken (BTC) on 2026-12-03 around 9:50 PM MST. I ran the pulse measurements the Pulse Desk describes, plus the literature's better versions. This is a **method demo** on Coinbase/Kraken proxies. The Owner buys on a spot venue (per owner), which this sample does not cover. Full tables and reproduce steps: `backup-pulse-sample/README.md`. Raw data: `backup-pulse-sample/data/`.

# Headline numbers (my run; method facts only)
- **Batching:** on Coinbase BTC, 57.0% of prints share a timestamp with the previous print (Kraken BTC 53.1%), and **78.3%** of prints sit in a multi-print timestamp (Kraken 71.25%). 40,000 BTC prints = 17,200 taker events (**2.326x**; max 162 prints in one order). Buy prints overstate buy orders **2.55x** (sells 2.12x). 50.4% of BTC events are single prints. O3's fresh pull later that night matched: BTC 57.3%, 2.342 prints/event; SOL 45.3%.
- **10-s rhythm labels:** BTC 152 of 165 windows "ragged", 0 "clockwork". WIF/BONK had zero taker buys in 81–93% of 10-s windows, so they can't be scored.
- **Same size, ragged timing:** 918 single-print 0.00019392-BTC (~$10) buys in 27.7 min, gap CV 2.28. The CV mostly reflects sub-second clumping: median gap 0.082 s, 596 of 917 gaps < 0.5 s. The ~$20/~$30 sizes are aggregates of the same fill. Size repetition flags what timing misses.
- **Bursts → next 60 s (look-ahead threshold; not evidence):** BTC 1 episode, ETH 10, Kraken 7, WIF 330 (+3.55 bps, naive t 2.14), BONK 662 (−0.65 bps, t −0.81). The threshold used full-sample mean + 3 sd. On BONK/WIF it means 2–3 buys in 10 s. Overlapping, pre-cost, last-trade prices.
- **Trade-flow imbalance:** same-minute corr +0.22 to +0.32 on all five. Next adjacent minute: BTC −0.165, ETH +0.046, Kraken −0.210, WIF −0.027, BONK −0.184. None is a usable positive. BONK's negative is consistent with bid-ask bounce on last-trade prices.

# Scaling up
Superseded by the frozen pre-registration `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md` (hash in `backup-pulse-sample/PREREG-HASH-LOG.md`), with feasibility in `backup-pulse-scaled/FEASIBILITY.md`.

# Risks
Short windows, one evening, no costs, last-trade price bounce, no wallet IDs on CEX, look-ahead burst threshold, wrong venue (not Binance.US).



</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0118.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0118.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-pulse-deep.md` | mentions 2 line(s): L28, L42; e.g. “- Scaled test: frozen prereg `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md` (sha256 in `backup” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-bots-fake-the-heartbeat.md` | mentions 1 line(s): L30; e.g. “/ **My run** (`backup-pulse-sample/same_size_rhythm.json`) / Coinbase BTC-USD 0.00019392-BTC buys: n = 918 in ” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-sample-run.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 3 line(s): L3, L22, L32; e.g. “topic: Pulse deep-dive H — sample run: measuring "pulse" on public Coinbase/Kraken trades (code + data in back” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-signed-flow-imbalance.md` | mentions 1 line(s): L35; e.g. “/ **My run** (`backup-pulse-sample/`; method demo only, no trading use) / Same-minute corr(TFI, return): BTC +” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-tool-stack-devices.md` | mentions 1 line(s): L31; e.g. “/ Rush orders / burst / Same as gaps, grouped by timestamp / Implemented: `backup-pulse-sample/analyze_pulse.p” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-whale-execution-footprints.md` | mentions 1 line(s): L33; e.g. “/ **My run** (2026-12-03, `backup-pulse-sample/`) / Coinbase BTC-USD: 918 single-print buys of exactly 0.00019” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md` | mentions 5 line(s): L4, L5, L57, L115, L124; e.g. “subject: Backup Researcher "pulse deep" batch (index + 8 files + backup-pulse-sample/)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 3 line(s): L14, L15, L158; e.g. “- 2026-12-03-backup-pulse-sample-run.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 2 line(s): L4, L205; e.g. “batch: Backup pulse deep dive (Backup Crypto Researcher; index 2026-12-03-backup-batch-pulse-deep.md plus eigh” |
| 2026-12-03 22:31 | PREREG-LOG row | `backtests/PREREG-LOG.md#L59` | backup-pulse-scaled (Backup Researcher) (sha a960772f504d) |
| 2026-12-04 | Research note | `raw/research/2026-12-04-crosscheck-backup-deep-dives.md` | mentions 1 line(s): L163; e.g. “Backup files: `…backup-pulse-sample-run.md`, `backup-pulse-sample/README.md`. Different angle: (a) my own code” |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-pulse-sample/PROGRESS.md` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-pulse-sample/fetch_trades.py` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-pulse-sample/results.json` | listed in the catalog (results_path) |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-pulse-sample/same_size_rhythm.json` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-pulse-sample/same_size_rhythm.py` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-pulse-sample/verify_overseer_numbers.json` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-pulse-sample/verify_overseer_numbers.py` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-pulse-sample/PREREG-HASH-LOG.md` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-pulse-sample/README.md` | listed in the catalog (prereg_path) |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-pulse-sample/analyze_pulse.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `raw/research/backup-pulse-sample/data/` | 5 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-pulse-sample/fetch.log` |  |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L667; e.g. “/ M-0118 / Backup pulse sample run (what a pulse looks like on public trades) / descriptive only / descriptive” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L185; e.g. “/ M-0118 / Backup pulse sample run (what a pulse looks like on public trades) / descriptive only / descriptive” |

Trail size: 25 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Overseer review / clearance ×3; PREREG-LOG row ×1; Research note ×18; Results ×1; Study file ×1; Study folder (grouped) ×1.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
