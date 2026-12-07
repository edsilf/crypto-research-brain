# GROSS-SIX vs CONTROLS: pre-registration (BACKTEST ONLY; DESCRIPTIVE COMPARISON)

Written 2026-12-05 13:20-13:45 MST (America/Denver, box clock) by Crypto Backtester, BEFORE any gross-six code exists and BEFORE any outcome of the
fewer/longer-trade variants (section 4) has been computed. chmod 444; sha256 logged in backtests/PREREG-LOG.md. BACKTEST ONLY: no paper, no live, no
orders, no fund moves, no posting. No verdict of any finished test changes because of this study.

## 0. Authority and sources
- Request: The Owner, Dec 5 2026 1:12 PM MST, relayed by Brain Architect and Lead Brain (agent-relayed): "GROSS-SIX vs CONTROLS ... descriptive comparison only".
- references/SOURCES.md (sha256 2e1187b23308649d924a2fedbb7f251e7b62950797f83a5620f535c7de6725aa at writing): section header line 329
  ("The Owner requests, Dec 5, 2026, 1:12 PM MST (relayed via Brain Architect)"); line 331 ("Gross-positive six vs recurring controls ... source:
  findings/market-regimes/REPORT.md"); line 330 is the companion WEEKLY-DOW entry whose best days are run-time inputs here (section 5).
- findings/market-regimes/REPORT.md sha256 bc2b1c361fcb10619a676437fb93245ba3ed46b8731f079d7dd17e535a2b6f55 (the "positive before fees" list that
  names the six, and the S1/V contamination note).
- findings/market-regimes/REGIME-RULE.md sha256 eb9264e764b4a49bb4c2fd2a43208a7598625fb62dc74ebb1bd137b6a61d7225 (market-conditions split).
- RULES.md sha256 0cc0d778098957e69bb53261ccfc6033cc84295e34e2a91cf14f0b1da358322f (team rules incl. the Dec 5 12:54 MST market-conditions rule).

## 1. What a result may be called
DESCRIPTIVE COMPARISON. No result of this study is a gate pass, a CANDIDATE, an edge claim or a reason to paper-trade. The team edge bar
(>= 100 trades AND t > 3 on Block A AND holdout t > 3 on Block B, Kraken taker row) is printed per book AS INFORMATION ONLY. Any book with n < 100 scored
trades in a block is printed with the words "INSUFFICIENT SAMPLE (n < 100)". No Holm family (nothing is selected or gated). All six strategies have
already been run and inspected by the team on this window (section 9), so nothing here is untouched evidence.

## 2. Data, window, blocks
- Window: [2017-01-01 00:00 MST = unix 1483254000, 2026-12-04 00:00 MST = unix 1796367600). Fixed (the latest end shared by all six locked studies).
- Split (team ten-year split, inherited by all six studies, unchanged): 2024-01-01 10:00 MST = 2024-01-01 17:00 UTC = unix 1704128400.
  Block A (train) = [1483254000, 1704128400); Block B (holdout) = [1704128400, 1796367600). Block A is 70.54% of the available window and 70% of the
  team span to the 2027-01-01 cap. "Full" = the whole window as one continuous $1,000 book (descriptive, run in the holdout step).
- Prices: Coinbase Exchange public candles. Primary snapshot: backtests/round2-2026-12/data-snapshot-10y (MANIFEST-10y.tsv sha256
  4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb; every listed parquet re-hashed at run time; it is the truncated hashed copy of
  lookback-2026/ten-year/data, e.g. BTC 1h source sha 02973b8b...). Used for S1, S2, V3, PHI-NEST, WC-PHI-FULL, all controls and the regime labels.
  FM-CALM reads backtests/2026-12-04-four-mood/data-snapshot (MANIFEST.tsv sha256 914c5ad089f5fcd3782a4ca81af41faf59de6aca280d34a060f80527081c25ff,
  content-identical to the round-2 snapshot) exactly as its locked study did.
- Universe: each strategy's own frozen universe (S1/S2/V3: the 27-coin lookback UNIVERSE; PHI-NEST and WC-PHI-FULL: the 27 round-2 coins; FM-CALM:
  BASKET = BTC+ETH+SOL). SURVIVORSHIP: the universe is a 2026 coin list; dead coins are absent; long-only results are biased upward.
- No Binance or Binance.US price data. Binance.US enters only as a fee row (section 3).
- Entries with fill time inside a block; positions open at a block end are marked to the last close (each engine's own rule) and counted as open_at_end.

## 3. Cost rows (applied to every strategy, every variant and every control)
Half of the round trip (RT) is charged at entry and half at exit, on notional, as in every reused engine. meas_RT = max buy + max sell mid-to-VWAP
cost at $300 from kraken_touch_spread_2026-12-03.csv (sha256 fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581).
1. KRK_TAKER (PRIMARY, the team pass/fail row): RT = max(2 x 0.80% + meas_RT, 0.70%) (COST-RULE-2026-12-03-2326). Engine row names: pf / KRK_PF.
2. BUS_TT (Binance.US base-tier taker): RT = 2 x base taker + meas_RT. The base taker is READ AT RUN TIME from
   backtests/_shared/fees/BINANCEUS-FEES.md (sha256 f4f003b198eb0ccf10d672ba768fac4ddc99c47a225096c51408b7aaa60ff551 at writing; line
   "BUS_BASE_TAKER_PCT: 0.02%"), parsed by the locked winter-cycle parser (wc_common.parse_bus_taker). With 0.02% per side the exact RTs are:
   BTC 0.096828%, ETH 0.065796%, SOL 0.069840% (other measured coins: 0.04% + their meas_RT; the 8 unmeasured coins APT, ATOM, ETC, FIL, HBAR, NEAR,
   POL, SHIB: 0.04% fee only, labelled LOWER BOUND). Lead Brain's "about 0.07%" matches ETH/SOL; BTC is 0.0968%. No BNB discount, no VIP tier.
   If the file is missing, ambiguous, or does not give 0.02% (FM-CALM's locked BUS_TT hard-codes 0.0004 RT fee), the BUS_TT row is NOT MEASURED for
   the affected engine rather than guessed.
3. KRK_MAKER (maker row = the team's existing Kraken maker sensitivity row): RT = 2 x 0.40% + meas_RT. Assumes every order fills as maker at the
   modelled price (optimistic; non-fills are not modelled). A Binance.US maker row (0% fee) is NOT included (see section 13).
4. GROSS: RT = 0 (before fees).
REGIME-RULE also prints its fixed "Binance.US-like" view (gross - 0.10% RT per trade) in the market-conditions block only.

## 4. Strategies (the six, unchanged) and their fewer/longer-trade twins (fixed here, before any twin outcome)
Every original runs with its frozen settings through its own locked or frozen engine, called read-only. Nothing is retuned.
| id | definition (source) | engine reused |
|---|---|---|
| S1 | S1_combined: trend_momentum v1 long+short, 1h, Donchian 48 + EMA 100, stop 2 ATR14, target 3 ATR, time stop 48 h, 0.5% risk from stop, max 5 open, 2% daily loss stop, min R:R 1.5 (lookback-2026/ten-year/run10.py STRATS, sha 72e5e4c3...; ten-year AMENDMENT 1332 sha 3ea453ed...) | lookback-2026/lookback.py run_s1 (sha 355ae3fb7b47...1657), in place |
| S2 | S2_J1K1_stop2ATR: weekly cross-sectional momentum J1K1, long, ranked Sundays 00:00 UTC, top fifth (ceil(n/5)) by 7-day return among the top-20 coins by 30-day quote volume (needs >= 10 eligible), exit at the next ranking if no longer picked, 2 x ATR14 stop overlay (same sources) | lookback.py run_s2, in place |
| V3 | V3_S1_wide_slow: S1 with target 6 ATR and time stop 96 h (same sources) | lookback.py run_s1 opt(target_atr=6, max_hold_h=96) |
| WC-PHI-FULL | WC-1d-200-PHI-FULL (backtests/2026-12-04-winter-cycle, PREREG sha 1d6367e3..., CODE LOCK dd1b06a8...): 200-day FFT window, strong top cycles with a phi frequency pair, long in the direction of the rebuilt wave, exit after one full dominant cycle, 5% stop | byte-identical copies of wc_common/wc_spectral/wc_signals/phi_common/phi_signals/null_tables.json + the locked round-2 engine.run_book |
| PHI-NEST | PHI-NEST-4h (backtests/2026-12-04-phi-designs, PREREG sha 6ac2bd78..., CODE LOCK row 2026-12-05 00:05 MST): phi-nested dominant cycles across 4h/1d/1w with agreeing forecasts, 4h entries, round-2 ATR stop/target, max hold 30 bars, cooldown 6 bars | phi_signals copy + locked round-2 engine.run_book |
| FM-CALM | FM-CALM on BASKET (BTC+ETH+SOL, 1 unit = 1/3 equity), team-limits parameters of four-mood CODE LOCK v3 (PREREG c1f7654e..., CODE-HASHES 27cb20c9...: 24-bar breakout in confirmed CALM, stop 2 ATR, trailing 3 ATR, time stop 168 h, 2% daily stop K_DAILY, 0.5% risk cap from the stop, kill switch K1-K5) | byte-identical copies of fm_engine/fm_params/fm_regime/fm_pipeline/fm_stats/r2_stats_copy/killswitch |

Fewer/longer-trade twin "-SP" of each (rule SP2, values fixed now):
- SP2 (signal-spacing rule, one per strategy): per coin, an entry signal is KEPT only if its fill-due time is at least 2 x H after the fill-due time of
  the previous KEPT signal on that coin, where H is the maximum planned hold of that previous kept signal. It uses signal times only (not fills,
  not trade outcomes), so it is knowable at signal time (no lookahead); thinning a prefix of the signal stream gives the prefix of the thinned stream.
  Values: S1-SP H = 48 h -> spacing 96 h; V3-SP H = 96 h -> 192 h; PHI-NEST-SP H = 30 x 4 h = 120 h -> 240 h; FM-CALM-SP H = HOLD_C 168 h -> 336 h
  (applied to the CALM intent bars through the engine's intent_override input); WC-PHI-FULL-SP H = that signal's own planned hold (one full dominant
  cycle, in days) -> 2 x that hold.
- S2-SP: S2's holding unit is one weekly ranking, so its twin is "signal every N = 2 rank dates": rank only every second Sunday, using the frozen
  biweekly option of lookback.py (anchor 2025-12-07 UTC, two-week steps). This is the same rule as the team's V5_S2_biweekly (disclosed).
Twelve trading books in total (6 originals + 6 twins). Twins are descriptive like everything else.

## 5. Controls (same $1,000 basis)
- C3 = lump-sum buy-and-hold: $1,000, one buy at the OPEN of the first 1h bar at or after the window/block start, one sell at the CLOSE of the last
  1h bar closing at or before the end (lookback-2026/ten-year/bh10.py, sha 11513d90...; ten-year AMENDMENT 1332 "Buy-and-hold benchmarks (C3)").
- M1 = monthly recurring buy on the 1st at 01:00 America/Denver; M2 = 1st and 15th at 01:00 America/Denver. $1,000 per asset per window deployed
  evenly over the scheduled buys, undeployed cash earns 0, a buy whose 1h bar is missing or a placeholder is skipped (cash stays idle), all units sold
  at the end (lookback-2026/dca/engine.py buys_M1/buys_M2/_simulate_with_marks, sha eb29f946...; ten-year DCA AMENDMENT 1331 sha 86773ad8...;
  methods/M-0008-dca-day-and-hour-grid.md sha 076191f2...).
- BEST-WEEKLY and BEST-BIWEEKLY day: taken at run time from the WEEKLY-DOW study (backtests/2026-12-05-weekly-dow, built in parallel; not chosen
  here). The final step reads a hand-off JSON (--weekly-dow-best PATH, inside backtests/2026-12-05-weekly-dow/) with, for each of best_weekly and
  best_biweekly: weekday (Mon..Sun), hour, tz ("America/Denver" or "UTC"), period_days (7 or 14), optional anchor (unix seconds of one scheduled buy,
  for biweekly phase), selected_on ("block_A" or "full"), plus source_results (path) and source_results_sha256, which must match the file on disk.
  The schedule is then simulated here with the same DCA engine and $1,000 basis. If the file is absent or invalid, both are NOT MEASURED (an amendment
  can add them later). If WEEKLY-DOW selected on data that includes Block B, the Block B comparison against them is labelled "control selected
  in-sample".
- Assets for every control: BTC, ETH, SOL, basket (BTC/ETH/SOL 1/3 each, from the SOL start 2021-06-18 America/Denver, labelled), basket_btceth
  (1/2 each from the window start). SOL earlier than its first Coinbase bar is not measured. Control comparisons in the text use BTC and basket; all
  assets are tabled.
- All four cost rows apply to controls (BUS_TT for controls through the same patched cost function as S1/S2/V3, section 7).

## 6. Statistics (per book x cost row x block: A, B, full)
trades (scored: no R1 gap overlap; none of the R1 windows from ops/INCIDENTS.csv falls inside the window at writing), win rate (net > 0), total return
(final daily equity / 1,000 - 1), net/gross/cost USD, max drawdown of daily equity (America/Denver midnights, first point = $1,000), Sharpe (daily equity
returns x sqrt(365)), mean net and gross return per trade on equity at entry and on own notional, t = mean / (sd / sqrt n) of per-trade net return on
equity (and the same for gross), open_at_end, skip counters.
- Shuffle control (where it makes sense = trading books): sign-flip permutation of per-trade net returns on equity, 10,000 draws, one-sided
  p = (1 + #{permuted mean >= observed}) / (1 + 10,000), seed = first 8 bytes of sha256("gs|signflip|<book>|<row>|<block>").
- Versus controls (trading book vs C3, M1, M2, BEST-WEEKLY, BEST-BIWEEKLY on BTC and on basket, each row with the same cost row): delta net USD,
  monthly P&L differences from daily equity (America/Denver calendar months), paired monthly sign-flip p (two-sided, 10,000 draws) and a monthly
  bootstrap 95% CI of the summed difference (10,000 resamples), seeds from sha256 strings as above. Not a gate.
- Buy-and-hold: C3 is the buy-and-hold baseline for every comparison.
- DSR (Bailey & Lopez de Prado, locked round-2 dsr via r2_stats_copy.py) on the Kraken-taker daily returns of each trading book, var_sr across the 12
  books in that block, N = N_CUM. N_CUM = 352 = the highest cumulative trial count on PREREG-LOG at writing (340, winter-2 CODE LOCK row) + 12 (the six
  re-examined strategies plus six new twins). Raise-only: the driver takes max(352, --cum-trials, the largest "N_CUM <n>" found on PREREG-LOG at run
  time) and prints which.
- Edge bar (information only): n >= 100 and t > 3 on Block A, and t > 3 on Block B, Kraken taker row; printed as met / not met per book.
- INSUFFICIENT SAMPLE (n < 100) printed on every book-block cell with fewer than 100 scored trades.
- Never rounded up; every number comes from the run outputs; anything absent is printed "not measured".

## 7. Engines and how they are called (no locked file is edited)
- S1, S2, V3, controls: lookback-2026/lookback.py (sha 355ae3fb7b4768316464be4804f3974a8d436e7ce3c7f728afbffa69d0661657), fetch_data.py (UNIVERSE
  only; sha 7ac89c5f...), dca/engine.py (eb29f946...), ten-year/bh10.py (11513d90...), ops/gap_intervals.py (c66648c7...), all imported IN PLACE
  read-only after a sha256 check, with no bytecode written; LB_DATA points at the round-2 snapshot. BUS_TT is added by wrapping lookback.rt_frac at
  run time (row "bus_tt" = 2 x parsed base taker + meas_RT; every other row is delegated unchanged; the same formula as the four-mood copy fm_s1s2.py).
- WC-PHI-FULL, PHI-NEST: locked round-2 engine.run_book (round-2 files verified by phi_common.py) with a cost subclass adding "bus"; signal lists from
  the copied wc_signals.signals_for / phi_signals.signals_for. SP2 filters the signal list only.
- FM-CALM: copied fm_pipeline.run_fm on unit BASKET with fm_params.BASE; rows KRK_PF, BUS_TT, KRK_MAKER, GROSS; SP2 through intent_override.
- New gross-six code only adapts outputs to one per-trade schema, runs controls, computes statistics, writes reports and charts.

## 8. Outputs
- Per-trade CSV for every book x row x block: results/<book>/trades-<row>-<block>.csv with strategy, variant, block, row, coin, side, entry/exit time
  (unix and UTC ISO), entry/exit price, notional, equity at entry, gross/cost/net USD, gross and net return on own notional and on equity, reason,
  scored, regime label (View 1) and era (View 2). Daily equity CSV per book x row x block. Control per-buy CSVs (entry = buy fill, exit = window-end sale).
- results-train.json, results-holdout.json (Block B and full), results.json + results.md (final), report/charts/: equity curves (full window and
  each block, Kraken taker, log scale, with C3/M1/M2 on BTC and basket and the WEEKLY-DOW controls when measured) and a cost-row comparison chart
  (total return per book under GROSS / BUS_TT / KRK_MAKER / KRK_TAKER, Blocks A and B).
- Market-conditions split (the Owner's standing rule; DESCRIPTIVE, non-gated): REGIME-RULE View 1 (trailing 90-day mood of the coin itself from daily
  closes with placeholder bars dropped; Rising R > +15%, Sideways -15%..+15%, Falling R < -15%, first 91 days Unlabeled; each trade takes its own coin's
  label on its entry day, S2 included because it has per-coin trades) and View 2 (calendar eras by entry date, UTC). Per book: n, mean per trade
  before fees (gross) and after each cost row (Kraken taker as charged, BUS_TT, KRK_MAKER, and REGIME-RULE's "Binance.US-like" gross - 0.10%), win rate
  after Kraken costs, regime total compounded on equity at entry (rough guide, overlaps ignored); cells with n < 30 "too few to judge"; buckets must sum
  to the total. Train and holdout pooled, and per block. Controls' buys are split the same way. Chart:
  findings/market-regimes/charts/2026-12-05-gross-six-regimes.png (plus -eras.png), and a "Market conditions" block in results.md.

## 9. Contamination and labels (printed on every table)
- S1, V3 (the S1 family): CONTAMINATED, picked after 2025-26 was seen (findings/market-regimes/REPORT.md; ten-year AMENDMENT 1332 disclosure).
- S2: CONTAMINATED for the same reason (ten-year AMENDMENT 1332: S1, S2 and V1-V6 were chosen after seeing 2025-12..2026-12).
- WC-PHI-FULL, PHI-NEST, FM-CALM: Block B is VIEWED (each finished study ran its single holdout on Dec 5 2026). Block A is MIXED (2022-2023 viewed by
  earlier studies).
- The six were themselves chosen because they were positive before fees in REPORT.md (pooled train + holdout): SELECTED ON THE WHOLE WINDOW. Any
  apparent gross edge here is expected from that selection and is not new evidence.
- Twins (-SP): new rules, fixed here, but applied to strategies whose outcomes were already seen.
- WEEKLY-DOW best days: chosen by another study; see section 5.

## 10. Holdout discipline
Train step (Block A) first, single run. Holdout step (Block B, then the full-window books) ONCE: the driver writes results-holdout.LOCK before it
starts and refuses if the lock or results-holdout.json exists, or if results-train.json is missing. The final step only reads saved outputs plus
the controls and the WEEKLY-DOW hand-off.

## 11. Synthetic self-test (must pass before the CODE LOCK; no real prices)
code/selftest_gs.py -> selftest/selftest-results.json. Covers: byte-identity of every copied file and sha of every in-place file; BUS parse = 0.0002
and the exact RTs in section 3 on the real fee file and spread CSV (no prices); the wrapped rt_frac delegates every other row unchanged; SP2 thinning
(spacing, per-coin independence, prefix invariance = no lookahead, identity when the spacing is 0); each adapter on synthetic markets (lookback S1/S2/V3
on synthetic parquet, round-2 engine on wc_synthetic markets, FM engine on synthetic BASKET coins): schema columns present, GROSS cost = 0, net = gross -
cost, per-trade costs equal RT x notional legs, trade entries inside the block; statistics on hand-made series (max drawdown, Sharpe, t, sign-flip p
bounds, DSR falls as N rises, monthly paired test); controls (M1/M2 buy counts, C3 one round trip, weekly/biweekly schedules from a hand-off file,
invalid hand-off -> not measured); regime View 1 labels on a crafted series and View 2 era edges, buckets sum to totals, n < 30 marked; the two-key guard
(accept/reject cases); the holdout lock; end-to-end mini run of the driver on synthetic data writing every output file.

## 12. Guard and run discipline (two keys, modeled on 2026-12-05-winter-2)
After the CODE LOCK row ("gross-six CODE LOCK", quoting the CODE-HASHES sha), the driver refuses every real-price run until PREREG-LOG.md holds two
DISTINCT rows AFTER the latest of (the last gross-six CODE LOCK row, the last gross-six AMENDMENT row) whose description contains "gross-six clearance"
and CLEARED (a row with NOT CLEARED or UNCLEARED never counts), and whose description or note contains the PREREG sha prefix (first 12 hex) and the same
review sha prefix (>= 8 hex, passed as --review): one naming Overseer 3 and not Lead Brain, one naming Lead Brain and not Overseer. At every run the driver
re-verifies CODE-HASHES, this PREREG's sha, every in-place file sha and both data manifests. nice -n 19, at most 2 worker processes, no __pycache__.

## 13. Open / ambiguous (stated before any outcome)
- "Maker" is read as the team's Kraken maker row (0.40% per side). If the Owner meant the Binance.US maker fee (0%), that is an amendment.
- The WEEKLY-DOW hand-off format is defined here because that study is still being built; its own prereg decides the best days.
- Appendix A power counts are not produced (the six originals' counts exist in their own studies; the twins are fewer by construction).
- The "four-mood calm leg" in REPORT.md pooled BASKET members; FM-CALM|BASKET is used. The REPORT's interim WC figure came before the winter-cycle final
  report; the locked WC-1d-200-PHI-FULL definition is used.
