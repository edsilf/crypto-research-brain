# D. Winter's market ideas compared with what the team has tested

Written 2026-12-05, about 12:20 PM MST (America/Denver). Research only: no trades, no PREREG, PREREG-LOG, FINDINGS or backtests file was touched. Free sources only. Wording is descriptive on purpose: it says what has or hasn't worked so far and what seems untested, not what to do.

## 1. What was read

| Site | Result 2026-12-05 | How |
|---|---|---|
| https://www.fractaleconomics.net/ (also http:// and http://www. tried) | https works; the two http:// variants returned HTTP 500 | WebFetch, curl |
| https://www.goldenmean.info/ and /stockmkt/ | works | WebFetch |
| https://goldenmean.info/coincidence/ | works | WebFetch |
| https://www.fractalfield.com | works | WebFetch |
| fractalwave.works (how it works, 2019 results) and the MOU / PDFs | re-read from the Dec 4 saved scrapes | local files |
| fractalwaveforecast.com, fractalpathways.com | no response | curl |
| goldenmean.info market/money/timing page search | only the three stock-market pages already known | one Firecrawl map call |

Firecrawl: 1 call (a map, no page scrapes). Everything else was WebFetch, curl or the Dec 4 scrapes in `raw/research/d-winter/`. Wayback was not needed. SOURCES.md has the new entries (appended).

**Main finding about the sources:** Winter's own sites hold one real market method (the FFT cycle forecast, section 2, ideas 1–8). fractaleconomics.net is about money and sharing philosophy and states no trading or timing rule. The "fractality in time" pages state no market dates or day counts. So there is less to test than the sites' size suggests, and most of the testable material was already used by WINTER-CYCLE.

## 2. Every testable market idea, with the source and how it compares

Source key: ESSAY = goldenmean.info/stockmkt (signed "Spring 96", later expanded); MOU = fractalpathMOU.html; PDF = FractalStockAnalysis.pdf / fractalstock2.pdf (2009–2010 charts); VIDEO = 2014 FractalWAVE talk (Winter and Roger Green, YouTube VobGOe-RHqg, uploaded March 8, 2014); FW = fractalwave.works (the licensed signal service).

Numbers below for WINTER-CYCLE are from `results-train.json` (train block only, Kraken costs). The final winter-cycle results.md did not exist at writing time, and a holdout run had started (results-holdout.LOCK present). The phi-designs numbers are from its results.md.

| # | Winter idea (quote or close paraphrase) | Where | Compared with our tests | How it did so far |
|---|---|---|---|---|
| 1 | Walking FFT of price **and volume** over windows of "3, 6, 9 to 12 months" ("walk that fft forward"); one PDF example uses 200 days | VIDEO, MOU 2a, PDF | **Tested, similar.** WINTER-CYCLE 1d, 200-day windows, plus MULTI on 91/183/274/365 days; demeaned log price, Hann, random-walk-whitened | 200-day variants: PHI-HALF 62 train trades (mean −0.03% per trade), PHI-FULL 67, STRONG-HALF 503. MULTI produced 1 signal. None positive after costs on a meaningful count |
| 2 | Keep a cycle only if its first, second, third harmonics pass a "critical threshold"; if the wave is chaotic, make no call | VIDEO, MOU 2b | **Tested differently.** Winter keeps his threshold private; the team used a stand-in (TAU = ln 100, about the 99% point of a whitened bin, top 3 kept) | The stand-in is the team's, not Winter's. Strong-cycle windows alone gave 503 train trades with mean about −0.02% per trade |
| 3 | Golden ratio between harmonics: ratios "not powers of 2 … like golden mean ratio" | MOU 2c, ESSAY | **Tested the same way in spirit.** WC PHI variants (pair of kept cycles within 3% of 1.618, doublings excluded); round-2 W; PHI-CONF; PHI-NEST | PHI-HALF and PHI-FULL: about 60–70 trades each in train, mean slightly negative. PHI-CONF-4h 71 train trades, −12.5%; PHI-NEST-4h 67, −7.4% |
| 4 | Golden ratio between amplitude peaks ("TWO: golden ratio between amplitude peaks") | ESSAY | **Tested differently.** WC-AMP (swing heights of the rebuilt wave) and PHI-SWING-S (price leg ratio) | WC-AMP 24 train trades (mean +0.03%, t 0.15, too few). PHI-SWING-S 250 train trades, −41%, t −4.9 |
| 5 | Same math on **volume** as on price ("both the volume change and price change") | ESSAY, MOU 2a | **Tested, too thin.** WC-PV (volume cycle must line up with a price cycle) | 4 train trades; can't be judged. Volume swings as phi-ratio legs are untested |
| 6 | Cepstrum (second-order spectrum) as the "coherence" score that says the wave is leaving chaos | ESSAY, VIDEO | **Not tested.** Prereg lists it as "no computable rule in the sources" | seems untested |
| 7 | Inverse-FFT the main harmonics, overlay in phase on price, "the rebuilt waveform … point[s] significantly to where its next predicted move is"; buy when it turns up, exit when it turns down, exit time known at entry | MOU 2d, VIDEO, FW | **Tested.** Rebuilt wave from top 3 cycles; enter when rising off below the midline; exit half or one full dominant cycle; 5% stop; long only | See 1–3. Median hold in WC-PHI-HALF was 3 days, much shorter than FW's average of 17 |
| 8 | Combine only the first two harmonics ("COMBINING 2 harmonics in inversing"; "amplitude of the first 2 harmonics" as the predictive size) | PDF | **Not tested** in that form (WC keeps the top 3 and uses the wave's direction, not its predicted amplitude as a target) | seems untested |
| 9 | Scan many markets, keep the "top 20 of 500" that look harmonic | PDF (fractalstock2) | **Tested differently.** Every coin is tested every day against a fixed threshold; no cross-coin ranking | seems untested as a rank |
| 10 | FractalWave signals: next-day entry, a target price, an expiry date, cycle lengths 9–19 trading days in the sample, average hold about 17 days, "potential profit of 3% and greater," 5% stop in its backtests, shorts allowed | FW | **Partly tested.** WC used the 3% projected-move filter and 5% stop; long only; windows of 200+ days; no price target | Windows that produce 9–19 day cycles (roughly 40–90 days) were not run. Shorts: spot long-only in WC; the shorts-futures set did not mention Winter in its files |
| 11 | Walk-forward only: "we can only use the data up to the point in time we are looking at" (Merrill Teemant) | ESSAY | **Followed** (causal windows, tested for lookahead) | n/a |
| 12 | Elliott/Prechter link: stock volume waves "whose duration and or volume approached golden mean" become predictable | ESSAY, /coincidence | **Tested differently.** PHI-SWING-T (time ratio), -S (size), -ST (both) on price legs | PHI-SWING-ST 36 trades, T 511 (−61%), S 250. Volume-based duration/size ratios untested |
| 13 | "Compression / implosion": a wave heading for self-organization shows "perfect damping" (successive peaks shrinking by the golden ratio, the caduceus shape) | ESSAY | **Not tested as written.** PHI-SWING looks at one retracement/extension ratio, not a run of 3+ successively shrinking swings; separate quiet-volatility-breakout test exists, without phi | seems untested |
| 14 | Frequencies that are golden-ratio powers of each other ("EKG harmonics … related by powers of PHI") | ESSAY | **Tested differently.** WC looks at pairs; PHI-NEST uses phi powers between timeframes; a three-peak chain (k, 1.618k, 2.618k) is not required anywhere | seems untested |
| 15 | Phi-spaced time projections after a swing | not explicit in Winter's own market text; the team's PHI-TIME design | **Tested** (PHI-TIME-4h and 1d) | 4h: 1,239 train trades, −87.6%, t −7.1; 1d: 211 trades, −19.6%, t −2.0; holdout also negative |
| 16 | Time "is now quantized and predictable – you can set your calendar"; a "spiral calendar" at the square root of the golden mean (1.272); golden-ratio Earth/Venus ratios | /coincidence, ESSAY | **Not tested.** No dates, day counts or anchors are given on the pages read; it is a statement, not a rule | nothing to test as written; a sqrt(phi) step is the only concrete number |
| 17 | Money should circulate; tax only on money that doesn't move; value rises as money changes hands | fractaleconomics.net | Not a market-timing rule. Closest crypto analogue would be on-chain circulation or velocity | no rule stated |
| 18 | "Bitcoin … a more efficient way to share" (Dec 20, 2016 note) | fractaleconomics.net | Commentary, no buy/sell rule | n/a |
| 19 | Forex (EURUSD) and other markets, per the video | VIDEO | Not applicable to the crypto-vs-USD data | n/a |
| 20 | CX: the phi designs' entries with Winter's cycle-length exit instead of ATR exits | team construction | **Tested** (7 variants) | Train block: CX-PHI-TIME-4h 1,289 trades (mean −0.12%, t −3.6); -1d 224 (t −1.5); -SWING-T 518 (t −4.1); -SWING-S 247 (t −3.1); -SWING-ST 36; -CONF 72; -NEST 71. None positive |

**Reading across:** the phi-designs set (0 of 7 passed, all negative after costs, 3 with too few trades) and the train block of winter-cycle both read as "this hasn't worked so far" on this universe and window. Some phi variants are near break-even before costs (for example PHI-NEST gross +7% in train), which says cost drag, not direction, is where the loss sits. The thinnest variants (WC-PV 4 trades, WC-MULTI 1, WC-AMP 24, PHI-SWING-ST 36) can't say either way. The weakness is the thin trade count, not a clean negative.

## 3. Untested ways to test it

Notes on every item: SURVIVORSHIP (2026 coin list) applies to coin sets of 27; Block A of the usual split is "mixed" (2022–2023 was viewed by earlier studies); anything added now raises the team's cumulative trial count (330 on the phi-designs report), which matters for DSR. The usual power need is about 240 train trades; DCA-timing tests are judged differently, by paired deltas against M1 (monthly on the 1st), M2 and C3 with block bootstrap, as in the ten-year DCA results.

### A. Winter's cycle as a DCA timing filter (strongest fit to the team's standard format)
- **Idea:** keep the monthly buy on the same budget, but within a small window each month (say the 1st through the 7th) buy on the first day when the BTC/ETH/SOL daily rebuilt wave (200-day window, same frozen spectral code as WINTER-CYCLE) is rising off below its midline; if no day qualifies, buy on the last day of the window. Same dollars and same number of buys as M1.
- **Alternative reading of the same idea:** use the dominant cycle's phase to pick the day within a 30-day window, not a yes/no filter.
- **Lookahead/hindsight risk:** low if the window uses only data up to that day (the existing code already refuses edge effects). Choice of window and filter must be fixed before any run.
- **Counts:** about 120 monthly buys per coin over ten years (about 60 for SOL, from June 2021). DCA is judged by paired deltas against M1, so 240 trades isn't the yardstick; the earlier timing grid ended inside a tight band, so a small gap is the plausible outcome and the interval will say so.

### B. Fibonacci- or phi-spaced recurring buys versus plain monthly
- **Idea:** same total dollars, buys spaced by Fibonacci day gaps (13, 21, 34, 55) or by gaps that grow by 1.618 after each buy, starting from a fixed calendar date (the window start), against M1/M2/C3. Winter's pages give no day counts, so this is a team reading of "phi-timed", not a Winter rule.
- **Lookahead/hindsight risk:** none if the start date is a calendar rule (window start or each Jan 1). Risk is the gap choice: keep it to 3–4 pre-registered gaps with Holm, no grid.
- **Counts:** a 21-day gap gives about 175 buys over ten years per coin; expanding-gap versions give far fewer (about 12–15 buys), so they would only be descriptive.

### C. Winter-cycle with FractalWave's own cycle lengths (short windows)
- **Idea:** windows that produce 9–19 day dominant cycles (roughly 40–90 day windows), enter on the rising trough, hold one full cycle, 5% stop, the 3% projected-move filter, and a rebuilt-wave price target as FW describes; report the strong-cycle-only version and the phi-pair version separately.
- **Hindsight risk:** the 9–19 day figure comes from FW's sample signals, not from our results; window lengths should be fixed from that, not tuned on Block A. The earlier train block was viewed, so the window length is not blind to it.
- **Counts:** the strong-cycle-only version likely has a few hundred to over a thousand train trades (WC-STRONG-HALF at 200 days had 503). The phi-pair filter is rarer at shorter windows (the prereg's own synthetic rate was 0.14% of windows at 91 days), so that version would likely again fall under 100 trades.

### D. Cross-coin "most harmonic" ranking
- **Idea:** each day rank the 27 coins by spectral strength of the dominant cycle (a continuous score, no threshold) and take positions only in the top 3–5 whose rebuilt wave is rising; it mirrors "500 stocks, keep the top 20."
- **Hindsight risk:** ranking uses only past data; the coin list is the 2026 list (survivorship).
- **Counts:** likely enough (hundreds to thousands) because there is no phi-pair gate; the 5-position cap in the engine binds first.

### E. Phi-damped compression run (the "caduceus" shape)
- **Idea:** three or more confirmed swings in a row where each swing is about 0.618 of the previous one (a shrinking spiral), with a volume-swing version, entering in the direction of the breakout.
- **Hindsight risk:** pivots are used only after confirmation, as in PHI-SWING; tolerance (3% vs 10%) must be fixed up front.
- **Counts:** probably lower than PHI-SWING-ST (36 at 4h in train), so likely under 100 on 4h; a 1h version has more bars (Coinbase 1h is in the snapshot) and might clear 100.

### Other, lower in the list
- **Cepstrum-style coherence score** (idea 6): a spectral-concentration or cepstral-peak measure replacing the TAU threshold. Moderate counts, but the score is the team's substitute, not Winter's.
- **sqrt(phi) = 1.272 time steps** (idea 16): the only concrete number on the time pages; code for PHI-TIME exists. Counts similar to PHI-TIME-1d (211 train).
- **Anchored Fibonacci day counts from major tops/bottoms or halvings** (21, 34, 55, 89, 144, 233, 377 days): has the highest hindsight risk (anchors known now) and very few events (three halvings and about four major turns in ten years), so it would be descriptive only, never a trade-count test. A point-in-time version would need a fixed rule for what counts as a "major" pivot, such as a weekly zigzag.
- **Shorts** (the turn-down mirror of everything above): the WC prereg marks it "not measured (spot venue)"; the shorts-futures set exists but did not mention Winter's rules in the files read.

## 4. Short list, by fit to the team's format and likely counts
1. A (cycle-phase DCA filter vs M1): fits DCA, low hindsight risk, about 120 buys per coin.
2. B (Fibonacci-gap DCA vs M1): fits DCA, about 175 buys at a 21-day gap, simplest to run.
3. C (FractalWave-length short windows): the one place Winter's service differs most from what WINTER-CYCLE ran; strong-cycle-only likely has the counts.
4. D (cross-coin ranking): likely enough trades; survivorship applies.
5. E (damped compression run): the most literal "compression" idea; trade count is the open question.

## 5. Limits
- Auto-captions and Winter's pages are philosophy-heavy; where a number isn't on the page it is marked as the team's reading.
- Winter keeps the threshold and the cepstrum step proprietary, so no test can be called "his exact method."
- FW's 2019 page claims 55.2% wins (315 trades, before commissions) against a 70–85% headline on the same site; it is a vendor hypothetical record.
- WINTER-CYCLE numbers above are train-only, pre-report. Check the final results.md before quoting them.
