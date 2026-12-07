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
| lift CI lower bound >1 and precision >= base rate + 5pp | FAIL |
| placebo p < 0.01 | PASS |
| MH-adjusted OR CI excludes 1 | FAIL |
| Welch t > 3 and kept-minus-all CI > 0 (2%/side) | PASS |

**Verdict: FAIL against the pre-registered bar.**


Return-impact reading (holdout, 2%/side FLOOR; measured DEX all-in missing, provisional): ln-multiple kept-minus-all = 0.0148 (CI 0.0085 to 0.0210); median net return kept -70.62% vs all -71.00%; winsorised arithmetic mean net return kept -25.21% vs all -27.14% (kept set better). Both the kept and the all-tokens baseline lose money after costs in every measure here: the filter reduces losses, it does not create a positive-return set.

## Limits
- Labels are MELT's heuristic/post-migration-price labels (circularity noted by the overseers). Only migrated tokens; one 11-week window (Dec 2024–Feb 2025); not live. return_ratio horizon is undocumented by MELT. No MEV/priority-fee/gas costs modelled. Public files give one funder hop only; 3-hop funding and mixer/bridge hops: not measured. Hits 'too fast to act on': not measurable (decision at migration).
- Data license CC BY-NC 4.0 (non-commercial research use).

## Amendment additions (cost rule, extras, gates)

**Cost basis:** DEX pass/fail cost = max(measured all-in incl. swap fee, priority/gas, tips, MEV, slippage; 2%/side). Measured components are NOT available, so every net figure is at the 2%/side FLOOR (provisional, never counted as a pass); 4%/side is the 2x hurdle column. Gross figures below are labelled GROSS. Binance.US/Kraken/Coinbase rows: not applicable (unlisted tokens).

### Gross return check with the largest winner(s) removed (holdout)
| set | GROSS mean return all | kept | flagged | all minus top-1 | kept minus top-1 | all minus top-5 | kept minus top-5 | top-1 return_ratio (flagged?) |
|---|---|---|---|---|---|---|---|---|
| holdout | -0.105 | -0.072 | -0.432 | -0.134 | -0.104 | -0.168 | -0.142 | 358.865 (False) |
| in_sample | 2514.328 | 2658.494 | -0.245 | 1187.364 | 1255.455 | 0.001 | 0.016 | 38520301.110 (False) |

Kept beats all (gross) in holdout: True; without the single largest winner: True.

### Linkability shares (dev wallets, 35104 unique): first-signature signer is a CEX account (dead end) 0.264; signer known and not CEX 0.668; no signer record (invisible) 0.068.
Hop depth: hop 1 measured; hop 2 and 3 not measured. Verified-label subset: not measured (not in MELT). Hits already rugged before a 60 s delay: not measured (decision at migration; MELT min_ratio is a 20-min post-migration statistic).

### Permutation stack (gates)
- Gate 1 in-sample permutation p: 0.0
- Gate 2 walk-forward: monthly lift table above
- Gate 3 walk-forward permutation p (last in-sample 30 days): 0.0
- Gate 4 holdout placebo p: 0.005

### Verdict structure
- Classification criteria (cost-independent): **NOT ALL MET**.
- Cost-dependent criterion at 2%/side floor: met; at 2x (4%/side): met. A pass at the floor is provisional and not counted until measured DEX costs exist.
- results.json verdict: **FAIL**. DSR/PBO: null (filter confusion-matrix study, no strategy return series); n_trials recorded in results.json. Pending Overseer review (never self-approved).
