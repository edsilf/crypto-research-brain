# Test plan — launch bundle / insider-cluster screen as a NEGATIVE FILTER (PRE-REGISTERED 2026-12-03 (file mtime is authoritative; clock-time typed in error and corrected, see deviations.md), before any flag-vs-outcome statistic was computed; do not edit; log deviations in deviations.md)

Only structural facts inspected before this plan: parsed 41,703 token tables, mean bundled supply share 36.2% (paper: 36.5%), distribution of the bundled share (quartiles 0.10/0.23/0.63). No relationship to labels computed.

## Hypothesis
Tokens whose supply at migration is concentrated in wallets that provably act together (co-signing a swap, same first-signature funder proxy, same Jito bundle) are high-risk more often than other tokens, beyond what simple raw early-state features (dev share, top-10 raw holder share) already tell; skipping them improves a baseline "buy every launch at migration" set. Filter use only.

## Source notes / reviews
2026-12-03-whale-launch-bundle-cluster-screen.md; reviews overseer-1/2/3 batch-02 (SHRINK: negative filter only; check it beats early-curve-state baseline; MELT's own loss reduction was a simulation with random exits and no costs).

## Data
Same public MELT files as the graveyard test (same fetch script, `_shared/fetch_melt.sh`; CC BY-NC 4.0). Features are computed from pre-migration transactions only (strictly before the outcome window); labels from post-migration data. Features by union-find per token over three link sources, as in MELT's description: co-purchase (several accounts in one swap), same first-signature signer (CEX signers excluded; the funder proxy), same Jito bundle id. Differences from MELT's own feature code: own implementation; MELT's "fund-flow" source is the first_sig_signer file, no further funder hops. Bundled share = (tokens held at migration by accounts in any cluster of >= 2 accounts) / total supply held.

## Outcomes (same as graveyard test)
RUG/high-risk := label=="high"; GOOD := label=="low"; medium otherwise. Primary view: positive = high; negative = medium+low. Strict view: high vs low.

## Flag rule and parameter choice
FLAG(X): bundled_all >= X, X in {0.20, 0.30, 0.40, 0.50, 0.60}. Chosen on the first 70% of tokens by migration time to maximise in-sample Youden's J (recall - FPR) subject to >= 100 flagged; frozen; ONE holdout run on the last 30%. (A flag at migration time uses only pre-migration data: no lookahead.) Secondary single-source variants (bundled_copurchase, bundled_signer, bundled_jito) at the same X are reported descriptively with their own in-sample-chosen X, not used for the verdict.

## Reported (in-sample and holdout)
Confusion matrix, precision, recall, FPR, lift with 95% CI, base rate, strict-view flagged-GOOD count; per-month lift; fraction of tokens flagged.

## Baselines / controls
1. Early-curve-state baseline: raw flag "top10_raw_pct >= Y" with Y set in-sample so the flagged share equals the bundle flag's in-sample share; compare precision/recall in holdout. Incremental value: logistic regression of high-risk on raw features [dev_hold_pct, top10_raw_pct, early10_initial_pct, n_holders, ln(time_span+1), ln(n_tx)] vs raw + [bundled_all, bundled_max_cluster]; fit on in-sample, holdout ROC-AUC and AUPRC of each, difference with 1,000-resample day-block bootstrap 95% CI.
2. Placebo: permute outcome labels among tokens within the same migration week (1,000 permutations), recompute holdout precision of the frozen flag; p = share >= observed.
3. Matched strata: Mantel-Haenszel OR stratified by terciles (in-sample cut points) of n_holders x time_span x dev_hold_pct.
4. Random-flag baseline of equal size (1,000 draws).

## Return impact (same method as graveyard test)
Baseline set = all labelled tokens; filtered set = baseline minus flagged; 1-unit stake at migration price, exit per return_ratio (undocumented horizon, see graveyard plan); costs per side PRIMARY 2.0%, SECONDARY 0.15%; net multiple (1+r)(1-c)/(1+c); median net return, mean ln multiple with return_ratio winsorised at in-sample 1st/99th percentiles, raw mean flagged as outlier-driven; kept-minus-all difference with day-block bootstrap CI; Welch t of flagged vs unflagged. Equity curve = cumulative winsorised net returns, 1-unit non-compounding.

## Pass criteria (all required, HOLDOUT)
(1) >= 100 flagged; (2) lift CI lower bound > 1 and precision exceeds base rate by >= 5 pp; (3) placebo p < 0.01; (4) MH OR 95% CI excludes 1; (5) Welch t > 3 (flagged worse than unflagged, net log multiple) and kept-minus-all CI > 0; (6) incremental: holdout AUC difference (raw+bundle minus raw) bootstrap CI lower bound > 0 — else the verdict states that bundle info adds nothing beyond early-state features. Anything less = FAIL.
