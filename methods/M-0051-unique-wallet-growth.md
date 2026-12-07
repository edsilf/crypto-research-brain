# M-0051 Unique-wallet growth

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **tested**

## CFO's note

This idea follows tokens that show a growing number of unique buyers or unique wallets. The idea is that a widening buyer base might be healthier than a move driven by a few wallets. The best controlled “follow the unique buyer” test lost money in every one of 32 out-of-sample setups. This hasn't worked so far in the tests we ran.

| Field | Detail |
|---|---|
| Also known as | pulse-unique-wallets; fresh-token AUC unique buyers |
| What it is | Follow tokens with growing unique buyers / unique-wallet counts. |
| Where the idea came from | Pulse unique-wallet research. |
| Suggested by | Dec 3 pulse research |
| Pre-registered / locked | Dec 3, 2026 |
| Run dates | Dec 3, 2026 |
| PREREG file(s) | raw/research/2026-12-03-pulse-unique-wallets.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files on the ledger line
- **In plain words:** The best controlled follow-the-unique-buyer test lost money in every one of 32 out-of-sample configurations. Ledger: doesn't. Folder results: backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/results.md.
- **On disk now (backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** raw/research/2026-12-03-pulse-unique-wallets.md; backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/results.md
- **Charts:** not in files

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0051-T1:** changes more than timing — not a pure timing variant: Recycled-buyer count among the top 20 early buyers
- **M-0051-T2:** changes more than timing — not a pure timing variant: Fast-wallet pool size
- **M-0051-T3:** changes more than timing — not a pure timing variant: Persistent wallet cohorts

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/results.md</summary>

# Results — fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster-adjusted unique buyers (spec 5), MELT substitute cohort
Run: 2026-12-03T22:30:17.995587-07:00

**Hypothesis (spec 3):** inter-buy gap features add detection value for WT1 wash-like tokens beyond size/netting features. **(spec 5):** cluster-adjusted unique buyers add predictive value beyond early-curve state.
**Source:** Researcher specs 3 and 5 (`raw/research/2026-12-03-pulse-backtest-specs.md`); plan `test_plan.md` (sha256 in `../PREREG-LOG.md`).
**Data:** MELT pre-migration pump.fun transactions (public, CC BY-NC 4.0); cohort = creation days 2025-02-15 to 2025-02-28 (14 days; train 2025-02-15..2025-02-21, holdout 2025-02-22..2025-02-28); 2579 tokens with >= 50 curve trades in first 60 min; extension steps: none needed.
**Venue:** DEX (Solana pump.fun bonding curve), migrated tokens only. **cost_model:** binding rule 2026-12-03 22:20 — DEX pass/fail = max(measured all-in, 2%/side), also at 2x (4%/side); measured components (swap fee, priority/gas, tips, MEV, slippage) are NOT available, so no net result is counted; return figures are GROSS and labelled so. CEX rows (Binance.US/Kraken/Coinbase): not applicable (unlisted tokens).
**Rerun:** `bash run.sh`

Tokens used for AUC (>= 11 buys in first 15 min, all features defined): 2218 (train 1330, holdout 888); excluded for undefined features: 361. WT1-positive share: train 0.999, holdout 0.998.

## Spec 3 detection (WT1 label), holdout ROC-AUC
| feature set | train AUC | holdout AUC |
|---|---|---|
| gap | 0.958 | 0.532 |
| size_netting | 0.998 | 0.669 |
| combined | 1.000 | 0.475 |

**The pre-registered WT1 label is degenerate on this cohort** (>=99.8% of tokens with >= 50 curve trades have at least one MELT 'zero' record in 60 min; the holdout has only a couple of negatives), so the AUCs above are not interpretable as a detection test.
- Gap-only holdout AUC 0.532 (bootstrap 95% 0.409-0.663).
- Combined − size/netting AUC: -0.1941, day-block bootstrap 95% interval -0.3407 to -0.0474 (1,000 draws) → gap features do NOT add detection value on this holdout.

### EXPLORATORY (post-hoc, not pre-registered) graded label: zero-record share of curve trades >= training median (0.077)
Holdout AUC: gap 0.577, size/netting 0.658, combined 0.653; combined − size/netting 95% bootstrap interval -0.0164 to 0.0059. Exploratory only: not counted toward any verdict.

- Return test (paper buy at 15 min, exits +15 min/+60 min/+24 h): **not measured** (MELT has migrated tokens only, no price path after migration, no measured DEX costs).

## Spec 5 unique buyers
- Median share of raw unique buyers removed by clustering (co-sign, same first-signature signer, same Jito bundle; one-hop funder only): 0.079 (IQR 0.044-0.216), over 2579 tokens.

| rule (top 10% of training) | holdout signals | high-risk rate (base) | GROSS mean ln(1+ret) vs all | GROSS Welch t vs rest |
|---|---|---|---|---|
| A | 115 | 0.530 (0.699) | -0.790 vs -0.785 | -0.059 |
| B | 113 | 0.531 (0.699) | -0.784 vs -0.785 | 0.002 |
| C | 128 | 0.711 (0.699) | -1.072 vs -0.785 | -3.599 |
| D | 113 | 0.469 (0.699) | -0.689 vs -0.785 | 1.059 |

Spec-5 success (t > 3 on NET 60-minute return and D beats C): **not measured** (no net return or 60-minute path available; no measured DEX costs). Gross columns are survivorship-biased (all MELT tokens migrated), ln(1+return_ratio) horizon undocumented in MELT, winsorised at training 1/99 pct.

**Verdict:** detection leg: NOT EVALUABLE (pre-registered WT1 label degenerate; exploratory graded label: combined−size/netting interval -0.0164 to 0.0059, i.e. no measured gain from gap features); trading legs: BLOCKED (returns/costs not measured). n_trials = 3 models (spec 3) + 4 rules (spec 5). DSR/PBO: null (detection/filter study). Pending Overseer review.


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0051.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

NOT APPLICABLE because it scores pump.fun DEX tokens that none of the five the Owner's jurisdiction spot venues list; NOT EXECUTABLE BY the Owner on those venues.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested on a limited-period token-launch / on-chain cohort (not a continuous Coinbase or Kraken price series), so there is no 1-, 5- or 10-year book

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0051.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the unique-wallet test scores pump.fun tokens on a launch cohort (`backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/`, AUC on cohort features); the tokens have no Coinbase daily close for the REGIME-RULE label and the study kept no per-trade log.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-03-pulse-theories.md` | mentions 1 line(s): L15; e.g. “/ 3 / Unique-wallet / unique-buyer counts on new tokens / Counts are cheap to inflate and often coordinated (M” |
| 2026-12-03 | Overseer review / clearance | `raw/research/2026-12-03-pulse-8no0x8-demo-review.md` | mentions 1 line(s): L67; e.g. “- Counts of wallets/transactions are what manipulators inflate (see `2026-12-03-pulse-unique-wallets.md`); the” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-unique-wallets.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-03-pulse-theories-verdict.md` | mentions 1 line(s): L5; e.g. “inputs: 2026-12-03-batch-03-pulse-theories.md, 2026-12-03-pulse-inter-trade-gaps.md, 2026-12-03-pulse-hawkes-i” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-03-pulse-theories-review.md` | mentions 2 line(s): L9, L74; e.g. “- 2026-12-03-pulse-unique-wallets.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 1 line(s): L258; e.g. “/ 3 Unique-wallet counts / SHRINK (negative filter only; I rated the flag moderate/unvalidated, not "strong") ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-03-pulse-theories-review.md` | mentions 1 line(s): L4; e.g. “batch: 03 — order-flow "pulse" theories (Researcher files: batch-03 index, pulse-inter-trade-gaps, pulse-hawke” |
| 2026-12-03 22:09 | PREREG-LOG row | `backtests/PREREG-LOG.md#L25` | 2026-12-03-pulse-fresh-token-auc-unique-buyers (sha 3be4e3a9eb64) |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-pulse-set/AMENDMENT-1-2026-12-04-SOURCES-GUARD.md` | mentions 1 line(s): L9; e.g. “- Research basis named by the entry: raw/research/2026-12-03-pulse-inter-trade-gaps.md, -pulse-hawkes-intensit” |
| ~2026-12-04 23:14 | Study folder (grouped) | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/data/` | 1 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/run_fresh.py` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/deviations.md` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/results.md` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/run.sh` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/test_plan.md` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| ~2026-12-04 23:15 | Study file | `backtests/RERUN-NOTES.md` | mentions 1 line(s): L7; e.g. “- pulse-fresh-token-auc-unique-buyers: `bash run.sh`” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L17; e.g. “/ 10 / Fresh-token gap vs netting/size AUC (spec 3) and raw vs cluster unique buyers (spec 5) / RUN as MELT su” |
| 2026-12-06 | Study file | `backtests/STATUS-CB1-2026-12-06.md` | mentions 1 line(s): L7; e.g. “/ Fresh-token AUC and unique buyers on MELT (specs 3, 5) / DONE (M-0051); detection leg not evaluable (WT1 lab” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 5 line(s): L16, L64, L94, L253, L267; e.g. “Scope of this block: the 15 catalog methods with status "tested" from M-0040 to M-0082 in catalog order: M-004” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L336; e.g. “### M-0051 Unique-wallet growth” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 2 line(s): L21, L22; e.g. “/ 2026-12-03 22:30 / Fresh-token gap vs netting/size AUC (spec 3, MELT cohort) / 2026-12-03-pulse-fresh-token-” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L9; e.g. “- M-0051 Unique-wallet growth: Solana launch wallets; seconds-level buyer window. Data not confirmed on the bo” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L41; e.g. “- M-0051 Unique-wallet growth (tested): T1 to T3 dropped: data not in the ten-year Coinbase/Kraken set” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 3 line(s): L131, L138, L146; e.g. “### Unique-wallet growth” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L151; e.g. “- **Source:** no outside link. These came from the Owner asking Lead Brain for more ways to test pulse (Dec 4, 9:29 PM M” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L43; e.g. “- M-0051 Unique-wallet growth (tested): T1 to T3 dropped: data not in the ten-year Coinbase/Kraken set” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 4 line(s): L489, L1220, L1221, L1304; e.g. “- **Evidence:** `dashboard/what-works.md` (Smart-money copying; Unique-wallet growth; X 'Grok + smart wallets'” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L95, L601; e.g. “/ M-0051 / Unique-wallet growth / tested; not in files on the ledger line / The best controlled follow-the-uni” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L43; e.g. “- M-0051 Unique-wallet growth (tested): T1 to T3 dropped: data not in the ten-year Coinbase/Kraken set” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L119; e.g. “/ M-0051 / Unique-wallet growth / tested / tested on a limited-period token-launch / on-chain cohort (not a co” |

Trail size: 42 items. FINDINGS.md conclusion IDs mentioning this method: C-25.

By type: Amendment / addendum ×1; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×3; Overseer review / clearance ×5; PREREG / plan ×1; PREREG-LOG row ×1; Research note ×2; Results ×3; SOURCES.md line ×1; Study file ×22; Study folder (grouped) ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
