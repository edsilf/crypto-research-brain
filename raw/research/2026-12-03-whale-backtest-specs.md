---
date: 2026-12-03
topic: Pre-registered offline backtest specs for the Backtester — graveyard, funding-source, and bundle filters (batch 02 whale lineage)
status: revised-after-overseer-review
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
audience: Backtester (do not run these tests in the research revision that wrote this file)
binance_us: no direct execution path; these specs are research-only on public on-chain datasets
legal: wallet-level outputs only; legal review required before person-level attribution or storing mixer-linked address sets
---

# Backtest specs (pre-registered) — Batch 2 filters

This file specifies offline tests. It is not a result. The Researcher has not run these tests. Nothing here is a buy trigger. A filter may only veto or skip; a miss or "clean" result is not a pass and does not increase size or loosen a stop.

Overseers 1–3 all SHRINK the graveyard, funding, and bundle ideas to negative-filter / research use, and require a time-split, placebo and early-curve controls, costs, and a stated statistical bar before any later paper stage is even discussed. Idea 5 (copy-following) is REJECT as an entry signal; a paper-only shadow test is included at the end only as a research option permitted by O1 and O2, not by O3, and is not a priority.

Path to any later live use is unchanged and is not opened by this file: backtest → 30 days paper → small size → the Owner's approval. At every stage: 0.5% risk per trade, 1x max exposure, reward:risk >= 1.5, 2% daily loss stop, max 5 open positions, stop with every buy. Launch-minute memecoin entries that cannot place a stop, or that can be drained before a fill, do not meet those limits and cannot advance.

## 0. Shared rules (apply to every test below)

### 0.1 Data and licenses
- Primary public datasets: SolRPDS (arxiv:2504.07132), Chen et al. ITW-76469 + Benchmark-117 + 382-sample audit (arxiv:2603.24625, latest version 2026-05-31), MELT / git-disl/MELT (arxiv:2602.13480, latest version 2026-05-21). Verify licenses before download.
- Optional raw pulls: Helius Free RPC (1M credits, 10 req/s) to compute first incoming native SOL transfers; Etherscan Free within 3 calls/s and 100,000 calls/day, selected chains only. Do not use paid funded-by endpoints unless already approved. Do not sign up for tracking vendors with funds. Do not click referral links.
- 2026 papers cited as context are not confirmed peer reviewed.

### 0.2 Time split (no lookahead)
- Freeze a cutoff T before looking at test outcomes.
- Build any graveyard, funding graph, bundle features, thresholds, and exclusion lists from data with timestamps < T only.
- Score only launches (or trades) with timestamps >= T.
- If a dataset has an author-provided chronological split (MELT 7:3), use it or state why a different T is used, before seeing test metrics.
- Do not tune on the test half.

### 0.3 Controls
Every filter must be compared to:
1. A **shuffled-label / placebo** control (shuffle rug or team labels across eligible launches, or activity-matched random wallets, as specified per test).
2. A **matched early-curve-state baseline** (Gafarov 2610.39458: group structure "add no information beyond early curve state"). Match on reserve/liquidity and age at the decision time, or include those as the baseline model and test incremental value.
A filter that does not beat both, with a pre-registered success rule, is dropped.

### 0.4 Label hygiene
- Report results on Chen Benchmark-117 and the 382-sample audit **separately** from heuristic-labeled rows (Chen's 76,469 and any SolRPDS heuristic labels).
- State the label definition next to every lift number, and whether the outcome used to score the filter overlaps the features used to build the label (circularity).
- MELT Table 10 labels and losses both use post-migration prices; do not treat that paper's 26.64% vs 60.71% figures as an independent confirmation of the simple linked-supply rule.

### 0.5 Cost model (required for any loss or return figure)
Quote or compute net of all of the following. If a component cannot be measured, state it as unknown and do not claim a net edge.

| Component | Convention (pre-registered) | Source / note |
|---|---|---|
| Trading fees (per side) | Floor of **2% per side**, or the larger of the event's actual fee and 2% per side if event fees are available | Gafarov arxiv:2610.41597 (this figure concerns the sign of team cash-flow results, not the 2610.39458 follower test). Use as a cost floor, cited to 2610.41597. |
| Slippage | At least 1.5% per side, or a book/curve-based fill at the delayed timestamp, whichever is more conservative | Gafarov 2610.39458 models slippage; O2 reports a 1.5% convention in that paper |
| Priority tips / gas | Actual tips and base fees when the dataset has them; otherwise a stated conservative pad, not zero | O3: not quantified anywhere in the batch; must be included or marked unknown |
| MEV / sandwich | A stated conservative pad or a replay against the next observed aggressive trade; not zero | O3: not quantified in the batch |
| Latency | Decision time plus a delay ladder: 5 s, 15 s, 60 s, 120 s. Report each rung. One-second informativeness (Zhai) is not a fill assumption for a delayed actor | Jia & Sun live confirmation gaps 46–188 s; Gafarov: O2 reports about one percentage point per extra second per trade in that paper (re-extract if used) |
| Exit | A **fixed** exit rule chosen on the training window only (time stop, curve/reserve threshold, or a stop + target compatible with R:R >= 1.5). **Not** MELT-style random sells within an hour | Overseer 2: random-exit results are not accepted as a strategy result |

If the ~2% + 1.5% slippage floor is too harsh for a specific venue, say so and still report that floor as a sensitivity case.

### 0.6 Statistical bar (for any claim of edge or useful lift)
- Test sample: **100+** launches or trades, never used for tuning.
- **t-stat > 3** on the primary net-of-costs metric (or a pre-registered equivalent with a confidence interval that excludes the control).
- Also report the same metric **with the single largest winner removed** (Jia & Sun check: paper +44.18 pUSD became −11.89 pUSD).
- Report precision, recall, rug-rate lift vs base rate with a CI, and the share of positive hits that had already rugged (or become untradeable) before the 60 s delay rung.
- Do not claim an edge on heuristic-labeled data alone.

### 0.7 Output and use
- Wallet-level only. No person names, no "this person is a rugger / bait" labels.
- A positive filter hit means **avoid or shrink only**.
- A negative (no hit) means **unknown**, never "cleared".
- Legal review is required before person-level attribution or storing mixer-linked address sets. A hop through a mixer or unsupported bridge is recorded **unresolved** and counts as a veto, not a pass (ideas 2: REJECT as a work item; do not build a deanonymizer).

### 0.8 Uncovered red flags (add-on tests, not substitutes)
This batch did not test these. Run them as separate, pre-registered checks if the data support it; do not treat a silent file as a pass:
- Thin liquidity (e.g. pool or curve liquidity under a training-only threshold; Solidus's $1,000 figure is a collapse definition, not a trading rule).
- Token unlocks (unlock calendar vs the decision time).
- Clockwork wash-bot buying (regular inter-trade gaps / coordinated size; see also the pulse-theory notes, without mixing their labels into these features until defined).
- "No catalyst" (no public listing, product, or scheduled event at launch — definition must be written before scoring).

---

## Test A — Rug-dev graveyard (negative filter)

**Question.** Does a launch whose deployer or funding-linked wallets appear in a time-split graveyard have a higher subsequent rug rate (or worse net return) than placebo and early-curve-matched controls?

**Construction.**
1. From data < T, build graveyard G(T) of labeled rugged tokens and the wallets behind them (deployer, initial LP, and funding-linked wallets under the hop rules in Test B, using only pre-T links).
2. For each launch >= T, flags: (i) same deployer in G(T); (ii) shared funder at ≤3 hops with a G(T) wallet; (iii) bundle-trace overlap with a G(T) wallet, if MELT-style bundle IDs are available; (iv) contract/metadata similarity, if available. Pre-register which flags are in the primary rule (recommended primary: i or ii).
3. Outcome: the dataset's rug label, reported on Benchmark-117 / 382-audit separately; also a net-of-costs return under the fixed exit and cost model, if prices exist.
4. Controls: shuffled graveyard membership; early-curve matched launches without a graveyard link.

**Success (to keep the filter as a veto research candidate).** Lift in rug rate (or worse net return) vs both controls, CI excluding zero, on the manually verified subset if it has 100+ scored launches; otherwise report the verified subset as descriptive and do not claim the bar is met. If most hits already rugged before the 60 s rung, the filter is too late to act on and stays a research note.

---

## Test B — Funding-source tracing (sensitivity + veto flag)

**Question.** How often does a ≤3-hop first-funder walk actually see a useful link, and does a pre-T "linked to a known-rug funder" flag have lift after controls?

**Construction.**
1. For each start wallet (deployer and, optionally, top-N early buyers), walk the first incoming native-token transfer up to 3 hops.
2. Stop a branch at a CEX hot wallet, bridge, router, mixer, contract, or a wallet with more than K distinct fundees (K chosen on the training window only). Record the stop reason.
3. Pre-register hop-depth variants: 1, 2, and 3 hops, reported separately.
4. Metrics (descriptive, required even if lift is not claimed):
   - **CEX dead-end share:** fraction of start-set wallets whose walk ends at a CEX or known service at hop 1, 2, or 3.
   - **In-window invisibility share:** fraction with no native non-protocol funding transfer in the observation window, and the fraction with none before first buy (Gafarov 2610.39458: "Funding is mostly invisible"; 35% of the 126-wallet team and 21% of c7 had any inbound SOL; fewer than one in six before first early buy).
   - Giant-component size as the service-address exclusion list grows (Gafarov: raw clustering "collapses into one giant component").
   - Hand check: 50 wallets vs the Solscan (or Etherscan) "Funded by" UI.
5. Lift arm: "linked at ≤d hops to a pre-T graveyard wallet" vs placebo and early-curve controls, with the cost model if returns are reported.

**Success.** The descriptive shares must be reported. The lift arm uses the same bar as Test A. If invisibility or CEX dead-ends dominate, say so and keep the walk as a veto-only flag with known blindness, not a safety pass.

---

## Test C — Launch bundle / insider-cluster screen (negative filter)

**Question.** Does a simple linked-wallet supply-share rule, applied at a pre-registered decision time (recommended: minute 5, or at migration if only MELT migrated tokens are used), add information beyond early curve state, net of costs?

**Construction.**
1. Feature: share of supply held by wallets linked by the same funding / bundle / co-funding rules as Test B, computed only from data available at the decision time.
2. Threshold X chosen on the training half only.
3. Baseline: early curve reserve/liquidity and age only (and, optionally, raw holder count without linking). The filter must beat this baseline (Gafarov: signals often arrive when the curve already holds 20 SOL and "add no information beyond early curve state").
4. If using MELT: state that the 41,470-launch table is a migrated-token set; do not generalize to all launches. Do not treat Table 10 (MLP top-100 loss 26.64% vs 60.71% no model; random 100 sells in the next hour; no costs in the method text) as the result of this test.
5. Outcome: rug label and/or net-of-costs return under the fixed exit, not random exits.
6. Controls: placebo (shuffle linked-supply ranks); early-curve matched launches.

**Success.** Incremental lift vs the early-curve baseline and vs placebo, net of the cost model, meeting section 0.6. A selected basket that still loses money after costs is a loss reducer at best, not a strategy, and may be kept only as a veto if it significantly reduces loss vs controls after costs. Otherwise drop it.

---

## Test D — Optional paper-only smart-wallet shadow (research only; not a priority)

Permitted as research by Overseers 1 and 2; Overseer 3 REJECT idea 5 with no paper-pipeline entry. Do not run this until vendor API terms for any labeled-list source are read. No capital, no vendor auto-buy / snipe / copy agent, no live following.

**Question.** Does following a pre-registered "smart" wallet set beat an activity-matched placebo after delay, fees, and slippage?

**Construction.**
- Rank or select wallets only on a window that ends before the test window (no hindsight ranking on the test period).
- Delay ladder: include 60 s and 120 s (not only 5–15 s). Zhai's one-second Hyperliquid result is not a fill assumption.
- Cost model in section 0.5, plus any vendor fee if a labeled list from a terminal is used (Cielo official docs: 1% agent / 0.6% manual; GMGN fees unverified — do not assume 0).
- Placebo: activity-matched random wallets and a random-entry benchmark (Gafarov 2610.39458).
- Success: positive net edge vs placebo at >= 60 s delay, CI excluding zero, 100+ trades, t > 3, holdout unused for tuning, and the same sign after removing the single largest winner. If it fails, drop it. This test cannot advance to paper as a buy rule unless and until those bars are met and a Binance.US (or separately approved) execution path exists.

---

## Reporting checklist (Backtester)

For each of Tests A–C (and D if run):
- [ ] License check done
- [ ] T and training-only thresholds written down before test metrics
- [ ] Hop depth 1/2/3 (Test B) and CEX dead-end + invisibility shares
- [ ] Placebo and early-curve controls
- [ ] Verified-label subset reported separately
- [ ] Cost model applied (fees, slippage, tips/gas, MEV, latency rungs) or components marked unknown
- [ ] Fixed exit (not random)
- [ ] n, period, precision/recall, lift with CI, t-stat, largest-winner-removed, share already rugged before 60 s
- [ ] Wallet-level outputs only
- [ ] Explicit statement: no buy signal; veto only
- [ ] Binance.US path: none, unless a listed asset was pre-registered
