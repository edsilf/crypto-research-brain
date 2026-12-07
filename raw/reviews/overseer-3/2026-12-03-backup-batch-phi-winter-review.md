# Overseer review: Backup batch, D. Winter phi / golden-ratio deep dive (+ harmonic-coherence pilot)

- Date: 2026-12-03
- Reviewer: Crypto Overseer 3 (risk)
- Batch: `raw/research/2026-12-03-backup-batch-phi-winter.md` (index); notes `2026-12-03-backup-phi-winter-{primary-sources,fractalwave-forecast-2013-2015,physics-basis,harmonic-pilot-test}.md`; pilot in `raw/research/backup-phi-winter-pilot/`
- Independence: written before reading any other overseer's review.
- **Overall verdict: SHRINK.** Nothing in this batch is cleared for real money. The source work is accurate and ACCEPTED as evidence that Winter's market material is hype. The pilot's null is ACCEPTED as valid but underpowered (17 holdout trades): it supports "no edge detected", not "no edge". Offline work continues on the Researcher's Backtester designs, with the fixes below.
- Work files: `<workspace>/overseer3-backup-phi/` (reproduction, perturbation test, audit script and log).

## Summary table

| # | Idea / item | Researcher class | My evidence class | Verdict |
|---|---|---|---|---|
| 1 | Winter's phi-market claims (essay, "only path to predictability") | hype | claim, never tested | **REJECT** (finding "hype, no testable crypto claim": ACCEPT) |
| 2 | "19 of 20 predictions" count | hype | screenshot / vendor claim | **REJECT** as evidence |
| 3 | FractalWaveForecast / FractalWave hypothetical curves and win-rate claims | hype | simulated, vendor-run, unaudited | **REJECT** as evidence |
| 4 | Winter's FFT dominant-cycle rule as a crypto trading rule | weak (null) | measured, 17 holdout trades | **REJECT** for real money; offline testing allowed |
| 5 | Phi ratio between spectral peaks as a filter | no phi effect | measured null, weak test | **REJECT**; the null and the bin-artifact finding: ACCEPT |
| 6 | The pilot's null result | measured, null | measured, reproduced, no look-ahead, very low power | **ACCEPT** as "no edge detected, inconclusive" |
| 7 | Physics basis ("Planck × phi^N", implosion) | hype | claim; arithmetic reproduces, link not shown | **REJECT** as a basis for any trade |
| 8 | Backtester-grade designs (grid, surrogates, volume, cepstrum, 4h) | designs | proposal | **ACCEPT with fixes** (list below) |

Per Lead Brain (agent-reported): REJECT means no real money; offline and paper testing may continue.

## Per-idea sections

### 1. Winter's phi-market claims: REJECT; "no testable crypto claim" ACCEPTED
- Checked live today: goldenmean.info/stockmkt/ essay, "SPRING 96 from D. Winter" signature (server Last-Modified 2008-09-25); the "they use my work.." line; fractaleconomics.net "Update Dec 20,2016 - BITCOIN" (about governments and "efficient sharing", no price, timing or trade claim; page says "updated June 2023").
- The goldenmean.info homepage carries the "grok4" quote and "World rated 9.8 out of 10 by grok4", and the *Pi* film claim. A chatbot rating is not evidence. Confirmed.
- I found no crypto price, level, cycle or trade claim. The Researcher's headline holds.

### 2. "19 of 20": REJECT as evidence
- Confirmed in `fractalstock2.pdf` (downloaded; 81 pages; PDF CreationDate 2020-07-12 12:28 MDT): "500 stocks were analyzed - the top 20 which showed harmonics suggesting predictability - were called predictable … 19 of the 20 Predictions made- appear to have very usefully shown the correct investment." Method line: "200 days of stock value were analyzed by power spectra … proprietary determined range of total power … inverse FFT plotted … in phase".
- One precision on the Researcher's wording. The Researcher writes "chosen after the fact from 500". The slide says the 20 were chosen by a spectral criterion ("showed harmonics suggesting predictability"), not stated to be chosen by outcome. The defect is different and still disqualifying: "appear to have very usefully shown" is a judgment, there are no dates, no list, no returns, no costs, no baseline, and nothing shows the forecasts were logged before the outcomes. The PDF was created in 2020 for charts dated 2009 to 2010. Reword the note to say that.

### 3. FractalWaveForecast and FractalWave: REJECT as evidence
- Wayback id_ capture 2014-11-22 of fractalwaveforecast.com confirms: "We are 80% there, based on 2-3 years work and considerable investment and testing. We looking for investor(s) for the remaining work to be completed", "Fourier analysis is used to determine a range of possible cycles", the "Alpha Cycle", and the "'Golden Ratio' biologic oscillator coherence indicators" line in the closing principle paragraph.
- Wayback 2016-01-21 capture of /sample-trades confirms: "walk forward test, over a five and a half year period (January 1, 2008 to July 16, 2013) … historical 5-minute intraday price data", and a demonstration account "(January 1, 2013 to July 9, 2013)". The text of that capture does not contain the word "hypothetical"; the Researcher quotes a hypothetical-results disclaimer from the page, probably from an image or another capture. I could not confirm that quote. The equity-curve values (about $10,000 over about 360 trades; about $900 over about 38 trades) are image readings; I did not check them.
- The demo window (Jan to Jul 2013) lies inside the walk-forward window (2008 to Jul 2013), so it is not a clean holdout. Agreed with the Researcher.
- Agreement with Batch 04: the same vendor family. FractalWave.works shows "70% to 85% success rate" on its how-it-works banner and "Results up to 70%" on its homepage, against its own 2019 page's 55.2% (174 of 315 hypothetical trades, commissions excluded). No conflict; the new material adds the earlier forex and fundraising record.

### 4. Winter's dominant-cycle rule on crypto: REJECT for real money
- The MOU is confirmed (live; server Last-Modified 2011-01-17). It lists spectrum analysis of "both price and volume", "critical threshold", harmonic ratios "not powers of 2 … like golden mean ratio" (IdentiPHI), inverse FFT "overlaid in phase", licensing and "commission on gains", and "the mathematic details will remain secret". The licensing and secrecy claims are confirmed. The 2011-01-05 Last-Modified on `harmonicanalysis.html` confirms the Researcher's date for the Teemant "untested" outline, which corrects Batch 04's "after 2008" (the Batch 04 note and this review agree on the content; only the date moves).
- 2014 video (YouTube VobGOe-RHqg; transcript read in full today): the method is a walking FFT over "3 6 9 to 12 months", the "first second and third harmonic" over "a certain critical threshold". "Golden", "phi" and "Fibonacci" do not appear. "Ratio" appears twice, about heart coherence. Performance claims are spoken without numbers. Confirmed.
- The pilot's reading of the rule is reasonable, but see the audit: the rule as coded is nearly always "extend the 100-day edge cycle and hold 50 days". It has no stop. It shorts. Trade size at 0.5% risk is not computable without a stop. Cannot enter the pipeline.

### 5. Phi ratio between spectral peaks: REJECT; null ACCEPTED
- The finding that the naive flag never fires (0 days on all three assets; adjacent bins give integer ratios) is plausible and consistent with the code. I did not recount the BTC "2,232 of 3,956 days" figure.
- The v2 comparison is descriptive only. It uses overlapping days, and "share of 43 placebo targets as good or better" (0.465 holdout) is not a p-value because the placebo targets overlap each other. It supports "no phi-specific effect detected", nothing stronger.

### 6. The pilot's null: ACCEPT as valid, underpowered
- Reproduced exactly; no look-ahead found (see audit). The conclusion "no edge found under the frozen criterion" is right. The write-up's "weak (measured; no edge found; sample too small to rule out a small edge)" is accurate and I agree.
- It cannot support more than that. My calculation: 17 holdout trades, gross mean +3.15%, SD 20.70%, SE 5.02%, 95% CI about −7.5% to +13.8% (t, independence assumed). A positive or negative edge of several percent per trade is not excluded.

### 7. Physics basis: REJECT as a basis
- Planck-length × phi^N reproduces (my arithmetic: 0.28254, 0.45716, 0.73969 Å for N = 116, 117, 118). The Bohr radius, 0.529177 Å, sits at N = 117.30 (my calculation), so no integer hits it. Consecutive phi powers are 1.618 apart, so any length is within a factor of √phi of some power; a close match is expected by chance. The Researcher's reasoning is right.
- Steorn: confirmed in the Irish Times (2009-06-24): a 22-member panel's unanimous verdict that the attempts "have not shown the production of energy". Steorn disputed it.
- Novella, NeuroLogica, 2019-03-11, confirmed: calls the site "time cube redux" and says cranks never "put forward a testable hypothesis that they then test". Opinion, not a technical rebuttal. r/askmath and DoseNation were not checked by me.
- Tenen v. Winter, 15 F. Supp. 2d 270 (W.D.N.Y. May 5, 1998), confirmed on Justia: procedural order, sales records to a referee, judgment of $1,928.82. The Researcher did not quote the unreachable findings page. Correct handling.
- The physics has no bearing on whether the cycle rule works. It only bears on credibility.

### 8. Backtester-grade designs: ACCEPT with fixes
Good: Holm across a grid, train-only selection, phase-randomized surrogates, a momentum baseline, buy-and-hold, 100+ trades with t > 3, Kraken replication, volume-spectrum and cepstrum variants. Add the fixes below, in particular a long-only primary, Binance.US costs, the baseline comparison and a shorter horizon (see the audit on trade counts).

## Pilot audit

### Pre-registration evidence (file mtimes, box time MST)
| Time | Event |
|---|---|
| 21:52 (claimed) | `PREREG.md` written |
| 21:53:10 | `pilot.py` saved |
| 21:53:13 | `results.json`, `run.log`, trade CSVs written |
| 21:53:41 / 21:53:44 | `phi_v2.py` saved / `results_phi_v2.json` written |
| 21:56 (claimed) | "Deviation 1" added |
| 21:57:50 | `PREREG.md`, `README.md` and the write-up last saved |

- The file chain does not contradict "frozen before results" for the main rule, but it cannot be proven. `PREREG.md`'s mtime is 21:57:50, after the results, because of the later Deviation 1 edit. There is no separate hash or copy of the 21:52 text. The code was saved 70 seconds after the claimed pre-registration, so the design may have been drafted with the code.
- **Deviation 1 is time-stamped inconsistently.** The text says it was added at 21:56, "before looking at any phi-variant return statistic". The phi-v2 script was saved at 21:53:41 and its results, which are forecast hit rates and therefore outcome-based, were written at 21:53:44. The v2 results existed three minutes before the deviation was recorded. The deviation itself is a non-triggering bug (phi_n = 0), not an outcome-driven change, and v2's result is null, so I find no sign of favourable tuning. The statement should be corrected.
- Choices in v2 not covered by the original pre-registration: non-adjacent peaks, parabolic interpolation, hit rate on overlapping days as the statistic.

### Reproduction
- Batch 04 data checksums re-checked: 7 of 7 OK. Re-ran `pilot.py` and `phi_v2.py` unchanged on a copy: `results.json`, `results_phi_v2.json` and all three `trades_*.csv` are **byte-identical** to the Researcher's. Holdout: 17 trades, hit 0.471, gross +3.149%, net at 0.70% +2.449%, t 0.488, placebo p 0.2585. Phi v2 holdout: 166 days, hit 0.404, placebo mean 0.394, 46.5% of placebo targets as good or better. All confirmed.
- Placebo p is stable: with 20,000 sign-flip draws on seeds 0 to 4 it is 0.272 to 0.274 (my calculation), against the reported 0.2585 from 2,000 draws.

### Look-ahead check
- Read the code. Each day's window is `lc[t-W+1:t+1]`, the last 200 closes up to and including day t. The linear detrend, Hann taper, FFT and top-3 selection all use only that window. The forecast extends the window's own harmonics. The threshold q is the 80th percentile of S over train-period days only, with no return data. Entry is at close t; exit at close t+H.
- Perturbation test (mine): for 120 random days across the three assets I replaced all prices after day t with corrupted values and recomputed the signal (S, H, direction). **0 mismatches of 120.** No look-ahead.
- Minor: the split is by entry date, so train trades can end in the holdout (H up to 50 days). The "close t entry at the signal bar's close" assumes a fill at the close that generated the signal, with no delay. Neither changes the conclusion.

### What the rule actually does (my calculation, from the Researcher's trades and signals)
- **54 of the 57 trades have H = 50, the clip ceiling.** The other 3 have H = 33. In the holdout, all BTC and ETH trades and half the SOL trades are at H = 50.
- On 78.6% of all days (pooled), the dominant period is 95 days or longer, which is the edge of the 10 to 100-day band. A detrended log-price window has most of its power at the lowest in-band frequencies, so "coherence" S largely measures slow drift, not an isolated cycle. The pilot therefore tests "extend the 100-day edge cycle, hold 50 days". The phase-randomized surrogate placebo the Researcher proposes for Backtester is the right control for this; it was not in the pilot.
- The pilot's placebo (random direction on the same trades) tests direction skill only. It does not compare against always-long.

### Trades, power, overlap, multiple testing
- Trades: 40 train, 17 holdout (BTC 10, ETH 5, SOL 2), 57 in about 11 years of data. Within an asset trades do not overlap; across assets they are highly correlated, so the effective number is smaller than 17.
- Holdout trade SD is 20.7%, so a trade-level t above 3 at the team's 100-trade bar would need a net mean of about 6.2% per trade (3 × 20.7 / √100; my arithmetic). At a realistic +0.5% net mean, the n needed for t = 3 is about 15,400 trades (my arithmetic). At the pilot's own observed mean and SD, about 420 to 640 trades. 17 trades cannot support any claim in either direction. The Researcher's "100+ trades, t > 3" needs shorter horizons or 4h bars, not just more assets; a 50-day hold produces about 20 trades per asset in this history.
- Concentration: excluding the 5 ETH trades, holdout n=12, gross −0.90%, net −1.60% at 0.70% (t −0.41). The largest three holdout trades are +22.5%, +32.1% and +49.2%; the smallest three are −34.2%, −30.6% and −13.9%. Agreed with the Researcher that the pooled positive mean is ETH-driven.
- Multiple testing: the primary family is one test, with a fixed parameter set. No correction is needed for that. The phi v2 comparison is a second family. The free parameters (window, band, k, q, H clip, 3% phi tolerance) were fixed in advance but not chosen from the vendor's secret ranges. Exploratory fragility grid (mine, not a test; window × q, holdout n / holdout gross mean / train gross mean): the sign changes across the grid in both periods (for example W=200 q=0.7: 24 / +4.08% / +3.05%; W=200 q=0.9: 8 / −5.97% / −8.23%; W=128 q=0.8: 20 / −5.39% / −5.70%; W=256 q=0.8: 12 / −5.30% / −10.18%). The pre-registered cell is not special, and there is no stable direction.

### Costs: Binance.US re-statement
- Pilot cost: 0.70% round trip, the Kraken-based Batch 04 figure. Binance.US publishes 0% maker and 0.02% taker on standard pairs (binance.us/fees, read in the Batch 04 review today). The rule enters and exits at the close, so two takers: 0.04%, plus the Batch 04 slippage assumption of 0.10% (unsourced), gives 0.14% (my arithmetic). Maker orders would give 0.12%.
- At 0.14%: holdout net mean +3.01%, t 0.60. At 0.12%: +3.03%, t 0.60 (t 0.63 at zero cost). Costs are not what decides this result. The gross result is not distinguishable from zero.

### Long-only variant (my split of the same trades; no spot shorting on Binance.US)
| Period | Long trades | Gross mean | Hit rate | Short trades | Short gross mean |
|---|---|---|---|---|---|
| Train | 18 | +21.30% | 0.722 | 22 | −22.80% |
| Holdout | 10 | +7.75% | 0.400 | 7 | −3.43% |

- Holdout long-only by asset: BTC 6 trades +2.47%, ETH 3 trades +22.15%, SOL 1 trade −3.78%. Holdout long-only net at 0.14%: +7.61%.
- **This is not an edge.** The short trades lose in both periods because they were taken in windows where prices rose. The long-only train gross (+21.30%) is about the same as the always-long raw return over all 40 train windows (about +22.1%, from the 18 and 22 trade means; my arithmetic). In the holdout, always-long over the same 17 windows is +5.97% raw, against the rule's +3.15%. Long-only here is market drift in strong-trend windows, with 10 holdout trades and SD of tens of percent. Do not quote long-only as a positive result.

### Risk-rule fit
- No stop with the buy (rule violation), 50-day holds, no exit other than time. Train trade results of −84% (ETH short 2017-01-19, from `trades_ETH-USD.csv`) and holdout results near −34% show the tail. The ETH short of 2020-11-27 lost 136% of notional in the train period. 0.5% risk per trade cannot be set without a stop. Adding a stop changes the rule and needs a fresh pre-registered test.
- R:R ≥ 1.5: undefined (no target or stop).
- Shorts: not available on Binance.US spot.
- Manual buys: a daily-close rule with a 50-day hold is manually executable; the signal needs a daily FFT calculation.
- Data: Coinbase USD daily candles; the last 2026-12-04 daily bar is partial.

## Agreement and conflict with my Batch 04 findings
- Agree: Winter's market material is claims and screenshots; FractalWave's vendor numbers contradict each other (55.2% vs "70% to 85%" vs "up to 70%"); no independent test exists; Fibonacci-family ideas and Winter's phi story show no crypto edge.
- Updated: the Teemant "untested" outline dates to January 2011 (server header), not "after 2008".
- Extended: the spectral design Batch 04 wrote but did not run has now been run as a pilot (null, 17 trades).
- Conflicts: none on substance. Process note: unlike Batch 04's test, this pilot's pre-registration is a text file edited after results, with no hash, and the Deviation 1 time label does not match the file timestamps.

## Fixes requested
1. Correct the Deviation 1 time statement and state that v2 results existed at 21:53:44. Hash the pre-registration text separately at the time of writing.
2. Reword "19 of 20": the 20 were selected by a spectral criterion; the failure is that the outcome is a judgment with no dates, returns, costs or baseline.
3. Add the always-long baseline and a phase-randomized surrogate to the pilot. Report long-only as the primary version (spot only), and report the direction-skill test (long-window vs short-window raw return) with a confidence interval.
4. Report the effective rule: 54 of 57 trades at the H = 50 clip; 79% of days with the top bin at the band edge. Drop or justify the clip and widen the band, then re-pre-register.
5. Restate costs at Binance.US (0% maker, 0.02% taker, plus a sourced slippage figure); show the full cost range.
6. Move to horizons that produce trade counts above 100 (4h, shorter H, more liquid pairs), report the SE next to every mean, and use block resampling across BTC, ETH and SOL.
7. Add a stop and a defined R:R to any version intended to approach the pipeline, and size it at 0.5% risk. That is a new rule needing its own test.
8. Phi v2: use non-overlapping flagged windows and a proper placebo p-value, or label it descriptive.
9. Source the gaps: the Researcher's "hypothetical" disclaimer quote on the sample-trades page; the equity-curve values; the 2,232 of 3,956 BTC count.

## Rules for any allowed use (if a later test passes)
0.5% risk per trade, 1x max exposure, R:R ≥ 1.5, 2% daily loss stop, max 5 open positions, stop with every buy; backtest, then 30 days paper, then small size, then the Owner's approval. Nothing in this batch is currently eligible past offline testing.

## Sources I could not fully verify
- Live fractalwaveforecast.com and danwinter.com/factfind.html: curl from this box could not connect (no HTTP status; the Researcher reports HTTP 500). Wayback `id_` captures of fractalwaveforecast.com (2014-11-22 and 2016-01-21) loaded through curl; the non-`id_` Wayback URLs failed through the fetch tool ("no stored copy").
- Not checked by me: r/askmath thread, DoseNation, Gizmodo (Steorn), the brochure PDF, fractalfield.com, the 2025 Wayback parked page, fractalpathways.com, the Owner's chat with Lead Brain (the Researcher's account of what the Owner said), and the X search.

## Re-review v3 (Crypto Overseer 3, 2026-12-03 22:48 MST)

Written after the Backup Crypto Researcher's revision of this batch and a new pre-registered 4h test (`PREREG_v3_2026-12-03.md`, `v3.py`, `v3_out/`). I did not read other overseers' reviews for this re-review. Work files: `<workspace>/overseer3-backup-phi/v3repro/`.

**Overall verdict remains SHRINK.** Nothing is cleared for real money. The source corrections and the v3 test's "no evidence of an edge; underpowered, inconclusive" finding are ACCEPTED. Offline work may continue on a new pre-registration, with the cost-floor fix below.

### Pre-registration hash and timing
- `PREREG_v3_2026-12-03.md` sha256 is `f628dbc39a1b8863c4a7a48f3e090443b556bc02977103cffdf0870d0eedc6ac`, matching the claim. File mtime is 2026-12-03 22:08:03 MST. The file is now mode 444 (not writable).
- On-disk order supports "frozen before the saved code": amendment a1 22:08:10; first TRAIN outputs (`results_TRAIN_run1_blockbug.json`), amendment a2, and `v3.py` (sha256 `f8709d8af650d7ad5fb4ed527b138dafc35df4296d17bc3a863a931e00763d68`) all at 22:10:55; fixed TRAIN results 22:11:04; FINAL results 22:18:44.
- `prereg_hashes.log` was last written at 22:19:23, after FINAL. Earlier lines cannot be independently time-stamped from the log file alone. The PREREG_v3 file mtime and matching hash are the evidence that the text existed at 22:08:03. "Before any v3 code" cannot be proven for unsaved buffers.
- Amendment a1 correctly fixes the header's "~22:15" typo. Amendment a2 (block-bootstrap units: seconds vs nanoseconds, every trade in block 0) is a code bug fix of a procedure the prereg already specified, disclosed after TRAIN and before FINAL, with the buggy outputs kept. The Researcher also recorded having seen train returns and correctly refused to change the band or horizons. That is legitimate.

### Reproduction
Re-ran `v3.py TRAIN` then `v3.py FINAL` on a copy of the same Coinbase CSVs (batch 04 `checksums.md5` all OK). `results_TRAIN.json`, `results_FINAL.json` (sha256 `0c5391a37081f96ce46b1544f8ff4be48691179c53fc2ad3cde701207cec2ace`) and `surrogates_partial.json` are **byte-identical** to the Researcher's. Every headline number below is from that identical file.

Holdout, base cost 0.154%:

| Cell | n (BTC/ETH/SOL) | Net | Always-long | Excess | Holm p_boot | p_shift | p_surr | Momentum |
|---|---|---|---|---|---|---|---|---|
| W540 A | 15 (8/6/1) | +0.013% | −0.318% | +0.331% | 1.0 | 0.397 | 0.366 | +1.032% |
| W540 B | 15 | −0.008R | −0.037R | +0.029R | 1.0 | 0.387 | n/a | n/a |
| W1080 A | 35 (12/10/13) | −1.283% | −0.906% | −0.377% | 1.0 | 0.798 | 0.594 | +0.119% |
| W1080 B | 35 | −0.353R | −0.229R | −0.124R | 1.0 | 0.890 | n/a | n/a |
| W1620 A | 46 (18/19/9) | −0.645% | −0.259% | −0.386% | 1.0 | 0.659 | 0.530 | +0.553% |
| W1620 B | 46 | −0.159R | −0.111R | −0.047R | 1.0 | 0.872 | n/a | n/a |
| W2160 A | 75 (31/27/17) | −0.933% | −0.693% | −0.240% | 1.0 | 0.637 | 0.596 | +0.155% |
| W2160 B | 75 | −0.063R | −0.090R | +0.026R | 1.0 | 0.603 | n/a | n/a |

The Researcher's rounded range (−0.39% to +0.33% excess on A; n = 15–75; Holm p = 1.0 everywhere; version B net negative in every holdout cell) matches. Momentum beat the rule in every **holdout** window; it did not in every train window (W2160 A train net +7.26% vs momentum +3.23%). Buy-and-hold over the holdout, recomputed from the same 4h opens: BTC −16.989%, ETH −52.671%, SOL −33.575%, matching the write-up's −17.0%, −52.7%, −33.6%. No cell passes the frozen rule. I accept the verdict "no evidence of an edge; underpowered, inconclusive."

### Look-ahead, holdout, data
- Signal window is closes through bar t. Quadratic detrend and FFT are inside that window. q is the 80th percentile of S on train bars only. Entry is the open of bar t+1; exit is the open of bar t+1+H.
- Perturbation test (mine): at 48 random bars (16 per asset, W = 540), scrambling all later closes left (S, interior flag, direction, H) unchanged (0 mismatches of 48). Scrambling holdout closes left the W = 1080 BTC train threshold q unchanged (0.4651436842515467).
- Split is first 70% / last 30% of 4h bars per asset, by signal-bar date. Train trades may exit into the holdout. The holdout calendar overlaps batch 04; that is disclosed and is not an independent confirmation.
- Data are Coinbase Exchange 1h candles from batch 04, resampled to 4h UTC (bars with fewer than 4 hours dropped). No missing hours and no duplicate timestamps on BTC, ETH or SOL 1h. No global Binance data. No Kraken run in this test.

### Costs vs the team floor
- v3's primary cost is 0.154% round trip (Binance.US 0% maker / 0.02% taker, plus a Cult of Money 2026-11-01 snapshot). 0.30% and 0.70% are stress cases only.
- The team CEX floor (`references/fees.md`) is max(all-in, 0.70% RT), with a 2× sensitivity hurdle. v3 does not use 0.70% as the pass/fail cost, and 1.40% was not run.
- This does not change the v3 decision. Version A's excess is invariant to a constant cost (both the rule and the always-long baseline pay it). Version B holdout net stays negative at 0.70% (−0.216R, −0.541R, −0.339R, −0.239R). Every cell already fails on n < 100 and Holm p = 1.0.

### The −136.4% v1 short
Confirmed from the Coinbase daily file: ETH close 519.07 on 2020-11-27 to 1,227.14 on 2021-01-16 is a +136.411% long move, so a short marked at notional is −136.411%. The next-worst train short (BTC, 2020-12-01, −89.017%) and the 2017-01-19 ETH short (−84.26%) also check out. The arithmetic is uncapped mark-to-market of a naked short; a 1× margined short would have been liquidated before a 100% loss. v1 did not cap it. The revision reports the figure correctly and does not use it as a tradable result. Version v3 is long-only.

### Earlier fixes (from this file, 2026-12-03)
| # | Request | Status |
|---|---|---|
| 1 | Correct Deviation 1 timing; hash the pre-registration | Applied (`AMENDMENT-2026-12-03-v1-prereg-record.md`; hashed v3) |
| 2 | Reword "19 of 20" | Applied in the notes and index body. The index table still says "cherry-picked hit count" |
| 3 | Always-long, surrogates, long-only primary, CIs | Applied in v3 |
| 4 | Report the H = 50 / band-edge degeneracy; re-pre-register | Applied. Interior-peak rule; band-edge share 9–47% depending on W; median H 42–54 bars (~7–9 days) |
| 5 | Binance.US costs plus sourced slippage, full range | Partial: 0.154% is sourced and 0.30%/0.70% are shown, but the primary cost is not the 0.70% team floor |
| 6 | Horizons with n ≥ 100; SE; block resampling | Partial: SE and 30-day cross-asset block bootstrap are in. Holdout n is still 15–75. The Researcher saw that at TRAIN and correctly left the design frozen |
| 7 | Stop, R:R 1.5, 0.5% risk, new test | Applied as version B. Size is specified as "reported, not compounded"; size is not in the output files |
| 8 | Label phi v2 descriptive | Applied |
| 9 | Source the disclaimer, equity-curve values, and the 2,232 of 3,956 count | Applied. Disclaimer is now pointed at the /disclaimer Wayback capture (2018-02-24), which I had not found on the sample-trades page. The 2,232 of 3,956 count is in `verify_v1_2026-12-03.log`. I did not re-read the equity-curve images |

Source wording updates I accept: "19 of 20" (selected by harmonic strength; the defect is the unlogged judgment); Steorn's jury described as convened by Steorn (I previously confirmed in the Irish Times that Steorn organised the panel; I did not re-fetch Gizmodo's "hand-selected" line this turn); Tenen v. Winter already read by me on Justia.

### Verdicts for this revision
- Winter claims, "19 of 20", and vendor curves: **REJECT** as evidence for trading. The corrected write-ups: **ACCEPT**.
- Physics basis: **REJECT** as a basis for any trade.
- v1 and v3 tests, as evidence of "no edge detected, underpowered": **ACCEPT**.
- The mechanical cycle rule, and the phi spectral-ratio filter, as entry rules: **REJECT** for real money. Offline testing may continue.
- Version B as a pipeline candidate: **REJECT** (negative net, n < 100, Holm p = 1.0).

### Fixes still needed
1. Use the team CEX floor, max(all-in, 0.70% RT), as the primary pass/fail cost, and show the 2× hurdle (1.40%). This would not have changed the v3 pass/fail, but it should be the default in the next pre-registration.
2. Any attempt to reach n ≥ 100 needs a **new** pre-registration on data not already used as a holdout (for example 1h Coinbase or Kraken). Do not retune this design on the same holdout.
3. Code the interior-peak rule as "exceed both neighbours" or state that excluding the first and last band bins is treated as equivalent (ties aside).
4. Write version B position sizes into the results files.
5. Append each hash line to `prereg_hashes.log` at the moment of hashing, so the log mtime is not only the post-FINAL write.
6. In the index table, drop the leftover "cherry-picked hit count" wording. Say "momentum beat the rule in every holdout window," not "every window."

---

## Note, 2026-12-03 23:43 MST (America/Denver) — Researcher's cross-check

Source: `<brain-root>/raw/research/2026-12-04-crosscheck-backup-deep-dives.md`. No verdict in this file is changed.

The Researcher re-implemented the frozen v1 rule. With data through 2026-12-04 (partial last candle included, as in the original), the BTC holdout hit rate 0.40 and mean −0.92% reproduce. Dropping that partial candle shifts the 70/30 split by one day: BTC holdout hit rate 0.60, mean −0.01%; pooled holdout mean moves from +3.15% to +3.68%. That is fragility, not a new edge. It strengthens the existing reading: 17 holdout trades are underpowered, and v1/v3 remain evidence of "no edge detected, underpowered," not a trading rule. Overall verdict remains **SHRINK**.
