# Test plan — rug-deployer graveyard as a NEGATIVE FILTER (PRE-REGISTERED 2026-12-03 (file mtime is authoritative; clock-time typed in error and corrected, see deviations.md), before any outcome-vs-flag statistic was computed; do not edit; log deviations in deviations.md)

Only structural facts about the data were inspected before this plan (file formats; token count 41,470 labelled; 8,515 tokens share a dev wallet with another token; MELT's mean bundled supply 36.2% matches the paper's 36.5%). No flag-vs-label statistic had been computed.

## Hypothesis
A token whose deployer ("dev") wallet — or the dev wallet's funder proxy — previously launched a token that turned out high-risk will itself be high-risk more often than other tokens, and skipping such tokens improves the net result of a baseline "buy every launch at migration" set. Filter use only: never a buy signal.

## Source notes / reviews
2026-12-03-whale-rug-deployer-graveyard.md; reviews overseer-1/2/3 batch-02 (verdict SHRINK: negative filter only; time split + placebo labels + matched early-curve-state baseline; evaluate lift with CI; precision/recall; share of hits too fast to act on).

## Data (public, no Binance)
MELT dataset, Hu et al., arXiv 2602.13480, GitHub git-disl/MELT (CC BY-NC 4.0, non-commercial research use): label.csv (41,470 migrated pump.fun tokens; min_ratio, manipulated, label), pre_migration_tx.zip (Google Drive link in README; bonding-curve transactions), bundle.zip (first-signature signer per account = funder proxy, excluding CEX accounts; Jito bundle map). Migration dates 2024-12-09 to 2025-02-28. Universe limit: only tokens that MIGRATED from pump.fun's bonding curve to Raydium (survivorship; tokens that died before migrating are absent). Graduates 'migrated tokens' are the only ones in the baseline set.
Dev wallet = first trader of the 'mint&swap' transaction (or first swap after 'mint'). Funder proxy = dev's first-signature signer (CEX signers removed by MELT). Full 3-hop funder walk and funder identity beyond one hop are NOT available in the public files (would need Solana RPC history for ~1.9M accounts; Helius free plan = 1M credits) -> "not measured".

## Outcome definitions
Taken from MELT's own labels (post-migration data; not used as features): RUG / high-risk := label == "high" (min price within 20 min after migration < 0.3 x migration price, or manually flagged as manipulated). GOOD := label == "low" (min_ratio >= 0.7 and not manipulated). "medium" := neither. Primary binary view: positive = high-risk; negative = medium + low (MELT paper's convention). Strict view: positive = high, negative = low only. Label circularity is a stated limit (labels are heuristic/derived from post-migration price; the dev history is independent of the post-migration window).

## Graveyard and flag rule (no lookahead)
Decision time for token j = its migration time m_j. Graveyard G(m_j) = tokens i with m_i + 24 h <= m_j and label(i) == high (24 h label-availability delay is conservative: the statistical label needs 20 min post-migration, the manual label inspects the later trajectory).
- FLAG_DEV(k): dev(j) equals dev(i) for at least k graveyard tokens i. k in {1,2,3}.
- FLAG_DEV_OR_FUNDER(k): dev(j) equals dev(i) OR dev_signer(j) equals dev_signer(i) (signer not null) for at least k graveyard tokens. k in {1,2,3}.
Parameter choice (k and variant) on the first 70% of tokens by migration time only: maximise in-sample precision P(high | flag) subject to >= 100 flagged tokens and lift lower 95% bound > 1; ties by recall. Frozen, then ONE holdout run on the last 30%. (Graveyard for holdout tokens may contain any earlier token, including in-sample ones — still past data.)

## Reported (in-sample and holdout separately)
Confusion matrix (TP, FP, FN, TN), precision, recall, false-positive rate, lift = P(high|flag)/P(high|not flag) with 95% CI; base rate; share of tokens flaggable at all (cold start); strict view (flagged GOOD tokens). Per-month lift (walk-forward view). "Hits too fast to act on": not measurable here (the decision is at migration, flag is known at launch) — stated. 

## Baselines and controls
1. Placebo: permute the dev identity column among tokens (1,000 permutations; breaks lineage, keeps repeat-structure and base rates), recompute the frozen flag's precision; p = share of permutations with precision >= observed.
2. Matched early-curve-state baseline: Mantel-Haenszel odds ratio of flag vs high-risk stratified by terciles (in-sample cut points) of n_holders x time_span x dev_hold_pct, with 95% CI.
3. Random-flag baseline of equal size: 1,000 random subsets of the same size; precision distribution.

## Return impact of applying the filter
Baseline set: every labelled token in the window, hypothetical stake of 1 unit bought at migration price, exit at the end of MELT's observation horizon, using label.csv return_ratio (MELT does not document it; its ~10% of rows lie below min_ratio-1, which is consistent with a longer horizon than the 20-min min_ratio window; treated as "return at MELT's exit horizon", horizon not stated). Filtered set = baseline minus flagged tokens. Costs per side c: PRIMARY c = 2.0% (fee + slippage, from Gafarov's convention quoted in the research notes), SECONDARY c = 0.15% (the 10 bps fee + 5 bps slippage used for CEX tests). Net multiple = (1+r)(1-c)/(1+c). Outliers: return_ratio has a max of 3.85e7; report (i) median net return, (ii) mean of ln(net multiple) with return_ratio winsorised at the in-sample 1st/99th percentiles, (iii) raw mean flagged as outlier-driven. Difference kept-vs-all with day-blocked bootstrap 95% CI (2,000 resamples of migration days); Welch t-stat of flagged vs unflagged net log multiples.
Equity curve in results.json: cumulative sum of winsorised net returns, 1-unit stake per token in migration order (non-compounding), baseline vs filtered.

## Pass criteria (all required, HOLDOUT)
(1) >= 100 flagged tokens; (2) precision lift CI lower bound > 1 and precision exceeds base rate by >= 5 percentage points; (3) placebo p < 0.01; (4) MH-adjusted OR 95% CI excludes 1; (5) Welch t-stat > 3 for flagged tokens having worse net log multiple than unflagged AND the day-block bootstrap CI for (kept minus all) mean net log multiple excludes 0 in the positive direction. Anything less = FAIL (stated plainly). The edge bar of "100+ trades, t>3" is applied via (1) and (5).
