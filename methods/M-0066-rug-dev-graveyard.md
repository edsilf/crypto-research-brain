# M-0066 Rug-dev graveyard

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **tested**

## CFO's note

This is a negative filter: it flags new tokens whose deployer has a prior high-risk or “rug” history. The idea is that a deployer who has burned people before may be riskier next time. The set-aside check did not pass as a trading filter: it caught only a small share of the high-risk tokens (about 1,001 of 10,675) and also flagged some tokens that were not in that high-risk group (32 of 495). A paper book had only one closed trade, too few for a new verdict. This has not passed as a trading filter so far.

| Field | Detail |
|---|---|
| Also known as | rug-deployer-graveyard; lineage_graveyard; rug-dev veto |
| What it is | Flag tokens whose deployer has a prior rug / high-risk history (negative filter). |
| Where the idea came from | Deployer graveyard screen. |
| Suggested by | Dec 3 whale research |
| Pre-registered / locked | Dec 3 plan; later freeze amendment 2026-12-04 08:02; preregs under backtests/preregs/ |
| Run dates | Dec 3, 2026 backtest; paper fleet snapshot Dec 4, 11:12 PM MST |
| PREREG file(s) | backtests/preregs/2026-12-04-rug-dev-veto-prereg.md; paper: backtests/paper-fleet/preregistration/lineage_graveyard.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** The pre-registered holdout did not pass as a trading filter. Holdout precision 88.19%; recall 9.38%; FPR 7.58%; rugs caught 1,001/10,675; good tokens wrongly flagged 32/495; t=4.66. Paper-fleet DEX book: blocked, 1 closed trade, +0.64%, equity $1,006.39 (too few for a verdict). Later veto preregs exist with freeze/unknown-cost amendments.
- **On disk now (backtests/2026-12-03-rug-deployer-graveyard):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-rug-deployer-graveyard/results.md; raw/research/2026-12-03-whale-rug-deployer-graveyard.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-03-rug-deployer-graveyard/results.md</summary>

# Rug-deployer graveyard — negative-filter backtest (MELT, public data)

Run: 2026-12-03 22:23 . Rerun: `bash run.sh` in this folder (fetches data if absent, parses, runs, rewrites this file and results.json; reruns append to `runs` in results.json and a row to ../LEDGER.md).

## Hypothesis
A token whose dev wallet (or dev funder proxy) previously launched a high-risk token is itself high-risk more often than other tokens; vetoing it improves a baseline buy-every-launch set. Negative filter only, never a buy signal. Pre-registered in `test_plan.md` (written before any flag-vs-label statistic; deviations in `deviations.md`).

## Source note
`raw/research/2026-12-03-whale-rug-deployer-graveyard.md`; overseer-1/2/3 batch-02 verdicts (SHRINK, negative filter only, time split + placebo + matched early-state baseline).

## Data
MELT (Hu et al., arXiv 2602.13480; github.com/git-disl/MELT; CC BY-NC 4.0). Endpoints: raw.githubusercontent.com/git-disl/MELT/master/data/label/label.csv; Google Drive files named in the MELT README (pre_migration_tx.zip, bundle.zip) via drive.usercontent.google.com/download?id=...; see `../_shared/fetch_melt.sh`. 41470 labelled migrated pump.fun tokens, migration dates 2024-12-09 to 2025-02-28. Only tokens that migrated to Raydium are in the data (survivorship). Chronological split at migration date 2025-01-30 (70/30 by token order): in-sample 29028 tokens, holdout 12442.

## Method
Dev wallet = first trader of the mint transaction. Funder proxy = dev's first-signature signer from MELT bundle.zip (CEX signers removed by MELT); only one hop is available publicly (3-hop funder walk: not measured, needs Solana RPC history). Graveyard at decision time (token's migration time) = earlier tokens labelled high-risk with a 24 h label-availability delay. Variants: DEV (same dev wallet, >=k graveyard tokens) and DEV_OR_FUNDER (same dev wallet or same funder proxy). k in 1..3. In-sample selection rule: max precision with >=100 flagged and lift lower bound >1.

**Selection result:** rule satisfied = True; chosen variant **DEV**, k = **3**.

### In-sample configuration table
| variant | k | flagged | precision | recall | FPR | lift (95% CI) |
|---|---|---|---|---|---|---|
| DEV | 1 | 2674 | 85.00% | 9.39% | 8.33% | 1.02 (1.00–1.04) |
| DEV | 2 | 1898 | 86.62% | 6.79% | 5.28% | 1.04 (1.02–1.06) |
| DEV | 3 | 1574 | 87.42% | 5.68% | 4.11% | 1.05 (1.03–1.07) |
| DEV_OR_FUNDER | 1 | 9521 | 85.99% | 33.81% | 27.72% | 1.05 (1.04–1.06) |
| DEV_OR_FUNDER | 2 | 8402 | 86.62% | 30.06% | 23.35% | 1.05 (1.04–1.07) |
| DEV_OR_FUNDER | 3 | 7872 | 86.99% | 28.28% | 21.28% | 1.06 (1.05–1.07) |

## Results — in-sample (n=29028, base rate high-risk 83.42%)

| | flagged | not flagged |
|---|---|---|
| high-risk (rug) | TP 1376 | FN 22839 |
| not high-risk (medium+low) | FP 198 | TN 4615 |

- precision 87.42% (Wilson 95% 85.69%–88.97%); recall 5.68%; false-positive rate 4.11%; flagged 1574 (5.42% of tokens); flaggable at all (>=1 graveyard match) 9.21%
- lift 1.051 (95% CI 1.031–1.072); Mantel-Haenszel OR stratified by early-state terciles 0.942 (0.796–1.116)
- strict view (high vs low only): flagged GOOD tokens 73 of 1383 good; rugs caught 1376 of 24215
- return impact, costs 2%/side FLOOR (measured DEX all-in missing; provisional): mean ln net multiple all -1.0924, kept -1.0883, flagged -1.1653; kept-minus-all 0.0041 (day-block 95% CI -0.0007–0.0090); median net return all -69.18%, kept -69.06%, flagged -71.78%; winsorised mean net return all -22.15%, kept -21.64%; raw (outlier-driven) mean net return all 241568.80%, kept 255420.05%; Welch t (unflagged minus flagged) 2.56
- return impact, costs 4%/side (2x hurdle): mean ln net multiple all -1.1325, kept -1.1283, flagged -1.2053; kept-minus-all 0.0041 (day-block 95% CI -0.0007–0.0090); median net return all -70.39%, kept -70.27%, flagged -72.89%; winsorised mean net return all -25.21%, kept -24.72%; raw (outlier-driven) mean net return all 232084.15%, kept 245391.79%; Welch t (unflagged minus flagged) 2.56

## Results — holdout (n=12442, base rate high-risk 85.80%)

| | flagged | not flagged |
|---|---|---|
| high-risk (rug) | TP 1001 | FN 9674 |
| not high-risk (medium+low) | FP 134 | TN 1633 |

- precision 88.19% (Wilson 95% 86.19%–89.94%); recall 9.38%; false-positive rate 7.58%; flagged 1135 (9.12% of tokens); flaggable at all (>=1 graveyard match) 13.74%
- lift 1.031 (95% CI 1.008–1.054); Mantel-Haenszel OR stratified by early-state terciles 0.914 (0.737–1.134)
- strict view (high vs low only): flagged GOOD tokens 32 of 495 good; rugs caught 1001 of 10675
- return impact, costs 2%/side FLOOR (measured DEX all-in missing; provisional): mean ln net multiple all -1.1471, kept -1.1324, flagged -1.2928; kept-minus-all 0.0148 (day-block 95% CI 0.0085–0.0210); median net return all -71.00%, kept -70.62%, flagged -74.72%; winsorised mean net return all -27.14%, kept -25.21%; raw (outlier-driven) mean net return all -13.99%, kept -10.84%; Welch t (unflagged minus flagged) 4.66
- return impact, costs 4%/side (2x hurdle): mean ln net multiple all -1.1871, kept -1.1725, flagged -1.3328; kept-minus-all 0.0148 (day-block 95% CI 0.0085–0.0210); median net return all -72.14%, kept -71.77%, flagged -75.71%; winsorised mean net return all -30.00%, kept -28.14%; raw (outlier-driven) mean net return all -17.37%, kept -14.33%; Welch t (unflagged minus flagged) 4.66

## Baselines and controls (holdout)

- Dev-identity permutation placebo (n=1000): observed precision 88.19% on 1135 flagged; placebo mean precision 85.69%, 95th pct 87.21%, mean flagged 1251.1; **p = 0.0050**
- Random equal-size flag sets: mean precision 85.76% (2.5–97.5 pct 83.79%–87.58%)

### Walk-forward view: lift by migration month (frozen rule)
| month | tokens | flagged | precision | base rate | lift (95% CI) |
|---|---|---|---|---|---|
| 2024-12 | 8794 | 306 | 80.07% | 78.95% | 1.01 (0.96–1.07) |
| 2025-01 | 21716 | 1358 | 89.54% | 85.78% | 1.05 (1.03–1.07) |
| 2025-02 | 10960 | 1045 | 87.66% | 85.03% | 1.03 (1.01–1.06) |

## Pass criteria (holdout, pre-registered) and verdict
| criterion | result |
|---|---|
| >=100 flagged tokens | PASS |


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0066.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

NOT APPLICABLE because it classifies DEX token launches that the five the Owner's jurisdiction spot venues do not list (NOT EXECUTABLE BY the Owner there); no fills were simulated.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested on a limited-period token-launch / on-chain cohort (not a continuous Coinbase or Kraken price series), so there is no 1-, 5- or 10-year book

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0066.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the rug-dev graveyard study is a classification of DEX token launches (`backtests/2026-12-03-rug-deployer-graveyard/data/label.csv`); the tokens have no Coinbase daily close for the REGIME-RULE label and no trades were kept.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-rug-deployer-graveyard/test_plan-amendment-20261203-2215.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` | mentions 1 line(s): L4; e.g. “- Applies to the six DEX methods (trend_momentum_dex, pulse_veto_dex, pulse_fade_dex, lineage_graveyard, smart” |
| 2026-12-03 | Study file | `backtests/COST-RULE-2026-12-03-2353-DEX-SOURCES-JUPITER-GECKO-DROPPED.md` | mentions 2 line(s): L26, L43; e.g. “- lineage_graveyard (needs 1h bars)” |
| 2026-12-03 | Amendment / addendum | `backtests/preregs/rug-dev-veto-prereg-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST.md` | mentions 4 line(s): L2, L3, L4, L14; e.g. “id: rug-dev-veto-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-bloodline-sort-audit.md` | mentions 1 line(s): L9; e.g. “builds_on: 2026-12-03-whale-funding-source-tracing.md, 2026-12-03-whale-rug-deployer-graveyard.md, 2026-12-03-” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 3 line(s): L3, L24, L39; e.g. “topic: Batch 2 — Whale lineage (funding-source tracing, rug-dev graveyards, smart-money following, tools)” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-backtest-specs.md` | mentions 1 line(s): L80; e.g. “## Test A — Rug-dev graveyard (negative filter)” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-rug-deployer-graveyard.md` | listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-whale-deep-review.md` | mentions 1 line(s): L125; e.g. “/ Rug-dev graveyard / ROTTEN veto / SHRINK, negative filter only, lift unmeasured / ROTTEN = veto, "moderate" ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-02-whale-lineage-review.md` | mentions 3 line(s): L10, L36, L46; e.g. “- 2026-12-03-whale-rug-deployer-graveyard.md” |
| 2026-12-03 | Idea / reference note | `references/2026-12-03-ref-mikoggez-night-desk-solana-sniper.md` | mentions 1 line(s): L81; e.g. “- **Backtester:** an existing pre-registered test already covers check 9 (funder/dev linked to graveyard) on M” |
| 2026-12-03 22:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L7` | rug-deployer graveyard filter (MELT) (sha ee2024720047) |
| 2026-12-03 22:08 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L18` | 2026-12-03-rug-deployer-graveyard amendment (sha 4198b2fc8ad5) |
| 2026-12-03 22:27 | PREREG-LOG row | `backtests/PREREG-LOG.md#L56` | paper-fleet lineage_graveyard/v1 (sha 88f75c7c6e8e) |
| 2026-12-03 23:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L95` | veto spec (a) rug-dev veto: forward pump.fun cohort, R3/R2/R1 m=3 (sha 0d6591b70c4f) |
| 2026-12-03 23:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L108` | DATED AMENDMENT (a): Amendment to (a) rug-dev veto: unknown = veto, forward veto only, DEX cost sources, cohort edge, FREEZE status (sha 03009912e48e) |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md` | mentions 2 line(s): L15, L24; e.g. “/ rug-dev-veto / creator wallet with >= 3 earlier HIGH-risk tokens (frozen MELT graveyard plus forward labels)” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-launch-bundle-screen-prereg.md` | mentions 1 line(s): L34; e.g. “- **Cohort, sampling, entry, exit, label HIGH/GOOD/MEDIUM, pool-price method:** identical to `2026-12-04-rug-d” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-rug-dev-veto-prereg.md` | listed in the catalog (prereg_path); mentions 4 line(s): L2, L3, L17, L20; e.g. “id: rug-dev-veto” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/rug-dev-veto-and-launch-bundle-screen-prereg-amendment-20261204-0802-FREEZE.md` | mentions 3 line(s): L3, L5, L7; e.g. “file: rug-dev-veto-and-launch-bundle-screen-prereg-amendment-20261204-0802-FREEZE.md” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` | mentions 2 line(s): L46, L55; e.g. “/ (a) rug-dev veto / SHRINK / forward, DEX paper only; classification gates only; unknown creator must be veto” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md` | mentions 2 line(s): L23, L111; e.g. “/ (a) rug-dev-veto / 2026-12-04-rug-dev-veto-prereg.md / 0d6591b70c4fce124bcd77f5e20c1042ad5de14c75b586d242914” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` | mentions 2 line(s): L11, L75; e.g. “/ (a) rug-dev-veto / 0d6591b70c4fce124bcd77f5e20c1042 / match /” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 1 line(s): L25; e.g. “/ Other frozen preregs that mention Jupiter only as part of the shared DEX cost wording (444; not a fee table)” |
| 2026-12-04 08:03 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L128` | DATED FREEZE AMENDMENT (a)/(b) shared: sampling byte K, tercile cuts, and pool-price METHOD restated; values/exact RPC procedure PENDING (sha 448032204f48) |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/deviations.md` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/run_detail.json` |  |
| ~2026-12-04 23:14 | Strategy note | `strategies/rug-funding-wallet-graveyard.md` | mentions 1 line(s): L18; e.g. “Related research already lives in `raw/research/` (whale / rug-deployer files) and `backtests/2026-12-03-rug-d” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study folder (grouped) | `backtests/2026-12-03-rug-deployer-graveyard/probe/` | 6 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-rug-deployer-graveyard/results.json` |  |
| ~2026-12-04 23:15 | Results | `backtests/2026-12-03-rug-deployer-graveyard/results.md` | listed in the catalog (results_path); mentions 1 line(s): L9; e.g. “`raw/research/2026-12-03-whale-rug-deployer-graveyard.md`; overseer-1/2/3 batch-02 verdicts (SHRINK, negative ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/run.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/run.sh` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/run_graveyard.py` |  |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-rug-deployer-graveyard/test_plan.md` | mentions 1 line(s): L9; e.g. “2026-12-03-whale-rug-deployer-graveyard.md; reviews overseer-1/2/3 batch-02 (verdict SHRINK: negative filter o” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study file | `backtests/RERUN-NOTES.md` | mentions 1 line(s): L8; e.g. “- rug-deployer-graveyard, launch-bundle-screen, clean-creator-history: `bash run.sh`” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L12; e.g. “/ 5 / Rug-deployer graveyard negative filter (batch-02 graveyard) / RUN `2026-12-03-rug-deployer-graveyard` / ” |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/lineage_graveyard.md` | listed in the catalog (prereg_path); spec file; mentions 4 line(s): L1, L10, L19, L21; e.g. “# Pre-registration: lineage_graveyard v1 (experimental, segment dex)” |
| ~2026-12-04 23:15 | Study file | `raw/seed-plan.md` | mentions 1 line(s): L145; e.g. “/ Safety / filters / Pulse, rug, launch, and macro research and tests under `raw/research/` and `backtests/` (” |
| 2026-12-06 | Study file | `backtests/STATUS-CB1-2026-12-06.md` | mentions 1 line(s): L9; e.g. “/ Rug-deployer graveyard / DONE and SUPERSEDED: Dec 3 MELT run FAILED the bar (criteria 2 and 4); FINDINGS say” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 4 line(s): L16, L94, L305, L322; e.g. “Scope of this block: the 15 catalog methods with status "tested" from M-0040 to M-0082 in catalog order: M-004” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L358; e.g. “### M-0066 Rug-dev graveyard” |
| ~2026-12-06 08:24 | Study folder (grouped) | `backtests/2026-12-03-rug-deployer-graveyard/data/` | 45615 files (code, logs, data, results csv, charts) |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 3 line(s): L5, L7, L23; e.g. “/ 2026-12-03 21:54 / Rug-deployer graveyard negative filter (MELT) / 2026-12-03-rug-deployer-graveyard / 2024-” |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L14; e.g. “M-0014 (S1, skip small targets), M-0016 (S1, fee cap), M-0018 (Short-only plus skip small targets), M-0021 (Wi” |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 2 line(s): L5, L26; e.g. “2. Turn each surviving veto/filter into a precise pre-registered rule spec for the Backtester: rug-dev veto, l” |
| ~2026-12-06 18:23 | Study file | `HOME.md` | mentions 1 line(s): L104; e.g. “/ Safety / filters / [[safety/risk-limits]] and the pulse, rug, launch, and macro files already under `raw/res” |
| ~2026-12-06 18:24 | Study file | `safety/rug-dev-graveyard.md` | mentions 2 line(s): L13, L14; e.g. “- `raw/research/2026-12-03-whale-rug-deployer-graveyard.md` and related whale files” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/DATA-INDEX.md` | mentions 1 line(s): L41; e.g. “- Filter tests (no dollar path): `2026-12-03-launch-bundle-screen`, `2026-12-03-rug-deployer-graveyard`.” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 6 line(s): L183, L190, L453, L469, L482, L519; e.g. “### Rug-dev graveyard” |
| ~2026-12-06 18:38 | README | `backtests/paper-fleet/README.md` | mentions 1 line(s): L59; e.g. “/ lineage_graveyard / experimental / trend entries vetoed if the pump.fun creator wallet has >=3 MELT high-ris” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L171; e.g. “### Wallet lineage (who funded a wallet, rug-dev graveyards, launch bundles)” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1226, L1304; e.g. “/ Lineage / whale / Rug-dev graveyard / doesn't / The pre-registered holdout did not pass. Holdout precision 8” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L104, L616; e.g. “/ M-0066 / Rug-dev graveyard / tested / The pre-registered holdout did not pass as a trading filter. Holdout p” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L134; e.g. “/ M-0066 / Rug-dev graveyard / tested / tested on a limited-period token-launch / on-chain cohort (not a conti” |

Trail size: 65 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×4; Dashboard row ×2; FINDINGS.md section ×1; Idea / reference note ×4; Overseer review / clearance ×5; PREREG / plan ×4; PREREG-LOG row ×3; PREREG-LOG: amendment ×3; README ×1; Research note ×5; Results ×3; SOURCES.md line ×1; Strategy note ×1; Study file ×26; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
