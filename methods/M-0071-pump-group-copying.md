# M-0071 Pump-group copying

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **descriptive only**

## CFO's note

This covers copying or front-running pump groups and VIP calls, or keeping an avoid list of those patterns. The idea, from the copy side, is that coordinated calls move prices; from the avoid side, that those patterns are a risk flag. Overseers rejected copying or front-running pump groups. A related Coinbase pattern-veto folder has a plan but no results file. There is not enough data for a trading verdict, and the copy-the-group path did not move forward.

| Field | Detail |
|---|---|
| Also known as | pump-group avoid list; pump-pattern-veto-coinbase |
| What it is | Copying or front-running pump groups and VIP calls, or using a pump-group avoid list / pattern veto. |
| Where the idea came from | Pump-group claims and veto ideas. |
| Suggested by | Dec 3 research / overseers |
| Pre-registered / locked | preregs under backtests/preregs/2026-12-04-pump-group-avoid-list-prereg.md (contamination / holdout-disclosure amendments) |
| Run dates | pump-pattern-veto-coinbase folder has no results.md |
| PREREG file(s) | backtests/preregs/2026-12-04-pump-group-avoid-list-prereg.md; backtests/2026-12-03-pump-pattern-veto-coinbase/test_plan.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Copying or front-running pump groups and VIP calls was rejected by the overseers. Ledger: not enough data. The Coinbase pump-pattern-veto folder has a plan but no results.md.
- **On disk now (backtests/2026-12-03-pump-pattern-veto-coinbase):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** not in files (no results.md in the pump-pattern folder)
- **Charts:** not in files

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0071.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0071.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/preregs/pump-group-avoid-list-prereg-amendment-20261203-2348-CONTAMINATION-AVOIDLIST.md` | mentions 5 line(s): L2, L3, L4, L14, L19; e.g. “id: pump-group-avoid-list-amendment-20261203-2348-CONTAMINATION-AVOIDLIST” |
| 2026-12-03 22:13 | PREREG-LOG row | `backtests/PREREG-LOG.md#L37` | 2026-12-03-pump-pattern-veto-coinbase (sha 87c80378fbcc) |
| 2026-12-03 23:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L97` | veto spec (c) pump-group avoid list: P1/P2/P3 m=4, 160-pair Coinbase universe (sha 07c9056238ce) |
| 2026-12-03 23:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L110` | DATED AMENDMENT (c): Amendment to (c) pump-group avoid list: 14-day-plan overlap disclosure, avoid-list only, unknown = veto (sha 20fdc1408a09) |
| 2026-12-03 23:50 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L117` | veto (c) AMENDMENT: 14-day pump-pattern overlap disclosure, 2026-11-19..2026-12-02 CONTAMINATED (sha 112766c77f33) |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md` | mentions 1 line(s): L17; e.g. “/ pump-group-avoid-list / 30-day avoid list after a no-catalyst pump flag / historical 180 days 2026-06-06 to ” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/2026-12-04-pump-group-avoid-list-prereg-amendment-20261203-2348-HOLDOUT-DISCLOSURE.md` | mentions 4 line(s): L1, L8, L21, L23; e.g. “# Amendment to (c) pump-group-avoid-list: disclosure of the 14-day pump-pattern run (2026-11-19 to 2026-12-02)” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-pump-group-avoid-list-prereg.md` | listed in the catalog (prereg_path); mentions 3 line(s): L2, L3, L17; e.g. “id: pump-group-avoid-list” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` | mentions 2 line(s): L48, L64; e.g. “/ (c) pump-group avoid list / SHRINK / measurement-only, historical 180d, universe look-ahead disclosed; any P” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md` | mentions 2 line(s): L25, L113; e.g. “/ (c) pump-group-avoid-list / 2026-12-04-pump-group-avoid-list-prereg.md / 07c9056238ceae1d82c0fae4d3df6fb6b06” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` | mentions 2 line(s): L13, L77; e.g. “/ (c) pump-group-avoid-list / 07c9056238ceae1d82c0fae4d3df6fb6 / match /” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 1 line(s): L25; e.g. “/ Other frozen preregs that mention Jupiter only as part of the shared DEX cost wording (444; not a fee table)” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/deviations.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/fetch_candles.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/run.sh` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/run_pump.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pump-pattern-veto-coinbase/test_plan.md` | listed in the catalog (prereg_path) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:15 | Study file | `backtests/RERUN-NOTES.md` | mentions 1 line(s): L10; e.g. “- pump-pattern-veto-coinbase: `bash run.sh`” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L15; e.g. “/ 8 / Pump-pattern veto on exchange minute data (backup coordinated pump groups) / RUN `2026-12-03-pump-patter” |
| ~2026-12-04 23:16 | Study folder (grouped) | `backtests/2026-12-03-pump-pattern-veto-coinbase/data/` | 162 files (code, logs, data, results csv, charts) |
| 2026-12-05 | Idea / reference note | `references/2026-12-05-verdict-wording-corrections.md` | mentions 1 line(s): L56; e.g. “- **Strategy-name / test-definition "avoid list" preregs:** `2026-12-04-pump-group-avoid-list-prereg.md` and i” |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 1 line(s): L5; e.g. “2. Turn each surviving veto/filter into a precise pre-registered rule spec for the Backtester: rug-dev veto, l” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L252; e.g. “### Pump-group copying” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1234, L1304; e.g. “/ Lineage / whale / Pump-group copying / not enough data / Copying or front-running pump groups and VIP calls ” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L621; e.g. “/ M-0071 / Pump-group copying / descriptive only / descriptive-only entry: no locked rule set or code that ope” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L139; e.g. “/ M-0071 / Pump-group copying / descriptive only / descriptive-only entry: no locked rule set or code that ope” |

Trail size: 36 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×2; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×2; Overseer review / clearance ×3; PREREG / plan ×3; PREREG-LOG row ×2; PREREG-LOG: amendment ×2; Research note ×1; Results ×1; Study file ×17; Study folder (grouped) ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
