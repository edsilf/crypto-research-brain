---
date: 2026-12-03
topic: Pre-registered pulse backtest specs for the Backtester (batch 03)
researcher: Crypto Researcher (revised after Overseers 1–3)
status: revised-after-overseer-review
authority: specs only — do not trade, move funds, or post; this file does not authorize running the tests in this revision
---

# Pre-registered pulse backtest specs

These specs are locked before any test is run. Do not change thresholds, windows, labels, cost rates or success cuts after looking at results. If a change is required, write a new dated spec and treat prior runs as exploratory.

Order of work (Overseers 2 and 3): (2) majors baseline → (3) labelled fresh-token test → (4) jittered-bot simulation → (5) raw vs cluster-adjusted unique buyers. Spec (7), the fading definition, is locked in this file **before** any fading test and must not be tuned on the test set. Paper-only. Nothing here is a live trading rule.

Cost rule (Overseer 1): the ~2% per side figure is from Gafarov (arXiv 2610.41597) on **pump.fun**. Use it only on pump.fun/bonding-curve tests, and also report a zero-cost column so the cost's effect is visible. For Binance.US, Coinbase or Kraken, use **measured** fees, spread and slippage at the stated order size; do not import the 2% figure.

Public CEX trade feeds have **no wallet or account ID**. Wallet features need on-chain data. On Binance.US (checked 2026-12-03): WIF trades as WIFUSDT; WIFUSD and PUMPUSD returned Invalid symbol.

Shared failure conditions for any return-based test: fewer than 100 independent signals (distinct tokens or non-overlapping days), t-stat on mean net return ≤ 3, no pre-registered holdout, or costs omitted.

---

## (2) BTC/ETH public-trade baseline — clockwork share and Hawkes branching ratio n

**Purpose.** Measure how often "clockwork" arrivals and a high branching ratio n appear on liquid majors, where wash trading is not the default explanation (Cong: regulated venues look normal). This is a diagnostic, not a trading test.

**Data source.** Public trades, no auth, no orders:
- Coinbase Exchange `GET /products/BTC-USD/trades` and `ETH-USD` (verify current pagination and rate limits before the pull).
- Kraken `GET /0/public/Trades` for XBTUSD and ETHUSD (same).
- Optional third venue: Binance.US `GET /api/v3/trades` or `/api/v3/aggTrades` for BTCUSD and ETHUSD, if available. Record timestamp resolution (ms vs seconds) and any batching.

**Pre-registered window.** A single contiguous calendar window of 14 days, ending the day before the Backtester starts the pull, 00:00–24:00 UTC each day. Lock the start and end timestamps in the run log before downloading. If a feed cannot cover 14 days, take the longest available stretch and state the shortfall; do not cherry-pick quiet or busy days.

**Exact metrics** (computed separately by venue, by asset, and by session: 00:00–08:00, 08:00–16:00, 16:00–24:00 UTC, and all day):
1. Inter-arrival CV = sd(gap) / mean(gap) on all trades, and on buy-classified trades if a side flag exists (`isBuyerMaker` or equivalent). Poisson ≈ 1; report also the Fano factor and the share of gaps within ±50 ms and within ±5% of the sample modal gap ("metronome share").
2. Clock-phase histogram: share of trades whose timestamp falls within ±2 seconds of a Unix-minute mark, a 5-minute mark, and a quarter-hour mark (Quarter-Hour Effect).
3. **Clockwork share (pre-registered definition):** the share of rolling 15-minute windows (advance 5 minutes) in which *either* (a) inter-arrival CV < 0.35 on at least 30 trades, *or* (b) at least 25% of trades in that window fall within ±2 seconds of a 1-minute mark. Report the fraction of windows meeting (a), (b), and (a or b). These cuts are locked; do not retune them after seeing results.
4. Hawkes branching ratio n: univariate exponential Hawkes on trade times, with a **clock-aware baseline** — piecewise-constant intensity by minute-of-hour (60 bins) plus a session dummy (three sessions above). Fit by maximum likelihood on rolling 4-hour windows, advance 1 hour, minimum 200 events. Also compute the Hardiman count-statistics n estimator on the same windows. Goodness of fit: time-rescaling QQ / Kolmogorov–Smirnov against the fitted Hawkes and against an inhomogeneous Poisson that uses only the clock-aware baseline (no self-excitation).

**Split.** No trading split. Report in-sample descriptive statistics for the locked 14-day window, and a robustness cut that drops the first 7 days vs the last 7 days (pre-registered, not a search). Do not drop outliers after seeing n.

**Costs.** None (no returns are scored). If a later add-on scores a clockwork-based filter on majors, use measured venue fees and slippage, not 2%/side.

**Success.** The run produces, for each venue–asset, the metrics above and a written comparison of Hawkes vs inhomogeneous-Poisson fit. A high clockwork share or high n on BTC/ETH is evidence that those patterns are often **benign** on liquid books.

**Failure.** Any venue–asset missing CV, clock-phase, clockwork share, or clock-aware n without a logged data limitation; or a Hawkes fit with no clock-aware baseline (that would repeat the Filimonov–Sornette confound). This test does not succeed or fail as a trading rule.

---

## (3) Labelled fresh-token test — AUC of gap features vs netting/size features

**Purpose.** Ask whether inter-buy gap features add anything beyond size and netting for detecting wash-like activity, and whether a gap-based sort has cost-adjusted predictive value.

**Data source.** Swap-level buys and sells on a fresh cohort of Solana pump.fun (or successor bonding-curve) tokens, from a Solana RPC or indexer. Log provider, rate limits and cost before the pull. Wallet/funder fields are required only for optional clustering, not for the core gap vs netting comparison. Do not use CEX public trades for this test (no wallet IDs, and fresh launches are generally not listed).

**Cohort (locked).** Every token created in a 14-day window that ends at least 7 days before the Backtester starts, so 5/15/60-minute and 24-hour outcomes exist. Exclude tokens with fewer than **50** curve trades in the first 60 minutes (minimum trade count, locked). If the cohort has fewer than 2,000 tokens after that cut, extend the creation window backward in 7-day steps until 2,000 or 28 creation days, and log the extension.

**Labels (features must not be built from the label rule).**
- Primary wash-like label: Meme Coin Factories **WT1** — same address buys and sells the same amount on the same bonding curve in a single transaction. A token is WT1-positive if it has at least one such transaction in the first 60 minutes.
- Do not use WT2 (buy-then-sell inside a widening time window) as the primary label; it can leak timing into the label (WT2's flagged share rose from 12.38% at 1 s to 44.05% at 5 s).
- Optional secondary outcome, not a training label: rug/liquidity-drain flags from a published rule, applied only after the 60-minute feature cutoff.

**Exact features, all computed on the first 15 minutes of trades only** (no data after t = 15 min):
- Gap set: inter-buy CV, metronome share (±5% of modal buy-gap), gap-histogram entropy (10 equal-width bins from 0 to 10 s, plus an overflow bin), slope of log gap vs time in that 15-minute window.
- Size/netting set: share of unrounded trade sizes (Cong-style last-nonzero-digit), buy≈sell netting ratio per wallet (2% tolerance, Mongardini-style, using only the 15-minute window), wallet HHI of buy notional, share of notional in the largest 4 wallets.
- Combined: both sets.

**Models.** Logistic regression (or the same linear model for all three sets) trained to predict the WT1 label from each feature set. No tree/net search. Standardize features on the training fold only.

**Split.** Token-clustered, **day-blocked**: tokens created on a UTC day stay together. First 7 creation days of the (possibly extended) window = training; remaining days = holdout. No reshuffle, no refit on holdout. If a funder graph is used later, clusters must not leak across the day cut.

**Return test (separate from AUC, same splits).** For each token, a paper unit buy at t = 15 min, exit at +15 min, +60 min and +24 h, or at a pre-registered 15% stop if a tradable price exists. Score only tokens in the holdout. **Costs: 2% per side** (Gafarov 2610.41597, pump.fun), i.e. 4% round trip, plus a zero-cost column. Strategy: take the token if the **combined** model score is in the top 10% of the *training* score distribution (threshold frozen from training). Report number of signals, mean net return, t-stat clustered by creation day.

**Success.**
- Detection: on holdout, gap-only AUC is reported; gap features **add** to netting/size if the combined-minus-size/netting AUC difference has a bootstrap 95% interval (day-block resample, 1,000 draws) that excludes 0. If the interval includes 0, gap features do not add detection value.
- Trading: at least 100 holdout signals and t-stat > 3 on mean net return after 2%/side, at the 60-minute horizon (primary). Shorter/longer horizons are secondary.

**Failure.** Either the incremental-AUC interval includes 0 and is treated as "no added detection value", or the return test has <100 signals or t ≤ 3 after costs. A detection-only success without a trading success does not advance a buy rule.

---

## (4) Jittered-bot simulation — false flags on normal human trading

**Purpose.** Measure how easily a gap-based "MACHINE" rule is evaded by jitter, and how often it flags simulated human flow.

**Data source.** No market pull required. Simulate event times and sizes. Optionally, as a calibration check only, reuse the 14-day BTC/ETH gap distribution from spec (2) after that run exists; do not retune the rule on it.

**Exact design (locked).**
- **Bot:** 6 wallets (and a 20-wallet variant, both pre-registered). Base cadence 4.0 seconds. Trade size $1,250 plus optional 0%, 1%, 5% and 10% uniform size jitter (four settings). Gap jitter: independent multiplicative noise, gap = 4.0 × exp(ε), ε ~ Normal(0, σ) with σ ∈ {0, 0.05, 0.15, 0.30, 0.50} (locked). 200 trades per run, 500 Monte Carlo runs per (wallets, size-jitter, σ) cell.
- **Human nulls:** (i) Poisson arrivals with the same mean rate as the bot (0.25 trades/s); (ii) a Hawkes process with n = 0.5 and a 2-second exponential kernel, baseline set so the mean rate matches the bot; sizes lognormal, calibrated so the mean equals $1,250 and the CV is 1. 500 runs each, 200 trades each.
- **MACHINE rule (locked, matches spec 2's clockwork idea):** flag if inter-arrival CV < 0.35 **and** metronome share (±5% of modal gap) > 30%. Also report each term alone. Do not change cuts after seeing plots.

**Split.** None (synthetic). Report flag rate by cell.

**Costs.** None (no returns).

**Success.** A rule that is usable as a skip flag must, at σ ≤ 0.15 and 0–1% size jitter, flag at least 80% of 6-wallet bot runs, **and** flag at most 5% of Poisson runs and at most 5% of Hawkes-human runs.

**Failure.** Bot flag rate < 80% at σ = 0.15, or human false-flag rate > 5% on either null. If the rule only catches σ = 0 (pure metronome) and fails at σ = 0.15, record that bots can add enough jitter to evade it.

---

## (5) Raw vs cluster-adjusted unique buyers vs an early-curve baseline

**Purpose.** Measure how much "wallet growth" disappears after clustering, and whether either count predicts forward net return beyond early curve state.

**Data source.** Same Solana/pump.fun swap and transfer data as spec (3), plus SOL transfers and funding edges for clustering (Gafarov channels: shared funding, joint signing, transfers, consolidation, co-buying). Log label-provider cost if any (e.g. Arkham). CEX feeds cannot support this test.

**Cohort and timing.** Same creation window and 50-trade minimum as spec (3). Features at t = 15 minutes after first trade; no later data in features.

**Exact metrics.**
- Raw unique buyers in the first 15 minutes (buys only; never count sells as buyers).
- Cluster-adjusted unique buyers: collapse wallets that share a funder within 3 hops, or co-sign, or have a direct SOL transfer, into one cluster; count clusters.
- Share of raw wallet growth that disappears after clustering: 1 − (cluster-adjusted / raw), per token.
- Early-curve baseline (locked): SOL in the bonding curve at t = 15 min, and a dummy for whether the curve has already reached 20 SOL (Gafarov: team signals added nothing beyond early curve state).

**Return test.** Paper unit buy at t = 15 min, exits at +15 min, +60 min, +24 h, 2% per side (pump.fun, Gafarov 2610.41597) plus a zero-cost column. Predictors, each in its own pre-registered rule on the training days only:
- A: raw unique-buyer count (take top 10% of the training distribution).
- B: cluster-adjusted count (same, own training cutoff).
- C: early-curve baseline only (top 10% of curve SOL at 15 min).
- D: early-curve plus cluster-adjusted count (logistic on training days; take top 10% of training scores).

**Split.** Same day-blocked, token-clustered split as spec (3). Funder graphs for a token use only transfers dated at or before t = 15 min for that token (no look-ahead).

**Success.** On holdout, at least 100 signals, t-stat > 3 on mean net return after 2%/side at the 60-minute horizon, **and** rule D beats rule C on that t-stat / mean net return (incremental value). Also report the median share of wallet growth that clustering removes.

**Failure.** t ≤ 3, or <100 signals, or D does not beat C. A raw-count rule (A) that appears to work without beating C is a failure to add information (Gafarov-style).

---

## (7) Pre-registered "fading" definition (Overseer 2), locked before any test

Credit: Crypto Overseer 2, review of batch 03, 2026-12-03, as copied into `2026-12-03-pulse-inter-trade-gaps.md`. This definition is fixed here before any fading test. Idea 1c stays rejected until a run that follows this spec succeeds. Do not tune the cuts on the same data used for evaluation.

**Definition (pick both; both are locked).** On buy events only:
1. **Log-gap slope.** In a trailing 10-minute window (inside the 5–15 minute range Overseer 2 specified), require at least 20 buy-to-buy gaps, then ordinary-least-squares slope of log(gap in seconds) on time in minutes. "Fading" if the slope is > 0.10 per minute.
2. **Intensity drop.** EWMA of buy intensity (half-life 3 minutes) falls below 40% of its peak so far since the token's first trade, and stays there for 3 consecutive minutes.

A token-minute is fading if **either** (1) or (2) holds. Do not add further clauses after seeing returns.

**Data source.** Same fresh-token pump.fun cohort as spec (3) for the memecoin test. A majors version may use the BTC/ETH trades from spec (2) as a secondary, descriptive-only run (not a trading test).

**Horizon and costs.** Forward 5-, 15- and 60-minute mid-to-mid (or last-trade-to-last-trade) return after the first fading flag, **net of 2% per side on pump.fun**; measured venue costs if the majors descriptive run is ever scored. Primary horizon: 15 minutes. Action: paper exit / skip, never an entry.

**Baselines it must beat:** trailing 10-minute buy count, and EWMA intensity level (not the peak ratio). Incremental value only.

**Split.** Same day-blocked, token-clustered training/holdout as spec (3). Definition and cutoffs in this section are not fit on either fold. If a model is added later, train only on training days; this locked rule is evaluated as-is on holdout.

**Success.** At least 100 holdout fading flags, t-stat > 3 on mean net return of "exit/skip vs stay" after 2%/side at 15 minutes, and incremental improvement over both baselines on that holdout (bootstrap 95% interval on the mean-return difference excludes 0).

**Failure.** <100 flags, t ≤ 3, or no incremental value over trailing count / EWMA level. Until a successful holdout run exists, **do not use lengthening gaps as an entry or exit rule**.

**Adversary / confounds (required commentary in the write-up, not extra cuts):** timestamp coarsening and same-block zero gaps; clock-aligned bursts; bots lengthening delays on purpose; base-rate of dying tokens.

---

## Notes for the Backtester
- Log every feed URL, window, and exclusion *before* looking at returns.
- Do not use the 8no0x8 P&L, 2,846-coin split, or "ALIVE/MACHINE/FLATLINE" labels as data.
- Kamat (arXiv 2607.02795) numerical results are withdrawn; do not use them as labels or benchmarks.
- Gafarov's findings are from one 88.3-hour window (2026-09-26T19:00:23 to 2026-09-30T11:16:00 UTC; 154,045 of 200,443 launches with a complete creation record); do not treat a replication on that same window as an independent holdout.
