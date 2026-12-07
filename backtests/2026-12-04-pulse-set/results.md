# Pulse set results (PULSE-VOLSPIKE, PULSE-QUIETLOUD, PULSE-DIVERGE, PULSE-TAKER; 4h and 1d)

**BACKTEST ONLY. No paper, no live, no orders, no funds. SCREEN / information-only: nothing here is confirmed.**

## Labels (C1) that apply to every line below

- (a) Path contamination: the builder viewed round-2 P-4h/P-1d Block A and Block B outcomes before writing these rules (PREREG D3).
- (b) SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results). Block A mixed: 2022-23 seen, pre-2022 not verified.
- (c) INTERIM to 2027-01-01 (END_EXCL 2026-12-04 07:00 UTC). Split 2024-01-01 17:00 UTC; the split moved from 2024-01-01 00:00 UTC to 17:00 UTC at 14:16 MST on 2026-12-04 after ten-year lookback outcomes existed (D4).
- (d) BACKTEST ONLY, no path to paper or live without the Owner's own approval.
- (e) Holdout universe adds 5 coins absent from train.
- (f) TK lines: TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close, BTC/ETH/SOL only; 84 pilot feature rows were viewed before the prereg (D8). In this run TK is NOT MEASURED (below).
- (g) DV lines: candle-volume proxy (total candle volume of the new-low bar).

## Provenance

- PREREG.md sha 06e49df5ac8c306906ca465b03b25fe78e4b2f50943883f12a4883b799d7a3b0; CODE-HASHES (CODE LOCK v2) sha 6af7c1f704de97ca8a962ca9ca3645fbbe8814119bb38468071c7624ff2ec04d; clearance rows: Overseer 3 11:41 MST (CLEARED-WITH-CONDITIONS, review sha 1f9c413a12c7f754), Lead Brain 11:44 MST (superseding the 11:42 row, which quoted an 8-hex PREREG prefix and was refused by the guard).
- Driver: run_pulse.py train, then holdout once, through the guard; guard passed with no bypass. Python: backtests/.venv (numpy 2.5.5, pandas 3.0.6, pyarrow 26.0.1, scipy 1.18.1).
- Data: round-2 ten-year Coinbase snapshot (round2-2026-12/data-snapshot-10y, MANIFEST-10y.tsv verified at run time).
- Tests: ten-year window; train = first 70% by split; holdout run once. Costs: Kraken taker 2 x 0.80% + measured spread, floor 0.70% RT; 2x gate = 2 x PASS/FAIL. Edge bar: 100+ trades, cluster t > 3 (train and holdout), Holm m=8, three controls p <= 0.05, DSR >= 0.95, set PBO < 0.5.

## C4: taker data (TK-4h, TK-1d)

TK is **NOT MEASURED** in this run (p = 1, Holm slot kept, m stays 8). No complete data/taker/MANIFEST.tsv was hashed in PREREG-LOG before the train launch (the Coinbase taker fetch was still running), and none was written for this run. A later TK-only run needs a new amendment and new clearance rows. 24 of 27 coins have no taker data by design (D6).

## C3: DSR count

The coded DSR gate G6 uses n_trials 219 (locked code). The binding count is the team cumulative n_trials on the launch date: **330** (four-mood RUN COMPLETE row, PREREG-LOG 11:51 MST, cumulative 330; the earlier floor was 314 from shorts-futures, phi-designs, winter-cycle and four-mood notes). DSR is also shown at 314 for reference. The report layer recomputes DSR at 330 with the locked stats.dsr and the same var_sharpe across the 8 variants. A pass at 219 that fails at 330 is a G6 FAIL. If another set reports first, the binding count can only be raised, not lowered.

## C5: costs

Kraken PASS/FAIL round-trip cost per coin (from the cost CSV via the locked code): BTC 1.6568%, ETH 1.6258%, SOL 1.6298%. O3 recomputed BTC 1.657%, ETH 1.626%, SOL 1.630%. Binance.US rows: BTC bus_tt 0.096828%, ETH bus_tt 0.065796%, SOL bus_tt 0.06984%. Coins without a Kraken measurement use a labelled lower bound on the Kraken row. The 1.64% in the self-test notes is the synthetic figure, not a Kraken measurement.

`results-slices.json` is built by the locked driver with CostModel (not PulseCost), so its slice books use the Kraken pf row only and omit bus_tt; the bus_tt / bus_tt_2x rows exist only in the train and holdout cost-row tables above. Slices and baselines are descriptive, not verdict rows.

## C7: R:R and skips

Every entry has stop 2 ATR and target 3 ATR, so R:R is exactly 1.5, at the 1.5 minimum with no margin. Skip counts (cap, min notional, R:R, other) per variant and block are in the 'Secondaries, bootstrap, skips' tables, so any trade lost to the floor is visible.

## C2: insufficient-sample rule

Any variant with fewer than 100 scored trades in a block is labelled INSUFFICIENT SAMPLE (n=...), not evidence for or against, with its Appendix A count flag. It is never worded FAIL or no edge. Holm m stays 8. No parameter, window or coin change follows.

Appendix A count flags (train / holdout raw signals): VS-4h: 641/641 ok; VS-1d: 77/88 UNDERPOWERED-BY-COUNT; QL-4h: 103/98 UNDERPOWERED-BY-COUNT; QL-1d: 11/9 UNDERPOWERED-BY-COUNT; DV-4h: 629/1084 ok; DV-1d: 250/335 AT-RISK; TK-4h: None/None NOT MEASURED (taker data absent); TK-1d: None/None NOT MEASURED (taker data absent).

## TRAIN block (tuning window; SCREEN)

### Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)

| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VS-4h | 545 | 0.411009 | -50.17% | -52.31% | -1.44199 | -4.4431 (205) | -0.00124992 | 0.0839161 | 0.032967 | 0.038961 | 0.503497 | 2.99497e-13 | 3.56846e-24 | 2.81039e-25 | 1.98334e-25 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |
| VS-1d | 67 | 0.61194 | 13.33% | -2.753% | 0.860568 | 2.66839 (40) | 0.00188996 | 0.000999001 | 0.000999001 | 0.000999001 | 0.00799201 | 0.246792 | 0.000292326 | 0.000118838 | 0.000104783 | INSUFFICIENT SAMPLE (n=67), not evidence for or against; count flag UNDERPOWERED-BY-COUNT. Other columns shown, not interpreted (C2) |
| QL-4h | 102 | 0.480392 | -8.95% | -11.64% | -0.441686 | -1.26373 (79) | -0.000891571 | 0.0599401 | 0.0989011 | 0.0879121 | 0.41958 | 5.31502e-06 | 1.52821e-13 | 2.35091e-14 | 1.81639e-14 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |
| QL-1d | 11 | 0.363636 | -1.212% | -3.187% | -0.283247 | -0.608133 (11) | -0.00109013 | 0.601399 | 0.718282 | 0.696304 | 1 | 0.000174617 | 3.07697e-10 | 7.24376e-11 | 5.93363e-11 | INSUFFICIENT SAMPLE (n=11), not evidence for or against; count flag UNDERPOWERED-BY-COUNT. Other columns shown, not interpreted (C2) |
| DV-4h | 484 | 0.396694 | -53.89% | -59.15% | -1.41085 | -4.21387 (165) | -0.00156654 | 0.251748 | 0.345654 | 0.364635 | 1 | 6.69289e-13 | 1.19651e-23 | 9.78224e-25 | 6.93873e-25 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |
| DV-1d | 150 | 0.36 | -15.56% | -21.06% | -0.630427 | -1.81637 (59) | -0.00109413 | 0.984016 | 0.997003 | 0.989011 | 1 | 1.07042e-06 | 2.92279e-14 | 4.60996e-15 | 3.57516e-15 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |
| TK-4h | not measured | not measured | not measured | not measured | not measured | not measured | not measured | p=1 (slot kept) | p=1 | p=1 | 1 | not measured | not measured | not measured | not measured | NOT MEASURED (taker data absent: no complete MANIFEST.tsv logged before train; C4) |
| TK-1d | not measured | not measured | not measured | not measured | not measured | not measured | not measured | p=1 (slot kept) | p=1 | p=1 | 1 | not measured | not measured | not measured | not measured | NOT MEASURED (taker data absent: no complete MANIFEST.tsv logged before train; C4) |

Family: Holm m=8; set PBO (CSCV S=16) = 0.0392385; var of Sharpe across 8 = 0.00159778; DSR n_trials coded [8, 219]; report-layer DSR at 314 and 330 uses the same var_sharpe and the locked stats.dsr. Not-measured series: ['TK-4h', 'TK-1d'].

### Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)

| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |
|---|---|---|---|---|---|---|---|---|
| VS-4h | 0.000248588 (t 0.862138, n 546) | -0.00124992 (t -4.4431, n 545) | -0.00273577 (t -9.22933, n 545) | -0.000575379 (t -2.01816, n 546) | 0.000160916 (t 0.555656, n 545) | 9.57909e-05 (t 0.331025, n 545) | -0.000424435 (t -1.47985, n 545) | -0.00108814 (t -3.83788, n 545) |
| VS-1d | 0.00245774 (t 3.38676, n 67) | 0.00188996 (t 2.66839, n 67) | 0.00132217 (t 1.90655, n 67) | 0.00216903 (t 3.02631, n 67) | 0.00243415 (t 3.3559, n 67) | 0.00241056 (t 3.32499, n 67) | 0.00221355 (t 3.08418, n 67) | 0.00196936 (t 2.77293, n 67) |
| QL-4h | 0.00089661 (t 1.25997, n 102) | -0.000891571 (t -1.26373, n 102) | -0.002637 (t -3.74824, n 102) | -1.6221e-05 (t -0.0229372, n 102) | 0.000815361 (t 1.1463, n 102) | 0.000734112 (t 1.03246, n 102) | 0.000130679 (t 0.184718, n 102) | -0.000635252 (t -0.900612, n 102) |
| QL-1d | -0.000454545 (t -0.250713, n 11) | -0.00109013 (t -0.608133, n 11) | -0.00172571 (t -0.972987, n 11) | -0.000779794 (t -0.432479, n 11) | -0.000484976 (t -0.267446, n 11) | -0.000515407 (t -0.28417, n 11) | -0.000726088 (t -0.402601, n 11) | -0.000997631 (t -0.556018, n 11) |
| DV-4h | 8.53476e-05 (t 0.228769, n 484) | -0.00156654 (t -4.21387, n 484) | -0.00326012 (t -8.40989, n 482) | -0.000792801 (t -2.1303, n 483) | -1.1856e-05 (t -0.0316511, n 483) | -9.37083e-05 (t -0.250419, n 483) | -0.000650941 (t -1.73844, n 483) | -0.0013166 (t -3.56497, n 483) |
| DV-1d | -0.000527836 (t -0.872377, n 150) | -0.00109413 (t -1.81637, n 150) | -0.00166043 (t -2.76417, n 150) | -0.000818847 (t -1.35708, n 150) | -0.000557325 (t -0.921854, n 150) | -0.000586814 (t -0.971403, n 150) | -0.000768712 (t -1.27284, n 150) | -0.00100959 (t -1.67428, n 150) |
| TK-4h | not measured | | | | | | | |
| TK-1d | not measured | | | | | | | |

### Secondaries, bootstrap, skips (C7)

| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |
|---|---|---|---|---|---|---|
| VS-4h | 76, -0.00231638, -3.59338 | 343, -0.00127561, -3.5585 | [-0.0017940507827215251, -0.0006908549083919359] | 641 | {"coin_open": 25, "cooldown": 52, "cap_skipped": 13, "daily_stop_block": 5} | 1 |
| VS-1d | 9, 0.00186147, 0.83689 | 42, 0.0016468, 1.96204 | [0.0005337407494791262, 0.003364176915788533] | 77 | {"cooldown": 7, "cap_skipped": 2, "coin_open": 1} | 0 |
| QL-4h | 18, -0.00393923, -2.86065 | 66, -0.00161997, -1.9542 | [-0.0022208247087216844, 0.0005175430017129218] | 103 | {"cooldown": 1} | 0 |
| QL-1d | 0, not measured, not measured | 7, -0.00208844, -0.991532 | [-0.004470215215782934, 0.0023219100297088326] | 11 | {} | 0 |
| DV-4h | 63, -0.00204945, -2.66061 | 347, -0.00184489, -4.5012 | [-0.0022866576481268006, -0.0008142259798789132] | 629 | {"coin_open": 44, "cooldown": 28, "cap_skipped": 66, "daily_stop_block": 5} | 2 |
| DV-1d | 30, -0.000943319, -0.796263 | 125, -0.00107809, -1.62248 | [-0.002250227615040572, 0.00013886075426755755] | 250 | {"coin_open": 45, "cap_skipped": 49, "cooldown": 6} | 0 |
| TK-4h | not measured | not measured | not measured | not measured | not measured | not measured |
| TK-1d | not measured | not measured | not measured | not measured | not measured | not measured |

### Verdict lines (as built by the locked code)

- VS-4h [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 545, mean net/trade -0.001249917148664388, cluster t -4.443104916996354 (205 clusters), Holm8 0.5034965034965035, DSR219 3.568460792991481e-24; BTC/ETH/SOL: n 76, mean -0.002316375146113278, t -3.5933796809911005 (59 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- VS-1d [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G1_n>=100, G2_cluster_t>3, G6_dsr219>=0.95. n 67, mean net/trade 0.0018899551212545333, cluster t 2.6683873681546717 (40 clusters), Holm8 0.007992007992007992, DSR219 0.00029232583230890465; BTC/ETH/SOL: n 9, mean 0.0018614677063270634, t 0.8368900243264245 (8 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- QL-4h [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 102, mean net/trade -0.0008915708962378302, cluster t -1.2637310270719844 (79 clusters), Holm8 0.4195804195804196, DSR219 1.5282095008066017e-13; BTC/ETH/SOL: n 18, mean -0.003939232961654386, t -2.8606543415421 (17 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- QL-1d [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G1_n>=100, G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 11, mean net/trade -0.0010901282170787117, cluster t -0.6081326519106812 (11 clusters), Holm8 1.0, DSR219 3.0769701188423544e-10; BTC/ETH/SOL: n 0, mean None, t None (0 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- DV-4h [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 484, mean net/trade -0.0015665404400639776, cluster t -4.213865972011293 (165 clusters), Holm8 1.0, DSR219 1.1965084883910736e-23; BTC/ETH/SOL: n 63, mean -0.002049452612548106, t -2.660614913331382 (53 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; DV sell volume = total candle volume of the new-low bar (LABELLED CANDLE PROXY)
- DV-1d [SCREEN (best possible: candidate, viewed window, forward confirmation required)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 150, mean net/trade -0.0010941338561807458, cluster t -1.8163693846442135 (59 clusters), Holm8 1.0, DSR219 2.922788666973899e-14; BTC/ETH/SOL: n 30, mean -0.0009433191508548664, t -0.7962625934662237 (23 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; DV sell volume = total candle volume of the new-low bar (LABELLED CANDLE PROXY)
- TK-4h [SCREEN (best possible: candidate, viewed window, forward confirmation required)] NOT MEASURED. n 0, mean net/trade None, cluster t None (None clusters), Holm8 1.0, DSR219 None; BTC/ETH/SOL: n None, mean None, t None (None clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close (real taker side, sampled, not full-bar); BTC/ETH/SOL only
- TK-1d [SCREEN (best possible: candidate, viewed window, forward confirmation required)] NOT MEASURED. n 0, mean net/trade None, cluster t None (None clusters), Holm8 1.0, DSR219 None; BTC/ETH/SOL: n None, mean None, t None (None clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close (real taker side, sampled, not full-bar); BTC/ETH/SOL only

## HOLDOUT block (ONE-SHOT holdout; INFORMATION-ONLY / SCREEN; Block B fully seen)

Holdout universe adds 5 coins absent from train (BONK, PEPE, POL, TRUMP, WIF: 143 raw VS-4h holdout signals), so train and holdout are not the same coin set (C1e).

### Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)

| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VS-4h | 517 | 0.410058 | -48.88% | -50.38% | -2.04985 | -3.75873 (145) | -0.00125982 | 0.003996 | 0.000999001 | 0.000999001 | 0.027972 | 4.18136e-13 | 1.5971e-26 | 6.51471e-28 | 4.1975e-28 | gates not met: G3_net>0_pf_and_2x, G6_dsr330>=0.95 (binding) |
| VS-1d | 74 | 0.459459 | 1.47% | -5.783% | 0.148795 | 0.289292 (34) | 0.000223884 | 0.002997 | 0.004995 | 0.004995 | 0.023976 | 0.000146387 | 3.71426e-13 | 3.82511e-14 | 2.79256e-14 | INSUFFICIENT SAMPLE (n=74), not evidence for or against; count flag UNDERPOWERED-BY-COUNT. Other columns shown, not interpreted (C2) |
| QL-4h | 90 | 0.311111 | -23.49% | -23.9% | -2.20244 | -4.48004 (60) | -0.00293938 | 0.88012 | 0.9001 | 0.91009 | 1 | 1.55565e-23 | 3.50354e-48 | 9.99527e-51 | 4.46932e-51 | INSUFFICIENT SAMPLE (n=90), not evidence for or against; count flag UNDERPOWERED-BY-COUNT. Other columns shown, not interpreted (C2) |
| QL-1d | 9 | 0.666667 | 2.316% | -1.288% | 0.594955 | 1.26618 (8) | 0.00257913 | 0.01998 | 0.01998 | 0.018981 | 0.11988 | 0.000697894 | 3.88975e-13 | 3.04961e-14 | 2.14195e-14 | INSUFFICIENT SAMPLE (n=9), not evidence for or against; count flag UNDERPOWERED-BY-COUNT. Other columns shown, not interpreted (C2) |
| DV-4h | 660 | 0.301515 | -81.25% | -81.35% | -3.90922 | -7.80338 (123) | -0.00249098 | 0.959041 | 0.993007 | 0.992008 | 1 | 4.7187e-34 | 3.74869e-59 | 1.21495e-61 | 5.54178e-62 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |
| DV-1d | 145 | 0.337931 | -17.5% | -19.14% | -1.04024 | -1.97765 (52) | -0.0012222 | 0.436563 | 0.471528 | 0.511489 | 1 | 3.24774e-09 | 1.78387e-21 | 8.57952e-23 | 5.64801e-23 | gates not met: G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr330>=0.95 (binding) |
| TK-4h | not measured | not measured | not measured | not measured | not measured | not measured | not measured | p=1 (slot kept) | p=1 | p=1 | 1 | not measured | not measured | not measured | not measured | NOT MEASURED (taker data absent: no complete MANIFEST.tsv logged before train; C4) |
| TK-1d | not measured | not measured | not measured | not measured | not measured | not measured | not measured | p=1 (slot kept) | p=1 | p=1 | 1 | not measured | not measured | not measured | not measured | NOT MEASURED (taker data absent: no complete MANIFEST.tsv logged before train; C4) |

Family: Holm m=8; set PBO (CSCV S=16) = 0.0322455; var of Sharpe across 8 = 0.00659515; DSR n_trials coded [8, 219]; report-layer DSR at 314 and 330 uses the same var_sharpe and the locked stats.dsr. Not-measured series: ['TK-4h', 'TK-1d'].

### Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)

| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |
|---|---|---|---|---|---|---|---|---|
| VS-4h | 0.000338861 (t 0.98576, n 516) | -0.00125982 (t -3.75873, n 517) | -0.00298585 (t -8.79263, n 516) | -0.000458049 (t -1.35869, n 516) | 0.000255753 (t 0.744836, n 516) | 0.000172645 (t 0.503313, n 516) | -0.000337732 (t -0.991102, n 516) | -0.000970829 (t -2.93022, n 518) |
| VS-1d | 0.000787065 (t 1.01326, n 74) | 0.000223884 (t 0.289292, n 74) | -0.000339297 (t -0.439239, n 74) | 0.000496537 (t 0.640483, n 74) | 0.000755558 (t 0.972597, n 74) | 0.000724052 (t 0.93193, n 74) | 0.000548493 (t 0.707501, n 74) | 0.000309921 (t 0.400418, n 74) |
| QL-4h | -0.00103979 (t -1.54771, n 90) | -0.00293938 (t -4.48004, n 90) | -0.00475419 (t -7.46399, n 90) | -0.00207687 (t -3.11876, n 90) | -0.00115398 (t -1.72176, n 90) | -0.00126817 (t -1.89639, n 90) | -0.00188982 (t -2.83206, n 90) | -0.00263076 (t -4.01591, n 90) |
| QL-1d | 0.00333333 (t 1.60997, n 9) | 0.00257913 (t 1.26618, n 9) | 0.00182492 (t 0.910258, n 9) | 0.00294367 (t 1.4324, n 9) | 0.00328998 (t 1.58741, n 9) | 0.00324663 (t 1.56486, n 9) | 0.00301436 (t 1.46736, n 9) | 0.00269539 (t 1.32235, n 9) |
| DV-4h | -0.000553065 (t -1.68626, n 651) | -0.00249098 (t -7.80338, n 660) | -0.00416281 (t -12.245, n 605) | -0.0015223 (t -4.65723, n 652) | -0.000683333 (t -2.0565, n 651) | -0.000775653 (t -2.33669, n 651) | -0.00136378 (t -4.17167, n 652) | -0.00210012 (t -6.54068, n 661) |
| DV-1d | -0.000635834 (t -1.02021, n 145) | -0.0012222 (t -1.97765, n 145) | -0.00173876 (t -2.90212, n 145) | -0.000937763 (t -1.51251, n 145) | -0.000667547 (t -1.07301, n 145) | -0.00069926 (t -1.12598, n 145) | -0.000884718 (t -1.42409, n 145) | -0.0011336 (t -1.83002, n 145) |
| TK-4h | not measured | | | | | | | |
| TK-1d | not measured | | | | | | | |

### Secondaries, bootstrap, skips (C7)

| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |
|---|---|---|---|---|---|---|
| VS-4h | 58, -0.000513258, -0.577306 | 323, -0.00117854, -2.60706 | [-0.0019351547926679644, -0.0006125005810783357] | 641 | {"coin_open": 27, "cooldown": 46, "cap_skipped": 46, "daily_stop_block": 3} | 2 |
| VS-1d | 2, 0.00147598, 0.809246 | 45, 0.000191362, 0.223108 | [-0.0012891619446953513, 0.0017888474809537357] | 88 | {"coin_open": 6, "cooldown": 3, "cap_skipped": 5} | 0 |
| QL-4h | 11, -0.00507435, -3.00583 | 67, -0.00325013, -4.43789 | [-0.004162918551314665, -0.0015727396572744726] | 98 | {"cap_skipped": 7, "coin_open": 1} | 0 |
| QL-1d | 1, 0.0068227, not measured | 7, 0.00142714, 0.620929 | [-0.0015484380650586888, 0.005887592791718601] | 9 | {} | 0 |
| DV-4h | 54, -0.00274986, -3.31424 | 504, -0.00249355, -7.13038 | [-0.0030908029302422484, -0.0018499214675507744] | 1084 | {"coin_open": 93, "cap_skipped": 254, "daily_stop_block": 25, "cooldown": 50, "min_notional": 2} | 0 |
| DV-1d | 18, -0.00176239, -1.13535 | 107, -0.000697303, -0.949884 | [-0.002387859506360526, 3.6989783078666094e-05] | 335 | {"cap_skipped": 126, "coin_open": 51, "cooldown": 10} | 3 |
| TK-4h | not measured | not measured | not measured | not measured | not measured | not measured |
| TK-1d | not measured | not measured | not measured | not measured | not measured | not measured |

### Verdict lines (as built by the locked code)

- VS-4h [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 517, mean net/trade -0.001259818154334723, cluster t -3.758733899344334 (145 clusters), Holm8 0.027972027972027972, DSR219 1.5971011908549044e-26; BTC/ETH/SOL: n 58, mean -0.0005132579253811471, t -0.5773063032880313 (43 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- VS-1d [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G1_n>=100, G2_cluster_t>3, G3_net>0_pf_and_2x, G6_dsr219>=0.95 (not robust to cost doubling). n 74, mean net/trade 0.0002238836215409121, cluster t 0.28929226370395594 (34 clusters), Holm8 0.023976023976023976, DSR219 3.7142642154785887e-13; BTC/ETH/SOL: n 2, mean 0.0014759802376231469, t 0.809246004603985 (2 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- QL-4h [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G1_n>=100, G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 90, mean net/trade -0.002939378159047617, cluster t -4.4800396118309616 (60 clusters), Holm8 1.0, DSR219 3.5035401243022335e-48; BTC/ETH/SOL: n 11, mean -0.005074350876689704, t -3.0058339630375466 (8 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- QL-1d [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G1_n>=100, G2_cluster_t>3, G4_holm8<0.05, G6_dsr219>=0.95. n 9, mean net/trade 0.002579127731675882, cluster t 1.266177325471148 (8 clusters), Holm8 0.11988011988011987, DSR219 3.8897485750191447e-13; BTC/ETH/SOL: n 1, mean 0.0068227038334135424, t None (1 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified
- DV-4h [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 660, mean net/trade -0.002490978120747437, cluster t -7.803381500813222 (123 clusters), Holm8 1.0, DSR219 3.748691481554925e-59; BTC/ETH/SOL: n 54, mean -0.0027498592616970663, t -3.3142374302774473 (37 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; DV sell volume = total candle volume of the new-low bar (LABELLED CANDLE PROXY)
- DV-1d [INFORMATION-ONLY / SCREEN (Block B fully seen)] FAIL: G2_cluster_t>3, G3_net>0_pf_and_2x, G4_holm8<0.05, G5_C1_C2_C3_all<=0.05, G6_dsr219>=0.95 (net <= 0 at pass/fail cost; not robust to cost doubling). n 145, mean net/trade -0.0012222018915420678, cluster t -1.97765343911588 (52 clusters), Holm8 1.0, DSR219 1.783869662782566e-21; BTC/ETH/SOL: n 18, mean -0.0017623926258525703, t -1.135349636121771 (14 clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; DV sell volume = total candle volume of the new-low bar (LABELLED CANDLE PROXY)
- TK-4h [INFORMATION-ONLY / SCREEN (Block B fully seen)] NOT MEASURED. n 0, mean net/trade None, cluster t None (None clusters), Holm8 1.0, DSR219 None; BTC/ETH/SOL: n None, mean None, t None (None clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close (real taker side, sampled, not full-bar); BTC/ETH/SOL only
- TK-1d [INFORMATION-ONLY / SCREEN (Block B fully seen)] NOT MEASURED. n 0, mean net/trade None, cluster t None (None clusters), Holm8 1.0, DSR219 None; BTC/ETH/SOL: n None, mean None, t None (None clusters); SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results); Block A mixed: 2022-23 seen, pre-2022 not verified; TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close (real taker side, sampled, not full-bar); BTC/ETH/SOL only

## Descriptive slices (Kraken pf row only; no bus_tt; not verdict rows)

| variant | slice | n | win rate | total return | max drawdown | Sharpe ann |
|---|---|---|---|---|---|---|
| VS-4h | full_ten_years | 1061 | 0.409991 | -74.44% | -75.43% | -1.63833 |
| VS-4h | 2022_2027 | 814 | 0.395577 | -70.79% | -71.4% | -2.32091 |
| VS-4h | 2026_only | 187 | 0.352941 | -31.25% | -33.64% | -3.10508 |
| VS-1d | full_ten_years | 141 | 0.531915 | 14.99% | -5.783% | 0.528135 |
| VS-1d | 2022_2027 | 107 | 0.514019 | 8.513% | -5.783% | 0.483586 |
| VS-1d | 2026_only | 31 | 0.354839 | -3.188% | -4.589% | -0.736855 |
| QL-4h | full_ten_years | 192 | 0.401042 | -30.33% | -30.56% | -1.07656 |
| QL-4h | 2022_2027 | 132 | 0.393939 | -23.59% | -25.97% | -1.41957 |
| QL-4h | 2026_only | 26 | 0.269231 | -8.776% | -9.872% | -2.47423 |
| QL-1d | full_ten_years | 20 | 0.5 | 1.076% | -3.82% | 0.126298 |
| QL-1d | 2022_2027 | 14 | 0.5 | 0.6855% | -3.005% | 0.131547 |
| QL-1d | 2026_only | 2 | 0.5 | 0.07889% | -1.118% | 0.0765587 |
| DV-4h | full_ten_years | 1108 | 0.344765 | -90.52% | -90.89% | -2.31138 |
| DV-4h | 2022_2027 | 949 | 0.320337 | -89.53% | -89.55% | -3.33929 |
| DV-4h | 2026_only | 251 | 0.310757 | -50.24% | -52.2% | -4.69902 |
| DV-1d | full_ten_years | 295 | 0.349153 | -30.34% | -33.37% | -0.774143 |
| DV-1d | 2022_2027 | 239 | 0.32636 | -30.02% | -30.54% | -1.17349 |
| DV-1d | 2026_only | 53 | 0.320755 | -8.58% | -9.482% | -1.49753 |
| TK-4h | all | not measured | | | | |
| TK-1d | all | not measured | | | | |

### Buy-and-hold baselines (lump sum, one PASS/FAIL round trip charged)

| slice | BTC | ETH | SOL | equal-weight basket |
|---|---|---|---|---|
| full_ten_years | 51.0845 | 179.546 | not measured | 79.4898 (coins: 3) |
| 2022_2027 | 0.0747179 | -0.588334 | -0.61421 | -0.716046 (coins: 17) |
| 2026_only | -0.422879 | -0.485897 | -0.466491 | -0.451623 (coins: 27) |

## Files

results-train.json, results-holdout.json, results-slices.json, results/*-trades|fills|daily.csv, run-logs/, report/make_report.py (this file's generator). Rerun: `cd code && ../../.venv/bin/python run_pulse.py train` is blocked once results exist; to regenerate this report: `../../.venv/bin/python report/make_report.py`.

## Notes added by hand after generation (not produced by make_report.py)

- Summary (SCREEN, interim to 2027-01-01, not confirmed): 0 of 8 variants pass the edge bar in train or holdout. TK-4h and TK-1d are NOT MEASURED (no complete taker manifest). VS-1d (train n=67, holdout n=74), QL-1d (11 / 9) and QL-4h (holdout n=90) are INSUFFICIENT SAMPLE, not evidence for or against. QL-4h train n=102 is above 100, but its holdout is below.
- VS-4h holdout: Kraken-cost mean net/trade is negative (-0.00125982, cluster t -3.75873) while C1/C2/C3 p are 0.003996 / 0.000999 / 0.000999. The controls are one-sided "control mean >= observed" tests, so the controls did even worse than VS-4h at the same cost. VS-4h therefore beats random entry but not zero. Its gross mean (before cost) is positive in train (0.000248588, t 0.862138) and is shown in the cost-row table for holdout.
- Baseline table units: values are fractional returns (1.0 = +100%), lump sum with one PASS/FAIL round trip. 'full_ten_years' baselines cover only coins with a bar at the window start (BTC, ETH and one more: basket coins = 3; SOL not measured for that slice). Descriptive only.
- Skips: the R:R skip counter never appears in any block (R:R is exactly 1.5 by construction, so no trade was lost to the floor); cap_skipped, coin_open, cooldown, daily_stop_block and min_notional counts are as shown.
- 'Total return', 'max drawdown' and 'Sharpe' are the continuous $1,000 book at the Kraken PASS/FAIL row (round-2 engine). The bus_tt rows are per-trade cluster statistics only; no book statistics were computed for them (not measured).
- Process notes: the first train launch at 11:42 MST was refused by the guard (Lead Brain's 11:42 row quoted an 8-hex PREREG prefix); the second launched at 11:43 after her 11:44 superseding row. The PREREG-LOG row for make_report.py and the train completion carries the label 12:05 MST, but it was written about 12:03 MST by box clock.
