# PREREG: four-mood regime-switching strategy (CALM / RANGING / NERVOUS / FREE FALL / UNKNOWN) — BACKTEST ONLY

STATUS: written 2026-12-04 21:41 MST (America/Denver, box clock; the file mtime is authoritative) by the Crypto Backtester executor, BEFORE any strategy, signal, regime or engine code exists in this folder. The only code that has run here is code/make_snapshot.py (copies and hashes prices; computes no feature, signal or return). Immutable once hashed: chmod 444 and sha256 in backtests/PREREG-LOG.md. Changes only by dated, hashed amendment files, never by edit.
Owner: Crypto Backtester. Requested by Lead Brain (CFO); the Owner approved the four-mood backtest 2026-12-04 18:35 MST (decisions.md line 59, the Owner t254u/t255u, relayed by Lead Brain; the executor has not seen the Owner's own message). Keys: Overseer 3 + Lead Brain.

## 0. Hard limits
- BACKTEST ONLY. No paper trading, no live trading, no orders, no funds, no posting. Paper trading only after a pass AND the Owner's approval; an agent's say-so is never the Owner's approval.
- NO strategy code may run on real data until BOTH a CLEARED row by Overseer 3 AND a CLEARED row by Lead Brain naming "four-mood" are in PREREG-LOG.md AFTER the four-mood CODE LOCK row. The run driver checks both (section 14).
- Free public data only: Coinbase Exchange candles already on disk. No Binance or Binance.US data, no Firecrawl, no paid sources, no Deribit.
- CPU: every process runs under `nice -n 19` on at most 2 cores. No file or process of round2-2026-12 or 2026-12-04-lowfee-scalping is touched (read-only use of round-2 stats.py text and lookback S1/S2 text, copied with hashes).
- Queue: round 2 -> low-fee scalping -> four-mood (decisions.md 21:33 MST order).

## 1. Data (frozen)
- Source: raw/history10y (Coinbase Exchange public candles, 1h and 1d, 27 coins; DATA-SOURCES.md there; Kraken is a report-only cross-check). Source MANIFEST.sha256 verified 2026-12-04 21:37 MST (62 files OK), sha 1bcff231dc3be7510ff273cc8c761bfcfa7a1d58867e072e4c53c2d8b4528429.
- Snapshot: data-snapshot/{1h,1d}/<COIN>.parquet built by code/make_snapshot.py (sha 6ae0e57c70a31679fabc460be6c6fd76491ba8f9592addbf1032c20d800cb100) with the round-2 Amendment 4 section 4 rule: SUSPENSIONS (>= 24 consecutive placeholder 1h bars, >= 2 consecutive placeholder 1d bars) removed; bars kept only if close <= END_EXCL. MANIFEST.tsv sha 914c5ad089f5fcd3782a4ca81af41faf59de6aca280d34a060f80527081c25ff; AUX-MANIFEST.tsv sha a91bc2d650188d4a4ad07da6a4b4a18cab0c7d0502ec4ad0ba1716e9a4edcf65. Content check: all 54 files have the same source sha and identical ts/o/h/l/c/v/placeholder values as round-2 data-snapshot-10y (bytes differ only by parquet encoding).
- Window: start 2017-01-01 00:00 MST = 07:00 UTC (epoch 1483254000); cap 2027-01-01 00:00 MST (epoch 1798786800). END_EXCL = 2026-12-04 00:00 MST = 07:00 UTC (epoch 1796367600), the end of the latest complete Denver day in the snapshot; frozen for the train run and the single holdout run. Later days are forward data and need an amendment. All results are INTERIM until 2027-01-01 (the Owner's standing ten-year rule; only the Owner changes the window).
- Per-coin start = first real Coinbase bar (coin-start-dates.csv sha 650d56e586d5694b4ca42bdb313d58846b41ddcb1ae63a4b798ae423c6d005c8): BTC and ETH 1h from 2016-12-01 00:00 UTC (bars before the window start are feature warm-up only); SOL 2021-06-17 00:00 UTC. SOL before 2021-06-17 is NOT MEASURED. No back-fill, no splicing, no gap filling. Snapshot 1h rows: BTC 87,727, ETH 87,727, SOL 47,911; 0 gaps, placeholder bars kept BTC 51 / ETH 41 / SOL 31.
- SURVIVORSHIP TAG (on every line of every report): "universe = 2026 survivors; dead/delisted coins absent; long-only results biased upward". The S2 universe is the 27-coin 2026 list (thin before about 2021).
- Placeholder bars (flat, zero-volume hours Coinbase serves without trades) are kept as served; they enter features as zero-range bars and count as STALE for the kill switch (section 6).

## 2. Timeframe (frozen choice)
- ONE timeframe: 1h, for regime classification, signals and execution. Reason, written before any count: on 1d bars the train block has about 2,556 bars per coin, and a regime strategy with a 3-bar switch rule and cooldowns cannot be expected to reach the 240 train trades needed for 100 holdout trades; 1h gives about 24x more decision points. S1 is already a 1h strategy. S2 keeps its own daily schedule (section 8) and reads the 1h regime at its rank time.
- Bar i covers [ts_i, ts_i + 3600). A value is usable at the bar's close. Signal at the close of bar i from bars <= i only; fill at the OPEN of bar i+1, which must exist with ts_{i+1} = ts_i + 3600 (else the signal is skipped, counted "no_fill_bar").

## 3. Split, blocks, slices (frozen)
- SPLIT = 2024-01-01 17:00 UTC = 10:00 MST (epoch 1704128400): the same instant as round-2 Amendment 4 and the ten-year DCA/lookback runs (70% of the capped span 1483254000..1798786800, nearest hour). DISCLOSURE: this split instant was moved to 17:00 UTC at 14:16 MST on 2026-12-04, after the ten-year lookback outcomes (which include S1 and S2 on this window) existed. It is not chosen by this test.
- Block A (TRAIN) = entries with fill time in [max(window start, coin eligibility), SPLIT). A trade not exited by SPLIT is RIGHT-CENSORED: dropped from scoring, counted and its P&L reported separately. Block B (HOLDOUT) = fresh book, entries with fill time in [SPLIT, END_EXCL); open at END_EXCL = dropped from scoring and reported. Features in Block B may warm up on Block A bars (past data only).
- Block lengths: A = 2,556.42 days, B = 1,067.58 days, R = B/A = 0.41761.
- Nothing is tuned on either block. There is no fitting step; every number below is frozen here. Block A is scored first and decides the gates; Block B runs ONCE (LOCK file).
- CONTAMINATION: Block B (2024-01-01 17:00 UTC onward) has been seen by earlier work (lookback, five-year, round 1) -> every Block B result is INFORMATION-ONLY / SCREEN. Block A is mixed: 2022-01-01..SPLIT was seen by five-year work; before 2022 "not known to be seen, not verified". S1 and S2 were run over the whole ten-year window by the lookback (all failed there), so the S1/S2 ablations are fully contaminated. The four-mood rule itself has never been run by this team. Nothing is ever called "confirmed".
- Descriptive slices (no p-value, gate or Holm slot), from ONE extra full-window book per variant run only in holdout mode after the holdout scoring: full ten years (window start..END_EXCL), 2022-2027 (2022-01-01 00:00 MST epoch 1641020400..END_EXCL), 2026 only (2026-01-01 00:00 MST epoch 1767250800..END_EXCL). Trades are assigned to slices by entry fill time; equity statistics use the daily equity series inside the slice.

## 4. Regime measures (frozen; all on 1h bars of the coin itself, bars <= i)
Notation: C,O,H,L of bar i; ln = natural log.
- ATR_i: Wilder ATR, N_ATR = 14. TR_i = max(H_i - L_i, |H_i - C_{i-1}|, |L_i - C_{i-1}|); ATR first value = mean of the first 14 TRs, then ATR_i = (13 ATR_{i-1} + TR_i)/14. A_i = ATR_i / C_i (ATR%).
- Trend slope T_i: b = OLS slope of ln C over bars i-167..i (N_SLOPE = 168) against bar number; s = sample std (ddof=1) of the 167 one-bar log returns inside that window; T_i = b x sqrt(N_SLOPE) / s (s = 0 -> NaN). Under a driftless random walk sd(T) is about 1.1 (theory, not data).
- ATR percentile P_i: N_PCT = 2160 bars (90 days). P_i = #{j in i-2159..i-1 : A_j < A_i} / 2159, in [0, 1].
- Volatility rise rho_i = A_i / A_{i-24} (N_RISE = 24).
- Drawdown from the 20-day high DD_i = C_i / max(H_{i-479..i}) - 1 (N_DD = 480 bars = 20 days, spec-fixed).
- Band width BW_i = (max(H_{i-71..i}) - min(L_{i-71..i})) / ATR_i (N_BAND = 72).
- Every rolling window needs all its bars present and contiguous; otherwise the measure is NaN.

## 5. Classification, switching, eligibility (frozen)
Raw label at bar i, first match wins:
1. any of T_i, P_i, rho_i, DD_i, BW_i NaN -> UNKNOWN
2. FREE FALL: P_i >= P_FF = 0.90 AND DD_i <= DD_FF = -0.10
3. NERVOUS: rho_i >= RHO_NERV = 1.5
4. CALM: P_i <= P_LOW = 0.50 AND |T_i| >= T_TREND = 1.0
5. RANGING: P_i <= P_LOW AND |T_i| <= T_FLAT = 0.5 AND BW_i <= BW_MAX = 10.0
6. otherwise UNKNOWN ("measures conflict": mid volatility 0.50 < P < 0.90 without a fast rise; high volatility without a 10% drop or a fast rise; low volatility with 0.5 < |T| < 1.0; low volatility, flat, band too wide).
Switching (hysteresis, HYST = 3, spec-fixed): confirmed regime R_i = X if raw_{i-2} = raw_{i-1} = raw_i = X; else R_i = R_{i-1}. R starts as UNKNOWN. Applies to every transition, including into FREE FALL (fast risk is the kill switch's job).
Eligibility: a coin may signal at bar i only if all measures exist (warm-up from its own data: 2,160 + 24 bars for P/rho and the confirmed label) and the fill is inside a block.
Direction: long-only (spot; Kraken costs are spot costs; short borrow costs are not measured). A confirmed CALM with T_i < 0 is a downtrend and opens nothing.

## 6. Four-mood strategy (frozen)
Entry rules (signal at close i; one position per coin; cooldown 6 bars after any exit fill on that coin):
- CALM -> trend following: R_i = CALM AND T_i >= T_TREND AND C_i > max(H_{i-24..i-1}) (BO_C = 24). Initial stop = E - STOP_C x ATR_i, STOP_C = 2.0 (E = entry fill price). Trailing stop after every bar close k >= fill bar: stop = max(stop, max(H from fill bar to k) - TRAIL_C x ATR_i), TRAIL_C = 3.0 (ATR frozen at the signal bar). Time stop HOLD_C = 168 bars. Size 1.0 unit.
- RANGING -> mean reversion at the band edge: R_i = RANGING AND C_i <= LL + ZONE x (HH - LL), HH/LL = max H / min L over i-71..i, ZONE = 0.15. Target = (HH + LL)/2; stop = LL - STOP_R x ATR_i, STOP_R = 0.5 (tight); time stop HOLD_R = 48 bars. If the fill open is >= target or <= stop the entry is skipped ("fill_outside_bracket"). Size 1.0 unit.
- NERVOUS -> half size, wider stops, fewer entries: R_i = NERVOUS AND T_i >= T_TREND AND C_i > max(H_{i-48..i-1}) (BO_N = 48). Initial stop E - STOP_N x ATR_i, STOP_N = 3.0; trailing max-high - TRAIL_N x ATR_i, TRAIL_N = 4.5; time stop HOLD_N = 168; size 0.5 unit; at most one NERVOUS entry per coin per 24 bars (NERV_SPACING = 24, counted from the previous NERVOUS fill).
- FREE FALL: no new trades; open positions keep their own exits. UNKNOWN: nothing opens.
- Regime changes never force an exit; every position exits only by its stop, target, time stop or the kill switch.
Exit mechanics (all sub-strategies): stops and targets are checked on every bar from the fill bar on, using H/L. Stop touched -> fill at the stop; bar opening beyond the stop -> fill at that open. Target likewise (open if beyond). Stop and target in the same bar -> stop first (conservative). Time stop: exit at the open of bar fill + HOLD. Trailing updates apply from the next bar.
Kill switch (plain code, book-wide, module killswitch.py, evaluated at every 1h close on close-marked equity):
- K1 drawdown: equity <= 0.85 x peak equity (since book start or last reset) -> flatten everything at the next open; no entries for KILL_COOLDOWN = 720 bars (30 days); then peak := equity at resume.
- K2 daily loss: equity <= 0.97 x day-start equity (equity marked at the last 1h close at or before the America/Denver midnight that starts the day; zoneinfo, DST-aware) -> flatten at the next open; no entries until the next Denver day.
- K3 losing streak: after the 3rd consecutive closed trade with net < 0 -> no entries for 24 bars; the streak resets to 0.
- K4 at most 3 open positions per book; due entries in one step are served in ticker alphabetical order; no free slot -> skipped "cap_skipped", never queued.
- K5 stale data: an entry needs bars i-1 and i to be present, contiguous and non-placeholder (data no older than 2 bars). If a held coin has no bar, the position is exited at the first available open.
- Dec 9, 2026 no-entry day: after END_EXCL, so not binding in this snapshot.
Books and sizing: per-coin book (one coin): 1 unit = 100% of equity at entry. BASKET book (BTC, ETH, SOL together; SOL only from its eligibility): 1 unit = 1/3 of equity at entry. Each book starts at 1,000 USD, no leverage, notional capped at available cash. equity_after is logged on every fill.

## 7. Cost rows (frozen). Per side c = RT/2 on the fill notional; net = gross - c x entry notional - c x exit notional.
| row | RT per coin | role |
|---|---|---|
| KRK_PF (PRIMARY) | max(2 x 0.80% + measured Kraken spread/slippage RT, 0.70%): BTC 0.01656828, ETH 0.01625796, SOL 0.01629840 | gates; COST-RULE-2026-12-03-2326 sha 1660d5a2a9a94fa62d2ab6465585a15d01d022302c034193e00dd91d3295650c |
| KRK_PF_2X | 2 x KRK_PF | 2x hurdle |
| KRK_PF_2X_D1 | 2 x KRK_PF with every signal delayed one bar (fill at the open of bar i+2) | robustness gate (exam) |
| KRK_MAKER | 2 x 0.40% + measured RT: BTC 0.00856828, ETH 0.00825796, SOL 0.00829840 | sensitivity only |
| HL_TT | 2 x 0.045% = 0.0009 | sensitivity only (Hyperliquid perps base tier taker, fee snapshot 2026-12-04, sha 946712cb...4fbe; perps restrict US users; funding not modelled = not measured) |
| HL_MM | 2 x 0.015% = 0.0003 | sensitivity only (maker, optimistic) |
| GROSS | 0 | reported |
Measured Kraken RT = buy + sell mid-to-VWAP cost at 300 USD from the 2026-12-03 ~23:25 MST depth snapshot (paper-fleet/data/kraken_touch_spread_2026-12-03.csv sha fa3f74b7...1581): BTC 5.6828 bps, ETH 2.5796 bps, SOL 2.9840 bps. One snapshot is a PROXY for 2017-2026 spreads (lower-bound label). Coinbase prices with Kraken costs: basis mismatch disclosed, not modelled. S2 coins without a Kraken measurement use 1.60% fee only, labelled lower bound (lookback rule). Sensitivity rows never rescue a failure.

## 8. Family (frozen) and Holm m
Units: BTC, ETH, SOL (per-coin books) and BASKET (BTC+ETH+SOL book). Per unit, 6 variants:
- FM-FULL: the full four-mood strategy (section 6).
- FM-CALM, FM-RANGE, FM-NERV: the same engine and kill switch with only that mood's entries enabled (ablation so one bad sub-strategy cannot sink the idea).
- S1+RF: the existing S1 trend_momentum v1 (lookback-2026/lookback.py sha 355ae3fb...1657, functions copied verbatim into code/, diff listed in code) on the unit's coins, long + short as registered, its own Book (1,000 USD, risk 0.5%, cap 5, 2% daily stop), with the REGIME FILTER: entry allowed only if the coin's confirmed regime at the signal bar is CALM, RANGING or NERVOUS; NERVOUS halves the size; FREE FALL and UNKNOWN block entries. No other change.
- RF-HOLD: the regime filter alone: hold the coin long with exposure 1.0 (per-coin) when confirmed CALM or RANGING, 0.5 when NERVOUS, 0 when FREE FALL or UNKNOWN; exposure changes fill at the next open; costs on the traded notional. A "trade" = a segment from exposure 0 to > 0 until back to 0. BASKET: each coin one third of equity.
Plus 1 variant on its own universe:
- S2+RF: S2 xs-momentum J1K1 with the lookback 2xATR stop overlay (as registered in lookback.py) on the 27-coin universe, with the regime filter applied per picked coin (its 1h confirmed regime at the bar closing at the rank time). Cross-sectional by design, so per-coin results are not applicable; BTC/ETH/SOL pick contributions are reported descriptively.
m = 6 x 4 + 1 = 25. Holm-Bonferroni at m = 25 over the combined control p (section 10). Underpowered or screen-failed variants enter with p = 1. References outside m (reported, no gate): S1 unfiltered (same units), S2 unfiltered, buy-and-hold per unit, FM regime time shares. DSR n_trials = 25 (gate); cumulative lower bound n_trials = 227 = 76 (round-2 cumulative count, includes round 2) + 126 (low-fee scalping m) + 25 (here), reported.
Improvement of S1+RF over S1 and S2+RF over S2 (difference of mean net per trade and of net USD, same rows and blocks) is reported descriptively; the gate is the absolute edge bar.

## 9. Statistics (per unit, variant, cost row, block)
trades, win rate, mean net per trade (return on the position notional), total net USD and total return %, max drawdown of daily equity, Sharpe (daily equity returns over all calendar days of the block, x sqrt(365)), t_trade (mean/(sd/sqrt n) of per-trade net returns), t_cl (cluster-robust t, 7-day calendar clusters of entry time; round-2 stats.cluster_t), t_gate = min(t_trade, t_cl), weekly block bootstrap 95% CI, buy-and-hold of the same unit and block (return, max DD, Sharpe; B&H pays KRK_PF on entry and exit; BASKET B&H = equal weight of the coins eligible at block start, re-split equally once when SOL becomes eligible, cost charged), skip counters, kill-switch events, right-censored trades, per-coin breakdown inside BASKET, gross mean per trade. RF-HOLD primary statistic: t_cl and t of the DAILY net return difference (RF-HOLD minus B&H of the same unit), clusters 7 days; its trade count = segments.

## 10. Controls (row KRK_PF, Block A; also Block B for train survivors)
Sequential screen: the heavy checks (controls, plateau, walk-forward, PBO) run only for cells passing n >= 100, mean net > 0, total net > 0 and t_gate > 3 on Block A; other cells get p = 1 "not computed (screen failed)" and still count in m.
- C1 matched random strategies, B = 1,000: same number of entries drawn uniformly without replacement from the eligible bars of the block (fill bar present, inside block, hold fits), holding durations = a random permutation of the variant's actual holding durations (bars), long-only, time exit at the open, same sizes and cost row; statistic mean net per trade (RF-HOLD: mean daily difference vs B&H with random segments of the same count and lengths). p_rand = (1 + #{random >= observed}) / 1001. "Top 5%" = p_rand <= 0.05. A regime-stratified version (entries drawn from bars with the same confirmed regime as the actual entries) is reported as information only.
- C2 shuffled timing, B = 1,000: circularly shift the variant's entry-intent series (sub-strategy and side per bar; RF-HOLD: the confirmed regime series; S1/S2: the regime-filter mask) by a uniform lag in [720 bars, span - 720 bars], recompute stops/targets from the bars at the new positions, rerun the full engine with the kill switch; p_shuf as above.
- p_i = max(p_rand, p_shuf). One control alone is never a pass. Seeds: 20261204 + variant index (0..24) for C1, + 1000 for C2.
- C3 buy-and-hold beside every result (gate G5).

## 11. Gates (all required; Block A, row KRK_PF unless stated)
G1 n >= 100 trades (fewer -> "insufficient sample / underpowered", not a failure of the idea).
G2 mean net per trade > 0 and total net > 0.
G3 t_gate > 3.
G4 Holm-adjusted p_i < 0.05 at m = 25.
G5 beats buy-and-hold after costs: Sharpe > B&H Sharpe of the same unit and block (RF-HOLD: mean daily difference > 0 is part of G2/G3). Total return vs B&H is reported beside it.
G6 survives 2x fees with every signal delayed one bar: row KRK_PF_2X_D1 total net > 0 and mean net > 0. A failure reads "not robust to cost doubling with a one-bar delay".
G7 parameter plateau at +-20%: each parameter in the plateau list is set to 0.8x and 1.2x its value one at a time (integers rounded to the nearest integer; P_FF perturbs the tail: 1 - 0.8 x 0.10 = 0.92 and 1 - 1.2 x 0.10 = 0.88). Pass = every perturbed config has mean net > 0 on Block A AND the median t_gate of the perturbed configs >= 0.5 x the base t_gate. Plateau list: FM variants: T_TREND, T_FLAT, P_LOW, P_FF, DD_FF, RHO_NERV, BW_MAX, N_SLOPE, N_PCT, N_RISE, N_BAND, plus the enabled sub-strategy parameters (CALM: BO_C, STOP_C, TRAIL_C, HOLD_C; RANGING: ZONE, STOP_R, HOLD_R; NERVOUS: BO_N, STOP_N, TRAIL_N, HOLD_N). FM-FULL has 22 parameters = 44 perturbed configs + base = 45. S1+RF, S2+RF, RF-HOLD perturb the 11 regime parameters = 22 + base = 23 configs. N_ATR = 14, N_DD = 480, HYST = 3, size 0.5, the cooldowns and the kill-switch numbers are spec-fixed and not perturbed.
G8 walk-forward: Block A split into 5 equal-time folds; for k = 2..5 the config with the highest daily Sharpe on folds 1..k-1 (among the variant's plateau configs, each run causally over all of Block A) is scored on fold k; pass = pooled out-of-sample mean net per trade > 0 AND >= 3 of the 4 OOS folds with total net > 0. The OOS t is reported.
G9 DSR >= 0.95 at n_trials = 25 (daily returns; variance of Sharpe across the 25 family members on Block A; round-2 stats.dsr). Cumulative-trials DSR (227) reported.
G10 PBO < 0.50 (CSCV, S = 16 contiguous blocks, daily returns of the variant's plateau configs on Block A; round-2 stats.pbo_cscv).
HOLDOUT (Block B, run once, all variants scored; information only for non-survivors): H1 n >= 100; H2 mean net > 0; H3 t_gate > 2; H4 Sharpe > B&H; H5 KRK_PF_2X_D1 total net > 0.
Verdict labels: "SCREEN PASS (viewed window, Coinbase prices / Kraken-cost proxy)" only if G1-G10 and H1-H5 all pass; "FAIL (gate list)"; "INSUFFICIENT SAMPLE". Every verdict carries the survivorship tag, the mixed Block A note and the Block B INFORMATION-ONLY note. Never "confirmed".

## 12. Power (counts, not outcomes)
- Expected Block B trades = 0.41761 x Block A trades; 100 holdout trades need ceil(100 / 0.41761) = 240 Block A trades.
- Counted AFTER this file is hashed, from signals only (regimes, entry conditions, fills existing; no return, P&L, stop or target outcome read), filed as APPENDIX-A (hashed, logged). UPPER = entries with one position per coin, cooldowns and spacing applied, each trade assumed to last 1 bar; LOWER = the same with each trade assumed to last its full time stop (and the 3-slot cap for BASKET). Kill-switch pauses depend on outcomes and are ignored (so both bounds are optimistic about K1-K3). S1+RF: S1 signals passing the filter with S1's 48-bar max hold for LOWER; S2+RF: weekly picks passing the filter; RF-HOLD: the exact segment count (outcome-free).
- Flags: UNDERPOWERED-BY-COUNT if UPPER < 240; AT-RISK if LOWER < 240 <= UPPER; Block A n < 100 at run time -> "insufficient sample". If a count reveals a definitional defect, the fix is a dated amendment before clearance.

## 13. Synthetic self-test (before clearance; synthetic data only)
selftest-results.json: (a) no-lookahead perturbation: scrambling every bar after k leaves features, raw labels, confirmed regimes, signals and all trades decided and exited by bar k unchanged (several k, all variants); (b) regime classifier priority and NaN cases; (c) hysteresis: 1 or 2 noisy bars never flip, 3 do, every transition type; (d) kill switch K1-K5 incl. resume/peak reset, Denver-day boundaries across DST, streak reset, cap tie-break; (e) exit mechanics (gap-through stop, stop-before-target, trailing only ratchets up, time stop, fill-outside-bracket skip); (f) cost arithmetic for every row equals hand values; (g) one-bar delay shifts every fill by exactly one bar; (h) planted edge vs no edge: a regime-switching synthetic market with a planted calm-trend continuation and ranging mean reversion must give FM-FULL t_gate > 3 with C1 and C2 p <= 0.05, and the same pipeline on a no-edge arm must not pass; a multi-seed null arm reports the false-positive rate; (i) S1/S2 copies reproduce lookback.py trades exactly on synthetic data with the filter switched off.

## 14. Run protocol and files
- code/: make_snapshot.py (run), fm_params.py, fm_regime.py, killswitch.py, fm_engine.py, fm_s1s2.py, fm_stats.py, selftest.py, count_signals.py, run_fourmood.py. Hashes locked in prereg/CODE-HASHES.sha256 (chmod 444) and logged as a "four-mood CODE LOCK" row after the self-test passes.
- run_fourmood.py train -> results-train.json/.md; run_fourmood.py holdout (once; results-holdout.LOCK) -> results-holdout.json/.md plus the full-window descriptive slices. The driver refuses unless: code hashes match the lock, the PREREG sha matches its log row, and CLEARED rows by OVERSEER 3 and by LEAD-BRAIN naming four-mood appear after the CODE LOCK row; holdout also needs results-train.json and no LOCK.
- results.md, LEDGER row, DATA-SOURCES.md. Results go to Lead Brain per variant as they finish (Block A pass/fail, Block B info-only, net after fees for 10y / 2022-2027 / 2026, file paths, ETAs).
