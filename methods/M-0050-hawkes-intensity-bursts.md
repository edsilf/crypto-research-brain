# M-0050 Hawkes intensity / bursts

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **descriptive only**

## CFO's note

This idea uses a burst-timing model (a Hawkes-style intensity score) to flag sudden clusters of trades. The idea is that a mathematically defined burst might be a cleaner “pulse” than a simple volume spike. It hasn't been given a finished results file; the study folder has a plan and runner but no results write-up. There is not enough data yet to say how it would have done.

| Field | Detail |
|---|---|
| Also known as | pulse-hawkes-intensity; pulse-majors-clockwork-hawkes |
| What it is | Hawkes-process intensity / burst timing as a pulse feature. |
| Where the idea came from | Pulse Hawkes research. |
| Suggested by | Dec 3 pulse research |
| Pre-registered / locked | test_plan in backtests/2026-12-03-pulse-majors-clockwork-hawkes/ |
| Run dates | no results.md in the folder |
| PREREG file(s) | raw/research/2026-12-03-pulse-hawkes-intensity.md; backtests/2026-12-03-pulse-majors-clockwork-hawkes/test_plan.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data. The majors-clockwork-hawkes folder has a plan and runner but no results.md.
- **On disk now (backtests/2026-12-03-pulse-majors-clockwork-hawkes):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** not in files (no results.md)
- **Charts:** not in files

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0050.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0050.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-03-pulse-theories.md` | mentions 1 line(s): L14; e.g. “/ 2 / Trade-arrival intensity / Hawkes processes / Self-excitation in trade arrivals is well documented (mostl” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-hawkes-intensity.md` | listed in the catalog (prereg_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-03-pulse-theories-verdict.md` | mentions 1 line(s): L5; e.g. “inputs: 2026-12-03-batch-03-pulse-theories.md, 2026-12-03-pulse-inter-trade-gaps.md, 2026-12-03-pulse-hawkes-i” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-03-pulse-theories-review.md` | mentions 1 line(s): L8; e.g. “- 2026-12-03-pulse-hawkes-intensity.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-03-pulse-theories-review.md` | mentions 1 line(s): L4; e.g. “batch: 03 — order-flow "pulse" theories (Researcher files: batch-03 index, pulse-inter-trade-gaps, pulse-hawke” |
| 2026-12-03 22:09 | PREREG-LOG row | `backtests/PREREG-LOG.md#L23` | 2026-12-03-pulse-majors-clockwork-hawkes (sha e3b54ec28bb2) |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-pulse-set/AMENDMENT-1-2026-12-04-SOURCES-GUARD.md` | mentions 1 line(s): L9; e.g. “- Research basis named by the entry: raw/research/2026-12-03-pulse-inter-trade-gaps.md, -pulse-hawkes-intensit” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/run.sh` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/deviations.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/run_majors.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/test_plan.md` | listed in the catalog (prereg_path) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pulse-veto-baseline/test_plan.md` | mentions 1 line(s): L7; e.g. “2026-12-03-batch-03-pulse-theories.md, pulse-inter-trade-gaps.md, pulse-hawkes-intensity.md (Researcher, 2026-” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-04 23:15 | Study file | `backtests/RERUN-NOTES.md` | mentions 1 line(s): L5; e.g. “- pulse-majors-clockwork-hawkes: `bash run.sh`” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L10; e.g. “/ 3 / Majors clockwork share + clock-aware Hawkes n (spec 2) / RUN `2026-12-03-pulse-majors-clockwork-hawkes` ” |
| ~2026-12-06 15:04 | PREREG / plan | `backtests/2026-12-06-pulse-taker-flow/PREREG.md` | mentions 1 line(s): L11; e.g. “/ S2 majors clockwork / Hawkes plan (Researcher spec 2) / backtests/2026-12-03-pulse-majors-clockwork-hawkes/t” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L123, L129; e.g. “### Hawkes intensity / bursts” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L151; e.g. “- **Source:** no outside link. These came from the Owner asking Lead Brain for more ways to test pulse (Dec 4, 9:29 PM M” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1219, L1304; e.g. “/ Pulse / Hawkes intensity / bursts / not enough data / — / raw/research/2026-12-03-pulse-hawkes-intensity.md ” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L600; e.g. “/ M-0050 / Hawkes intensity / bursts / descriptive only / descriptive-only entry: no locked rule set or code t” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L118; e.g. “/ M-0050 / Hawkes intensity / bursts / descriptive only / descriptive-only entry: no locked rule set or code t” |

Trail size: 30 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×1; Dashboard row ×1; FINDINGS.md section ×1; Overseer review / clearance ×3; PREREG / plan ×3; PREREG-LOG row ×1; Research note ×2; Results ×1; SOURCES.md line ×1; Study file ×16.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
