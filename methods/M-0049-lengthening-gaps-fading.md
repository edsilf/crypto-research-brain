# M-0049 Lengthening gaps = fading

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **forward paper**

## CFO's note

This flag treats lengthening gaps between trades as a sign that interest is fading. The idea is that if trades arrive further and further apart, a move may be running out of buyers or sellers. The December 3 study folder has a plan but no finished results file. A small paper-trading book was slightly ahead after a handful of closed trades (about +2.9% after eight closes on the regular-exchange book), which is far too few for a verdict. There is not enough data yet to say how this does.

| Field | Detail |
|---|---|
| Also known as | pulse_fade; pulse-lengthening-gaps-fading |
| What it is | Treat lengthening inter-trade gaps as a fading-interest flag. |
| Where the idea came from | Pulse inter-trade gap research. |
| Suggested by | Dec 3 pulse research |
| Pre-registered / locked | test_plan in backtests/2026-12-03-pulse-lengthening-gaps-fading/ |
| Run dates | Paper fleet snapshot Dec 4, 2026, 11:12 PM MST; no results.md in the Dec 3 folder |
| PREREG file(s) | backtests/2026-12-03-pulse-lengthening-gaps-fading/test_plan.md; paper: backtests/paper-fleet/preregistration/pulse_fade.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data. The Dec 3 study folder has a plan and run scripts but no results.md. Paper fleet as of Dec 4, 11:12 PM MST: CEX open 4, closed 8, return +2.87%, equity $1,028.67; DEX book blocked after 1 closed trade, +0.66%, equity $1,006.60. Far too few paper trades for a verdict.
- **On disk now (backtests/2026-12-03-pulse-lengthening-gaps-fading):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** dashboard/what-works.md; folder has no results.md
- **Charts:** not in files
- **Related methods / re-tests:** [M-0047](M-0047-gap-regularity.md) Gap regularity (clockwork flag) (forward paper)

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0049.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0049.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-pulse-lengthening-gaps-fading/test_plan-amendment-20261203-2215.md` | mentions 1 line(s): L1; e.g. “# Amendment to test_plan.md (lengthening gaps = fading, Overseer-2 spec) — written 2026-12-03 ~22:16 America/D” |
| 2026-12-03 | Amendment / addendum | `backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` | mentions 1 line(s): L4; e.g. “- Applies to the six DEX methods (trend_momentum_dex, pulse_veto_dex, pulse_fade_dex, lineage_graveyard, smart” |
| 2026-12-03 | Study file | `backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md` | mentions 2 line(s): L25, L42; e.g. “- pulse_fade_dex (needs 1h bars and a trade tape)” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-03-pulse-theories.md` | mentions 3 line(s): L31, L97, L110; e.g. “/ 1c. Lengthening gaps = fading → skip/exit / **REJECT** (O1-1b) / **REJECT** (untested; pre-registered test s” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-inter-trade-gaps.md` | mentions 2 line(s): L50, L55; e.g. “4. **"Lengthening gaps = fading" — pre-registered test candidate (Overseer 2).** Credit: Crypto Overseer 2, re” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-03-pulse-theories-verdict.md` | mentions 2 line(s): L13, L20; e.g. “Reasons in one paragraph: the Researcher's classification holds up on checking. Every measured result that tou” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 1 line(s): L112; e.g. “/ "Lengthening gaps = fading" / REJECT, untested / Not newly tested / Still REJECT /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-03-pulse-theories-review.md` | mentions 2 line(s): L19, L131; e.g. “- Gap regularity ("ragged = human, clockwork = machine"), "lengthening gaps = fading", Hawkes branching ratio ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 1 line(s): L256; e.g. “/ 1c Lengthening gaps = fading / REJECT / not re-tested / No new evidence. Stays rejected. /” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-03-pulse-theories-review.md` | mentions 3 line(s): L25, L77, L94; e.g. “/ 1c / Lengthening gaps = fading / REJECT / No study found, no test run. Untested, so unusable as an entry or ” |
| 2026-12-03 22:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L6` | pulse lengthening-gaps=fading (Overseer-2 spec) (sha 588ac8c56ec4) |
| 2026-12-03 22:08 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L17` | 2026-12-03-pulse-lengthening-gaps-fading amendment (sha acdc699a9f1b) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L49` | paper-fleet pulse_fade/v1 (sha 3608913ff624) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L55` | paper-fleet pulse_fade_dex/v1 (sha b899336b5691) |
| 2026-12-04 | Study file | `backtests/COST-RULE-2026-12-04-0808-CEX-HASH-RESTORE-AND-LATE-EXITS.md` | mentions 1 line(s): L33; e.g. “/ pulse_fade@v1 / 6f18e034b7cc6d2c2b6d86451d0a39b69c08d8d3868d7eb49331ae8ed68da5c0 /” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-midday-window-review.md` | mentions 1 line(s): L54; e.g. “- XRP short x3 (trend_momentum, pulse_fade, timing_macro_weekend): target, 15:00Z bar. TRUMP short control: ta” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-morning-window-review.md` | mentions 1 line(s): L65; e.g. “- Defect A (stops not enforced): the fleet runs that ended 09:56 UTC and 15:00 UTC log "BLOCKED: code rules ha” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 2 line(s): L22, L25; e.g. “/ `backtests/paper-fleet/preregistration/pulse_fade_dex.md` (444) / fill clause ~line 21; cost model ~lines 93” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/run.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/paper-fleet/preregistration/pulse_fade.md` | listed in the catalog (prereg_path); mentions 2 line(s): L1, L18; e.g. “# Pre-registration: pulse_fade v1 (experimental, segment cex)” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/deviations.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/legC.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/run_fading.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/run_legC.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pulse-lengthening-gaps-fading/test_plan.md` | listed in the catalog (prereg_path); mentions 1 line(s): L1; e.g. “# Pre-registered test: "lengthening gaps = fading" (Overseer 2 spec) — PRE-REGISTERED 2026-12-03 (file mtime i” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/RERUN-NOTES.md` | mentions 1 line(s): L4; e.g. “- pulse-lengthening-gaps-fading: `bash run.sh` (Leg A Kraken, Leg B MELT pre-migration, Leg C locked spec-7 ME” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L9; e.g. “/ 2 / Lengthening gaps = fading (Overseer 2 pre-reg + Researcher spec 7) / RUN `2026-12-03-pulse-lengthening-g” |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/pulse_fade_dex.md` | mentions 2 line(s): L1, L18; e.g. “# Pre-registration: pulse_fade_dex v1 (experimental, segment dex)” |
| ~2026-12-06 15:04 | PREREG / plan | `backtests/2026-12-06-pulse-taker-flow/PREREG.md` | mentions 2 line(s): L12, L13; e.g. “/ S3 fading plan (Overseer 2 spec; Researcher spec 7) / backtests/2026-12-03-pulse-lengthening-gaps-fading/tes” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | listed in the catalog (results_path); mentions 18 line(s): L115, L469, L478, L480, L489, L493 (+12 more); e.g. “### Lengthening gaps = fading” |
| ~2026-12-06 18:38 | README | `backtests/paper-fleet/README.md` | mentions 2 line(s): L48, L58; e.g. “/ pulse_fade / experimental / trend entries; longs skipped / exited when buy gaps lengthen (Overseer 2 fading ” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1218, L1304; e.g. “/ Pulse / Lengthening gaps = fading / not enough data / — / raw/research/2026-12-03-pulse-inter-trade-gaps.md ” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L599; e.g. “/ M-0049 / Lengthening gaps = fading / forward paper / forward paper only: needs live or forward data; no hist” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L117; e.g. “/ M-0049 / Lengthening gaps = fading / forward paper / forward paper only: needs live or forward data; no hist” |

Trail size: 44 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×2; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×1; Overseer review / clearance ×7; PREREG / plan ×2; PREREG-LOG row ×3; PREREG-LOG: amendment ×1; README ×1; Research note ×2; Results ×1; Study file ×22.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
