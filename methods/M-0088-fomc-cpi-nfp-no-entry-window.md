# M-0088 FOMC / CPI / NFP no-entry window

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Timing** · Status: **forward paper**

## CFO's note

This is a risk veto, not an entry rule: it skips new entries around major US data and policy days such as NFP, FOMC, and CPI. The idea is that those events can be unusually jumpy, so standing aside might reduce damage. Overseers kept it as a veto only. A small paper book that mixed this with weekend timing was slightly ahead after a handful of closed trades (about +2.3%), far too few for a verdict, so there is not enough data to score it as a standalone method. A separate test that tries to fade the event itself is M-0089.

| Field | Detail |
|---|---|
| Also known as | macro no-entry; timing_macro_weekend; K2 windows |
| What it is | A risk veto that skips new entries around NFP, FOMC and CPI. This is not an entry rule. Dec 9, 2026 is also a no-entry day for paper methods until the FOMC time is verified. |
| Where the idea came from | Macro event risk. |
| Suggested by | Dec 3 research / overseers; later COST-RULE FOMC-DEC9 |
| Pre-registered / locked | preregs under backtests/preregs/2026-12-04-macro-no-entry-windows-prereg.md (windows / K2 insufficient amendment) |
| Run dates | paper fleet snapshot Dec 4, 11:12 PM MST (related timing_macro_weekend book) |
| PREREG file(s) | backtests/preregs/2026-12-04-macro-no-entry-windows-prereg.md; backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md; paper: timing_macro_weekend.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data / veto only
- **In plain words:** Overseers kept this as a risk veto only, not an entry rule. Ledger: not enough data as a standalone method. Paper-fleet CEX book timing_macro_weekend as of Dec 4, 11:12 PM MST: open 4, closed 7, return +2.26%, equity $1,022.54 (too few for a verdict). A separate fade-the-event test is M-0089.
- **Results files listed:** raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md; dashboard/what-works.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0089](M-0089-fomc-cpi-nfp-fade.md) FOMC / CPI / NFP fade (tested)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0088.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0088.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/preregs/macro-no-entry-windows-prereg-amendment-20261203-2348-WINDOWS-K2-INSUFFICIENT.md` | mentions 1 line(s): L14; e.g. “# Amendment to (d) macro no-entry windows: both windows kept, primary PENDING, K2 rewritten, INSUFFICIENT labe” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md` | listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-timing-backtests-review.md` | mentions 1 line(s): L21; e.g. “**All four entry strategies FAIL and are REJECT as trades. The FAILs hold at the looser adopted Advanced defau” |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L50` | paper-fleet timing_macro_weekend/v1 (sha b3a64e3d02f1) |
| 2026-12-03 23:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L98` | veto spec (d) macro no-entry windows FOMC/CPI/NFP, veto-value layer, m=4 (sha 925f13164b42) |
| 2026-12-03 23:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L111` | DATED AMENDMENT (d): Amendment to (d) macro no-entry windows: both windows kept, primary PENDING, K2 rewritten, INSUFFICIENT label (sha 4c06102e59bb) |
| 2026-12-04 | Study file | `backtests/COST-RULE-2026-12-04-0808-CEX-HASH-RESTORE-AND-LATE-EXITS.md` | mentions 2 line(s): L34, L65; e.g. “/ timing_macro_weekend@v1 / ded66eb77fee2e3447082de63ad8f749b4a2b4df006efc56dcb90a5b78e8de92 /” |
| 2026-12-04 | Study file | `backtests/COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md` | listed in the catalog (prereg_path) |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md` | mentions 1 line(s): L24; e.g. “Already registered and therefore referenced, not re-specified: the macro plan and its Amendments 1-4 (macro sp” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-macro-no-entry-windows-prereg.md` | listed in the catalog (prereg_path); mentions 2 line(s): L22, L29; e.g. “/ fleet veto (trend entries vetoed [event - 2 h, event + 4 h] and on UTC weekends) / `backtests/paper-fleet/pr” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/2026-12-04-veto-filter-prereg-amendment-20261203-2352-LEAD-BRAIN-DECISIONS-PATTERNPLUS-MACRO-GECKO.md` | mentions 1 line(s): L10; e.g. “## 2. (d) macro no-entry windows” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` | mentions 2 line(s): L49, L69; e.g. “/ (d) macro no-entry windows / SHRINK / veto only; historical arm contaminated and insufficient; forward arm n” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md` | mentions 1 line(s): L114; e.g. “- **(d) macro no-entry windows — SHRINK.** Tighten-only courtesy. Statistical arms are INSUFFICIENT (unproven)” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-midday-window-review.md` | mentions 1 line(s): L54; e.g. “- XRP short x3 (trend_momentum, pulse_fade, timing_macro_weekend): target, 15:00Z bar. TRUMP short control: ta” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-morning-window-review.md` | mentions 1 line(s): L65; e.g. “- Defect A (stops not enforced): the fleet runs that ended 09:56 UTC and 15:00 UTC log "BLOCKED: code rules ha” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` | mentions 1 line(s): L78; e.g. “/ (d) macro no-entry windows / SHRINK (insufficient by construction) / Veto tightens only; G1 unreachable (abo” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 1 line(s): L25; e.g. “/ Other frozen preregs that mention Jupiter only as part of the shared DEX cost wording (444; not a fee table)” |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/timing_macro_weekend.md` | listed in the catalog (prereg_path); spec file; mentions 2 line(s): L1, L18; e.g. “# Pre-registration: timing_macro_weekend v1 (experimental, segment cex)” |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 1 line(s): L5; e.g. “2. Turn each surviving veto/filter into a precise pre-registered rule spec for the Backtester: rug-dev veto, l” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | listed in the catalog (results_path); mentions 12 line(s): L456, L490, L509, L510, L511, L512 (+6 more); e.g. “- (d) Macro no-entry windows: SHRINK / SHRINK / SHRINK. Tightens only. Needs about 3 years of forward events t” |
| ~2026-12-06 18:38 | README | `backtests/paper-fleet/README.md` | mentions 1 line(s): L49; e.g. “/ timing_macro_weekend / experimental / trend entries vetoed −2h/+4h around FOMC/CPI/NFP (`macro_calendar.csv`” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L637; e.g. “/ M-0088 / FOMC / CPI / NFP no-entry window / forward paper / forward paper only: needs live or forward data; ” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L155; e.g. “/ M-0088 / FOMC / CPI / NFP no-entry window / forward paper / forward paper only: needs live or forward data; ” |

Trail size: 23 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×2; Dashboard row ×1; Idea / reference note ×1; Overseer review / clearance ×6; PREREG / plan ×2; PREREG-LOG row ×2; PREREG-LOG: amendment ×1; README ×1; Research note ×2; Results ×1; Study file ×4.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
