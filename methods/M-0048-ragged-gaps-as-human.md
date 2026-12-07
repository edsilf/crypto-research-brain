# M-0048 Ragged gaps as 'human'

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **tested**

## CFO's note

This is the counterpart to clockwork gaps: it treats irregular, ragged gaps between trades as a “human” flow flag. The idea is that messy timing might mark organic buying rather than bots. In the measured study, those timing features barely separated ordinary wallets from bots, and in one look the suspect flow was noisier, not clockwork. The ledger records this as not having worked. It has not shown a clean split so far.

| Field | Detail |
|---|---|
| Also known as | ragged gaps |
| What it is | Treat ragged (irregular) gaps as a 'human' flow flag. |
| Where the idea came from | Pulse inter-trade gap research. |
| Suggested by | Dec 3 pulse research |
| Pre-registered / locked | not in files as a later lock |
| Run dates | Dec 3, 2026 research |
| PREREG file(s) | raw/research/2026-12-03-pulse-inter-trade-gaps.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not in files
- **In plain words:** Measured timing features barely separate organic wallets from bots, and in one study the suspect flow was noisier, not clockwork. Ledger: doesn't.
- **Results files listed:** raw/research/2026-12-03-pulse-inter-trade-gaps.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-pulse-inter-trade-gaps.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
topic: Pulse theory 1 — gaps between buys (inter-trade times): ragged = human, clockwork = wash/bot, lengthening = fading
batch: 03 (order-flow "pulse" theories)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
status: revised-after-overseer-review
evidence_strength: weak (timing-specific) — wash trading itself is strongly documented; size/netting/structure tests have better evidence than gap regularity
---

# Idea: "The time between buys is a heartbeat"

## Plain-English summary
The theory says real crowds buy at irregular intervals, wash bots buy on a metronome, and a coin whose gaps keep getting longer is dying. Wash trading is real and widespread (strong evidence). But the published detection work I found mostly uses **trade size** (Benford first digits, rounded sizes, tail shape), **account structure** (cycles, same-wallet buy-and-sell) or **netting** (buys ≈ sells per wallet) — not gap regularity. One 2026 measured study of exchange anomalies found artificial activity looked *noisier*, not more regular. Clock-regular behaviour is also normal on big venues because legitimate algos fire on minute/quarter-hour marks. No study I found directly tests "lengthening gaps → fading momentum" as a trading signal.

## Evidence, classed
Class key: (a) measured result with sample/period · (b) claim/anecdote · (c) simulated/backtest/screenshot profit

### (a) Measured
1. **Cong, Li, Tang, Yang — "Crypto Wash Trading"** (arXiv 2021-08-24; journal: Management Science 69(11):6427–6454, Nov 2023, published online 2023-09-19, DOI 10.1287/mnsc.2021.02709). 29 exchanges; tests on first-significant-digit (Benford), size rounding, tail distribution — **trade size, not timing**. Sample (arXiv PDF body): TokenInsight trades from **00:00:00 July 9, 2019 to 23:59:59 November 3, 2019**, four major cryptocurrencies, **448,475,535 transactions**. Quoted: wash trading "averaged over 70% of the reported volume" on unregulated exchanges; regulated exchanges look normal. https://arxiv.org/abs/2108.10984 · https://doi.org/10.1287/mnsc.2021.02709
   - Note: tests are about trade *sizes*, not timing.
2. **Aloosh & Li — "Direct Evidence of Bitcoin Wash Trading"** (SSRN Dec 18 2022 version; Management Science 70(12), Dec 2024). Uses leaked internal records of a major BTC exchange as ground truth; finds Benford, trade-size clustering, lognormal and structural-break measures "useful", while power-law-tail measures "give opposite conclusions". Journal: Management Science 70(12):8875–8921, Dec 2024. Ground truth: leaked **Mt. Gox** internal records, **June 2011 to May 2013** (Overseer 3, from the DCU PDF; Overseer 2: 2011–2013). Old and single-exchange. Abstract-level method claims in this file except that sample identity. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3362153
3. **Victor & Weintraud — wash trading on DEXs (IDEX, EtherDelta)** (arXiv 2021-02-13; accepted at The Web Conference 2021, doi 10.1145/3442381.3449824; abstract-level figures in this file). Account/trading-structure detection; quoted: lower-bound wash volume "159 million U.S. Dollars", "more than 30% of all traded tokens" subject to wash trading, on EtherDelta "10% of the tokens have almost exclusively been wash traded". Self-trades and two-account structures predominate. https://arxiv.org/abs/2102.07001
4. **Falk, Tsoukalas, Zhang — "Can AI Detect Wash Trading? Evidence from NFTs"** (arXiv 2023-11-30, v3 2025-03-02). Abstract only in this file (body not re-read). On-chain NFT ground truth, three exchanges: ~38% (30–40%) of trades and ~60% (25–95%) of value likely manipulated; roundedness-based regressions (Cong-style) "most promising, though still error-prone". https://arxiv.org/abs/2311.18717
5. **Meme Coin Factories (pump.fun)** (arXiv 2026-09-09). 1% random sample = 152,171 coins, 49,970,921 transactions. WT1 rule = same address buys and sells same amount on same bonding curve in one transaction; found 2,221,734 wash transactions across 8.26% of coins, but only 66,636 SOL = 1.32% of volume — "manipulators appear to prioritize transaction count over volume". Looser rule WT2 (buy-then-sell within a window) flags 12.38% of coins at 1 s, 44.05% at 5 s and 88.5% at 1 day, which the authors read as false-positive growth. https://arxiv.org/abs/2609.10246
   - Takeaway: wash activity was detected by *netting/atomicity*, not by cadence; widening the time window destroys precision.
6. **Mongardini & Mei — meme-coin manipulation** (arXiv 2025-04-16, v2 2026-01-02). 34,988 tokens on ETH/BSC/Solana/Base; 707 high-return tokens (>100%), 82.8% with evidence of artificial growth (wash trading or "LPI"). Wash detection = zero-risk position (buy≈sell same day, 2% tolerance), circular volume (≥99% of daily volume from makers who both buy and sell), coordinated manipulators. No ground-truth labels. https://arxiv.org/abs/2507.01963
7. **Complexity-measure study of exchange anomalies** (Entropy 2026, 28(7), 804; peer-reviewed; arXiv 2026-07-15). BTC/ETH/XRP on Binance, Bitget, KuCoin, Kraken, 2025-04-01 to 2025-06-30. On Bitget after mid-May 2025 transaction counts jumped without matching volume; "numerous low-volume trades, weaker autocorrelations, reduced multifractal organisation, higher short-pattern irregularity". Authors say the features "do not provide direct proof of wash trading". **This is not a gap-regularity test** (Overseer 3): the measures are autocorrelation and multifractal structure of *return, volume and transaction-count* series on a centralized exchange, not inter-trade-gap regularity on memecoins. It argues against "clockwork = wash" only weakly. An earlier draft of this file over-read it as a direct gap result. https://arxiv.org/abs/2607.13916
8. **"The Quarter-Hour Effect"** (arXiv 2026-07-10). Six Binance perpetuals: periodic bursts at 1-min, 5-min and quarter-hour marks tied to algorithmic participation (trade-size roundness falls during bursts); opening returns predictable out of sample. Shows clock-aligned "machine" rhythm is ordinary on a major venue. https://arxiv.org/abs/2607.09426
9. **Leakage-aware Ethereum actor classification (organic vs Sybil vs MEV bots)** (arXiv 2026-07-29; accepted for presentation at the 23rd MDAI, per arXiv comment). 15,813 actors. **Median** timing entropy: organic 3.33, MEV 3.17, Sybil 3.17. The organic–bot median gap is 0.16; Cliff's δ≈−0.02 is for **MEV vs Sybil only**, not organic vs bots (Overseer 3). For the Transformer model, a full shuffle gave MCC 0.5485 (−0.0248 vs unshuffled), a grammar shuffle 0.5512 and a timing scramble 0.5657, i.e. destroying inter-arrival times hurt less than destroying execution ordering, and the model kept >95% of its predictive power even fully scrambled (authors). "Timing is a weak discriminator" is a fair summary of this Ethereum-actor set; it does not itself test Solana buy-gap regularity. https://arxiv.org/abs/2607.27350
10. **Inter-transaction time statistics in crypto** (Chaos 32, 083142; arXiv 2022-06-15). Tick data: inter-transaction times show long-range power-law autocorrelation and multifractality; "parallel data sets from different trading platforms can show disparate statistical properties" — venue baselines differ, so one universal "human gap" shape is unlikely. https://arxiv.org/abs/2206.07831
11. **Pump-and-dump detection** — La Morgia et al., "The Doge of Wall Street" (ACM TOIT 23(1) Article 11, Feb 2023; arXiv 2021-05-03; body confirmed by Overseer 3: ~900 events, 25 seconds, 94.5% F1). ~900 Telegram/Discord-coordinated events over 3+ years; ML detector flags a pump "in 25 seconds" with 94.5% F1. Different problem (coordinated group pumps on exchanges) but shows early-seconds signatures exist and are learnable with labels. https://arxiv.org/abs/2105.00733
12. **Outsourced wash trading** — Ng (arXiv 2024-11-08, v2 2026-10-07; abstract). Hired wash traders buy/sell nearly equal amounts, recycling inventory; strategy depends on the contract objective (volume vs selling issuer holdings). https://arxiv.org/abs/2411.08720
    - Dropped claim: an earlier draft added "wash trading intensifies when real volume is low" from a search snippet about other Mt. Gox work. That sentence is **not** in the cited Ng abstract (Overseer 2). Not cited here.
13. **Bots / MEV on-chain** — "Demystifying Solana Bots" (arXiv 2026-07-30; accepted at ASE 2026 per arXiv comment; abstract only in this file): 586 GitHub bot repos, 200 bot addresses, >44M transactions; bot-related DEX transactions "exceed 250 million dollars in daily trading volume in January 2026" (authors' statement). https://arxiv.org/abs/2607.28424 · MEV background: Flash Boys 2.0 (arXiv 2019-04-10) https://arxiv.org/abs/1904.05234 and sandwich remeasurement (arXiv 2024-05-28) https://arxiv.org/abs/2405.17944. Inference (not a measured claim): sandwich/arbitrage bots time trades off other users' flow and block ordering, so their gaps are set by victims and the chain, not by their own clock.

### (b) Claims / anecdotes
- X thread by 8no0x8 (2026-12-03): "Wash bots buy like a clock: same size, same gap, same 4–6 wallets on loop." No data or code; see demo review file.
- Solidus Labs "Rug Pull Report" (May 2025, vendor): of 7M+ pump.fun tokens with ≥5 trades, 97,000 remained above $1,000 liquidity, i.e. **98.6%** fell below that threshold. This measures **liquidity collapse**, not a proven rug or fraud rate, and does not establish creator intent. The same Solidus page also says "approximately 98.7%" in its introduction (vendor is not internally consistent); this file uses 98.6%, the figure that matches 97,000 of 7M+. Pump.fun disputed the "fraud" framing (CoinDesk 2025-05-08). https://www.soliduslabs.com/reports/solana-rug-pulls-pump-dumps-crypto-compliance · https://www.coindesk.com/business/2025/05/07/98-of-tokens-on-pump-fun-have-been-rug-pulls-or-an-act-of-fraud-new-report-says

### (c) Simulated / backtest / screenshot


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0048.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: research write-up only, no trade log.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested on a limited-period token-launch / on-chain cohort (not a continuous Coinbase or Kraken price series), so there is no 1-, 5- or 10-year book

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0048.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

Not measured: the ragged-gaps idea has a research write-up (`raw/research/2026-12-03-pulse-inter-trade-gaps.md`) and no per-trade export.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-bots-fake-the-heartbeat.md` | mentions 2 line(s): L8, L18; e.g. “evidence_strength: strong (that timing can be and is randomized by available tools) — so "ragged gaps = human"” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-batch-03-pulse-theories.md` | mentions 2 line(s): L13, L30; e.g. “/ 1 / Gaps between buys: ragged = human, clockwork = wash/bot, lengthening = fading / Wash trading is real and” |
| 2026-12-03 | Overseer review / clearance | `raw/research/2026-12-03-pulse-8no0x8-demo-review.md` | mentions 1 line(s): L65; e.g. “- Measured work does not support "bots can't fake human jitter": timing entropy barely separates MEV/Sybil bot” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-backtest-specs.md` | mentions 1 line(s): L133; e.g. “Credit: Crypto Overseer 2, review of batch 03, 2026-12-03, as copied into `2026-12-03-pulse-inter-trade-gaps.m” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-pulse-inter-trade-gaps.md` | listed in the catalog (prereg_path); listed in the catalog (results_path) |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md` | mentions 3 line(s): L15, L30, L109; e.g. “2. The **data-hygiene rules** from the sample run (group prints into taker events before counting anything) an” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-batch-03-pulse-theories-verdict.md` | mentions 1 line(s): L5; e.g. “inputs: 2026-12-03-batch-03-pulse-theories.md, 2026-12-03-pulse-inter-trade-gaps.md, 2026-12-03-pulse-hawkes-i” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 2 line(s): L24, L110; e.g. “The Backup Researcher's headline is right: pulse methods, at best, warn you to stay out; they are not an entry” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-batch-03-pulse-theories-review.md` | mentions 3 line(s): L7, L29, L73; e.g. “- 2026-12-03-pulse-inter-trade-gaps.md” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 3 line(s): L18, L175, L255; e.g. “- "Ragged gaps = human = safe" stays rejected (idea E; agrees with Batch 3 idea 1b).” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-batch-03-pulse-theories-review.md` | mentions 3 line(s): L4, L24, L93; e.g. “batch: 03 — order-flow "pulse" theories (Researcher files: batch-03 index, pulse-inter-trade-gaps, pulse-hawke” |
| 2026-12-04 | Amendment / addendum | `backtests/2026-12-04-pulse-set/AMENDMENT-1-2026-12-04-SOURCES-GUARD.md` | mentions 1 line(s): L9; e.g. “- Research basis named by the entry: raw/research/2026-12-03-pulse-inter-trade-gaps.md, -pulse-hawkes-intensit” |
| ~2026-12-04 23:15 | PREREG / plan | `backtests/2026-12-03-pulse-veto-baseline/test_plan.md` | mentions 1 line(s): L7; e.g. “2026-12-03-batch-03-pulse-theories.md, pulse-inter-trade-gaps.md, pulse-hawkes-intensity.md (Researcher, 2026-” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block3.md` | listed in the catalog (research_path); mentions 3 line(s): L59, L94, L231; e.g. “/ 27 / `raw/research/2026-12-03-pulse-inter-trade-gaps.md` (team backup copy of the Dec 3 research; primary pa” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 4 line(s): L104, L106, L113, L121; e.g. “- Source: raw/research/2026-12-03-pulse-inter-trade-gaps.md” |
| ~2026-12-06 18:39 | SOURCES.md line | `references/SOURCES.md` | mentions 1 line(s): L151; e.g. “- **Source:** no outside link. These came from the Owner asking Lead Brain for more ways to test pulse (Dec 4, 9:29 PM M” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 3 line(s): L1216, L1217, L1218; e.g. “/ Pulse / Gap regularity (clockwork flag) / not enough data / — / raw/research/2026-12-03-pulse-inter-trade-ga” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L94, L598; e.g. “/ M-0048 / Ragged gaps as 'human' / tested / Measured timing features barely separate organic wallets from bot” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L116; e.g. “/ M-0048 / Ragged gaps as 'human' / tested / tested on a limited-period token-launch / on-chain cohort (not a ” |

Trail size: 19 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Amendment / addendum ×1; Dashboard row ×1; FINDINGS.md section ×1; Idea / reference note ×1; Overseer review / clearance ×7; PREREG / plan ×1; Research note ×4; Results ×1; SOURCES.md line ×1; Study file ×1.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
