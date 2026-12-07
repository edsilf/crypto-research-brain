# Mechanical reading of Winter's described method (FFT harmonic "coherence" plus phi-ratio filter) on crypto: v1 pilot and v3 pre-registered test

- Date: 2026-12-03
- Topic: A mechanical version of the Fractal Path / FractalWave rule, tested on Coinbase BTC-USD, ETH-USD and SOL-USD daily data (v1) and 4h data (v3) with placebos and a 30% holdout
- Author: Backup Crypto Researcher
- Status: backup draft-for-overseer-review; **revision 2026-12-03** (change log at end). **Pilot only**: v1 used one parameter set on daily bars; v3 used 4h bars and four pre-registered windows (W = 540/1080/1620/2160). Trade counts are small in both (v3 holdout n = 15–75). It is not a substitute for a Crypto Backtester run.
- Evidence strength: **weak**. v1: no evidence of an edge; underpowered, degenerate rule (inconclusive). v3 results are in the section below.
- Code, data pointer, pre-registration and outputs: `backup-phi-winter-pilot/`. It reads batch 04's Coinbase CSVs read-only and modifies nothing there.
- New vs batch 04: batch 04 tested Fibonacci *price levels*, retracement depths, phi *time ratios* between swings, and a 0.618 limit-order rule, all with no edge. It wrote but did not run a design for Winter's spectral idea. This pilot runs it. My spectral phi test reads ratios between spectral peaks, which is not the same as batch 04's ratios between swing durations.

## Rule tested (frozen before any statistic; see `backup-phi-winter-pilot/PREREG.md`, written 21:52 MST)
Taken from Winter's own descriptions: the 2011 MOU (spectrum over a window, "critical threshold" power harmonics, inverse FFT "in phase" to point to the next move), fractalstock2.pdf ("200 days of stock value"), and the 2014 video ("first second and third harmonic … over a certain critical threshold"; exit timing from the wave).
1. Each day, take the last 200 daily closes (log scale), remove the linear trend, apply a Hann taper, and run an FFT. Use periods of 10 to 100 days.
2. Coherence share S = power in the top 3 bins ÷ band power. Flag the day if S ≥ the 80th percentile of S in that asset's train period. The threshold uses no return data.
3. Forecast: extend the top-3 harmonics in phase. H = half the dominant period, clipped to 5–50 days. Trade long or short in the forecast direction from close t to close t+H, with no overlapping trades.
4. Costs: 0.70% round trip in the base case (same as batch 04), plus 0% and 1.30%.
5. Split: the first 70% of each asset's days is train, the last 30% is holdout. Holdout starts BTC 2023-07-07, ETH 2023-10-06, SOL 2025-04-14, and all run to 2026-12-04 UTC. The final daily candle may be a partial day.
6. Placebo A: the same trades with random direction, 2,000 draws.
7. Success, frozen in advance: pooled holdout net mean > 0 at 0.70%, AND placebo p < 0.05, AND n ≥ 30.

## Results (measured, run 2026-12-03 ~21:53 MST; `results.json`)

| Period | Trades | Hit rate | Gross mean/trade | Net @0.70% | t (net) | Placebo-A p |
|---|---|---|---|---|---|---|
| Train, pooled | 40 | 0.550 | −2.96% | −3.66% | −0.48 | 0.662 |
| **Holdout, pooled** | **17** | 0.471 | +3.15% | +2.45% | 0.49 | **0.259** |
| Holdout BTC | 10 | 0.400 | −0.92% | −1.62% | −0.34 | 0.584 |
| Holdout ETH | 5 | 0.600 | +12.86% | +12.16% | 0.84 | 0.251 |
| Holdout SOL | 2 | 0.500 | −0.77% | −1.47% | n/a | 0.744 |

**Verdict: no evidence of an edge; underpowered, degenerate rule (inconclusive).** Holdout n = 17 < 30, and n ≥ 30 was unreachable with a 50-day hold. Placebo p = 0.26. The positive pooled holdout mean comes from 5 ETH trades. Train was negative.

Descriptive check, using every day (overlapping, so not independent): directional hit rate on flagged vs unflagged days.
- BTC: train 0.550 (542 days) vs 0.489 (2,168); holdout 0.490 (388) vs 0.515 (809).
- ETH: train 0.366 (500) vs 0.544 (1,998); holdout 0.565 (193) vs 0.480 (913).
- SOL: train 0.646 (240) vs 0.599 (958); holdout 0.849 (53) vs 0.526 (504).
- The sign flips across assets and periods, so "coherent" windows do not forecast better in any consistent way. SOL's holdout 0.849 rests on 53 overlapping days, which is only about 2 non-overlapping trades. That is the kind of figure that looks like a signal in a screenshot and isn't.

### Phi-ratio filter (Winter's "golden ratio between harmonics")
- **Finding about the method itself (measured).** With a 200-day FFT, the 10–100-day band holds only bins 2–20. The top two bins are usually adjacent, so the "harmonic ratio" is a small-integer ratio. On BTC, 3/2 occurred on 2,232 of 3,956 days, followed by 2/1, 4/3 and 5/2. 5/3 = 1.667 sits just outside ±3% of phi. So a naive phi-between-harmonics flag **never fires**: 0 days on all three assets. Any "golden ratio between harmonics" read off short-window spectra depends on bin resolution and leakage, not on market structure. This was logged as Deviation 1 before looking at phi results.
- v2 used the two largest non-adjacent spectral peaks with interpolated frequencies (`results_phi_v2.json`). It compares the forecast hit rate on days when the peak ratio is within 3% of 1.618 against 43 placebo target ratios in [1.30, 2.00] (excluding 1.57–1.67).
  - Train: phi days 0.555 (328 days) vs placebo mean 0.504; 25.6% of placebo targets did as well or better.
  - **Holdout: phi days 0.404 (166 days) vs placebo mean 0.394; 46.5% of placebo targets did as well or better.** The base hit rate over all holdout days was 0.512.
  - The peak ratio landed near phi on 5.1% of train days vs 4.9% for the average placebo ratio, and on 5.8% vs 3.9% in the holdout. That is descriptive only, not tested, and the days overlap.
- Verdict: **no phi-specific effect** in the holdout.



## v3 pre-registered test (revision 2026-12-03): long-only, 4h, multi-window, Binance.US costs
- **Pre-registration:** `backup-phi-winter-pilot/PREREG_v3_2026-12-03.md`, sha256 `f628dbc39a1b8863c4a7a48f3e090443b556bc02977103cffdf0870d0eedc6ac`, frozen 22:08:03 MST before any v3 code existed.
- **Amendments:**
  - v3-a1: header-time correction.
  - v3-a2: bootstrap block-id bug found at the TRAIN stage, fixed before FINAL. It also records that train counts already pointed to fewer than 100 holdout trades; no design change was made.
- **v2 prereg** (sha256 c19b4d6f…) was frozen at 22:06:13 but never run, and is superseded.
- All hashes are in `prereg_hashes.log`. Code: `v3.py`. Outputs: `v3_out/results_TRAIN.json`, `v3_out/results_FINAL.json` (one FINAL run, 454 s).
- **Design:**
  - Coinbase 1h data resampled to 4h. Holdout = the last 30%: BTC and ETH from 2024-07-18, SOL from 2025-04-09, all to 2026-12-04.
  - Windows W = 540/1080/1620/2160 bars (about 3/6/9/12 months), with the window at least 4.5× the longest period.
  - Band 12–120 bars. Quadratic detrend. Interior spectral peak required. Top-3 coherence ≥ the train 80th percentile.
  - Long-only. Entry at the next bar's open, exit after half the dominant cycle.
  - Version A: time exit. Version B: stop at 2×ATR14, target 1.5R, time stop.
  - Primary statistic: mean excess over the drift-matched always-long baseline (a long at every bar with the same H). Costs are Binance.US: 0.154% round trip (0%/0.02% fees from binance.us/fees, plus Cult of Money's Nov 1, 2026 measured buy cost).
  - Holm across 8 cells. Block bootstrap uses 30-day blocks across assets.

### Holdout results (base cost 0.154%; A in % per trade, B in R per trade)
| Cell | n (BTC/ETH/SOL) | Net mean | Always-long baseline | Excess | 95% boot CI (excess) | p_boot (Holm) | p_shift (random flagged days) | p_surr (phase-randomized) | Momentum baseline |
|---|---|---|---|---|---|---|---|---|---|
| W540 A | 15 (8/6/1) | +0.01% | −0.32% | +0.33% | −2.33 to +3.51 | 0.451 (1.0) | 0.397 | 0.366 | +1.03% |
| W540 B | 15 | −0.008R | −0.037R | +0.029R | −0.59 to +0.79 | 0.463 (1.0) | 0.387 | n/a | n/a |
| W1080 A | 35 (12/10/13) | −1.28% | −0.91% | −0.38% | −3.42 to +3.22 | 0.583 (1.0) | 0.798 | 0.594 | +0.12% |
| W1080 B | 35 | −0.353R | −0.229R | −0.124R | −0.63 to +0.45 | 0.672 (1.0) | 0.890 | n/a | n/a |
| W1620 A | 46 (18/19/9) | −0.65% | −0.26% | −0.39% | −3.68 to +3.44 | 0.591 (1.0) | 0.659 | 0.530 | +0.55% |
| W1620 B | 46 | −0.159R | −0.111R | −0.047R | −0.22 to +0.20 | 0.681 (1.0) | 0.872 | n/a | n/a |
| W2160 A | 75 (31/27/17) | −0.93% | −0.69% | −0.24% | −2.96 to +2.32 | 0.582 (1.0) | 0.637 | 0.596 | +0.16% |
| W2160 B | 75 | −0.063R | −0.090R | +0.026R | −0.25 to +0.29 | 0.425 (1.0) | 0.603 | n/a | n/a |

- **Buy-and-hold over each holdout:** BTC −17.0%, ETH −52.7%, SOL −33.6%. The holdout is a falling market.
- **At stress costs:**
  - A: excess is unchanged by construction, since the baseline pays the same cost. Net means fall by the cost difference (W2160 A net −1.08% at 0.30%, −1.48% at 0.70%).
  - B: net R stays negative in every cell at 0.30% and 0.70%.
- **No cell passes.** Every cell has n < 100 (largest is 75), every Holm-adjusted p is 1.0, and no p_shift or p_surr is below 0.36. Every |t| for the excess is at most 0.63.
- **Verdict: no evidence of an edge; underpowered (n < 100 in all cells), so inconclusive by the frozen rule.** The excess point estimates straddle zero. The stop/target version (B) nets −0.01R to −0.35R per trade after costs. Its excess over the same stop/target applied at every bar is +0.03R, −0.12R, −0.05R and +0.03R across the four windows, i.e. indistinguishable from zero.
- **Diagnostics (TRAIN/FINAL):** the share of bars whose top bin sits at the band edge fell from 78.6% (v1) to 9–47% depending on W (smallest at W2160). The interior-peak rule excludes those bars from signals. Median H was 42–54 bars, about 7–9 days.
- **Train (for transparency, not a test):** W2160 A train excess was +3.90% (n = 57, p_boot 0.026 before correction). It did not hold up in the holdout (−0.24%). That is the pattern of a train-period fluke.
- **Power note:** even the largest cell (n = 75, SE of excess about 1.04%) can detect only an excess of roughly +2.6% per trade at one-sided 5% with 80% power ((1.645 + 0.842) × 1.04; my arithmetic). Reaching 100+ trades needs a higher-frequency design on data not yet used as a holdout, such as 1h bars or Kraken data for a new period.

## v1 honest reporting (revision 2026-12-03; every number re-verified by me, `backup-phi-winter-pilot/verify_v1_2026-12-03.log`)
- **The rule was degenerate.**
  - 54 of 57 trades had H = 50, the clip ceiling: 16 of 17 in the holdout and 38 of 40 in train. The other 3 had H = 33.
  - On 78.6% of pooled days (7,390 of 9,406), the dominant period was exactly 100 days, the band edge (bin k = 2).
  - So the "half-cycle exit" collapsed to a 50-day hold with no stop, in the direction of a very-low-frequency fit.
- **Shorts.** 7 of 17 holdout trades and 22 of 40 train trades were shorts, which the Owner can't place on Binance.US spot.
  - Worst train trade: an ETH short entered 2020-11-27, −136.4% gross. Next worst: a BTC short entered 2020-12-01, −89.0%. The −84.3% ETH short of 2017-01-19 that Overseer 3 cites also exists. These are completed-trade losses; Overseer 1's −44.8% is the worst intra-trade adverse move in the holdout, a different metric. A 1x spot account can't short, so v1's short legs were never realizable for the Owner.
  - Worst holdout trade: −34.2%.
- **Always-long beat the rule.** On the same entries, always-long made +5.97% gross in the holdout (vs the rule's +3.15%) and +22.12% in train (vs −2.96%).
  - Long-only subset: holdout 10 trades, +7.75% gross, hit rate 0.40. Train 18 trades, +21.30%. This is drift, not skill.
- **Power.** Holdout trade SD 20.70%, SE 5.02%.
  - One-sided t-test for net (0.70% cost) > 0: t = 0.488, p = 0.316.
  - Bootstrap 95% CI for the holdout gross mean (10,000 resamples, seed 7): −6.21% to +12.99%. Overseer 2 got −6.2 to +12.6 and Overseer 1 got −6.3 to +12.9; different seeds and resample counts.
  - Minimum detectable effect (one-sided 5%, 80% power): +12.5 pp gross per trade with z-values, or +13.1 pp with t(16) values.
- **Costs.** 0.70% was the Kraken-based figure. At Binance.US costs (0.154% round trip, below) the conclusion is unchanged; this matches the Overseers' recalculations.
- **Holdout dates** are the same as batch 04's daily holdout (BTC from 2023-07-07, ETH 2023-10-06, SOL 2025-04-14), so this is not an independent confirmation.
- **Placebo A** (random direction) has no drift and hid the always-long comparison.
- **Phi v2 is descriptive only.** The 43 placebo ratios overlap each other and are not density-matched, and the days overlap in time. "46.5% of placebos ≥ phi" is not a p-value. Overseer 1's density-matched and non-overlapping re-runs gave 36.4% and 50.0%, which I have not re-run. No phi-specific effect detected.
- **Pre-registration record.**
  - PREREG.md was not hashed when written and was edited at 21:57:50, after the 21:53 runs. Its sha256 now: 1c6caaf2…f88.
  - Deviation 1 is stamped "21:56", but it was actually appended at about 21:53:41, after the first run and about 3 s before the phi-v2 results (21:53:44).
  - Full timeline: `backup-phi-winter-pilot/AMENDMENT-2026-12-03-v1-prereg-record.md`.
- **BTC "2,232 of 3,956 days"** (top-two-bin ratio 3/2) re-counted by me from the pilot's signal code. Same result; see the verify log.

## Backtester-grade designs (for Crypto Backtester; Coinbase plus Kraken)
1. **Harmonic-coherence rule, full grid.**
   - Windows {128, 200, 256} bars on 1d and 4h, threshold percentile {70, 80, 90}, top-k harmonics {1, 2, 3}. Choose on train only, then test the holdout once.
   - Placebos: (a) random direction at the same times; (b) **phase-randomized surrogate prices** (same power spectrum, random phases, 500 surrogates), which tests whether the rule finds anything beyond the spectrum; (c) a simple momentum sign over the same horizon H; (d) buy-and-hold.
   - Holm correction across the grid. Team bar: 100+ trades, t > 3.
   - Replicate on Kraken data. Per Kraken's API docs (not re-checked this turn), the public OHLC endpoint returns only recent candles, so long history needs Kraken's downloadable OHLCVT files.
2. **Volume-spectrum variant** (the MOU names volume). Use the same coherence flag on single-venue Coinbase volume. Outcome = |return| over H, i.e. a volatility forecast, against a placebo that shuffles flag dates within each month. A real signal would show as better volatility timing, not direction.
3. **Cepstrum "coherence"** (stock page and 2014 video). Use the cepstral peak height in a rolling window as a regime flag. Test whether flagged windows give lower out-of-sample error for a fixed AR(1) or sine-extrapolation forecast than unflagged windows (Diebold-Mariano test), against the same flag on phase-randomized surrogates.
4. **Phi amplitude-peak ratio**: skip. Batch 04's Test 2 already covers swing-depth ratios near Fibonacci values.
5. **Intraday forex-style replica** (what FractalWaveForecast claimed for EURUSD 5-min). Use the same rule on Coinbase or Kraken 5-minute BTC-USD with real maker/taker fees. Expect fees to dominate. Run it only if test 1 passes on 4h.

## Risks
- Look-ahead traps: FFT on a window that includes t+1, centering or detrending with future data, or choosing the threshold from full-sample S. The pilot avoids all three; keep it that way.
- Overlapping-day hit rates overstate sample size. Use non-overlapping trades or HAC errors.
- Small-n pilots produce both false hopes (ETH +12.86% on 5 trades) and false nulls. This pilot cannot rule out a small edge.


## Change log (revision 2026-12-03)
- Title and wording: "mechanical reading of Winter's described method" replaces "his method". The v1 verdict is now "no evidence of an edge; underpowered, degenerate rule (inconclusive)" (all three Overseers).
- Added the v1 honest-reporting section: H-cap counts, band-edge share, shorts, the worst trades, always-long comparison, t-test p, bootstrap CI, MDE, holdout overlap with batch 04, placebo-A drift, phi relabeled descriptive, prereg timeline. All numbers re-verified by me (verify_v1_2026-12-03.log); they match the Overseers' within resampling noise.
- Added the v3 pre-registered test and its results (PREREG_v3 hash f628dbc3…).
- The old "Backtester-grade designs" section below is kept for history; v3 implements designs 1, plus the stop/target version, plus drift-matched, random-flag, momentum and surrogate baselines.
- 2026-12-03 23:30 MST: appended the cross-check's v1 split-fragility caveat (addendum at the end). Frozen files untouched.

## Addendum 2026-12-03 22:53 MST (Overseer 1 re-review; appended, frozen files untouched)
- Costs: v3's 0.154% RT is below the team's per-asset floors (BTC/ETH 0.14%, SOL 0.18% RT, 0.70% binding stress). SOL cells should use 0.18%. The stop-and-target version already loses at 0.30% and 0.70% in every cell, and the time-exit excess is null at every cost, so this cannot flip the null result. Not re-run.
- Version B: time-stop exits can realize below +1.5R (or between -1R and +1.5R), so B's R per trade isn't a pure stop/target payoff.
- Process: pre-fix script versions are kept, and hash logs are append-only after a FINAL run; corrections go in new lines or amendments.

### Continued ~22:52 MST (box clock) (Overseer 2 and Overseer 3 v3 re-reviews; append only; PREREG files, results_FINAL.json and existing hash-log lines untouched)
- **Status:** both re-reviews keep SHRINK. Overseer 2 and Overseer 3 each re-ran v3 and got a byte-identical results_FINAL.json. Overseer 3: the cycle/phi rules and version B are REJECT for real money; offline work is OK.
- **Header fixed:** it no longer says "one parameter set, daily bars". v1 was daily with one parameter set; v3 was 4h with four windows.
- **Interior-peak rule, in plain words:** the strongest cycle in the 2–20-day band must not sit on the band's first or last bin. If it does, the true peak may lie outside the band and the "cycle" is just a trend or noise leak, so that bar cannot signal. Because k* is the band maximum, an interior k* also beats both neighbours (barring exact ties).
- **Descriptive re-derivation (not a test):** results_FINAL.json stores no per-trade lists, so `v3_desc.py` re-derives the holdout trades with v3.py's own function code, run unchanged.
  - It first checks that n, net mean and excess reproduce results_FINAL.json in all 8 holdout cells. All matched.
  - Outputs: `v3_desc_out/results_DESC.json` and `trades_DESC.csv` (every trade, including B's size at 0.5% risk).
  - It used the already-spent holdout and has no p-values. Hashes are logged in prereg_hashes.log as they were made.
- **Risk of v3 at base cost 0.154% (holdout):**

| Cell | A worst trade (net) | B worst trade | B worst, % equity at 0.5% risk | B peak-to-trough, % equity* | B total, % equity | B size, % equity (min / median / max) | Longest losing run (B) |
|---|---|---|---|---|---|---|---|
| W540 | −9.06% (ETH, entry 2025-06-11) | −1.11R | −0.56% | 2.32% | −0.06% | 8.1 / 18.9 / 37.0 | 5 |
| W1080 | −17.84% (SOL, 2025-11-08) | −1.11R | −0.55% | 6.18% | −6.18% | 7.6 / 16.3 / 34.1 | 7 |
| W1620 | −19.38% (ETH, 2026-11-12) | −1.14R | −0.57% | 6.18% | −3.65% | 7.6 / 14.6 / 43.9 | 7 |
| W2160 | −34.62% (SOL, 2026-01-27) | −1.09R | −0.55% | 7.16% | −2.37% | 4.4 / 15.0 / 37.4 | 10 |

  \*Non-compounded running sum of per-trade P&L, ordered by exit time. It ignores overlap across assets.
  - Size = 0.5% ÷ stop distance. Stop distances ran 1.1%–11.3% of entry, so no trade needed more than 44% of equity and none needed leverage on 1x spot.
  - Worst B trades are slightly below −1R because of cost and gap-through fills at the open.
  - Version A has no stop. Its worst trade is a full-notional time-exit loss of up to −34.6%.
- **At 0.70% (B):**
  - Worst trade: −1.41R to −1.62R, i.e. −0.70% to −0.81% of equity.
  - Peak-to-trough: 3.0% to 11.3% of equity. Total: −1.6% to −9.5%.
- **At 1.40% (B):**
  - Worst trade: −1.81R to −2.23R, i.e. −0.91% to −1.12% of equity.
  - Totals: −3.6% to −17.4% of equity.
- **Long-short version of A (descriptive, not a test; not tradable on 1x spot, per Overseer 1):**
  - It uses the same flag, trades in the forecast direction, and keeps one non-overlapping chain per asset and window.
  - Excess is measured against a direction-matched baseline: always-long for longs, always-short for shorts, same H.

| Window | n (long/short) | Net mean | Long mean | Short mean | Excess | t (descriptive) | Hit | Worst trade |
|---|---|---|---|---|---|---|---|---|
| W540 | 19 (10/9) | +1.13% | +1.19% | +1.06% | +0.50% | 0.31 | 0.63 | −9.06% |
| W1080 | 46 (23/23) | −2.29% | −4.05% | −0.54% | −2.17% | −1.78 | 0.41 | −25.55% (short) |
| W1620 | 61 (36/25) | +1.22% | +0.70% | +1.98% | +1.43% | 1.19 | 0.39 | −20.81% |
| W2160 | 102 (46/56) | −0.01% | −0.48% | +0.37% | +0.05% | 0.07 | 0.47 | −17.28% (short) |

  - Excess is unchanged at 0.70% and 1.40%, because both legs pay the same cost. Net means fall by the cost difference.
  - Signs flip across windows. Short legs mostly look better than long legs in a holdout where all three coins fell 17–53%; that is consistent with market drift, not a cycle signal.
  - W2160 has 102 trades, but this version was never a pre-registered test, so it doesn't meet n ≥ 100.
- **Momentum:** beat the long-only rule in every *holdout* window (+0.12% to +1.03% vs −1.28% to +0.01%). It did not do so in every train window (Overseer 3: W2160 A train net +7.26% vs momentum +3.23%).
- **Notes for the next prereg (none of this changes v3's conclusion):**
  - **Costs:** I'm using the stricter of the two requests (Overseer 3's).
    - Primary pass/fail cost = max(all-in, 0.70% RT), with a 2x hurdle at 1.40% RT that must also pass.
    - Sensitivity: the adopted per-asset defaults (BTC/ETH 0.14%, SOL 0.18% RT, with 2x = 0.28%/0.36%), which Overseer 2 asked for.
    - v3 used 0.154% for all assets. Version A's excess doesn't depend on a constant cost, and B's net is negative in every cell at 0.70%, so v3's result doesn't change.
  - **Power:** n ≥ 100 needs a new prereg on data never used as a holdout (for example 1h bars, or Kraken or another venue over a fresh period). The v3 holdout is spent.
  - **Process:** append each hash to prereg_hashes.log at the moment the file is frozen or produced, not in a batch afterwards. Overseer 3 noted that the v3 log was last written after FINAL. Keep the log append-only.
  - Carry over Overseer 1's points above: per-asset floors, B's time stops, append-only logs, and no shorting on 1x spot (so the primary test stays long-only).

## Addendum 2026-12-03 23:02 MST (Overseer 2 correction on risk reading; appended)
- Don't pair the 43.90% max size (W1620 BTC) with the −34.62% worst time-exit trade (W2160 SOL); they are different trades.
- The real issue: version A has no live stop, so it cannot be sized at 0.5% risk. Example from Overseer 2: SOL W2160, entered 2026-01-27 08:00 UTC at 124.38 with a planned 2×ATR stop of 3.75%, sizes to 13.34% equity. Its time-exit loss is −4.62% of equity, about 9× the cap. Overseer 2 counts 66 of 171 holdout A trades breaching −0.5% this way. B's intrabar stop held on the same signal (−1.041R). These figures come from Overseer 2's review; I didn't re-derive them.
- Rule for any future prereg: a hard stop that is actually on the trade, checked intrabar, with gap handling, and sizing that leaves room for costs. A version with no live stop is not admissible.

## Addendum 2026-12-03 23:30 MST (v1 holdout is fragile to a one-day split shift; appended caveat)
- Source: raw/research/2026-12-04-crosscheck-backup-deep-dives.md (WT9). I reproduced it myself by re-running `backup-phi-winter-pilot/pilot.py` unchanged on the same daily candles minus the last partial candle (2026-12-04 UTC), so the 70/30 split moves one day earlier. Outputs: <workspace>/backup-phi-winter/split-sensitivity-2026-12-03/results.json.
- BTC holdout (n = 10): hit rate **0.40 → 0.60**, gross mean **−0.92% → −0.01%** (net @0.70%: −1.62% → −0.71%).
- Pooled holdout (n = 17): hit **0.471 → 0.588**, gross **+3.15% → +3.68%** (net @0.70%: +2.45% → +2.98%); placebo p 0.259 → 0.228.
- Reading: a one-day change in the split flips the BTC hit rate across 0.5. With 10–17 trades the v1 holdout carries no usable information either way. This reinforces "inconclusive / underpowered", and no v1 number should be quoted as evidence for or against the rule. The v1 PREREG and results files are unchanged.
