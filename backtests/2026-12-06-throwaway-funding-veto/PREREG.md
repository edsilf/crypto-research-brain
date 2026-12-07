# PRE-REGISTRATION: THROWAWAY FUNDING-CHAIN VETO v2 (Backup Researcher whale note, ranked item 2; MELT dev sample traced on Solana public RPC)
Filed 2026-12-06 (America/Denver) by Crypto Backtester. STATUS: PRE-REGISTERED, NOT RUN, NOT CLEARED. BACKTEST ONLY / CLASSIFICATION ONLY: a negative filter (veto) on new pump.fun coins; never an entry; no paper, no live, no orders, no funds, no wallet, no signing.
Run gate: no label may be joined and no `train` run may start until backtests/PREREG-LOG.md holds TWO separate CLEARED rows for this set, one naming OVERSEER 3 and one naming LEAD-BRAIN, each quoting this file's sha256 prefix (12 hex) and the same review prefix (>= 8 hex). Neither key alone suffices. Data collection (section 3) needs no key and never reads labels.

## 0. Relationship to the Dec 3 plan (nothing edited)
Plan `backtests/2026-12-03-throwaway-funding-chain-veto/test_plan.md` (sha256 9dc8bd0f8227138c41b0b3d12b003a7d0871f011f93b942cd3bf8cffc660b141, logged 22:13 MST Dec 3) registered flags F1 and F2 and a 376-dev trace sample. It was never run on labels (no results.md). Counts-only appendix (APPENDIX-A-counts.json, this folder, labels NOT read): 376 devs traced; 320 first funding measured; 53 dev wallets high-activity (> 3,000 signatures, untraced); 3 with no SOL-increasing tx; F1 flagged 94; F2 flagged 1 (only 2 devs had three fully traced wallets); F1 or F2 = 95. So the old sample is 5 flags short of the 100 needed and F2 cannot be evaluated. This file keeps F1 verbatim and REPLACES F2 (below), extends the sample, and adds the current gates. Where the two conflict on gates, this file wins.

## 1. Disclosures
- D1 MELT labels have been seen in aggregate by the Backtester (base high-risk rate about 0.84; graveyard, bundle and clean-creator results). No label has been joined to a trace flag.
- D2 HINDSIGHT in the Dec 3 F2: "<= 15 signatures in total" was counted on wallets as of Dec 2026, up to two years after the Dec 2024-Feb 2025 launches, so it uses information not available at launch. F2 below counts only signatures with block time <= the token's mint time. The Dec 3 hindsight version is reported as F2-HIND, descriptive only, not a gate.
- D3 MELT contains only tokens that migrated (survivorship); labels are a post-migration rule, not a verified rug list. Dev wallet = the mint&swap trader in MELT (the MELT creator field is a constant).
- D4 Free public RPC only (no Helius key): about 1-2 calls per second; wallets with > 3,000 signatures are untraced and count as UNMEASURED, not clean; the funding heuristic (first SOL-increasing transaction; largest SOL decrease = sender) can be fooled by relayers, bridges and CEX hot wallets; CEX hot-wallet senders (MELT exchange_account.txt) are counted as a dead-end share.
- D5 5-YEAR RULE does not apply as written: MELT covers 2024-12-09 to 2025-02-28 only (public); results are SCREEN / information-only.
- D6 Selection of the sample is by a seeded draw on dev wallets, not by outcome (random_state 20261203, one token per dev: the first token in the shuffled order).

## 2. Flags (all constants frozen)
- F1 FUNDED-JUST-BEFORE-LAUNCH: the dev wallet's first SOL-increasing transaction has block time 0 to 600 s before the token's mint time. (As in the Dec 3 plan.)
- F2 THROWAWAY CHAIN AT LAUNCH: dev wallet, hop-1 funder and hop-2 funder are all fully traced, EACH has <= 15 signatures with block time <= the token's mint time, and their first-seen block times are all within 600 s of each other. (Replaces the hindsight version.)
- VETO = F1 or F2. Hypotheses: F1, F2, VETO (Holm family m = 3).
- Unmeasured devs (high-activity or untraceable) are excluded from the confusion matrix and counted separately; "unknown = veto" is NOT applied here (that is the forward rug-dev spec's rule).

## 3. Data (collection only; no labels read)
- Extend the traced sample in the same seeded order until the first of: (a) 1,000 distinct devs traced, (b) 6 hours of collection, (c) 150 flagged devs under F1 or F2 (flag counts only). The extension is by `fetch_trace_v2.py` (to be written; data only), which also stores every signature's block time (up to 3 pages of 1,000) so F2 can be evaluated at mint time; the existing 376 devs are re-pulled with block times for the same reason. Stop rule uses flag counts only, never labels or outcomes.
- Sources: Solana public RPC `https://api.mainnet-beta.solana.com` (getSignaturesForAddress, getTransaction, read-only) and the public MELT files (token table, label.csv, exchange_account.txt). A MANIFEST (sha256 of trace file and MELT inputs) is hashed and logged BEFORE any label is joined.

## 4. Outcome, split, controls
- Positive = MELT high-risk label; negatives = medium + low. (Strict view high vs low also reported.)
- No parameter is fitted, so no tuning split is needed; the sample is ordered by mint time and split 70/30 for stability reporting (first 70% = SCREEN, last 30% = holdout; gates are judged on the holdout AND on the full measured sample, both must meet G1-G4).
- Controls: (i) placebo = 2,000 permutations of the label within mint-week among the measured devs; (ii) early-curve control = Mantel-Haenszel OR stratified by terciles of MELT top10_raw_pct; (iii) CEX dead-end share and invisibility share reported (descriptive); (iv) largest-N-clusters removal: flags re-scored after removing the 5 most frequent hop-1 funders.

## 5. Gates (all required for a classification PASS)
G1 flagged >= 100 AND unflagged >= 100 in the measured sample and in the holdout (else INSUFFICIENT SAMPLE); G2 risk-ratio 95% CI lower bound > 1; G3 placebo p < 0.01 and Holm-adjusted p < 0.05 (m = 3); G4 MH odds ratio CI lower bound > 1; G5 same direction in first 70% and last 30%. Precision, recall, FPR, rugs caught and good tokens wrongly flagged are always reported. n_trials = 3 (F1, F2, VETO); cumulative trials on the log at lock = 371 (highest N on PREREG-LOG), cumulative 374 after this set. DSR: not applicable (classification study, no strategy return series); PBO: not applicable (same reason); both recorded as null with that reason.
MONEY: no net or pass result counts for DEX filters until Jupiter /execute priority fees, Jito tips and MEV components are measured (COST-RULE-2340 and the DEX rule); gross return impact on a baseline launch set is shown clearly labelled GROSS and net is "not measured"; money verdict BLOCKED; classification verdict stated separately. Binance.US/Kraken rows: not applicable (tokens not listed). Never self-approved; pending Overseer review.

## 6. Outputs
results.md, results.json (venue DEX, cost_model "not measured", n_trials, holm_m, controls, verdict, blocked_reasons, classification_verdict, rugs_caught, good_tokens_wrongly_flagged, totals), per-dev flag file, LEDGER row, PREREG-LOG RUN COMPLETE row. One-command rerun in results.md.

## 7. Process
1. Log this file. 2. Write and code-lock `fetch_trace_v2.py` and `run_throwaway_v2.py` (guard, MANIFEST check), self-test on synthetic traces. 3. Review packet to Overseer 3; Overseer 3 and Lead Brain each file a CLEARED row. 4. Join labels and run once. Changes only by new dated file, hashed and logged before the affected number exists.
