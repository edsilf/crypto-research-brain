# M-0067 Launch-bundle screen

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **forward paper**

## CFO's note

This would skip new-token launches whose supply is bunched in coordinated wallets at migration. The idea is that a tightly bundled launch may be more of an insider event than an open market. There is not enough data yet for a verdict; a forward test is still pending, and the historical bundled-data cutoff may not transfer to the live screen. A paper book had no closed trades at the last snapshot.

| Field | Detail |
|---|---|
| Also known as | launch-bundle-cluster-screen; bundled_nojito |
| What it is | Skip launches whose supply is concentrated in coordinated wallets at migration. |
| Where the idea came from | Launch-bundle / insider-cluster screen (MELT data). |
| Suggested by | Dec 3 whale research |
| Pre-registered / locked | Dec 3 plan; later preregs and freeze amendment 2026-12-04 08:02 |
| Run dates | Dec 3, 2026; paper fleet snapshot Dec 4, 11:12 PM MST |
| PREREG file(s) | backtests/preregs/2026-12-04-launch-bundle-screen-prereg.md; paper: backtests/paper-fleet/preregistration/launch_bundle_screen.md |

## Results at a glance

- **Status:** forward paper (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data (forward test pending; courtesy veto only). The MELT bundled_all holdout is a different object from the live bundled_nojito screen, and the 0.40 threshold may not transfer. Paper-fleet DEX book: blocked, 0 closed trades, $1,000.
- **On disk now (backtests/2026-12-03-launch-bundle-screen):** results.md: yes; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** backtests/2026-12-03-launch-bundle-screen/results.md; raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of backtests/2026-12-03-launch-bundle-screen/results.md</summary>

# Launch bundle / insider-cluster screen — negative-filter backtest (MELT, public data)

Run: 2026-12-03 22:24 . Rerun: `bash run.sh` (fetches/parses MELT if absent, runs, rewrites this file and results.json, appends to ../LEDGER.md).

## Hypothesis
Supply concentrated in provably coordinated wallets at migration predicts high-risk outcomes beyond simple early-state features; skipping those tokens improves a buy-every-launch baseline. Negative filter only. Pre-registered in `test_plan.md` (deviations in `deviations.md`).

## Source note
`raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md`; overseer-1/2/3 batch-02 verdicts (SHRINK, negative filter only, must beat early-curve-state baseline).

## Data
MELT (arXiv 2602.13480; github.com/git-disl/MELT; CC BY-NC 4.0): label.csv (raw.githubusercontent.com/git-disl/MELT/master/data/label/label.csv), pre_migration_tx.zip and bundle.zip (Google Drive links in the MELT README; fetched with `../_shared/fetch_melt.sh`). 41470 labelled migrated pump.fun tokens, 2024-12-09 to 2025-02-28; chronological 70/30 split at 2025-01-30: in-sample 29028, holdout 12442. Only migrated tokens (survivorship).

## Method
Per-token union-find over co-purchase, same first-signature signer (funder proxy, CEX excluded) and same Jito bundle; bundled share = supply held at migration by accounts in clusters of >=2 / total supply. Sanity check: mean bundled share over all tokens = 36.2% (MELT paper: 36.5%). Flag: bundled_all >= X, X in [0.2, 0.3, 0.4, 0.5, 0.6], chosen on in-sample max Youden J with >=100 flagged. Chosen **X = 0.4** (rule satisfied: True).

### In-sample threshold table
| X | flagged | precision | recall | FPR | Youden J | lift (95% CI) |
|---|---|---|---|---|---|---|
| 0.2 | 16240 | 85.28% | 57.20% | 49.66% | 0.0754 | 1.05 (1.04–1.06) |
| 0.3 | 11814 | 91.89% | 44.83% | 19.90% | 0.2493 | 1.18 (1.17–1.20) |
| 0.4 | 9405 | 96.93% | 37.65% | 6.00% | 0.3164 | 1.26 (1.25–1.27) |
| 0.5 | 8036 | 99.15% | 32.91% | 1.41% | 0.3149 | 1.28 (1.27–1.29) |
| 0.6 | 7022 | 99.74% | 28.92% | 0.37% | 0.2855 | 1.28 (1.27–1.28) |

## Results — in-sample (n=29028, base rate high-risk 83.42%)

| | flagged | not flagged |
|---|---|---|
| high-risk (rug) | TP 9116 | FN 15099 |
| not high-risk (medium+low) | FP 289 | TN 4524 |

- precision 96.93% (Wilson 95% 96.56%–97.26%); recall 37.65%; false-positive rate 6.00%; flagged 9405 (32.40% of tokens)
- lift 1.260 (95% CI 1.249–1.270); Mantel-Haenszel OR (early-state terciles) 9.202 (8.115–10.436)
- strict view (high vs low): GOOD tokens wrongly flagged 63 of 1383; rugs caught 9116 of 24215
- return impact, costs 2%/side FLOOR (measured DEX all-in missing; provisional): mean ln net multiple all -1.0924, kept -1.0493, flagged -1.1824; kept-minus-all 0.0431 (day-block 95% CI 0.0292–0.0568); median net return all -69.18%, kept -68.33%, flagged -71.38%; winsorised mean net return all -22.15%, kept -20.35%; raw (outlier-driven) mean net return all 241568.80%, kept 188602.15%; Welch t (unflagged minus flagged) 8.33
- return impact, costs 4%/side (2x hurdle): mean ln net multiple all -1.1325, kept -1.0894, flagged -1.2224; kept-minus-all 0.0431 (day-block 95% CI 0.0292–0.0568); median net return all -70.39%, kept -69.57%, flagged -72.50%; winsorised mean net return all -25.21%, kept -23.47%; raw (outlier-driven) mean net return all 232084.15%, kept 181196.26%; Welch t (unflagged minus flagged) 8.33

## Results — holdout (n=12442, base rate high-risk 85.80%)

| | flagged | not flagged |
|---|---|---|
| high-risk (rug) | TP 4334 | FN 6341 |
| not high-risk (medium+low) | FP 109 | TN 1658 |

- precision 97.55% (Wilson 95% 97.05%–97.96%); recall 40.60%; false-positive rate 6.17%; flagged 4443 (35.71% of tokens)
- lift 1.231 (95% CI 1.216–1.246); Mantel-Haenszel OR (early-state terciles) 12.466 (10.140–15.325)
- strict view (high vs low): GOOD tokens wrongly flagged 22 of 495; rugs caught 4334 of 10675
- return impact, costs 2%/side FLOOR (measured DEX all-in missing; provisional): mean ln net multiple all -1.1471, kept -1.1126, flagged -1.2092; kept-minus-all 0.0352 (day-block 95% CI 0.0188–0.0537); median net return all -71.00%, kept -70.16%, flagged -73.48%; winsorised mean net return all -27.14%, kept -28.32%; raw (outlier-driven) mean net return all -13.99%, kept -11.21%; Welch t (unflagged minus flagged) 4.01
- return impact, costs 4%/side (2x hurdle): mean ln net multiple all -1.1871, kept -1.1526, flagged -1.2492; kept-minus-all 0.0352 (day-block 95% CI 0.0188–0.0537); median net return all -72.14%, kept -71.33%, flagged -74.52%; winsorised mean net return all -30.00%, kept -31.13%; raw (outlier-driven) mean net return all -17.37%, kept -14.69%; Welch t (unflagged minus flagged) 4.01

## Baselines and controls (holdout)

- Early-state raw baseline flag (top10_raw_pct >= 0.5337, set so in-sample flagged share equals the bundle flag's 32.40%): holdout flagged 5092, precision 97.03%, recall 46.29%, FPR 8.55% vs bundle flag precision 97.55%, recall 40.60%, FPR 6.17%.
- Incremental value (logistic, fit in-sample; holdout): ROC-AUC raw features 0.8388 vs raw+bundle 0.8713; AUPRC 0.9693 vs 0.9777; AUC difference mean 0.0325, day-block 95% CI 0.0280–0.0371.
- Label-permutation placebo within migration week (n=1000): observed precision 97.55%; placebo mean 85.47%, 95th pct 86.14%; **p = 0.0000**.
- Random equal-size flag sets: mean precision 85.81% (2.5–97.5 pct 85.03%–86.65%).

### Single-source variants (descriptive; own in-sample-chosen X)
| source | X | in-sample precision | in-sample recall | holdout flagged | holdout precision | holdout recall | holdout FPR |
|---|---|---|---|---|---|---|---|
| bundled_copurchase | 0.2 | 98.32% | 14.71% | 2244 | 98.71% | 20.75% | 1.64% |
| bundled_signer | 0.4 | 98.40% | 30.41% | 3416 | 98.27% | 31.45% | 3.34% |
| bundled_jito | 0.2 | 97.68% | 22.47% | 2939 | 98.88% | 27.22% | 1.87% |

### Lift by migration month (frozen rule)
| month | tokens | flagged | precision | base rate | lift (95% CI) |
|---|---|---|---|---|---|
| 2024-12 | 8794 | 3033 | 95.55% | 78.95% | 1.36 (1.34–1.39) |
| 2025-01 | 21716 | 6805 | 97.66% | 85.78% | 1.22 (1.20–1.23) |


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0067.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): forward paper only: needs live or forward data; no historical rule set to re-simulate

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0067.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Amendment / addendum | `backtests/2026-12-03-launch-bundle-screen/test_plan-amendment-20261203-2215.md` |  |
| 2026-12-03 | Amendment / addendum | `backtests/preregs/launch-bundle-screen-prereg-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST.md` | mentions 5 line(s): L2, L3, L4, L14, L19; e.g. “id: launch-bundle-screen-amendment-20261203-2348-UNKNOWN-VETOED-DEXCOST” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 1 line(s): L25; e.g. “/ 4 / [launch bundle/insider-cluster screen](../raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md) / MELT: 36.5% a” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md` | listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-02-whale-lineage-review.md` | mentions 1 line(s): L11; e.g. “- 2026-12-03-whale-launch-bundle-cluster-screen.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-03-pulse-theories-review.md` | mentions 1 line(s): L155; e.g. “- **Fast launch-bundle snipers** buy first and sell into followers (Gafarov: late buyers' net cash flow negati” |
| 2026-12-03 22:05 | PREREG-LOG row | `backtests/PREREG-LOG.md#L8` | launch bundle screen filter (MELT) (sha d02e36084b3b) |
| 2026-12-03 22:08 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L19` | 2026-12-03-launch-bundle-screen amendment (sha 2897a3e9c6f8) |
| 2026-12-03 23:36 | PREREG-LOG row | `backtests/PREREG-LOG.md#L96` | veto spec (b) launch-bundle screen: bundled_nojito >= 0.40, B30/B50 m=3 (sha a61db038e08d) |
| 2026-12-03 23:48 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L109` | DATED AMENDMENT (b): Amendment to (b) launch-bundle screen: unknown = veto, bundled_nojito is not bundled_all, DEX cost sources, FREEZE status (sha 82718048c0c7) |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-common-veto-filter-clauses-prereg.md` | mentions 1 line(s): L16; e.g. “/ launch-bundle-screen / bundled_nojito >= 0.40 at migration / same cohort and window / same / 3 / same; Jito ” |
| 2026-12-04 | PREREG / plan | `backtests/preregs/2026-12-04-launch-bundle-screen-prereg.md` | listed in the catalog (prereg_path); mentions 9 line(s): L2, L3, L17, L22, L35, L36 (+3 more); e.g. “id: launch-bundle-screen” |
| 2026-12-04 | Amendment / addendum | `backtests/preregs/rug-dev-veto-and-launch-bundle-screen-prereg-amendment-20261204-0802-FREEZE.md` | mentions 4 line(s): L2, L3, L6, L8; e.g. “id: rug-dev-and-launch-bundle-amendment-20261204-0802-FREEZE” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-04-veto-filter-preregs-verdict.md` | mentions 4 line(s): L13, L47, L60, L61; e.g. “/ (b) launch-bundle / a61db038e08d8cc41e7ed5ea635b3487907eddb8aa913ed0ffec7b786974b4dd MATCH /” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-04-veto-preregs-review.md` | mentions 2 line(s): L24, L112; e.g. “/ (b) launch-bundle-screen / 2026-12-04-launch-bundle-screen-prereg.md / a61db038e08d8cc41e7ed5ea635b3487907ed” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-midday-window-review.md` | mentions 2 line(s): L24, L82; e.g. “/ 10 / Dashboard fix (launch-bundle, legacy 0.14%) and new hypothetical-$ board / ACCEPT /” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-morning-window-review.md` | mentions 3 line(s): L21, L87, L104; e.g. “/ 8 / Dashboard what-works.md (regenerated 07:55) / SHRINK: "Launch-bundle screen: works" and legacy 0.14% cos” |
| 2026-12-04 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-04-veto-filter-preregs-review.md` | mentions 3 line(s): L12, L19, L76; e.g. “/ (b) launch-bundle-screen / a61db038e08d8cc41e7ed5ea635b3487 / match /” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-jupiter-research-only-flag.md` | mentions 1 line(s): L25; e.g. “/ Other frozen preregs that mention Jupiter only as part of the shared DEX cost wording (444; not a fee table)” |
| 2026-12-04 | Idea / reference note | `references/2026-12-04-linked-articles-audit.md` | mentions 1 line(s): L232; e.g. “- Missing: match-score function, the 611-record memory (anonymous bots), wallet address. Not testable with the” |
| 2026-12-04 08:03 | PREREG-LOG: amendment | `backtests/PREREG-LOG.md#L128` | DATED FREEZE AMENDMENT (a)/(b) shared: sampling byte K, tercile cuts, and pool-price METHOD restated; values/exact RPC procedure PENDING (sha 448032204f48) |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-launch-bundle-screen/deviations.md` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-launch-bundle-screen/results.json` |  |
| ~2026-12-04 23:14 | Results | `backtests/2026-12-03-launch-bundle-screen/results.md` | listed in the catalog (results_path); mentions 1 line(s): L9; e.g. “`raw/research/2026-12-03-whale-launch-bundle-cluster-screen.md`; overseer-1/2/3 batch-02 verdicts (SHRINK, neg” |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-launch-bundle-screen/run.sh` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-launch-bundle-screen/run2.log` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-launch-bundle-screen/run_bundle.py` |  |
| ~2026-12-04 23:14 | Study file | `backtests/2026-12-03-launch-bundle-screen/run_detail.json` |  |
| ~2026-12-04 23:14 | PREREG / plan | `backtests/2026-12-03-launch-bundle-screen/test_plan.md` | mentions 1 line(s): L9; e.g. “2026-12-03-whale-launch-bundle-cluster-screen.md; reviews overseer-1/2/3 batch-02 (SHRINK: negative filter onl” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/run.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/RERUN-NOTES.md` | mentions 1 line(s): L8; e.g. “- rug-deployer-graveyard, launch-bundle-screen, clean-creator-history: `bash run.sh`” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 1 line(s): L13; e.g. “/ 6 / Launch bundle / insider-cluster screen / RUN `2026-12-03-launch-bundle-screen` / MELT / yes /” |
| ~2026-12-04 23:15 | Study file | `backtests/paper-fleet/preregistration/launch_bundle_screen.md` | listed in the catalog (prereg_path); spec file; mentions 3 line(s): L10, L16, L20; e.g. “STUB. Launch-bundle / insider-cluster negative filter. Needs launch-window transactions (first slots after min” |
| ~2026-12-04 23:15 | Study file | `raw/seed-plan.md` | mentions 1 line(s): L145; e.g. “/ Safety / filters / Pulse, rug, launch, and macro research and tests under `raw/research/` and `backtests/` (” |
| ~2026-12-05 12:52 | Study file | `findings/market-regimes/REPORT.md` | mentions 1 line(s): L302; e.g. “- Other Dec 3 folders (pulse-*, rug-deployer, launch-bundle, round-number, fib-kraken, phi-coherence, clean-cr” |
| 2026-12-06 | Study file | `backtests/STATUS-CB1-2026-12-06.md` | mentions 1 line(s): L10; e.g. “/ Launch-bundle / insider-cluster screen / DONE and SUPERSEDED: MELT run passed its Dec 3 classification crite” |
| ~2026-12-06 08:24 | Study folder (grouped) | `backtests/2026-12-03-launch-bundle-screen/data/` | 8 files (code, logs, data, results csv, charts) |
| ~2026-12-06 16:34 | Study file | `backtests/LEDGER.md` | mentions 3 line(s): L6, L8, L24; e.g. “/ 2026-12-03 21:55 / Launch bundle/insider-cluster screen negative filter (MELT) / 2026-12-03-launch-bundle-sc” |
| ~2026-12-06 17:31 | Research note | `raw/research/researcher-backlog.md` | mentions 2 line(s): L5, L26; e.g. “2. Turn each surviving veto/filter into a precise pre-registered rule spec for the Backtester: rug-dev veto, l” |
| ~2026-12-06 18:23 | Study file | `HOME.md` | mentions 1 line(s): L104; e.g. “/ Safety / filters / [[safety/risk-limits]] and the pulse, rug, launch, and macro files already under `raw/res” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/DATA-INDEX.md` | mentions 1 line(s): L41; e.g. “- Filter tests (no dollar path): `2026-12-03-launch-bundle-screen`, `2026-12-03-rug-deployer-graveyard`.” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 6 line(s): L192, L194, L197, L199, L454, L481; e.g. “### Launch-bundle screen” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 2 line(s): L1227, L1304; e.g. “/ Lineage / whale / Launch-bundle screen / not enough data / Not enough data (forward test pending; courtesy v” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L617; e.g. “/ M-0067 / Launch-bundle screen / forward paper / forward paper only: needs live or forward data; no historica” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L135; e.g. “/ M-0067 / Launch-bundle screen / forward paper / forward paper only: needs live or forward data; no historica” |

Trail size: 55 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×3; Dashboard row ×2; FINDINGS.md section ×1; Idea / reference note ×2; Overseer review / clearance ×7; PREREG / plan ×3; PREREG-LOG row ×2; PREREG-LOG: amendment ×3; Research note ×3; Results ×3; Study file ×25; Study folder (grouped) ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
