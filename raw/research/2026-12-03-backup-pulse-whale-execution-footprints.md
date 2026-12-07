---
date: 2026-12-03
topic: Pulse deep-dive C — how whales actually buy: metaorders, TWAP slices, and wallet-identified flow (pulse × whale lineage)
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: SHRINK — context for reading whale flow + research-only drip feature. Any entry (TWAP-follow, wallet copy, drip-as-buy) REJECTED.
evidence_strength: moderate (impact of split orders is strongly measured; public TWAP feeds are real but "intent, not outcome"; wallet-identity alpha is measured but tiny and pre-cost)
---

# Change log (revision 2026-12-03)
- Framing: context and research-only feature. TWAP-follow/fade and wallet-score tests removed as trading tests. O1 (the strictest) puts Hyperliquid TWAP/perp rules outside limits; O2 C2 and O3 C reject copy-TWAP/wallet entries.
- Sample drip corrected: the ~$20 (0.00038784) and ~$30 (0.00058176) "streams" are mostly **aggregated $10 fills**. Re-checked on the saved file: 531 of 533 $20 buy events have 2 prints; 98 of 101 $30 events have 3 prints. The clean drip is the 918 single-print 0.00019392 BTC buys (O3 #4). The "17.6% of buy events" figure is withdrawn; 918 / 8,221 = 11.2%.
- Venue: The Owner buys on a spot venue (per owner) (spot). Hyperliquid and wallet identity are not his venue and not in the Binance.US feed (O1). "Where the Owner can actually trade" wording removed.
- Cost rule added.
- Follow-up 2026-12-03 22:48 MST: '596 of 918' corrected to '596 of 917' (918 buys give 917 gaps).

# Plain-English summary
The Owner asked what whales "commonly do" when they buy and how that shows up as a pulse. Big buyers rarely hit the market once. They **split a parent order into many child orders** (a "metaorder"), often on a timer: TWAP (time-weighted average price), VWAP, or icebergs. That produces a steady drip of similar-sized buys, which is a real "pulse". On most exchanges you can't see who is behind it. On **Hyperliquid** you can: TWAP orders are public from the start, with wallet, side, total size, and duration. And a 2026 study shows that knowing **which wallets** are trading adds a little short-horizon predictive power. The catch: TWAPs get cancelled, whales hedge elsewhere, the measured edge is a few basis points before costs, and a metronomic drip is exactly what a legitimate whale algo looks like. So "clockwork = wash bot" (the 8no0x8 rule) would misread a real whale as fake.

New vs batch 03: metaorder/impact evidence on Bitcoin, Hyperliquid's public TWAP mechanics and trackers, and wallet-identity flow (ICAIF '26). It also connects to my sample's same-size BTC buy streams.

# Evidence, classed
| Source (date) | Finding | Class |
|---|---|---|
| Donier & Bonart, "A Million Metaorder Analysis of Market Impact on the Bitcoin" (arXiv 1412.4503, 2014-12-15) | Reconstructed **>1 million metaorders** (Mt.Gox-era BTC/USD data). Impact follows the **square-root law** over four decades of size, during the whole execution path, not only at the end. "Uninformed" flow's impact decays almost completely | measured (old, single venue) https://arxiv.org/abs/1412.4503 |
| Hyperliquid docs, Order types (read 2026-12-03) | TWAP: suborders at a fixed interval, **minimum 30 s**, max slippage 3%. Optional **"Randomize": size ±20%**. Runs 5 min to 7 days, $100 minimum. Example: "$10,000 over 1 hour → ~121 suborders of ~$83, every 30 seconds". Catch-up slices are capped at 3x normal size | documentation https://hyperliquid.gitbook.io/hyperliquid-docs/trading/order-types |
| Hyperliquid info API | `userTwapSliceFills` (up to 2,000 recent slice fills per wallet), `twapHistory`. Free, per wallet | documentation https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api/info-endpoint |
| 0xArchive guide (run 2026-11-08 16:12–16:17 UTC) | 8 days of HYPE = 4,584 events covering 2,330 TWAPs. Running at that moment: 30 TWAPs, $2.04M planned buys vs $3.20M planned sells; **one wallet = 85% of the sell side** (four identical sells, $2.72M). Hyperliquid has no free market-wide TWAP call (422), so you need a paid indexer or Hypurrscan to find wallets | vendor how-to with its own measured outputs https://0xarchive.io/resources/market-data-guides/hyperliquid-twap-tracker |
| PerpEquities TWAP tracker (page updated 2026-12-04 03:07 UTC = Dec 3 8:07 PM MST) | 28 running TWAPs ≥ $250k; $10.99M being bought vs $11.78M sold; last 7 days 2,059 TWAPs / $2.74B. Page states: "A TWAP shows intent, not outcome: many are stopped early, a large buyer may be hedged elsewhere" | live tracker snapshot https://perpequities.com/trade-ideas/twaps |
| Hypurrscan API | `GET /twap/{tokenOrAddress}` lists current TWAPs | documentation https://dev.hypurrscan.io/docs |
| Ding & Zhai, "Beyond Anonymous Order Flow" (arXiv 2611.05218, 2026-11-03; ICAIF '26) | Hyperliquid L4 data, Jul 1–27 2026: 17.1B messages, 14.3M aggressive orders, **147,113 wallets**, $84.3B taker notional. Wallet 10-s markout rankings persist across windows (Spearman 0.52). Top-ventile adjusted markout **3.11 bps**. Adding wallet features raises 1-s out-of-sample R² **10.88% → 12.31%** (ridge, t = 9.2), still positive with 200–300 ms delays. Authors: does "not … demonstrate executable profit"; spec chosen retrospectively | **measured**, pre-cost, full text partly read https://arxiv.org/abs/2611.05218 |
| **My run** (2026-12-03, `backup-pulse-sample/`) | Coinbase BTC-USD: 918 single-print buys of exactly 0.00019392 BTC (~$10) in 27.7 min = 11.2% of 8,221 buy events, gap CV 2.28 (ragged; 596 of 917 gaps round to 0 s, so much of the CV is sub-second clumping). The ~$20/~$30 sizes are mostly 2- and 3-print aggregates of the same $10 fill, not separate streams. A same-size drip that is **not** clockwork | measured, tiny, one session; source unknown (no account IDs); no trading use |

# What "whales commonly do" (synthesis, labelled)
- **Split and drip** (measured: Donier & Bonart; documented: Hyperliquid TWAP). Expect a run of similar sizes, often on an interval, sometimes randomized ±20% (a documented Hyperliquid option).
- **Concentrate**: one wallet can be most of one side (0xArchive's 85% example, a single snapshot).
- **Toxic vs benign**: some wallets' flow consistently leads price over 10 s (Ding & Zhai), but the gain is basis points and doesn't show profit after costs.

# Concrete test design (research-only, read-only, no entry)
1. **Same-size drip feature vs gap-CV** on Binance.US (venue), with Coinbase/Kraken as proxies, over 20+ sessions. Group prints into taker events first, so aggregated fills are not counted as new sizes. Count drips per session, their gap CV, and how often a "MACHINE"/clockwork rule would flag them. Pre-registered in `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md`. This is a descriptive feature only, never a buy trigger.
2. **Veto qualifier check:** count how many legitimate-looking drips (and documented Hyperliquid TWAP slices, read-only from public docs and examples) a "clockwork = kill" rule would block. This tightens the batch-03 clockwork veto; it never relaxes it.

# Rejected uses (not to be built)
- Follow or fade public TWAPs, copy wallet-identified flow, or buy into a drip: REJECT. The evidence is pre-cost: Ding & Zhai top ventile 3.11 bps vs the 0.70% CEX round-trip floor. The authors say it does not show executable profit. A TWAP is intent, not outcome, and can be bait. Hyperliquid perps/TWAPs are outside the Owner's venue and limits.

# Risks
- **Intent ≠ execution.** TWAPs get cancelled or terminated, and whales hedge on other venues.
- **Bait.** A public TWAP can be placed to lure followers, then cancelled. Not measured; plausible, by analogy to labelled-wallet bait in batch 02.
- **Data cost/limits.** The market-wide TWAP list needs a third-party indexer (pricing not verified). The free API is per wallet.
- **Tiny pre-cost edges** (3.11 bps top ventile vs 70 bps CEX floor). Latency 200–300 ms already erodes it.
- **Overfitting**: Ding & Zhai flag their own retrospective spec selection.

# Hype flags
- "Copy the whale's TWAP and print" posts. No measured study found showing positive net returns from following public TWAPs.
