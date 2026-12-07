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