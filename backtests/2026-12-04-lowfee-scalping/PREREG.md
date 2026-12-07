# PREREG: low-fee 1-minute scalping family (long + short) — BACKTEST ONLY

Written: 2026-12-04 (America/Denver), BEFORE any strategy code touched real data. Locked chmod 444, sha256 in backtests/PREREG-LOG.md.
Owner: Crypto Backtester. Requested by Lead Brain (CFO) with the Owner's go (relayed). Reviewers/keys: Overseer 3 + Lead Brain.

## 0. Question and trigger
Does fast, low-fee scalping make money after fees? Trigger: an X post claiming 174 trades/hour on Hyperliquid perps, 3.7-minute average hold, long and short.
The claim is UNVERIFIED and is not tested here. Arithmetic only: 174 trades/hour x 3.7 min = about 644 position-minutes per hour, i.e. about 10.7 positions open on average, so the claim implies many overlapping positions, several markets, or both. This test measures trade-level economics of simple rules on 1-minute bars; it cannot reproduce sub-minute microstructure.

## 1. Hard limits
- BACKTEST ONLY. No paper trading, no live trading, no orders, no funds, no posting. Public read-only data only. No Binance data, no Firecrawl, no paid sources.
- NO strategy code may run on real data until BOTH a CLEARED row by Overseer 3 AND a CLEARED row by Lead Brain for "lowfee-scalping" are in PREREG-LOG.md (the run driver checks both). Only the Owner can approve any later paper step.
- Hyperliquid's terms restrict US users. Any positive result is RESEARCH ONLY and carries no trading implication for the Owner.
- The round-2 run (backtests/round2-2026-12/) has priority on CPU: every process here runs under `nice -n 19`, at most 2 cores, and no round-2 file or process is touched.

## 2. Data (frozen)
- Source: Coinbase Exchange public candles, https://api.exchange.coinbase.com/products/<PAIR>/candles?granularity=60 (300 rows/request). Pairs: BTC-USD, ETH-USD, SOL-USD. Kraken public 1m OHLC is a spot-check only (it serves only the latest ~720 bars).
- Coinbase SPOT is a PROXY for Hyperliquid PERPS. Different venue, order book, price formation, liquidity, funding and basis. Results measure the rules on Coinbase spot prints with Hyperliquid-style costs; they are not Hyperliquid fills.
- Window: each coin from its first available 1m bar at or after 2017-01-01T00:00:00Z (BTC, ETH: 2017-01-01T00:00:00Z; SOL: first SOL-USD bar, listing 2021-06-17 or later) to FROZEN CUTOFF 2026-12-04T23:00:00Z (exclusive). No back-fill, no fill of gaps: a minute with no candle is a missing bar (NaN), flagged.
- Flags (recorded, not filled): missing minutes/gaps, flat bars (open=high=low=close), zero-volume bars. See DATA-QUALITY.md.
- Data extension after the cutoff needs a dated amendment.

## 3. Split (frozen)
- TRAIN = first 70% of the time span of each coin: t_split = start + floor(0.70 x (cutoff - start)) seconds, floored to the minute. HOLDOUT = [t_split, cutoff), run ONCE.
- BTC and ETH: t_split = 2023-12-13T11:18:00Z (epoch 1702466280). SOL: computed by the same formula from its first bar and written to run-config at launch.
- No parameter is tuned on anything. The family below is frozen. TRAIN decides the gates; HOLDOUT is an independent out-of-sample confirmation of train survivors and is also reported for all variants (information only for non-survivors).
- Report-only slices (taken from the same trade lists, not re-run): 2022-01-01 onward, and 2026-01-01 onward (inside the holdout). Per the Owner's standing ten-year rule, all windows are labelled interim until 2027-01-01.

## 4. Bar model and no-lookahead rules
- Minute grid per coin. Bar i covers [t_i, t_i+60s). Features at bar i use bars <= i only. A rolling window needs ALL its bars present; otherwise the feature is NaN and no signal fires.
- Signal on bar-i close. Fill (entry) at the OPEN of bar i+1 (must exist). A signal on a flat bar (O=H=L=C) is suppressed. Flatness of the fill bar is not used (it would be lookahead).
- One position at a time per variant per coin. Signals while a position is open are ignored. A new entry needs fill index >= previous exit index.
- Time exit after hold h minutes: exit at the OPEN of bar i+1+h. If that bar is missing, exit at the next existing bar's open ("late exit"); count and maximum lateness are reported; if none exists within 60 minutes the trade is dropped and counted.
- Trades must have fill bar inside the slice and exit bar before the slice end. Look-back warm-up may use bars before the slice start (past data only).
- Position size: constant notional of 1.0 per trade (no compounding, no leverage scaling). Equity_after is logged on every fill: equity = 1 + cumulative net trade return.

## 5. Signal family (frozen), long and short
Let C,O,H,L,V be close/open/high/low/volume of the signal bar i.
- a1 MOM-10: C_i > max(C_{i-10..i-1}) -> LONG; C_i < min(C_{i-10..i-1}) -> SHORT (follow).
- a2 MOM-30: same with N=30.
- b1 MR-20: z = (C_i - mean(C_{i-19..i})) / std0(C_{i-19..i}); z < -2.0 -> LONG; z > +2.0 -> SHORT (fade). std0 = population std; std=0 -> no signal.
- b2 MR-60: W=60, thresholds +-2.5.
- c1 PULSE-FOLLOW: burst if (H_i-L_i) >= 3.0 x mean(H_j-L_j, j=i-60..i-1) AND V_i >= 3.0 x mean(V_j, j=i-60..i-1). Side = sign(C_i-O_i) (LONG if up bar, SHORT if down bar); doji -> none.
- c2 PULSE-FADE: same burst, side = -sign(C_i-O_i).
## 6. Exit family (frozen)
- x1, x3, x5, x15: time exit after 1, 3, 5, 15 minutes.
- xB: bracket with max hold 15 minutes (time exit at open of bar i+16). R = 3 x mean(H_j-L_j, j=i-29..i) / C_i (NaN -> no signal). Stop at 1.0R and target at 1.5R from the entry fill price E (long: stop E(1-R), target E(1+1.5R); short mirrored), checked on bars i+1..i+15 using each bar's high/low. Both hit in one bar -> stop first. Stop fill = stop price, or the bar open if the open is already beyond the stop; target fill = target price exactly. Bracket exits are charged as taker like every other fill.
- Variants: 6 signals x 5 exits = 30 per coin, 3 coins = 90 coin-variants. Variant id: <signal>-<exit>-<coin>, e.g. a1-x5-BTC.

## 7. Cost rows (frozen). Per-side cost fraction c; net per trade, in units of entry notional: net = side*(X/E - 1) - c - c*(X/E), E = entry fill price, X = exit fill price.
| row | per-side c | source |
|---|---|---|
| HL_TT | 0.045% = 0.00045 (taker, entry and exit) | Hyperliquid fees doc, Perps base rate (tier 0), checked 2026-12-04 16:25 MST (23:25:24Z); snapshot fees/HL-fees-snapshot-2026-12-04.md |
| HL_MM | 0.015% = 0.00015 (maker both sides) | same. SENSITIVITY ONLY: assumes passive fills at the modeled price, no adverse selection, no missed fills; optimistic |
| HL_TT_SLIP (PRIMARY GATE ROW) | 0.00045 + s_cs(coin) | s_cs = Corwin-Schultz (2012) high-low half-spread, below |
| HL_TT_SLIP_2X (robustness gate) | 2 x (0.00045 + s_cs(coin)) | cost doubling |
| HL_TT_RANGE (harsh bound, info) | 0.00045 + s_rng(coin) | s_rng = 0.5 x median over TRAIN bars of (H-L)/C |
| KRK_TT | 0.0080 (Kraken Tier 1 spot taker 0.80%) | COST-RULE-2026-12-03 (Kraken Tier 1 0.40% maker / 0.80% taker); contrast |
| KRK_MM | 0.0040 (maker) | same; contrast |
- Verified base-tier Hyperliquid perp fees: taker 0.045%, maker 0.015% per side (Lead Brain's belief confirmed by the doc). Higher volume tiers, staking discounts and referral discounts are NOT assumed.
- s_cs(coin): for each pair of consecutive present, non-flat bars (t, t+1) in the TRAIN slice: beta = ln(H_t/L_t)^2 + ln(H_{t+1}/L_{t+1})^2; gamma = ln(max(H_t,H_{t+1})/min(L_t,L_{t+1}))^2; alpha = (sqrt(2 beta) - sqrt(beta))/(3 - 2 sqrt 2) - sqrt(gamma/(3 - 2 sqrt 2)); S = 2(e^alpha - 1)/(1 + e^alpha); s_cs = mean over pairs of max(S,0)/2 (half-spread, charged per side). A Roll estimator and the share of zero-floored pairs are reported as descriptive cross-checks only. Values are computed once on the finished train data into COSTS.json, hashed and logged BEFORE any strategy runs; they are a measured proxy of Coinbase spot, not of Hyperliquid books.
- FUNDING (decision): Hyperliquid's public info API serves fundingHistory free (hourly rows, BTC/ETH/SOL from 2023-05-12T00:00Z; fetched, see data/hl_funding). It is MODELLED as a sensitivity row HL_TT_SLIP+FUND: a trade pays side x rate x notional for the funding record at each UTC hour mark that falls in [entry fill, exit fill] (long pays when the rate is positive). Before 2023-05-12 funding is "not measured" and counted as 0, with the covered share of trades reported. Size bound from data: median 0.00125%/hour; |rate| p99 about 0.012-0.018%/hour; a trade can cross at most 1 hour mark (hold <= 16 min). The primary gate row EXCLUDES funding; the FUND row must not flip a pass to a fail without being reported.

## 8. Statistics reported (per coin, per variant, per cost row, per slice train/holdout)
trades, trades/hour, time in market, win rate, mean net per trade, total return (sum of net trade returns on unit notional), max drawdown of equity (absolute, unit notional), Sharpe (daily net PnL over all calendar days of the slice with zero on no-trade days, mean/std x sqrt(365)), t_trade (mean/(sd/sqrt n) of per-trade net), t_day (same on daily net PnL), t_gate = min(t_trade, t_day), controls p, Holm p, buy-and-hold of the same coin and slice (return, max drawdown, Sharpe), and gross (pre-cost) mean per trade.

## 9. Controls (on the primary row HL_TT_SLIP unless stated)
Sequential screen: controls are computed only for (variant, row) cells that pass n >= 100, mean net > 0 and t_gate > 3; other cells get p = 1.0 "not computed (screen failed)" and still count in m.
1. Matched random-entry: draw, without replacement, the same number of LONG and SHORT entries uniformly from all eligible bars (bar i and i+1 present, same exit rule, same R), compute mean net per trade; B = 4,999; p = (1 + #{random mean >= observed}) / (B + 1). Overlap among random entries is allowed (mean unaffected).
2. Shuffled-timing: circularly shift the variant's signal array (side +1/-1/0) by a uniform random lag in [7 days, span - 7 days], rerun the same non-overlap trade logic with the same exit rule on the shifted signals, mean net per trade; B = 1,999; p = (1 + #{shift mean >= observed}) / (B + 1). Preserves signal frequency and clustering, destroys alignment with outcomes.
3. Buy-and-hold: reported next to each result (not a p-value).
4. Zero-edge synthetic self-test (section 12).
Combined p_i = max(p_random, p_shuffle). Holm-Bonferroni over m (below) using p_i; a variant passes only if Holm-adjusted p < 0.05. One control alone is never a pass.

## 10. Edge bar (all required, on TRAIN, row HL_TT_SLIP)
(1) n >= 100 trades; (2) mean net > 0 and total net > 0; (3) t_gate > 3; (4) Holm-adjusted combined control p < 0.05 at m below; (5) HOLDOUT confirmation, run once: n >= 100, mean net > 0 and t_gate > 2 on the same row.
Robustness gate (separate, reported): net > 0 on HL_TT_SLIP_2X in train and holdout. A failure reads "not robust to cost doubling". HL_MM, HL_TT, KRK rows are contrast/sensitivity and never rescue a failure. Underpowered (n < 100) variants are reported as "underpowered", not as failures of the idea.
Verdict labels: "SCREEN (mechanics-tested, Coinbase-spot proxy)"; never "confirmed"; survivorship note: three majors only, no dead coins; Block-style contamination note: no prior 1m outcome has been seen by this job.
Beyond-zero comparison: buy-and-hold Sharpe/return are shown beside every result; they do not change the pass rule.

## 11. Multiplicity
m = 90 (30 variants x 3 coins). Per-coin Holm (m=30) also reported as sensitivity. Reserved slots R1..R10 for the Researcher's scalping rules from the Owner's articles: NOT part of m until added. They may be added ONLY by a dated amendment file, hashed and logged, written BEFORE the first real-data strategy outcome exists; the amendment must give exact signal/exit definitions, the source, K variant-exits per coin, and the new m = 90 + 3K. After the first real-data outcome, additional rules need a separate new prereg and cannot enter this family's Holm set.

## 12. Engine self-test (synthetic data only; before clearance)
Synthetic 1-minute paths with volatility clustering, gaps and flat bars, no real data. Required checks: (a) no-lookahead: altering all bars after k leaves signals/trades up to k unchanged; (b) cost arithmetic equals hand-computed values on fixed trades for every row; (c) bracket/stop priority and gap-through cases; (d) late-exit and gap handling; (e) funding accounting; (f) zero-edge series: no variant passes the edge bar, control p-values roughly uniform, t_gate false-positive rate near theory; (g) planted edges (momentum, mean-reversion, burst follow) detected with t_gate > 3 and controls passing at m=90, and absent in the no-edge arm. Result file selftest-results.json. Self-test pass/fail is stated in the report.

## 13. Run protocol
Train run first (all variants, all rows), then ONE holdout run (LOCK file). Results: results-train.json/.md, results-holdout.json/.md, LEDGER row. Per-coin start dates, row counts and gap counts are in DATA-QUALITY.md. Interim: window extends daily to 2027-01-01 only by the Owner's change and via amendment.

## 14. Files
code/ (fetch_1m.py, fetch_funding.py, finalize_data.py, engine.py, selftest.py, run_lowfee.py), prereg/CODE-HASHES.sha256 (locked after self-test, logged as a separate row), data/MANIFEST.sha256, DATA-SOURCES.md, DATA-QUALITY.md, fees/, COSTS.json (computed pre-run, logged).
