---
date: 2026-12-03
topic: Pulse deep-dive D — forced-flow pulses: liquidation cascades and taker-flow bursts (the "Liq Mapper / Funding Watch" idea from the x_insider4 post the Owner shared)
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: D1 SHRINK — block-only reactive pause, backtest first. D2 (per-event early warning, variance-compression precursor, post-cascade bounce) and x_insider4 REJECTED.
evidence_strength: moderate as a reactive risk-pause monitor; weak as a per-event early warning (REJECT); hype for the source post's P&L (REJECT)
---

# Change log (revision 2026-12-03)
- Framing: block-only reactive pause on spot. Early-warning, variance-compression and post-cascade bounce tests removed. The bounce is an entry; per-event warning REJECTED per O1 D2, O2 D2, O3 D.
- Test venue: spot only (Binance.US, the venue where the Owner buys, with Coinbase/Kraken as proxies). Perp and Hyperliquid rules are outside limits (O1). Perp data may only be read as context.
- Pause must be benchmarked against a random pause at the same rate, net of the cost rule, on a holdout (O1 #3, O3).
- Noted: both Garcia Seuma papers are single-author preprints; peer review not verified (O3).

# Plain-English summary
The Owner shared x.com/x_insider4/status/2125646538311455146 (posted 2026-11-25 17:43 UTC = 10:43 AM MST). It claims "$120 → $2,945 in one day" from a 22-agent desk with a "Funding Watch" ("sees when longs get greedy"), a "Liq Mapper" ("finds where the liquidations sit"), and a "Whale Watch" ("copies the wallets that actually move size"). Lead Brain called the P&L hype at the time. The useful pulse idea underneath is **forced flow**: when leveraged positions get liquidated, a burst of market sells (or buys, for shorts) hits the book all at once. Measured studies of the record Oct 10, 2025 cascade show it was a front-loaded **burst**, not a slow chain reaction. Early-warning signals turned out to be inconsistent from one crash to the next. The single regularity across seven crashes, **taker order-flow variance compressing beforehand**, works at the population level, not as a per-event alarm.

New vs batch 03 and the timing batch: batch 03 covered buy pulses, not forced-sell pulses. Batch 01's funding-rate file covers funding windows, not cascade microstructure.

# Evidence, classed
| Source (date) | Finding | Class |
|---|---|---|
| x_insider4 post (2026-11-25), as summarized in Lead Brain's chat | "$120 → $2,945 in one day"; "22 agents feed one Claude"; Funding Watch / Liq Mapper / Whale Watch | **hype / screenshot claim**; no fills, wallet, or code (Lead Brain's verdict; post note text truncated in my X read) https://x.com/x_insider4/status/2125646538311455146 |
| Garcia Seuma, "Measuring the engine of a liquidation cascade" (arXiv 2608.03616, 2026-08-04; single-author preprint) | Oct 2025 cascade, Hyperliquid fill log: **87.8% of post-onset forced selling in the first 30 min (96.5% within 1 h)**; $733M book-hitting forced sales; in the worst minute (21:19 UTC) $641M force-sold, of which the venue backstop absorbed $576M off-book. Branching ratio ~0.1–0.2 (subcritical): "an exogenous front-loaded sweep" | measured (single author; html passages read) https://arxiv.org/abs/2608.03616 |
| Garcia Seuma, "Where does the criticality live?" (arXiv 2607.27070, 2026-07-29) | 7 BTC cascades 2022–2025 (Binance UM perps; minute prices, 5-min taker buy/sell ratio, OI). **No variable is event-invariant**. The Oct 2025 in-sample signature inverted on Aug 2024. Only survivor: compression of taker order-flow variance (300-onset placebo, Fisher p ~5e-6), "a population-level precursor, not a per-event alarm". Binance per-event liquidation snapshots are discontinued, so public data shows consequences, not liquidations | measured https://arxiv.org/abs/2607.27070 |
| Cointelegraph Research, USDE orderbook (date not captured) | Binance USDE pair: liquidity −74% between 21:40–21:55 UTC; trade intensity ~16x normal (from 108 trades/min to nearly 3,000/min), **92% sells**; spreads to 22% | measured by a media research desk with exclusive data https://cointelegraph.com/research/exclusively-obtained-orderbook-data-reveals-details-about-usde-crash |
| Lim, "Anatomy of a Crypto Cascade" (SSRN 6579278) | Minute-level Binance/Bybit: "futures led the crash" (snippet only) | measured (snippet only) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6579278 |
| Lead Brain's Nov 21 digest (Coinbase alert) | ~$2.4B leveraged bets force-closed, >90% longs, on the Nov 20–21 drop | news/alert summary |

# Concrete test design (block-only, paper/read-only)
1. **Forced-flow burst pause (D1).** On Binance.US spot, with Coinbase/Kraken spot as proxies, compute a 1-min taker-sell share and a trade-intensity z-score, with the threshold frozen on a prior window. Rule: "block new entries for N min when sell-burst z > X". Flag any held position to the Owner for manual review; it never replaces a stop and never triggers a buy. Measure drawdown avoided vs a **random pause at the same frequency** (block permutation, 70/30 day-blocked split, mid quotes, cost rule). Pre-registered in `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md`.

# Rejected uses (not to be built)
- Per-event early warning, including the variance-compression precursor as an alarm: REJECT. "No variable is event-invariant"; the regularity holds only at the population level.
- Post-cascade bounce entry: REJECT. It is an entry, and with ~7 events it can't be tested.
- x_insider4 "Liq Mapper / Funding Watch / Whale Watch": REJECT as evidence.
- Any leveraged or perp use: outside limits.

# Risks
- **Tiny sample of big events.** Results flip between events (documented inversion).
- **Liquidation data gaps.** Binance snapshots discontinued; "liquidation heatmaps" from vendors are estimated, not observed (vendor methods not verified).
- **Backstops change dynamics.** Hyperliquid's vault absorbed most forced flow at the peak, so "where liquidations sit" doesn't equal where the book gets hit.
- **Leverage use** is outside the brain's risk limits. This is a defensive monitor only.

# Hype flags
- x_insider4: overnight 24x account growth with no fills. A "Liq Mapper" sounds precise, but per-event liquidation data is largely not public on Binance.
