---
date: 2026-12-03
topic: Pulse deep-dive B — signed buy pressure (trade-flow imbalance, OFI, CVD, VPIN, Coinbase "buyer ratio")
author: Backup Crypto Researcher
status: backup draft — revision 2026-12-03 (after Overseers 1/2/3 SHRINK)
revision: 2026-12-03
overseer_verdict: SHRINK — research-only volatility/regime PAUSE test. Direction/entry use REJECTED. Same-interval explanation accepted as background.
evidence_strength: strong that buy pressure EXPLAINS same-interval moves (background); weak/negative for PREDICTING direction after costs (REJECT); VPIN-as-pause = research-only, benefit unmeasured
---

# Change log (revision 2026-12-03)
- Framing: pause-only. "CVD divergence fade" test removed (it would be an entry) (O1 B1, O2 B2, O3 B).
- Rubin-S: "~1% predictive" labelled as the **development** figure; **holdout ridge R² −0.28% at 1 s** (−1.95% at 100 ms) added. Also added: one holdout day failed, and 7 tests had no multiple-comparison correction (O1, O3 #7).
- Easley et al. AUC: see the 22:48 MST follow-up line below (the 0.54–0.61 band was withdrawn).
- Silantyev R²: kept **unverified**. The journal PDF was not re-read; Overseers report the 75.2% 1-h TFI figure in the author's 2018 Medium essay. The OFI "55%" is still unverified (O1, O3 #5).
- Sample next-minute correlations: BONK and WIF now reported on truly **adjacent minutes** (BONK −0.184, n = 1,307; WIF −0.027, n = 1,600). The v1 lag paired non-adjacent minutes (O1 code audit #1).
- Toxicflow: "300-s interval includes zero in 5 of 6 sessions" added (O1).
- Venue: The Owner buys on a spot venue (per owner). Cost rule added.
- Follow-up 2026-12-03 22:48 MST: (a) Easley et al. figures replaced with the paper's table: aggregated AUC 0.538 (50 bars) / 0.530 (100 bars), ~0.52–0.58 excluding skewness, skewness ~0.50. The earlier 0.54–0.61 band belongs to ELOZ 2020 (futures), not this paper. (b) Rubin-S −0.28% / −1.95% relabelled as the unweighted per-day mean holdout R², not the pre-registered pooled R². (c) Silantyev sample details (Oct 1–23 2017, 38.9M trades) marked unverified.
- 2026-12-03 23:30 MST (cross-check raw/research/2026-12-04-crosscheck-backup-deep-dives.md, P3.2): Easley wording corrected. The 0.54–0.61 AUC band **does appear in this paper's own text** ("AUC ranging from .54 - .61", plus "AUC > .55" averaged), while its Table 2 shows 0.538 / 0.530 and a footnote says 0.53–0.54. The 22:48 line's "belongs to ELOZ 2020, not this paper" is withdrawn (I did not recheck whether ELOZ 2020 also reports such a band). Verified in the April 2024 SSRN 4814346 working paper (stoye.economics.cornell.edu/docs/Easley_ssrn-4814346.pdf, read 2026-12-03 23:27 MST). Conclusion unchanged: context only, volatility-regime not direction.

# Plain-English summary
The most practical "pulse" is aggressive buys minus aggressive sells (trade-flow imbalance, TFI; called CVD on trading screens), or the order-book version, OFI. Studies and my sample agree that buy pressure lines up with price moves **in the same interval**. Forward prediction is tiny. In the one pre-registered holdout found, forward R² was **negative**. No edge here comes anywhere near the team cost floor. **Allowed use: research test of VPIN/lagged TFI as a pause on other strategies. Never a buy or sell trigger.**

# Evidence, classed
| Source (date) | Finding | Class |
|---|---|---|
| Cont, Kukanov & Stoikov (arXiv 1011.6402, 2010-11-29; JFEC 2014) | Short-interval price changes mainly driven by OFI; slope ∝ 1/depth (50 NYSE stocks) | measured (equities) https://arxiv.org/abs/1011.6402 |
| Silantyev, Digital Finance 1:191–218 (2019-03-29) | BitMEX XBTUSD (sample details "1–23 Oct 2017, 38.9M trades" **unverified**): TFI explains **contemporaneous** mid changes better than OFI. **R² values unverified in the journal text**. Overseers report 1-h TFI R² 75.2% in the author's 2018 Medium essay; the OFI ~55% reading is unverified | measured, contemporaneous only https://doi.org/10.1007/s42521-019-00007-w |
| Easley, O'Hara, Yang & Zhang, J. Financial Markets (2026-04-01; SSRN 4814346) | Binance 1-min data, Jan 2021–Jul 2023, 5 coins: Roll and VPIN predict next-day **changes** in volatility, kurtosis, serial correlation. Paper's table: aggregated AUC **0.538 (50 bars) / 0.530 (100 bars)**; about **0.52–0.58 excluding skewness**; skewness **~0.50** (no direction). The paper's own text states both: "Averaging across all currencies and variables, we find an AUC > .55" and "AUC ranging from .54 - .61 with the exception of skewness where we find no predictability (AUC=.50)". A footnote adds "they range from 0.53 to 0.54", while Table 2 "Aggregated accuracy and AUC" gives 0.538134 / 0.530428. Text and table disagree; no standard errors. No costs | measured https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4814346 |
| Bieganowski & Ślepaczuk (arXiv 2602.00776, 2026-01-31) | 1-s Binance futures features stable across 5 assets; taker vs maker backtests diverge in a flash crash | measured + backtest (abstract only) https://arxiv.org/abs/2602.00776 |
| Rubin-S/order-flow-imbalance (GitHub; pre-registered 2026-10-18; 1 star) | OFI explains ~60% of a 1-s mid move after the fact. Forward ~1% in **development**. **Holdout ridge R² −0.28% at 1 s, −1.95% at 100 ms (unweighted per-day mean holdout R², not the pre-registered pooled R²)**. Holdout top-quintile gross edge 0.085 bps/trade = 2.1% of a 4 bps maker fee ("isn't tradable at VIP 0"). One holdout day failed; 7 tests, no multiple-comparison correction | measured, hobbyist, narrow https://github.com/Rubin-S/order-flow-imbalance |
| FaiyazEnayet/toxicflow (GitHub) | 1-SD OFI shock: +0.10 / +0.22 / +0.14 bps (bar / 60 s / 300 s, main session); 300-s interval includes zero in 5 of 6 sessions; predictor near baseline | measured, hobbyist https://github.com/FaiyazEnayet/toxicflow |
| tommasozeri/btc-basis-signal-vs-fees (GitHub) | Hawkes basis forecast significant OOS; "nothing covers the fees" (2.2–30 bp round trip) | measured/backtest, hobbyist |
| **My run** (`backup-pulse-sample/`; method demo only, no trading use) | Same-minute corr(TFI, return): BTC +0.284, ETH +0.281, Kraken BTC +0.322, WIF +0.283, BONK +0.222. **Adjacent** next-minute: BTC −0.165 (n = 26), ETH +0.046 (110), Kraken −0.210 (59), WIF −0.027 (1,600), BONK −0.184 (1,307). Last-trade prices; BONK's negative sign is consistent with bid-ask bounce (not proven) | measured, tiny, in-sample |

## Coinbase "buyers outnumbered sellers 3.7 to 1" (the Owner's Nov 21 Coinbase alert)
Coinbase defines its trading-activity number as the share of **Coinbase users** who increased their net position in the past 24 h. It counts **people, not dollars** (coinbase.com/price/bitcoin, read via search 2026-12-03). The Block (2019-07-17) reported a Coinbase vendor backtest claim (top-holder signal ~30% over DCA in 2017; 2% worse on ZRX). → Sentiment colour only (O2 B4: SHRINK).

# Concrete test design (pause-only, research)
1. Pre-register in `backup-pulse-scaled/PREREG-2026-12-03-backup-pulse-scaled.md` before any code.
2. **VPIN / lagged TFI pause:** when a pre-set z-score on the prior window is exceeded, pause a reference strategy's new entries for N minutes. Compare drawdown and net return against a **random pause at the same rate**, with block permutation. Use mid quotes, a 70/30 day-blocked split, and the cost rule (max(taker both legs + measured spread + slippage, 0.70% RT CEX / 2% per side DEX), also passing at 2x).
3. **Explain-vs-predict log** (descriptive only): contemporaneous vs lagged R² on Binance.US/Coinbase/Kraken over 20+ sessions. Lag every flow feature.

# Rejected uses (not to be built)
- TFI/OFI/CVD as a directional entry or exit, "CVD divergence" fades, and the Coinbase buyer ratio as a signal. All REJECT. No result here clears the cost floor (Rubin-S 0.085 bps, Ding & Zhai 3.11 bps, and the sample WIF burst mean +3.55 bps are all far below 70 bps).

# Risks
Look-ahead if flow and return share a bar. Bid-ask bounce with last-trade prices. Spoofing (OFI) and wash trades (TFI). Latency 100 ms–1 s, unusable by hand. Fees.

# Hype flags
"CVD shows whales accumulating, buy now". The Coinbase buyer ratio counts users, not size.
