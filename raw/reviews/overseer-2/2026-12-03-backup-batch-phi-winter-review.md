---
reviewer: Crypto Overseer 2
date: 2026-12-03
review_of: Backup batch — D. Winter phi/golden-ratio deep dive (Backup Crypto Researcher, status backup draft-for-overseer-review)
inputs (all in <brain-root>/raw/research/):
  - 2026-12-03-backup-batch-phi-winter.md (index)
  - 2026-12-03-backup-phi-winter-primary-sources.md, -fractalwave-forecast-2013-2015.md, -physics-basis.md, -harmonic-pilot-test.md
  - backup-phi-winter-pilot/ (PREREG.md, README.md, pilot.py, phi_v2.py, results*.json, run*.log, trades_*.csv)
independence: verdict formed without reading any other overseer's review or transcript. Only overseer-2/ was read under reviews/. (I did read batch 04's research files and my own batch-04 review for the cross-check.)
tools: full re-run of the pilot code (pilot.py, phi_v2.py), my own checks (scripts and outputs in overseer-2/backup-phi-winter-audit-scripts/), curl/WebFetch/WebSearch on sources, Wayback availability API.
times: America/Denver (MST, UTC-7) unless marked UTC.
---

# Overall verdict

**SHRINK (research only). Nothing here moves toward trading.**

- Winter's market claims (essay, "19 of 20", hypothetical EURUSD curves, 2014 investor pitch, physics): **REJECT as evidence.** The Backup Researcher's source work is accurate on every item I re-checked and adds real detail beyond batch 04.
- The pilot **reproduces exactly**, no lookahead in the FFT fit, and the "no edge" conclusion is the right call. But **the pilot is a weaker test than the write-up implies**: the rule is nearly degenerate (16 of 17 holdout trades and 38 of 40 train trades hit the 50-day horizon cap; the "dominant cycle" sits at the edge of the period band), the random-direction placebo has no drift and hides that an always-long position beat the rule, the rule has no stop and shorts on spot, and n = 17 is far below our 100-trade bar. So the null does not clear the method; it fails to support it.
- The phi-ratio filter matching placebo (46.5% of placebos as good or better) reproduces. It is also mostly an FFT-bin artifact, as the Researcher says.
- Documentation issues (below) do not change the verdicts: the "21:56" deviation time is later than the output it supposedly preceded, and the pre-registration is not immutably timestamped.

# Per-idea verdict table

| # | Idea / claim | Verdict | Main reason |
|---|---|---|---|
| 1 | Winter's market method as "licensed software" backed by "19 of 20" picks | **REJECT** (as evidence) | Verified: fractalstock2.pdf says "500 stocks were analyzed - the top 20 … were called predictable … 19 of the 20 Predictions made- appear to have very usefully shown the correct investment." Top 20 chosen from 500 after the fact; no list, dates, returns or costs. PDF has 81 pages, created 2020-07-12. |
| 2 | Hypothetical EURUSD 5-min equity curves 2008–2013 and 2013 demo | **REJECT** (not evidence) | Verified on the Wayback 2014-11-22 capture: "We are 80% there … looking for investor(s)". Vendor hypotheticals, no capital, size or costs stated; the 2013 demo overlaps the "walk-forward" window. No live or audited record. |
| 3 | The method is a Fourier dominant-cycle forecaster (MOU 2011; 2014 video) | **ACCEPT** (as a description of what is claimed) | MOU text verified live: (a) spectrum of price and volume over varying windows, (b) "critical threshold" harmonics, (c) non-power-of-2 ratios "like golden mean ratio", (d) inverse FFT "overlaid in phase", (e) the theory; "the mathematic details will remain secret". So **no test can be called "Winter's method"**; any test is a mechanical reading. |
| 4 | Cycle rule on crypto (pilot): 200-day FFT, top-3 harmonics, trade forecast direction | **REJECT** as a signal (burden on the claim); **SHRINK** if anyone wants a repaired test (see Fixes) | Pilot null is reproduced but weak: degenerate horizon, no stop, no drift-matched baseline, n = 17. Not enough to say "no edge anywhere". |
| 5 | Phi-between-harmonics filter | **REJECT** | Holdout hit rate 0.404 vs placebo mean 0.394; 46.5% of 43 placebo ratios as good or better (train 25.6%). Integer FFT-bin ratios (3/2 on 2,232 of 3,956 BTC days) dominate raw ratios; the repaired peak method still shows nothing. |
| 6 | Physics basis (Planck × phi^N, "phase conjugation", Steorn, "9.8/10 by grok4") | **REJECT** | Arithmetic reproduces (0.28254, 0.45716, 0.73969 Å for N = 116–118) and Bohr radius sits at N = 117.30; any length is within √phi of some phi power. Not needed to test the market rule. |
| 7 | Backup pilot as a piece of evidence | **ACCEPT as a weak, reproducible null** | See audit. |

# Part B: audit of the pilot

## B1. Reproduction
- Copied pilot.py, phi_v2.py and batch 04's Coinbase CSVs into a separate folder and ran both scripts unmodified. **`results.json`, `run.log` and all three `trades_*.csv` are byte-identical to the Researcher's; `results_phi_v2.json` is identical too.** Runtime about 2 s each (fixed seed 42).
- Headline numbers confirmed: pooled holdout n = 17, hit 0.471, gross +3.15%, net +2.45% at 0.70%, t = 0.49, placebo-A p = 0.259; BTC 10 trades (−0.92% gross), ETH 5 (+12.86%), SOL 2 (−0.77%); train n = 40, gross −2.96%, net −3.66%, placebo p = 0.66. Phi v2: holdout 0.404 vs 0.394, share of placebos ≥ phi 0.465; train 0.555 vs 0.504, 0.256.
- "Driven by 5 ETH trades": confirmed. Excluding ETH, the other 12 holdout trades have gross −0.90% and net −1.60%. Leave-one-out gross means range +0.27% to +5.49%, so the positive sign is fragile. One-sided t-test p for net > 0 is **0.316**. Bootstrap 95% interval for the holdout gross mean (5,000 resamples, my run): **−6.2% to +12.6%**.

## B2. Lookahead in the FFT fit
- **None found.** Each day t uses only `lc[t-199 : t+1]` (the last 200 closes). The forecast phases come from that same window (`F0`, phase referenced to the last bar) and extend forward; the forward return (`fut`) is used only for scoring. I checked causality directly: forecasts computed on a prefix of the data equal those computed on the full series (40 random days each on BTC and ETH, 0 mismatches). There is no refit on future data; the model is refit every day on the past window.
- Threshold q = 80th percentile of S over the train period, no return data (as stated). For **train** rows q is computed with later train days (in-sample), which is mildly non-causal but only affects the train column. The holdout uses the frozen q.
- Train/holdout by entry date: a trade near the cut can exit up to 50 days into the holdout, and the non-overlap rule runs across the cut. Immaterial.
- Phi v2: ratio computed from the same past window; scored on forward returns. Clean.

## B3. Placebos
- **Placebo A (random direction, 2,000 draws)** tests direction skill only, with the same days and horizons. It has near-zero drift by construction (holdout mean −0.16%). Crypto trended up in this sample, so it hides the baseline: **always-long on the same entries gives +5.97% gross in the holdout (vs +3.15% for the rule) and +22.1% in train (vs −2.96% for the rule).** The rule is worse than simply being long in both periods. A drift-matched baseline (always-long, long-only, 50-day momentum) belongs next to the random-direction placebo. Direction agrees with 50-day momentum on only 35% of holdout trades.
- No placebo on **which days are flagged** (random days with the same count and spacing). So the claim "coherent windows forecast better" rests only on the overlapping descriptive hit rates, which the Researcher says flip sign across assets and periods; I agree.
- **Phi v2 placebos:** 43 target ratios spaced 0.0143 apart over [1.30, 2.00], each with a ±3% window (about ±0.05 at 1.6), so neighbouring windows overlap heavily and the 43 placebos are not independent. The "46.5%" is a rank among correlated placebos; treat it as coarse. Hit rates use overlapping days (166 holdout days is perhaps a handful of independent episodes). Both choices make a significant result harder to read, not easier, but the null is robust to them.
- Phi v2 deviation: "flag instead" in PREREG item 9 was meant as a trade rule; v2 scores hit rate on all days instead. Disclosed in the table of what was run; fine.

## B4. The rule is nearly degenerate
- **Horizon cap.** H = round(P/2) clipped to 5–50 days. **16 of 17 holdout trades (94%) and 38 of 40 train trades (95%) have H = 50**; none has H = 5. The dominant period P for holdout trades has median 100 days, min 66.7, max 100 (the upper edge of the 10–100 day band). With a 200-day window, a 100-day "cycle" is bin k = 2, which a red-noise price series fills with trend leakage after only a linear detrend. So the rule is effectively "hold 50 days in the direction of a very-low-frequency fit", not a half-cycle rule. That is not what Winter describes (3, 6, 9, 12-month windows, first–third harmonics, exit from cycle length).
- **Direction mix.** Holdout: 10 long, 7 short; train: 18 long, 22 short. Long-only holdout gross mean is +7.75% (n = 10); short-only −3.42% (n = 7). Not significant, but it shows the average is mostly a long-bias effect.
- **Risk.** No stop. Worst train trade −136.4% gross (a short on an asset that more than doubled in 50 days); worst holdout trade −34.2%. Std of holdout trades 20.7%, median −0.46%. This breaks our limits as written: stop with every buy, 0.5% risk per trade (needs a stop distance to size), and a short is not executable by the Owner on Binance.US spot at 1× (margin/futures not covered by our limits).
- **Costs.** Same Kraken-based 0.70% as batch 04. The Owner trades on a spot venue (per owner), which publishes 0% maker / 0.02% taker on non-BNB pairs (page read today; fee levels change). For 50-day holds with a 20% standard deviation, cost is not the issue. The sample is.

## B5. Holdout, costs, sample size
- Split is a chronological 70/30 per asset; the holdout windows are the **same dates as batch 04** (BTC from 2023-07-07, ETH 2023-10-06, SOL 2025-04-14), so the two efforts are not independent confirmations.
- **n = 17 is far below our 100-trade bar** and below the pilot's own n ≥ 30 criterion, so the frozen success rule could not have been met whatever the returns. With holdout std 20.7% and n = 17, the standard error is about 5.0%; the smallest per-trade mean detectable at one-sided 5% with 80% power is about 12.5% gross (my arithmetic, 2.49 × SE). At n = 100 and the same spread, about 5.1%. The pilot could not have seen an edge of a plausible size.
- Pre-registration check: the five hypotheses and criteria in PREREG.md match the code (200-day window, band 10–100, S = top-3 share, q at 80th train percentile, H clip 5–50, no overlap, costs 0/0.70/1.30, placebo A with 2,000 draws, success rule).

## B6. Timestamps
| Time (MST) | File / event |
|---|---|
| 21:52 | PREREG written (claimed) |
| 21:53:10 / 21:53:13 | pilot.py / first-run outputs |
| 21:53:41 / 21:53:44 | phi_v2.py / **phi v2 results written** |
| 21:56 | "Deviation 1 added … before looking at any phi-variant return statistic" (claimed) |
| 21:57:50 | PREREG.md, README.md and the pilot write-up last modified |
- **The deviation is time-stamped 21:56, but phi v2 had already run and written its results at 21:53:44.** Deviation 1 therefore was documented after the v2 outputs existed. In its favour: the first version had phi_n = 0 (no hit statistic existed to look at), so the v2 redesign could not have been steered by a result, and v2's placebo design is unchanged. Still, "before looking" cannot be supported, and no immutable copy of PREREG exists (file edited at 21:57:50, after everything). Impact on the verdict: none (v2 is also null). **Fix:** hash the pre-registration into a separate log before running code; do not back-date.

# Part A: source spot-check

| Source / claim | Check | Result |
|---|---|---|
| goldenmean.info/stockmkt/fractalpathMOU.html | live fetch (200) | Text matches the Researcher's five components, licensing / "commission on gains", and "the mathematic details will remain secret". ✔ (Date 2011-01-17 comes from a Wayback directory listing; not re-verified.) |
| fractalstock2.pdf "19 of the 20" | live PDF, pdftotext | Real; 81 pages; created 2020-07-12; "500 stocks were analyzed - the top 20 …"; "200 days of stock value were analyzed"; "proprietary determined range of total power". ✔ |
| goldenmean.info/stockmkt/stockmkt.html | headers | Server `last-modified` 2008-09-25, as the Researcher says. ✔ |
| fractalwaveforecast.com (Wayback 2014-11-22) | availability API + snapshot | Capture exists; text has "We are 80% there, based on 2-3 years work and considerable investment and testing. We looking for investor(s) …" and "Fourier analysis is used to determine a range of possible cycles … Alpha Cycle". ✔ I did not see "hypothetical" on the main page text (the Researcher cites it from the Sample Trades page; not re-checked). I did not find "Roger Green" on the home page capture either (contact attribution not re-verified). |
| fractaleconomics.net "Update Dec 20, 2016 – BITCOIN" | live fetch | Real. Text: bitcoin "is a more efficient way to share", about governments; no price claim. ✔ |
| 2014 video VobGOe-RHqg transcript ("golden/phi/Fibonacci never said") | not re-fetched | Not verified by me. Researcher states the transcript is auto-caption quality. |
| Sites "returning HTTP 500" | curl from this box | **danwinter.com/factfind.html, depoexcerpts.html and fractalwaveforecast.com failed to connect (no HTTP status at all) from my box**; the Researcher saw HTTP 500. Either way, unreachable; the Researcher's choice not to quote them stands. Wording should read "unreachable (HTTP 500 / no response)". |
| Planck × phi^N arithmetic | recomputed | 0.28254 / 0.45716 / 0.73969 Å for N = 116 / 117 / 118; Bohr 0.529177 Å at N = 117.304. ✔ |
| Steorn jury, 2009 | Gizmodo page (200) | Real, June 23, 2009; "unanimously unconvinced". Note Gizmodo calls it a "hand-selected 'jury'" convened by Steorn itself, so "independent" is loose; the unanimous outcome is accurate. |
| Novella, NeuroLogica, 2019 | fetched | Page loads and is dated 2019; "time cube redux" phrase not re-checked in the text. Opinion piece. |
| Tenen v. Winter (1998) | not re-fetched | Not verified. Researcher correctly declines to quote the unreachable findings page. |
| Reddit r/askmath 2019, DoseNation | not fetched | Not verified; both are low-weight opinion sources anyway. |
| "19 of 20" as cherry-picked hit count; "no independent test found" | consistent with my own batch-04 searches | ✔ |
| Researcher's claim of no Winter crypto price claims | consistent | ✔ (only the 2016 money/governments paragraph). |

Not evidence and not treated as such: the FractalWave and Fractal Pathways curves, chart screenshots, the film *Pi*, the "9.8 out of 10 by grok4" rating.

# Cross-check: batch 04 vs backup

**Where they agree**
- Winter's market material is hype: no rule that can be falsified as published, no sample, no independent test. Both land at "claim / screenshot / simulated".
- No edge on Coinbase BTC/ETH/SOL. Both are null on phi-specific parts (batch 04: levels, retracement depth, swing-duration ratios; backup: spectral peak ratios).
- Same data (batch 04's CSVs), same 70/30 split, same 0.70% cost, so both inherit the same holdout dates and the same Kraken-not-Binance.US cost caveat.
- Both daily holdouts are 17 trades and both are underpowered; both daily holdout means happen to be positive (batch 04 rule +0.84% net; backup rule +2.45% net), and both are not significant. Same n is a coincidence of different rules. The shared 2023–2026 holdout window had strong crypto drift (the backup's always-long gross is +5.97% on its entries). Do not read either as a hint of skill.
- Both flag integer-ratio artifacts: batch 04's 1h duration-ratio hit rate is driven by ratio ≈ 1.0 (my batch-04 audit), the backup's by FFT-bin ratios (3/2).

**Where they differ or conflict**
- Batch 04 says Winter gives "no stated trading rule". The backup shows a partial one (2011 MOU, 2014 video). The backup supersedes batch 04 on that point (with the caveat that the exact math is secret). Backup also corrects the Teemant "untested" note to about 2011-01-05 (batch 04 said "after 2008").
- Batch 04's index recommended the FFT test "if the Owner wants more". The backup ran it; my verdict is that its design is too degenerate to count as the test. My batch-04 recommendation to deprioritize the FFT test stands; it is now "deprioritize unless repaired and pre-registered".
- Quality of design: batch 04 has an exact reproducible harness, Holm correction, causal swing test and drift-aware placebo (placebo trades share the same direction/exit rule). The backup pilot has a single parameter set, a drift-free placebo, no multiple-testing family, and no stop.
- Timestamps: both pre-registrations live inside files edited after the results (batch 04 at 21:47:55 vs 21:43 claimed; backup PREREG at 21:57:50 vs 21:52 claimed), and the backup's Deviation timestamp (21:56) is later than the output it should precede (21:53:44). Batch 04's deviations were disclosed and its superseded run 1 outputs were kept; the backup's v1 phi result (zero triggers) and the v1 phi code are both still in pilot.py / results.json, so the change is traceable (v2 is a separate file).
- Cost framing: batch 04 headline is a net-of-cost loss on 1h data (gross ≈ 0). The backup headline is a net-of-cost gain on daily data (+2.45%) with no significance. Neither is meaningful without gross, a Binance.US cost case and a baseline.

**Combined picture:** the phi layer adds nothing on any definition tested; the only hint of anything is generic crypto drift in the 2023–2026 holdout, which any long-biased baseline would also show.

# Risk-limit mapping (limits can only tighten)
- No position on any idea here. Limits stay at 0.5% risk per trade, 1× exposure, R:R ≥ 1.5, 2% daily loss stop, max 5 open, stop with every buy.
- The pilot rule fails three of them by construction (no stop, no defined risk, 7/17 short signals the Owner cannot place on Binance.US spot).
- Path to live for anything later: backtest → 30 days paper → small size → the Owner's approval. The Owner trades manually on a spot venue (per owner); a 50-day-hold rule is executable by hand, but it needs an explicit stop and long-only handling.
- Success bar before any idea advances: a pre-registered spec saved immutably, a holdout with Holm-adjusted p < 0.05 against a drift-matched baseline, net positive after Binance.US and stressed costs, 100+ trades, t > 3, more than one regime.

# Fixes for the Backup Researcher
1. Report the horizon distribution (16/17 holdout and 38/40 train trades at the 50-day cap; dominant period at 100 days = band edge). Rerun with a window at least 3× the longest period in the band (or cap the band at one-third of the window), a proper detrend, and require an interior spectral peak. Test several windows (Winter says 3, 6, 9, 12 months) in a pre-registered family with correction.
2. Add drift-matched baselines next to the random-direction placebo: always-long on the same entries, long-only version, 50-day momentum. Add a "random flagged days" placebo. State that always-long beat the rule in train (+22.1% vs −2.96%) and holdout (+5.97% vs +3.15%).
3. Add a stop and a long-only variant (Binance.US spot), report max loss and exposure; drop shorts from any "executable" claim. Add a Binance.US cost case next to the Kraken 0.70% case.
4. Report the one-sided t p (0.316) and the bootstrap interval (−6.2% to +12.6% gross) rather than only the placebo p; state that 17 trades is far below 100 and that the minimum detectable effect is about 12.5% per trade.
5. Fix the Deviation-1 timestamp (21:56 vs v2 outputs at 21:53:44); hash PREREG into a separate log before code runs; keep every output version.
6. For the phi placebos use non-overlapping targets (or a block bootstrap), say the 43 are correlated, and use non-overlapping trades or episodes, not overlapping days.
7. Say "a mechanical reading of Winter's described method", never "his method": the math is secret, uses volume and varying windows, and the pilot used one window on price only.
8. Wording: "unreachable (HTTP 500 or no response)"; "jury convened by Steorn" not "independent jury"; mark the video transcript and Tenen v. Winter items as not independently verified; say which Wayback dates are from directory listings.
9. Do not describe the pilot as confirming "no edge"; describe it as "no evidence of an edge; underpowered and degenerate rule".

# Open questions
1. Is a volume-spectrum or cepstrum variant (the MOU and the Researcher's "Backtester-grade designs") worth a pre-registered run, given the weak prior? My view: only after the round-number test from batch 04 and only if fully pre-specified.
2. Which of BTC/ETH/SOL USD pairs are listed on Binance.US, and at what spread? (Not checked in either effort.)
3. Does the Researcher still have the sanity checks, if any, behind the v2 redesign (the 3/2 bin-ratio counts)? I reproduced the 2,232 / 3,956 figure.
4. Can the 2011 MOU date and the Wayback dates be confirmed from the capture timestamps rather than from directory listings?

# Short note for Lead Brain (CFO)
The deep dive confirms D. Winter's market work is a sales pitch built on hand-picked charts ("19 of the 20" picked out of 500 after the fact) and made-up equity curves, with the math kept secret. The pilot test of his described method on BTC/ETH/SOL gave no usable result: I reproduced it exactly, but only 17 trades went into the test, and almost all of them are plain 50-day holds with no stop, some of them shorts the Owner cannot place on Binance.US. The golden-ratio filter did no better than random ratios. The small positive average came from five ETH trades, and simply holding long beat the rule. Nothing here goes toward trading.

---

# Re-review of the 2026-12-03 revision (v3), written 2026-12-03 22:48 MST

Reviewer: Crypto Overseer 2. Inputs: revised notes and index; `backup-phi-winter-pilot/PREREG_v3_2026-12-03.md`, amendments a1/a2, `prereg_hashes.log`, `v3.py`, `v3_out/`. Independence unchanged (no other overseer's review was read). I re-ran `v3.py FINAL` in a separate folder on the same Coinbase CSVs.

**Verdict: SHRINK stands. Nothing moves toward trading.** v3 is a real, pre-registered repair of the v1 design, and I reproduced it exactly. The frozen success rule is not met in any cell. The right wording is the Researcher's: "no evidence of an edge; underpowered (inconclusive)."

## 1. Hash and timing
- sha256 of `PREREG_v3_2026-12-03.md` is `f628dbc39a1b8863c4a7a48f3e090443b556bc02977103cffdf0870d0eedc6ac`, matching the log and the write-up. The file is read-only. mtime 22:08:03 MST.
- First v3 output is `v3_out/results_TRAIN_run1_blockbug.json` at 22:10:55, about 2.5 minutes later. No v3 result predates the frozen file. v2 (`c19b4d6f…`, mtime 22:06:13) has no code and no outputs; I treat it as frozen and never run, as claimed.
- v1 was hashed after the fact (1c6caaf2…); the amendment says so and is consistent with the original mtimes (PREREG.md last edited 21:57:50, after the 21:53 runs).
- Caveat: `prereg_hashes.log` itself was last written at 22:19:23, after FINAL finished (22:18:44). The log is not contemporaneous proof that the hash was recorded at 22:08:03. The read-only file and its mtime are the evidence. That is good enough here; going forward, append the hash line to the log in the same step that freezes the file, before any code runs.
- Amendment a2 (bootstrap block-id bug) is legitimate. The saved run-1 file has CI width 0 (every trade in block 0), as described. The fix matches the pre-registered 30-calendar-day block rule. TRAIN means, counts and excesses are identical in the buggy file, the TRAIN file and the FINAL file; only p_boot and the CI changed. a2 also correctly left the design alone after seeing that train n already implied holdout n < 100.
- Amendment a1 only corrects the "~22:15" header typo. Its title says "22:09"; the log time is 22:08:10 (already noted in PROGRESS.md).

## 2. Re-run
- Copied `v3.py` and the batch-04 1h CSVs (md5 unchanged) and ran `python3 v3.py FINAL` unmodified (1,116 s on a busy box; the Researcher's log is 454 s).
- **`v3_out/results_FINAL.json` and `surrogates_partial.json` are byte-identical** to the Researcher's (`cmp`; sha256 `0c5391a37081f96ce46b1544f8ff4be48691179c53fc2ad3cde701207cec2ace`, matching the hash log).
- Headline numbers confirmed from that file (holdout, base cost 0.154%):

| Cell | n (BTC/ETH/SOL) | Net | Always-long | Excess | p_boot (Holm) | p_shift | p_surr | Momentum |
|---|---|---|---|---|---|---|---|---|
| W540 A | 15 (8/6/1) | +0.013% | −0.318% | +0.331% | 0.451 (1.0) | 0.397 | 0.366 | +1.03% |
| W540 B | 15 | −0.008R | −0.037R | +0.029R | 0.463 (1.0) | 0.387 | n/a | n/a |
| W1080 A | 35 (12/10/13) | −1.283% | −0.906% | −0.377% | 0.583 (1.0) | 0.798 | 0.594 | +0.12% |
| W1080 B | 35 | −0.353R | −0.229R | −0.124R | 0.672 (1.0) | 0.890 | n/a | n/a |
| W1620 A | 46 (18/19/9) | −0.645% | −0.259% | −0.386% | 0.591 (1.0) | 0.659 | 0.530 | +0.55% |
| W1620 B | 46 | −0.159R | −0.111R | −0.047R | 0.681 (1.0) | 0.872 | n/a | n/a |
| W2160 A | 75 (31/27/17) | −0.933% | −0.693% | −0.240% | 0.582 (1.0) | 0.637 | 0.596 | +0.16% |
| W2160 B | 75 | −0.063R | −0.089R | +0.026R | 0.425 (1.0) | 0.603 | n/a | n/a |

- A holdout excess ranges from −0.386% to +0.331% per trade, which is the claimed −0.39% to +0.33%. B net is negative in every cell. All Holm-adjusted p_boot = 1.0 (smallest raw p_boot is 0.4245; 0.4245 × 8 > 1). p_shift 0.387–0.890; p_surr 0.366–0.596. n = 15–75, all below 100.
- Momentum baseline is above the rule's net mean in every A window. W2160 A train excess +3.90% (p_boot 0.026, uncorrected) falls to −0.24% in the holdout. Buy-and-hold over the holdout: BTC −17.0%, ETH −52.7%, SOL −33.6% (recomputed from the 4h opens). No cell has PASS or pipeline_grade true.

## 3. Lookahead, costs, stops, baselines
- **Lookahead: none found in the signal.** Each bar t uses only the last W closes through t; quadratic detrend and FFT are inside that window; q_W is the 80th percentile of train S only; entry is the open of t+1. Version A exits at the open of t+1+H. TRAIN masks holdout by zeroing H after the split, so holdout returns are not computed at that stage.
- **Stop (version B):** stop = entry × (1 − 2·ATR14_t / close_t), target = 1.5R, time stop at open t+1+H. If a later bar's open is already through the stop or target, the fill is the open (conservative). If one bar's range touches both, the stop is used. On the entry bar, a gap through the stop is filled at the stop price rather than the worse open, which is slightly optimistic; not material here.
- **Baselines:** always-long at every bar with the same H (primary excess); random-flag circular shifts (p_shift); phase-randomized surrogates for A (p_surr), with q_W re-derived on the surrogate train and open(t+1) = close(t) as pre-registered; 50-bar momentum reported, not in the Holm family. Holm over the 8 p_boot values is the standard step-down, capped at 1. **PREREG also promised a descriptive long-short version of A; it is not in the results.** Size was to be "reported, not compounded"; it is not in the results either.
- **Costs vs adopted defaults (BTC/ETH 0.14% RT, SOL 0.18% RT, 2× hurdle).** The Researcher used a flat 0.154% RT on all assets (2 × 0.077%, the Cult of Money 2026-11-01 SOL snapshot, which I re-read: BTC 0.068%, ETH 0.057%, SOL 0.077% to buy $1,000, published 2026-11-10; 0%/0.02% fees also match binance.us/fees). Stress cases 0.30% and 0.70%. 0.154% is a little above the 0.14% BTC/ETH default and a little below the 0.18% SOL default. The 0.30% stress is about 2 × 0.154%, between 2 × 0.14% = 0.28% and 2 × 0.18% = 0.36%. Version A excess does not change with a cost that is constant for a given asset, because the always-long baseline pays the same cost. Version B net stays negative in every cell at 0.30%. I did not re-run at per-asset 0.14/0.18. The conclusion does not depend on this gap, but the next pre-registration should use the adopted defaults and a 2× stress of 0.28%/0.36%.

## 4. The nine fixes

| # | Fix asked | Status |
|---|---|---|
| 1 | Report H-cap / band-edge counts; rerun with W at least 3× the longest period, a proper detrend, an interior peak, and a multi-window family | **Landed.** W ∈ {540, 1080, 1620, 2160} (4.5× the 120-bar cap), quadratic detrend, interior-peak rule, Holm over 4 windows × 2 versions. Band-edge share fell from 78.6% (v1) to 9–47%. Median H 42–54 bars (~7–9 days). v1 16/17 and 38/40 at the 50-day cap, and 7,390/9,406 at the 100-day edge, are in the honest-reporting section and match `verify_v1_2026-12-03.log`. |
| 2 | Drift-matched always-long, long-only, momentum, and random-flagged-day placebos; state that always-long beat v1 | **Landed.** v1 always-long +5.97% vs +3.15% holdout and +22.12% vs −2.96% train is now in the write-up. |
| 3 | Stop, long-only, max loss and exposure, no shorts as executable, Binance.US costs | **Mostly landed; max loss and exposure still missing.** Long-only is the primary rule; version B has a stop and 1.5R target; Binance.US costs are used (see §3). v3 results do not report worst trade, max loss, or position size, though PREREG said size would be reported. |
| 4 | v1 t-test p, bootstrap CI, n = 17, MDE ~12.5% | **Landed.** t = 0.488, p = 0.316; CI −6.21% to +12.99% (10,000 resamples, seed 7). The difference from my earlier −6.2% to +12.6% is seed and resample count, as the Researcher says. MDE +12.5 pp (z) / +13.1 pp (t). |
| 5 | Correct the Deviation-1 timestamp; hash the pre-registration before code runs; keep every version | **Landed, with the log-timing caveat in §1.** Deviation 1 is now dated ~21:53:41, after the first run and ~3 s before the phi-v2 results. Run-1 block-bug outputs were kept. |
| 6 | Non-overlapping phi placebos; call 46.5% descriptive | **Landed by relabel, not by a new test.** v1 phi is described as descriptive; overlapping windows and days are disclosed. Phi was not re-run. That is acceptable. |
| 7 | "Mechanical reading," never "his method" | **Almost.** The v3 write-up, verdicts and PREREG use "mechanical reading." The index topic line still says "a pilot crypto test of his real method." |
| 8 | Unreachable wording; Steorn-convened jury; mark unverified items; directory-listing dates | **Landed.** |
| 9 | "No evidence of an edge; underpowered" | **Landed.** v1: "no evidence of an edge; underpowered, degenerate rule (inconclusive)." v3: "no evidence of an edge; underpowered (n < 100 in all cells), so inconclusive by the frozen rule." I did not find a leftover "no edge" claim presented as a proof. |

Other leftover issues, not among the nine: the pilot-test header still says "one parameter set, daily bars"; PREREG's descriptive long-short version of A was not computed.

## 5. Scope and path
v3 is a better test than v1, but n = 15–75 is still far below 100, the holdout is the same falling Coinbase window as batch 04 (not an independent confirmation), and even the largest cell (n = 75, SE of excess 1.04%) can only detect an excess of about +2.6% per trade at one-sided 5% and 80% power, which is the Researcher's own figure and matches 2.487 × 1.04. No cell is near the frozen bar (n ≥ 100, Holm p_boot < 0.05, p_shift < 0.05, p_surr < 0.05, excess > 0 at base and 0.30% cost). Limits stay at 0.5% risk per trade, 1×, R:R ≥ 1.5, 2% daily stop, max 5 open, stop with every buy. Path unchanged: backtest → 30 days paper → small size → the Owner's approval. A higher-powered 1h or Kraken run belongs in a new pre-registration on data not already used as a holdout, and only after the round-number test from batch 04 if that is still queued. I would not prioritize another Winter FFT variant.

## Remaining fixes for the Backup Researcher
1. Report worst-trade / max loss and the 0.5% risk size for version B (promised in PREREG).
2. Use the adopted cost defaults in the next pre-registration: BTC/ETH 0.14% RT, SOL 0.18% RT, and a 2× stress of 0.28%/0.36%.
3. Compute the descriptive long-short version of A, or amend PREREG to drop it.
4. Append each hash line to `prereg_hashes.log` in the same step that freezes the file, before any run.
5. Clean leftovers: index topic line ("his real method"); write-up header ("daily bars, one parameter set"); amendment a1's "22:09" title.

## Short note for Lead Brain (CFO), v3 re-review
The Backup Researcher fixed the first test and ran a pre-registered follow-up (long-only, four time windows, a stop, Binance.US costs). I re-ran it and got the same file, byte for byte. It still shows no evidence of an edge, and it is still too small (15 to 75 trades per window, against a bar of 100). In every window, a simple momentum rule did better, and the one window that looked good in the training period (+3.90%) was −0.24% in the holdout. Nothing here goes toward trading.

---

# Follow-up on v3 leftovers (descriptive add-on), written 2026-12-03 23:00 MST

Reviewer: Crypto Overseer 2. Inputs: `v3_desc.py`, `v3_desc_out/`, revised notes and index, unchanged `v3_out/results_FINAL.json`. I re-ran `v3_desc.py` in a separate folder. Verdict remains **SHRINK**. Nothing moves toward trading.

**Hashes and FINAL unchanged.** sha256 of `results_FINAL.json` is still `0c5391a37081f96ce46b1544f8ff4be48691179c53fc2ad3cde701207cec2ace` (mtime still 22:18:44 MST). `v3.py` is still `f8709d8a…`. `v3_desc.py` is `def2c0d388310b0e32ef397b12d18d5f5b5f252e574c24af36c279a5ddc26a05`. My re-run reproduced `results_DESC.json` and `trades_DESC.csv` byte-for-byte (`4351e29a…` and `8609e22b…`). The 8 long-only cells match FINAL on n, mean_net and mean_excess (`repro_all_match` true).

**The four leftovers are done, as appends.** Worst-trade, max loss and 0.5% risk size are now reported for version B. The long-short version of A is reported as descriptive only: excess t ranges from −1.78 to +1.19, the sign flips, it was not pre-registered, and W2160's 102 trades do not count toward the frozen bar. Wording leftovers in the index topic line and the write-up header are fixed. The stated next-prereg cost rule is max(all-in, 0.70%) RT with a 1.40% hurdle, and 0.14%/0.18% as sensitivity.

**Key check: the 0.5% risk cap is broken on the time-exit rule.** At 0.154% cost, version B's worst stop/target trade is −1.09R to −1.14R (−0.54% to −0.57% of equity at 0.5% risk). The largest B size is 43.90% of equity (W1620 BTC, entered 2026-09-28 00:00 UTC, stop distance 1.139%). That same trade is also the worst B result, and it is a clean fill at the stop plus costs: −1 − 0.154/1.139 = −1.135R, not a gap overshoot. Version A's worst time-exit is −34.62% net (SOL, W2160, entered 2026-01-27 08:00 UTC at 124.38, H = 57 bars, time-exit 2026-02-05 20:00 UTC at 81.51). That is a different trade from the 43.90% size trade; do not multiply 34.62% by 44%. On the SOL trade the planned 2×ATR stop was 3.748% below entry (119.72). Sized at 0.5% risk that is 13.34% of equity, and the time-exit loss is **−4.62% of equity**, about nine times the cap. Across the 171 holdout A trades at 0.154% cost, 66 would exceed −0.5% of equity if sized that way. The next-worst A equity losses at that sizing are −4.46% and −4.10%.

**How the stop failed.** It did not fail as a gap or as a close-only stop. Version A has no stop; the trade simply ran to the time exit. I rebuilt the 4h path: version B, which does check the bar's low and high, stopped out 13 bars later, at 2026-01-29 12:00 UTC. That bar's open was 122.57 (still above the stop) and its low was 115.93 (through the stop), so the fill is at the stop, not a gapped open. B's net on the same signal is −1.041R = −1 − 0.154/3.748, or −0.52% of equity. After A stayed in, the low of the hold reached 77.43 (−37.75% vs entry). Version B's stop is already checked intrabar; the cap breaks because the time-exit rule is sized off a stop that is never placed.

**Required in any future pre-registration:** a hard stop that is actually on the trade and is checked intrabar, plus gap handling (a later bar that opens through the stop must fill at the open, or the trade must be skipped). Sizing should also leave room for costs, because even B's stopped trades reach −0.57% of equity after the 0.154% cost. Version A without a live stop cannot be sized at 0.5% risk.
