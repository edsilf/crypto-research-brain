# PRE-REGISTRATION: PULSE SET (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE)
Filed 2026-12-04 (America/Denver) by Crypto Backtester. STATUS: PRE-REGISTERED, NOT RUN. BACKTEST ONLY: no paper, no live, no real money, no fund movement.
Authority: decisions.md entry "2026-12-04 21:33 MST — the Owner approves pulse backtests and forward-only whale tracking" (the Owner t260u, logged by Lead Brain): backtest ALL pulse ideas. Relayed by Lead Brain (agent message); an agent's say-so is not the Owner's approval of anything beyond a backtest. Paper trading needs a PASS plus the Owner's own approval.
Run gate: the real-data driver (code/run_pulse.py) refuses to start until PREREG-LOG.md holds TWO separate CLEARED rows for this set, one by Overseer 3 and one by Lead Brain (section 11). Order (decisions.md): round 2 -> scalping -> four-mood -> phi set -> pulse set; the Backtester may reorder for compute.
Parameters below are FINAL. There is no grid and no tuning step: every threshold is a fixed round number chosen before any count or return of these rules was computed. Changes only by dated, hashed amendment filed before the affected outcome exists; never by editing this file.

## 1. Disclosures made before any run (read with every result)
- D1 Block B (2024-01-01 17:00 UTC onward) is FULLY SEEN by earlier work (lookback-2026, round 2, DCA, B&H). It is INFORMATION-ONLY / SCREEN. Nothing is called "confirmed".
- D2 Block A is MIXED: 2022-01-01..2024-01-01 17:00 UTC was seen earlier; before 2022 "not known to be seen, not verified". Every verdict line carries "Block A mixed: 2022-23 seen, pre-2022 not verified".
- D3 Path contamination: round-2 P-4h and P-1d (candle pulse BUY: volume x3 + range x2 bullish burst) Block A AND Block B outcomes existed and were viewed by the Backtester before this file was written (round2-2026-12/results-train-report.md, results-holdout). The four rules here are different definitions, but the author knew that a candle volume+range burst entry failed net of Kraken costs in Block A. Labelled.
- D4 Split history (inherited from round 2 Amendment 4): the split moved from Monday 2024-01-01 00:00 UTC to 2024-01-01 17:00 UTC (10:00 MST) at 14:16 MST on 2026-12-04, AFTER the ten-year lookback outcomes existed.
- D5 SURVIVORSHIP: universe = the 2026 27-coin Coinbase list; eligibility is point-in-time (a coin enters at its first real listing bar, no back-fill), membership is not (delisted/dead coins are absent, which inflates results). Tag on every result record and verdict line.
- D6 PULSE-TAKER covers BTC, ETH, SOL only and uses a SAMPLED taker measure (section 3.4). The other 24 coins: NOT MEASURED (compute, section 3.4). It is not a 27-coin test.
- D7 PULSE-DIVERGE's "sell volume" is a LABELLED CANDLE PROXY (total bar volume of the new-low bar). A taker-side version is a report-only secondary (section 6).
- D8 Pilot disclosure: while measuring taker-data reach (taker-probe/), 84 sample rows (45 in pilot.json, 39 in pilot2.json) with TKS values were written and printed (BTC, SOL, ATOM, ETH; pilot.json, pilot2.json). No price return, no signal and no outcome was computed from them.
- D9 Frozen end: END_EXCL = 2026-12-04 07:00 UTC (the round-2 ten-year snapshot end). The standing window runs to 2027-01-01 and extends daily (only the Owner changes it); this set is frozen at the snapshot end, so Block B is about 29.5% of the window, and results are INTERIM to 2027-01-01. Placeholder (zero-volume) bars kept by the snapshot are disclosed in its manifest. The 2017-2019 universe is thin (BTC, ETH, LTC from 2017; BCH 2017-12; ETC 2018-08; XRP/XLM/LINK 2019).
- D10 The Dec 9 no-entry rule (COST-RULE 2026-12-04 0809) lies after END_EXCL; it cannot bind here. No Deribit, no options, no Binance data, no Firecrawl.

## 2. Data (free only)
- Prices: round-2 ten-year snapshot round2-2026-12/data-snapshot-10y/ (Coinbase Exchange public candles, 1h and 1d, 27 coins; MANIFEST-10y.tsv sha256 in section 12), read through round2_v4 (unchanged, read-only). Native 4h bars = 4 complete 1h bars (UTC 4h grid); 1d = Coinbase daily candle (UTC day).
- Costs: round2-2026-12/data-snapshot-10y/aux/kraken_touch_spread_2026-12-03.csv (measured Kraken touch spread / $300 VWAP walk) through the round-2 CostModel. Coins missing from that file are priced at the lower bound and flagged (round-2 LB8 list: APT, ATOM, ETC, FIL, HBAR, NEAR, POL, SHIB).
- Taker side: Coinbase Exchange public trades endpoint GET /products/<id>/trades (no key). Coinbase documents that `side` is the MAKER order side, so taker buy = side "sell", taker sell = side "buy". Fetched by code/fetch_taker.py into data/taker/ (section 3.4).
- The 1m data in 2026-12-04-lowfee-scalping/data/coinbase is NOT used by any primary (read-only, untouched).

## 3. Window, blocks, the four signals
Window start 2017-01-01 07:00 UTC; SPLIT 2024-01-01 17:00 UTC; END_EXCL 2026-12-04 07:00 UTC; cap 2027-01-01 07:00 UTC (round2_v4 constants). Block A (train) = signal bar close < SPLIT; Block B (holdout) = SPLIT <= close <= END_EXCL (round-2 common_v2.block_slice). A coin may signal from the later of window start and (first bar + warm-up bars).
Notation (one coin, timeframe tf in {4h, 1d}): bar t closed; L = 42 (4h, 7 days) / 30 (1d); rng = h - l; Bv(t) = median(v[t-L..t-1]); Br(t) = median(rng[t-L..t-1]); a trailing window is valid only if every bar in it exists (no NaN) and the median is > 0. ATR14 = Wilder ATR on native bars (round-2 common_v2.atr_wilder). All features use bars <= t only. Declustering per coin: after a flagged bar, the next one must be >= 6 bars later (4h) / >= 3 bars (1d) (round-2 signals.decluster).
### 3.1 PULSE-VOLSPIKE (VS): volume many times its median while price holds
VS(t) = v_t >= 5.0 x Bv(t) AND |c_t - c_{t-1}| <= 0.5 x ATR14(t-1). Long. Warm-up 43 (4h) / 31 (1d) bars.
### 3.2 PULSE-QUIETLOUD (QL): volume contraction, then joint volume + price expansion
Q = 6 bars (4h, 24 h) / 5 bars (1d). Quiet window = bars t-Q..t-1; baseline = the L bars t-Q-L..t-Q-1 with medians Bv', Br'.
QUIET = median(v[t-Q..t-1]) <= 0.6 x Bv' AND median(rng[t-Q..t-1]) <= 0.75 x Br'.
LOUD(t) = v_t >= 2.5 x Bv' AND rng_t >= 1.5 x Br' AND c_t > o_t AND c_t > max(h[t-Q..t-1]).
QL(t) = QUIET AND LOUD(t). Long. Warm-up 49 (4h) / 36 (1d).
### 3.3 PULSE-DIVERGE (DV): new price low without matching sell volume (CANDLE PROXY, labelled)
j* = the bar in t-L..t-1 with the lowest low (latest on ties). DV(t) = l_t < min(l[t-L..t-1]) AND v_t <= 1.0 x Bv(t) AND v_t < v_{j*}. Long (bullish divergence). Warm-up 43 / 31.
### 3.4 PULSE-TAKER (TK): Coinbase taker buy/sell imbalance (BTC, ETH, SOL; SAMPLED)
Measured reach (taker-probe/coverage.tsv, 2026-12-04 ~21:36 MST): for all 27 products the endpoint serves trade_id 1 at the product's listing (BTC-USD 2014-12-01 05:33:56 UTC; ETH-USD 2016-05-18; SOL-USD 2021-06-17), via the `after=<trade_id>` cursor, with a `side` field. So a ten-year taker history EXISTS. The full tape does NOT fit: about 4.36e9 trades for the 27 coins (BTC-USD alone 1,166,000,845 ids = 1,166,001 pages of 1,000), and the measured throughput was 4.70 req/s (40 pages) and 3.39 req/s in the sequential sampler pilot, i.e. about 96 hours for BTC-USD's full tape alone at 3.39 req/s. Therefore:
- TKS1000(B) = (taker-buy base size - taker-sell base size) / (their sum) over the 1,000 trades with the highest trade_ids whose time < B, i.e. ids idB-1000..idB-1 where idB = first trade_id with time >= B. B = every 4h bar close on the UTC grid. LABEL: "TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close (real taker side, sampled, not full-bar)". It is not a proxy (it is the real aggressor side), but it is a sample and must be named as such.
- A sample is VALID if it holds 1,000 trades and its newest trade time >= B - 14,400 s (inside the closing 4h bar); else NaN.
- 4h: TKS_t = TKS1000(close of bar t). 1d: TKS_day = (sum buy - sum sell) / (sum buy + sum sell) over the 6 samples with B in {day open + 4h, ..., day open + 24h}; valid only if all 6 are valid.
- z_t = (TKS_t - mean(TKS[t-L..t-1])) / sd(TKS[t-L..t-1], ddof=1); all L prior values valid, sd > 0.
- TK(t) = z_t >= 2.0 AND TKS_t > 0 AND price bar t exists. Long. Warm-up 43 / 31 bars (and the z window).
- Universe BTC, ETH (from window start), SOL (from its listing; point-in-time). Fetch range: from 2016-12-24 00:00 UTC (BTC, ETH; covers the z warm-up) and from SOL's first 4h close after its first trade, to END_EXCL. Samples needed: 21,744 (BTC) + 21,744 (ETH) + 11,977 (SOL) = 55,465 inside the window plus warm-up.
- If data/taker/ is incomplete or its manifest row is absent from PREREG-LOG at launch, TK-4h and TK-1d are reported NOT MEASURED and keep their Holm slots at p = 1 (m does not shrink).

## 4. Entries, exits, book (round-2 engine, imported unchanged)
All eight primaries are LONG-ONLY (Kraken spot; no shorting). Signal at the close of bar t; market fill at the open of the first 1h bar at or after the close (6 h fill tolerance; engine.run_book). Stop = fill - 2.0 x ATR14(t); target = fill + 3.0 x ATR14(t) (R:R 1.5). Max hold 30 bars (4h) / 20 bars (1d); cooldown 6 / 3 bars after exit. Book: $1,000 start per block, 0.5% equity risk per trade, global cap 5 open, one position per coin, 2% America/Denver-day stop, $10 minimum notional, R:R >= 1.5; a fresh book per block; positions open at block end are not scored (counted as open_at_end). equity_after is logged on every fill (engine Result.fills).

## 5. Costs (Kraken-primary, COST-RULE 2326 sha 1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c)
Rows per round trip: gross; PASS/FAIL = max(2 x 0.80% taker + measured spread/slippage RT, 0.70%); 2x = 2 x PASS/FAIL (GATE row); maker = 0.80% + measured RT (2 x 0.40% maker; SENSITIVITY ONLY, never a verdict row); ref 0.70% and 1.40%. Half charged at entry, half at exit, on notional. A G3 failure on the 2x row is worded "not robust to cost doubling".

## 6. Family, controls, statistics
- PRIMARY FAMILY (Holm, m = 8, explicit): VS-4h, VS-1d, QL-4h, QL-1d, DV-4h, DV-1d, TK-4h, TK-1d. Zero-trade or NOT MEASURED variants enter Holm at p = 1.
- Report-only secondaries (NOT in Holm, no verdict): BTC/ETH/SOL subset books of VS, QL, DV; ex-lower-bound-8 books; per-coin tables; DV-T (BTC/ETH/SOL: DV's price rule with "v_t < v_j*" and "v_t <= Bv" replaced by TKS1000_t >= TKS1000 at bar j*, needs taker data); maker row.
- Controls (each 1,000 draws, one-sided; statistic = mean net return on equity per scored trade, PASS/FAIL row; p = (1 + #{control mean >= observed}) / (1 + 1,000); a control book with zero trades counts as mean 0):
  C1 PRIMARY p: volatility-matched random entry: every raw (post-declustering, eligible) signal of a coin is replaced by a random eligible bar of the same coin and block whose ATR14/close decile equals the signal bar's; deciles are cut within coin, within the block (round-2 Amendment 2 D2 convention).
  C2 matched random entry: per coin, the same raw signal count drawn uniformly without replacement from the coin's eligible block bars.
  C3 shuffled timing: per coin, signals circularly shifted by one random offset inside the coin's eligible block positions (spacing preserved).
  Eligible control bars = bars of the block at or after the coin's eligibility position with ATR14 present AND the variant's feature computable (for TK: z defined). Seeds: numpy default_rng(20261205 + 100000 x block_index + 1000 x variant_index + control_index), variant_index = position in the family list above.
- Gating t: cluster-robust t of the mean per-trade net return, clusters = 7-day (4h) / 14-day (1d) calendar blocks of entry time (round-2 stats.cluster_t); cluster count printed beside t. Trade-level t also reported. Block bootstrap 10,000 resamples (same clusters).
- DSR (Bailey & Lopez de Prado, round-2 stats.dsr) on the block's America/Denver daily book returns (PASS/FAIL row), variance of daily Sharpe across the 8 primary series; n_trials = 8 (set) and n_trials = 219 cumulative LOWER BOUND (76 earlier program lower bound + 9 round 2 + 126 low-fee scalping + 8 here). Gate uses 219. If more preregistered variants have produced outcomes on this window before launch, an amendment must RAISE (never lower) this number.
- PBO: CSCV, S = 16, over the 8 primary daily series of the block (round-2 stats.pbo_cscv); a NOT MEASURED series is a zero-return column and is disclosed.

## 7. Edge bar and gates (per variant, Block A, PASS/FAIL row)
G1 >= 100 scored trades. G2 cluster t > 3. G3 mean net > 0 on PASS/FAIL AND on 2x. G4 Holm-adjusted C1 p < 0.05 at m = 8. G5 C1, C2 and C3 all p <= 0.05 (one control alone is never a pass). G6 DSR (n_trials 219) >= 0.95. G7 set PBO < 0.5.
PASS = all seven. Best possible label: "SCREEN: candidate, viewed window, forward confirmation required". Block B: same numbers, run once, INFORMATION-ONLY.
Power flag (COUNTS ONLY, no returns): raw Block-A signal count after declustering and eligibility < 240 -> UNDERPOWERED-BY-COUNT (240 = ceil(100 / 0.41761), the round-2 executed/raw ratio from APPENDIX-B, reused, not re-measured); 240..479 -> AT-RISK. Underpowered variants run for the record and are reported as UNDERPOWERED-BY-COUNT, not as failed edges. Counts are filed in an appendix after the code lock, before any outcome.

## 8. Reporting (every variant, both blocks)
Trade count, win rate, net $ and %, max drawdown, daily Sharpe and sqrt(365)-annualised Sharpe, cluster t (clusters), trade-level t, C1/C2/C3 p, Holm8, DSR8/DSR219, PBO, every cost row, skip counts, open-at-end, per-coin table, BTC/ETH/SOL secondary.
Slices (descriptive, PASS/FAIL row, no p-values): fresh $1,000 continuous books from (a) window start (full ten years to END_EXCL), (b) 2022-01-01 00:00 MST, (c) 2026-01-01 00:00 MST, each to END_EXCL: trades, win rate, net $, net %, max DD. Run only after the holdout has run.
Baselines over the same slices: buy-and-hold per coin (BTC, ETH, SOL) and an equal-weight point-in-time basket (C3 lump-sum style; one PASS/FAIL round trip charged), plus the C1/C2/C3 control means.
Outputs: results-train.json, results-holdout.json, results-slices.json, results.md, trades/fills CSVs, LEDGER row per variant. Every verdict line: label, survivorship tag, BTC/ETH/SOL secondary, clusters beside t, D2 note.

## 9. No lookahead (enforced and tested)
Features use bars <= t; the fill is the next 1h bar open; ATR, medians and z windows end at t (or t-1 where stated); TKS1000 uses only trades with time < bar close; deciles for C1 use only the control population's ATR/close (never the outcome). Self-test: truncating or perturbing every bar/sample after time T must leave every signal with due time <= T unchanged (section 10).

## 10. Self-test before the code lock (synthetic data only; code/selftest.py)
Known-answer tests on synthetic random-walk markets built on the real calendar: for each of VS, QL, DV, TK a PLANTED version (signal pattern followed by positive drift) must give C1/C2/C3 p <= 0.05 and positive mean, and a NULL version (same patterns, no drift) must not pass G5; a brute-force loop recomputation of each flag on random bars equals the vectorised flag; no-lookahead truncation and perturbation tests; taker side mapping (side "sell" -> taker buy); TKS1000 validity rules; 1d aggregation of 6 samples; Holm at m = 8 with reserved p = 1 slots; zero-trade p = 1; guard refusal without both CLEARED rows; holdout single-run lock. All results to selftest-results.json; its sha goes in the code-lock row.

## 11. Run order and guard
code/run_pulse.py refuses unless: (1) PREREG-LOG has a row containing "pulse-set clearance", "CLEARED", "Overseer 3" and this PREREG's sha256 first 12 hex, and a SEPARATE row containing "pulse-set clearance", "CLEARED", "Lead Brain" and the same sha prefix, both below the pulse-set CODE LOCK row; rows containing "NOT CLEARED" are ignored; (2) every file in prereg/CODE-HASHES.sha256 matches and that file's sha is in a PREREG-LOG row; (3) for TK, data/taker/MANIFEST.tsv exists and its sha is in a PREREG-LOG row (else TK = NOT MEASURED). Train runs first and must save results-train.json; then the holdout runs once (results-holdout.LOCK prevents a second run). Compute: nice -n 19, at most 2 worker processes.

## 12. Hashes of what this set builds on (read-only)
| file | sha256 |
|---|---|
| round2-2026-12/code/engine.py | e87ba33f27ba5962aefe21dfacda653c4e293cca27b06892aadb166e2f03914e |
| round2-2026-12/code/stats.py | 8b8c6efe1fa9a31b7a2c6d30df517733043e1eedbfe293e74af0aa0a1bb41031 |
| round2-2026-12/code/common_v2.py | 9c84afd90f7d3d0604039911f1010c357426b541cf6464b1e8d3c9b2dc60bf7c |
| round2-2026-12/code/round2_v4.py | 2f538c7c24e76220f4ad2cc2d845b096641241ec7cc67fa7329666666566baa0 |
| round2-2026-12/code/signals.py | 0fce18b7e27b3b75e76f442daa95b710ebdf91e9029a74077cebbd400c631dba |
| round2-2026-12/code/controls.py | 55b024dda508c91eb4c26699d9269bf3050e3567c7eb58db414780b79aac252e |
| round2-2026-12/data-snapshot-10y/MANIFEST-10y.tsv | 4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb |
| round2-2026-12/data-snapshot-10y/aux/kraken_touch_spread_2026-12-03.csv | fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581 |
| round2-2026-12/AMENDMENT-4-2026-12-04-1420-SPLIT-1700UTC-SNAPSHOT10Y.md | b61b8e29536e47d9a8055c244edf290a11ddde5811368a58e49ad8642b8f1212 |
| taker-probe/coverage.tsv | dcafec74c50c575c2c4fb53eebfd733eb19729e1e32ad769a7b067aa168ac6f8 |
| taker-probe/pilot2.json | d4a77cc50b7e1e4b50628a5167f82f023f943e82d5bf0f8fc4e56a79c7dff082 |
