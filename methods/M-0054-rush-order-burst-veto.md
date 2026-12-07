# M-0054 Rush-order burst veto

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Pulse / volume buying** · Status: **descriptive only**

## CFO's note

This would skip new entries when a rush of orders arrives in a burst. The idea is that a sudden rush may be a poor moment to join, so the flag is used as a veto rather than a trigger. It hasn't been given a finished test with results in this catalog. There is not enough data yet to say whether the veto would have helped.

| Field | Detail |
|---|---|
| Also known as | rush-order burst |
| What it is | Veto entries when a rush-order burst is detected. |
| Where the idea came from | Overseer pulse deep-verdict notes. |
| Suggested by | Dec 3 overseer review |
| Pre-registered / locked | not in files |
| Run dates | not a finished backtest in the files |
| PREREG file(s) | raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md |

## Results at a glance

- **Status:** descriptive only (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** not enough data
- **In plain words:** Ledger: not enough data.
- **Results files listed:** raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md
- **Charts:** not in files

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md (research note; first 40 lines)</summary>

---
date: 2026-12-03
reviewer: Crypto Overseer 1 (independent risk review; other overseers' verdicts not read)
subject: Backup Researcher "pulse deep" batch (index + 8 files + backup-pulse-sample/)
inputs: 2026-12-03-backup-batch-pulse-deep.md; 2026-12-03-backup-pulse-{rush-orders-coordinated-pumps, signed-flow-imbalance, whale-execution-footprints, liquidation-bursts, bots-fake-the-heartbeat, 8no0x8-account-pattern, tool-stack-devices, sample-run}.md; backup-pulse-sample/ (code, 5 CSVs, results)
audit scratch: <workspace>/overseer1-backup-audit/ (copy of the sample used for the rerun; research files not modified)
authority: may block or shrink, never loosen
---

# Overall verdict: SHRINK (stay-out / veto use only)

The Backup Researcher's headline holds up on checking: a rush-order burst is a measured detector of Telegram-announced pumps, and nothing in the batch supports using a buy pulse to trigger an entry. Allowed use after review:

1. A **block-only stay-out flag** from rush-order bursts (and, once backtested, forced-sell bursts / flow-toxicity as a "pause new buys" flag). It blocks new entries for a set period. Silence from the flag never permits a trade, and the flag never raises size, relaxes a stop, or adds a position.
2. The **data-hygiene rules** from the sample run (group prints into taker events before counting anything) and the finding that "ragged gaps = human" earns no credit.

Everything used as an entry, direction, sizing or exit-replacement input is REJECTED. Nothing here moves to the 30-day paper stage as a signal. The rush-order flag is not yet usable as an automated rule: its threshold, block duration, false-positive rate and data feed for Binance.US-listed pairs are unknown (see "Veto / timing / data" below), so for now it is a manual checklist item and a candidate for read-only backtesting.

# Per-item table

| # | Item | Evidence class | Verdict | Reasons |
|---|---|---|---|---|
| A1 | Rush-order burst detector (La Morgia et al.) as a stay-out alarm | Measured on labelled events, 5-fold CV; no live test; Binance global, 2018–2021 | **SHRINK**: veto-only | F1 91.8% (2020 version, 104 Binance events) and 94.5% (2023 version, 317 Binance events) at 25-s chunks; verified in the papers. Labels = Telegram announcement timestamps; random 5-fold CV, no out-of-time holdout stated; class balance of the CV test set not stated in the text I read. Long-range false-alert test: ETH 24 events/1,276 days, ALGO 19/591 days (treated as false positives by the authors; "less than 1 per month per monitored crypto"). Threshold, block duration and false-positive rate on Binance.US pairs unknown. Allowed use: manual/alert-only skip of a token for N minutes after a burst; automation only after a pre-registered read-only backtest. |
| A2 | Rush-order/pump signal as an entry ("buy at detection", ride the pump); Xu & Livshits target-coin strategy; Moura social-burst lead | Detection measured; strategy = simulated / not tested | **REJECT** | Detection fires after the start: in the OAX case the buy peaks are at seconds 19 and 21 and VIP members get the signal about 3 s earlier; insiders hold sell limits (one 4+ BTC sell at +41%). Pumped coins average a 30% relative drop a year later (Clough & Edwards, 765 coins). Xu & Livshits "60%" = 9 test coins, assumed profit, authors say it applies only to small retail amounts. Moura = 47 events, needs channel data. Trading ahead of a pump scheme is also a legal/ethical problem the Researcher flags. |
| B1 | TFI / OFI / CVD / Coinbase "buyer ratio" as direction or entry signal | Explains same interval (strong); predicts next interval (weak to none, below cost) | **REJECT** | Own run: same-minute corr +0.22 to +0.32, no positive next-minute corr; independent pre-registered holdout (Rubin-S, Binance perp): ~1% predictive, top-quintile edge 0.085 bps vs 4 bps maker fee (2.1%). Coinbase buyer ratio counts users, not dollars. Look-ahead rule is correct (lag the flow). |
| B2 | VPIN / TFI as a volatility-regime "pause" feature | Measured, modest (Easley et al.: AUC about 0.54–0.61 on sign changes in next-day distribution measures, 5 majors, 1-min candles, no costs) | **SHRINK**: research-only, pause-only | A pause is a block, so it is risk-compatible, but benefit is unknown: no test of drawdown reduction vs a random pause. Not live until that backtest shows it. |
| C | Whale execution footprints: TWAP-follow, wallet-identity features, same-size drip as entry | Moderate on mechanics; edge is tiny and pre-cost | **REJECT** for any entry; research-only | Hyperliquid TWAP is "intent, not outcome" (stopped early, hedged elsewhere, possible bait). Ding & Zhai: 1-s out-of-sample R² 10.88% → 12.31%, top-ventile markout 3.11 bps, authors do not claim executable profit and state the specification was chosen retrospectively. Hyperliquid perps and wallet-attributed fills are not Binance.US spot; following them would mean derivatives outside the 1x spot limits. Useful side-finding: legitimate whale TWAP drips look metronomic, so a "clockwork = kill" veto will sometimes block benign flow (costs an opportunity, not safety). |
| D1 | Forced-flow burst monitor ("pause new longs after a sell burst / liquidation-style burst") | Moderate as risk monitor; reactive | **SHRINK**: block-only, backtest first | Reactive pause only. The Oct 2025 cascade was front-loaded (87.8% of post-onset forced selling in 30 minutes, 96.5% in 1 hour; verified in the paper). Per-event liquidation data is not public on Binance; derivative-driven events vs the Owner's spot buys not mapped. Benefit unmeasured. |
| D2 | Cascade early-warning (per-event), variance-compression precursor, post-cascade bounce, x_insider4 "Liq Mapper/Funding Watch" | Weak / case study / hype | **REJECT** | "No variable is event-invariant" across seven BTC cascades; the one surviving regularity is population-level, not a per-event alarm; bounce test has few events; source post is a screenshot P&L claim with no fills. |
| E | "Bots can fake the heartbeat" (volume-bot tools, ±20% TWAP randomization, own same-size stream with ragged gaps) | README/doc claims verified; not run | **ACCEPT** (as a risk-raising finding) | It can only block: "ragged = human" or "ALIVE" never counts in favor of a buy. Consistent with batch-3 item 1a. |
| F | 8no0x8 account pattern; the Pulse Desk claims | Hype; credibility check | **ACCEPT** the finding; **REJECT** the claims | 17 of 25 posts at exactly 19:30:00 UTC reproduced (see below). Content feed with unverifiable P&L; consistent with batch-3 item 4 (REJECT). |
| G | "The devices it uses": feed/tool inventory | Inventory | **SHRINK** | Inventory is usable for read-only research. PumpPortal metered trade stream needs a funded wallet and API key: not permitted without the Owner's approval. Coinbase/Kraken feeds are named as "where the Owner trades"; the instruction for this review is that the Owner buys on a spot venue (per owner), which the inventory does not cover. |
| H1 | Batching finding (57% shared timestamp, ~2.3x) | Measured, tiny, reproduced | **ACCEPT** as a data-prep rule | Count taker events, not prints, before computing any pulse metric. Figure is venue- and sample-specific. |
| H2 | Burst → next-60-s returns, TFI next-minute, rhythm labels | Measured, in-sample, no costs | **REJECT** as evidence of edge | Mixed sign, overlapping horizons, last-trade prices (bid-ask bounce), no fees, full-sample burst threshold. Researcher says so as well. |

# Source checks

**Existence/title/author/date (arXiv API): all arXiv IDs cited in the eight files that I checked resolve and match** (2005.06610, 2105.00733, 1811.10109, 2204.12929, 2609.01176, 2309.06608, 2503.01686, 2610.35738, 1011.6402, 2602.00776, 2608.03616, 2607.27070, 2611.05218, 1412.4503, 2609.18975, 2609.34510; earlier-batch IDs re-confirmed in my batch-3 review).

**La Morgia et al. — verified.**


</details>

## Fees: before and after, five cheapest venues

**NOT YET SUPPLIED.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0054.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): descriptive-only entry: no locked rule set or code that opens positions

## Rising, Sideways and Falling markets

**NOT YET SUPPLIED.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as "per-trade data not kept, so no split", has been supplied for this method. No figure is shown and none is estimated here. When the Backtester supplies it, save it as `ops/method_blocks/M-0054.regimes.md` and rebuild.

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-pulse-rush-orders-coordinated-pumps.md` | mentions 1 line(s): L45; e.g. “/ La Morgia et al., 2020-05-04 (104 Binance events) / TOIT 2023 (317 Binance events) / Rush-order bursts detec” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-verdict.md` | listed in the catalog (prereg_path); listed in the catalog (results_path); mentions 3 line(s): L12, L14, L23; e.g. “The Backup Researcher's headline holds up on checking: a rush-order burst is a measured detector of Telegram-a” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 3 line(s): L24, L30, L150; e.g. “The Backup Researcher's headline is right: pulse methods, at best, warn you to stay out; they are not an entry” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-pulse-deep-review.md` | mentions 1 line(s): L30; e.g. “/ A / Rush-order bursts as coordinated-pump detector / SHRINK / Strong as a labelled detector of Telegram/Disc” |
| ~2026-12-06 18:32 | Dashboard row | `dashboard/what-works.md` | mentions 1 line(s): L157; e.g. “### Rush-order burst veto” |
| ~2026-12-06 18:42 | FINDINGS.md section | `FINDINGS.md` | mentions 1 line(s): L1223; e.g. “/ Pulse / Rush-order burst veto / not enough data / — / raw/reviews/overseer-1/2026-12-03-backup-pulse-deep-ve” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 1 line(s): L604; e.g. “/ M-0054 / Rush-order burst veto / descriptive only / descriptive-only entry: no locked rule set or code that ” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L122; e.g. “/ M-0054 / Rush-order burst veto / descriptive only / descriptive-only entry: no locked rule set or code that ” |

Trail size: 8 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Dashboard row ×1; FINDINGS.md section ×1; Overseer review / clearance ×3; Research note ×1; Results ×1; Study file ×1.

## Gaps

- No PREREG or plan file found (not in files).

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
