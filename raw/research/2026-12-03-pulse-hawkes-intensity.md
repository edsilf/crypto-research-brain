---
date: 2026-12-03
topic: Pulse theory 2 — trade-arrival intensity and Hawkes (self-exciting) processes in crypto order flow
batch: 03 (order-flow "pulse" theories)
researcher: Crypto Researcher (assigned by Lead Brain, CFO, for the Owner)
status: revised-after-overseer-review
evidence_strength: moderate as a descriptive model of clustered trades (mostly equities/FX/futures, some BTC); weak for predictive trading value in crypto; calibration pitfalls are well documented
---

# Idea: model the "pulse" as a self-exciting point process

## Plain-English summary
A Hawkes process says each trade makes further trades more likely for a short while, so activity arrives in bursts that decay. The **branching ratio** (n) is the average number of follow-on trades each trade triggers; n near 0 = mostly independent arrivals, n near 1 = almost all activity is self-triggered. It is a mature tool in high-frequency finance, and there are a few crypto applications (BTC-USD trade arrivals, cross-pair causality, burst/manipulation flagging). Evidence that it **predicts profitable moves in crypto** is thin: the one forecasting paper I found is a backtest on a stablecoin pair. Several papers warn that estimated branching ratios are easily biased (regime shifts, timestamp latency), which matters a lot for memecoins where activity switches on and off.

## Evidence, classed
### (a) Measured
1. **Bacry, Mastromatteo, Muzy — "Hawkes processes in finance"** (arXiv 2015-02-16). Survey: Hawkes models used for volatility from transaction data, market stability, contagion, execution, full order-book dynamics. Mostly equity/futures; not crypto. https://arxiv.org/abs/1502.04592
2. **Hardiman & Bouchaud — branching-ratio estimator from count mean/variance** (Phys. Rev. E 90, 062807; 2014; arXiv 2014-03-20). Reports S&P futures best fit is critical (n≈1). https://arxiv.org/abs/1403.5227
3. **Filimonov & Sornette — "Apparent criticality and calibration issues"** (arXiv 2013-08-30, v3 2014-07-03; no journal_ref on the arXiv record checked). Mixtures of pure Poisson processes with regime changes yield *spurious* n≈1 "while the true value is actually n=0"; regime shifts bias n upward; timestamp quality degraded "due to latency and grouping of messages to packets by the stock exchange". The same paper **disputes the Hardiman et al. claim that markets run at or near criticality** (abstract; flagged by Overseer 3). Treat the S&P n≈1 result as **contested**, not as settled measured fact. Directly relevant to burst-on/burst-off memecoin flow and to batched feeds. https://arxiv.org/abs/1308.6756
4. **Lallouache & Challet — "The limits of statistical significance of Hawkes processes fitted to financial data"** (arXiv 2014-06-16, v2 2015-03-22). Many fits are not statistically significant; FX data fit with two-exponential kernels hourly; endogeneity ~0.8, sub-critical; longer periods can't be fitted well because of non-stationarity. https://arxiv.org/abs/1406.3967
5. **Neural Hawkes (Quantitative Finance 25(5), 2025; arXiv 2024-01-17)** — non-parametric kernel estimation; applied to (i) influence of volume on BTC-USD trade arrival rate and (ii) causality among 15 crypto pairs on one centralized exchange. Descriptive structure, no trading result in the abstract. https://arxiv.org/abs/2401.09361
6. **Fabre & Muni Toke — Markov-modulated Hawkes for manipulation bursts** (arXiv 2025-02-06; preprint, no journal_ref on the arXiv record checked). Body text (application section): trades in **SEI-USD on Coinbase**, dataset **December 1, 2023 to March 31, 2024**; models trained on a day and evaluated on the same weekday the following week, out-of-sample **December 8, 2023 to March 31, 2024**, restricted to 5:00–12:00 UTC. (An earlier draft of this file left the exchange uncaptured; Overseer 3 noted only "a top centralized exchange" and the Dec 8 start — the Coinbase / SEI-USD identity is in the body.) Model time share: 90.31% normal, 9.55% high activity, 0.14% extreme bursts; "suspicious" regime = 24.20% of buy volume and 21.39% of sell volume (216M USD) vs 25%/24.30% (233M USD) under a plain Markov-modulated Poisson model, i.e. Hawkes component makes detection more conservative. Example: burst on 2023-12-26 where tens to hundreds of orders printed at one price within milliseconds, followed by a price bump. **Regime labels are model-derived, no ground truth of wash trading**. https://arxiv.org/abs/2502.04027
7. **"The role of volume in order book dynamics: a multivariate Hawkes process analysis"** (EUREX futures; arXiv 2016-02-24): models assuming independence between order size and arrival time are "not suitable"; useful as a method pointer for marked Hawkes. https://arxiv.org/abs/1602.07663
8. **Intensity-burst detection with Hawkes (FX)** — Phys. Rev. E 97, 032318 (arXiv 2016-10-17): bursts are frequent and only a small fraction associated with news; lead-lag across rates. https://arxiv.org/abs/1610.05383
9. **Clock effects confound intensity models** — "Quarter-Hour Effect" (arXiv 2026-07-10) shows periodic bursts at 1-/5-/15-minute marks in six Binance perpetuals; "Decomposing cryptocurrency high-frequency price dynamics" (Chaos 33, 083146; arXiv 2023-06-29; BTC, ETH, DOGE, WINkLink, Jan 2020–Dec 2022, 10-second sampling) finds activity surges in 15-minute intervals, three session phases (Asia/Europe/US) and bursts coinciding with US macro releases. A Hawkes baseline that ignores these will read exogenous clock/news bursts as self-excitation. https://arxiv.org/abs/2607.09426 · https://arxiv.org/abs/2306.17095
10. **Inter-transaction times** — long-range power-law autocorrelations, multifractality, platform-dependent properties (Chaos 32, 083142; arXiv 2022-06-15). https://arxiv.org/abs/2206.07831

### (c) Simulated / backtest
11. **Cestari, Barchi, Busetto, Marazzina, Formentin — Hawkes-based crypto forecasting via LOB data** (arXiv 2023-12-21; preprint, no journal_ref on the arXiv record checked). Body text (section 3): **Bitfinex** USDT-USD limit-order-book data via CryptoTick, **April 13, 2019 to May 7, 2019** (Table 2: **25 days**, **1,615,982 LOB records**, depth 50 levels, event resolution at least 1 s). Authors report it "surpasses benchmark models in both prediction accuracy and cumulative profit when implemented in a trading environment"; the abstract's "Monte Carlo simulations across 50 scenarios" corresponds in the body to a real-time HFT validation on **50 samples of 2 minutes** of that LOB. Backtest on a stablecoin pair, no fees/slippage stated in the passages read; not evidence for volatile altcoins or memecoins. https://arxiv.org/abs/2312.16190
12. Other Hawkes-LOB items (e.g. "Stochastic Modelling of HF Crypto LOB with General Compound Marked Hawkes Process", arXiv 2026-11-16, BTC LOB numerical example) are modelling papers — abstract only; no predictive claims verified. https://arxiv.org/abs/2611.20839

### Not found
- Branching-ratio estimates for **Solana memecoins / newly launched tokens**: not found in this search.
- Any out-of-sample study where Hawkes intensity or n predicts memecoin returns: **not found**. No numbers to quote.
- Direct evidence that *lengthening* inter-arrival gaps (decaying intensity) signals "exit": not found as a tested signal. In a Hawkes model, decaying intensity with no new excitation mechanically means longer gaps; that is theory, not evidence of predictive value.

## How we could test it
1. **Majors first (same day).** Pull BTC-USD and ETH-USD trades from Coinbase Exchange and Kraken public trade endpoints for a few days. Fit a univariate exponential Hawkes with a **time-of-day/clock-phase baseline** (piecewise-constant per minute-of-hour and session) on rolling 1-hour windows; record n, decay time, and goodness of fit via time-rescaling/QQ against an inhomogeneous Poisson null. Cross-check n with the count-statistics estimator (Hardiman) and with a simple Poisson-mixture simulation to quantify spurious-criticality bias (Filimonov–Sornette).
2. **Does intensity predict anything?** Targets: next 1/5/15-min realized volatility, volume, and signed order-flow imbalance. Predictors: trailing trade count (baseline), fitted λ(t), n, burst-state indicator. Walk-forward, no refits on test data; report incremental R²/AUC over the trailing-count baseline only. Any return-based test must use measured fees and slippage at the venue under test. The ~2% per side figure in Gafarov 2610.41597 is a pump.fun convention and does not transfer to Binance.US, Coinbase or Kraken (Overseer 1). Public CEX trade feeds have no wallet/account ID; Hawkes fits on those feeds are on aggregate prints only.
3. **Memecoin extension (after 1–2).** Take first 30–90 minutes of trades on a few thousand Solana tokens (RPC/indexer). Use marked Hawkes only if events per token are enough for stable fits (check; many tokens have ≤100 transactions per Meme Coin Factories Table 1). Compare n for tokens flagged by WT1 wash rule vs others; and for tokens later rug-pulled (labels from SolRPDS or the rug-pull measurement dataset) — measures whether n or burst-state adds to simple features such as early curve state (Gafarov found team signals add nothing beyond early curve state).
4. **Burst-regime flag as manipulation screen**: replicate a 3-state Markov-modulated Hawkes or simpler: flag millisecond-scale bursts at one price with many tiny fills; compare to Bitget-style anomaly (transaction count up without volume).

Locked pre-registered specs (majors baseline with a clock-aware Hawkes n, and the other pulse tests) are in `2026-12-03-pulse-backtest-specs.md`. Tests were not run in this revision.

## Risks
- **Spurious criticality** from regime shifts (memecoin launch → spike → dead) and from using mixture data (Filimonov–Sornette).
- **Timestamp coarsening / batching** (exchange packets; Solana slot time; aggregator bundling) inflates apparent clustering at zero lag.
- **Exogenous bursts** (macro releases, clock-aligned algos, listings) mistaken for self-excitation unless the baseline is modelled.
- **Mixing buys and sells.** Hawkes on all trades hides direction; buy-only intensity needs a bivariate model.
- **Non-stationarity**: Lallouache–Challet could only fit up to a day and needed multi-exponential kernels.
- **Overfitting** to few events; bots with randomized timing do not follow a Hawkes pattern.
- Estimated n is a descriptive statistic of one window — not a trading edge until it beats trailing-count baselines out of sample with costs.

## Flags
- HYPE flag: any claim that a single branching-ratio/“pulse” number predicts profits without out-of-sample, cost-adjusted tests.
- The one crypto forecasting profit claim found is a backtest on a stablecoin pair — do not extrapolate.
