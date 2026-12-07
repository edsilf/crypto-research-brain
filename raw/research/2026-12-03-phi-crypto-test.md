# Phi / Fibonacci crypto test (BTC, ETH, SOL): pre-registration, method, and results

- Date: 2026-12-03
- Topic: Do Fibonacci/phi price levels or phi time ratios beat placebo levels on BTC-USD, ETH-USD, SOL-USD?
- Status: draft-for-overseer-review
- Author: Crypto Researcher (batch 04)
- Code, data, and outputs: `batch-04-phi-test/` (next to this file)

## 0. Corrections and v2 pointer (added after Overseer review)

v1 numbers in sections 2–3 below are unchanged and frozen in `batch-04-phi-test/v1/`. Read them with these corrections:

- **Runtime** of the reported v1 run was about **31 s** on this box, not "~5 min".
- The first (buggy) run **had already finished**; it was not killed mid-run. Its daily T3 holdout raw p was 0.019 (Holm 0.152). See section 4.
- **"All Holm p = 1.00"** means: raw holdout p-values were 0.17–0.88, and Holm caps each of them at 1. That is a cap, not a measured p of 1.
- **Headline cost:** the 1h 0.618 rule's **gross** mean was about **−0.012%** per trade (628 trades, long+short). The −0.71% net figure is almost entirely the assumed 0.70% Kraken-based cost. The Owner's venue is Binance.US. See v2 for a Binance.US cost case and long-only as primary.
- **Daily holdout is underpowered** (17 long+short trades, 63 touches). A daily test here cannot reject a modest effect (v1 1d T1 null 95th percentile was about +13 pp; T4 placebo 95th percentile about +3.5% gross). Say "no evidence on daily," not "no edge on daily."
- **T3 (time ratios):** the v1 log-uniform null is not density-matched. Overseer 2 showed that a density-matched null (targets drawn from the observed ratios) is not uniformly harsher: on 1h holdout it gave raw p ≈ 0.055, driven by ratios near 1.0 (equal-length legs), not by phi. Phi-only targets {0.618, 1.618} gave p ≈ 0.24. v2 replaces the T3 null with a neighbour-matched test.
- **Clipping** affected only three 2017 train daily bars: BTC 2017-04-15 (low 0.06 vs body about 1,173–1,179, a bad print), ETH 2017-06-21 (low 0.10 vs body about 325–351, the documented GDAX flash crash), and ETH 2017-04-15 (high 74.98 vs body 47.19–48.94), which is a large wick and is the borderline case. No hourly bars were clipped. All three dates are in the train period (holdout starts in 2023).
- **SOL hourly placeholders:** the Coinbase 1h file contains 413 flat zero-volume bars (382 of them before the first SOL daily bar on 2021-06-17, printed at 40.5). Harmless for zigzag but they should not be in the file. Dropped in the v2 amendment, not in frozen v1/v2 mains.
- **Partial last daily bar:** 2026-12-04 UTC, flagged here; dropped in the v2 amendment.
- Pre-registration files and hashes: see section 7 and `<brain-root>/backtests/PREREG-LOG.md`.
- **v2 results (canonical X, long-only primary, Binance.US costs, block-bootstrap CIs, neighbour-matched T3, all grid X, Kraken 720-day replication) start at section 8.** The conclusion did not change. Phi/Fib remains closed for trading.


## 1. Pre-registration (written 2026-12-03 21:43 MST, BEFORE any test statistic was computed)

Data was downloaded first (row counts only were checked). No level, bounce, ratio, or trade statistic had been computed when this section was written. The design below is frozen; any deviation is listed in section 4.

**Data.** Coinbase Exchange public candles API (`api.exchange.coinbase.com/products/<pair>/candles`, no key, 300 candles per request, paginated).
- Daily (1d): BTC-USD from 2015-07-20, ETH-USD from 2016-05-18, SOL-USD from 2021-06-17, through the last stored bar (see the table; the final daily bar is the partial UTC day 2026-12-04 and is flagged, then dropped in the v2 amendment).
- Hourly (1h): BTC-USD and ETH-USD from 2019-01-01, SOL-USD from 2021-06-01, all to 2026-12-04 04:00 UTC.

**Split.** For each asset and timeframe, the first 70% of bars are the train set and the last 30% are the holdout. A swing or trade belongs to the period in which its confirmation bar falls. The holdout is evaluated once, with the parameters frozen on train.

**Swing detection (causal zigzag).** A swing high B is confirmed when the low falls X% below the running high. A swing low is confirmed when the high rises X% above the running low. The leg is A to B, where A is the prior confirmed pivot. Levels only become usable after the confirmation bar, so there is no lookahead.
- Grid of X values: 1d {10, 15, 20, 25, 30}%; 1h {3, 5, 8}%.
- **X is chosen on train only.** It is the value that maximises the pooled (3 assets) Fib-minus-placebo bounce-rate difference in train. This deliberately gives Fibonacci its best in-sample chance; the holdout then checks whether the edge survives.

**Test 1: levels bounce.** For each confirmed leg and each retracement ratio r, the level is L = B - r(B - A) for an up leg, mirrored for a down leg. Only levels that were not already crossed between B and the confirmation bar are eligible. Scanning forward from the bar after confirmation, the first touch is when price trades through L. The scan stops if price first makes a new extreme beyond B (trend resumed, no touch) or after 400 bars.
- After the touch, it counts as a **bounce** if price moves k = 0.075·|leg| back toward B before moving k further past L.
- A bar that hits both counts as a fail, applied identically to all levels.
- Fib set: {0.382, 0.5, 0.618, 0.786}.
- Placebo 1: 2,000 draws of 4 levels, each U[0.33, 0.83] i.i.d. per draw, using the same legs.
- Placebo 2: the fixed non-Fib set {0.33, 0.45, 0.55, 0.70}.
- Statistic: bounce rate (bounces / touches) pooled across the 4 levels. One-sided p = share of placebo draws with a bounce rate ≥ Fib's.

**Test 2: where retracements end (clustering).** Using hindsight zigzag pivots (descriptive only, not tradable), depth = |B to C| / |A to B| for consecutive legs.
- For each Fib level f, count depths within ±0.02 of f versus the two adjacent bands [f-0.06, f-0.02) and (f+0.02, f+0.06]. With no effect, the middle band's expected share is 1/3.
- Pooled one-sided binomial test across the 4 levels.

**Test 3: time ratios.** For consecutive hindsight legs, ratio = duration(leg i+1) / duration(leg i), in bars.
- Hit = the ratio lies within ±7.5% (relative) of any of {0.618, 1.0, 1.618}.
- Null: 2,000 draws of 3 multiples, log-uniform on [0.4, 2.6]. One-sided p = share of null hit rates ≥ observed.
- Only legs of at least 3 bars count, to avoid integer-ratio artifacts.

**Test 4: tradable rule (long and short, symmetric).** After a confirmed leg, rest a limit order at the 0.618 retracement, in the trend direction (buy after an up leg, sell short after a down leg). Fill = first touch, as in Test 1.
- Stop: just beyond the 0.786 level (stop at r_stop = 0.786 + 0.02).
- Target: B, the prior swing extreme.
- Time stop: 3 times the leg duration, then exit at the close.
- If a bar hits both stop and target, assume the stop (conservative).
- Placebo: the same rule where the entry r is drawn per trade from U[0.45, 0.75] and the stop sits at r + 0.188 (the same distance as Fib). 2,000 draws.
- Fixed non-Fib comparisons: entry 0.55 (stop 0.738) and entry 0.70 (stop 0.888).
- Statistic: mean net return per trade (%). One-sided p = share of placebo means ≥ Fib's.
- Also reported: a t-test of the Fib net mean against 0.

**Costs.**
- Base case: 0.70% per round trip, built from a Kraken Pro Tier 3 maker entry (0.22%), a taker exit (0.38%), and ~0.10% slippage. Fees are from kraken.com/pro/fees, read 2026-12-03.
- High-cost case: 1.30% per round trip (Kraken Tier 1: 0.40% maker + 0.80% taker + 0.10% slippage).
- Zero-cost case, for reference.
- Coinbase Advanced retail fees are equal or higher (a third-party summary cites 0.50% maker / 0.90% taker at the US lowest tier, Sept 2026; not verified on Coinbase's own page, which requires login).

**Multiple comparisons.** The primary family is the 4 tests × 2 timeframes = 8 holdout p-values, pooled across assets and corrected with Holm-Bonferroni. Per-asset results are secondary and descriptive only.

**Success criterion (frozen).** "Phi works on crypto" requires a Holm-adjusted holdout p < 0.05 on Test 1 or Test 4, with the same sign as in train. For Test 4, the Fib net mean after base-case costs must also be > 0.

## 2. Data actually used

All times below are UTC (as stored by Coinbase). The last daily bar, 2026-12-04, is a partial day.

| tf | pair | bars | train | holdout |
|---|---|---|---|---|
| 1d | BTC-USD | 4,156 | 2015-07-20 → 2023-07-06 | 2023-07-07 → 2026-12-04 |
| 1d | ETH-USD | 3,853 | 2016-05-18 → 2023-10-05 | 2023-10-06 → 2026-12-04 |
| 1d | SOL-USD | 1,997 | 2021-06-17 → 2025-04-13 | 2025-04-14 → 2026-12-04 |
| 1h | BTC-USD | 69,461 | 2019-01-01 → 2024-07-18 21:00 | 2024-07-18 22:00 → 2026-12-04 04:00 |
| 1h | ETH-USD | 69,461 | 2019-01-01 → 2024-07-18 21:00 | 2024-07-18 22:00 → 2026-12-04 04:00 |
| 1h | SOL-USD | 48,293 | 2021-06-01 → 2025-04-09 12:00 | 2025-04-09 13:00 → 2026-12-04 04:00 |

Zigzag threshold chosen on train (pooled Fib-minus-placebo bounce rate, 500 draws):
- 1d: 10% +0.0009, 15% −0.0151, **20% +0.0085**, 25% −0.0129, 30% −0.0192. **X = 20%** was chosen.
- 1h: **3% +0.0006**, 5% +0.0001, 8% −0.0035. **X = 3%** was chosen.

Even in-sample, the best Fibonacci edge was under 1 percentage point.

## 3. Results (from my own run; files `batch-04-phi-test/results_summary.csv`, `results_per_asset.csv`, `results.json`)

### Primary: pooled BTC+ETH+SOL, HOLDOUT (the numbers that count)

| Test | 1d holdout (X=20%) | 1h holdout (X=3%) |
|---|---|---|
| **T1 bounce rate**, Fib {.382,.5,.618,.786} | 0.508 (63 touches) | 0.464 (2,083 touches) |
| T1, mean of 2,000 random level sets | 0.461 (95th pct 0.594) | 0.477 (95th pct 0.496) |
| T1, fixed non-Fib {.33,.45,.55,.70} | 0.434 | 0.481 |
| T1 p (raw) | 0.275 | 0.884 |
| **T2** share of retracement ends at Fib ±0.02 vs adjacent bands (expected 0.333) | 0.414 (n=81 retracements; 12 in-band of 29) | 0.350 (n=2,510; 286 of 818) |
| T2 p (raw, binomial) | 0.232 | 0.170 |
| **T3** duration-ratio hits at {0.618, 1, 1.618} ±7.5% | 0.135 (n=74 ratios) | 0.140 (n=2,000) |
| T3, random-multiple null mean | 0.131 | 0.127 |
| T3 p (raw) | 0.519 | 0.233 |
| **T4 rule**: buy/sell 0.618, stop 0.806, target prior swing | n=17 trades, win 29.4% | n=628 trades, win 26.8% |
| T4 gross mean per trade | +1.54% | −0.01% |
| T4 net, base cost 0.70% | **+0.84%** | **−0.71%** |
| T4 net, high cost 1.30% | +0.24% | −1.31% |
| T4 placebo (random entry 0.45–0.75, same stop distance), gross mean | −1.25% | −0.04% |
| T4 fixed non-Fib entry 0.55 / 0.70, gross mean | +0.96% / −4.61% | −0.05% / −0.03% |
| T4 p vs placebo (raw) | 0.180 | 0.367 |
| T4 p (net base mean > 0, one-sided t) | 0.434 | 1.000 |

**Holm-adjusted holdout p-values (8 primary tests): all = 1.00.**

Raw holdout p-values: 1d_T1 0.275, 1d_T2 0.232, 1d_T3 0.519, 1d_T4 0.180, 1h_T1 0.884, 1h_T2 0.170, 1h_T3 0.233, 1h_T4 0.367.

**Verdict against the frozen success criterion: FAIL.** No Fibonacci/phi effect is detectable after correction. On the 1h data, which has the large sample, the Fib bounce rate was *below* the random-level average in the holdout, and the 0.618 trade rule lost money after costs (−0.71% per trade, 628 trades).

### Train period (for comparison, same code)
- 1d: T1 Fib 0.475 vs null 0.469 (p=0.37); T2 0.350 (p=0.37); T3 0.148 vs 0.117 (p=0.12); T4 n=98, gross +1.90%, net-base +1.20%, placebo +1.39% (p=0.37).
- 1h: T1 0.453 vs 0.453 (p=0.38); T2 0.330 (p=0.68); T3 0.194 vs 0.144 (p=0.061); T4 n=2,160, gross −0.10%, net-base −0.80%, placebo −0.04% (p=0.90).

### Secondary: per asset, holdout (descriptive; no correction; small n)
| tf | pair | T1 Fib rate (touches) | T1 null | T1 p | T4 n | T4 gross | T4 net base | T4 placebo | T4 p |
|---|---|---|---|---|---|---|---|---|---|
| 1d | BTC | 0.600 (15) | 0.592 | 0.48 | 3 | +8.40% | +7.70% | +9.02% | 0.52 |
| 1d | ETH | 0.424 (33) | 0.428 | 0.49 | 9 | −4.94% | −5.64% | −6.87% | 0.31 |
| 1d | SOL | 0.600 (15) | 0.395 | 0.076 | 5 | +9.10% | +8.40% | −1.53% | 0.016 |
| 1h | BTC | 0.447 (512) | 0.477 | 0.95 | 154 | −0.04% | −0.74% | −0.11% | 0.33 |
| 1h | ETH | 0.461 (864) | 0.469 | 0.74 | 262 | +0.02% | −0.68% | −0.07% | 0.25 |
| 1h | SOL | 0.479 (707) | 0.483 | 0.57 | 212 | −0.03% | −0.73% | +0.05% | 0.73 |

The SOL daily T4 p=0.016 rests on **5 trades** and is one of 24+ uncorrected secondary comparisons. It is not evidence; treat it as noise unless it replicates.

Charts: `batch-04-phi-test/chart_holdout_1d.png`, `chart_holdout_1h.png`. Each has three panels: the T1 null distribution with the Fib marker, the histogram of retracement depths with Fib lines, and the T4 gross return by entry level.

## 4. Deviations from the pre-registration (disclosed)
1. **Bad-wick clipping (added after a data sanity check).** The first full run used raw Coinbase candles. A sanity check showed impossible daily ranges (e.g. a BTC daily high/low ratio of ~19,848×, flash-crash wicks such as ETH June 2017) and zero-duration zigzag legs.
   - I added a rule: a wick more than 50% beyond the candle body is set to the body edge. This clipped 1 BTC and 2 ETH daily bars and 0 hourly bars.
2. **Zigzag same-bar fix.** A reversal can no longer be confirmed on the same bar that set the extreme, because the order of high and low within a bar is unknown.
3. **First run had already finished.** It was not killed mid-run. It wrote a complete set of outputs in about 31 s (the same as a later unmodified rerun on this box; the first write-up's "about 31 s" was wrong). I had seen only its train X-selection printout (train Fib-minus-placebo values, all near zero or negative) before applying the two fixes. I had not opened the holdout outputs. Those outputs were moved to `batch-04-phi-test/superseded_run1_buggy_UNVIEWED/` and later opened by the Overseers. One fact the first write-up omitted: run 1's daily T3 holdout raw p was **0.019** (Holm 0.152), and the 1h T3 train p was 0.038. Neither is significant after Holm. The zigzag same-bar fix alone moves daily T3 from 0.019 to ~0.53, so T3 is sensitive to the pivot definition. Run 1 also used different X values (1d 10%, 1h 5%). After Holm, both runs are null on the frozen success criterion. The 1d T4 net sign flips between runs (n=47 vs n=17), which is why the daily sample is underpowered and should not be quoted as a direction.
4. **Base rates differ by depth.** Deeper levels mechanically have different touch and bounce base rates. That is why the primary comparison is against random level *sets* drawn over the same depth range, not against single levels.

## 5. Caveats (honest)
- **Daily holdout is small.** 63 touches, 81 retracements, 17 trades. It can't rule out a modest effect on daily crypto. The 1h holdout is large (2,083 touches, 628 trades) and shows nothing.
- **T3 null is not density-matched.** Duration ratios cluster near 1.0 naturally, so a fixed target at 1.0 has an easier job than random multiples spread over 0.4–2.6. This biases T3 *toward* Fib, and it still was not significant in the holdout. A better null would shuffle ratios or match density.
- **Only one zigzag definition, one bounce definition (k = 7.5% of the leg), and one rule** were tested. Other definitions could differ. The independent studies cited in `2026-12-03-phi-fibonacci-retracements.md` used different definitions and reached the same null conclusion.
- **Daily-bar fills are approximations.** Same-bar stop/target is resolved as a stop (conservative). Slippage at stops in fast crypto moves can exceed the 0.10% assumed.
- **Coinbase only.** Coinbase USD books differ slightly from Kraken and Binance; this test did not use Kraken data.
- **No phi spectral or "coherence" test.** D. Winter's specific FFT idea was not tested here; see `2026-12-03-phi-d-winter-golden-ratio-markets.md` for a test design.

## 6. Reproduce
```
cd <brain-root>/raw/research/batch-04-phi-test
python3 -m venv <brain-root>/.venv-phi && <brain-root>/.venv-phi/bin/pip install pandas numpy scipy matplotlib requests
<brain-root>/.venv-phi/bin/python fetch.py     # re-downloads candles (results will shift slightly as new bars arrive)
<brain-root>/.venv-phi/bin/python phi_test.py  # about 31 s; seed 20261203
```
File checksums of the exact data and code used: `batch-04-phi-test/checksums.md5`.


## 7. Pre-registration hashes and the team log rule

Team rule (applied here): before any test code runs, hash (sha256) and log every pre-registration, with a timestamp, in `<brain-root>/backtests/PREREG-LOG.md`. Never edit a hashed original; later changes go in dated amendment files, which are themselves hashed and logged before they are run.

| File | sha256 | When hashed (America/Denver) | Log status |
|---|---|---|---|
| `batch-04-phi-test/archive/prereg-v1.md` | `00670a2e6559201869bf61cd15bc06b3a1fa65f2e5edff8fc7e756777e2ad3a5` | 21:59 MST, after v1 results | **POST-HOC** as a standalone hashed file. Design text was written in section 1 of this note (claimed 21:43 MST, before any statistic); that clock time cannot be proved from file mtimes because the write-up was last saved after results. |
| `batch-04-phi-test/v2/prereg-v2.md` | `c24b25b27c93d5888aac8fb5fb9a0ff949c3842af3c4a2c7bf530eb88d8dfbe9` | 22:00:56 MST, **before** `phi_test_v2.py` was finalized (22:02:10) and **before** the v2 run (22:02–22:03 MST, 60.4 s) | **Not a post-hoc design.** The PREREG-LOG row itself was written at 22:06 MST, after the run, because the team rule arrived later. That delay is of the log row, not of the hash. File is `chmod a-w`. Do not edit it. |
| `batch-04-phi-test/v2/AMENDMENT-2026-12-03-sol-placeholders-and-partial-bar.md` | `ec4319fadcf5fbb88feb569cffcf24549ca1dd43b46bd56f2da091505d872e3a` | 22:06 MST, **before** the sensitivity run | Logged before the run. Does not edit `prereg-v2.md`. Frozen v2 results were left untouched. |
| `batch-04-phi-test/backtest-specs.md` | `32945505a4cd4d8437f337a5c6750ccd3f86bcc46d342f737b0e3634938c8ee3` | 22:06 MST | Specs only (round-number S/R; Winter FFT with Overseer 1's seven design fixes). Not run in this batch. |

Phi is closed for trading by all three Overseers. v2 and the amendment are evidence cleanup only.

## 8. v2 results (canonical X; Coinbase primary; conclusion unchanged)

v1 is frozen under `batch-04-phi-test/v1/`. v2 code is `batch-04-phi-test/v2/phi_test_v2.py`; results `v2/results.json`, `v2/results_summary.csv`, `v2/run.log` (elapsed **60.4 s**). Seed 20261203. Canonical swing threshold X was pre-specified at mid-grid, not train-optimized: **1d = 20%, 1h = 5%**. All other grid X values are descriptive. Long-only is the primary T4 rule (spot cannot short); long+short is secondary. Inference: Holm–Bonferroni over the eight canonical-X holdout tests (T1–T4 on 1d and 1h). Calendar-week block bootstrap, jointly across BTC/ETH/SOL, 2000 draws at the canonical X and 1000 on the rest of the grid, for 95% CIs. Train-originating outcome scans are censored at the train cut (embargo).

**Holm wording:** raw holdout p-values at the canonical X were **0.17–0.95**. Holm caps each of them at 1. That is a cap, not a measured p of 1. (v1's corresponding raw range was 0.17–0.88.)

Costs are reported **gross first**. Venue cases, verified on binance.us/fees on 2026-12-03:

- Gross (0).
- Binance.US Advanced Spot fees only: **0.02%** taker (0% maker) on all pairs other than Tier 0 BNB/USD. No volume requirement for the 0.02% taker rate. The 0.01% taker tier starts at $500M+ 30-day volume and is not assumed. The 5% BNB discount is not assumed. Not OCBS. NY/NC BitGo pricing may differ.
- Binance.US fees + **0.10% slippage** = 0.12%. The 0.10% slippage figure is an unsourced assumption, not a measured spread.
- Kraken Tier 3 (as in v1): 0.22% + 0.38% + 0.10% slippage = **0.70%**, which assumes $10K+ 30-day volume.
- Kraken Tier 1: **1.30%**.

### 8.1 Canonical holdout, Coinbase, frozen v2

| Test | 1d (X=20%) | 1h (X=5%) |
|---|---|---|
| T1 bounce rate vs placebo | 0.508 vs 0.462 (63 touches, 32 bounces). Block CI [0.35, 0.68]. Raw p=0.276. Non-Fib fixed levels 0.434 (53 touches). | 0.488 vs 0.504 (921 touches, 449 bounces) — Fib **below** placebo. Block CI [0.45, 0.53]. Raw p=0.947. |
| T2 retracement endpoints | share 0.414 vs 0.333 expected (81 retracements). Raw p=0.232. | share 0.349 vs 0.333 (955 retracements). Raw p=0.305. |
| T3 neighbour-matched time ratios | diff 0.0 (n=74). Raw p=0.536. The old v1-biased log-uniform test on the same swings is p=0.519. | diff +0.0019 (n=866). Raw p=0.375. v1-biased p=0.182. Hit at 1.0 only: 0.045. |
| T4 long-only (primary), **gross first** | n=9 (underpowered). Gross **+4.30%**. Fees 0.02% net +4.28%. Fees+slip 0.12% net +4.18%. Kraken 0.70% net +3.60%. vs placebo raw p=0.171. Gross block CI [−12.2, +20.4]%. | n=118. Gross **−0.016%**. Fees only −0.036%. Fees+slip 0.12% net **−0.136%**. Kraken 0.70% net −0.716%. vs placebo raw p=0.252. Gross block CI [−0.93, +0.96]%. |
| T4 long+short (secondary) | n=17. Gross +1.54%. vs placebo raw p=0.160. Same trade count and gross as v1's holdout T4. | n=265. Gross −0.21%. vs placebo raw p=0.522. |

Raw p-values entering Holm: 1d T1 0.276, T2 0.232, T3 0.536, T4 0.171; 1h T1 0.947, T2 0.305, T3 0.375, T4 0.252. **All Holm-adjusted values cap at 1.** The frozen success criterion (a Holm-significant holdout edge after costs) is not met. The conclusion did not change from v1.

The 1h −0.71%/trade headline from v1 is almost entirely the 0.70% cost assumption. On v2 long-only, gross is about **−0.02%**, and even the Binance.US 0.12% cost case is only −0.14%/trade, with a CI that includes zero.

Daily is underpowered. 9 long-only trades (17 long+short) and 63 T1 touches cannot reject a modest effect. The minimum detectable bounce effect is about **13 pp** (v2 1d T1 null 95th percentile is 0.60 vs a null mean of 0.46). The T4 long-only placebo 95th percentile is about +7.6% gross. Say "no evidence on daily," not "no edge on daily."

### 8.2 All grid X (descriptive; not in the Holm family)

No holdout T1 or T4 result at any grid X is significant after a family-style correction. The smallest uncorrected T4 long-only p is 1d X=15%, n=14, p=0.042 (amendment: p=0.037). That is descriptive noise in an underpowered daily cell, not a finding.

Hourly T1 is below placebo at every grid X (0.03 / 0.05 / 0.08). Hourly T4 long-only gross is near zero: −0.09%, −0.016%, +0.02% at those three X values in frozen v2 (amendment: −0.09%, −0.084%, +0.021%).

### 8.3 Kraken daily replication (720-bar cap; too short to inform)

Kraken public OHLC does not paginate past the last 720 candles (721 returned). Hourly Kraken coverage is only about 30 days and was not used. Canonical 1d X=20% holdout: 13 legs, 20 T1 touches, Fib rate 0.15 vs null 0.18, raw p=0.616; T4 long-only n=2. This is a venue check of the pipeline, not an independent powered test.

### 8.4 Amendment: drop flat zero-volume hourly bars and the partial last daily bar

Hashed and logged before the run (see section 7). Outputs only under `v2/amendment-2026-12-03-sol-placeholders/` (elapsed **54.4 s**). Frozen v2 files were not overwritten. Bars dropped: SOL 1h 413 flat zero-volume (382 of them before the first SOL daily bar on 2021-06-17, printed at 40.5); BTC 1h 18; ETH 1h 18; and the partial UTC daily bar 2026-12-04 on each of BTC, ETH, SOL (series now end 2026-12-03).

Canonical-X comparison to frozen v2:

| Cell | Frozen v2 | Amendment | Change |
|---|---|---|---|
| 1d T1 | 0.508 vs 0.462, 63 touches, p=0.276 | 0.508 vs 0.463, 63 touches, p=0.280 | essentially none (one partial daily bar) |
| 1d T4 long-only | n=9, gross +4.30%, p=0.171 | n=9, gross +4.30%, p=0.177 | none on the point estimate |
| 1h T1 | 0.488 vs 0.504, 921 touches, p=0.947 | 0.488 vs 0.505, 914 touches, p=0.944 | −7 touches |
| 1h T4 long-only | n=118, gross −0.016%, p=0.252, CI [−0.93, +0.96]% | n=117, gross **−0.084%**, p=0.318, CI [−0.98, +0.84]% | lost one trade; gross still near zero; CI still includes 0 |
| Holm (8 tests) | all cap at 1 | all cap at 1 | unchanged |

The 1h T4 gross moved from −0.016% to −0.084% after dropping the placeholder bars. That is still a near-zero gross, still negative, and still consistent with no edge once costs and the CI are considered. Holm still caps at 1. The amendment does not change the conclusion.

## 9. v2 changelog (what changed vs v1; why the conclusion did not)

1. Wick clipping and no same-bar confirmation, already in the reported v1 run, stay. Clipping hit only three 2017 **train** daily bars (BTC 2017-04-15 bad print; ETH 2017-06-21 GDAX flash crash; ETH 2017-04-15 large wick, the borderline case). No hourly clips. Holdout is unaffected.
2. T3 primary null is neighbour-matched, not log-uniform. The v1-biased statistic is still computed as a diagnostic. Overseer 2's density-matched-null caveat is restated in section 0 and in the time-cycles note.
3. T4 primary is long-only. Long+short is secondary.
4. Costs: gross first; Binance.US 0.02% and 0.12% cases; Kraken 0.70% and 1.30% kept as a comparison.
5. Canonical X is pre-specified mid-grid (1d 20%, 1h 5%), not the train-selected X (v1's train pick was seed-sensitive). All grid X are reported descriptively.
6. Calendar-week block bootstrap CIs, jointly across the three assets.
7. Train-originating scans censored at the train cut (embargo), closing a leakage path.
8. Limited Kraken daily replication (720-bar cap disclosed).
9. Immutable hashed pre-registration, with dated amendments only.
10. Data hygiene amendment: drop 413+18+18 flat zero-volume hourly bars and the partial last daily bar, without touching frozen v2.

None of these moved a Holm-adjusted holdout p off the cap of 1. Hourly, the powered sample, still shows no Fib edge (T1 slightly worse than placebo). Daily remains underpowered.

## 10. Reproduce v2 and the amendment

```
cd <brain-root>/raw/research/batch-04-phi-test/v2
<brain-root>/.venv-phi/bin/python phi_test_v2.py
# Frozen outputs already in this directory; do not overwrite them if you only need to read.

# Amendment (writes under amendment-2026-12-03-sol-placeholders/ only):
<brain-root>/.venv-phi/bin/python amendment-2026-12-03-sol-placeholders/run_amendment.py
```

Seed 20261203. Runtime on this box: v1 about 31 s; v2 60.4 s; amendment 54.4 s.
