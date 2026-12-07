# Results — does a clean creator history mean anything? (MELT, veto/measurement only)
Run: 2026-12-03T22:29:24.251233-07:00

**Hypothesis:** tokens whose dev wallet has >=2 earlier tokens, none high-risk (CLEAN_2), have a lower high-risk rate than first-time devs (UNKNOWN). Marino et al. 2602.14860 report that creator history adds nothing; this checks it on MELT.
**Source note:** `raw/research/2026-12-03-backup-whale-bloodline-sort-audit.md` (CLEAN leg); plan `test_plan.md` (sha256 in `../PREREG-LOG.md`).
**Data:** MELT (git-disl/MELT, CC BY-NC 4.0): 41461 migrated pump.fun tokens with a dev wallet and label, mint dates 2024-12-09 to 2025-02-28; split by mint time 70/30 (cut 2025-01-30); no parameter was fitted.
**Venue:** DEX (Solana pump.fun to Raydium). **cost_model:** binding rule 2026-12-03 22:20 — DEX pass/fail = max(measured all-in, 2%/side), also at 2x (4%/side); measured components (swap fee, priority/gas, tips, MEV, slippage) are NOT available, so no net result is counted; return figures are GROSS and labelled so. CEX rows (Binance.US/Kraken/Coinbase): not applicable (unlisted tokens).
**Rerun:** `bash run.sh`

Population: UNKNOWN (no prior token >=24h earlier) 36658; CLEAN_1 416; CLEAN_2 66; CLEAN_3 15; ROTTEN (>=1 high-risk prior) 4387. Base high-risk rate: first70 0.834, holdout 0.858.

## High-risk rate by history group
| comparison | n A | n B | high-risk rate A | rate B | risk ratio A/B (95% CI) | MH OR by top10 tercile (95% CI) | MH OR by week (95% CI) | gross mean ln(1+ret) A / B | gross Welch t |
|---|---|---|---|---|---|---|---|---|---|
| CLEAN_1 vs UNKNOWN [first70] | 288 | 26064 | 0.674 | 0.834 | 0.807 (0.745-0.875) | 0.507 (0.393-0.655) | 0.408 (0.318-0.525) | -0.829 / -1.051 | 3.386 |
| CLEAN_1 vs UNKNOWN [holdout30] | 128 | 10594 | 0.711 | 0.860 | 0.827 (0.740-0.924) | 0.522 (0.348-0.783) | 0.414 (0.280-0.613) | -0.961 / -1.097 | 1.379 |
| CLEAN_1 vs UNKNOWN [all] | 416 | 36658 | 0.685 | 0.842 | 0.814 (0.763-0.869) | 0.513 (0.413-0.636) | 0.410 (0.332-0.506) | -0.869 / -1.064 | 3.564 |
| CLEAN_2 vs UNKNOWN [first70] | 47 | 26064 | 0.553 | 0.834 | 0.663 (0.513-0.857) | 0.327 (0.181-0.590) | 0.245 (0.138-0.436) | -0.657 / -1.051 | 2.681 |
| CLEAN_2 vs UNKNOWN [holdout30] | 19 | 10594 | 0.579 | 0.860 | 0.674 (0.459-0.988) | 0.320 (0.121-0.847) | 0.219 (0.083-0.581) | -0.950 / -1.097 | 0.665 |
| CLEAN_2 vs UNKNOWN [all] | 66 | 36658 | 0.561 | 0.842 | 0.666 (0.538-0.825) | 0.326 (0.197-0.539) | 0.238 (0.145-0.391) | -0.742 / -1.064 | 2.632 |
| CLEAN_3 vs UNKNOWN [first70] | 5 | 26064 | 0.400 | 0.834 | 0.479 (0.164-1.403) | 0.217 (0.036-1.302) | 0.083 (0.013-0.528) | -0.348 / -1.051 | 1.298 |
| CLEAN_3 vs UNKNOWN [holdout30] | 10 | 10594 | 0.400 | 0.860 | 0.465 (0.218-0.994) | 0.209 (0.059-0.742) | 0.090 (0.022-0.368) | -0.610 / -1.097 | 1.965 |
| CLEAN_3 vs UNKNOWN [all] | 15 | 36658 | 0.400 | 0.842 | 0.475 (0.256-0.883) | 0.215 (0.076-0.604) | 0.086 (0.028-0.267) | -0.523 / -1.064 | 2.303 |
| ROTTEN vs UNKNOWN [first70] | 2670 | 26064 | 0.850 | 0.834 | 1.019 (1.002-1.036) | 0.923 (0.822-1.036) | 1.015 (0.907-1.136) | -1.094 / -1.051 | -1.868 |
| ROTTEN vs UNKNOWN [holdout30] | 1717 | 10594 | 0.857 | 0.860 | 0.997 (0.977-1.018) | 0.912 (0.783-1.062) | 0.995 (0.859-1.153) | -1.167 / -1.097 | -2.307 |
| ROTTEN vs UNKNOWN [all] | 4387 | 36658 | 0.853 | 0.842 | 1.013 (1.000-1.027) | 0.926 (0.844-1.015) | 1.008 (0.922-1.103) | -1.123 / -1.064 | -3.182 |
| CLEAN_2 vs ROTTEN [first70] | 47 | 2670 | 0.553 | 0.850 | 0.651 (0.503-0.842) | 0.373 (0.205-0.681) | 0.239 (0.132-0.432) | -0.657 / -1.094 | 2.946 |
| CLEAN_2 vs ROTTEN [holdout30] | 19 | 1717 | 0.579 | 0.857 | 0.675 (0.460-0.991) | 0.337 (0.126-0.900) | 0.235 (0.087-0.635) | -0.950 / -1.167 | 0.975 |

## Placebo (label permuted within mint-week, 500 draws, all history flags recomputed)
- Statistic: high-risk rate(CLEAN_2) − rate(UNKNOWN). Observed holdout -0.281, placebo mean -0.007, one-sided p (lower) = 0.1118; first70 observed -0.281, p = 0.0120.

## By month (CLEAN_2 vs UNKNOWN high-risk rate)
| month | n CLEAN_2 | n UNKNOWN | rate CLEAN_2 | rate UNKNOWN |
|---|---|---|---|---|
| 2024-12 | 14 | 8118 | 0.643 | 0.790 |
| 2025-01 | 37 | 19297 | 0.568 | 0.859 |
| 2025-02 | 15 | 9243 | 0.467 | 0.852 |

## Pass bars (holdout, CLEAN_2 vs UNKNOWN)
- c1_holdout_clean2_ge_100: NOT MET
- c2_rr_ci_upper_lt_1: MET
- c3_mh_terc_ci_upper_lt_1: MET
- c4_placebo_p_lt_0p01: NOT MET
- **Classification verdict: FAIL** ('clean history means something' = lower high-risk rate, all four bars).
- Money verdict: **BLOCKED** (no measured DEX swap fee, priority/gas, MEV, slippage; gross return columns only; MELT holds migrated tokens only).

Diagnostics: 0 of 4803 tokens with priors have at least one prior whose label window (migration + 20 min) ended after this token's mint (label timing leak under the plan's mint-based 24h rule); n_trials = 3 (k = 1,2,3). Prior history is censored to migrated tokens (failed launches are not in MELT), so 'clean' means 'no migrated token labelled high-risk'.

Verdict recorded in results.json; pending Overseer review (not self-approved).