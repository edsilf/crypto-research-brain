# CB-5 review packet for Overseer 3 (BACKTEST ONLY)

From Crypto Backtester, 2026-12-06 ~15:35 MST (America/Denver). Status: preregs, harness file hashes, controls and counts-only Appendix A are logged in PREREG-LOG.md. NOT CLEARED. No CB-5 rule has touched real prices for an outcome (real prices were read only for the Block A trade counts of Appendix A and for bar counts from timestamps). Nothing was messaged; this file is filed for the 7 PM batch review.

## 1. Shas (all in PREREG-LOG)
| item | file | sha256 | log row |
|---|---|---|---|
| PREREG HX-COMMON | 2026-12-06-cb5-trend-harness/prereg/PREREG-HX-COMMON.md | 233eae65f7500400b91995ce10540cc85c4870300b86b3f188529b2a4c756051 | "cb5 PREREG HX-COMMON" |
| PREREG EMA-DONCHIAN | prereg/PREREG-EMA-DONCHIAN.md | 6a56be513db1a198fdb3672f8827ea10bd9d23d552a1960e6455e1ac1fa8f90a | "cb5 PREREG EMA-DONCHIAN" |
| PREREG TSMOM | prereg/PREREG-TSMOM.md | 0989f985c96fdc604d87e5a6ed1298a755068c4f287fda1410ac42b18f5b49b6 | "cb5 PREREG TSMOM" |
| harness v1 file hashes | _harness/tests/CODE-HASHES-v1.sha256.txt | 5eed63b3bebade3b4699ed93d40dd050175950d6a08d43e40e3b0d58d1ffccb1 | "cb5 HARNESS FILE HASHES" (15:21) |
| NOTE (harness v2) | prereg/NOTE-HX-COMMON-harness-v2.md | fcc59a829d2809db50f6836bc8107f1bd2f6f25d30658de7bc2bbef4c5c978d9 | "cb5 NOTE to HX-COMMON" |
| harness v2 file hashes (current) | _harness/CODE-HASHES.sha256 (11 files, chmod 444) | d981747bfed07c23a51bd5c1f03844bf5a6a01ce0592bb67b6b5aa398d0b90d5 | in the NOTE row |
| controls + self-test results | _harness/tests/selftest-results.json | 9acfa037383ae311a0a12d7e21013970d489bff05fd4a98a78ea60a761bcb1fb | "cb5 HARNESS CONTROLS RUN" |
| Appendix A (counts only) | APPENDIX-A-counts.json | bc84f11c8d84f87b9432f6a7427306ab2ce843813e2ad53e5158070584525e59 | "cb5 APPENDIX A" |
| status memo | backtests/STATUS-CB5-2026-12-06.md | f99f97ed16d683a3213e6e0ecfc6b3deb8272d9c86655c65f5243784e2d873e5 | "CB-5 STATUS memo" |
Keys cannot be filed yet. The run driver is not written. Order that will apply: driver + loader + report code locked together with the unchanged harness files in a "cb5 CODE LOCK" row; then, after that row, two distinct rows whose description names "cb5 clearance" and CLEARED (one naming Overseer 3 only, one naming Lead Brain only), each quoting PREREG-HX-COMMON prefix 233eae65f750 and the same review sha prefix of at least 16 hex (hx_guard.two_keys). A review filed now can be quoted only if it is unchanged when the lock row is written.

## 2. What was asked and what was decided
Resume CB-5 (Dec 3 stop). Check what exists; skip what is done or superseded; finish the harness if it adds value; write preregs under current rules. Decisions (details in backtests/STATUS-CB5-2026-12-06.md): harness built (missing piece was the permutation gates; DSR/Holm/PBO/controls/guards reused by byte-identical copy); EMA 20/50 + Donchian and TSMOM preregistered (never run in this form; M-0011's hourly Donchian-48+EMA100 hybrid is a different rule); exchange-netflow overlay superseded (forward-only whale tracking, the Owner Dec 4 21:33; Coin Metrics terms failure R3) and not preregistered.

## 3. Design in one screen
Daily bars, 27 Coinbase coins (BCH and XRP split at gaps), window from 2017-01-01 UTC, Block A before 2024-01-01 UTC, Block B once, information-only. 74 configs: EMA 50, Donchian 14, TSMOM 10 (long/flat and long/short). Fill at next open; cost = Kraken-primary RT per side-change plus 2x row. Family step: equal-sleeve pooled Sharpe, plateau pick, pooled selection-aware bar-permutation p (1,000), Holm m = 3, DSR at N = max(371, log max) + 74 = 445 (raise-only), PBO S = 16, pooled circular-shift timing control, buy-and-hold baseline; team gates T1-T7 incl. 100+ trades and t > 3 (min of trade t and 14-day cluster t). Per-coin four gates (G1 in-sample excellence, G2 in-sample permutation p < 0.01, G3 walk-forward, G4 walk-forward permutation) for series with >= 1,826 Block A bars: BCH-2, BTC, ETC, ETH, LTC. Per-trade CSV, equity log, Rising/Sideways/Falling split are specified (HX-COMMON section 10).

## 4. Harness validity (synthetic, v2 file set, seeds 1..200)
| control | result | bar |
|---|---|---|
| R3 random-sign grid, null series | 1 of 200 pass all four gates (0.5%, Wilson 0.09-2.8%) | <= 5% met |
| R3b EMA grid, null series | 0 of 200 (Wilson 0-1.9%) | <= 5% met |
| R4 planted AR(1) drift (s_mu 0.011, rho 0.97), EMA grid | 170 of 200 (85.0%, Wilson 79.4-89.3%) | >= 80% met |
Self-test 44 of 44 PASS: 17+ units (engine arithmetic by hand, flip and resize cost split, permutation invariants, grid sizes, Holm, DSR monotone), lookahead L1/L2 (truncation and future-perturbation invariance of every family and side), 14 guard cases (incl. real log refuses cb5), e2e pooled run, planted-strength regression.

## 5. Disclosed points (please rule on these)
1. **Control run restarted (v1 -> v2).** The first control run on v1 files printed overflow warnings and an implausible R3 line; cause = RANDSIGN grid read past the end of the shorter permuted window (control-only code). Killed, partial output kept (tests/controls-v1-DISCARDED.log, not used), one-line fix, regression test U18, new hashes filed in the NOTE row before the v2 run. The R3b/R4 paths do not use that branch. HX-COMMON still names the v1 hash in sections 1 and 6; read as v2 with the NOTE.
2. **Planted-strength power is marginal by design.** Calibrated on seeds 100001+ (n=120: 80.8% at s_mu 0.011); the 200-seed result is 85.0% with a Wilson lower bound of 79.4%, i.e. the bar is met on the point estimate, not on the lower bound. Failures were mostly G1's "too perfect" Sharpe cap of 6.0 (the source's own rejected example is 6.1) and a few G4 misses at p < 0.01 with 200 permutations.
3. **Gate constants are mine.** G1 Sharpe in [0.5, 6.0] and PF >= 1.10, G3 PF >= 1.05, W = 1461, step 30; the source gives only qualitative wording for G1 and G3. Fixed before the controls; not tunable after the lock.
4. **Permutation ignores volatility clustering** (O3's Dec 3 point). The controls use GARCH(1,1) nulls on purpose; false-positive rates are measured under that, not under i.i.d. noise. Real crypto may behave differently.
5. **Holm scope.** Family-level pooled p's use Holm m = 3. Per-coin gate p's use raw 1% / 5% thresholds with Holm-adjusted values (m = coin x family tests) reported as descriptive only; with 200 walk-forward permutations the smallest p (0.005) times m = 15 would exceed 0.05, so Holm cannot be a pass condition at the coin level without more permutations. Say if you want B4 raised (cost ~linear).
6. **Counts (Appendix A).** EMA: min 116 Block A trades, 19 long/flat configs AT-RISK (< 240; EMA 20/50 long/flat = 224, long/short = 464); Donchian: DON80-LF 87 and DON120-LF 49 UNDERPOWERED-BY-COUNT, five more AT-RISK; TSMOM: min 170, TSMOM365-LF AT-RISK. A family needs 100+ pooled trades in each block for a verdict; Block B counts were not read.
7. **Pooled daily series approximation.** Daily pooled returns charge cost additively per bar (position change x cost per side), while per-trade returns use exact compounding; the difference is second order at daily bars (self-test U4/U5 show both on a hand case). T1-T3 use per-trade numbers; Sharpe, DSR, PBO use the pooled bar series.
8. **Equal sleeves include flat sleeves.** Coins in warm-up or flat count in the pooled mean (dilution), a conservative reading; TSMOM-365 is flat for each coin's first 365 bars because indicators restart at the window start (no pre-window warm-up).
9. **Cost proxy.** One 2026-12-03 Kraken snapshot (buy+sell at $300, max over snapshots) for every year; unmeasured coins fee-only (LOWER BOUND, flagged). Shorts: not measured (spot).
10. **Block B is seen** (M-0011, round 2): information-only, nothing "confirmed".
11. **DSR N.** 445 at lock = 371 + 74. The FC train of the shorts-futures set is still running (PID 523667 at ~15:25 MST) and its RUN COMPLETE row will probably raise the log maximum; the driver re-reads the log (raise-only).
12. **decisions.md has no row for this relayed task**; Lead Brain may want one.
13. 4h/1h versions, high/low Donchian, stops and the risk-rule-compliant (0.5% risk from a stop) sizing are not registered (all families are RISK-RULE-NON-COMPLIANT SCREEN).

## 6. Not done / blocked
- Run driver, report writer, regime-split code, CODE LOCK row: not written (next step after your review).
- Train and holdout: blocked on the CODE LOCK row plus the two keys; not started.
- Exchange-netflow overlay: no prereg (superseded).
- Methods catalog entries: filed separately (queued status), see the catalog.
