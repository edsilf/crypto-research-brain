# GROSS-SIX vs CONTROLS: review packet for Overseer 3 (CODE LOCK done, NOT CLEARED, BACKTEST ONLY)

Written 2026-12-05 about 13:40 MST by Crypto Backtester. **No outcome on real prices exists for this study.** The driver refuses every real-price step
until two clearance rows sit on PREREG-LOG.md after the gross-six CODE LOCK row (section 6).

## 1. Shas
| item | sha256 |
|---|---|
| PREREG.md (chmod 444; PREREG-LOG row 2026-12-05 13:22 MST) | 08e2ba0e8d8004de454446cf99c7649bdb5e09b52c434411a83fa905881003a8 |
| prereg/CODE-HASHES.sha256 (29 files chmod 444; CODE LOCK row 13:36 MST) | f36112d603ca9b3e9a65c58c558cfdbee7b3814183ed225c76514abc491e848f |
| selftest/selftest-results.json (51/51 PASS, synthetic only) | 9431e773e1e6ae9db6b80fd9d88161195cefbcd89ee8bc7e01142629eaaec88d |
| prereg/COPIED-FILE-SHAS.txt (15 byte-identical copies, re-checked by self-test A1) | 891b4a3a9aca55610ad27e69d3cf947c64ad7342621977beae93b96cd413dd44 |
| new code: gs_common 8e1978ee, gs_lb 0bff6b1e, gs_r2 12fd4ac5, gs_fm 8e0211e1, gs_controls 65fc4824, gs_stats c684fe72, gs_regime abba05ab, gs_guardlib e100c9e0, run_gs 12c973ec, final_gs 083d9896, selftest_gs c0976e0e | full shas in CODE-HASHES |
| references/SOURCES.md at writing (lines 329 header, 330 WEEKLY-DOW, 331 GROSS-SIX) | 2e1187b23308649d924a2fedbb7f251e7b62950797f83a5620f535c7de6725aa |
| findings/market-regimes/REPORT.md (names the six) | bc2b1c361fcb10619a676437fb93245ba3ed46b8731f079d7dd17e535a2b6f55 |
| findings/market-regimes/REGIME-RULE.md | eb9264e764b4a49bb4c2fd2a43208a7598625fb62dc74ebb1bd137b6a61d7225 |
| backtests/_shared/fees/BINANCEUS-FEES.md | f4f003b198eb0ccf10d672ba768fac4ddc99c47a225096c51408b7aaa60ff551 |
| price snapshot round2-2026-12/data-snapshot-10y MANIFEST-10y.tsv (re-hashed per file at run time) | 4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb |
| four-mood data-snapshot MANIFEST.tsv (FM-CALM only, content-identical) | 914c5ad089f5fcd3782a4ca81af41faf59de6aca280d34a060f80527081c25ff |

## 2. What is compared and where each definition came from
| book | definition source | engine (read-only) |
|---|---|---|
| S1 | lookback-2026/ten-year/run10.py STRATS (sha 72e5e4c3...), ten-year AMENDMENT 1332 (3ea453ed...) | lookback.py run_s1 in place (sha 355ae3fb...) |
| S2 | same sources (S2_J1K1_stop2ATR) | lookback.py run_s2 in place |
| V3 | same sources (V3_S1_wide_slow: target 6 ATR, time stop 96 h) | lookback.py run_s1 opt |
| WC-PHI-FULL | 2026-12-04-winter-cycle WC-1d-200-PHI-FULL (PREREG 1d6367e3..., CODE LOCK dd1b06a8...) | byte-identical wc_*/phi_* copies + locked round-2 engine.run_book |
| PHI-NEST | 2026-12-04-phi-designs PHI-NEST-4h (PREREG 6ac2bd78...) | phi_signals copy + round-2 engine.run_book |
| FM-CALM | 2026-12-04-four-mood FM-CALM on BASKET, team-limits BASE params (PREREG c1f7654e..., CODE-HASHES 27cb20c9...) | byte-identical fm_* copies |
| C3 | ten-year/bh10.py (11513d90...), AMENDMENT 1332 | in place |
| M1 / M2 | dca/engine.py buys_M1 / buys_M2 / _simulate_with_marks (eb29f946...), DCA AMENDMENT 1331 (86773ad8...), M-0008 (076191f2...) | in place |
| BEST-WEEKLY / BEST-BIWEEKLY | WEEKLY-DOW (2026-12-05-weekly-dow) Block A picks, read at run time from a hand-off JSON (PREREG sec 5) | same DCA engine |
Each strategy also has an "-SP" fewer/longer-trade twin (PREREG sec 4, fixed before any outcome): per coin keep a signal only if it is at least 2 x the
previous kept signal's planned hold after it. Spacing S1 96 h, V3 192 h, PHI-NEST 240 h (hold 30 x 4h = 120 h, confirmed on synthetic data, check D6b),
FM-CALM 336 h (2 x HOLD_C 168 h, via the engine's intent_override), WC-PHI-FULL 2 x each signal's own one-cycle hold; S2-SP ranks every 2nd Sunday
(the frozen biweekly option, = V5_S2_biweekly). Twelve books, four cost rows, Blocks A / B / full.

## 3. Cost rows (exact round trips)
- KRK_TAKER (primary) = max(1.60% + meas_RT, 0.70%). KRK_MAKER = 0.80% + meas_RT. GROSS = 0. meas_RT from kraken_touch_spread_2026-12-03.csv (fa3f74b7...).
- BUS_TT = 2 x 0.02% (BUS_BASE_TAKER_PCT read from BINANCEUS-FEES.md by the locked winter-cycle parser) + meas_RT:
  **BTC 0.096828%, ETH 0.065796%, SOL 0.069840%**; the 8 coins without a spread measurement (APT, ATOM, ETC, FIL, HBAR, NEAR, POL, SHIB) 0.04% fee only,
  labelled LOWER BOUND. Lead Brain's "about 0.07%" fits ETH/SOL; BTC is 0.0968%. Missing/ambiguous fee file -> BUS_TT not measured (self-test B3).
- REGIME-RULE's fixed "Binance.US-like" (gross - 0.10%) is printed in the market-conditions block only.

## 4. Labels and discipline
- S1, V3 and S2 are tagged CONTAMINATED (picked after 2025-26 was seen; REPORT.md and AMENDMENT 1332). The other three: Block B VIEWED (their holdouts ran
  today), Block A MIXED. All six: SELECTED ON THE WHOLE WINDOW; SURVIVORSHIP (2026 coin list). DESCRIPTIVE COMPARISON: no gate, no Holm, no verdict changes.
- 70/30: Block A = [2017-01-01 00:00 MST, 2024-01-01 17:00 UTC) (70.54% of the window), Block B to 2026-12-04 00:00 MST. Holdout step runs once
  (results-holdout.LOCK written before any Block B book; self-test I1).
- Reported per book x row x block: trades, win rate, total return, max DD, Sharpe, per-trade t (net return on equity), sign-flip p (10,000 draws),
  mean gross and net per trade; controls tabled per asset; strategy-minus-control paired monthly sign-flip and bootstrap CI; edge bar
  (100+ trades, t > 3 on A, t > 3 on B) as information only; INSUFFICIENT SAMPLE (n < 100) wording; DSR at the run-time N.
- Market conditions per REGIME-RULE View 1 (R = close(D-1)/close(D-91) - 1, +-15%) and View 2 eras, before fees and after each cost row, chart to
  findings/market-regimes/charts/2026-12-05-gross-six-regimes.png and -eras.png, per-trade file results/per-trade-KRK_TAKER-labeled.csv
  (time, coin, gross, net, regime, era), per-book CSVs results/<book>/trades-<row>-<block>.csv.

## 5. Self-test (synthetic only): 51/51 PASS, 24.5 s, 2026-12-05 13:35 MST
Integrity (copies byte-identical, in-place shas, PREREG sha/444/logged); cost rows (BUS parse 0.0002, exact RTs, rt wrapper delegates every other
row unchanged, round-2 and FM rows equal the formulas, FM BUS_TT only if the fee file says 0.02%); SP2 (hand example, spacing 0 = identity, prefix
invariance, per-coin spacing); adapters on synthetic data for all 12 books x 4 rows (schema, GROSS cost 0, net = gross - cost, cost = RT/2 x both legs,
entries inside the block), S1 and FM no-lookahead truncation checks; statistics on hand-made series; controls (per-buy rows sum to the DCA and bh10
totals, M1 = 10 buys in 10 months, schedules, hand-off validation incl. bad sha / weekday / anchor / period -> not measured); regime labels on a
crafted series (placeholder dropped), era edges, bucket sums, n < 30 flag; two-key guard (12 cases); the driver refuses with no price read; holdout
lock; end-to-end run of all 144 book runs + final step (controls, comparisons, regimes, charts, results.md) in a temp folder, with and without the
WEEKLY-DOW hand-off. pandas.read_parquet was wrapped during the run: zero reads under the real snapshot or data folders (check Z1).

## 6. Guard (two keys, modeled on winter-2)
Driver: `nice -n 19 python3 code/run_gs.py {train|holdout|final} --review <hex8+> [--cum-trials N] [--weekly-dow-best PATH]`. It re-verifies
CODE-HASHES, the PREREG sha, every in-place file and both snapshot manifests, and refuses unless, after the last 'gross-six CODE LOCK' row (and any
later gross-six AMENDMENT row), there are two DISTINCT rows whose description contains 'gross-six clearance' and CLEARED and that quote PREREG prefix
**08e2ba0e8d80** and the same review prefix (>= 8 hex): one naming Overseer 3 only, one naming Lead Brain only. NOT CLEARED / UNCLEARED never counts.

## 7. Points for the reviewer (disclosed, not measured or ambiguous)
1. **N_CUM.** My lock row (13:36 MST) wrote "N_CUM 371" (359 + 12). That double-counts: weekly-dow's 359 already includes the 12 gross-six books
   (340 + 12 + 7). A correction NOTE row was appended right after it. The true cumulative count is 359. The driver takes the largest figure on the
   log (raise-only), so gross-six DSR will be computed at N = 371, which is 12 more conservative. Other studies scanning the log should read 359.
2. **WEEKLY-DOW hand-off format.** WEEKLY-DOW writes its Block A picks to results/picks-train.json (its PREREG sec 7). This study reads a small hand-off
   JSON (PREREG sec 5: weekday, hour, tz, period_days, optional anchor, selected_on, source_results + sha). Someone has to write that file from
   picks-train.json (hour 1, tz America/Denver, selected_on block_A, source_results = picks-train.json and its sha) before the final step.
   Biweekly phase: without an anchor this study uses the first matching weekday at or after each window start, which should match WEEKLY-DOW's
   "first weekday occurrence" rule per block. Please confirm, or require the anchor field. If no file is given, both best-day controls are NOT MEASURED.
3. "Maker" is read as the Kraken maker row (0.40% per side). A Binance.US maker row (0%) is not included; adding it needs an amendment.
4. Block B was already viewed for all six (finished studies), and S1/S2/V3 are contaminated. Nothing here is untouched evidence.
5. No Appendix A power counts (the six originals have theirs; twins are fewer by construction). PHI-NEST had few trades in its own study; expect
   INSUFFICIENT SAMPLE rows.
6. Basket controls start at the SOL start (2021-06-18 America/Denver) and are labelled late start; SOL before its first Coinbase bar is not measured.
7. The PREREG header says "Written 13:20-13:45"; it was finished and locked at 13:22 MST (log row). The header's range is wrong but does not change any rule.
8. Two small edits were made after the PREREG lock and before the CODE LOCK, both covered by the self-test and inside the locked code: final_gs uses
   run_gs.BLOCKS_OVERRIDE (only the self-test sets it) and gs_regime has a SNAP override (self-test only; None means the round-2 snapshot).
9. The six were chosen as "positive before fees" in REPORT.md on the whole window. The comparison only describes them; it cannot confirm that selection.

Suggested clearance row format (one per key, after the CODE LOCK row):
`| <time> MST | gross-six clearance: OVERSEER 3 REVIEW (status CLEARED, BACKTEST RUN ONLY; PREREG prefix 08e2ba0e8d80; review sha prefix <8+ hex>) | <review path> | <review sha> | ... |`
