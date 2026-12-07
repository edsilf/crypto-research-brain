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
| 2025-02 | 10960 | 4010 | 97.41% | 85.03% | 1.25 (1.23–1.27) |

## Pass criteria (holdout, pre-registered) and verdict
| criterion | result |
|---|---|
| >=100 flagged | PASS |
| lift CI lower >1 and precision >= base + 5pp | PASS |
| placebo p < 0.01 | PASS |
| MH OR CI excludes 1 | PASS |
| Welch t > 3 and kept-minus-all CI > 0 (2%/side) | PASS |
| bundle adds AUC beyond raw early-state features (CI lower > 0) | PASS |

**Verdict: PASS against the pre-registered classification+floor-cost criteria (criterion 5 at the 2%/side FLOOR is provisional; cost-rule verdict in results.json = BLOCKED)**


Return-impact reading (holdout, 2%/side FLOOR; measured DEX all-in missing, provisional): ln-multiple kept-minus-all = 0.0352 (CI 0.0188 to 0.0537); median net return kept -70.16% vs all -71.00%; winsorised arithmetic mean net return kept -28.32% vs all -27.14% (kept set NOT better on this arithmetic measure: the right tail of big winners is partly among flagged tokens). Both the kept and the all-tokens baseline lose money after costs in every measure here: the filter reduces losses, it does not create a positive-return set.

## Limits
- MELT's own labels (post-migration price + manual check); circularity noted by overseers. Only migrated tokens, one 11-week window, not live. return_ratio horizon undocumented by MELT. No MEV/priority-fee/gas costs. The funder link is one hop only (3-hop: not measured). CC BY-NC 4.0 data license.

## Amendment additions (cost rule, extras, gates)

**Cost basis:** DEX pass/fail cost = max(measured all-in incl. swap fee, priority/gas, tips, MEV, slippage; 2%/side). Measured components are NOT available, so every net figure is at the 2%/side FLOOR (provisional, never counted as a pass); 4%/side is the 2x hurdle column. Gross figures below are labelled GROSS. Binance.US/Kraken/Coinbase rows: not applicable (unlisted tokens).

### Gross return check with the largest winner(s) removed (holdout)
| set | GROSS mean return all | kept | flagged | all minus top-1 | kept minus top-1 | all minus top-5 | kept minus top-5 | top-1 return_ratio (flagged?) |
|---|---|---|---|---|---|---|---|---|
| holdout | -0.105 | -0.076 | -0.157 | -0.134 | -0.121 | -0.168 | -0.175 | 358.865 (False) |
| in_sample | 2514.328 | 1963.043 | 3664.554 | 1187.364 | 0.025 | 0.001 | -0.020 | 38520301.110 (False) |

Kept beats all (gross) in holdout: True; without the single largest winner: True.

### Linkability shares (dev wallets, 35104 unique): first-signature signer is a CEX account (dead end) 0.264; signer known and not CEX 0.668; no signer record (invisible) 0.068.
Hop depth: hop 1 measured; hop 2 and 3 not measured. Verified-label subset: not measured (not in MELT). Hits already rugged before a 60 s delay: not measured (decision at migration; MELT min_ratio is a 20-min post-migration statistic).

### Permutation stack (gates)
- Gate 1 in-sample permutation p: 0.0
- Gate 2 walk-forward: monthly lift table above
- Gate 3 walk-forward permutation p (last in-sample 30 days): 0.0
- Gate 4 holdout placebo p: 0.0

### Verdict structure
- Classification criteria (cost-independent): **ALL MET**.
- Cost-dependent criterion at 2%/side floor: met; at 2x (4%/side): met. A pass at the floor is provisional and not counted until measured DEX costs exist.
- results.json verdict: **BLOCKED** (classification met; net cost unmeasured). DSR/PBO: null (filter confusion-matrix study, no strategy return series); n_trials recorded in results.json. Pending Overseer review (never self-approved).
