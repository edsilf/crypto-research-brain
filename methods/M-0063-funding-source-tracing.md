# M-0063 Funding-source tracing

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **descriptive only**

## CFO's note

This idea traces where a new token’s first money came from, including throwaway funding chains, and would use that as a veto or a signal. The idea is that a wallet funded only moments before a launch may be a higher-risk pattern. The original study folder has a plan and runner but no results file. A later, tighter classification test is queued as M-0147 and has not produced results yet. There is not enough data yet to judge this version.

| Field | Detail |
|---|---|
| Also known as | whale-funding-source-tracing; throwaway-funding-chain-veto |
| What it is | Trace funding sources / throwaway funding chains as a veto or signal. |
| Where the idea came from | Whale lineage research. |
| Suggested by | Dec 3 whale research |
| Pre-registered / locked | test_plan in backtests/2026-12-03-throwaway-funding-chain-veto/ |
| Run dates | no results.md in the folder |
| PREREG file(s) | raw/research/2026-12-03-whale-funding-source-tracing.md; backtests/2026-12-03-throwaway-funding-chain-veto/test_plan.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data. The throwaway-funding-chain-veto folder has a plan and runner but no results.md.
- **On disk now (backtests/2026-12-03-throwaway-funding-chain-veto):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** not in files (no results.md)
- **Charts:** not in files

No result tables exist for this method in the files (see status and plain-words outcome above).

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0063.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0063.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-bloodline-sort-audit.md` | mentions 1 line(s): L9; e.g. “builds_on: 2026-12-03-whale-funding-source-tracing.md, 2026-12-03-whale-rug-deployer-graveyard.md, 2026-12-03-” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-fresh-wallet-pre-event-funding.md` | mentions 1 line(s): L9; e.g. “builds_on: batch 02 funding-source tracing (backward funder walks). This file is about funding timing relative” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-worked-lineage-traces.md` | mentions 1 line(s): L9; e.g. “builds_on: batch 02 funding-source tracing (method, CEX dead-ends, service-address over-merge). This file cont” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 2 line(s): L3, L22; e.g. “topic: Batch 2 — Whale lineage (funding-source tracing, rug-dev graveyards, smart-money following, tools)” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-backtest-specs.md` | mentions 1 line(s): L94; e.g. “## Test B — Funding-source tracing (sensitivity + veto flag)” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-funding-source-tracing.md` | listed in the catalog (prereg_path); mentions 1 line(s): L13; e.g. “# Funding-source tracing (3 hops back)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-02-whale-lineage-verdict.md` | mentions 1 line(s): L24; e.g. “/ 1 / Funding-source tracing (<=3 hops) / (a) for clustering scammers on ETH/BSC (Huynh); no (a) for Solana/EV” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-whale-deep-review.md` | mentions 1 line(s): L126; e.g. “/ Funding-source tracing / SHRINK; CEX dead ends, over-merging / Real traces show the same failures (FixedFloa” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-02-whale-lineage-review.md` | mentions 2 line(s): L8, L44; e.g. “- 2026-12-03-whale-funding-source-tracing.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-whale-deep-review.md` | mentions 2 line(s): L74, L221; e.g. “- The audit of the hype post's sort is accurate as far as I can reproduce: every leg that depends on funding-s” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-02-whale-lineage-review.md` | mentions 2 line(s): L17, L79; e.g. “/ 1 / Funding-source tracing (<=3 hops) / SHRINK / Real method in measured scam datasets; no study shows tradi” |
| 2026-12-03 22:13 | PREREG-LOG row | `backtests/PREREG-LOG.md#L35` | 2026-12-03-throwaway-funding-chain-veto (sha 9dc8bd0f8227) |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-rug-dev-veto-prereg.md` | mentions 1 line(s): L23; e.g. “/ throwaway funding-chain veto / `backtests/2026-12-03-throwaway-funding-chain-veto/test_plan.md` / `9dc8bd0f8” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/fetch_trace.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-throwaway-funding-chain-veto/data/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/run.sh` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/run_throwaway.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-throwaway-funding-chain-veto/test_plan.md` | listed in the catalog (prereg_path) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-04 23:15 | Study file | `backtests/RERUN-NOTES.md` | mentions 1 line(s): L9; e.g. “- throwaway-funding-chain-veto: `bash run.sh [target_devs] [time_cap_s]` (Solana public RPC, resumable)” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 2 line(s): L16, L18; e.g. “/ 9 / Throwaway funding-chain / funded <10 min veto (backup worked lineage traces) / RUN (bounded sample) `202” |
| ~2026-12-06 15:04 | PREREG / plan | `backtests/2026-12-06-throwaway-funding-veto/PREREG.md` | mentions 1 line(s): L6; e.g. “Plan `backtests/2026-12-03-throwaway-funding-chain-veto/test_plan.md` (sha256 9dc8bd0f8227138c41b0b3d12b003a7d” |
| ~2026-12-06 15:05 | Review packet for Overseer 3 | `backtests/2026-12-06-throwaway-funding-veto/REVIEW-PACKET-for-O3.md` | mentions 2 line(s): L9, L10; e.g. “/ Dec 3 plan (F1 kept) / 2026-12-03-throwaway-funding-chain-veto/test_plan.md / 9dc8bd0f8227138c41b0b3d12b003a” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L167, L173; e.g. “### Funding-source tracing” |
| ~2026-12-06 18:38 | README | `backtests/paper-fleet/README.md` | mentions 1 line(s): L59; e.g. “/ lineage_graveyard / experimental / trend entries vetoed if the pump.fun creator wallet has >=3 MELT high-ris” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L172, L1224, L1304; e.g. “**Throwaway funding-chain veto (MELT dev wallets, mints Dec 9, 2024 to Feb 28, 2025).** A classification scree” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L106, L613; e.g. “/ M-0147 / Throwaway funding-chain veto v2 (MELT dev wallets) / tested; CLASSIFICATION SCREEN; INSUFFICIENT SA” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L131; e.g. “/ M-0063 / Funding-source tracing / descriptive only / descriptive-only entry: no locked rule set or code that” |

Trail size: 37 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Overseer review / clearance ×5; PREREG / plan ×3; PREREG-LOG row ×1; README ×1; Research note ×6; Results ×1; Review packet for Overseer 3 ×1; Study file ×16; Study folder (grouped) ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
