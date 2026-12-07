# PREREG winter-2: D. Winter follow-up set (WINTER-2, 10 variants from 5 ideas), ten-year window. BACKTEST ONLY.

Written 2026-12-05 12:20-12:45 MST (America/Denver) by Crypto Backtester. No trades, no fund moves, no posting. Nothing in this set has touched real prices for outcomes at writing time.

## 0. Inputs and authority
- The Owner, Dec 5 2026 12:14 MST, relayed by Lead Brain (CFO): "try literally all five" (the five short-list ideas A-E of the review below). Queue as WINTER-2 after the current runs; backtest only; normal prereg, CODE LOCK, Overseer 3 key and Lead Brain key. decisions.md (sha de683de0... at 12:19 MST) has NO row for this approval yet; the authority is Lead Brain's relayed message. Flagged in the review packet.
- Idea source: references/2026-12-05-d-winter-fractal-economics-review.md (sha256 e85ea79990313fedf7bb26e298d4c891401c472aaf5d396dfa203675806359d3 at 12:19 MST), section 4 short list (A cycle-phase DCA filter, B Fibonacci-gap DCA, C FractalWave-length windows, D cross-coin harmonic ranking, E phi-damped compression run) and section 3 (their descriptions); anchored Fibonacci day counts (section 3, "Other") are DESCRIPTIVE ONLY here.
- House rules reused (no locked file edited): the WINTER-CYCLE prereg (2026-12-04-winter-cycle/PREREG.md sha 1d6367e3036ce544c519634b41246e941fa338d326a04ad82d2560cd80ba0efa) sec 3 frozen spectral method, rules 1-12, TAU = ln(100), NKEEP = 3, phi tolerance 3%, doublings excluded; its Amendment 1 (O3 reporting: R:R labels, INSUFFICIENT SAMPLE wording, raise-only DSR); the locked round-2 engine/stats/cost model (via the winter-cycle phi_common.py sha check of the 9 round-2 modules); COST-RULE 2326 Kraken-primary; four-mood fm_guardlib.py two-key logic (after the latest CODE LOCK and AMENDMENT row; review prefix in description or note; distinct Overseer 3 and Lead Brain rows); Binance.US fee file backtests/_shared/fees/BINANCEUS-FEES.md sha f4f003b198eb0ccf10d672ba768fac4ddc99c47a225096c51408b7aaa60ff551 (sensitivity only, read at run time).
- Reused code, byte-identical copies of the LOCKED winter-cycle files (winter-cycle CODE-HASHES.sha256 sha dd1b06a8...): wc_common.py c65791ad..., wc_spectral.py 9b291cee..., phi_common.py cc450c95..., phi_signals.py d3219df6..., wc_synthetic.py 5f45d7ee..., null_tables.json 79c6926f... (prereg/WINTER-CYCLE-COPY-SHAS.txt).

## 0b. SOURCES.md citation (sources-first rule)
- references/SOURCES.md section "### D. Winter market-theory review sources — added 2026-12-05 12:15 MST (America/Denver), the Owner approved Firecrawl for this review (t328u/t329u)", header line 306, entries lines 307-314 (fractaleconomics.net 308, goldenmean.info home and /stockmkt/ 309, the MOU and the two PDFs 310, /coincidence/ 311, fractalfield.com 312, fractalwave.works how-it-works and 2019 results 313, unreachable sites 314). Line 307 links the review report that defines ideas A-E. SOURCES.md sha256 c6aa424ee4c0291ec5d156356f63249cf7a1e1dcc3f85fd1cdc2704d67d1871a (314 lines) at 12:19 MST.
- Earlier Winter entries reused by inheritance: the WINTER-CYCLE prereg sec 0b (SOURCES lines 76-83, 199-207, 218-222).
- Note: no SOURCES line names "WINTER-2" or the five tests by name; the citation is the review-sources section plus the review it links. If Overseer 3 or Lead Brain requires a dated SOURCES line naming WINTER-2, it is added by Brain Architect (SOURCES owner) and cited by a dated amendment before any real-data run.

## 1. Labels; what a result may be called
- All 10 variants: SCREEN. Best possible status "CANDIDATE (SCREEN), viewed window, forward confirmation required". The word "confirmed" appears in no verdict.
- Fewer than 100 scored trades (or paired buys) in a block: "INSUFFICIENT SAMPLE (n < 100): no verdict on edge", never a bare FAIL and never "pass". The verdict column then reads "INSUFFICIENT SAMPLE" with the gate table beside it.
- Power labels from Appendix A (sec 12): UNDERPOWERED-BY-COUNT, AT-RISK, OK-BY-COUNT. Expected UNDERPOWERED: W2-C-FW-PHI (null phi-pair rate about 0 at W 40-90, sec 3c) and W2-E-COMP-4h. They still run; their results are labelled UNDERPOWERED.
- Every verdict line carries: label; "SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not" (SURV tag); the mixed Block A note (sec 2); the split-move disclosure (sec 2); BTC/ETH/SOL secondary; cluster count beside every cluster t.
- Descriptive only (no gate, no Holm, no DSR, never a verdict): anchored Fibonacci day counts (sec 3f), every book-level DCA dollar figure, the 2022-2027 and 2026 windows, BUS rows, maker and gross rows.

## 2. Data, window, blocks, universe
- Prices: Coinbase Exchange public USD candles (1h, 1d) through the LOCKED round-2 ten-year snapshot backtests/round2-2026-12/data-snapshot-10y (MANIFEST-10y.tsv sha 4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb), read in place, every listed parquet re-hashed at run time. Kraken spread proxy: data-snapshot-10y/aux/kraken_touch_spread_2026-12-03.csv (2026-12-03 snapshot used for every year; historical spreads NOT MEASURED). No Binance price data (none needed). Coinbase prices with Kraken costs (basis mismatch disclosed, not modelled).
- Window: 2017-01-01 07:00 UTC (1483254000) to END_EXCL 2026-12-04 07:00 UTC (1796367600). SPLIT = 2024-01-01 17:00 UTC (1704128400). Trading variants (ideas C, D, E): Block A = signal-bar close < SPLIT; Block B = SPLIT <= close <= END_EXCL; trades open at block end are right-censored (reported, not scored).
- DCA variants (ideas A, B): blocks are calendar months (UTC). Block A = months 2017-01..2023-12 (84). Block B = months 2024-01..2026-11 (35). December 2026 is excluded (the 7-day window passes END_EXCL). DISCLOSED: the M1 buy of 2024-01-01 00:00 UTC is 17 h before SPLIT and is assigned to Block B with its month.
- Split ratio 70/30 by time: Block A 2017-01-01 07:00 .. SPLIT = 2,556.42 days of 3,624.00 (70.54%).
- DISCLOSURE: the split moved to 2024-01-01 17:00 UTC at 14:16 MST on 2026-12-04 after ten-year lookback outcomes existed (round-2 Amendment 4); this set inherits it.
- BLOCK A IS MIXED: 2022-01-01..SPLIT was viewed by earlier studies; 2017-2021 is not known to be viewed, not verified. Block B is fully viewed. Block A of WINTER-CYCLE (same spectral rule, 200-day windows) has train results that the review author read (WC-STRONG-HALF 503 train trades, mean about -0.02% per trade; PHI variants about 60-70 trades). That contaminates ideas A and D (same W = 200 rebuild) at the level of "the rule's average daily behaviour", not their exact entries.
- Universe: the 27 snapshot coins, point-in-time by listing (a coin enters after its first real bar plus warm-up; no back-fill). SURVIVORSHIP BIAS (2026 list, dead coins absent) disclosed, not repairable from free data. For paired DCA deltas the bias acts on both legs. BTC/ETH/SOL is the secondary book of every variant (the review's original reading of A and B).
- No parameter is tuned on either block. There is no grid. Every number below is fixed before any real-data count.

## 3. Variants (Holm family m = 10)
Frozen spectral method = WINTER-CYCLE PREREG sec 3 rules 1-12 (log close, OLS detrend, periodic Hann taper for power, random-walk whitening by g_W, TAU = ln(100) strong local peak at k >= 2, NKEEP = 3 by tapered power, phi pair within 3% excluding doublings 2/4/8, rebuilt wave from the UNTAPERED kept bins, "turning up" = r(W) - r(W-1) > 0 AND r(W-1) < 0, projected-move filter max_{n in [W, W-1+H]} r(n) - r(W-1) >= ln(1.03), 5% stop, no profit target, decision at the close of bar t, fill at the next 1h open). g_W for W = 200 from null_tables.json (copied); for W = 40, 50, 60, 70, 80, 90 from code/null_tables_w2.json (synthetic only, built by make_null_tables_w2.py, sha 4be2ddcd399c8e2031154196e96be5eae8f85136f10a261ad3ba8186538f268d, seeds 26261222 + W and 36261222 + W, 20,000 walks per W).

| # | variant | idea | unit | rule (short) |
|---|---|---|---|---|
| 0 | W2-A-DCA-PHASE | A | paired monthly buy vs M1 | first UTC day d in 1..7 whose 200-day rebuilt wave is turning up; else day 7 |
| 1 | W2-B-FIBGAP-13 | B | paired buy vs M1 of its month | buy every 13 days from 2017-01-01 00:00 UTC |
| 2 | W2-B-FIBGAP-21 | B | same | every 21 days |
| 3 | W2-B-FIBGAP-34 | B | same | every 34 days |
| 4 | W2-B-FIBGAP-55 | B | same | every 55 days |
| 5 | W2-C-FW-STRONG | C | trade (1d) | windows 40-90 d, strong dominant cycle 9-19 d, turning up, 3% filter, hold one full cycle, 5% stop |
| 6 | W2-C-FW-PHI | C | trade (1d) | W2-C-FW-STRONG + phi pair in the firing window |
| 7 | W2-D-RANK-TOP3 | D | trade (1d) | coin in the day's top 3 by dominant-cycle strength (W 200, no threshold), turning up, 3% filter, half cycle, 5% stop |
| 8 | W2-D-RANK-TOP5 | D | trade (1d) | same, top 5 |
| 9 | W2-E-COMP-4h | E | trade (4h) | 3 consecutive zigzag swings each 0.618 +- 10% of the one before, long on the upside breakout |

### 3a. W2-A-DCA-PHASE (idea A)
- Budget: $100 per coin per eligible month for every DCA scheme (M1 and X). A coin-month is ELIGIBLE iff the coin's first daily bar is at or before month start - 200 days (point-in-time; same eligibility for every DCA variant and for M1).
- M1 (control, the yardstick): buy at the open of the 1h bar at 00:00 UTC on day 1 of the month.
- X: for d = 1..7, the decision for day d uses the 200-day window of daily bars ENDING with the bar of day d-1 (closes at 00:00 UTC of day d; nothing later). Day d qualifies iff that window is valid (no NaN), has >= 1 strong cycle (rules 5-6) and is turning up (rule 9). X buys at 00:00 UTC on the FIRST qualifying day; if none, on day 7 (the review's fallback). No projected-move filter (the review's rule A has none). Same dollars, same number of buys as M1.
- Fill: open of the 1h bar at the scheduled instant if it exists with volume > 0; else the first such bar within the next 6 hours; else the PAIR is dropped and counted (never filled by another price).
- Scored unit: one pair (coin, month). Paired log advantage g = ln(P_M1 / P_X) (> 0 = X bought cheaper). Per-fill costs are identical proportions of both buys, so g is the same on every cost row (pass/fail, 2x, maker, gross, BUS); book-level dollar figures per row are descriptive.

### 3b. W2-B-FIBGAP-g, g in {13, 21, 34, 55} days (idea B)
- Schedule: buy instants A0 + j x g days, j = 0, 1, ..., A0 = 2017-01-01 00:00 UTC (calendar rule, no data). A coin buys at an instant iff the instant's month is an eligible coin-month (sec 3a) and lies in Block A or B months.
- Dollars per buy: $100 x g / 30.4375 (the same dollar rate per unit time as M1).
- Pairing: each buy is paired with the M1 buy of the SAME coin and calendar month; g_pair = ln(P_M1 / P_X). A buy on day 1 has g_pair = 0 exactly (kept, counted). Fill rule as 3a.
- The review notes that Winter's pages give no day counts; this is the team's reading of "phi-timed", not a Winter rule. Expanding-gap (x 1.618) versions: FIXED HERE, NOT REGISTERED (about 12-15 buys per coin; descriptive at best).

### 3c. W2-C-FW-STRONG and W2-C-FW-PHI (idea C, daily bars)
- Windows W in {40, 50, 60, 70, 80, 90} daily bars ("roughly 40-90 day windows"), every one computed at every bar (no choice among them is tuned).
- Window W FIRES at bar t iff: valid; dominant strong cycle k0 > 0 with period P0 = W / k0 in [9, 19] days inclusive; turning up (rule 9); projected-move filter (rule 10) with H = floor(1.0 x P0 + 0.5) bars. PHI version: additionally a phi pair among the window's kept strong cycles (rule 7).
- Signal at t iff at least one window fires; the SMALLEST firing W sets the hold. Exit: H = one full dominant cycle (FractalWave average hold about 17 days; review C "hold one full cycle"), 5% stop on 1h bars, no profit target. Cooldown 1 daily bar. Warm-up 90 daily bars.
- "9-19 trading days" in the FractalWave sample is applied as 9-19 calendar days on 24/7 crypto daily bars (team reading, disclosed).
- FW's rebuilt-wave PRICE TARGET is FIXED HERE, NOT REGISTERED: the locked engine enforces the team R:R >= 1.5 at entry; with the 5% stop a target needs a projected move >= 7.5%, which would silently turn the 3% filter into 7.5%. Kept as WINTER-CYCLE (time exit + stop). Overseer 3 may require it by amendment before any run.
- Synthetic null rates (null_tables_w2.json): strong dominant cycle with period 9-19 d per window: W40 0.01195, W50 0.0195, W60 0.0216, W70 0.03005, W80 0.03015, W90 0.04665; with a phi pair: W40 0.0, W50 0.0, W60 0.0, W70 5e-05, W80 5e-05, W90 5e-05. W2-C-FW-PHI is therefore expected UNDERPOWERED-BY-COUNT.

### 3d. W2-D-RANK-TOP3 and W2-D-RANK-TOP5 (idea D, daily bars)
- Each daily bar t, for every point-in-time eligible coin (valid 200-day window; warm-up 200 bars): score = whitened power e_{k*} of its dominant local peak k* (highest tapered power among local peaks of e at k >= 2, NO threshold; WINTER-CYCLE "ka"). Rank coins by score (ties: ticker order).
- The day ranks only if at least 2N coins are eligible that day (N = 3 or 5), so the top N always excludes at least as many coins as it keeps ("top 20 of 500"); else no signal that day.
- Entry for a coin in the day's top N: turning up (rule 9) on the rebuilt wave of its top 3 local peaks (no threshold), projected-move filter (rule 10), exit after half the dominant period (rule 11 HALF, H = floor(0.5 x 200 / k* + 0.5)), 5% stop, no target, cooldown 1 bar.
- The engine's global cap of 5 positions and one position per coin apply (sec 6).

### 3e. W2-E-COMP-4h (idea E, 4h bars)
- Pivots: the locked phi-designs zigzag (phi_signals.zigzag_pivots: 3 x Wilder ATR(14), per contiguous segment, 40-bar segment warm-up; a pivot is usable only from its confirmation bar's close).
- Pattern at the confirmation bar cf3 of pivot p3: the last four confirmed pivots p0..p3 (alternating) give swings h1 = |v1 - v0|, h2 = |v2 - v1|, h3 = |v3 - v2|; COMPRESSION iff h2/h1 and h3/h2 are both within 10% (relative) of r = 0.618 ("3+ swings each about 0.618 of the last"; tolerance 10% fixed up front, the review's 3%-vs-10% choice).
- U = the value of the latest H pivot among p0..p3; L = the value of the latest L pivot among p0..p3.
- Long entry: the first 4h bar t with cf3 <= t <= cf3 + 30 whose close > U, provided no 4h close < L happened in [cf3, t] and no new pivot was confirmed in (cf3, t]. Downside breakouts (close < L first) are counted and reported, not traded (spot venue: short side not measured).
- Exit: stop at L (stop_frac = (c_t - L) / c_t), target h1 above the fill (tgt_frac = h1 / c_t, "the spring releases the first swing"), max hold 30 4h bars, cooldown 6 bars (phi-designs 4h convention). The engine's R:R >= 1.5 rule applies and its skips are reported.
- Volume-swing version: FIXED HERE, NOT REGISTERED. 1h version: NOT REGISTERED (the locked native-bar builder has no 1h bars).

### 3f. Anchored Fibonacci day counts (DESCRIPTIVE ONLY)
- Anchors: the three BTC halvings 2016-07-09, 2020-05-11, 2024-04-20 (00:00 UTC; dates fixed by the protocol schedule, not by price). Offsets F in {21, 34, 55, 89, 144, 233, 377} days. Reported: BTC log return from the daily close of anchor + F to the close 21 days later (where both exist before END_EXCL), and, as a reference, the mean and quantiles of all 21-day BTC log returns over the window. No p-value, no gate, no Holm, no DSR. Pivot-based anchors: NOT MEASURED (no fixed pivot rule in the sources).

## 4. Engine, risk block (trading variants C, D, E)
- LOCKED round-2 engine.run_book with its CostModel extended by the winter-cycle WCCost (BUS rows). Native bars: 1d = UTC daily candle, 4h from 4 complete 1h bars; fill at the first 1h open of the next native bar (6 h tolerance, else skipped). Risk: 0.5% of marked equity at the stop, 1x gross cap, $10 minimum notional, global cap 5 positions, one per coin, 2% America/Denver-day portfolio stop, R:R >= 1.5 at entry, tie-break signal time then ticker. Long only. $1,000 book per block.

## 5. Costs
- PASS/FAIL row per coin (Kraken-primary, COST-RULE 2326): max(2 x 0.80% + measured spread RT, 0.70%) round trip; 2x HURDLE row = 2 x pass/fail, its own simulation. 8 coins without a Kraken measurement (APT ATOM ETC FIL HBAR NEAR POL SHIB) use the fee-only 1.60% (lower bound, labelled).
- SENSITIVITY rows (never a gate): maker 0.80% + measured; gross; 0.70% / 1.40% references; BUS_TT = 2 x Binance.US base taker + the same Kraken measured spread RT and BUS_TT_2X = 2 x BUS_TT, the taker read at run time from backtests/_shared/fees/BINANCEUS-FEES.md (line "BUS_BASE_TAKER_PCT"); the guard REFUSES if that file's sha256 is not in a PREREG-LOG row containing "BINANCEUS-FEES". No Binance.US value is written in this file or the code.
- DCA: every buy is charged half the row's round trip on its notional; the book-level liquidation at block end is charged the other half. Paired g is cost-invariant (sec 3a).

## 6. Gates (per variant, per block; trading on the pass/fail row)
- G1 n >= 100 scored trades (DCA: paired buys).
- G2 t > 3 in Block A AND Block B. Trading: cluster-robust t of mean net return on equity, clusters = 14-day (1d) / 7-day (4h) calendar blocks of entry time (locked stats.cluster_t). DCA: cluster-robust t of mean g, clusters = calendar months (all coins' pairs of a month form one cluster).
- G3 mean net > 0 on pass/fail AND on 2x (DCA: mean g > 0; cost-invariant).
- G4 Holm (m = 10, explicit) adjusted PRIMARY control p < 0.05. Zero-trade variants enter at p = 1.
- G5 EVERY gating control p <= 0.05 (sec 8).
- G6 DSR >= 0.95 at N_CUM = 340 (= 330, the highest cumulative trial count on PREREG-LOG at writing (four-mood RUN COMPLETE 11:51 MST, phi-designs RUN COMPLETE 12:06 MST), + 10 here). Raise-only: the driver accepts --cum-trials N with N >= 340 and uses the larger; if a higher count is on the log at the CODE LOCK, the CODE LOCK row states it and the code constant is raised before hashing. Also reported (never gating): DSR at n = 10 and at 330. Trading variants: daily pass/fail book returns, var_sr across the 5 trading variants. DCA: monthly mean-g series, var_sr across the 5 DCA variants (convention disclosed: units differ from the daily-return DSR).
- G7 PBO (CSCV, S = 16) <= 0.5: trading set (5 daily series) and DCA set (5 monthly mean-g series, months with no pair = 0), per block.
- Block passes iff G1-G7 all hold. Overall CANDIDATE (SCREEN) only if both blocks pass. n < 100 in a block -> INSUFFICIENT SAMPLE (sec 1). A pass only on a sensitivity row is one line and stays FAIL.

## 7. Holdout discipline
- Train (Block A) runs first, all 10 variants with all controls -> results-train.json (refused if it exists). Holdout (Block B) runs ONCE (results-holdout.LOCK written before it starts; refused without results-train.json). Final -> results.json, results.md. No rule, parameter or tolerance is changed between train and holdout; a defect found after the holdout starts is fixed by a dated amendment and the first holdout output stays in the record.

## 8. Controls (1,000 draws each, identical engine, costs and caps; p = (1 + #{control >= observed}) / (1 + draws), one-sided; zero-trade control = mean 0)
- DCA-PHASE: PRIMARY random-day: each pair's X day replaced by a uniform day in 1..7. Gating also: phase surrogate (uniform random phase offset per frequency bin added to the kept cycles before rebuilding; power and strong set unchanged; the day rule re-run) and shuffle (each coin's sequence of chosen day offsets circularly shifted across its months by one random offset).
- FIBGAP-g: PRIMARY random-day-in-month: each buy moved to a uniform UTC day of its calendar month (same coin, month, count). Gating also: random anchor offset (A0 shifted by a uniform integer 1..g-1 days, same g).
- FW-STRONG / FW-PHI: matched random entry (per coin and block, as many bars as signals, uniform without replacement over eligible bars where some window has a dominant local peak with period 9-19 d without threshold; hold = one full period of the smallest such window), shuffle (circular shift of each coin's signal bars within its eligible block bars; holds kept), phase surrogate. PRIMARY: phase surrogate for FW-STRONG; non-phi placebo q ~ U[1.30, 2.00] excluding [1.52378, 1.71812] replacing phi in rule 7 for FW-PHI (then all four gating).
- RANK-TOPN: PRIMARY random rank (each day, N coins drawn uniformly among the eligible coins instead of the top N by score; rest of the rule identical). Gating also: phase surrogate, matched random entry (eligible bars of eligible coins, half-period hold without threshold), shuffle.
- COMP-4h: PRIMARY placebo ratio r' = 1/q, q ~ U[1.30, 2.00] excluding [1.52378, 1.71812] (replaces 0.618; tolerance unchanged). Gating also: matched random entry (eligible 4h bars, stop and target fractions drawn by permutation from the variant's own block signals), shuffle (circular shift; fractions kept).
- Seeds: numpy default_rng(26261205 + 100000 x block + 1000 x variant index (sec 3 order) + control id); ids 1 primary, 2 random entry / random day, 3 shuffle / offset, 4 phase surrogate, 5 bootstrap.

## 9. Statistics and reports (per variant, per block)
- Trading: trade count, win rate, total return and net $ of the $1,000 book, max drawdown, daily Sharpe and x sqrt(365), mean net per trade, cluster t (clusters), trade-level t, every control p, Holm p, DSR (340, 330, 10), PBO, block bootstrap of clusters (10,000, 95% CI), skips (incl. R:R), per-coin table, BTC/ETH/SOL secondary, uncapped signal-level series, median hold, walk-forward folds by calendar year (fixed parameters). R:R label (Amendment 1 of WINTER-CYCLE): W2-C and W2-D have no profit target (time exit + 5% stop): "R:R not defined at entry (time exit); engine R:R check passes trivially"; W2-E has an explicit target and the engine's R:R >= 1.5 skip count is reported.
- DCA: pairs, share with g > 0 ("win rate"), mean g, median g, cluster t (months), pair-level t, control ps, Holm p, DSR, PBO, month-cluster bootstrap CI (10,000); book level per row: dollars invested, final value, net $, total return on invested, max drawdown of the marked book, monthly Sharpe of the book, and the same for M1; delta vs M1; BTC/ETH/SOL secondary; buy-and-hold (C3, lump sum at block start, one pass/fail round trip) per coin and equal-weight basket.
- Baselines for every variant: buy-and-hold of the equal-weight basket and of BTC, ETH, SOL per block; matched random / random-day controls (sec 8).
- Descriptive windows: fresh books for the full ten years, 2022-01-01 00:00 MST..END_EXCL and 2026-01-01 00:00 MST..END_EXCL on pass/fail, 2x, maker, gross and BUS rows.

## 10. Synthetic self-test (must pass before the CODE LOCK; code/selftest_w2.py; selftest/selftest-results.json)
Units (null tables for the new windows, 9-19 d band bins, schedules and fills, pairing, DCA eligibility, compression detector on crafted pivots, cost rows incl. BUS parsing, Holm m = 10, cluster t by month); NO-LOOKAHEAD (truncation invariance and future-perturbation invariance of every variant's signals or DCA choices at two cut dates); PLANTED (a 40-day cycle: DCA-PHASE g > 0 with random-day p <= 0.05; a 14-day cycle: FW-STRONG detects with all gating controls p <= 0.05; planted cycles in 4 of 12 coins: RANK-TOP3 picks the planted coins more often than chance); NULL (pure random walks: no variant passes G5); GUARD (refusal cases: no lock row, single key, combined row, NOT CLEARED, wrong review prefix, 8-hex PREREG prefix, rows before the lock or before an amendment, distinct keys accepted). Self-test controls use reduced draws (stated in the results file).

## 11. Power (Appendix A, counts only)
- code/count_w2.py on Block A only, after this file is hashed and logged (refuses otherwise). Trading: UPPER = per-coin entries spaced by >= cooldown + 1 bar, no cap; LOWER = one position per coin held its full hold plus cooldown, global cap 5; UNDERPOWERED-BY-COUNT if UPPER < 240 (= ceil(100 / 0.41761), Block B / Block A ratio of the round-2 window); AT-RISK if LOWER < 240 <= UPPER; else OK-BY-COUNT. DCA: Block A pairs (and Block B pairs from the calendar and listing dates only, no price); UNDERPOWERED-BY-COUNT if Block A pairs < 100 or Block B pairs < 100, else OK-BY-COUNT. It computes no return, P&L, stop or g. A count never changes a rule.

## 12. Guard and run discipline
- Code (locked by prereg/CODE-HASHES.sha256, chmod 444, its sha in a PREREG-LOG row "winter-2 CODE LOCK" after the self-test passes): wc_common.py, wc_spectral.py, phi_common.py, phi_signals.py, wc_synthetic.py, null_tables.json (copies), make_null_tables_w2.py, null_tables_w2.json, w2_signals.py, w2_dca.py, w2_pipeline.py, w2_guardlib.py, run_w2.py, final_w2.py, count_w2.py, selftest_w2.py, and selftest/selftest-results.json. No __pycache__ (sys.dont_write_bytecode = True everywhere).
- run_w2.py refuses unless, AFTER the latest of (last "winter-2 CODE LOCK" row, last winter-2 AMENDMENT row), PREREG-LOG has two DISTINCT rows whose description column names "winter-2 clearance" and contains the word CLEARED (no NOT CLEARED / UNCLEARED anywhere in the row), each quoting the first 12 hex of this file's sha256 and the SAME review sha prefix (>= 8 hex, --review): one naming Overseer 3 and not Lead Brain, the other naming Lead Brain and not Overseer. The CODE LOCK row must quote the CODE-HASHES sha (first 8 hex). At run time it re-verifies every CODE-HASHES file, this file's sha, the 9 locked round-2 modules, every MANIFEST-10y parquet and the manifest sha, and the BINANCEUS-FEES rule, before any price is read.
- Compute: nice -n 19, at most 2 worker processes; touches no other backtest folder or process.

## 13. Contamination
| study | viewed | overlap |
|---|---|---|
| WINTER-CYCLE (W 200 rule, 6 variants) | train results read by the review author; holdout in progress at writing | ideas A and D reuse its W = 200 rule; idea C uses the same method at W 40-90 (not run before) |
| phi-designs (PHI-SWING etc.) | results filed (0 of 7) | idea E uses the same zigzag pivots; the 3-swing compression run is not one of its rules |
| ten-year DCA (M1, M2, C3, timing grid) | yes | ideas A and B are judged against M1 as there; the grid was day-of-month and weekday timing, not Fibonacci gaps or a wave filter |
| quiet-volatility breakout | yes | compression without phi; different rule |

## 14. Open / not satisfiable
- Historical Kraken spreads: proxy only. Short side: not measured (spot venue). SOL before 2021-06-17: not measured. Delisted coins: absent. Winter's own threshold and cepstrum step: proprietary; TAU is the team's stand-in. FW price target: not registered (sec 3c). decisions.md row for the Owner's 12:14 approval: absent at writing.
- Overseer 3 may require changes; they come as dated amendments before any real-data run.
