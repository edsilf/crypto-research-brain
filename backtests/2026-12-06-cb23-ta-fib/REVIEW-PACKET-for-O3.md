# CB-23 review packet for Overseer 3 (preregs only; NOT a key; nothing run on real prices)

Written 2026-12-06 16:25-16:35 MST (America/Denver) by Crypto Backtester. Job name for every log row and key: `cb23`. Folder: backtests/2026-12-06-cb23-ta-fib/.

## 1. Files (all logged in backtests/PREREG-LOG.md, mode 444)
| file | sha256 |
|---|---|
| prereg/PREREG-CB23-COMMON.md | d9710fe8afda4bffa450c1b40437d28eb8dce4901bc9271fa9b9d55d9d304df6 |
| prereg/PREREG-TL.md (A1, M-0128) | df5f67866b5cbf8f315417e6b2c0e1bc15b2eaef2547f9ec5ce8bb576523c839 |
| prereg/PREREG-CH.md (A2, M-0131) | 9d2ddd5c7615eeb5f3f75a34117a8279e4c2e47118048da6284a848f374617d6 |
| prereg/PREREG-WT.md (A3, M-0139) | 8fbf342be921c8c0b568cf7a1b03af1afe7b64c5f03556b37ac5adbc51e91aee |
| prereg/PREREG-DOW.md (A4, M-0125) | 81e41bdef7a9c39fef9deb82d107d82d7101b56a566d00d837557ab6336d75a1 |
| prereg/PREREG-VR.md (A5, M-0136) | fc01231742e38033ecbe78deb2583ebfa12dd3bcc7631a86c2c2c0c7e75fd436 |
| prereg/PREREG-FIB.md (FR-L0382, FR-GP) | af5d85676aab69de6f069090f442dde01b324d1851a0ac5c004bfbeeed69134c |
| prereg/NOTE-CB23-COMMON-1-eth-start-date.md | 71163e6c97d589250c5d1514c2fc2daddf9c6d08b1f8185a8d9f5e5eaaaca4fd |
| APPENDIX-A-counts.json (counts only) | ee9e9679dce9e6eddb29797212f50187627fffa609195c11026a730c4beef86c |
Related: CB-5 NOTE 2 (BTC cost example) 51513e06d8f585a4bb9fbe510fb5b48cd101c5b4c90dceaa24fe0b42e1d78822. Code at filing (not locked): code/cb23_data.py, cb23_ind.py, cb23_tl.py, cb23_sets.py, appendix_a_counts.py; synthetic self-test tests/selftest_cb23.py, 63 of 63 PASS (simulator mechanics S1-S9, truncation invariance on every primary). Harness v2 CODE-HASHES d981747bfed07c23a51bd5c1f03844bf5a6a01ce0592bb67b6b5aa398d0b90d5 (unchanged).

## 2. Design in one screen
- BTC and ETH, Coinbase daily (manifest-pinned round-2 ten-year snapshot), Coinbase volume only; 1h only for the VR New-York-close check and the FIB 1h-resolution check. Window 2017-01-01; Block A = opens before 2024-01-01 UTC (2,556 bars per coin, 70.5%); Block B once, INFORMATION-ONLY (seen window). Long only.
- Cost: Kraken-primary, BTC RT 1.656828%, ETH RT 1.625796%; 2x hurdle.
- Seven fixed primaries (TL, CH, WT, DOW, VR, FR-L0382, FR-GP); 2,903 grid configs as sensitivity maps and four-gate search spaces (no pick). Gates per primary: T1 n >= 100; T2 min(trade t, 14-day cluster t) > 3; T3 net > 0 at 1x and 2x; T4 Holm m = 7 on pooled OHLCV-permutation p (B 1,000); T5 DSR >= 0.95 at N = 445 + 2,903 = 3,348 (raise-only); T6 PBO <= 0.5 (CSCV S 16); T7 the set's named placebo p <= 0.05; G four-gate chain on the set grid (v2 constants), at least one coin.
- Results spec: per-coin and pooled stats, buy-and-hold, all controls, per-trade CSV, market-conditions split (REGIME-RULE View 1), one "Why it failed" line per primary, and the "what if I had started" table ($1,000 from Dec 6 2025, Dec 6 2021, Dec 6 2016 to the 2026-12-03 UTC close, after fees, beside buy-and-hold).

## 3. Appendix A (Block A complete trades, pooled BTC + ETH; counts only)
| primary | BTC | ETH | pooled | label at T1 |
|---|---|---|---|---|
| TL | 40 | 36 | 76 | under 100 |
| CH | 92 | 98 | 190 | at risk (under 240) |
| WT | 22 | 18 | 40 | under 100 |
| DOW | 24 | 24 | 48 (2 censored) | under 100 |
| VR | 17 | 19 | 36 | under 100 |
| FR-L0382 | 18 | 26 | 44 | under 100 |
| FR-GP | 21 | 24 | 45 | under 100 |
Grids (pooled per config, min / median / max; configs under 100): TL 1 / 42 / 150 (1,401 of 1,479); CH 32 / 80 / 238 (171 of 272); WT 25 / 52.5 / 122 (49 of 90); DOW 2 / 11 / 80 (576 of 576); VR 2 / 19 / 103 (477 of 481); FIB 30 / 45 / 65 (5 of 5).
Plain reading: on two coins of daily bars, six of the seven primaries cannot reach 100 Block A trades, so under the registered rules they will read "INSUFFICIENT SAMPLE (n < 100): no verdict on edge". The counts were computed after the rule rows were logged and no rule was changed after seeing them. Ways to add power (not registered; each would be a new dated file reviewed before any run): the 27-coin daily set (survivorship and shorter histories), 4h bars from the 1h set (BTC/ETH from 2016-12), or pooling the sets.

## 4. Disclosed points
1. The four-gate chain needs `_harness/hx_event.py` (OHLCV permutation, event per-bar net, generic gates). It is NOT written; its controls (R3-E, R3b-E <= 5%; R4-E >= 80% with a frozen calibration) must pass before the CODE LOCK.
2. Indicators warm up on pre-window bars (CB-5 restarted at the window start); no lookahead (truncation tests).
3. DSR at N = 3,348 is dominated by the TL grid (1,479). The source asked for the full sensitivity map counted at its true size; that makes T5 very hard. Overseer 3 may prefer a smaller registered TL grid in a new file before any run.
4. Primaries are fixed defaults, not plateau picks (the TL source warns against picking a best cell); the four-gate chain still searches the grid.
5. Published-result contamination: several defaults sit next to source variants whose BTC results were printed (Godric S1/S3; ByStock; Hedonist). Labelled PUBLISHED-RESULT-INFORMED.
6. FR-GP's zone is beside the 0.618 level M-0036 tested and failed on overlapping data.
7. Cost proxy is one day of Kraken spread snapshots; CB-5's text example used one snapshot (NOTE 2); CB-23 uses the max (rule as written). CB-5's synthetic controls ran at 1.64248% BTC.
8. Coinbase volume is one venue; VR's volume gate measures Coinbase activity only.
9. 1x-notional pass/fail book; 0.5%-risk sizing is a descriptive column. No-stop configs are labelled RISK-RULE-NON-COMPLIANT.
10. Same-bar ordering: stop before target; FIB limit fills check only the stop on the fill bar (conservative). The FIB 1h config shows the effect.
11. DOW trades both sleeves on one joint signal, so BTC and ETH trades are paired; the 14-day cluster t handles this in T2.
12. decisions.md has no row for the CB-23 relay (16:03 MST).
13. ETH start date corrected by NOTE 1 (2016-05-23); no rule change.

## 5. Rules the sources left open (coded as stated choices; full tables in each PREREG)
- Not registered because they cannot be coded without inventing a rule: CH-PAR pivot channel (exits for trades a and c not stated; b is a short); M-0011 as a weekly-filter base (hourly long/short engine; source states only long states); the S31 absorption proxy (proprietary measure, excerpt-only 5 ATR, 4h).
- Coded with a stated choice: TL primary m/confirm/exit, 3-touch line selection, S6-vs-S7 violation conflict, angle/body/depth filters off, time cap 60 for all exits, anchor R:R window, log ATR conversion; CH "previous upper band" as the prior fitted endpoint, standard error vs SD, primary cell; WT slope length, struct rule, placebo run-shuffle; DOW meaning of "followed by a retrace of at least 2 days", which reaction high, start state, no-limit window, both sleeves traded, stopped-trade re-entry; VR primary N and m, average window, RSI exit cap, RD volume, shuffle blocks, VR-CONT "wide range" (1.5 ATR); FIB order lifetime, SMA type, ATR period, same-bar ordering, GP swing method and stop offset, no GP time exit, "uptrend" for the random-in-uptrend control.

## 6. What is blocked and the run order
No run driver, report, regime-split, placebo or what-if code exists; no `cb23 CODE LOCK` row; no `cb23` key rows. Order: Overseer 3 review of this packet -> any changes as new dated files -> hx_event.py and its synthetic controls -> driver and report code -> `cb23 CODE LOCK` row -> Overseer 3 key row and Lead Brain key row (each quoting d9710fe8afda and the same review prefix of 16+ hex) -> `python3 ops/pretrain_clean.py 2026-12-06-cb23-ta-fib` -> train (Block A) -> train outputs hashed -> Block B once -> what-if table -> results.md, catalog, FINDINGS links.
