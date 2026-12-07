# M-0052 Wallet concentration

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **descriptive only**

## CFO's note

This idea uses how concentrated a token’s wallets are — whether a few holders own most of the supply — as a quality flag. The idea is that heavy concentration might mean higher risk, or that a broader holder base might be healthier. It hasn't been given a finished test with results in this catalog. There is not enough data yet to say how it would have done.

| Field | Detail |
|---|---|
| Also known as | pulse unique-wallets concentration |
| What it is | Use wallet-concentration features as a pulse / quality flag. |
| Where the idea came from | Pulse unique-wallet research. |
| Suggested by | Dec 3 pulse research |
| Pre-registered / locked | not in files |
| Run dates | research note only in the files reviewed |
| PREREG file(s) | raw/research/2026-12-03-pulse-unique-wallets.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data.
- **Results files listed:** raw/research/2026-12-03-pulse-unique-wallets.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-pulse-unique-wallets.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
topic: Pulse theory 3 — unique-wallet / unique-buyer counts as a signal on memecoins and new tokens (sybil inflation)
batch: 03 (order-flow "pulse" theories)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
status: revised-after-overseer-review
evidence_strength: weak as a bullish signal; strong that counts are cheap to fake; the skip-flag itself is moderate and unvalidated (Overseer 3)
---

# Idea: "A real crowd of buyers can't be faked" — more unique wallets = healthier token

## Plain-English summary
The claim is that rising unique-buyer counts mean organic demand, while few wallets mean a bot loop. Measured work on pump.fun and other memecoin venues points the other way: wallet and transaction counts are cheap to inflate, coordinated wallet groups are common, and manipulators appear to optimize for transaction *count* because fees are charged on volume. The best-controlled study found that following early coordinated-wallet signals lost money out of sample in every configuration tested, and that team/fast-wallet signals added nothing beyond simple early curve state. No study I found shows unique-buyer growth by itself predicts positive forward returns after costs. Wallet counts may still be used as a **negative risk screen** (bundling, shared funders, clusters) — never as a buy signal. Overseer 3 rates that skip-flag **moderate and unvalidated**: the studies show coordination is common, but I have not seen precision or recall of a wallet-count or cluster flag on a holdout. That is a fair downgrade of the *flag*, not of the finding that counts are fakeable.

## Evidence, classed
### (a) Measured
This batch cites **two** Gafarov papers (not three): 2610.39458 and 2610.41597, both single-author 2026 preprints; no journal_ref or acceptance note on the arXiv records checked (2026-12-03); peer-review status: preprint only, not verified as published. (A hand-off note had said three; the files listed two. Overseer 1/2 both count two in this batch.)

1. **Gafarov — "Early-Buyer Groups and Fast-Wallet Teams on a Bonding-Curve Launchpad"** (arXiv 2026-10-29). pump.fun. The **whole dataset is a single 88.3-hour window**: 2026-09-26T19:00:23 to 2026-09-30T11:16:00 UTC (paper table, body text). 200,443 launches, of which **only 154,045 have a complete creation record**; 15,854,121 curve trades; 51,025,958 SOL transfers; 23,710 wallet groups found via co-buying, shared funding, joint signing, transfers, consolidation. No ground-truth labels. Key results quoted: "A follower entering at the earliest group signal loses money out of sample in all 32 configurations and does no better than random entry"; late buyers' net cash flow negative; pools of tens to over a hundred fast wallets associated with a two- to four-fold higher chance of reaching 20 SOL, smaller at 60 SOL, **none for graduation**; signals "add no information beyond early curve state"; also documents "evaluation errors that turn the same data into apparent profit". Also: in the window, 53% of complete launches never held more than 1 SOL in the curve. Findings are not shown to hold outside this window. https://arxiv.org/abs/2610.39458
2. **Gafarov — "Serial Rug-Pull-Like Exits on Pump.fun"** (arXiv 2026-10-30). Team-level collapses; sign of group cash-flow results is fragile — changes with screen, group definition, window length and trading costs of about two per cent per side. That ~2% per side figure is a **pump.fun** convention from this paper; it does not transfer to Binance.US, Coinbase or Kraken, which need measured fees and slippage (Overseer 1). https://arxiv.org/abs/2610.41597
3. **Meme Coin Factories (CMU, pump.fun)** (arXiv 2026-09-09). 15M coins launched over two years; random samples. Five manipulation classes: wash trading, creator-address obfuscation, coordinated sell, copycat coins, social-media manipulation; actors bypass the UI and trade via custom contracts with automated, low-latency execution; "Market-Manipulation-as-a-service" tools exist. WT1 wash rule: 2,221,734 transactions across 8.26% of coins in the 1% sample but only 1.32% of volume ("prioritize transaction count over volume to reduce the transaction fees"); wash share of transactions rises with activity: 21.65% for coins with 1,000–10,000 txs (n=2,295) and 50.31% for >10,000 txs (n=27); wash count strongly correlated with higher graduation rates. Directly implies count-based popularity metrics are what gets inflated. https://arxiv.org/abs/2609.10246
4. **MELT — behavioral trace dataset** (arXiv 2026-02-13, v2 2026-05-21; abstract plus some body not fully re-read). 41k+ Solana memecoin launches, 200M+ transactions; bundle-trace data link accounts controlled by one entity; "on average, 36.5% of token supply is held by coordinated accounts". 122 behavioral features; ML models integrated into a simple selection strategy "reduces investment loss significantly" (no figures in abstract; treat strategy result as backtest). https://arxiv.org/abs/2602.13480
5. **Mongardini & Mei** (arXiv 2025-04-16, v2 2026-01-02). Wash-detection breakdown read from body passages (Firecrawl); 707 / 82.8% / $9.3M figures also appear in the paper introduction passages retrieved, not only the abstract. 34,988 meme coins; 707 high-return tokens, 82.8% with evidence of artificial growth; 17,000+ victim addresses, realized losses >$9.3M (3.27M pump-and-dump + 6.04M rug pulls). Wash rules: 2,687 unique makers flagged by zero-risk, 1,148 by circular-volume, 178 by coordinated-network rules. https://arxiv.org/abs/2507.01963
6. **Solana rug pulls** (arXiv 2026-03-25, v2 2026-05-31). 117 verified rug-pull benchmark tokens; applied to 100,063 tokens on Orca/Raydium/Meteora H1 2025 → 76,469 labelled rug pulls; manual audit of 382 samples estimates 0.26% labelling false-positive rate; "extremely short lifecycles… highly organized group behaviors". https://arxiv.org/abs/2603.24625
7. **Catching the Rug** (arXiv 2026-08-20, v2 2026-11-08). 6.4M Solana tokens over 7 months; vast majority show rug-pull characteristics within one hour; XGBoost using only the first 5 minutes of trading data reported "robust performance" (no metrics read; abstract only). **Early Rug Pull Detection on Solana** (arXiv 2026-11-09): 2,700 tokens; within the first 12.5 minutes rug and non-rug transfer graphs already differ in size, density, reciprocity and receiver-side centralization. https://arxiv.org/abs/2608.20271 · https://arxiv.org/abs/2611.13342
8. **Memecoin Phenomenon** (ISCC 2025; arXiv 2025-12-04). pump.fun Q4 2024: up to 71.1% of tokens minted on Solana, 40–67.4% of DEX transactions, fewer than 2% of tokens reached major DEXs; daily active users 60,000 → peaks of 260,000. https://arxiv.org/abs/2512.11850
9. **Airdrop sybils** (arXiv 2023-12-05, v4 2025-07-21): nine major Ethereum/L2 airdrops; up to 66% of tokens rapidly sold, often in first post-claim transaction; driven by "airdrop farmers"; activity spikes did not become sustained use. Context for how sybil wallets inflate "users". https://arxiv.org/abs/2312.02752 · Fighting Sybils (arXiv 2022-09-10): same-sybil accounts show similar DApp activity and "regular token transfer patterns" (method demonstrated on one airdrop). https://arxiv.org/abs/2209.04603
10. **Leakage-aware Sybil/MEV/organic classifier** (arXiv 2026-07-29): 15,813 Ethereum actors; structure entropy organic 3.50 vs MEV 3.12 vs Sybil 2.66 — organic wallets are more complex, but timing entropy gap is small (3.33/3.17/3.17); XGBoost MCC 0.7535 beats Transformers once label leakage is reduced. https://arxiv.org/abs/2607.27350

### (a, retracted numbers — do not use)
11. **Kamat — Coordinated Sniper Cohorts on Pump.fun** (arXiv 2026-07-02, v4 2026-10-05): header says "CORRECTION (Oct 2026): buyer records include sells and miss many buys; all numerical results below are withdrawn pending a corrected analysis." Original pipeline claimed 1,012 persistent wallet cohorts; do **not** cite its lift figures. https://arxiv.org/abs/2607.02795
12. **Kamat — Auditing graduation labels on pump.fun** (arXiv 2026-07-02, v4 2026-09-10): 749,816 mints (2026-05-12 to 2026-06-10); logistic model AUROC 0.8594 in development vs 0.4642 on the later 14-day hold-out (95% interval [0.4112, 0.5196]); collector TIMEOUT label doesn't equal platform non-graduation. Cautionary tale on overfitting and label error. https://arxiv.org/abs/2607.02823

### (b) Claims / tools
- Bubblemaps and similar tools (blog "How to Analyze Meme Coin Holders", https://blog.bubblemaps.io/how-to-analyze-meme-coin-holders-with-bubblemaps/) advise reading holder clusters and concentration; vendor guidance, no measured predictive result read.
- Solidus Labs (May 2025, vendor): of 7M+ pump.fun tokens with ≥5 trades, 97,000 remained above $1,000 liquidity, i.e. **98.6%** fell below that threshold. This measures **liquidity collapse**, not a proven rug or fraud rate. The same Solidus page also says "approximately 98.7%" in its introduction (vendor inconsistency); this file uses 98.6%. Pump.fun disputed the "fraud" framing. https://www.soliduslabs.com/reports/solana-rug-pulls-pump-dumps-crypto-compliance
- 8no0x8 thread: "Wallets exploded 1,140 → 3,912. Pulse went wild." (see demo review).

### Not found
- A controlled study showing unique-buyer count growth predicts forward returns after costs on memecoins: **not found**.


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0052.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0052.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-unique-wallets.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L140; e.g. “### Wallet concentration” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1221; e.g. “/ Pulse / Wallet concentration / not enough data / — / raw/research/2026-12-03-pulse-unique-wallets.md /” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L602; e.g. “/ M-0052 / Wallet concentration / descriptive only / descriptive-only entry: no locked rule set or code that o” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L120; e.g. “/ M-0052 / Wallet concentration / descriptive only / descriptive-only entry: no locked rule set or code that o” |

Trail size: 5 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Research note ×1; Results ×1; Study file ×1.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
