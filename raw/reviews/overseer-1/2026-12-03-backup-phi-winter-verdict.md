# Overseer 1 verdict: Backup batch, D. Winter phi / Fourier-cycle method

- Date: 2026-12-03 (review finished about 22:20 MST)
- Reviewer: Crypto Overseer 1 (independent; no other overseer's verdict was read; only my own batch-04 verdict and audit were consulted)
- Input: `raw/research/2026-12-03-backup-batch-phi-winter.md`, the four `2026-12-03-backup-phi-winter-*.md` notes, and `raw/research/backup-phi-winter-pilot/` (PREREG.md, pilot.py, phi_v2.py, results, trades, logs)
- Researcher files were not modified. Scratch work is in `<workspace>/overseer1-backup-winter/`; scripts and logs are copied to `reviews/overseer-1/backup-phi-winter-audit/`.

## Overall verdict: SHRINK

Accepted:
- The hype rating of all of Winter's market material (primary sources, FractalWave Forecast 2013-2015, physics basis).
- The finding that Winter makes no testable crypto price claim.
- The finding that the pilot found no evidence of an edge. It reproduces byte-for-byte and I found no lookahead.

Shrunk or blocked:
- "No edge" should read **"inconclusive / underpowered"**. With 17 holdout trades the pilot can only see about +12.5 pp gross per trade. Observed was +3.15 pp gross, with a bootstrap 95% CI of -6.3 to +12.9. The pilot says this itself in its status line; the index headline ("no edge") is stronger than the evidence.
- The rule tested is a mechanical approximation of a secret method, not Winter's method. Any claim of "Winter's method fails" is out of scope.
- Nothing in this batch may advance to paper trading or live use. The rule has no stop, uses 50-day holds, trades shorts that spot venues cannot do, and has no positive evidence. Unknown on a safety check is REJECT for trading.

Nothing was loosened. The +2.45%/trade positive mean is not evidence (details below).

## Per-item verdicts

| Item | Researcher label | My verdict | What this means |
|---|---|---|---|
| Primary-source map (1996 essay, 2011 MOU, "19 of 20" PDF, 2014 pitch, Bitcoin 2016 paragraph) | hype | **ACCEPT hype rating. SHRINK one phrase.** | Dates, quotes and licensing text verified. "19 of 20 ... picked after the fact" is not supported as worded (see Source checks 1). Selection timing is unknown, and unknown is not credit. |
| "No testable crypto claim" (Bitcoin 2016 mention only) | n/a | **ACCEPT** | The Dec 20, 2016 Bitcoin paragraph is about governments and sharing; it has no price, level or timing. Not exhaustive across Winter's whole output; the researcher's own searches only. |
| FractalWave Forecast 2013-2015 (EURUSD 5-min curves, "80% there", 2014 video) | hype | **ACCEPT hype rating** | Hypothetical backtest curves, own disclaimer says so, no costs or capital stated, demo window overlaps the "walk-forward" window. Video transcript quotes not independently verified (see Source checks 4). |
| Physics basis (Planck x phi^N, Steorn, critiques) | hype | **ACCEPT hype rating** | The arithmetic reproduces (N=117.30 for the Bohr radius). The Steorn jury verdict and the 2019 critique exist. Irrelevant to the rule's testability, as the note says. |
| Pilot, main rule (200-day FFT, top-3 coherence flag, half-cycle exit), pooled holdout | weak, "no edge found" | **SHRINK to "inconclusive, underpowered"; REJECT for trading** | Reproduces exactly. No lookahead found. 17 trades; MDE about +12.5 pp gross per trade; n >= 30 criterion was unreachable by design. |
| Pilot, positive holdout mean (+2.45% net, +3.15% gross) | "driven by 5 ETH trades" | **ACCEPT as not evidence** | Ex-ETH: -0.90% gross (12 trades). Drop the single best trade: +0.27% gross, negative net. Long trades +7.75%, shorts -3.42%. The rule underperformed simply being long at the same entries (+5.97%). |
| Pilot, phi-ratio filter (v2, non-adjacent interpolated peaks) | no better than placebo | **ACCEPT the null with a caveat** | Holdout: 46.5% of placebo ratios >= phi (reproduced). Placebo was not density-matched; matched and non-overlapping variants give 36% and 50%. Train 25.6% (13.9% non-overlapping). Overlapping daily observations: about 16 independent 50-day blocks in the holdout. Underpowered, not "matches placebo" in a strong sense. |
| Pilot costs (0.70% round trip) | base case | **SHRINK**: wrong venue, immaterial | At 0 to 0.04% (Binance.US maker/taker per my batch-04 audit) holdout net is +3.15% to +3.11%, t = 0.62. The cost assumption doesn't change the conclusion; t stays far below 3. The venue fee tier is per owner. |
| Pre-registration | "frozen before any statistic" | **SHRINK**: plausible, not verifiable | See Pilot audit 1. No hash, file mtimes later than the stated times. |
| Backtester-grade designs (phase-randomized surrogates, volume, cepstrum, Kraken) | design | **ACCEPT as research candidates only** | Nothing run. Any run must meet the batch-04 list (matched placebo, immutable hash, Binance.US fees, Holm, 100+ trades, t > 3). |
| Winter's method for any trade, entry, exit or sizing | n/a | **REJECT for trading** | Secret math, no independent record, no stops, no testable crypto claim. |

## Source checks

All fetched 2026-12-03 from this box.

| # | Claim in notes | Check | Result |
|---|---|---|---|
| 1 | goldenmean.info/stockmkt/fractalpathMOU.html: licensing, "commission on gains", "mathematic details will remain secret", FFT of price and volume, critical-threshold harmonics, golden-mean ratio, inverse FFT in phase; dated 2011-01-17 | Fetched live (https works; plain http returned HTTP 500). Wayback `20181120id_` directory listing | **Verified.** All five components and the three business-model lines appear. `Last-Modified: 17 Jan 2011`. Listing shows 2011-01-17 16:05. "The Owner Kunkle ... IdentiPHI" present. |
| 2 | fractalstock2.pdf: 81 slides, created 2020-07-12; "500 stocks ... top 20 ... 19 of the 20 Predictions made - appear to have very usefully shown the correct investment"; "200 days" | Downloaded, `pdfinfo`, `pdftotext` | **Verified** (81 pages, Keynote, 2020-07-12). **Wording issue:** the slide says the top 20 were chosen because their harmonics "suggest predictability", which is a signal criterion, not an outcome criterion. The notes' "picked after the fact" and "chosen after the fact" are an inference, not on the slide. What the slide supports: no list of the 20, no dates, no returns, no baseline, "appear to" is subjective, and nothing shows the calls were logged before the outcome. "Example curves ... early instructional example." The hype rating stands on those grounds. |
| 3 | stockmkt.html signed "SPRING 96", Last-Modified 2008-09-25, in Wayback 2007-07-09 | Fetched; Wayback availability API | **Verified** ("SPRING 96" present; `Last-Modified 25 Sep 2008`; snapshot 20070709014418 exists). My batch-04 audit could not find "SPRING 96" in its fetch; this fetch did. |
| 4 | fractalwaveforecast.com: "80% there ... looking for investor(s)"; copyright; Sample Trades "walk forward test" 2008-01-01 to 2013-07-16 on 5-min history; demo account 2013-01-01 to 2013-07-09; disclaimer "hypothetical back test results"; "happens enough times" | Wayback 20141122075804 and 2016/2017 captures (`id_`) | **Verified.** Home: "We are 80% there, based on 2-3 years work ..."; copyright 2013-2014 (note says 2013-2015; trivial). Sample Trades and Disclaimer pages quote as stated. Caveat: the demo is described on the page as "executed on live data in a demonstration account", which the note reports correctly. Equity-curve figures ($10,000, 360 trades) are read from images; I did not open the images. |
| 5 | YouTube VobGOe-RHqg, uploaded 2014-03-08, 7:12 | YouTube page metadata | **Verified** (uploadDate 2014-03-08, lengthSeconds 432). **Transcript quotes not verified**: the transcript API blocked this box's IP. "Never says golden, phi, Fibonacci" is unconfirmed by me. |
| 6 | fractaleconomics.net "Update Dec 20,2016 - BITCOIN"; "bitcoin is a more efficient way to share"; "Aug 25, 2015 - updated June 2023" | Fetched live | **Verified.** No price, level or trade content. |
| 7 | goldenmean.info homepage: film Pi claim; "World rated 9.8 out of 10 by grok4"; "Aug 2025 ... physics vindicated and proven!" | Fetched live | **Verified.** |
| 8 | fractalfield.com: "Take a look at independent trades, statistics and proof of concept charts" | Fetched live | **Verified** (text present; no independent trades linked in what I read). The note's claim that it embeds the 2014 video: the string `VobGOe` was not found in the fetched HTML; not verified. |
| 9 | Planck x phi^N arithmetic; Bohr radius at N = 117.30 | Recomputed | **Verified** (117.304). |
| 10 | Steorn jury June 2009 (Irish Times, Gizmodo) | Both URLs return 200, headlines match ("fails jury vetting"; "Guilty (Of Not Working)") | **Verified.** Jury size (22) not re-checked. |
| 11 | Novella, NeuroLogica, 2019-03-11; "time cube redux"; "at no point do they put forward a testable hypothesis" | WebFetch | **Verified.** |
| 12 | Tenen v. Winter, 15 F. Supp. 2d 270, 1998-05-05, judgment $1,928.82, sales records to referee | WebFetch of Justia | **Verified.** Peripheral to market claims. |
| 13 | reddit r/askmath thread 2019-02-15; DoseNation quote | DoseNation returned 406 to curl; reddit not fetched | **Not verified.** Peripheral. |
| 14 | "No peer-reviewed test of Winter's method exists" | Not exhaustively checked by me | Plausible; absence claim. No contradicting source surfaced in my fetches. |
| 15 | Sources not reached by the researcher (factfind.html, fractalpathways.com, live fractalwaveforecast.com) | Live fractalwaveforecast.com via http returned HTTP 500 for me too; the Wayback capture works | Consistent with the note. The HTTP 500 on `http://goldenmean.info/...` pages is a plain-http artifact on this box; `https://` works. The "HTTP 500" caveat on Winter's sites is not a dead-site finding. |

## Pilot audit

### 1. Pre-registration
- `PREREG.md` states "Written 2026-12-03 21:52 MST ... BEFORE running any statistic." There is no hash or immutable copy.
- File times: `pilot.py` last modified 21:53:10, `results.json` 21:53:13, `phi_v2.py` 21:53:41, `results_phi_v2.json` 21:53:44, and `PREREG.md` and `README.md` 21:57:50. The pre-registration file was last edited after both runs.
- "Deviation 1" is stamped "added 21:56 ... before looking at any phi-variant return statistic", but the v2 results file was written at 21:53:44. Either the timestamp is wrong or the deviation text was written after the v2 result existed. It affects only the phi-ratio variant, not the main rule.
- The main rule (200 days, band 10 to 100, top-3 bins, 80th-percentile threshold, half-cycle exit, 0.70% costs, 70/30 split, success criterion) is a single parameter set, and `run.log` shows one run. I found no sign of tuning on holdout returns.
- Verdict: the pre-registration is **plausible but not verifiable**. The stated order of events conflicts with file times for the phi variant. I accept the main rule's single run on the researcher's word only because the result is a null, which gives no incentive to tune. Report this as a process flaw.
- The frozen success criterion required n >= 30 in the holdout, but the design's own expected n was about 17. The criterion was unreachable, so the "no edge found" label comes from the n rule as much as from the data.

### 2. Reproduction
`pilot.py` and `phi_v2.py` re-run from a scratch copy (about 2 s). `results.json`, `results_phi_v2.json`, all three `trades_*.csv` and `run.log` are **byte-identical** to the researcher's. Reported numbers match: holdout 17 trades, hit 0.471, gross +3.15%, net +2.45% at 0.70%, t(net) 0.49, placebo p 0.259 (0.2585); train 40 trades, gross -2.96%, p 0.662. Input CSV checksums match batch 04's `checksums.md5`.

### 3. Lookahead
- Signals use `lc[t-W+1:t+1]` only. Causality test: I perturbed all prices after a random day t0 (25 random days per asset) and recomputed S and the forecast direction at t0. **0 of 75 mismatches.**
- The 80th-percentile threshold q is computed from train-period S only (no returns). Train trade exits can run up to 50 days into the holdout; entries and thresholds are unaffected.
- The forecast is built from the same window ending at t, extrapolated from index n-1. No future data in the FFT, detrend or taper.
- Cycle parameters (200 days, band 10 to 100, top-3, 80th percentile) are fixed and not tuned. Verdict: **no lookahead found.**
- Minor: peaks are chosen on the Hann-tapered spectrum but amplitude and phase come from the untapered FFT. This is a design inconsistency, not a leak. Final daily candle is partial, but no trade uses it (last entry 2026-08-18 for ETH, 2026-08-05 for BTC).

### 4. What the rule actually does
- The dominant bin is the band's slowest component (period 100 days) on 70% (BTC), 86% (ETH) and 82% (SOL) of days. As a result, **54 of 57 trades have H = 50 (the clip), 3 have H = 33**. The "exit after half the dominant cycle" rule collapses to a fixed 50-day hold.
- The q80 threshold on S is 0.857 to 0.873 for the top-3 of 19 bins, so the flag mostly means "a smooth, low-frequency window".
- Net effect: the pilot tests a fixed-50-day, detrend-and-extrapolate rule. It is a loose reading of Winter's description. His proprietary thresholds and 3/6/9/12-month windows were not reproducible, because the math is secret by his own MOU.
- No stop exists. Worst close-to-close adverse move within the 17 holdout trades: -44.8%, -34.0%, -23.4%, -19.0% (the 4 worst). The 0.5% risk-per-trade and stop-with-every-buy rules cannot be applied without redesign. 7 of 17 holdout trades were shorts and 22 of 40 train trades, which spot Coinbase and Binance.US cannot do.

### 5. Placebo construction
- Placebo A (random direction, 2,000 draws): symmetric, so mean about 0. It ignores drift, so it was mis-specified, but the error is lenient for this rule: the rule underperformed an always-long baseline (below).
- My drift-aware checks: shuffle-direction placebo across the 17 holdout trades gives p = 0.34 (the pilot's was 0.26). Holdout gross +3.15% versus +5.97% for always-long at the same entries (excess -2.82 pp). Across all 57 trades: -1.14% vs +17.3% always-long.
- Phi variant (`phi_v2.py`): the 43 placebo targets are evenly spaced, with a +/-3% window each. Placebo counts range 156 to 538 (train) and 52 to 152 (holdout), so they are **not density-matched** to phi's 328/166. 7 placebo windows partly overlap the phi window. I re-ran with (a) n within 30% of phi's: holdout 22 placebos, 36.4% >= phi; train 27 placebos, 22.2%; (b) non-overlapping placebos only: holdout 50.0%, train 13.9%. In train, phi looked mildly better (hit 0.555 vs 0.504 placebo mean; 25.6% of placebos >= phi); in the holdout it looked worse (0.404 vs base 0.512). The holdout drop is shared by all ratios (placebo mean 0.394), so it is not phi-specific. Neither period passes any threshold. Hit rates use overlapping days; the holdout phi sample is about 16 independent 50-day blocks, which gives a standard error of about 12 pp, not the 4 pp that 166 days implies.
- Placebo choice matches the issue my batch-04 audit raised for T3/FFT designs (density matching). Here it changes numbers but not the verdict.

### 6. Costs, multiple testing, trade independence
- Costs: 0% / 0.70% / 1.30% run. At 0.04% round trip (Binance.US 0.02% taker each way) the holdout net is +3.11%, t = 0.62. Costs aren't what drives the null.
- Multiple testing: one parameter set, one primary pooled test (plus per-asset and phi reports). No correction needed for the single test; the per-asset and phi numbers are descriptive.
- Independence: trades are non-overlapping per asset only. BTC, ETH and SOL trades overlap in time and are correlated, so the effective n is below 17. Train and holdout both contain mostly 50-day holds in the same market regimes.

### 7. Power: is "no edge" right?
- Holdout trade SD (gross) 20.7 pp; all 57 trades SD 41.6 pp.
- Minimum detectable gross mean (one-sided 5%, 80% power): **+12.5 pp per trade at n = 17**; +13.7 pp with the 57-trade SD.
- Observed +3.15 pp gross is about a quarter of that; bootstrap 95% CI for the holdout gross mean is -6.3 to +12.9 pp.
- To detect +2.45 pp per trade at SD 20.7: about 440 trades (80% power), about 640 for t > 3.
- Team bar of 100 trades and t > 3: at SD 20.7, +6.2 pp per trade is needed; at SD 41.6, +12.5 pp. Daily BTC/ETH/SOL with 50-day non-overlapping holds produced 57 trades in total over the full history, so this design cannot reach 100 trades without more assets, intraday bars, or shorter horizons.
- **Call: "inconclusive / underpowered", not "no edge".** The pilot found no evidence of an edge; it cannot exclude a small one, and it cannot exclude a large negative one either (train was -2.96% gross, all trades -1.14%).

### 8. The +2.45% mean
Not evidence. Concentrated in 5 ETH trades (+12.86% gross, SD 32.2); BTC -0.92% (10 trades) and SOL -0.77% (2 trades). Ex-ETH 12 trades: -0.90% gross, -1.60% net, t = -0.41. Removing the single best trade: +0.27% gross. Longs +7.75% (10 trades) versus shorts -3.42% (7), consistent with a rising holdout (always-long same-entry mean +5.97%). SOL's descriptive 0.849 hit rate on flagged holdout days rests on 53 overlapping days, about 2 trades. It would not survive the 0.5%-risk, stop and R:R rules because it has none.

## Errors and issues found

1. "19 of 20 ... chosen/picked after the fact from 500" (index, primary-sources note) is an inference. The slide selects on harmonic strength; selection and call timing are unknown. Reword to "selection and call dates not shown".
2. Pre-registration: file mtimes post-date the runs, and Deviation 1 is stamped after the v2 results file was written. The phi variant's "before any return statistic" claim is not verifiable. No hash. The unreachable n >= 30 criterion.
3. Index headline "no edge" and "placebo matched" overstate: use "inconclusive / underpowered", with MDE about +12.5 pp per trade.
4. Pilot's dominant-period/half-cycle rule collapses to a 50-day hold in 54 of 57 trades; "half the dominant cycle" is the clip. Not stated in the write-up.
5. Placebo A ignores drift; phi placebos not density-matched and overlap the phi window (conclusions unchanged).
6. Holdout hit-rate statistics treat overlapping daily observations as independent (SE about 4 pp stated implicitly; about 12 pp realistically).
7. Index says "Winter's market claims are about stocks and forex, never crypto price" and that fractalfield.com embeds the 2014 video. The first is supported by what I found. The second: `VobGOe` was not in the fetched fractalfield.com HTML. Unverified.
8. Source-note details: FractalWave copyright is "2013-2014" on the home page (note says 2013-2015); transcript quotes unverified; DoseNation and reddit not verified (peripheral).
9. Plain `http://goldenmean.info/...` returns HTTP 500 from this box while `https://` returns 200, so the "HTTP 500" caveat applies to the protocol used, not necessarily the site. The note's other 500s (factfind.html, live fractalwaveforecast.com) were not re-tested over https.

No errors found in the reported arithmetic. Every number in `results.json` and the write-up tables matched my recomputation.

## Agree or conflict with the main Researcher's batch 04

- **Agrees:** both find no edge for phi/Fibonacci-flavoured rules on Coinbase BTC/ETH/SOL data and rate Winter's market material hype. Neither finds a crypto price claim by Winter.
- **Agrees with my batch-04 verdict:** the FFT "phi coherence" idea that I marked REJECT-for-trading (untested) now has a pilot, which stays underpowered. It stays REJECT for trading. The daily-bar result is the same as batch 04's daily T1/T4: no evidence either way.
- **Adds:** Winter's real rule is a Fourier-cycle forecaster (phi is the story, not the filter), confirmed from the 2011 MOU I fetched. Batch 04 had called the FFT idea untested; this batch ran a pilot of it.
- **Conflicts (minor):**
  - Batch 04 lists Winter's market material as having "no tests"; this batch finds hypothetical EURUSD curves from 2013-2014. Both are hype and neither is evidence, so no change in rating.
  - Batch 04 dated Teemant's "untested" note to "after 2008"; this batch dates it to about 2011-01-05 from the Wayback directory listing. I verified the 2011-01-05 listing date for `harmonicanalysis.html` (same listing as the MOU).
- **Process:** batch 04 pre-registered before the run with checksums; this pilot's pre-registration is weaker (item 2 above).

## Constraints for any follow-up (blocks only, nothing loosened)

- No trading use until a backtest passes: matched placebo, immutable pre-registration hash, Binance.US fees (0% / 0.02%) plus measured spread and slippage, long-only on spot, a stop with every entry sized at 0.5% risk, R:R >= 1.5, 100+ trades, t > 3, Holm across variants. Then 30 days paper, then small size, then the Owner's approval.
- Drift-aware placebos (shuffled direction, always-long, phase-randomized surrogates), not random-sign only.
- If run, use more assets, shorter horizons or intraday bars to reach 100+ trades; this daily 50-day design cannot.

## Audit artefacts
`reviews/overseer-1/backup-phi-winter-audit/`: `audit.py` and `audit.log` (causality test, H distribution, long/short, ex-ETH, bootstrap, power, always-long, MAE), `audit_phi.py` and `audit_phi.log` (phi placebo matching), `rerun.log`, `rerun_phi_v2.log`. Fetched sources and the full reproduction are in `<workspace>/overseer1-backup-winter/` (`run/`, `src/`).

# Re-review 2026-12-03

- Review finished 22:48 MST.
- Input: the revised index and four notes (each with a "revision 2026-12-03" change log) and `backup-phi-winter-pilot/` (PREREG_v3, amendments, `prereg_hashes.log`, `v3.py`, `v3_out/`). Researcher files were not modified. Other overseers' verdicts were not read. A note mentioning "Overseer 3's -84% short" was checked only against the v1 trade files I already had.
- Scratch: `<workspace>/overseer1-backup-winter/v3rerun/` (byte-identical FINAL rerun). Log copied to `reviews/overseer-1/backup-phi-winter-audit/v3_rerun_final.log`.

## Overall verdict: still SHRINK

Nothing was loosened. I still accept the hype ratings, the finding that Winter makes no testable crypto price claim, and that there is no evidence of an edge. The v1 and v3 results remain **inconclusive / underpowered**, and the method remains **REJECT for trading**.

v3 is a real improvement over v1 (hashed prereg, long-only 4h bars, interior peak, drift-matched and surrogate baselines, a stop/target version, Binance.US costs). It still fails every frozen pass rule: holdout n = 15–75, all Holm p = 1.0, all |t| ≤ 0.63, and momentum beat the time-exit rule in every window.

## Per-fix status (errors from my first review)

| Earlier error | Status |
|---|---|
| "19 of 20 … picked/chosen after the fact" | **Fixed in the body and bottom line** (top 20 of 500 selected by harmonic strength; outcome is an unlogged "appear to have shown" judgment, no list, dates, returns or baseline). **Residual:** the index table still calls it a "cherry-picked hit count." |
| PREREG.md edited at 21:57:50 after the runs; "Deviation 1" stamped 21:56; no hash | **Fixed.** `AMENDMENT-2026-12-03-v1-prereg-record.md` admits the retroactive hash, the 21:57:50 typo edit, and that "21:56" was written from memory. PREREG.md itself was left unedited, as claimed. |
| Headline "no edge" overstated a low-power null | **Fixed.** Index, v1 write-up and v3 all use "no evidence of an edge; underpowered (inconclusive)." v3's frozen rule says n < 100 is inconclusive; every cell is below that. |
| Half-cycle exit collapsed to a 50-day hold (54 of 57 trades); not stated | **Fixed.** Honest-reporting section and amendment: 54 of 57 at the H = 50 cap (16 of 17 holdout, 38 of 40 train); band edge on 78.6% of days (7,390 of 9,406). That pooled share sits inside the 70–86% per-asset figures I reported. |
| Placebo A ignored drift; phi placebos not density-matched; overlapping days treated as independent | **Fixed as caveats.** v1 now reports the always-long comparison (holdout +5.97% vs the rule's +3.15%; train +22.12% vs −2.96%) and labels phi v2 descriptive. My density-matched (36.4%) and non-overlapping (50.0%) re-runs are cited and not re-run. v3's primary statistic is excess vs a same-horizon always-long baseline, plus random-flag shifts and phase-randomized surrogates. |
| FractalWave copyright "2013-2015" vs "2013-2014" on the 2014 home capture | **Fixed.** Notes now say 2013-2014 on the 2014-11-22 home capture, and 2013-2015 on the 2018 sub-page captures. |
| Plain http 500 vs https 200 on goldenmean.info | **Fixed.** |
| Video transcript, reddit, DoseNation unverified | **Mostly fixed in the notes** (transcript marked "not independently verified"; reddit and DoseNation tagged unverified / 406). **Residual:** the index bottom line still states as fact that the 2014 video never says golden ratio, phi or Fibonacci. |
| "His method" vs a mechanical reading of a secret method | **Fixed.** |

## Hash chain and v3 procedure

I recomputed sha256 of every file named in `prereg_hashes.log`. All eight hashes match the log exactly, including v1 `1c6caaf2…`, v2 `c19b4d6f…`, v3 `f628dbc3…`, a1 `c16f51eb…`, a2 `118b7ab8…`, post-fix `v3.py` `f8709d8a…`, and `results_FINAL.json` `0c5391a3…`.

File mtimes (America/Denver):

| Time | File |
|---|---|
| 22:06:13 | PREREG_v2 (never run; no v2 code or outputs exist) |
| 22:08:03 | PREREG_v3 (mode 444) |
| 22:08:10 | amendment a1 (header time only) |
| 22:10:55 | `results_TRAIN_run1_blockbug.json`, then a2, then the surviving `v3.py` (16 ms apart) |
| 22:11:04 | `results_TRAIN.json` (fixed bootstrap; 9 s later, matching the train log) |
| 22:18:44 | `results_FINAL.json` |
| 22:19:23 | `prereg_hashes.log` rewritten with the FINAL hash |

v3-a2 was made before the holdout was touched. The TRAIN and block-bug result files contain no holdout cells. The only fields that change between the bug run and the fixed TRAIN run are `p_boot` and `boot_ci_mean_excess`. Means, n, and t are identical. The bug run's CIs have width 0 (every trade in block 0; p_boot is 0 or 1), which matches the stated `asi8` unit error. The fix implements the 30-day block rule already in PREREG_v3. Seeing train counts (57–78) and inferring holdout n < 100, without changing the band or horizons, is not rule-tuning.

"Frozen before any v3 code" is consistent with the tree (prereg at 22:08:03; surviving `v3.py` is the post-a2 file at 22:10:55) but is not independently proven: the pre-fix source was not kept, and `prereg_hashes.log` was rewritten at 22:19:23 rather than kept as an append-only contemporaneous log. The mtimes still support the sequence.

## v3 audit

I reran `v3.py FINAL` from a scratch copy (1,114 s on this box vs 454 s in their log). `results_FINAL.json` is **byte-identical**.

Reported holdout figures match the file: time-exit excess +0.33 / −0.38 / −0.39 / −0.24% per trade; stop/target net −0.008R to −0.353R; excess vs the same stop/target at every bar +0.03R / −0.12R / −0.05R / +0.03R; Holm p = 1.0 in all eight cells; p_shift 0.39–0.89; p_surr 0.37–0.60; max |t| = 0.63 (W1080 B); n = 15, 35, 46, 75; momentum baseline above the rule's net in every window; W2160 A train excess +3.90% (n = 57, p_boot 0.0257 in the TRAIN file, written up as 0.026) vs holdout −0.24%; buy-and-hold BTC −17.0%, ETH −52.7%, SOL −33.6%. No cell passes. Signals use the window through bar t and enter at the open of t+1. TRAIN masks holdout H so holdout returns are not computed. I did not find lookahead.

Costs: the 0.154% round trip (2 × the Cult of Money $1,000 SOL snapshot of 0.077%, applied to all assets) is **above** my Binance.US BTC/ETH floor of 0.14% and **below** my SOL floor of 0.18%. Flag it. It cannot flip this null: every holdout net is already near zero or negative, version A excess is invariant to a common cost, and version B net R stays negative at the 0.30% and 0.70% stress costs.

Version B's planned target is exactly 1.5R, which meets R:R >= 1.5 as a design. Time-stop exits can realize less than 1.5R; that is disclosed. After costs, a target fill is slightly under 1.5R.

Minor implementation notes, not leaks: the "interior peak must exceed both neighbours" check is only implied by "max in band and not at the edge" (ties are not excluded); surrogate prices use close-to-close under the prereg's `open(t+1) = close(t)` convention, while the live rule uses actual opens.

## The −136.4% short, reconciled

Different metric and different sample; both figures are right.

- My first review's **−44.8%** is the worst **close-to-close adverse excursion (MAE)** among the **17 holdout** trades, path-wise, direction-adjusted. The worst **completed holdout trade P&L** is −34.23%, which matches their "worst holdout trade: −34.2%."
- Their **−136.4%** is the worst **completed train trade P&L**: ETH short entered 2020-11-27, H = 50, from close 519.07 to 1,227.14 on 2021-01-16, a +136.411% price rise. I verified it from `trades_ETH-USD.csv` and the daily CSV. The next-worst train short is BTC 2020-12-01 at −89.0%. The −84.3% ETH short of 2017-01-19 also exists in that file (close 10.42 to 19.20, +84.26%); I did not open Overseer 3's review.

A −136% short P&L is a real un-capped arithmetic result on that bull-run move. It is not a realizable 1x spot trade: Binance.US spot cannot short, and a 1x short is not capped the way a long is at −100%. A futures short would have been liquidated well before −136%. This is one more reason v1 shorts cannot be used, which v3 correctly drops by going long-only.

## Remaining or new issues (none loosen the verdict)

1. Index table still says "cherry-picked hit count" for "19 of 20."
2. Index bottom line still asserts the 2014 transcript never uses golden ratio / phi / Fibonacci, while the note now marks those quotes unverified.
3. SOL was costed at 0.154% RT, below my 0.18% SOL floor. Cannot flip the null.
4. Pre-fix `v3.py` was not kept; `prereg_hashes.log` was rewritten after FINAL. Sequence is supported by mtimes, not by an append-only log.
5. Physics note says Tenen v. Winter was "not re-checked by Overseers 1/2." I did verify the Justia decision in the first review. Peripheral.
6. a1's title says "22:09" but the hash log and mtime are 22:08:10; already noted in their PROGRESS.md.

No arithmetic errors were found in the revised tables. The v3 result does not conflict with my batch-04 verdict or with this file's first review: the FFT rule is now tested and still has no evidence of an edge, and it stays REJECT for trading.
