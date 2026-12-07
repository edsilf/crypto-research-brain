# Overseer 1 verdict: Batch 04, Phi / golden ratio in markets

- Date: 2026-12-03 (review finished 21:57 MST)
- Reviewer: Crypto Overseer 1 (independent; no other overseer's verdict was read)
- Input: `raw/research/2026-12-03-batch-04-phi-golden-ratio.md`, the five `2026-12-03-phi-*.md` notes, `2026-12-03-phi-crypto-test.md`, `batch-04-phi-test/` (including `superseded_run1_buggy_UNVIEWED/`)
- Researcher files were not modified. My scratch work is in `<workspace>/overseer1-batch04/`; scripts and logs are copied to `reviews/overseer-1/batch-04-audit/`.

## Overall verdict: SHRINK

What is accepted: the negative finding. Fibonacci levels, phi time ratios and the hourly 0.618 rule show no edge over placebo levels on Coinbase BTC/ETH/SOL hourly data. I reproduced the numbers exactly and found no lookahead.

What is shrunk or blocked:
- The daily result is underpowered (63 touches, 17 trades). It is "no evidence", not "evidence of no effect".
- The "-0.71%/trade" headline is almost entirely the assumed 0.70% cost. The informative number is gross -0.012%/trade, about zero.
- Nothing in this batch may advance to paper trading or live use as an entry, exit or sizing signal. Winter's FFT "phi coherence" idea is untested, so it counts as REJECT for any trading use.

Under the risk limits, no item here earns a backtest-to-paper promotion. Nothing was loosened.

## Per-item verdicts

| Item | Researcher label | My verdict | What this means |
|---|---|---|---|
| D. Winter market material | hype | **REJECT** (hype label accepted) | No rule, sample or test. The page itself calls the theory untested. Vendor numbers are hypothetical and pre-cost. |
| Fibonacci retracements (literature) | weak | **ACCEPT the negative finding** | Batchelor & Ramyar (2006) and Tsinaslanidis et al. (2022) verified. Shanaev & Gibson (2022) is a positive, unreplicated SSRN preprint. No trading use. |
| Fibonacci time cycles | weak | **SHRINK to "untested"; REJECT for trading** | One bootstrap study (Dow, daily) plus our T3. T3 is biased toward Fib and uninformative (see below). Unknown = reject. |
| Elliott Wave | weak | **ACCEPT the negative finding; REJECT for trading** | Hulbert figures verified. Counts are subjective and unfalsifiable. |
| Round numbers / self-fulfilling levels | moderate | **SHRINK** to "moderate in FX 1996-2000; unknown in crypto" | Osler numbers verified. Not tested on crypto here. It is a research candidate only, with no trading use until a backtest passes. |
| Crypto test, hourly (BTC/ETH/SOL, Coinbase) | measured, null | **ACCEPT the negative finding** | Reproduces bit-for-bit. No lookahead found. It has power to see about +2 pp in bounce rate and about +0.14% gross per trade over placebo. |
| Crypto test, daily | "small sample" | **SHRINK**: no evidence either way | Needs about +13 pp (T1) or about +4.8 pp gross per trade (T4) to be seen. |
| Crypto test cost assumption (0.70% round trip) | n/a | **SHRINK**: wrong venue | Kraken-based. Binance.US is 0% maker / 0.02% taker. Conclusion unchanged (see Costs). |
| FFT "phi coherence" idea | untested | **REJECT for trading** (unknown); design is a usable starting point for research only after the fixes below | |

## Source checks

| Claim in notes | Check | Result |
|---|---|---|
| Osler 2000, FRBNY Econ Policy Review: 60.8% bounce at published levels vs 56.2% at arbitrary, 6 firms, 1996-Mar 1998, 10,000 arbitrary sets | Fetched PDF | **Verified.** Also "more than 70 percent end in 0, 96 percent end in 0 or 5" verified. Predictive power lasted at least 5 business days: verified. |
| Osler 2003, J. Finance 58(5) | Search + repec/JSTOR abstract | **Verified.** Pages 1791-1819, NatWest orders, 9,655 orders, Aug 1999-Apr 2000. Take-profits cluster at round numbers, stop-losses just beyond. The note's "Sept 2003" is the online date; the issue is October 2003 (trivial). |
| Batchelor & Ramyar, "Magic numbers in the Dow", Cass, Sept 2006 | Fetched PDF | **Verified.** DJIA, 22,194 trading days, Jan 1915-Jun 2003, block bootstrap. Abstract: "A few significant ratios appear, but no more than would be expected by chance". Note: it covers price and time ratios, and it is a working paper. |
| Tsinaslanidis, Guijarro & Voukelatos, ESWA 187 (2022) | Search; author PDF extract (DOI page needs JS) | **Existence, authors, journal and volume verified.** Data: Dow Jones, DAX and NASDAQ stocks, Jan 1968-Mar 2019. Finding verified: bounce no more likely at Fib than non-Fib zones, and the trading rule does not beat random zones. The long quote in the note ("standalone technical rule ... any other arbitrary selected price level") was not found in the text I could read. It is likely from the published abstract, so it is unverified verbatim. The note's "logistic regressions" was not confirmed. |
| Shanaev & Gibson, SSRN 4212430, Sept 2022 | Search | **Verified** as a positive preprint (levels 38.1% and 61.2% best; S&P 500 alpha). The "6.8%/yr" figure was not checked. Unreplicated, as stated. |
| Hulbert, Elliott Wave Financial Forecast (2000-Jan 2016) | Fetched hulbertratings.com | **Verified:** -5.40%/yr with -70.38% max drawdown (traders); +1.72%/yr with -3.41% (investors). |
| Winter, goldenmean.info/stockmkt | Fetched | Quote "THE PRINCIPLE OF THE GOLDEN MEAN IS THE ONLY PATH TO PREDICTABILITY IN THE STOCK MARKET" **verified.** "They use my work" and the Teemant "what is needed to test" passages verified. The note says the essay is "signed SPRING 96 from D. Winter". I could not find that signature in the fetched text; I only saw an embedded "1996" attribution to another author. The 1996 date is unconfirmed, minor. |
| FractalStockAnalysis.pdf | HTTP HEAD | Exists (2.8 MB, last-modified 2020-07-12). Content not reviewed. |
| FractalWave 2019 results: 315 trades, 174 W / 141 L = 55.2%, +$4,005, 5% stop, commissions excluded | Fetched | **Verified exactly.** |
| FractalWave "70% to 85% success rate" on /how-it-works/ | Fetched | **Not found** on the page as fetched. It may be in an image or another page. The note's contradiction between 55.2% and "70-85%" rests on this quote, so treat the contradiction as unverified. The 55.2% hypothetical, pre-commission figure stands on its own. |
| provyan.com: "11,123 retracements, 94 coins; 34% at 61.8% vs 33% expected; no level beat chance after 15 comparisons" | Fetched | Page says **11,139** retracements, not 11,123. The rest is verified. It is an unaudited vendor blog. |
| stoic.ai, ampeld.com, tickfloor.com figures | Not re-fetched | Unverified. They are labelled vendor blogs in the note. I give them no weight. |
| 3 clipped candles | Data inspection + search | BTC 2017-04-15 (low 0.06 vs open 1173), ETH 2017-04-15 (high 74.98 vs body 47-49), ETH 2017-06-21 (low 0.10 vs open 351). The ETH June 21 event is a documented GDAX flash crash (low $0.10; Coinbase's own post-mortem). I found no external record of the two April 15, 2017 prints, but a BTC low of $0.06 against $1,173 is a bad print. All three lie in the train period (holdout starts 2023). |

## Test audit

### Pre-registration vs file timestamps (partly unverifiable)
- Data fetched 21:39:34-21:42:17. Pre-reg stated as 21:43. First run outputs 21:44:32-21:44:54. `phi_test.py` last modified 21:45:13 (after run 1). Final outputs 21:45:26-21:45:52. `checksums.md5` written 21:47:10. The write-up file was last written 21:47:55.
- Data downloaded before the pre-reg was written is disclosed, and row counts only were checked. This is consistent with the timestamps.
- **The 21:43 timestamp cannot be proven.** The write-up was rewritten after the results, and the pre-reg text, run-1 code and run-1 write-up were not preserved separately. The checksum file post-dates the results, so it proves integrity of the final files, not the order of events.
- I did verify design vs code: grids, X selection on train only, k=7.5%, ±0.02/±0.06 bands, ±7.5% time ratios, 0.618 entry / 0.806 stop / target B / 3x leg-duration time stop, placebo ranges, costs, 70/30 split, Holm over 8 tests, and the success criterion all match the code.
- Seen before the fix: the researcher saw run 1's train-selection printout (train only, no holdout). This could not leak holdout information.
- Undisclosed small implementation details (not material): a level grid of 0.0025 for placebo draws; per-asset draws of 1,000 and 500; trades near the data end are dropped when the time-stop window is cut off; the `==` same-bar rule excludes legs where a new extreme and the first touch occur on the same bar.

### Reproduction: exact
- I copied the data and code (checksums OK) and ran `phi_test.py` with the researcher's venv. `results.json`, `results_summary.csv` and `results_per_asset.csv` were **byte-identical** to the researcher's. This includes the raw p-values (1d: T1 0.275, T2 0.232, T3 0.519, T4 0.180; 1h: T1 0.884, T2 0.170, T3 0.233, T4 0.367), all Holm-adjusted p = 1, and 628 trades at -0.7118% net.
- Write-up arithmetic checks out: 12/29 and 286/818 in-band, win rates 29.4% and 26.8%, and the high-cost figures.
- Note on "all Holm p = 1.00": the smallest raw p is 0.170, and 8 x 0.170 > 1. This is mechanical and says "nothing near significance", not "p exactly 1".

### Lookahead and leakage
- **Zigzag:** pivots are confirmed on the bar where price retraces X% from the running extreme, with `confirm_idx` = that bar. Levels are used only from the bar after confirmation. A reversal cannot be confirmed on the same bar as the extreme. No lookahead.
- **Eligibility:** a level already crossed between B and the confirmation bar is excluded. That uses only past data. The "new extreme before first touch" exclusion uses only bars up to the entry bar, so it is equivalent to cancelling the resting order. Not a lookahead.
- **T4 fills and exits:** the limit fills at first touch (optimistic if the queue is ignored, but symmetric across levels). Stop-and-target on the same bar resolve to the stop. The entry bar is checked for the stop only. No target credit on the entry bar. Conservative.
- **T2 and T3** use hindsight pivots by design (descriptive). Pre-registered as such.
- **Holdout:** the split is by confirmation bar. Train legs near the cut can have outcome scans reaching up to 400 bars into the holdout, and this feeds only the X selection from the grid. No holdout statistic uses train data, and X selection is by a train-only bounce edge that was less than 1 pp everywhere. Minor, and it cannot favour the null.
- **Placebo construction:** random level sets over [0.33, 0.83] (mean about 0.58, close to the Fib set's mean depth) on the same legs. The T4 placebo uses the same legs, entry drawn from [0.45, 0.75], and the same stop distance 0.188. It is paired at leg level, so it controls for depth-dependent base rates. Sound. The placebo p-value is conditional on the legs, which is the right question ("are Fib levels special among levels?"), but it does not express sampling uncertainty of the legs themselves.
- **Trade independence:** legs and trades overlap in time, and BTC/ETH/SOL are highly correlated, so the effective n is below 628. The placebo test is paired, so this matters less. The one-sided t-test of net > 0 assumes independence, but it is moot because the sign is negative.
- **Multiple testing:** Holm over 8 pre-registered holdout tests is correct. The success criterion (T1 or T4, same train sign, net > 0) is stricter than the family. Per-asset results are labelled descriptive, and the 5-trade SOL daily p = 0.016 is correctly dismissed.

### Does the test have power? (positive controls I ran)
Real-data null spreads (from `results.json`): 1h T1 null mean 0.477, 95th percentile 0.496, so about +1.9 pp is detectable. 1d T1 null mean 0.461, 95th percentile 0.594, so about +13 pp is needed. 1h T4 placebo gross mean -0.037%, 95th percentile +0.102%. 1d T4 placebo mean -1.25%, 95th percentile +3.53%.

Synthetic planted effect, using the researcher's own functions unchanged on 3 x 60,000 synthetic hourly bars (X = 3%, holdout 30%). Same code and pipeline:
| Planted effect | Result |
|---|---|
| No effect (q = 0) | T1 p = 0.114, T4 p = 0.178 (no detection, as expected) |
| Fib level holds with prob 0.10 / 0.25 / 0.50 (one-bar reflection) | T1 p = 0.234 / 0.089 / **0.005**. The bounce-rate lift was +1.8 / +2.3 / +6.4 pp over null. T1 sees about +4-6 pp lifts, not smaller ones. |
| 0.618 level launches a run to B with prob 0.05 / 0.10 / 0.20 | T4 p = 0.431 / 0.150 / **0.002**. Gross lift over placebo was +0.3% per trade at q = 0.20. T4 sees roughly +0.3% gross per trade over placebo on about 300 synthetic trades; the real 1h holdout has 628 trades. |
Conclusion: the 1h tests can detect an edge of a few percentage points in bounce rate or about +0.15-0.3% gross per trade. They cannot exclude smaller edges. Together with the real-data profile (the T4 gross by entry level is flat, about -0.15% to +0.07% across 0.45-0.75) this is not a bug-produced null. Placebo levels behave sensibly (mean gross about -0.04% = zero-edge minus friction). The daily tests have essentially no power.

### The 3 clipped candles and the zigzag fix
- **Clipping:** justified. Real data errors (one documented flash crash and bad prints). All three are in the train period. Clipping alone (my variant run, same-bar bug left in) changes the daily T3 holdout p by 0.007 and leaves T1/T4 conclusions the same. Negligible effect on the final answer. No hourly bars were clipped (checked; zero).
- **Same-bar zigzag fix:** justified. A reversal confirmed on the same bar that set the extreme depends on unknown intrabar order of high and low, and it produced zero-duration legs. It was made before any holdout output was seen.
- **Run-1 comparison:** I rebuilt run 1 by reverting only those two changes in the final code. It reproduced `superseded_run1_buggy_UNVIEWED/results.json` **exactly**. So there were no other undisclosed code changes between run 1 and the final run, and the run-1 output was not altered. Run 1 gives the same conclusion on the frozen success criterion:
  - Holdout raw p, run 1 vs final: 1d T1 0.651 vs 0.275; 1d T4 0.730 vs 0.180; 1h T1 0.597 vs 0.884; 1h T4 0.588 vs 0.367. All far from significant; Holm = 1 for T1 and T4 in both. T4 net at 0.70% cost was negative in both runs for both timeframes (1d holdout -0.68% vs +0.84% only because n = 47 vs 17 trades).
  - **One difference the write-up does not mention:** run 1's 1d T3 (time ratios) holdout raw p was **0.019** (Holm 0.152) and 1h train p 0.038. The final run has 1d T3 p = 0.519. The zigzag fix alone moves it (my variants: fix-only 0.528; clip-only 0.025). T3 is not in the success criterion and is not significant after Holm in either run. But it shows the time-ratio result is sensitive to the pivot definition, and this is a reason not to read T3 as either support or refutation.
  - X selection differed (run 1: 1d 10%, 1h 5%; final: 1d 20%, 1h 3%).

### T3 (time ratios) is uninformative
The null (log-uniform multiples over 0.4-2.6) is not density-matched, since duration ratios cluster near 1.0 (median ratio 1.0 in 1h). The researcher says this biases toward Fib. I checked hit rates at single multiples (+/-7.5%) on the final pivots, 1h holdout: 0.5 -> 3.8%, 0.618 -> 4.0%, 0.8 -> 5.0%, 1.0 -> 5.2%, 1.25 -> 4.7%, 1.618 -> 4.8%, 2.0 -> 4.2%. The hits follow the density around 1.0, and 0.618 is not special. So T3 is a "no phi effect visible" result, not a clean test.

### Costs: 0.70% round trip does not match Binance.US
- 0.70% was built from Kraken Pro Tier 3 maker 0.22% + taker 0.38% + 0.10% slippage. This is a Kraken fee schedule; the Coinbase retail comparison in the write-up is third-party and unverified.
- Binance.US: 0% maker / 0.02% taker on standard pairs, from 2026-04-22 (binance.us/fees and the company blog; taker 0.01% only at $500M+ monthly volume; 5% discount paying in BNB). I read the schedule, not the user's account tier, so the Owner's actual tier is unknown.
- Slippage on Binance.US books is unknown, so I use the researcher's 0.10% as a placeholder. Under that, a maker-entry/taker-exit round trip is about 0.12%, and hourly 0.618 gross -0.012% gives about -0.13% net per trade. Still negative. The daily +1.54% gross (17 trades) is indistinguishable from placebo (p = 0.18).
- Stop distance matters more than fees: the T4 stop is 0.188 of the leg. For a leg of about 3-5% at X = 3%, 1R is about 0.6-0.9% of price. A 0.70% round-trip cost is about 1R, so any strategy of this shape fails on cost alone. At Binance.US fees cost is about 0.15R. The result "no edge vs placebo" does not depend on cost.
- The data is Coinbase; Binance.US books differ. The conclusion is not venue-specific, but it was not tested on Binance.US data.

## FFT "phi coherence" (Winter): REJECT for trading; design notes for future research
Status: untested. Under the rules, unknown = reject for any trading use. The Researcher's design (rolling 128-bar window; flag when top-two spectral peak ratio is within 3% of 1.618, or successive swing amplitudes match; measure predictability; placebo ratio 1.3-2.0) is a reasonable skeleton. Fixes needed before it is sound:
1. Discrete ratios: with a 128-bar FFT the peak frequencies are integer bins, so achievable ratios are a coarse discrete set (5:8 = 1.6, 8:13 = 1.625, ...). The placebo must be hit-rate matched on the same discrete set (and use peak-picking identical to the flag), not a continuous 1.3-2.0 grid. This is the same density problem seen in T3.
2. Define "peak" frozen: smoothing, minimum prominence, and window taper. Returns are close to white noise, so the top two peaks of a raw periodogram are mostly random; test price level (detrended) and volume as Winter says, and state which is primary.
3. Rolling windows overlap, so flags are autocorrelated. Use non-overlapping windows or a block bootstrap, and count independent flags.
4. Freeze the outcome metric before running (for example sign accuracy or MSE of a fixed AR(p) forecast), with a no-change benchmark, a holdout, Holm over the primary family, and costs in any trading version.
5. The "successive swing amplitude ratio 1.618" branch overlaps what T2 already tested (retracement depth near 0.618 under a zigzag). Specify amplitude ratio (leg i+1 / leg i) separately and use the same matched-density placebo.
6. Pre-register with an immutable copy (hash before running), because the timestamp for batch 04's pre-registration could not be verified.
7. Power first: run a planted-effect control (as above) before reading real results.
Even if it passed, it would go to the standard path (backtest -> 30 days paper -> small size -> the Owner's approval). No entry is allowed from it now.

## Errors and issues found
1. Pre-registration timing is **unverifiable** from the files (write-up rewritten at 21:47:55; no preserved original; code last modified after run 1). Not evidence of wrongdoing; the code matches the stated design and my reconstruction of run 1 matches the archived run-1 output exactly.
2. Write-up says run 1's conclusion is unchanged; it omits that run-1 1d T3 holdout raw p = 0.019 (Holm 0.152) and 1h T3 train p = 0.038. Not significant after Holm, but should be disclosed.
3. The "-0.71% per trade" headline is cost-driven (gross -0.012%) and uses a Kraken-based 0.70%; Binance.US is 0% maker / 0.02% taker. Conclusion unchanged, but the headline overstates what the strategy loses.
4. T3 null is not density-matched, so T3 is not a clean test (disclosed by the Researcher; I confirm and quantify).
5. Daily holdout (63 touches, 81 retracements, 17 trades) has almost no power; the index line "no Fibonacci edge in ... daily" should read "no evidence on daily; underpowered".
6. FractalWave "70-85%" quote was not found on the cited page; the "contradiction with 55.2%" is unverified.
7. provyan.com retracement count: note says 11,123, page says 11,139.
8. Tsinaslanidis long quote not verified verbatim; "logistic regressions" not confirmed. Osler 2003 date "Sept" vs issue Oct 2003 (trivial).
9. Goldenmean.info "SPRING 96" signature not found in fetched text.
10. Index says "Fibonacci retracements, time cycles and Elliott Wave are weak in measured studies". More exact: tested negative for retracements (stocks, FX-adjacent, crypto), essentially untested for time zones, and Elliott is untestable as practiced (only forecaster track records are measured).
11. "Round numbers: moderate" overstates for crypto; the evidence is FX 1996-2000 and nothing in crypto was tested.

## Recommendations to the Researcher (no action required now)
- Correct the index and write-up for items 2, 3, 5 and 6-9 above.
- If the Owner wants a next step, round-number S/R on hourly BTC/ETH is the only candidate with a mechanism. Pre-register with an immutable hash, a matched-density placebo of non-round levels, Binance.US fees (0/0.02%) plus a measured spread/slippage, a holdout, and Holm; then stops and sizing under the risk limits (0.5% risk/trade, 1x, R:R >= 1.5, 2% daily stop, max 5 open, stop with every buy). Even a pass only unlocks 30 days of paper.

## Audit artefacts
`reviews/overseer-1/batch-04-audit/`: `power_check.py`, `power_check_t4.py` and logs, `phi_test_run1_reconstructed.py` and `run1_recon.log`, variant logs (`variant_clip_only.log`, `variant_zigzag_fix_only.log`), `rerun.log`.
