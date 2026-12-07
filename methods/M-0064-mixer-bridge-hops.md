# M-0064 Mixer / bridge hops

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Whale / who's-buying** · Status: **descriptive only**

## CFO's note

This idea would flag wallets that hop through mixers or bridges as a quality clue. The idea is that those hops might mark funds being hidden or moved in a way that changes risk. It hasn't been given a finished test with results in this catalog. There is not enough data yet to say how it would have done.

| Field | Detail |
|---|---|
| Also known as | whale-mixer-bridge-hops |
| What it is | Use mixer or bridge hop patterns as a wallet-quality flag. |
| Where the idea came from | Whale lineage research. |
| Suggested by | Dec 3 whale research |
| Pre-registered / locked | not in files |
| Run dates | research note |
| PREREG file(s) | raw/research/2026-12-03-whale-mixer-bridge-hops.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data.
- **Results files listed:** raw/research/2026-12-03-whale-mixer-bridge-hops.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-whale-mixer-bridge-hops.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
topic: Whale lineage — mixer and cross-chain bridge hops (methods and limits of tracing through them)
status: revised-after-overseer-review
batch: 02 (whale lineage)
author: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
evidence_strength: moderate (measured, but mostly forensic/AML studies; no trading-signal evidence)
papers_2026: not confirmed peer reviewed
binance_us: no direct execution path (research only)
legal: review required before person-level attribution or storing mixer-linked address sets
overseer_verdict: O1/O2/O3 all REJECT as a method or work item; keep only the rule that a mixer or unsupported-bridge hop is recorded "unresolved" (unknown / risk flag, never a pass)
---

# Tracing through mixers and bridges

## Plain-English summary
Mixers and bridges are where a 3-hop funding trace usually breaks. Academic work shows the break is partial, not total: a minority of Tornado Cash withdrawals can be linked back to deposits through user mistakes, and new bridge-matching systems recover most transfers on the protocols they were built for. But coverage varies a lot by bridge, key datasets are not always obtainable, and some linking rules are statistical (probable, not proven). For our purposes a hop that crosses a mixer or an unsupported bridge should be recorded as "unresolved", never silently continued, and unresolved is a risk flag (block), never a pass. Overseers 1, 2 and 3 all reject this as a method or work item; I agree. No deanonymizer will be built.

## Sources (with dates) and evidence class
| Source | Date | Class |
|---|---|---|
| Cristodaro, Kraner, Tessone, "Clustering Deposit and Withdrawal Activity in Tornado Cash: A Cross-Chain Analysis" https://arxiv.org/abs/2510.09433 | created 2025-10-10, latest version 2025-11-18 (arXiv API; preprint; full text was not indexed in my earlier read, abstract used) | (a) measured, Ethereum/BNB Chain/Polygon |
| Lin et al., XSplicer "Bridging the Opacity…" https://arxiv.org/abs/2609.18158 | created 2026-09-16 (preprint, not confirmed peer reviewed) | (a) measured, 7 bridge protocols |
| Zheng et al., "SoK: Cross-Chain Transaction Identification and Matching" https://arxiv.org/abs/2608.17532 | created 2026-08-18 (preprint, not confirmed peer reviewed) | (a) literature synthesis |
| Kovács & Seres, "Anonymity Analysis of the Umbra Stealth Address Scheme" https://arxiv.org/abs/2308.01703 | created 2023-08-03 (preprint) | (a) measured |
| Wu et al., Tutela (open-source tool) https://arxiv.org/abs/2201.06811 | created 2022-01-18 (preprint) | tool description |

## What the sources say
- Tornado Cash (abstract): "5.1 - 12.6% of withdrawals can already be traced to their originating deposits through address reuse and transactional linkage heuristics"; a first-in-first-out temporal-matching rule adds "a further 15 - 22 percentage points"; authors say statistical tests show FIFO matches are unlikely by chance (that is not ground-truth confirmation). The abstract states the heuristics link "over $2.3 billion in Tornado Cash withdrawals" (USD is given in the abstract; the first draft incorrectly said the currency was not given).
- XSplicer (abstract): a survey of 131 bridges found "only 16.79% provide complete public tracking"; on seven protocols spanning EVM, Bitcoin and Solana it reports a 92.5% global recovery rate (up to 98.61% on single protocols); "soft-clue matching degrades as ambiguity increases". Case studies: 1,900+ historical pairs after Multichain stopped, and 754 illicit transfers worth 105.6 million USD in the Bybit laundering incident. These are the authors' own evaluation.
- SoK (abstract): matching methods split into deterministic identifier matching, field-constraint heuristics and model-assisted matching; "fewer than half" of existing datasets/artifacts remain obtainable.
- Umbra (abstract): the real recipient was found for 48.5% (Ethereum), 25.8% (Polygon), 65.7% (Arbitrum) and 52.6% (Optimism) of payments. Shows privacy tools leak through user behavior.

## How we could test it
Not a work item after overseer review. If a funding-trace pipeline encounters a mixer or unsupported bridge, it records the hop as unresolved and treats unresolved as a veto, not a pass. Do not build a deanonymizer. Memecoin-deployer exposure to mixers/bridges remains unmeasured.

## Risks
- Probabilistic matches turn into false certainty once drawn on a graph (FIFO and amount/time matches are hints).
- Attackers can split amounts and time to defeat amount/time heuristics (the fragmented rug-pull paper, https://arxiv.org/abs/2511.15463, created 2025-11-19, shows exits split across time and actors to evade detectors that assume simple workflows).
- Legal/privacy: mixer-related data handling and sanctions exposure were not researched here; legal review is required before storing or republishing any mixer-linked address set.


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0064.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0064.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-02-whale-lineage.md` | mentions 1 line(s): L23; e.g. “/ 2 / [mixer and bridge hops](../raw/research/2026-12-03-whale-mixer-bridge-hops.md) / Mixers and bridges are partial, not tot” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-whale-mixer-bridge-hops.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-02-whale-lineage-review.md` | mentions 1 line(s): L9; e.g. “- 2026-12-03-whale-mixer-bridge-hops.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-02-whale-lineage-review.md` | mentions 1 line(s): L18; e.g. “/ 2 / Mixer / bridge hops / REJECT / Forensic studies, no trading evidence; exposure for memecoin deployers un” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 2 line(s): L175, L181; e.g. “### Mixer / bridge hops” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1225; e.g. “/ Lineage / whale / Mixer / bridge hops / not enough data / — / raw/research/2026-12-03-whale-mixer-bridge-hop” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L614; e.g. “/ M-0064 / Mixer / bridge hops / descriptive only / descriptive-only entry: no locked rule set or code that op” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L132; e.g. “/ M-0064 / Mixer / bridge hops / descriptive only / descriptive-only entry: no locked rule set or code that op” |

Trail size: 8 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Overseer review / clearance ×2; Research note ×2; Results ×1; Study file ×1.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
