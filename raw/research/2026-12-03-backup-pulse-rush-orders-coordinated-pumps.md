---
date: 2026-12-03
topic: Pulse deep-dive A — "rush orders": the buy-burst signature of coordinated pumps (the Owner's "whales in a group all buy at once")
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: SHRINK — veto/stay-out only. Entry use REJECTED (negative finding accepted as evidence).
evidence_strength: strong as a labelled DETECTOR of announced pumps in its 2018–2021 Binance sample (veto/stay-out only); entry use = REJECT
---

# Change log (revision 2026-12-03)
- Framing: veto/stay-out only. "Buy at detection" entry test removed and replaced by a REJECT note (O1 A2, O2 A2, O3 A-entry).
- 94.5% F1 now attached to the **317-event Binance 5-fold CV** in the 2023 journal version, not to "~900 events" (~900 = events monitored over 3+ years) (O3 #1).
- 2020 vs 2023 feature importances separated (2023: StdRushOrders 0.251 etc.; price features no longer all ≤ 0.026) (O3 #2, O2 #5).
- VIP lead: 3 s is the 2020 text; the 2023 journal says 1–10 s (O2 #2, O3 #3).
- The "trade ahead of known pump schedules" test is removed entirely (O3 #7). The social-burst lead test is removed too.
- Validation limits added: random 5-fold CV, no out-of-time holdout, no event/coin grouping stated, CV class balance not stated, hour/minute features tied to announcement schedules (O1).
- Venue: The Owner buys on a spot venue (per owner). Coinbase/Kraken are only proxies. Binance.US thin-pair density issue added (O1).
- Cost rule and team risk limits added.
- Follow-up 2026-12-03 22:48 MST: fast setting attributed by version: 5-s / 50-min is the 2020 paper; the 2023 text uses 35 min.
- 2026-12-03 23:30 MST (cross-check raw/research/2026-12-04-crosscheck-backup-deep-dives.md, P1.5): La Morgia 2020's 50/50 train/test result added. Verified in arXiv 2005.06610 full text: the split is random ("We randomly split"), and the paper states 91.1% precision / 89.9% recall **on the train set**, saying test is "very similar" (Fig. 5). So "no out-of-time holdout" still holds, and "no holdout" is no longer said of 2020.

# Plain-English summary
The Owner's idea (Lead Brain chat, Nov 2026): groups of big holders coordinate in chat groups and all buy at the same time, which moves price. The best-measured "buy pulse" in the literature is exactly this. When a Telegram/Discord pump group announces a coin, a wave of **market buys** hits within seconds. Researchers call them **rush orders**: several prints at the same millisecond, grouped as one aggressive order. In labelled 2018–2021 Binance data, a spike in rush orders flagged the start of announced pumps at 25-second resolution with high cross-validated accuracy. The same papers show insiders and higher-tier members act first, the price peaks within minutes, and pumped coins end up lower a year later. **Allowed use: a stay-out / skip flag only.** No alert never means "clear to buy", and the flag never adds, sizes up, or replaces a stop.

# Exact mechanics (full text)
- **Rush order definition** (2020, arXiv 2005.06610, 2020-05-04): Binance's feed doesn't flag market orders, so "we can aggregate the trades filled at the same millisecond as a single one … we define them as rush orders." Known miss: orders filled entirely by the first ask. https://arxiv.org/abs/2005.06610
- **Features:** trades split into *s*-second chunks inside a moving *w*-hour window. Std/avg of rush-order counts, trade counts, volumes, prices. Best F1 at **25-s chunks / 7-h window**; fastest at 5-s chunks / 50-min window in the 2020 paper; the 2023 text uses a 35-min window for the fast setting.
- **Feature importances differ by version.**
  - 2020 table: StdRushOrders 0.401, StdTrades 0.202, AvgRushOrders 0.153, AvgVolumes 0.097, price features ≤ 0.026.
  - 2023 journal (per O3's reading): StdRushOrders 0.251, AvgRushOrders 0.123, AvgVolumes 0.081, StdTrades 0.073, AvgPriceMax 0.055.
  - Rush-order features lead in both. Price matters a bit more in 2023.
- **Performance:**
  - 2020: RF, 25-s chunks, 5 folds, **104 Binance events** (count per O1): precision 93.7%, recall 91.3%, F1 91.8%. The same paper also reports a **50/50 train/test split**: "We randomly split our dataset into the train (50%) and test (50%) sets". A threshold of 30.32 picked on train "provides a precision of 91.1% and a recall of 89.9% on the train set … the same threshold value provides a very similar score on the test set too". The test figures appear only in its Fig. 5, not as numbers in the text, and the split is random, not time-ordered. Kamps & Kleinberg 1-hour thresholds: F1 26.8–60.5%.
  - 2023 journal (ACM TOIT Feb 2023, arXiv 2105.00733): F1 **94.5%** (precision 98.2%, recall 91.2%) on **317 Binance events**, 5-fold CV. 5-s chunks: F1 82.4% (recall 72.9%), per O1. https://arxiv.org/abs/2105.00733
  - Separately, the authors monitored groups for 3+ years and logged ~900 events. That is the monitoring count, not the classifier sample.
- **Validation limits** (O1): random 5-fold CV with no stated grouping by event/coin/time and no out-of-time holdout (2020 adds a random 50/50 train/test split, not time-ordered). Class balance of the test folds is not stated in the text read. Data are Binance global 2018–early 2021, which doesn't serve US persons. Long-range false-alert test: ETH 24 alerts / 1,276 days, ALGO 19 / 591 days ("less than 1 per month per monitored crypto", per O1).
- **Inside one pump (Big Pump Signal, OAX on Binance):** near-zero buy and sell volume in the first seconds, then buy peaks of ~65 BTC at second 19 and ~26 BTC at second 21 (VIPs, then members). A ~10 BTC sell at the first peak. Later "a last single shot transaction for over 4 Bitcoins" at 0.00012 BTC, read by the authors as a sell limit ~41% above the start, "most likely" an insider, though they note an outside investor could have placed it.
- **Tier lead time:** VIP members got the signal "3 seconds before the unranked members" (2020 text). The 2023 journal says ranked affiliation gives the signal "between 1 and 10 seconds" earlier. In-channel bots bought faster than humans, so admins moved to obfuscated image signals.
- **Crowd pumps** (Reddit-driven DOGE/XRP, 2021): announced ahead of time, waves over hours or days. A retrained classifier reached F1 89.4% (5-fold CV on Telegram events) and was tested on only two crowd events.

# Evidence, classed
| Source (date) | What | Class |
|---|---|---|
| La Morgia et al., 2020-05-04 (104 Binance events) / TOIT 2023 (317 Binance events) | Rush-order bursts detect announced-pump starts at 25-s resolution: F1 91.8% / 94.5% | **measured** (labelled events, random 5-fold CV; 2020 also a random 50/50 split, 91.1% / 89.9% at the train-picked threshold; no live or out-of-time test) |
| Xu & Livshits, USENIX Security 2019 (arXiv 1811.10109, 2018-11-25) | 412 Telegram pumps (17 Jun 2018–26 Feb 2019). Target prediction; "60% (0.96/1.61)" on a 9-coin test sample with assumed profit; "only applies to small retail investment" | detection = measured; **60% = simulated/backtest**. Pre-signal entry use = REJECT (legal/ethical) https://arxiv.org/abs/1811.10109 |
| Hu et al. (arXiv 2204.12929, 2022-04-21; SIGMOD '23) | 709 Telegram pumps (Jan 2019–Jan 2022); code + dataset on GitHub | measured (abstract only) https://arxiv.org/abs/2204.12929 |
| Moura et al. (arXiv 2609.01176, 2026-09-01) | 14,499 channels, 20M+ messages, 47 P&D-consistent events. Median message latency −256 s (P&D) vs +868 s (organic), KS = 0.272, p = 0.0006. P&D text "linguistically indistinguishable" | measured. Background only; no test built on it https://arxiv.org/abs/2609.01176 |
| Clough & Edwards (arXiv 2309.06608, 2023-09-12) | 765 pumped coins: average ~30% relative drop one year after | measured https://arxiv.org/abs/2309.06608 |
| Fu et al., PERSEUS (arXiv 2503.01686, 2025-03-03) | 438 "masterminds" traced, deployed Feb 16–Oct 9, 2024 | measured (abstract only) https://arxiv.org/abs/2503.01686 |
| Anchuri, "Fuji" (arXiv 2610.35738, 2026-10-26) | Robinhood Chain: burst peak 2.5x; 1.40x trades vs 1.21x senders; ~24 s of follow-on entries; external trigger fits better than self-excitation | measured https://arxiv.org/abs/2610.35738 |

# Concrete test design (veto only, paper/read-only)
1. **Pre-register first** (see `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md`): chunk size, window, z-threshold, and block minutes, all frozen on a prior window.
2. **Venue-matched data:** Binance.US public trades for the pairs the Owner can buy (timestamps in ms, `isBuyerMaker`), plus Coinbase/Kraken as proxies. Note O1's snapshot: the last 1,000 trades span ~42 days for BONKUSD, ~153 days for WIFUSDT, ~13.7 days for TRUMPUSD, ~19.1 days for JUPUSD. 25-s chunks on those pairs are almost always empty, so the detector is degenerate there and a single order of the Owner's could register as a burst.
3. **Veto metric:** after an alert, block new entries in that token for N minutes. Report alerts per pair per month, and losers avoided vs good entries blocked. 70/30 day-blocked split, block permutation, 100+ decision points. Cost rule for any return comparison: max(taker both legs + measured spread + slippage, **0.70% round trip CEX** / **2% per side DEX**), also passing at 2x that cost (team cost rule 22:20 MST).
4. **Transfer check:** does a 2018–2021 Binance-global calibration fire at all at Binance.US liquidity?
5. **Live use needs** a continuous monitor that alerts the Owner before he places an order, with measured latency. None exists yet (the sample uses REST backfill). Until then it's a manual checklist item.

# Rejected uses (not to be built)
- **Entry on detection** ("buy the pulse"): REJECT. Detection completes after the start; higher tiers have a 1–10 s head start (3 s in 2020); insiders rest sells above. Pumped coins average ~30% lower a year later.
- **Trading ahead of known pump schedules** (Xu & Livshits-style target prediction, or social-burst lead): REJECT and not tested. It means profiting from a manipulation scheme.

# Risks
- Detection after the start. Late joiners are the exit liquidity (accepted as a negative finding).
- Timestamp batching and venue differences: Binance/Binance.US ms, Coinbase µs, Kraken float seconds with µs-level digits (per O1).
- Label bias (groups delete signals; unmonitored groups). Overfitting (25-s/7-h chosen on the same events).
- Thin Binance.US pairs make the statistic degenerate.

# Hype / pump flags
- Any "ride whale group pumps" screenshot P&L.
- Xu & Livshits' "60%" repeated without its 9-coin / assumed-profit context.
