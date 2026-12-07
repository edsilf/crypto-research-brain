# PREREG HX-COMMON (CB-5): four-gate harness, controls, and the common rules for the CB-5 trend set. BACKTEST ONLY.

Written 2026-12-06 15:20-15:27 MST (America/Denver; the PREREG-LOG row time governs) by Crypto Backtester. No trades, no fund moves, no posting, no messages. The harness code below was locked (file hashes) before this file; its self-test and 200-trial controls are run AFTER this file is hashed and logged. No real price has been read for an outcome. This file freezes the rules for all three CB-5 rule families (EMA cross, Donchian, TSMOM); the rule files PREREG-EMA-DONCHIAN.md and PREREG-TSMOM.md cite its sha.

## 0. Inputs and authority
- Task: The Owner via Lead Brain, relayed by the dispatching agent, 2026-12-06 ~15:00 MST ("Resume CB-5": finish the harness if it still adds value, write preregs under current rules, hash them in PREREG-LOG, plus a review packet; do not run train unless Overseer 3 and Lead Brain keys are in the log). decisions.md has no row for this relay; flagged in the review packet.
- Sources-first rule: references/SOURCES.md section "Validation gates and risk limits" (line 92) and "Trend-following with volatility targeting" (line 99), both sent by the Owner; SOURCES.md sha256 fb9a6ca1b7507755f315ef06afad48b18516321cd42440cfdc1a60eb5a2eafb5 (at 15:18 MST). Method credit: Timothy Masters, Permutation and Randomization Tests for Trading System Development (2020), and neurotrader888 (github.com/neurotrader888/mcpt); x_insider4 is only the prompt source. TSMOM: Moskowitz, Ooi, Pedersen, Time Series Momentum (via 51bodila's list). Idea notes: references/2026-12-03-ref-x_insider4-four-validation-gates.md (sha 5acaa280b838697e341f80f93cba887d188ad639b5ce9fcfc6f0d00dd98f60d8), section "Testable version for the Backtester".
- Binding rules reused unchanged: 70/30; no lookahead; COST-RULE-2026-12-03-2326 Kraken-primary (sha 1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c) with the 2x hurdle; ten-year window and split instant of round-2 Amendment 4 (sha b61b8e29536e47d9a8055c244edf290a11ddde5811368a58e49ad8642b8f1212); per-trade output and market-conditions split (the Owner, 12:54 MST Dec 5; findings/market-regimes/REGIME-RULE.md sha eb9264e764b4a49bb4c2fd2a43208a7598625fb62dc74ebb1bd137b6a61d7225); per-coin reporting on BTC, ETH, SOL and the smaller coins; 100+ trades and t > 3.

## 1. What this registers and what it does not
Registered: (a) the harness (`backtests/_harness/`, file hashes in CODE-HASHES.sha256, sha256 5eed63b3bebade3b4699ed93d40dd050175950d6a08d43e40e3b0d58d1ffccb1) and its controls; (b) the common run rules for three rule families: EMA cross (50 configs), Donchian (14), TSMOM with volatility targeting (10), 74 configs in all. Not registered: the exchange-netflow overlay (superseded, see STATUS-CB5-2026-12-06.md); a 4h or 1h version; high/low Donchian channels; stops or targets. The run driver is not written yet; it will be locked in a "cb5 CODE LOCK" row together with these harness files unchanged, and nothing runs before two keys.

## 2. Labels
- Every result is SCREEN. Block B (2024-01-01 onward) was seen by earlier team work (ten-year lookback, round 2), so a Block B pass is INFORMATION-ONLY; the word "confirmed" appears in no verdict. Best possible status for a family: "CANDIDATE (SCREEN), viewed window, forward confirmation required".
- n < 100 scored trades in a block: "INSUFFICIENT SAMPLE (n < 100): no verdict on edge", never a bare FAIL or pass.
- Long/short books: paper shorts, no borrow or funding modelled, "NOT EXECUTABLE BY the Owner, research only". No stop and no 0.5%-risk sizing: all families are "RISK-RULE-NON-COMPLIANT (no per-trade stop) SCREEN" (position capped at 1x notional per coin sleeve).
- Exceeding a limit or failing a gate changes the label only; rules and gates are never changed after the lock.

## 3. Data, window, split, universe
- Source: round2-2026-12/data-snapshot-10y/1d/<COIN>.parquet (Coinbase Exchange public daily candles, UTC midnight bars; suspensions removed; truncated at END_EXCL 2026-12-04 07:00 UTC, last daily bar opens 2026-12-03 UTC). MANIFEST-10y.tsv sha256 4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb; every parquet is re-verified against it at run time. No Binance, no Firecrawl, no Coin Metrics.
- Window start 2017-01-01 00:00 UTC (1483228800). Indicators restart at the window start (pre-window bars are not used, a conservative simplification: TSMOM-365 is flat for each coin's first 365 bars). A coin enters at its first real bar.
- Split: Block A = daily bars whose OPEN is before 2024-01-01 00:00 UTC (1704067200), i.e. closes up to the SPLIT of round-2 Amendment 4; Block B = bars from 2024-01-01 UTC to the last bar. Entries are assigned by fill bar; a trade open at a block end is dropped as right-censored (counted and reported). Block B is touched once (section 9).
- Universe: the 27 coins of the snapshot (AAVE ADA APT ATOM AVAX BCH BONK BTC DOGE DOT ETC ETH FIL HBAR LINK LTC NEAR PEPE POL SHIB SOL SUI TRUMP UNI WIF XLM XRP), membership is the 2026 list (survivorship disclosed). Series with a gap larger than one day are split into separate series at the gap, each restarting its own indicators: BCH (5-day gap at 2018-11-15 -> BCH-1, BCH-2) and XRP (905-day gap at 2021-01-19 -> XRP-1, XRP-2). Coins with no Block A bar (PEPE, POL, TRUMP, WIF) are Block B only. SOL before 2021-06-17: not measured. No back-fill.
- Block A bars per series (window start onward; counted from timestamps only, no price): BTC 2556, ETH 2556, LTC 2556, BCH 2199 (before the split into BCH-1/BCH-2), ETC 1972, XLM 1754, LINK 1649, ATOM 1448, UNI 1201, FIL 1118, AAVE 1112, ADA 1019, DOGE 942, DOT 929, SOL 928, XRP 866 (before its split), SHIB 844, AVAX 823, NEAR 487, HBAR 445, APT 439, SUI 228, BONK 18; Block B bars: 1068 for every coin listed before 2024-01-01, WIF/PEPE 751, POL 821, TRUMP 682. Total Block A 28,089 and Block B 27,569 coin-bars.

## 4. Costs (binding, unchanged)
- Pass/fail round trip per coin = max(2 x 0.80% Kraken Pro taker + measured Kraken touch/slippage round trip, 0.70%); cost per side = RT/2, charged on the notional traded at every fill (a flip long-to-short charges two sides). Measured term = max over the 2026-12-03 snapshots of buy plus sell cost at $300 (backtests/paper-fleet/data/kraken_touch_spread_2026-12-03.csv, sha256 fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581), applied as a proxy to every year (BTC 4.248 bps round trip); a coin with no Kraken measurement uses 1.60% fee only, labelled LOWER BOUND.
- Every result must also be positive at 2x this cost. Venue profiles (Binance.US-like etc.) are descriptive sensitivity columns only, never pass/fail.

## 5. Rule interface (families in the rule files)
- Signal from closes up to bar t; position held over bar t+1; fill at the OPEN of bar t+1; last bar marked at its close. hold[k] depends only on closes with index < k (proved by the truncation and perturbation tests L1 in the self-test).
- One position per series, at most 1x notional per coin sleeve; the portfolio is an equal-sleeve mean over the coins listed that day (flat sleeves count).
- A trade = a maximal same-sign run of a series; flips close one trade and open the next at the same fill; TSMOM rebalances inside a trade stay in the trade.

## 6. The four gates and the controls (harness validity)
Frozen constants (hx_gates.py): W = 1461 bars (four years); gate 1: best grid config on the first W bars, net of cost, annualised net Sharpe in [0.5, 6.0] and net PF >= 1.10; gate 2: 1,000 bar permutations of the first W bars (gaps and intra-bar moves permuted independently, first bar fixed), the whole grid re-optimised on each, p = (1 + #{permuted best >= real best}) / 1001, pass if p < 0.01; gate 3: rolling W-bar window, re-optimise every 30 bars, trade the next 30; pass if out-of-sample net mean per bar > 0 and net PF >= 1.05; gate 4: permute only bars >= W, 200 permutations of the whole walk-forward, p < 0.05 if the OOS stretch is under 730 bars and p < 0.01 if it is 730 or more. Statistic on every gate: net mean per-bar return after cost. A series needs at least W + 365 = 1,826 Block A bars for gates 3-4; otherwise gates 3-4 read "not measured: history too short" and the series cannot pass all four.
Controls (selftest.py --controls, synthetic only, N = 2,556 bars, Kraken-primary cost with BTC 4.248 bps, same B2/B4 as a real run, seeds 1..200, parameters in tests/CONTROLS-FROZEN.json):
- R3 negative control: 25 random-sign telegraph processes (EMA-20/50-like turnover) on GARCH null series: full four-gate pass rate must be <= 5% of 200 trials.
- R3b negative control: the real EMA grid on null series: <= 5% of 200.
- R4 positive control: the real EMA grid on a planted persistent drift (AR(1) drift, stationary sd 1.1%/day, rho 0.97) over GARCH noise: pass rate >= 80% of 200.
- Planted strength was calibrated on seeds 100001+ (tests/calibration-log.txt) and frozen before the control run; near-80% power at this strength is disclosed. If a control criterion is missed the harness is reported as not validated and the family results are labelled accordingly, never hidden.

## 7. Family-level step (pooled, Block A = train)
Per family (grid of its own configs, both sides):
1. Pooled daily series of every config (equal-sleeve, Block A). Pooled score = annualised Sharpe.
2. Plateau pick (hx_pool.plateau_pick): plateau score of a config = mean pooled Sharpe of configs of the same family and side within one grid step in every coordinate; pick the argmax; plateau check passes if >= 75% of the neighbourhood is positive and the neighbourhood median >= 0.5 x the pick's own score. No config is chosen on any other basis; no Block B number enters the pick.
3. Pooled in-sample permutation p (Gate P2): permute every coin's Block A bars independently, re-run the whole family grid, take the best pooled Sharpe; 1,000 permutations; p = (1 + #{perm best >= real best}) / 1001.
4. Holm over the 3 families (m = 3, one set-wide family of P2 p-values, including a family that cannot be run, entered as p = 1).
5. DSR (Bailey and Lopez de Prado) of the pick's pooled daily series at n_trials = max(371, highest cumulative N on PREREG-LOG at the run date) + 74 own configs = 445 at lock, raise-only; var_sr = variance of the non-annualised pooled Sharpe across the family's grid. Also shown at 371, 74 and 1.
6. PBO by CSCV (S = 16) on the pooled daily series of the whole family grid.
7. Timing control: pooled circular-shift p (200 draws, each coin's position path of the pick rolled by its own random lag inside the block); buy-and-hold baseline: equal-sleeve buy-and-hold of the same coins over the same block under the same cost rule (one entry, one exit).
8. Per-coin four gates (section 6) for every series with >= 1,826 Block A bars (expected: BTC, ETH, LTC, BCH-2 if its segment is long enough, ETC; the run reports the list), on the same grid; Holm-adjusted per-coin p-values (m = number of coin x family tests) are reported beside the raw ones as descriptive.

Team gates for a family on a block (hx_pool.team_gates): T1 n >= 100 pooled trades; T2 t > 3 where t = min(trade t, 14-day-cluster t); T3 mean net per trade > 0 at pass/fail and at 2x; T4 Holm(3) < 0.05; T5 DSR >= 0.95; T6 PBO <= 0.5; T7 timing-control p <= 0.05. Block A: T1-T7 all required for "train gates passed". Per-coin four-gate requirement: at least one series passes gates 1-4 on its raw thresholds in that family.

## 8. Reported numbers (every block, every family, every coin)
Trade count, win rate, total return (equal-sleeve compounded net), max drawdown, annualised Sharpe, t (trade and cluster), gross and net per trade, pass/fail and 2x rows, buy-and-hold baseline, timing-control p, per-coin table (BTC, ETH, SOL and the smaller coins; "not measured" where a coin has no bars or too few), long/short split for L/S configs, trades dropped as censored.

## 9. Block B (holdout), once
Only after train outputs are filed and hashed: the pick of each family (frozen by section 7 step 2 on Block A) is run once on Block B for all listed coins at pass/fail and 2x; the same statistics as section 8, T1-T3 and T7 evaluated; DSR/Holm/PBO are not recomputed on Block B. A family that did not pass the Block A train gates is still run once for the record, labelled "train gates not passed; holdout for the record". Block B label: INFORMATION-ONLY (seen window). Nothing is re-tuned after Block B is read.

## 10. Per-trade output, equity log, regimes
Every run writes results/<family>/per-trade-<block>.csv: series, coin, config, side, entry and exit bar open time (UTC and MST), entry and exit price, gross return, net return at 1x and at 2x, return on equity at entry, equity_after (equal-sleeve), regime label. Periodic equity snapshots (daily pooled equity per config pick) are saved; raw trade and equity data are never deleted. Final step writes the Rising / Sideways / Falling split (REGIME-RULE.md View 1) before and after fees with chart findings/market-regimes/charts/cb5_regime_split.png and a short block in results.md. Descriptive, never changes a verdict.

## 11. Keys, lock, compute
- The driver (not yet written) must call <brain-root>/ops/pretrain_clean.py 2026-12-06-cb5-trend-harness first, run with PYTHONDONTWRITEBYTECODE=1, and refuse unless, AFTER the latest "cb5 CODE LOCK" row, PREREG-LOG.md has two DISTINCT rows whose description column names "cb5 clearance" and contains the word CLEARED (and not NOT CLEARED / UNCLEARED), each quoting the first 12 hex of the sha256 of PREREG-HX-COMMON.md and the SAME review sha prefix of at least 16 hex; one row naming Overseer 3 and not Lead Brain, the other naming Lead Brain and not Overseer (hx_guard.two_keys; 14 guard cases in the self-test, including the case that the real log currently refuses).
- At run time it re-verifies every CODE-HASHES file, every PREREG sha, MANIFEST-10y and each parquet before any price is read. Compute: nice -n 19, at most 2 workers. DSR N is re-read from the log at each launch (raise-only) and stated in the run rows.

## 12. Contamination
| study | viewed | overlap |
|---|---|---|
| ten-year lookback S1 (M-0011: Donchian-48 plus EMA100 hourly with ATR stops, long and short) | yes, 2017-2026 | same idea family, different rule (1h, hybrid, stops); no daily EMA 20/50 cross, no Donchian-only, no TSMOM was run |
| round 2 and gross-six | yes | S1, S2, V3 trend books were only controls there |
| M-0011 holdout, Block B | yes | Block B is information-only for every family here |
| x_insider4 EMA 20/50 BTC 4h illustration | 1 line of text, no data | not used |

## 13. Not measured / open
Historical Kraken spreads (single 2026-12-03 snapshot used as proxy); short-side costs (spot venue: not measured); coins delisted before 2026 (absent); intraday Donchian highs and lows; the four-gate chain at coin level for coins with under 1,826 Block A bars; decisions.md row for the relayed task: absent at writing. Overseer 3 may require changes; they would be filed as new dated files before any run.
