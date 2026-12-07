# PREREG round 2: second-round tests of the underpowered and failed methods (MASTER)
STATUS: DRAFT pending Overseer 3 + Lead Brain review, NOT RUN. Written 2026-12-04 13:04 MST (America/Denver, box clock; the file mtime is authoritative). Immutable once hashed: chmod 444 and the sha256 in backtests/PREREG-LOG.md. Changes only by dated, hashed amendment files, never by edit. Binding only after a PREREG-LOG row marks this sha256 CLEARED by Overseer 3 and Lead Brain. No backtest code has been run against these rules; nothing in this file or its variant files states or depends on any outcome.
PAPER / BACKTEST ONLY. No real trades, no fund movement, no public posting. Never Binance data (global Binance is banned; Binance.US is not used). No Firecrawl. Free public data only. Paper trading comes only after a test passes, and only with the Owner's approval; an agent's say-so is never the Owner's approval.

## 0. Inputs and authority
- Mission (RULES.md, the Owner 2026-12-04 12:39): find out whether anything works; test each idea in more than one way (timeframes, trade frequency, fee levels, longer windows, larger samples) before calling it dead; a method that failed one design stays "not enough data" until tried in other reasonable ways.
- Lead Brain's round-2 brief (relayed): D. Winter phi first, then phi/Fib levels, pulse buy, who's-buying and wallet signals as data allows; timeframes 4h, daily, weekly; slower frequency; maker-fee sensitivity with pass/fail still on Kraken-primary costs; five-year window, all 27 coins; Holm across the round; 70/30 split with 2022 to mid-2025 as the cleaner block; free data only.
- Pulse entries: backtest-only, the Owner (relayed), decisions/2026-12-04-1241-lead-brain-pulse-backtest.md sha256 5cf9c8c5e2ffdc28f5de8eab93d0c6c3b66bdb054e639489ba4a3e89a80fb8a2.
- Cost rule: backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md, sha256 1660d5a2...650c (full hash in PREREG-LOG.md); Kraken Pro Tier 1 fees 0.40% maker / 0.80% taker, snapshot lookback-2026/terms/kraken-pro-fees-2026-12-04-1225MST.html (sha256 5efa6d1d377df3018863322addc42438ea1d85987fdc3af1327cae47d3c11bf3).
- Overseer 3 review (raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md), changes A8 1 to 14: each is satisfied in the section named in section 15 (traceability table). Lead Brain accepted all of them.
- Round-1 designs reused or cited: 2026-12-03-phi-coherence-fft/test_plan.md (never run), 2026-12-03-fib-kraken-alt-swings/test_plan.md (def1), 2026-12-03-pulse-* (trade-level pulse, Kraken, about two weeks).

## 1. Labels and what a result may be called
- Nothing in round 2 may be called "confirmed" from the 2025-07-01 onward window. The best label a holdout pass can earn is "candidate, viewed window".
- No untouched historical window exists for 2022 to 2026-12-03 (Overseer 3, A1): every day has been charted or run by some study. The 2022-01-01 to 2025-06-30 block is the less-contaminated one and is not clean. Results from 2025-07-01 onward have already been seen by earlier work and are labelled INFORMATION-ONLY or SCREEN as below; the contamination table is section 10.
| variant | label | meaning |
|---|---|---|
| F-4h, F-1d, F-1w | INFORMATION-ONLY | holdout result carries no weight; needs forward or paper confirmation (paper only with the Owner's approval) |
| W-4h, W-1d | INFORMATION-ONLY | same |
| W-1w | SCREEN | holdout used only as a screening step; promotion needs forward data |
| P-4h entry, P-1d entry | SCREEN, BACKTEST-ONLY | same; never paper or live without the Owner's OK |
| P-veto (skip-only on S1) | SCREEN (S1 history contaminated) | same |
| B1 (Kraken taker imbalance) | FORWARD-ONLY | no historical claim |
| B3 (MELT / smart_money_shadow) | FORWARD-ONLY, UNDERPOWERED | out of the Holm verdict |
| B2 (Coin Metrics) | DROPPED | ruling R3 |
- Insufficient sample: fewer than 100 scored trades in a block gives the verdict "insufficient sample", never "pass".

## 2. Data, snapshot, blocks, universe
- Source: Coinbase Exchange public USD candles for the 27 coins in lookback-2026/five-year/data (1h from 2021-11-15 UTC for the older coins, daily from 2020-10-01; newer coins from their listing). Kraken candles are NOT used. Prices for signals, fills and exits are Coinbase; costs are Kraken-measured (section 6). The basis mismatch (Coinbase prices, Kraken costs) is disclosed, not modelled.
- Fixed holdout end: 2026-12-03 23:59:59 UTC (END_EXCL = 2026-12-04 00:00:00 UTC, epoch 1796342400). No "latest". Bars closing after it are excluded.
- Snapshot: data-snapshot/{1h,1d}/<COIN>.parquet are COPIES truncated at that end (513 hourly rows past the end were dropped; 0 daily). Their sha256, the source files' sha256, row counts, first and last bar are in data-snapshot/MANIFEST.tsv; the sha256 of MANIFEST.tsv is in section 14. The auxiliary inputs (lookback.py and fetch_data.py for S1, the Kraken spread snapshot CSV, the first-dates source file, the fee meta) are in data-snapshot/aux/ and listed with their sha256 in data-snapshot/AUX-MANIFEST.tsv. All round-2 runs read ONLY data-snapshot/. The daily loop that extends lookback-2026/five-year/data does not touch the snapshot. Forward data (bars at or after 2026-12-04 00:00 UTC) is a later, separately hashed extension.
- Blocks (fixed calendar dates, not a percentage chosen after data): TRAIN = 2022-01-01 00:00 UTC to 2025-06-30 23:59:59 UTC (1,277 days, 71.0% of 1,798); HOLDOUT = 2025-07-01 00:00 UTC to 2026-12-03 23:59:59 UTC (521 days, 29.0%; ratio holdout/train = 0.408). The split follows Lead Brain's brief (2022 to mid-2025 as the cleaner block).
- No parameter is tuned on either block. There is no grid. TRAIN is therefore not a fitting block; it is the less-contaminated, parameter-free block, scored first and used for the power check. The HOLDOUT is scored once (section 4.9). Bars before 2022-01-01 are used only as feature warm-up; no entry is decided before 2022-01-01 00:00 UTC.
- Each block is a FRESH $1,000 book per variant and cost row (as in lookback-2026): entries decided inside the block only. TRAIN: an entry whose fill is before 2025-07-01 00:00 UTC; a trade that has not exited by 2025-06-30 23:59:59 UTC is dropped from scoring as right-censored (counted, reported, its P&L reported separately and never hidden). HOLDOUT: entry fill on or after 2025-07-01 00:00 UTC; a trade still open at the holdout end is dropped from scoring and reported separately.
- Universe: the 27 coins of the five-year work (23-coin archive minus MATIC, plus BONK, WIF, TRUMP, PEPE): AAVE ADA APT ATOM AVAX BCH BONK BTC DOGE DOT ETC ETH FIL HBAR LINK LTC NEAR PEPE POL SHIB SOL SUI TRUMP UNI WIF XLM XRP. The list is a 2026 snapshot: SURVIVORSHIP BIAS is disclosed (delisted or collapsed coins are absent, which biases long-only results upward). It cannot be repaired from the available free data.
- POINT-IN-TIME ELIGIBILITY: a coin may signal at time t only if t >= 2022-01-01 00:00 UTC and t >= (the coin's first bar in the snapshot at that timeframe) + the variant's warm-up (W-4h and W-1d: 128 bars; W-1w: 64 bars; F: 40 bars; P entries: 43 bars (4h) or 31 bars (1d); P-veto and S1: S1's own 300 contiguous 1h bars and 4h BURST history of 43 bars). For coins whose snapshot series starts before 2022 (the older coins, first 1h bar 2021-11-15) the series start is the data-fetch start, not the listing date; the later 2022-01-01 start binds. Listing dates in the data: NEAR 2022-09-01, HBAR 2022-10-13, APT 2022-10-19, SUI 2023-05-18, BONK 2023-12-14, POL 2024-09-04, WIF and PEPE 2024-11-13, TRUMP 2025-01-21. Several coins therefore have little or no train data; this is by design. The alternative of a top-N-by-trailing-volume universe was not chosen (the user rule here is first-date plus warm-up); a BTC/ETH/SOL-only subset is reported as a labelled secondary per variant.
- Data quality (counted from the snapshot, no returns): zero missing 1h slots and zero missing daily bars between each coin's first bar and the end (INVENTORY.tsv). Rules for the general case anyway: a window needing contiguous bars is skipped if any bar is missing; hours with no trades are never filled; a 4h bar needs all 4 hourly bars; a weekly bar needs all 7 daily bars; the partial last bar is dropped.
- Paused intervals (ruling R1, decisions/2026-12-04-1110-lead-brain-rulings.md, sha 1aa342df...): the GAP-RULE amendment is still owed. Interim: no entry decision inside an INCIDENTS.csv interval (ops/gap_intervals.py, pad 2 s); a trade whose holding period overlaps one is excluded from scored statistics BY OVERLAP ONLY, never by P&L, and reported separately with its P&L. At writing time every listed interval is after 2026-12-04 00:10 MST, i.e. after the holdout end, so none touches the snapshot; this is re-checked at run time and written to results.json.

## 3. The family and m
Historical primaries (9): W-4h, W-1d, W-1w, F-4h, F-1d, F-1w, P-4h, P-1d, P-veto.
Overseer 3 and Lead Brain state m = 12 (W 3 + F 3 + P 3 + B 3). After the accepted changes B2 is dropped and B1 and B3 become forward-only, so the honest count of pre-registered HISTORICAL tests is 9 (Overseer 3, A8 item 2: "the 12 stays only if those slots are filled by pre-registered historical tests"; no replacement historical test is added). Reconciliation, fixed here:
- Holm is computed twice per block: (a) m = 9, the honest historical count; (b) m = 12, the 9 observed primary p-values plus 3 RESERVED slots (B1, B2, B3) each with p = 1 (the reserved ideas were part of the planned family; counting them keeps the correction at the planned strength). The gate uses (b), the stricter. (a) is reported.
- No grid, no per-variant parameter choice, no conditional primary, no data-dependent window: no hidden forks. The only choices a variant makes are the ones written; everything else is fixed. Each variant has one primary p-value (section 7.5). Sub-variants are not allowed; a later change is an amendment and increases m.
- Cumulative disclosure for DSR (section 7.3): n_trials = 9 for the round and n_trials = 76 cumulative, built as 9 here plus the other tests already run on the same window as listed by Overseer 3 (lookback 8, DCA up to 24, B07 10, time-of-day 25-cell). 76 is a lower bound ("etc." in the review). Nobody should read a Holm p < 0.05 as a clean one.

## 4. Engine and no-lookahead rules (all variants except P-veto's S1 side, section 4.8)
4.1 Bars. Native bars: 4h aligned 00/04/08/12/16/20 UTC built from 1h; 1d = UTC day (Coinbase daily candle); 1w = Monday 00:00 to Sunday 23:59:59 UTC built from 7 closed daily bars (boundary: Monday 00:00 UTC). Closed bars only; a bar is usable at its close time. Execution (fills, stop and target scans, marks) runs on the 1h snapshot bars for every variant, so a 4h, daily or weekly signal still has its stop and target checked hourly.
4.2 Signal time. A signal is computed at the close of native bar t from bars with index <= t only. FFT windows use closed bars; swings are usable only from their confirmation bar; pulse baselines use bars t-L..t-1 and the bar t itself only through the ratio; ATR is Wilder on native bars up to and including t.
4.3 Fill. Market entries fill at the OPEN of the first 1h bar of bar t+1. If that 1h bar is missing, fill at the open of the first available 1h bar within 6 hours after; else the signal is skipped (counted "no_fill_bar"). Fib limit orders: variant file F.
4.4 Exits (every variant has all of them): stop (touch: fill at the stop price; a 1h bar opening beyond the stop fills at its open); target (fill at the target; open if it opens beyond); time stop (exit at the open of the first 1h bar at or after fill + max hold); daily-stop flatten (4.6). If one 1h bar touches both stop and target, the stop is assumed first (conservative), including on the entry bar. Exits are never blocked by min hold or cooldown.
4.5 Timeframe constants (all fixed; bars are native bars):
| | 4h | 1d | 1w |
|---|---|---|---|
| max hold (time stop) | 30 | 20 | 8 |
| min hold (lower bound for any discretionary exit; none exists, so non-binding, recorded for audit) | 6 | 3 | 2 |
| cooldown per coin after an exit fill | 6 | 3 | 2 |
| P signal declustering gap | 6 | 3 | not used |
| cluster / block-bootstrap block length | 7 days | 14 days | 28 days |
4.6 Portfolio mechanics, event order per 1h step: (1) pending exits and entries due at this bar's open (time stops, daily-stop flatten, queued market entries in tie-break order); (2) stop and target scan over the bar for every open position (including those just filled); (3) mark every open position at the bar close (last known price if a 1h bar is missing); equity = realized + marks; (4) daily-stop test; (5) if this 1h close is a native bar close, compute signals and queue entries for the next open.
Daily portfolio stop: America/Denver calendar day (zoneinfo, DST-aware). Day-start equity = equity marked at the first 1h close of that Denver day. If equity at any 1h close is <= 98% of day-start equity, all open positions are flattened at the next 1h open and no new entry (market or limit fill) is allowed until the next Denver day starts.
4.7 Global cap and tie-break. At most 5 open positions across ALL coins at any time (the global cap), and at most 1 per coin, plus the coin's cooldown. When more entries are due in one step than free slots, they are served in this fixed order: earlier signal time first, then coin ticker alphabetical. Never "best signal first". A due entry with no free slot is skipped and counted "cap_skipped"; it is never queued.
4.8 P-veto: S1 runs under its own frozen engine (variant file P). The round-2 engine is not used for it.
4.9 Run discipline. Order: (i) TRAIN run of all variants, saved; (ii) HOLDOUT run of all variants, once, with the same frozen code; (iii) controls and statistics. Code is frozen (sha256 recorded in results.json) before step (i). If a defect is found after step (ii), the corrected rerun is filed as a dated amendment and the first holdout output stays in the record. Each variant writes results.json and one LEDGER.md row.

## 5. Risk block (every variant, same engine)
- Start equity $1,000 per fresh block book. Long-only unless stated (no variant here trades short).
- Risk 0.5% of equity per trade: notional = 0.005 x E / stopFraction, stopFraction = (fill - stop)/fill, E = realized equity plus open positions marked at the entry bar's open.
- 1x exposure: notional is cut to (E - sum of open notionals) so total gross exposure never exceeds E (no leverage). Minimum notional $10: a smaller entry is skipped and counted.
- Gross reward:risk = (target - fill)/(fill - stop) >= 1.5 before costs: ATR variants 3.0/2.0 = 1.5 exactly; Fib 0.618/0.188 = 3.29; a Fib placebo level r gives r/0.188 >= 2.39. An entry with R:R < 1.5 is skipped.
- 2% Denver-day portfolio stop (4.6); global cap 5 and one per coin with the written tie-break (4.7).
- Every trade has a stop, a target and a time stop. A rule without a stop is rejected.

## 6. Costs (COST-RULE 2326, Kraken-primary)
- PASS/FAIL round trip for coin c: cost_c = max(2 x 0.80% + measuredRT_c, 0.70%), always at least 1.60%. measuredRT_c = (largest buy_cost_bps_usd300 over the coin's snapshot rows + largest sell_cost_bps_usd300) / 10,000, from data-snapshot/aux/kraken_touch_spread_2026-12-03.csv (the lookback-2026 load_costs convention).
- 2x HURDLE row: 2 x cost_c (at least 3.20%). The pass/fail and the 2x rows are each their own simulation (sizing follows equity), as in lookback-2026.
- Charged on the average leg notional, half at entry and half at exit; fills are at the stated prices with no extra price slippage (the cost covers it).
- SENSITIVITY ONLY (never pass/fail): Kraken maker-maker 0.40% per side: 0.80% + measuredRT_c; gross (0 cost); CEX reference 0.70% round trip and 1.40% for its 2x (Coinbase/CEX reference, not the pass/fail). DEX costs apply only to B3: max(measured all-in, 2% per side) and its 2x.
- Disclosures (written, not hidden): (a) 2022-2025 spreads are NOT MEASURED. The 2026-12-03 evening snapshot (the largest value per coin, the strictest) stands in as a PROXY for every year; Kraken fee tiers also changed over time and are not modelled. (b) The snapshot is for a $300 clip; positions here can be larger (up to equity), so size-dependent slippage is not captured. (c) Eight coins have no Kraken measurement and use the 1.60% fee-only cost, a LOWER BOUND: APT ATOM ETC FIL HBAR NEAR POL SHIB. Results for these coins are labelled lower-bound. (d) Coinbase prices with Kraken costs.
- Per-coin cost basis is written to each results.json.

## 7. Statistics (identical for every variant unless the variant file says otherwise)
7.1 Scored quantity per trade: net return on equity at entry (net P&L dollars / equity at the entry fill), pass/fail row. Trade-level t (one-sample t of that quantity vs 0) is reported for comparability with earlier work; it is NOT the gating t.
7.2 Gating t and block bootstrap. Because the 27 coins co-move, the gating t is cluster-robust: clusters are calendar blocks of entry fill time of length L days (4h: 7, 1d: 14, 1w: 28). t = mean / SE, SE = sqrt(sum over clusters of (sum over trades in the cluster of (x_i - mean))^2) / n. The block bootstrap resamples whole clusters with replacement: 10,000 resamples, block length L days as stated, seed in 7.6; it gives a 95% percentile CI of the mean and a bootstrap one-sided p (reported, secondary).
7.3 DSR. Deflated Sharpe ratio (Bailey and Lopez de Prado) on the block's daily portfolio net returns (America/Denver days, book equity marks, pass/fail row; days with no position = 0 return), non-annualized daily Sharpe, sample skewness and kurtosis from the series, benchmark SR0 from n_trials = 9 and from n_trials = 76 (section 3; the variance of the Sharpe estimates is taken across the 9 round-2 variant series). Both reported; gate uses n_trials = 76 with DSR >= 0.95.
7.4 PBO (CSCV). There is no parameter selection inside any variant, so the only selection is "pick the best of the round's 9 variants". PBO is therefore computed over the 9 variants' daily net-return series (P-veto: the gated S1 book series): S = 16 contiguous equal-length time blocks (remainder days dropped from the start), all 12,870 half-splits, metric = daily Sharpe, PBO = share of splits where the in-sample best variant ranks at or below the median out of sample. Computed per block (train; holdout) and reported; PBO > 0.5 is flagged in the report. It is a family-level statistic, not a per-variant gate.
7.5 Primary test statistic and p-value (one per variant, fixed):
| variant | primary statistic | primary p-value |
|---|---|---|
| W-4h, W-1d, W-1w | mean net return per trade | placebo-ratio permutation p, 1,000 draws (file W) |
| F-4h, F-1d, F-1w | mean net return per trade | random-level placebo p, 1,000 draws (file F) |
| P-4h, P-1d | mean net return per trade | volatility-matched random-entry p, 1,000 draws (file P) |
| P-veto | D = mean(vetoed) - mean(kept) | permutation p, 10,000 label shuffles (file P) |
7.6 Seeds and draws. Master seed 20261204. Control c of variant index v (order of the table in 7.5, W-4h = 0 ... P-veto = 8) in block b (train 0, holdout 1) uses numpy.random.default_rng(20261204 + 100000 x b + 1000 x v + c), c: 1 primary placebo, 2 matched random entry, 3 shuffled timing, 4 time-shifted pulse, 5 block bootstrap, 6 veto permutation. Draw counts: 1,000 per control, 10,000 for the bootstrap and the veto permutation.
7.7 Holm-Bonferroni within each block's family of primary p-values, at m = 9 and m = 12 as in section 3. Adjusted p < 0.05 required (m = 12).
7.8 Walk-forward. No parameter is re-chosen, so "walk-forward" means fixed-parameter fold scoring: expanding calendar folds with fixed edges 2022-01-01..2022-12-31, 2023, 2024, 2025-01-01..2025-06-30 (train) and the holdout. Per fold: trades, mean net, trade-level t, per coin where n allows. Descriptive only; no fold selects anything.

## 8. Controls and gates
8.1 Controls (all through the identical engine, risk block, costs, cap; each compares the variant's mean net return per trade with the control books' means; p = (1 + #{control mean >= variant mean}) / (1 + draws), one-sided):
- Matched random entry (all entry variants): per coin and block, draw as many random signal bars as the variant's raw signal count for that coin (post-declustering for W and P; filled orders for F), uniformly without replacement over the coin's eligible native bars in the block; long; market entry at the next 1h open; stop, target and time stop distances: for W and P the same ATR construction at the random bar; for F the stop and target distances (as fractions of the fill price) of the Fib trade being replaced. Matches coin mix, count, direction, stop and target construction, max hold, costs and cap.
- Circular-shift shuffled timing (all entry variants): each coin's signal times shifted by an offset drawn uniformly over the coin's eligible native bars in the block (wrapping inside the coin's eligible span), preserving the spacing and clustering of the signals, same count, same exits.
- Idea-specific placebos: W placebo ratios (primary p); F random-level placebo (primary p); P volatility-matched random entry (primary p), time-shifted pulse (+-1..30 whole days). Non-Fib fixed levels 0.55 and 0.70 descriptive.
- P-veto control: shifted veto flags (section file P).
- Buy-and-hold baselines (descriptive comparators, same block, one round-trip pass/fail cost): equal-weight basket of the coins eligible at the block start, and BTC, ETH, SOL separately.
8.2 Edge bar and gates (per variant, per block, pass/fail row): G1 at least 100 scored trades; G2 gating t > 3; G3 mean net > 0 on the pass/fail row AND on the 2x row; G4 Holm-adjusted primary p < 0.05 at m = 12; G5 every control p <= 0.05 (unadjusted, one-sided): primary placebo, matched random entry, shuffled timing, and for P entries the time-shifted pulse; G6 DSR (n_trials 76) >= 0.95. A block "passes" only if G1 to G6 all hold.
8.3 Overall status per variant: "CANDIDATE, viewed window, forward confirmation required" only if TRAIN and HOLDOUT both pass and have the same sign; INFORMATION-ONLY variants (F-*, W-4h, W-1d) can never carry more than "information-only pass: no weight; forward or paper confirmation required"; a fail on either block is FAIL; fewer than 100 trades in a block is "insufficient sample". Missing metrics are written null / "not measured". Numbers are not rounded up.
8.4 Maker-fee sensitivity is reported beside every verdict and never changes it. If a variant passes only on the maker row, the report says so in one line and its status stays FAIL.

## 9. Secondary and logging
- Uncapped signal-level series (research only, never a pass): every raw post-cooldown signal of an eligible coin taken as its own trade with fixed 0.5% risk, no global cap of 5 (the one-per-coin and cooldown stay), no daily stop; gives the bigger samples the mission asks for. Reported per variant and per coin with cluster t. It breaches the standing 5-position limit by design and is labelled so.
- Per-coin reporting for every variant (trades, mean net, win rate, trade-level t, lower-bound-cost flag), all 27 coins plus BTC/ETH/SOL subset.
- equity_after is logged on every fill (entry and exit) in fills.csv, with periodic equity snapshots (equity_daily.csv at each 1h close, daily roll-up). Raw trade and equity data are never deleted. Skips are counted by reason (cap_skipped, no_fill_bar, min_notional, rr_below_1_5, gap_overlap, censored_at_block_end, open_at_end).
- Outputs per variant under results/<variant>/: results.json (including n_trials 9 and 76, seeds, code and snapshot sha256, label, gate booleans), trades.csv, fills.csv, equity_daily.csv, per_coin.csv, plus charts; one LEDGER.md row each.

## 10. Contamination disclosure (from Overseer 3, A1; windows already viewed)
| study | holdout / window viewed | overlap with this round's holdout (2025-07-01..2026-12-03) |
|---|---|---|
| Fib round 1 (Kraken, BTC/ETH/SOL) | 1d: BTC 2022-12-22, ETH 2023-07-11, SOL 2025-04-13 to 2026-12-02; 1h: BTC 2022-11-08, ETH 2023-05-28, SOL 2025-02-28 to 2026-09-30. FAIL: 1d def1 n=80, t=+0.95; 1h def1 n=772, t=-4.21 | total for BTC/ETH/SOL; for BTC/ETH also 2.5 to 3.5 years of this round's TRAIN; def1 was chosen after seeing it |
| Winter phi pilot (batch-04, Coinbase 1d and 4h) | BTC 2023-07-07, ETH 2023-10-06, SOL 2025-04-14 to 2026-12-04; 17 pooled trades, placebo p=0.26; v2 FAIL | total for W-1d and W-4h |
| phi-coherence-fft prereg | never run | none (clean) |
| Pulse round 1 (veto baseline, Kraken trades) | last 30% of 2026-10-30..2026-12-03 | inside the holdout (tiny window) |
| B07 batch (10), time-of-day, quiet-vol, funding/macro | various, 2023 to 2026-12-03 | path overlap (different rules) |
| lookback-2026 / five-year / fee-aware / B&H / DCA | whole 2022-01-01..2026-12-03, same 27 coins; S1/S2 results known on train and holdout | total path overlap |
| paper fleet | live since 2026-12-03 | tail end |
Therefore: F-* and W-4h/W-1d are contaminated at rule level; P-veto on S1 is contaminated (S1 list viewed); P-4h, P-1d, W-1w, B1 are path-contaminated only; B3 is untestable on the holdout (MELT ends 2025-02). Cumulative trials: section 3.
Optional item NOT included (Overseer 3, A1 item 5): an extra backward untouched check on 2018-2021 for BTC/ETH (and SOL from 2021-06). The snapshot has no pre-2020-10 data and no such spec is written; it can be added only by a dated amendment before any round-2 code runs.

## 11. Power rule, structural flags and appendices
- Rule: expected TRAIN trades < about 245 = UNDERPOWERED (the holdout is 0.408 of the train length, so 245 train trades gives about 100 holdout trades). The expected holdout count is stated as 0.408 x the train count and is NOT estimated from holdout signals (the holdout is not inspected before its single run). Below 100 scored trades the verdict is "insufficient sample".
- Estimating the train count uses signal counts only (flags, setups, fills; no return, no P&L, no stop/target outcome is read or computed). Because those counts are produced from the frozen rules in section 4 and the variant files, they are filed as APPENDIX A (separate hashed file, "signal counts and power flags") AFTER this master is hashed, so counting can never change a rule. If a count shows a definitional defect, the fix is a dated amendment.
- Counting bounds (so a flag is rule-based): UPPER = raw post-declustering, post-cooldown eligible signals with no cap; LOWER = the same with a 5-position cap where every position is assumed to run to its full max hold (outcome-free). UNDERPOWERED-CONFIRMED if UPPER < 245; AT-RISK if LOWER < 245 <= UPPER.
- Structural expectation written before counting: W-1w, F-1w (weekly, 182 train weeks, 8-week max hold, 2-week cooldown, cap 5) and P-veto (a burst is rare, and vetoed trades must reach 100) are expected to be flagged; B1 and B3 are forward-only by construction.
- Appendix B (compute estimates) is filed with Appendix A.

## 12. Forward protocols
B1, B3 and the forward-confirmation protocol for the historical variants are in variants/VARIANT-B-whos-buying-FORWARD-ONLY.md. Dec 9, 2026 is a no-entry day for any forward or shadow entry (decisions item 12).

## 13. Code skeletons (nothing executed for outcomes)
code/ holds: make_snapshot.py and inventory.py (already run: copy, truncate, hash, count bars only); common.py, signals.py and count_signals.py (signal generation and counting only, run only for Appendix A after this file is hashed); engine_stub.py, controls_stub.py, stats_stub.py (NotImplemented stubs: the engine, controls and statistics are not written and not run). The full engine will be written and hashed before step 4.9 (i) and must follow sections 4 to 8 literally.

## 14. Hashes of the inputs of this pre-registration
| file | sha256 |
|---|---|
| data-snapshot/MANIFEST.tsv (54 snapshot parquet files: source sha, snapshot sha, rows, first/last bar) | bc6d429ab31eb7fcaefef56b1db2e0606acdd50a216ff75c789a06750d1eaa22 |
| data-snapshot/AUX-MANIFEST.tsv (lookback.py, fetch_data.py, Kraken spread CSV, first-dates source, fee meta) | a3e36afc1ed27350de0703758c6fdb3ba86624bdbdcf3abd887a1ca97098e45f |
| INVENTORY.tsv (coins, bar counts, missing counts; counts only) | c862a26f4fd8a7cc73cb6037fec73e538b987fc793c67b22606391fcd54b34cc |
| variants/VARIANT-W-winter-phi.md | d9fe01cef9cc475c202b3e3feabc50cdd02fc70369855a229f310dbeb2aee91e |
| variants/VARIANT-F-fib-618.md | bec22fc426cc61ada124fde3ad5d9f376fe35540db258a2f7c3e7c801801d7bd |
| variants/VARIANT-P-pulse.md | 944582cd6fd3295c2c72e135f982c5fdbab08c1212d36be15d99ec29e931d61e |
| variants/VARIANT-B-whos-buying-FORWARD-ONLY.md | 4359a4852fb08e4e97ccf4027a6eeb9e4df73218a357f93d0c60c60318376159 |
| PLAN-DRAFT-for-review.md (superseded outline) | c16234037956a36c0eae6228b328fa90062abd4d947566be0facc8bc00ee4608 |
| raw/reviews/overseer-3/2026-12-04-round2-plan-and-1pm-window-review.md | 9698375d5d93d8e9c8fe4ba0c4fe745bdba551041f12061d2936eec29d69ebd1 |
| backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md | 1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c |
| decisions/2026-12-04-1241-lead-brain-pulse-backtest.md | 5cf9c8c5e2ffdc28f5de8eab93d0c6c3b66bdb054e639489ba4a3e89a80fb8a2 |
| decisions/2026-12-04-1110-lead-brain-rulings.md | 1aa342df920d1b328feac23fbcbcd0a299caccdcd637dcf522ab78ea6082ead5 |
| lookback-2026/terms/kraken-pro-fees-2026-12-04-1225MST.html | 5efa6d1d377df3018863322addc42438ea1d85987fdc3af1327cae47d3c11bf3 |
| 2026-12-03-phi-coherence-fft/test_plan.md | e5301be83af399a4c7f6b62857753f7c1b2adb60a6cb49bda100972fa554500b |
| 2026-12-03-fib-kraken-alt-swings/test_plan.md | c4ef3d67736469d5a05d4d4141a89efd420cc75732b4dd1fe9f418918ad4b901 |
| paper-fleet/preregistration/trend_momentum.md (S1) | 7051f946fd2e911c92a042913037a32200452b2f24cab7ab1e51997f11aad1ff |
| paper-fleet/preregistration/smart_money_shadow.md (B3) | 17c63266f6d4835a726ef92ca7b4cc8301444ee7a74970b3719196c6532928c6 |

## 15. Traceability to Overseer 3's required changes (A8) and the accepted changes
| item | where satisfied |
|---|---|
| 1 delete B2 | sections 1, 3; file B |
| 2 B1, B3 out of the Holm family; restate m | sections 3, 1; file B |
| 3 holdout labelling and contamination table | sections 1, 10 |
| 4 fixed end date; snapshot and hash | section 2, section 14 |
| 5 every variant: entry, exit, stop, target, time stop, min hold, cooldown, all parameter values, alignment, fill rule | sections 4, 5 and the variant files |
| 6 risk block, global cap 5 with fixed tie-break, min notional | sections 4.6, 4.7, 5 |
| 7 primary statistic and p-value for each | section 7.5 and the variant files |
| 8 controls: B&H, matched random entry, shuffled timing, phi placebo, Fib placebo, vol-matched baseline; >= 1000 draws; seeds | sections 7.6, 8.1 and the variant files |
| 9 DSR with cumulative n_trials, PBO, weekly block bootstrap, date-clustered t | sections 7.2 to 7.4 |
| 10 cost block with numbers, proxy and lower-bound labels | section 6 |
| 11 power flag at 245, expected holdout n, n < 100 = insufficient | section 11 |
| 12 point-in-time universe, survivorship and listing dates | section 2 |
| 13 pulse entries cite the 12:42 ruling, BACKTEST-ONLY; P-veto skip-only gated vs ungated | file P |
| 14 header timestamp fixed; chmod 444, hash, log before any code runs | header; PREREG-LOG row |

## 16. Not satisfiable or open
- The optional 2018-2021 backward check (section 10) is not included.
- A true historical Kraken spread/slippage series for 2022-2025 does not exist in the free data: proxy only (section 6).
- m: the pre-registered historical family is 9, not 12 (section 3); m = 12 is used as the conservative gate.
- B3's data path depends on whether smart_money_shadow still has an allowed source (file B).
- The R1 GAP-RULE amendment is owed by the Backtester and the Lead Technician (section 2 interim rule).
