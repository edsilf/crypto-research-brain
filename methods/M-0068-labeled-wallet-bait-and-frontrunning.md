# M-0068 Labeled-wallet bait and frontrunning

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **descriptive only**

## CFO's note

This is research into whether labelled “smart” wallets are used as bait, or whether other traders try to jump in front of them. The idea is that once wallets are public and copied, the signal may be gamed. It hasn't been given a finished test with results in this catalog. There is not enough data yet to say how often that pattern appears or what it would have meant for a book.

| Field | Detail |
|---|---|
| Also known as | labeled-wallet bait |
| What it is | Research into labelled-wallet bait and frontrunning patterns. |
| Where the idea came from | Whale research note. |
| Suggested by | Dec 3 whale research |
| Pre-registered / locked | not in files |
| Run dates | research note |
| PREREG file(s) | raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data.
- **Results files listed:** raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
topic: Labeled-wallet bait, front-running of tracked wallets, and exit-liquidity traps
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: moderate (mechanism measured in several studies; scale of bait wallets rests on vendor claims)
papers_2026: not confirmed peer reviewed
binance_us: no direct execution path (research only)
legal: review required before person-level attribution
overseer_verdict: O1/O2/O3 all SHRINK — veto/caution/warning flag only; prevalence unproven; do not cite prevalence as fact; no person-level labelling
---

# Labeled-wallet bait and front-running

## Plain-English summary
Once a wallet is labeled "smart money", "KOL" or "whale" and tracked by thousands of followers, its trades become a signal others can trade against. Evidence from several angles: bots can copy or front-run visible profitable transactions (simulation), pump.fun studies find coordinated early-buyer groups and "factory" operations that profit while late buyers lose, and Bubblemaps alleges influencer-linked hidden wallets that sell within minutes of public callouts. Net effect for us: a labeled wallet buying is not a safe entry signal, and can be a reason to skip. The bait detector is unbuilt and unvalidated; prevalence is unmeasured. Allowed use after overseer review: a caution/veto only, never a new buy trigger.

## Sources (with dates) and evidence class
| Source | Date | Class |
|---|---|---|
| Qin et al., Blockchain Imitation Game https://arxiv.org/abs/2303.17877 | created 2023-03-31, upd. 2024-02-16 | (c) counterfactual simulation, 1 Aug 2021–31 Jul 2022 |
| Cernera et al., sniper bots in rug-pull pools https://arxiv.org/abs/2206.08202 | created 2022-06-16, latest version 2024-09-02 (arXiv API) | (a) measured |
| Szwajcok et al., Meme Coin Factories https://arxiv.org/abs/2609.10246 | created 2026-09-09 (preprint, not confirmed peer reviewed) | (a) measured, all 15M pump.fun coins in two years (random samples of transaction data analysed) |
| Gafarov, early-buyer groups https://arxiv.org/abs/2610.39458 | created 2026-10-29 (single-author preprint, not confirmed peer reviewed; one of three Gafarov papers in this batch) | (a) measured |
| crypto.news report on Bubblemaps posts https://crypto.news/bubblemaps-hidden-wallets-crypto-influencers/ | Bubblemaps X post 2026-11-06; article dated 2026-11-07 per Overseer 1 | (b) vendor allegations |
| Jia & Sun, Polymarket copy test https://arxiv.org/abs/2610.34754 | created 2026-10-26 (preprint, not confirmed peer reviewed) | (a) small live test |
| Arkham API Guide, Core Principles https://arkm.com/api/docs | page said "Last updated: January 2026" when scraped earlier this session | vendor documentation: "Attribution is probabilistic, not binary claims" |

The Lookonchain feed item previously cited (https://m.lookonchain.com/feeds/76326, "Specter" / Arkham / THORChain mis-tag) is dropped. Overseers 2 and 3 re-fetched that URL and found a generic feed with no such item, no "Specter", and no THORChain claim. I could not re-source it. Arkham's own wording on attribution remains the API Guide quote above (on `/api/docs`, not the marketing page `/api`; Overseer 3 looked at `/api` and correctly did not find the sentence there).

## What the sources say
- Qin et al.: Ape "could have yielded 148.96M USD in profit on Ethereum, and 42.70M USD on BNB Smart Chain" over one year (simulated), by copying/front-running pending profitable transactions. Mechanism proof, not realized profit.
- Cernera et al.: 130 flagged sniper-bot addresses swapped in 68.7% of rug-pull pools; 31% of their swaps land in the same block as the first liquidity add.
- Szwajcok et al.: strategic actors "often bypass the platform interface and implement these strategies in a highly automated and low-latency fashion"; classes: wash trading, creator address obfuscation, coordinated sell, copycat coins, social-media manipulation; third-party "Market-Manipulation-as-a-service" tools exist.
- Gafarov: late buyers' net cash flow is negative while group members extract more than placebo; a follower at the earliest group signal loses out of sample in all 32 configurations.
- Bubblemaps via crypto.news (allegations): for one influencer, wallets "typically began selling within three minutes of a callout" across 49 promotions (about $125,000 estimated earnings); for another, 534 recommendations in the first half of October with about $130,000 estimated, roughly 40% from trading and 60% from callout rewards, and Bubblemaps said the person acknowledged the methods; a public wallet showed a $70,000 loss while allegedly connected wallets showed $270,000 in gains. Bubblemaps itself called its conclusions "analysis and estimates". Individual names are omitted here and should stay omitted.
- Cielo release notes (Nov 2026): "copy a dev wallet with a Solana trading agent and turn on Snipe token launches to buy their next launch straight away, on any launchpad". Cielo homepage also lists 500k labeled wallets sourced from "fomo, Pump, Axiom, GMGN and more" (vendor claim), which suggests labels propagate across platforms and can be gamed once a wallet enters a leaderboard (my inference). Auto-snipe/copy agents are rejected as tools.

## How we could test it


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0068.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0068.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 1 line(s): L27; e.g. “/ 6 / [labeled-wallet bait and front-running](../raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md) / Trac” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-labeled-wallet-bait-and-frontrunning.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 2 line(s): L3, L14; e.g. “topic: Labeled-wallet bait, front-running of tracked wallets, and exit-liquidity traps” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-smart-money-copy-following.md` | mentions 1 line(s): L45; e.g. “- Labeled-wallet bait: wallets known to be tracked can be run as marketing wallets (Bubblemaps claims, see bai” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-02-whale-lineage-verdict.md` | mentions 2 line(s): L13, L29; e.g. “- The batch describes real, mostly well-sourced phenomena (serial rug operators, bundled supply, labeled-walle” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-02-whale-lineage-review.md` | mentions 1 line(s): L49; e.g. “/ 6 / Labeled-wallet bait and front-running / **SHRINK**: use as a caution principle (labeled wallet buying = ” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-02-whale-lineage-review.md` | mentions 2 line(s): L22, L147; e.g. “/ 6 / Labeled-wallet bait / front-running / SHRINK / Mechanism is real, prevalence rests on one-sided vendor a” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-clean-creator-history/triage.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-launch-bundle-screen/triage.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/triage.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-jittered-bot-sim/triage.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-lengthening-gaps-fading/triage.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-majors-clockwork-hawkes/triage.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pulse-veto-baseline/triage.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-pump-pattern-veto-coinbase/triage.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-rug-deployer-graveyard/triage.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-throwaway-funding-chain-veto/triage.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-04 23:15 | Study file | `backtests/TRIAGE.md` | mentions 2 line(s): L23, L30; e.g. “/ 16 / Smart-money copy-following / labeled-wallet bait / X-Grok smart-wallet hype / wallet tools comparison /” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L210; e.g. “### Labeled-wallet bait” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1229; e.g. “/ Lineage / whale / Labeled-wallet bait / not enough data / — / raw/research/2026-12-03-whale-labeled-wallet-b” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L618; e.g. “/ M-0068 / Labeled-wallet bait and frontrunning / descriptive only / descriptive-only entry: no locked rule se” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L136; e.g. “/ M-0068 / Labeled-wallet bait and frontrunning / descriptive only / descriptive-only entry: no locked rule se” |

Trail size: 21 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Overseer review / clearance ×3; Research note ×3; Results ×1; Study file ×12.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
