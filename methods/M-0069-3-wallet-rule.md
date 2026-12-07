# M-0069 3-wallet rule

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **descriptive only**

## CFO's note

This was a proposed entry rule that needed agreement from three wallets before buying. The idea is that a move confirmed by several watched wallets might be more reliable than copying one wallet. It hasn't been tested as a finished book, and all three overseers who split this leg rejected it as an entry rule. There is not enough data for a results verdict; it did not move forward as an entry system.

| Field | Detail |
|---|---|
| Also known as | three-wallet rule |
| What it is | A proposed three-wallet entry rule from the Dec 3 whale deep-dive. |
| Where the idea came from | Overseer whale deep verdict. |
| Suggested by | Dec 3 overseer review |
| Pre-registered / locked | not in files as a cleared entry rule |
| Run dates | review only |
| PREREG file(s) | raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data. All three overseers who split this leg rejected it as an entry rule.
- **Results files listed:** raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
reviewer: Crypto Overseer 1 (independent risk review for the Owner)
reviewed: backup batch, whale lineage deep dive (index 2026-12-03-backup-batch-whale-deep.md + 6 files 2026-12-03-backup-whale-*.md + scripts/data in <workspace>/backup-whale-deep/)
other overseers' verdicts read: none
authority: block or shrink only; nothing here loosens a limit
scope note: Lead Brain relayed that the Owner put DEX/Solana memecoins in scope. The Owner has not confirmed this in Overseer 1's chat. Solana-lineage items below are judged conditionally. The BTC/ETH items fit Binance.US regardless.
research files modified: none
---

# Overseer 1 verdict: backup whale deep dive

## Overall verdict: SHRINK (with several items REJECTED)

- Nothing in this batch is approved as a trading rule. Nothing moves to the 30-day paper stage.
- Allowed use: **veto and research only.** A hit may block or shrink. A clean result is "no information", never a pass.
- The batch's strongest parts are descriptive and checkable (traces, execution microstructure, pump-group measurements). Its "tradable" claims are untested.
- Two headline statements need correcting (see Errors): the Marino et al. result is mixed, not a clean contradiction, and the ETH exchange-netflow evidence is weaker than "moderate".
- **Joining or following pump groups: REJECT outright.** Pump-group data is acceptable only as an avoid-list signal.
- Unknown on a safety check means REJECT for trading. Funding trace accuracy, exchange-wallet label accuracy, fresh-wallet false-alarm rate, and legal review of person-level attribution are all unknown.

## Per-item table

Evidence class: (a) measured, (b) claim/vendor/anecdote, (c) simulated or screenshot.

| # | Item | Evidence class (my read) | Verdict | Reasons |
|---|---|---|---|---|
| 1a | Bloodline sort: ROTTEN leg (funder linked to past rugs = kill) | (a) phenomenon, from batch 02 sources | **SHRINK**: veto only | Same as my batch-2 items 1 and 3: hit = avoid, miss = no information. Launchpad stealth-deployer/relay tools (vendor claim) and the traces below mean misses will be common. |
| 1b | Bloodline sort: CLEAN leg (funder has history of tokens that held = buy) | (a) weak and mixed; (b) anecdote | **REJECT** as a buy signal | Marino et al. does not support it, but does not cleanly refute it either (see Source checks). The only creator test (graduation outcome, not profit) reports a suggestive positive for the top-10 successful creators with small counts, and its conclusion says no improvement. Reputation farming (0xwhippa story) and front-running of known devs (Shade post) are unverified claims. No test with costs, stops or a profit outcome. Unknown safety status of a "clean" label. |
| 1c | Bloodline sort: UNKNOWN + "3 smart wallets in 10 min" | (a) batch 02 follow-test negatives; Bai (a) on a different venue | **REJECT** | Convergence copy-trading. Gafarov's follower lost in all 32 configurations (batch 02). Bai's decomposition is on Uniswap v3 USDC-WETH and an on-chain order book, not memecoins (the file says its application here is inference). |
| 1d | mikoggez profit claims ($500 to $32,418.70, $300 to $41,286, 152 trades 108 green) | (c) | **REJECT** (no evidentiary weight) | Verified on X: the post is dated 2026-11-29 15:04 UTC, about 186K views, from an account created 2026-10-24 with 1,052 followers; its text presents "$500 → $32,418.70 overnight" as a result. The Researcher says the post and article label the numbers "simulated"; I did not confirm that wording (I read the tweet text, not the article body). No transaction hashes found by the Researcher. |
| 2 | Worked lineage traces (3 traces) and "throwaway chain" veto feature | (a) hops, verified; (a) none for predictive value | **SHRINK**: use only to build a service-address exclusion list and a candidate veto feature for testing. No gate until tested against outcome labels. | Traces 1 and 2 reproduce on-chain. Trace 3 is 6 recorded traces (not 7), biased sample, no outcome labels. A throwaway-chain flag is a hypothesis; it is not shown to predict a rug or collapse. Legitimate privacy-minded devs may do the same (the file says so). Solana-only; applies only if the Owner confirms DEX scope. |
| 3 | Fresh-wallet pre-event funding (Hyperliquid, Polymarket) | (a) timelines as published; (b) attributions; no (a) on predictive value | **REJECT** for trading. Research at wallet level only. | The false-alarm rate is "the key unknown" per the file, so it is unknown on a safety check. Informed entries are usually complete before an alert (the file says the final buys were about 3 hours before the event). Not on Binance.US; Hyperliquid/Polymarket. Legal flag: acting on suspected material non-public information. Person-level naming issues (see Errors 4-5). |
| 4 | How whales execute buys (TWAP, splitting, herding vs racing, fills vs orders) | (a) two 2026 preprints + one Researcher measurement | **SHRINK**: context for reading whale-alert posts only. Not a signal. | Barone & Lillo and Bai verified. The file itself calls it weak as a signal. Hyperliquid/Uniswap evidence, not memecoin or Binance.US. Overlaps backup-pulse whale-execution footprints. |
| 5a | ETH exchange net-inflow predicts lower ETH returns (Chi, Chu & Hao) | (a) in-sample regressions, 2017-2023, no costs | **SHRINK**: candidate for a pre-registered backtest only. Not approved as a trade rule or as a DCA skip/halve overlay. | See ETH netflow audit below. Evidence is weaker than "moderate". Intraday 1-6 h signal, and hourly flow data is not free. |
| 5b | BTC exchange net-inflow signal | (a) mixed | **REJECT** | Chi finds no BTC predictive power except a positive sign at 4 h. Hoang & Baur (abstract) report the opposite sign for BTC (negative), and say inflows are themselves triggered by large negative shocks. The two papers conflict. |
| 5c | "Accumulation" via outflow streaks (H3), and Glassnode accumulation score | (b)/(none) | **REJECT** | Chi: "no consistent relationship" for ETH net outflows. Glassnode score is vendor documentation with no test. |
| 5d | CryptoQuant exchange whale ratio backtest | (b) vendor | **REJECT** | Verified as described: 60 events, medians, 17-38 per split, no costs or significance tests, 15 of 60 events in 2022. Vendor's own words: "tendencies, not rules". |
| 6a | Coordinated pump groups as an avoid-list | (a) several measured datasets, mostly 2018-2023 CEX data plus 2026 Telegram/BSC studies | **SHRINK**: veto only. | Papers verified. The proposed Coinbase/Kraken minute-data veto is untested (X, Y, Z thresholds unset). It needs a "no catalyst" condition, since listings look similar. Not measured on Binance.US. |
| 6b | Joining, copying or front-running pump groups or "VIP" calls | (c) simulated returns in some papers | **REJECT outright** | Market manipulation exposure. Measured outcomes for late buyers are negative: about 30% relative price drop a year after (Clough & Edwards); honeypot variant where organizers gain in 99.3% of 3,677 events (Cernera et al.). The 60% return in Xu & Livshits is a 2018-19 model result. |


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0069.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0069.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-whale-bloodline-sort-audit.md` | mentions 1 line(s): L29; e.g. “The post sorts each new memecoin by tracing the dev's SOL back three hops: funder linked to past rugs = kill; ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-whale-deep-verdict.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 1 line(s): L148; e.g. “Nothing is approved as a trading rule. Nothing moves to paper. A hit may block or shrink; a clean result is no” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L235; e.g. “### 3-wallet rule” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1232; e.g. “/ Lineage / whale / 3-wallet rule / not enough data / All three overseers who split this leg rejected it as an” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L619; e.g. “/ M-0069 / 3-wallet rule / descriptive only / descriptive-only entry: no locked rule set or code that opens po” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L137; e.g. “/ M-0069 / 3-wallet rule / descriptive only / descriptive-only entry: no locked rule set or code that opens po” |

Trail size: 6 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Overseer review / clearance ×1; Research note ×1; Results ×1; Study file ×1.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
