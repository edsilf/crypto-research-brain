# M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour)

[← back to the catalog index](../METHODS-CATALOG.md) · Category: **Golden ratio / D. Winter phi** · Status: **tested**

## CFO's note

This is a pilot of a described Winter harmonic rule: take a long price window, keep the strongest repeating waves, and project them forward; later versions add a golden-ratio filter or move to 4-hour bars. The idea is that those harmonics can forecast the next move. No version showed evidence of an edge, and all were underpowered (for example 17 trades in one holdout, and 15 to 75 in another). One daily version was also degenerate (almost every trade used the same 50-day hold), and a simple always-long comparison did better. This hasn't worked so far in the small samples we have.

| Field | Detail |
|---|---|
| Also known as | backup-phi-winter-pilot; Winter harmonic pilot v1-v3; FractalWave forecast pilot |
| What it is | A pilot of D. Winter's described rule: take a 200-day FFT, flag days when the top three bins hold a large share of power, forecast the next move by extending those harmonics; v2 adds a phi-ratio filter between spectral peaks; v3 is a pre-registered 4-hour, long-only, multi-window test with Binance.US costs. |
| Where the idea came from | D. Winter / FractalWave descriptions (2011 MOU, fractalstock2.pdf, 2014 video). |
| Suggested by | Backup Crypto Researcher, Dec 3, 2026 (D. Winter idea) |
| Pre-registered / locked | v1 PREREG written 21:52 MST (hashed retroactively); v2 PREREG sha c19b4d6f... frozen 22:06 MST, never run; v3 PREREG sha f628dbc3... frozen 22:08:03 MST |
| Run dates | v1 run about 9:53 PM MST, v3 FINAL one run of 454 s, Dec 3, 2026 |
| PREREG file(s) | raw/research/backup-phi-winter-pilot/PREREG.md; PREREG_v3_2026-12-03.md |

## Results at a glance

- **Status:** tested (statuses: tested, running, queued, forward paper, descriptive only).
- **Power label:** underpowered (n = 17 in v1; n = 15-75 in v3, all under 100)
- **In plain words:** No evidence of an edge in any version; underpowered. v1 (daily, 0.70% round trip): holdout 17 trades, net +2.45%/trade (t 0.49, placebo p 0.259; the positive mean comes from 5 ETH trades), train 40 trades, net -3.66%/trade; the rule was degenerate (54 of 57 trades had a 50-day hold) and always-long did better. v1 naive phi flag never fired (0 days). v2 holdout: phi days hit rate 0.404 vs placebo mean 0.394 (46.5% of placebo targets did as well or better). v3 holdout: 8 cells, n = 15 to 75, every Holm-adjusted p = 1.0, excess over always-long between -0.39% and +0.33%, stop/target version -0.008R to -0.353R net per trade.
- **On disk now (raw/research/backup-phi-winter-pilot):** results.md: no; results-train: no; results-holdout: no; holdout LOCK: no
- **Results files listed:** raw/research/2026-12-03-backup-phi-winter-harmonic-pilot-test.md; raw/research/backup-phi-winter-pilot/results.json
- **Charts:** not in files
- **Related methods / re-tests:** [M-0034](M-0034-winter-fft-phi-coherence.md) Winter FFT phi-coherence (descriptive only); [M-0026](M-0026-winter-cycle-rules.md) Winter cycle rules (FFT cycle forecast family) (tested); [M-0031](M-0031-d-winter-phi-market-claims.md) D. Winter phi-market claims (Dec 3 review) (tested)

## Timing variants that change more than timing

These source variants list a non-empty "Other differences (not timing)" value that is not "none". They are not pure timing variants. Source: [`references/2026-12-06-timing-variants-blocks1-3.md`](../references/2026-12-06-timing-variants-blocks1-3.md).

- **M-0120-T2:** changes more than timing — not a pure timing variant: Top 10 harmonics plus trend

### Numbers pulled verbatim from the result files

<details><summary>Top of raw/research/2026-12-03-backup-phi-winter-harmonic-pilot-test.md (research note; first 40 lines)</summary>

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


</details>

## Fees: before and after, five cheapest venues

Supplied file: `ops/method_blocks/M-0120.venues.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Pilot v1 only (daily, 50-day hold, long or short by the phase flag); v2 and v3 kept no per-trade files that fit this view. Includes short trades: NOT EXECUTABLE BY the Owner on the short side. Source: `raw/research/backup-phi-winter-pilot/trades_<COIN>-USD.csv` (gross % per trade; read only). Team cost row = the pilot's own 0.70% round-trip base case (`results.json` net_0.7). All cells are far under 100 trades: INSUFFICIENT SAMPLE, descriptive only.

Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner's jurisdiction is not confirmed for them in that list. This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).

Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).

| cell | trades | before fees | team cost row (0.70% round trip) | Binance.US Advanced (0.02%/fill) | Kraken Pro (0.80%/fill) | Coinbase Advanced (0.90%/fill) | Fidelity Crypto (1.00%/fill) | Gemini ActiveTrader (1.20%/fill) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC / train | 17 | +13.193% | +12.493% | +13.153% | +11.593% | +11.393% | +11.193% | +10.793% |
| BTC / holdout | 10 | -0.920% | -1.620% | -0.960% | -2.520% | -2.720% | -2.920% | -3.320% |
| ETH / train | 15 | -21.583% | -22.283% | -21.623% | -23.183% | -23.383% | -23.583% | -23.983% |
| ETH / holdout | 5 | +12.856% | +12.156% | +12.816% | +11.256% | +11.056% | +10.856% | +10.456% |
| SOL / train | 8 | -2.348% | -3.048% | -2.388% | -3.948% | -4.148% | -4.348% | -4.748% |
| SOL / holdout | 2 | -0.771% | -1.471% | -0.811% | -2.371% | -2.571% | -2.771% | -3.171% |

## What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold

Not measured, with the reason as the Backtester wrote it in `backtests/2026-12-06-what-if-1-5-10/results.md` ("Not measured, with the reason"): tested as a small pilot with its own code (BTC, ETH, SOL daily and 4h; holdout n 15 to 75); trailing-window runner not built in this pass

## Rising, Sideways and Falling markets

Supplied file: `ops/method_blocks/M-0120.regimes.md`.

Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`).

**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels. Pilot v1 only (daily, 50-day hold, long or short by the phase flag); v2 and v3 kept no per-trade files that fit this view. Includes short trades: NOT EXECUTABLE BY the Owner on the short side. Source: `raw/research/backup-phi-winter-pilot/trades_<COIN>-USD.csv` (gross % per trade; read only). Team cost row = the pilot's own 0.70% round-trip base case (`results.json` net_0.7). All cells are far under 100 trades: INSUFFICIENT SAMPLE, descriptive only. Rule: REGIME-RULE view 1, coin label on the entry day.

| cell | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |
|---|---|---:|---:|---:|---:|---|
| BTC / train | Rising | 10 | +9.30% | +8.60% | 50.0% | too few to judge (under 30) |
| BTC / train | Sideways | 3 | +23.77% | +23.07% | 66.7% | too few to judge (under 30) |
| BTC / train | Falling | 4 | +15.00% | +14.30% | 75.0% | too few to judge (under 30) |
| BTC / holdout | Rising | 4 | +2.90% | +2.20% | 50.0% | too few to judge (under 30) |
| BTC / holdout | Sideways | 5 | +1.96% | +1.26% | 40.0% | too few to judge (under 30) |
| BTC / holdout | Falling | 1 | -30.62% | -31.32% | 0.0% | too few to judge (under 30) |
| ETH / train | Rising | 7 | -28.29% | -28.99% | 28.6% | too few to judge (under 30) |
| ETH / train | Sideways | 2 | +5.85% | +5.15% | 50.0% | too few to judge (under 30) |
| ETH / train | Falling | 6 | -22.90% | -23.60% | 50.0% | too few to judge (under 30) |
| ETH / holdout | Rising | 1 | +49.16% | +48.46% | 100.0% | too few to judge (under 30) |
| ETH / holdout | Sideways | 3 | -1.29% | -1.99% | 33.3% | too few to judge (under 30) |
| ETH / holdout | Falling | 1 | +18.99% | +18.29% | 100.0% | too few to judge (under 30) |
| SOL / train | Rising | 4 | -13.68% | -14.38% | 75.0% | too few to judge (under 30) |
| SOL / train | Sideways | 1 | +3.63% | +2.93% | 100.0% | too few to judge (under 30) |
| SOL / train | Falling | 3 | +10.76% | +10.06% | 66.7% | too few to judge (under 30) |
| SOL / holdout | Rising | 0 | - | - | - | no trades |
| SOL / holdout | Sideways | 1 | -3.78% | -4.48% | 0.0% | too few to judge (under 30) |
| SOL / holdout | Falling | 1 | +2.24% | +1.54% | 100.0% | too few to judge (under 30) |

## Research trail

Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading.

| Date | Type | File | Notes |
|---|---|---|---|
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-batch-phi-winter.md` | mentions 4 line(s): L27, L29, L51, L68; e.g. “/ `2026-12-03-backup-phi-winter-harmonic-pilot-test.md` / v1 pilot plus v3 pre-registered test of a mechanical” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-phi-winter-fractalwave-forecast-2013-2015.md` | mentions 1 line(s): L52; e.g. “Full design, placebos and a pilot on Coinbase BTC/ETH/SOL daily data: `2026-12-03-backup-phi-winter-harmonic-p” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-phi-winter-harmonic-pilot-test.md` | listed in the catalog (results_path); spec file; mentions 6 line(s): L8, L11, L50, L87, L108, L197; e.g. “- Code, data pointer, pre-registration and outputs: `backup-phi-winter-pilot/`. It reads batch 04's Coinbase C” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-phi-winter-physics-basis.md` | mentions 1 line(s): L38; e.g. “The physics itself can't be tested with market data. The market rule can be tested, and the test does not depe” |
| 2026-12-03 | Research note | `raw/research/2026-12-03-backup-phi-winter-primary-sources.md` | mentions 1 line(s): L45; e.g. “See `2026-12-03-backup-phi-winter-harmonic-pilot-test.md`. It has a mechanical version of #2 and #4 (200-day F” |
| 2026-12-03 | Research note | `raw/research/backup-phi-winter-pilot/AMENDMENT-2026-12-03-v1-prereg-record.md` |  |
| 2026-12-03 | Research note | `raw/research/backup-phi-winter-pilot/AMENDMENT-2026-12-03-v3-a1.md` |  |
| 2026-12-03 | Research note | `raw/research/backup-phi-winter-pilot/AMENDMENT-2026-12-03-v3-a2.md` |  |
| 2026-12-03 | Research note | `raw/research/backup-phi-winter-pilot/PREREG_v2_2026-12-03.md` |  |
| 2026-12-03 | Research note | `raw/research/backup-phi-winter-pilot/PREREG_v3_2026-12-03.md` | listed in the catalog (prereg_path) |
| 2026-12-03 | Research note | `raw/research/backup-phi-winter-pilot/v3_pre_desc_copy_2026-12-03.py` |  |
| 2026-12-03 | Research note | `raw/research/backup-phi-winter-pilot/verify_v1_2026-12-03.log` |  |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-1/2026-12-03-backup-phi-winter-verdict.md` | mentions 2 line(s): L5, L144; e.g. “- Input: `raw/research/2026-12-03-backup-batch-phi-winter.md`, the four `2026-12-03-backup-phi-winter-*.md` no” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-2/2026-12-03-backup-batch-phi-winter-review.md` | mentions 2 line(s): L8, L144; e.g. “- backup-phi-winter-pilot/ (PREREG.md, README.md, pilot.py, phi_v2.py, results*.json, run*.log, trades_*.csv)” |
| 2026-12-03 | Overseer review / clearance | `raw/reviews/overseer-3/2026-12-03-backup-batch-phi-winter-review.md` | mentions 1 line(s): L5; e.g. “- Batch: `raw/research/2026-12-03-backup-batch-phi-winter.md` (index); notes `2026-12-03-backup-phi-winter-{pr” |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-phi-winter-pilot/PREREG.md` | listed in the catalog (prereg_path) |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-phi-winter-pilot/pilot.py` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-phi-winter-pilot/run.log` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-phi-winter-pilot/run_phi_v2.log` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-phi-winter-pilot/trades_ETH-USD.csv` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-phi-winter-pilot/v3.py` |  |
| ~2026-12-04 23:14 | Research note | `raw/research/backup-phi-winter-pilot/v3_out_train.log` |  |
| ~2026-12-04 23:15 | Study file | `backtests/2026-12-03-phi-coherence-fft/DEPRIORITIZED.md` | mentions 1 line(s): L6; e.g. “- A later design exists for a future session: `<brain-root>/raw/research/2026-12-03-backup-phi-win” |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-phi-winter-pilot/PROGRESS.md` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-phi-winter-pilot/README.md` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-phi-winter-pilot/phi_v2.py` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-phi-winter-pilot/prereg_hashes.log` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-phi-winter-pilot/results.json` | listed in the catalog (results_path) |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-phi-winter-pilot/results_phi_v2.json` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-phi-winter-pilot/trades_BTC-USD.csv` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-phi-winter-pilot/trades_SOL-USD.csv` |  |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-phi-winter-pilot/v3_desc.py` |  |
| ~2026-12-04 23:15 | Study folder (grouped) | `raw/research/backup-phi-winter-pilot/v3_desc_out/` | 2 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Study folder (grouped) | `raw/research/backup-phi-winter-pilot/v3_out/` | 4 files (code, logs, data, results csv, charts) |
| ~2026-12-04 23:15 | Research note | `raw/research/backup-phi-winter-pilot/v3_out_final.log` |  |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-method-variants-block2.md` | listed in the catalog (research_path); mentions 2 line(s): L71, L282; e.g. “Team files used for definitions (read only, not external sources): T1 `backtests/round2-2026-12/PREREG-round2-” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-timing-variants-blocks1-3.md` | listed in the catalog (research_path); mentions 1 line(s): L405; e.g. “### M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour)” |
| 2026-12-06 | Idea / reference note | `references/2026-12-06-variants-o3-fixes-da2a346d.md` | listed in the catalog (research_path) |
| ~2026-12-06 17:25 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L5; e.g. “M-0011 (Trend-and-momentum, long and short), M-0012 (Cross-section momentum, weekly), M-0013 (S1 short-only), ” |
| ~2026-12-06 17:25 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1745-first-two-rows/PREREG-TV-WINTER.md` | mentions 2 line(s): L68, L71; e.g. “### M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour)” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L28; e.g. “/ 18 / M-0120-T2 / M-0120 / Backup phi-Winter harmonic pilot (v1 daily, v2 p / tested / single cell (Researche” |
| ~2026-12-06 17:43 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L32; e.g. “- M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) (tested)” |
| ~2026-12-06 17:43 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1839-pre-lead-brain-list/PREREG-TV-WINTER.md` | mentions 3 line(s): L24, L25, L27; e.g. “### M-0120-T2 (parent M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L30; e.g. “/ 18 / M-0120-T2 / M-0120 / Backup phi-Winter harmonic pilot (v1 daily, v2 p / tested / single cell (Researche” |
| ~2026-12-06 18:40 | Study file | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L34; e.g. “- M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) (tested)” |
| ~2026-12-06 18:40 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg-bak-20261206-1842-pre-file/PREREG-TV-WINTER.md` | mentions 3 line(s): L27, L28, L30; e.g. “### M-0120-T2 (parent M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))” |
| ~2026-12-06 18:42 | Study file | `WHAT-WORKS-WHEN.md` | mentions 2 line(s): L72, L669; e.g. “/ M-0120 / Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) / tested; underpowered (n = 1” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/CELL-TO-PARENT-MAP.md` | mentions 1 line(s): L30; e.g. “/ 18 / M-0120-T2 / M-0120 / Backup phi-Winter harmonic pilot (v1 daily, v2 p / tested / single cell (Researche” |
| ~2026-12-06 18:42 | Study file | `backtests/2026-12-06-timing-variants/prereg/ELIGIBLE-PARENTS.md` | mentions 1 line(s): L34; e.g. “- M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) (tested)” |
| ~2026-12-06 18:42 | PREREG / plan | `backtests/2026-12-06-timing-variants/prereg/PREREG-TV-WINTER.md` | mentions 3 line(s): L27, L28, L30; e.g. “### M-0120-T2 (parent M-0120 Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour))” |
| ~2026-12-06 18:42 | Results | `backtests/2026-12-06-what-if-1-5-10/results.md` | mentions 1 line(s): L187; e.g. “/ M-0120 / Backup phi-Winter harmonic pilot (v1 daily, v2 phi filter, v3 4-hour) / tested / tested as a small ” |
| ~2026-12-06 18:48 | Results | `backtests/2026-12-06-sa-blocks-backfill/results.md` | mentions 1 line(s): L32; e.g. “`backtests/lookback-2026/ten-year/dca/outputs/*_ten_year_pf_daily.csv`; `backtests/lookback-2026/ten-year/outp” |

Trail size: 52 items. FINDINGS.md conclusion IDs mentioning this method: none found.

By type: Idea / reference note ×3; Overseer review / clearance ×3; PREREG / plan ×4; Research note ×29; Results ×2; Study file ×9; Study folder (grouped) ×2.

## Gaps

- None found by the builder.

_Generated by ops/methods_build.py on 2026-12-06 18:49 MST. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._
