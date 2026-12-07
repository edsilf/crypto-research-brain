# M-0032 Fibonacci time cycles

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **descriptive only**

## CFO's note

This idea says market turns might arrive after time spans counted in Fibonacci numbers (for example 8, 13, or 21 days or weeks). The idea is that those special counts mark the clock, not just the price scale. It hasn't been given a finished test of its own yet; later work on phi timing and Fibonacci-spaced buys covers related questions. There is not enough data here to say how it would have done.

| Field | Detail |
|---|---|
| Also known as | phi-fibonacci-time-cycles |
| What it is | Fibonacci time-cycle claims, researched in the Dec 3 ledger. |
| Where the idea came from | Fibonacci time-cycle literature. |
| Suggested by | Dec 3 research program |
| Pre-registered / locked | not in files |
| Run dates | not a finished backtest in the files |
| PREREG file(s) | raw/research/2026-12-03-phi-fibonacci-time-cycles.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger verdict: not enough data. No finished results.md for a dedicated time-cycle backtest was found (later WINTER-2 B and PHI-TIME cover related ideas).
- **Results files listed:** raw/research/2026-12-03-phi-fibonacci-time-cycles.md; dashboard/what-works.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-phi-fibonacci-time-cycles.md (research note; first 40 lines)</summary>

# Fibonacci time cycles and time zones (turns at Fibonacci counts or phi multiples of prior swing duration)

- Date: 2026-12-03
- Topic: Do market turns arrive at Fibonacci day counts (13, 21, 34, 55…) or at 0.618 / 1.0 / 1.618 times the previous swing's length?
- Status: draft-for-overseer-review
- Evidence strength: **weak** (essentially untested in the literature; the one rigorous test is negative)

## Plain-English summary
"Fibonacci time zones" draw vertical lines at 1, 2, 3, 5, 8, 13, 21… bars after a chosen high or low, and say turns cluster near those lines. "Time ratios" say a correction lasts 0.618, 1.0 or 1.618 times as long as the move before it.

The problem is freedom. You choose the starting bar, and Fibonacci lines become dense as the counts grow. Some line will always sit near some turn.

## Evidence
| Source | What it shows | Class |
|---|---|---|
| Batchelor & Ramyar, "Magic numbers in the Dow," Sept 2006. https://openaccess.city.ac.uk/id/eprint/16276/1/magic%20numbers%20in%20the%20dow.pdf | Tested *time* (duration) ratios as well as price ratios between successive DJIA trends, 1915–2003, by block bootstrap. Found no more significant Fibonacci clustering than chance. | measured |
| "Predicting key reversal points through Fibonacci retracements," *Journal of Management Info* 9(3), 2022. https://doi.org/10.31580/jmi.v9i3.2638 | Reported visual agreement between Fibonacci time horizons and DJIA/DJTA reversals. I did not read the full text; per the search summary it has no random-anchor control. | claim / weak measured |
| LuxAlgo library, "Fib Time Tools" (accessed 2026-12-03). https://www.luxalgo.com/library/concept/fib-time-tools/ | Practitioner page; notes evidence is sparse once anchor freedom is considered. | claim (practitioner) |
| Trading-platform tutorials (TradingView, Investopedia) | Chart examples only. | screenshot |

Not measured: I found no peer-reviewed study of Fibonacci time zones with a random-anchor null.

## How to test
Use objective swings and compute duration ratio = duration(leg i+1) / duration(leg i). Compare the hit rate within ±7.5% of {0.618, 1, 1.618} against random multiples drawn log-uniformly from [0.4, 2.6]. For time zones, take the turn dates and test whether they fall on Fibonacci bar-counts from the prior pivot more than on random integer sets of the same density. Batch 04 ran the duration-ratio version on crypto; see `2026-12-03-phi-crypto-test.md`.

Caveat on the null: a log-uniform draw of target ratios is not density-matched to real swing-duration ratios, which pile up near 1.0. Overseer 2 showed that a density-matched null (targets drawn from the observed ratios) is not uniformly harsher. On the v1 1h holdout it gave raw p ≈ 0.055, driven by ratios near 1.0 (equal-length legs), not by phi. Phi-only targets {0.618, 1.618} gave p ≈ 0.24. v2 therefore uses a neighbour-matched test (mean hit at {0.618, 1.0, 1.618} minus neighbours {0.5, 0.8, 1.25}, ±7.5% window). That test was also null (1d neighbour-diff 0, p=0.536; 1h diff +0.002, p=0.375). Do not read a time-ratio result as a phi result if it is driven by the 1.0 bin.

## Risks
- Anchor-choice and multiple-line freedom guarantee apparent hits.
- Duration ratios on daily bars are coarse; short legs produce integer-ratio artifacts (1/2, 2/3…).
- Calendar effects (weekends, month-ends) can masquerade as cycles.



</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0032.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0032.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-04-phi-golden-ratio.md` | mentions 1 line(s): L23; e.g. “/ `2026-12-03-phi-fibonacci-time-cycles.md` / Essentially untested; the one rigorous test (Dow, 1915–2003) fou” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-phi-fibonacci-time-cycles.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 1 line(s): L1; e.g. “# Fibonacci time cycles and time zones (turns at Fibonacci counts or phi multiples of prior swing duration)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-04-phi-golden-ratio-verdict.md` | mentions 1 line(s): L25; e.g. “/ Fibonacci time cycles / weak / **SHRINK to "untested"; REJECT for trading** / One bootstrap study (Dow, dail” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-04-phi-golden-ratio-review.md` | mentions 2 line(s): L7, L31; e.g. “- 2026-12-03-phi-d-winter-golden-ratio-markets.md, phi-fibonacci-retracements, phi-fibonacci-time-cycles, ph” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-04-phi-golden-ratio-review.md` | mentions 2 line(s): L16, L41; e.g. “/ 3 / Fibonacci time cycles / 0.618-1.0-1.618 duration ratios / weak / essentially untested; one measured null” |
| ~2026-12-04 23:16 | PREREG / plan | `backtests/2026-12-04-phi-designs/PREREG.md` | mentions 1 line(s): L16; e.g. “/ PHI-TIME / as above; also section 3 "Elliott Wave, Fibonacci time cycles, round-number levels" (Fibonacci ti” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | listed in the catalog (results_path); mentions 2 line(s): L289, L295; e.g. “### Fibonacci time cycles” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 2 line(s): L132, L133; e.g. “### Elliott Wave, Fibonacci time cycles, round-number levels” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1238; e.g. “/ Phi / Fibonacci time cycles / not enough data / — / raw/research/2026-12-03-phi-fibonacci-time-cycles.md /” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L590; e.g. “/ M-0032 / Fibonacci time cycles / descriptive only / descriptive-only entry: no locked rule set or code that ” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L108; e.g. “/ M-0032 / Fibonacci time cycles / descriptive only / descriptive-only entry: no locked rule set or code that ” |

Trail size: 11 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Overseer review / clearance ×3; PREREG / plan ×1; Research note ×2; Results ×1; SOURCES.md line ×1; Study file ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
