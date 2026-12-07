---
id: rug-dev-veto
file: 2026-12-04-rug-dev-veto-prereg.md
author: Crypto Researcher (standing backlog item 2), for the Backtester
written: 2026-12-03 evening, box clock America/Denver (the PREREG-LOG.md row time is authoritative)
status: FROZEN at hash time. Forward-window spec. No code run, no data pulled for this spec.
evidence_class_of_idea: measured phenomenon (papers); filter lift measured once on MELT and FAILED the earlier bar (see 1); veto value on returns: not measured
verdicts_on_idea: Overseers 1, 2, 3 (batch 02, backup whale deep): SHRINK, negative filter only
---

# 0. Plain-English summary
If the wallet that launched a pump.fun token has already launched three or more tokens that crashed, skip the new token. This spec tests that rule on tokens that migrate AFTER today, because the only historical test (MELT, Dec 2024 to Feb 2025) has been computed and seen and cannot serve as a holdout. On MELT the rule barely beat the base rate (88.19% vs 85.80% crashed) and failed the team bar.

# 1. What already exists (referenced, not re-specified)
| item | path | sha256 | state |
|---|---|---|---|
| MELT graveyard backtest plan (DEV/DEV_OR_FUNDER, k 1-3) | `backtests/2026-12-03-rug-deployer-graveyard/test_plan.md` | `ee2024720047bd7f9b96c2133d3cf736583ad20e89a17c02cdc74e44f6ce324a` | run; results seen |
| its dated amendment (no DEX default costs; extras) | `.../test_plan-amendment-20261203-2215.md` | logged in PREREG-LOG (22:08 MST row) | run |
| MELT result | `.../results.md` | n/a | holdout n=12,442; DEV k=3 flagged 1,135 (9.12%); precision 88.19% vs base 85.80%; lift 1.031 (95% CI 1.008-1.054); Mantel-Haenszel OR 0.914 (0.737-1.134); dev-identity placebo p 0.0050; Welch t 4.66 (gross, 2%/side floor, provisional). Verdict FAIL (criteria 2 and 4 failed). Kept and all-token sets both lose after costs; the filter reduces loss, it does not create a profit. |
| forward paper veto on trend entries | `backtests/paper-fleet/preregistration/lineage_graveyard.md` (v1, registered 2026-12-03 22:27 MST) | file `88f75c7c6e8eb8d7bccb1fe6f5b2ff81dda8ad52c08591cb74b5a0e58aeb107c`; rules `945a646da593be9c62e7b29c9810341ca17351f927852603b295d753ab35d46a` | running as paper; 0 trades when read; it only sees fleet-universe tokens (liquidity and age filters), not launch-time tokens |
| frozen graveyard file | `backtests/paper-fleet/data/graveyard_melt_dev_high.csv` | `69cbb0db28fc7d9a8255a7c222563b30d80d68bd007949d4fce017850a9fffe1` | 29,919 data rows (29,920 lines incl. header) |
| clean-creator test (CLEAN leg) | `backtests/2026-12-03-clean-creator-history/test_plan.md` | `11eea00688757746991eacf71238dd95ee5e0e72e0c72393f94e3374331c780c` | run; classification FAIL |
| throwaway funding-chain veto | `backtests/2026-12-03-throwaway-funding-chain-veto/test_plan.md` | `9dc8bd0f8227138c41b0b3d12b003a7d0871f011f93b942cd3bf8cffc660b141` | separate rule; not re-specified here |

Other evidence (Overseer 1 batch-02 verdict, cross-check W3.9/W3.10): Chen et al. labels are heuristic (382-sample audit, 0.26% false-positive estimate); Gafarov 2610.41597 says team results are fragile and flip sign near 2% per side; Gafarov 2611.11436: 9 of 19 teams become identifiable only after their last launch; Marino et al. 2602.14860: "conditioning on prolific token creators does not improve predictive performance"; rugs complete within minutes to an hour (Li et al.). A clean deployer is not safe. These cut against the rule.

What this spec ADDS: a forward-cohort classification test with the veto-value metrics of S2, a matched-random veto placebo (S4), a Holm family, and kill criteria. It does not change the registered MELT or fleet rules.

# 2. Hypothesis and null
- H1 (classification): among forward migrated pump.fun tokens, tokens whose creator wallet has >= 3 earlier HIGH-risk tokens in the graveyard are HIGH-risk more often than unflagged tokens, by at least 5 percentage points with lift CI lower bound > 1.
- H0: the HIGH-risk rate of flagged tokens equals that of unflagged tokens (lift = 1).
- H2 (veto value): skipping flagged tokens raises the mean net-of-floor return of the base set (NVV > 0) by more than a matched-random veto of the same size does.
- H0-V: NVV is no larger than a matched-random veto's NVV.

# 3. The exact rule (every constant frozen)
- **Cohort (FLC):** every pump.fun token that migrates from the bonding curve to its AMM pool, taken from public Solana chain data, with migration block time at or after this file's logged time (UTC). Survivorship: tokens that never migrate are absent, as in MELT.
- **Sampling:** token j is processed iff the first byte of sha256(mint address as base58 text) is < K, K an integer 1-256. K is set in a dated FREEZE amendment (S6) after the Backtester measures RPC throughput and BEFORE any outcome is computed; K cannot change afterwards. Unprocessed tokens are counted and logged by UTC day.
- **Creator wallet (dev):** the `creator` field of the token's pump.fun bonding-curve account (the same read the paper fleet uses). Equivalence with MELT's "first trader of the mint transaction" is not measured; the share of tokens where the two differ is reported if the first trader is also logged. Unknown creator = not flagged, entry allowed, counted.
- **Graveyard G(t)** at decision time t = migration time of token j: (i) the frozen file above (dev wallet with count n_high from MELT tokens labelled HIGH) plus (ii) forward-cohort tokens i with migration time + 24 h <= t and label HIGH. n_high(dev) = total count over (i) and (ii).
- **Flag (primary, variant R3):** n_high(dev of j) >= 3. This is the DEV k=3 rule MELT selected; it was selected on MELT only and is not tuned here.
- **Entry (hypothetical, for returns):** buy 1 unit at pool price P0 = the first pool-state reading taken >= 60 s after migration time. Exit at the pool price 60 minutes after P0's time (primary); +20 min and +24 h are descriptive only. Gross returns from on-chain pool reserves; no off-chain price source.
- **Outcome label HIGH:** minimum pool price in (P0 time, P0 time + 20 min] < 0.3 x P0. MELT's second clause (manual "manipulated" flag) is not reproducible and is dropped; its reference price is the migration price, ours is P0, so forward base rates are not comparable to MELT's 85.80%. GOOD = minimum >= 0.7 x P0. MEDIUM otherwise. Primary classification: positive = HIGH; strict view: HIGH vs GOOD.
- **Pool-price method:** derived only from on-chain reserves (public RPC), sampled at least every 60 s from P0 to P0 + 60 min. The exact reserve-reading method is documented by the Backtester in the FREEZE amendment before any outcome is computed.
- **Variants (n_trials = 3, Holm family m = 3):** R3 (primary), R2 (n_high >= 2), R1 (n_high >= 1). R1 and R2 are sensitivity variants but enter Holm.
- **Funder-hop variant (DEV_OR_FUNDER) is NOT included:** public files gave one hop only, live multi-hop tracing is not measured, and the MELT signer file has no forward equivalent.

# 4. Data (allowlist S7)
Public Solana chain over keyless public RPC (pump.fun program `6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P` as read by the paper fleet; AMM pool accounts). Frozen graveyard file above. No Helius or other keyed provider (needs an account: not approved). DexScreener, GeckoTerminal, Jupiter quote are NOT approved by this file. Feasibility is NOT measured: the TRIAGE note says public RPC allows about 1-2 calls per second; the call budget per token is not measured. If the Backtester cannot reach >= 100 processed flagged tokens in the holdout under the allowlist, the verdict is "insufficient (unproven)" or BLOCKED, and the reason is written down.

# 5. Sample period, split, contamination
- Forward cohort, 180 UTC days: day 1 = 2026-12-05, day 180 = 2027-06-02.
- Calibration = days 1-126 (2026-12-05 to 2027-04-09): used only to confirm coverage, accumulate the forward graveyard and report; nothing is tuned. Holdout = days 127-180 (2027-04-10 to 2027-06-02), evaluated once.
- MELT (migrations 2024-12-09 to 2025-02-28) is CONTAMINATED: its results were computed and seen. It is not a holdout for this spec.
- An "interim look" at day 90 may report counts and coverage only, not lift, unless a kill criterion in 9 fires.

# 6. Comparison
Base strategy B = buy every sampled migrated token at P0, exit at P0 + 60 min. With-veto = B minus flagged tokens. Without-veto = B. Report S2 metrics for R3, R2, R1. Matched-random veto placebo (S4): strata = migration UTC day x tercile of ln(pre-migration transaction count) (tercile cut points frozen in the FREEZE amendment from calibration data). Also report the dev-identity permutation placebo (1,000 permutations of the dev column among tokens, as in the MELT plan) for the classification gates.

# 7. Metrics and gates
- Classification gates (same as the registered MELT bar, applied to the forward holdout): C1 >= 100 flagged tokens; C2 lift CI lower bound > 1 and precision >= base rate + 5 pp; C3 dev-identity permutation p < 0.01; C4 Mantel-Haenszel OR (strata = terciles of n_holders x time_span x dev_hold_pct, frozen from calibration) with 95% CI excluding 1. Report precision, recall, FPR, lift with Wilson/Katz CIs, base rate, share flaggable at all (cold start), strict view, per-month lift.
- Veto-value gates: S3 G1-G5. Independent unit = token; cluster = migration UTC day. t > 3 is a floor, not a target.
- Return costs: S1 (DEX): net_i = (1 + r_i)(1 - c)/(1 + c) with c per leg = max(measured all-in leg, 2%) as defined by the DEX measured-components amendment of S1 where its components are measured at that leg (Jupiter quote, base and priority fee, Jito tip, MEV heuristic), and otherwise c = 2% per side as a PROVISIONAL floor (not measured); the 2x stress is twice the per-leg cost (4% per side at the floor). Because measured DEX costs are missing, any money-related verdict is BLOCKED; classification gates are reported separately and are the only gates that can be met.
- Also report gross return with the single largest winner removed, and the median net return (return_ratio-style outliers: winsorize at the calibration 1st and 99th percentiles; raw mean flagged as outlier-driven).

# 8. Risks
Label circularity (HIGH is a price-drop label; the dev history is independent of the post-migration window but the label is a price rule); survivorship (migrated only); the flag may be too late to act (decision is at migration, rugs finish within minutes to an hour); dev-wallet churn and fresh wallets make the flag blind to new operators (cold start); CEX-funded wallets hide lineage (MELT: 26.4% of dev wallets have a CEX first signer, 6.8% no signer record); the 5 pp bar failed on MELT; no executable venue for the Owner (these tokens are not measured to be listed on Kraken or Binance.US), so any use is DEX paper only; wash-trade and Sybil manipulation of the graveyard; the frozen graveyard is 2024-12 to 2025-02 data and ages; data license CC BY-NC 4.0 (non-commercial research use) for the MELT-derived file; RPC rate limits and sampling bias (K).

# 9. Kill criteria (any one retires the rule as a standalone veto; written down, no discretion)
K1: by day 126 fewer than 100 flagged tokens were processed. K2: by day 180 C2 or C3 is false in the holdout. K3: forward flagged HIGH-rate <= forward unflagged HIGH-rate (point estimate of lift <= 1.00) at the first moment n_flagged >= 100 in any segment. K4: processed share < the FREEZE amendment's declared minimum for more than 14 consecutive UTC days. K5: any evidence that the creator field or label method leaks post-migration information. A kill is reported to the Overseers and Lead Brain; it does not delete data.

# 10. Not measured (written plainly)
Forward flag rate; forward HIGH base rate; RPC call budget per token; MEV, priority fee, tips, slippage on any exit; first-trader vs creator-field equivalence; 3-hop funder lineage; share of rugs completed before a human could act; precision on Binance.US (not applicable).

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
