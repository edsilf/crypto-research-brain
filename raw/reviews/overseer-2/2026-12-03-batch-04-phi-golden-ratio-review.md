---
reviewer: Crypto Overseer 2
date: 2026-12-03
review_of: Batch 04 — phi / golden ratio in markets (Crypto Researcher, status draft-for-overseer-review)
inputs (all in <brain-root>/raw/research/):
  - 2026-12-03-batch-04-phi-golden-ratio.md (index)
  - 2026-12-03-phi-d-winter-golden-ratio-markets.md, phi-fibonacci-retracements, phi-fibonacci-time-cycles, phi-elliott-wave, phi-round-numbers-self-fulfilling
  - 2026-12-03-phi-crypto-test.md (pre-registration, results, deviations)
  - batch-04-phi-test/ (fetch.py, phi_test.py, data/, results*, run.log, charts, checksums.md5, superseded_run1_buggy_UNVIEWED/)
independence: verdict formed without reading any other overseer's review or transcript. Only overseer-2/ was read under reviews/.
tools: md5sum, full re-run of phi_test.py (python venv, scipy/pandas), my own variant runs and causality test (scripts and logs in overseer-2/batch-04-audit-scripts/), WebFetch/WebSearch/curl for sources.
times: America/Denver (MST, UTC-7) unless marked UTC.
---

# Overall verdict

**SHRINK (research only). Nothing in batch 04 moves toward trading.**

- Phi/Fibonacci levels, phi time ratios and the 0.618 trade rule: **REJECT as trading signals.** The Researcher's backtest reproduces exactly and is a valid null for the definitions it used. Its two post-pre-registration changes were legitimate and do not change the conclusion (run 1 is also null).
- D. Winter's market material: **REJECT as evidence** (essay, screenshots, vendor hypotheticals). His FFT "phi coherence" idea is untested.
- Round-number levels (Osler) are the only idea with a real, measured mechanism. **ACCEPT as background, SHRINK as a trading idea** until tested on crypto.
- Problems found are about documentation and framing, not about the result: the "pre-registered 21:43" timestamp cannot be verified, the headline cost (0.70%) is a Kraken assumption not the Owner's venue (Binance.US), "p = 1.00" is a Holm cap, and the time-ratio null is described in the wrong direction for 1h data.

# Per-idea verdict table

| # | Idea | Verdict | Main reason |
|---|---|---|---|
| 1 | D. Winter "golden mean = only path to predictability" (market essay, FractalStockAnalysis.pdf, FractalWave service) | **REJECT** (as evidence or signal) | Essay signed "SPRING 96" with no rule, sample or test; his programmer's note lists what would be needed "to determine if the theory is valid" (untested); chart screenshots 2009–2010; vendor results are hypothetical, commissions excluded, 55.2% win rate (174/315) vs "70% to 85%" banner. No independent test found. All verified on the live pages. |
| 1b | Winter's FFT "phi coherence" as a mechanical test | **SHRINK** (optional, low priority research; see recommendation) | Unfalsifiable as written; a mechanical version is possible but has high false-positive risk and a weak prior. |
| 2 | Fibonacci retracement levels as support/resistance or entry | **REJECT** (as a standalone signal) | Two rigorous studies negative (Batchelor & Ramyar 2006; Tsinaslanidis et al. 2022). One positive SSRN preprint, unreplicated, non-crypto, best levels were 38.1/61.2 not 38.2/61.8. Our test on BTC/ETH/SOL: no edge vs random levels. Fine to use as a descriptive ruler for stop-distance base rates, not as a reason to buy. |
| 3 | Fibonacci time cycles / time ratios (0.618, 1, 1.618) | **REJECT** | One rigorous test (Dow 1915–2003) null; the one positive paper is a visual match with no control. Our T3 failed after correction; see the 1h note in the audit. |
| 4 | Elliott Wave (Fibonacci wave ratios, counts) | **REJECT** (as a signal) | Ratio claim fails bootstrap (Batchelor & Ramyar); counts are subjective; audited newsletter timing records are poor. Not testable until counts are rule-based. |
| 5 | Round-number / published-level clustering (Osler) | **ACCEPT** (background mechanism, FX); **SHRINK** (for crypto trading) | Measured on FX: 60.8% bounce at published levels vs 56.2% at arbitrary levels, and real order clustering (Osler 2003). Effect is a few points, in 1-minute FX, not crypto. Needs its own pre-registered test; paper only. |
| 6 | Batch-04 crypto test (BTC/ETH/SOL, Coinbase) | **ACCEPT as a null result** for the stated definitions | Reproduced bit-for-bit; causal swing detector verified; Holm correct; placebos sound. Scope-limited (below). |

# Part B: backtest audit (reproduced)

## B1. Checksums and file timeline
- `md5sum -c checksums.md5`: all 7 files OK (6 data CSVs + phi_test.py).
- Timeline from file mtimes (MST):

| Time | File / event |
|---|---|
| 21:39:34 | fetch.py written |
| 21:39:38–21:42:17 | data CSVs written (last: SOL 1h) |
| **21:43** | pre-registration time claimed in the write-up |
| 21:44:32 / 21:44:54 | run 1 outputs (1d chart / all results) |
| 21:45:13 | phi_test.py (final version) saved |
| 21:45:23 | superseded_run1 folder moved |
| 21:45:26–21:45:52 | run 2 (final) outputs |
| 21:46:52 | the five notes |
| 21:47:10 | checksums.md5 |
| **21:47:55** | pre-registration document (phi-crypto-test.md) and index last modified |

- **Finding:** data finished downloading before 21:43 and no result file predates 21:43, which fits the claim. But the pre-registration is a section inside a document last edited at 21:47:55, after all results. The filesystem cannot confirm the 21:43 text was the text at 21:43, and the original (v1) phi_test.py was not kept, only run 1 outputs. I found no sign of tampering and the design in section 1 matches what the code does (X grid, 70/30 split, Fib set, placebo 1 and 2, T2 ±0.02 bands, T3 ±7.5%, T4 stop 0.806 / target B / 3× time stop, costs, Holm over 8, success rule). The claim is plausible but rests on the Researcher's word. **Fix:** save the pre-registration as its own file with a sha256 logged before any code runs, and keep every code version.
- Fixed before results in the code: hypotheses, metrics, 70/30 chronological split, placebo design (all in the pre-reg text and unchanged between runs). What was not fixed in advance: bad-wick clipping and the same-bar rule (see B3).
- The Researcher saw run 1's train-selection printout (which X won). That is a train-only statistic and the choice rule is mechanical, so I treat it as a small exposure, not a leak.

## B2. Re-run
- Copied code + data to a separate folder and ran `phi_test.py` unmodified (31 s on this box; the write-up says "~5 min"). **`results.json`, `results_summary.csv`, `results_per_asset.csv` and `run.log` are byte-identical to the Researcher's** (`cmp`).
- Confirmed headline numbers from my run:
  - Raw holdout p: 1d T1 0.275, T2 0.232, T3 0.519, T4 0.180; 1h T1 0.884, T2 0.170, T3 0.233, T4 0.367.
  - Holm over 8: all 1.0. Holm code is correct (step-down, running max, capped at 1). The smallest raw p is 0.170, and 0.170 × 8 = 1.36, so every adjusted value is capped at 1. **"All p = 1.00" is a cap, not a measured value.** Say "no holdout test had raw p below 0.17".
  - 1h T4 holdout: n = 628, gross −0.012%, net −0.712% at 0.70%, win rate 26.8%, one-sided p(net > 0) = 1.000. ✔ 1d T4: n = 17, gross +1.54%, net +0.84%, win 29.4%, p 0.434. ✔
  - Per-asset table, train table and X-selection numbers all match the write-up.

## B3. The two post-pre-registration changes
I built variants of the final code with each change switched on or off (`variant.py`) and compared with the unviewed run 1.

- **Check that run 1 = original code:** with both changes off, my run reproduces run 1's `run.log` numbers exactly (e.g. X = 0.1 / 0.05, 1d holdout T4 n = 47, 1h holdout n = 252). So run 1 is what the Researcher says it is, and the folder was not edited afterwards.
- **Same-bar zigzag fix: legitimate bug fix.** In run 1 a reversal could be confirmed on the bar that set the extreme. That produced zero-duration legs: 140/224/166 of the 1d legs (BTC/ETH/SOL at X = 0.10) and 132/260/360 of the 1h legs (X = 0.05). The intrabar order of high and low is unknown, so same-bar confirmation is not a causal rule. The fix is symmetric (applies to both directions, all levels, Fib and placebo), is mechanical, and changes the legs, not the test. It does change which X wins on train (0.10/0.05 → 0.20/0.03) and the leg counts, so it is the more consequential change. It could move results either way. It was found from leg structure, not from a Fib-versus-placebo gap.
- **Wick clipping: legitimate data fix, immaterial.** It clipped 3 daily bars, all in April–June 2017 (BTC 2017-04-15 low 0.06 vs open 1,173; ETH 2017-06-21 low 0.10 vs open 351, the known GDAX flash crash; ETH 2017-04-15 high 74.98 vs body 47–49). All three lie in the **train** period, so they cannot touch the holdout bars directly. The 50%-beyond-body rule is a round threshold chosen from the data defect, not tuned on outcomes. It could move results either way but only through the 2017 train legs and X selection. The one ETH 2017-04-15 bar (+53% high wick) is arguably borderline; I did not test removing it separately. The write-up says the BTC ratio was "~19,848×"; the data give 19,850 (trivial).
- **Run 1 also shows no edge.** Run 1: Holm-adjusted p all ≥ 0.15; 1d holdout T4 gross +0.02% (n = 47); 1h holdout T4 gross −0.23% (n = 252), net −0.93%. Variants: clip-off + fix-on and clip-on + fix-off are also null (all Holm = 1.0, except 1d T3 at 0.15–0.20 in the two variants without the same-bar fix). **Conclusion: the changes are immaterial to the conclusion.** The only nominal hit anywhere is 1d T3 holdout raw p 0.019–0.025 in buggy variants, which is not in the success criterion, does not survive Holm, and disappears with the fix.
- Applied blind? I cannot prove blindness (no immutable log), but the timeline is consistent with it: roughly 20–80 seconds between the end of run 1 and the final code, the stated trigger (impossible daily ranges, zero-duration legs) is verifiable in the data, and neither fix is a choice among Fib-favouring options.

## B4. Lookahead, placebo, costs, split
- **Lookahead in swing detection: none found.** A swing is confirmed only when the opposite move reaches X% on a later bar; entry scanning starts the bar after confirmation; the eligibility test uses bars up to confirmation only; the stop/target (0.806, B) and time stop (3× leg duration) use only information known at confirmation. I also ran a causality test: for each asset, timeframe and X (600 random prefix cut-offs), the zigzag run on the prefix equals the pivots with confirm index before the cut of the full-series run. **0 mismatches.** Median confirmation lag: 2–4 bars. Tests 2 and 3 use hindsight pivots (the write-up says so; descriptive only).
- **Train/holdout leakage: minor.** Split is chronological by confirmation bar. A train leg's bounce/trade window can run up to 400 + 3×duration bars past its confirmation, so some train legs near the cut use holdout bars for their outcome: at most 12–29 of ~100–170 daily train legs per asset and 17–45 of ~2,500–4,300 hourly train legs (upper bound, windows that could reach the cut). This touches only the X selection and train columns. The holdout never feeds back into frozen parameters otherwise. Immaterial.
- **Placebos.** T1: 2,000 draws of 4 levels from U[0.33, 0.83] on a 0.0025 grid, same legs, same eligibility; Fib mean 0.57 vs placebo mean 0.58. Sound; levels may repeat within a draw (minor). T4: entry r drawn per trade from U[0.45, 0.75] with the stop at r + 0.188 and the same target, so reward distance differs from Fib. That is fine for a gross-P&L comparison but not R-matched. T3: log-uniform multiples on [0.4, 2.6]; see B6.
- **X selection** maximises Fib minus placebo on train. That gives Fib its best in-sample chance (stated). Holdout across the whole grid, final code (my run): Fib bounce rate vs null: 1d −0.2 to +6.3 pp; 1h −1.6 to −1.7 pp; all raw p ≥ 0.21 (1d) and ≥ 0.87 (1h). So the result does not hinge on the selected X.
- **Cost model.** Subtracts 0.70% from every trade's gross %: Kraken Pro Tier 3 maker 0.22% + taker 0.38% + 0.10% slippage (verified on kraken.com/pro/fees: Tier 3 0.22%/0.38%; Tier 1 0.40%/0.80%). **The Owner trades on a spot venue (per owner), whose published fee page (read today) shows 0% maker and 0.02% taker on non-BNB pairs. The Researcher's venue is not the Owner's. It does not change the 1h result, because 1h gross is −0.01% per trade: at roughly 0.12% (0.02% taker + 0.10% slippage, my arithmetic) net would be about −0.13% per trade, still negative. Fills are optimistic (touch = fill, no queue) and stops fill at the stop price. Binance.US listing of the three pairs was not checked.
- **Why 1h is so cost-sensitive:** median 1h leg is about 5.4% (my calculation from the pivots), so the stop (0.188 × leg) is about 1% of price. A 0.70% round trip is about 0.7 R. The rule's nominal gross R:R is 0.618/0.188 = 3.3:1, which satisfies our ≥ 1.5, but at 1h the cost removes most of it.
- **Not modelled:** the 2% daily loss stop, the max-5-open cap, 0.5% risk sizing and overlapping trades across assets. The test measures single-trade expectancy only, which is acceptable for a null.
- **Data quality:** 6 files complete, no gaps or duplicates; ETH 2 and BTC 0 zero-volume daily bars; SOL 1h has 413 zero-volume flat bars, 382 of them before 2021-06-17 (before the first SOL daily bar). Harmless but should be dropped. The final daily bar (2026-12-04 UTC) is partial and the pre-registration text says data ran "to 2026-12-03".

## B5. Power and sample size
- 1h holdout: 2,083 touches, 628 trades. The 95th percentile of the placebo bounce rate is 0.496 vs null mean 0.477, so about +2 pp was detectable. Fib came in at 0.464. A real effect of that size would probably have shown. Gross placebo 95th percentile 0.10% per trade (n = 628).
- 1d holdout: 63 touches (95th percentile 0.594 vs mean 0.461, so only about +13 pp detectable), 81 retracements, **17 trades** (placebo 95th percentile +3.5% gross vs mean −1.2%). **Seventeen trades is far below our 100-trade bar.** The daily test cannot rule out a modest effect.
- One more thing from my grid check: in the 1d holdout the Fib rule's gross mean is positive at every X (+0.4% to +2.8%, n = 10–61, raw placebo p 0.06–0.50). Not significant, same legs overlap across X, and not part of the frozen criteria. I would not act on it, but it is the one place a longer sample (or other exchanges' data) could matter.

## B6. T3 (time ratios): the null description is wrong for 1h
The write-up says the log-uniform null biases T3 toward Fibonacci. I tested a density-matched null (three targets drawn from the observed ratios themselves). The 1h holdout hit rate (0.140) is then compared with a null mean of 0.103, not 0.127, giving raw p = 0.055 (train 0.028). The effect is driven by ratio ≈ 1.0 (equal durations): for phi-only targets {0.618, 1.618} p = 0.24 (holdout) and 0.23 (train); for 1.0 alone p = 0.077. On 1d, p = 0.55 (holdout, all three). This is exploratory (not pre-registered, not corrected), the holdout is not significant under the pre-registered null (0.233), and it concerns equal-duration legs, not phi. T3 is also not tradable. Verdict unchanged, but the caveat "biases toward Fib" should be removed or restated.

## B7. Scope limits and the FFT test
- One zigzag family, one bounce definition (k = 7.5% of leg), one trade rule, Coinbase data only (the Researcher's own caveats) — I agree. A null for one definition does not prove there is no edge anywhere. The burden stays on the claim, and independent studies and vendor tests with other definitions are also null (provyan: 11,139 retracements, 94 coins; ampeld: 47.6% vs 47.6%).
- **FFT "phi coherence" test: deprioritize.** It is not worth doing before the round-number test. The idea has no stated rule, the prior is poor, a spectral-peak-ratio detector will produce 1.618 hits by chance at a predictable rate, and D. Winter's own page says it needs data and walk-forward testing first. If done at all, it must be fully pre-specified, walk-forward only, with the random-ratio placebo (1.3–2.0), costs at Binance.US and a 100+ signal minimum. Cost to do: low (the Researcher's pipeline already exists); expected value: low.

# Part A: literature and source spot-check

| Source | Check | Result |
|---|---|---|
| goldenmean.info/stockmkt | fetched (curl + WebFetch) | Real. "SPRING 96 from D. Winter"; "THE PRINCIPLE OF THE GOLDEN MEAN IS THE ONLY PATH TO PREDICTABILITY IN THE STOCK MARKET"; "prechter, elliott wave theory.. they use my work". FractalStockAnalysis.pdf returns HTTP 200. ✔ |
| fractalwave.works/results-2019 | fetched | 315 trades, 174 winners / 141 losers, 55.2%; $4,005 on $1,000/trade; 5% stop; "Commissions are not included, neither is cost of Fractal Wave subscription". ✔ |
| fractalwave.works "70% to 85%" | curl text | Banner reads "Testing for past results averaged 70% to 85% success rate!" on how-it-works; the home page says "up to 70%". ✔ Internally inconsistent vendor claims. |
| Batchelor & Ramyar (2006) | City Research Online abstract and text | Real; DJIA 22,194 days Jan 1915–Jun 2003; block bootstrap; "A few significant ratios appear, but no more than would be expected by chance". ✔ Tests duration ratios too. Working paper (peer-review status not confirmed, as the Researcher says). |
| Tsinaslanidis, Guijarro & Voukelatos | abstract via UPV repository | Real; *Expert Systems with Applications* 187 (2022); Dow, DAX, NASDAQ stocks 1968–2019; "equally likely to bounce on Fibonacci levels as … non-Fibonacci"; trading rule fails to beat random zones. ✔ (Researcher says "three equity markets" correctly.) |
| Shanaev & Gibson (SSRN 4212430, Sept 2022) | SSRN abstract | Real; positive on indices/FX with 0, 38.1, 50, 61.2, 100% best; S&P 500 long/short alpha. ✔ Not crypto, unreplicated. **Number conflict:** Researcher quotes 6.8%/yr (paperswithbacktest); Quantpedia lists "indicative performance 37.35%" for the same 2012–2021 backtest. Do not quote either as a result. A second SSRN version (4215708) exists. |
| Osler (2000) FRBNY EPR | PDF text | 60.8% vs 56.2%; "More than 70 percent … end in 0, and a full 96 percent end in either 0 or 5"; 10,000 arbitrary-level sets; lasts at least five business days. ✔ |
| Osler (2003) *J Finance* 58(5) | abstract and RePEc | Real; DOI 10.1111/1540-6261.00588; 9,655 orders, $55B+, Aug 1999–Apr 2000, three currency pairs; take-profit clusters at round numbers, stop-loss just beyond. ✔ |
| Hulbert timing study | fetched | *Elliott Wave Financial Forecast*: −5.40%/yr (short on sell), −70.38% max loss; +1.72%/yr cash-on-sell, −3.41%. ✔ Note: this is *The Elliott Wave Financial Forecast* (Elliott Wave International), not the *Elliott Wave Theorist*; the index says "Prechter's audited timing record", which is loose. Many other newsletters also had weak results over 2000–2016; EW is not uniquely worst here. Excludes commissions. |
| Hulbert, AAII Journal 1999 | search snippet | *Elliott Wave Theorist*: 10.7%/yr, 47.0% annual risk, risk-adjusted 90.6 vs 100. ✔ |
| JMI 2022 (Khan, Rehman, Saif) | publisher page and abstract | Real, Vol 9(3), pp. 299–310 (issue "October 2022", published 2022-12-20/22). Abstract: "striking similarity" using MetaStock; no random control. ✔ matches the Researcher's description. (The doi.org link returned 404 to the fetch tool but resolves in search.) |
| provyan.com | fetched | 11,139 retracements, 94 coins, daily since 2017; 61.8%: 34% vs 33% expected; corrected for 15 comparisons. File says 11,123 (page has since updated). ✔ Unaudited blog, and the site sells signals. |
| stoic.ai | fetched | 443 vs 426 touches; 66 vs 85 held; 15% vs 20%; 105 BTC swings. ✔ Vendor blog with a product to sell. |
| ampeld.com | fetched | 22,400 swings, 26 markets, 47.6% vs 47.6%. ✔ Vendor blog. |
| tickfloor.com | fetched | −66.6 pts/yr vs benchmark, 18 pairs, 2017–2025, 945 trades, 0.10–0.17% per side. ✔ But the rule as implemented is long-only on a 50-day window, the stop was not implemented, and the benchmark is a no-cost equal-weight long; weak as evidence either way. |
| ResearchGate 2026 EW "retrospective review" | not fetched | Unverified; the Researcher already labels it as a claim. |

Not evidence and not treated as such: paid signals (FractalWave), chart screenshots (FractalStockAnalysis.pdf), "Prechter uses my work" assertion.

# Measured vs claimed vs simulated

| Item | Class |
|---|---|
| Batchelor & Ramyar, Tsinaslanidis et al., Osler 2000/2003, Hulbert audits | Measured (independent; EW newsletter figures exclude commissions) |
| Shanaev & Gibson | Measured but preprint, non-crypto, unreplicated, numbers disputed |
| provyan, ampeld, stoic.ai, tickfloor | Vendor-run measurements, unaudited, directionally consistent with each other and with our test |
| Batch-04 backtest | Measured, reproduced; null; scope-limited |
| FractalWave results, "70–85%" | Simulated/claim, pre-cost, vendor |
| Winter essay and screenshots | Claim / screenshot |

# Risk-limit mapping (limits can only tighten)

- Nothing here yields a rule to trade, so no position is allowed on any batch-04 idea. Limits stay at: 0.5% risk per trade, 1× exposure, R:R ≥ 1.5, 2% daily loss stop, max 5 open, stop with every buy.
- Fibonacci levels may be used only as a descriptive ruler for stop distance. The Researcher's own base rates (provyan, ampeld: most pullbacks go beyond 61.8%) say a stop just beyond a Fib level is hit often.
- Path to live for anything later: backtest → 30 days paper → small size → the Owner's approval. The Owner trades manually on a spot venue (per owner); the signal must be executable by hand at his fee level, and the cost case must use Binance.US as well as the Kraken stress case.
- Success bar before any idea advances: pre-registered spec (saved immutably), Holm-adjusted p < 0.05 on a holdout, net positive after Binance.US and stressed costs, 100+ trades, t > 3, more than one regime.

# Fixes for the Researcher
1. Store the pre-registration as a separate file with a hash taken before code runs; keep every code version (v1 was lost, only its outputs were kept).
2. Replace "all Holm-adjusted p = 1.00" with "raw holdout p from 0.17 to 0.88; Holm caps all at 1".
3. Report gross per trade first and add a Binance.US cost case (0%/0.02% fees + slippage) next to the Kraken 0.70% case; do not present −0.71% as the rule's loss without noting 1h gross ≈ 0.
4. Restate the T3 null caveat (density-matched null is not harsher; 1h holdout raw p ≈ 0.055, driven by ratio ≈ 1.0, phi-only p ≈ 0.24).
5. Disclose and drop the 413 SOL placeholder hourly bars; trim or flag the partial final daily bar; fix the "~5 min" runtime (31 s) and "to 2026-12-03" wording.
6. Say clipping affected only the three 2017 train bars; list those dates and note the ETH 2017-04-15 bar as borderline.
7. Fix attribution: the Hulbert −5.40% figure is *The Elliott Wave Financial Forecast*, not Prechter personally; do not quote Shanaev & Gibson's 6.8% without noting the 37.35% figure elsewhere.
8. State that the 17-trade daily holdout is underpowered (95th percentile placebo +3.5% gross) and that a daily holdout cannot reject a modest effect.

# Open questions
1. Is a second data source (Kraken OHLC, as the Researcher proposes) worth it for the daily timeframe? It would help the 17-trade problem only if it is genuinely independent (Coinbase and Kraken share the same market history).
2. Which of BTC/ETH/SOL USD pairs are listed on Binance.US, and with what spread? Not checked.
3. Can the round-number test (Osler mechanism) be pre-specified on hourly BTC/ETH with the same pipeline, with levels fixed before data is opened?
4. Does the Researcher still have the v1 phi_test.py or a record of the sanity-check output that triggered the fixes?

# Short note for Lead Brain (CFO)
The golden-ratio ideas don't hold up. D. Winter's market material is an essay, screenshots and a paid service whose own hypothetical numbers contradict each other. Our own test on Coinbase BTC/ETH/SOL found Fibonacci levels do no better than random levels, and I re-ran it and got identical numbers. The two late code changes were legitimate fixes and the first, buggy run also shows nothing. The rule's 1h loss after costs is mostly costs: before costs it earns about zero. The daily sample (17 trades) is too small to prove anything either way. Nothing here goes toward trading. One cheap follow-up is worth doing: a pre-registered round-number level test, on paper only.
