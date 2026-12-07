---
id: launch-bundle-screen
file: 2026-12-04-launch-bundle-screen-prereg.md
author: Crypto Researcher (standing backlog item 2), for the Backtester
written: 2026-12-03 evening, box clock America/Denver (the PREREG-LOG.md row time is authoritative)
status: FROZEN at hash time. Forward-window spec. No code run, no data pulled for this spec.
evidence_class_of_idea: measured on one dataset (MELT, migrated tokens only); strategy return in the MELT paper is simulated (random exit, no fees); live veto value: not measured
verdicts_on_idea: Overseers 1, 2, 3 (batch 02): SHRINK, negative filter only, not a buy screen
---

# 0. Plain-English summary
If 40% or more of a new token's supply at migration sits in wallets that provably act together (same swap, same first funder, same bundle), skip it. On MELT this rule caught 4,334 of 10,675 crashed tokens in the holdout and wrongly flagged 22 of 495 good ones, and it added predictive power beyond simple early-state features. That is one dataset with heuristic labels, so this spec re-tests the frozen rule on tokens that migrate after today.

# 1. What already exists (referenced, not re-specified)
| item | path | sha256 | state |
|---|---|---|---|
| MELT bundle-screen plan (X in 0.2-0.6, chosen in-sample) | `backtests/2026-12-03-launch-bundle-screen/test_plan.md` | `d02e36084b3bceec4d84656cab78c44a27c42f6d6c7c162c6dccc3a145fc92af` | run; results seen |
| its dated amendment | `.../test_plan-amendment-20261203-2215.md` | logged in PREREG-LOG (22:08 MST row) | run |
| MELT result | `.../results.md` | n/a | selected bundled_all >= 0.40; holdout n=12,442, flagged 4,443 (35.71%); precision 97.55% vs base 85.80%; recall 40.60%; FPR 6.17%; lift 1.231 (1.216-1.246); MH OR 12.466 (10.140-15.325); AUC raw early-state 0.8388 vs +bundle 0.8713 (difference 0.0325, 95% CI 0.0280-0.0371); label-permutation placebo p 0.0000; classification bar ALL MET; money verdict BLOCKED (DEX costs not measured). Kept and all-token sets both lose after costs at the 2%/side floor. |
| single-source variants (descriptive) | same results.md | n/a | holdout precision: co-purchase 98.71% (X 0.2), first-signature signer 98.27% (X 0.4), Jito 98.88% (X 0.2) |
| fleet forward arm | `backtests/paper-fleet/preregistration/launch_bundle_screen.md` | file `900f7f251ebea98e7ec5bd0c982b7f45cdedd2874fe5759c2cc1563952be826d`; rules `c53c2063473d52f8d56756ddfb0631a77e1a80fa21b97d1c1437e01bd9a8ee70` | STUB: "needs launch-window transactions ... a v2 with an indexer/RPC source ... registered as a new version". This spec is that source design, not a fleet v2. |
| CEX-signer exclusion list | `backtests/2026-12-03-launch-bundle-screen/data/bundle/exchange_account.txt` | `8cfbbed71d8a9ba0acab4aa840713505a7e55665134830949a1fd29bd10f44d8` | 100 lines |

Other evidence (Overseer 1 batch-02 verdict): MELT's own selection simulation (top-100 model-ranked tokens still lose 26.64-34.06% on average vs 60.71% unfiltered; buy at migration price, random sell within one hour, no fees or slippage, migrated tokens only, 122-feature model); Gafarov says structure "adds no information beyond early curve state" and many signals arrive at 20 SOL; cluster-tool error rates unmeasured.

What this spec ADDS: a forward-cohort test of the frozen flag with S2 veto metrics, a matched-random veto placebo, an early-state-features comparison, a Holm family and kill criteria.

# 2. Hypothesis and null
- H1: among forward migrated tokens, flagged tokens (bundled share >= 0.40) are HIGH-risk more often than unflagged tokens, with precision >= base rate + 5 pp and lift CI lower bound > 1, AND the flag adds holdout ROC-AUC beyond raw early-state features (day-block CI lower bound > 0).
- H0: bundled share has no association with HIGH-risk beyond raw early-state features.
- H2 (veto value) and H0-V: as in the rug-dev spec (NVV > matched-random veto NVV).

# 3. The exact rule (every constant frozen)
- **Cohort, sampling, entry, exit, label HIGH/GOOD/MEDIUM, pool-price method:** identical to `2026-12-04-rug-dev-veto-prereg.md` section 3 (cohort FLC, sampling K by sha256(mint) byte, P0 at the first pool reading >= 60 s after migration, exit P0 + 60 min, HIGH = minimum in the next 20 minutes < 0.3 x P0). The FREEZE amendment for K and the price method is shared by both specs and may be one file.
- **Link sources (frozen):** (1) co-purchase: several accounts in one swap transaction; (2) same first-signature signer = funder proxy, CEX signers excluded using the frozen `exchange_account.txt` above. **(3) Same Jito bundle is NOT available live** (bundle membership is not an on-chain field and no allowlisted source exists), so the forward flag `bundled_nojito` is a DIFFERENT object from the backtested `bundled_all`. MELT's single-source rows are the only evidence for it and are descriptive, in-sample-chosen X.
- **bundled_nojito** = (supply held at migration by accounts that sit in a union-find cluster of >= 2 accounts under links 1 and 2) / (total supply held at migration). Pre-migration transactions only (strictly before P0).
- **Flag (primary, variant B40):** bundled_nojito >= 0.40. Sensitivity variants B30 (>= 0.30) and B50 (>= 0.50) enter Holm. n_trials = 3, Holm family m = 3. The threshold 0.40 is MELT's in-sample Youden choice for bundled_all, not retuned; whether it transfers to bundled_nojito is untested.
- **Early-state baseline flag:** top10_raw_pct >= Y with Y set from calibration data so the baseline flagged share equals B40's calibration flagged share (value written in the FREEZE amendment).
- **Unknown or incomputable** (missing pre-migration transactions, RPC error): not flagged, entry allowed, counted by UTC day.

# 4. Data (allowlist S7)
Public Solana chain over keyless public RPC; frozen exchange-account list above. Jito's explorer/API, Helius and similar keyed indexers are NOT approved. Feasibility is NOT measured: each token has many pre-migration swaps, public RPC allows about 1-2 calls per second (TRIAGE), and the per-token call count is not measured. If the Backtester cannot compute the flag for >= 100 flagged holdout tokens within the allowlist, the verdict is "insufficient (unproven)" or BLOCKED.

# 5. Sample period, split, contamination
Forward cohort, 180 UTC days: day 1 = 2026-12-05, day 180 = 2027-06-02. Calibration days 1-126 (2026-12-05 to 2027-04-09), holdout days 127-180 (2027-04-10 to 2027-06-02), holdout evaluated once. MELT (2024-12-09 to 2025-02-28) is CONTAMINATED (computed and seen) and is not a holdout. Day-90 interim look: counts and coverage only.

# 6. Comparison
Base B = buy every sampled migrated token at P0, exit at P0 + 60 min. With-veto = B minus flagged. Without-veto = B. Report S2 for B40, B30, B50. Matched-random veto placebo (S4): strata = migration UTC day x tercile of ln(pre-migration transaction count), cut points frozen from calibration. Early-state comparison: logistic regression of HIGH on [dev_hold_pct, top10_raw_pct, early10_initial_pct, n_holders, ln(time_span + 1), ln(n_tx)] (as in the MELT plan) vs the same plus [bundled_nojito, bundled_max_cluster], fit on calibration, scored on holdout: ROC-AUC and AUPRC, difference with a 1,000-resample day-block bootstrap CI.

# 7. Metrics and gates
- Classification gates (forward holdout): C1 >= 100 flagged tokens; C2 lift CI lower bound > 1 and precision >= base + 5 pp; C3 label-permutation placebo within migration week, p < 0.01 (1,000 permutations); C4 Mantel-Haenszel OR CI excludes 1 (strata = terciles of n_holders x time_span x dev_hold_pct from calibration); C5 AUC difference CI lower bound > 0.
- Veto-value gates: S3 G1-G5; independent unit = token; cluster = migration UTC day; t > 3 floor.
- Costs: S1 DEX: per leg c = max(measured all-in leg per the DEX measured-components amendment, 2%) where its components are measured, otherwise 2% per side as a provisional floor, and 4% per side at 2x; unmeasured components leave the verdict BLOCKED, so the money verdict is BLOCKED and only classification gates can be met. Report gross with the largest winner removed, median net, winsorized mean (calibration 1st/99th percentiles).
- Careful reading rule: the flag shares 35.71% of MELT tokens; a screen that flags a third of all launches while the base HIGH rate is above 85% is closer to "avoid launches" than to a selective filter. Report the kept set's absolute return next to the lift, and report GOOD tokens lost (strict view).

# 8. Risks
Label circularity (HIGH is a price rule; bundled share is measured at migration, close to the outcome window); survivorship; the forward flag omits the Jito link, so MELT's 0.4 threshold may not transfer; early-state features already carry most of the signal (AUC 0.8388 without bundle); cluster-tool error rates unmeasured; a flag known only at migration may be too late; insiders can split wallets to evade clusters; DEX costs unmeasured; no executable venue for the Owner (these tokens are not measured to be listed on Kraken or Binance.US); data license CC BY-NC 4.0 for MELT-derived inputs.

# 9. Kill criteria
K1: by day 126 fewer than 100 flagged tokens processed. K2: by day 180 C2 or C5 false in the holdout. K3: at the first moment n_flagged >= 100 in any segment, flagged HIGH rate <= unflagged HIGH rate. K4: the flag cannot be computed (for any reason) for more than 50% of sampled tokens in any 14-day stretch. K5: forward flagged share >= 60% of the cohort (the rule then removes nearly every token and is not a screen). Retirement is reported to the Overseers and Lead Brain.

# 10. Not measured
Forward flag rate; forward HIGH base rate; whether the 0.40 threshold transfers to bundled_nojito; Jito-bundle link; RPC budget per token; MEV, priority fees, tips, slippage; cluster false-positive rate; share of tokens whose pre-migration transactions are complete in public RPC.

---
# STANDARD CLAUSES S1-S9 (identical text in every 2026-12-04 veto/filter prereg; the COMMON file holds the same text)

**S1. Costs (binding rules in force when this file is logged; the strictest rule wins; a later cost amendment applies to this spec only if it is stricter or names this spec).**
- **CEX:** `backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md` (sha256 `1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c`; Kraken Pro is the primary venue, decided by the Owner 2026-12-03 23:22 MST via Lead Brain). Pass/fail = max(2 x Kraken Pro Tier-1 taker 0.80% + measured Kraken touch spread + size-aware slippage from walking the Kraken public book, 0.70% RT), about 1.60% RT plus the measured part. Last measured round trips in `backtests/_shared/cost_model.json` (2026-12-03 22:18 MST): BTC 164.956 bps, ETH 162.596 bps. An asset with no measured Kraken book is priced at 160 bps (fees only, a lower bound) and any PASS is downgraded to BLOCKED. This replaces the CEX line of the 22:20 rule (`backtests/COST-RULE-2026-12-03-2220.md`, sha256 `924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b`); the 22:20 CEX formula (Binance.US taker legs + measured spread and slippage, floor 0.70% RT) is kept as a LEGACY comparison column, and the 0.70% floor stays inside the new formula (the brief for these specs also states it). The result must also pass at 2x the pass/fail cost.
- **DEX:** the 22:20 DEX line (max(measured all-in, 2% per side)) as implemented by `backtests/COST-RULE-2026-12-03-2340-DEX-MEASURED-COMPONENTS-AMENDMENT.md` (sha256 `d8f115a3bbe94fe7dc3b8ef4936b04af70be8d536f0c0ddb679af1d298b5e10c`): per leg max(quote cost + network cost + MEV allowance, 2%); round trip = entry leg + exit leg (4% RT at the floor); 2x stress = twice that. If a component cannot be measured the leg is null and the verdict is BLOCKED. The measurement sources that amendment names (Jupiter public quote, Jito tip floor, GeckoTerminal trade tape) are not on the S7 allowlist; a spec here may use them for cost components only if Lead Brain confirms, otherwise its DEX net stays null and BLOCKED.
- **SENSITIVITY ONLY, never pass/fail:** Binance.US fee-only 0.04% RT, Binance.US Advanced 0.14% RT (BTC/ETH) and 0.18% RT (SOL), Kraken maker-maker 0.80% RT and mixed 1.20% RT rows, Coinbase Advanced Intro, OKX US and Bitstamp reference rows, the legacy 22:20 column, Binance.US Buy/Convert (not measured).
- Cost is charged per executed trade inside every net return, so a veto's saved cost is already in its net value and is never added a second time. `results.json` must carry both `cost_passfail` and `cost_sensitivity`.

**S2. Veto metrics.** Let E = every entry the base strategy would take with no veto, V = entries the veto blocks, K = E minus V. r_i = net return of entry i at the pass/fail cost (and again at 2x). Report: n_E, n_V, n_K; losses avoided AL = sum over V of |r_i| where r_i < 0; winners skipped SW = sum over V of r_i where r_i > 0; net veto value NVV = AL - SW (= minus the sum of r_i over V); precision = share of V with r_i < 0; recall = share of all losers in E that are in V; base loss rate; mean r over K, over V and over E; each with the spec's cluster-robust CI. Never present AL without SW.

**S3. Gates (all required for PASS; anything else is FAIL, INSUFFICIENT or BLOCKED).** G1: n_V >= 100 and n_K >= 100 counted in the spec's independent units. G2: t > 3 for (mean r over K minus mean r over V), cluster-robust or block-bootstrap by the spec's cluster. G3: matched-random veto placebo p < 0.05 after Holm (the placebo p is the p-value that enters Holm). G4: NVV > 0 and mean r over K >= mean r over E, at the pass/fail cost AND at 2x. G5: the holdout is evaluated once. If n is too small the verdict is "insufficient (unproven)" and G1 is false; it is never a PASS. A PASS supports keeping the veto only: it never creates an entry, sizes up, widens a stop or relaxes any limit.

**S4. Matched-random veto placebo.** 10,000 draws of a random subset of E with the same size as V, matched on the strata named in the spec, scored with the same NVV statistic; p = (1 + number of draws with NVV_sim >= NVV_obs) / (1 + 10,000). Seed = the first 8 bytes of sha256(this file's sha256 hex + the text "placebo"), read as an integer.

**S5. Multiple testing and trials.** n_trials equals the number of variants listed in the spec (stated in the spec) and is written to results.json and the LEDGER row. Holm correction runs across every variant of the spec (family size stated in the spec; Holm adjusted p can only be larger than raw p and is capped at 1). Any extra variant tried later is a new trial and must be added by a dated amendment before it is computed. DSR/PBO are "null" for filter studies with no strategy return series unless the spec gives one.

**S6. Split and contamination.** Chronological split, calibration first and holdout last, as stated in the spec. Thresholds are frozen in this file; where a threshold must be learned from calibration data, a dated FREEZE amendment is hashed and logged before the holdout is evaluated. The holdout is evaluated once in a single scripted run; any rerun is disclosed in an amendment. Historical data that any team member has already seen is named "contaminated" in the spec and cannot serve as holdout.

**S7. Data allowlist.** Coinbase Exchange, Kraken and Binance.US public endpoints (Binance.US is not global Binance); public chains over keyless public RPC; DefiLlama free endpoints; Coin Metrics community API. Never global Binance (no api.binance.com, no data.binance.vision, no Binance futures) and never Deribit (its Terms of Service 2.4 bar access from the United States and 11.1(h) bans automated collection; see `raw/research/2026-12-03-backup-deribit-terms-check.md`). No sign-ins, no API keys, no accounts, no orders, no transfers, no posts. Any other source needs Lead Brain's written OK and a dated amendment first. A source used by the existing paper fleet but not on this list (DexScreener, GeckoTerminal, Jupiter quote, CoinGecko, alternative.me) is NOT approved by this file unless the spec says it is covered by an existing Lead Brain approval.

**S8. Amendments policy.** This file is immutable (chmod 444; sha256 in `backtests/PREREG-LOG.md`). Changes go in a new dated amendment file next to it, named `<slug>-prereg-amendment-YYYYMMDD-HHMM-<topic>.md`, hashed and logged before any code or computation that depends on it. Never edit this file. Anything decided after any result is visible is labelled POST-HOC. The Overseers decide; results are never self-approved.

**S9. Safety.** Veto or filter only. It can block or shrink an entry; it cannot add one. No trading, sizing or limit change is authorized by this file or by any result under it. Venue note: Kraken Pro is the team's primary venue (cost amendment, 2026-12-03 23:22 MST), spot and long-only; Binance.US is a reference and sensitivity venue; DEX tokens are paper/observation only.
