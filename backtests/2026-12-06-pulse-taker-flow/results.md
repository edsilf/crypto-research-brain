# 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY. RISK-RULE-NON-COMPLIANT SCREEN (no stop, no sizing, no R:R).

Pulse taker-flow set v2: S1 veto baseline and S3 Leg A fading on Kraken BTC/ETH taker flow. Veto/flag study only; nothing here trades, shorts or opens futures. Pending Overseer review; never self-approved.

Overall: INSUFFICIENT SAMPLE for at least one hypothesis; remaining hypotheses: SCREEN GATE NOT MET (information only)

## Disclosures
- D2 5-year rule NOT MET (14 UTC days, 2026-11-19..2026-12-02, one regime); BTC and ETH only; BTC and ETH are NOT independent (highly correlated, same days).
- Retroactive: the Dec 3 plans were registered and the Kraken day files fetched on Dec 3 (RETROACTIVE note kept); the Dec 3 engine crash-tests on a partial ETH cache were run and their outputs were not inspected.
- Data: only the 28 files named in MANIFEST.tsv were read, each sha256-checked before use (no glob of the data folder). All 55 files in that folder carry a box mtime of 2026-12-04 23:14 to 23:16 MST (a copy or restore), so mtime is not provenance and no sha existed at fetch time; the Dec 3 log rows govern.
- Legs NOT run by this runner: S2 majors clockwork/Hawkes, S3 Leg B, S3 Leg C (MELT; 'MELT REUSED, NOT A CLEAN HOLDOUT, migrated tokens only, GROSS, money BLOCKED'; Leg B/C shuffle control NOT MEASURED, BLOCKED until a locked runner implements the dated P5 note). Their Holm slots are reserved at p = 1.
- DSR N: N_log = 3348 (max(371, highest N on PREREG-LOG)) and N_log + own configs (S1 96, S3 30) = 3474; both printed per hypothesis; the summed value gates (a later launch adds any set already run).
- Holdout span: 4.2 days (BTC), 4.2 days (ETH). Leg A declusters by 60 minutes, so its ceiling is about 94 events per pair in the holdout (3.9 days x 24); S1 declusters by 15 minutes. n < 100 prints INSUFFICIENT SAMPLE.
- Costs (Kraken-primary, pass/fail and 2x hurdle): {"BTC": {"venue": "Kraken Pro T1 taker-taker 0.80%/side", "measured_touch_walk_rt": 0.00056828, "passfail_rt": 0.01656828, "hurdle_2x_rt": 0.03313656, "floor_rt": 0.007}, "ETH": {"venue": "Kraken Pro T1 taker-taker 0.80%/side", "measured_touch_walk_rt": 0.00025796, "passfail_rt": 0.016257960000000002, "hurdle_2x_rt": 0.032515920000000004, "floor_rt": 0.007}}. Sensitivity rows (never gates): {"binance_us_advanced_allin_rt": 0.0014, "binance_us_advanced_allin_2x_rt": 0.0028, "kraken_t1_mixed_rt": 0.012, "kraken_t1_maker_maker_rt": 0.008, "coinbase_adv_intro_maker_per_side": 0.005, "coinbase_adv_intro_taker_per_side": 0.009, "binance_us_buy_convert": null, "note": "sensitivity only, never pass/fail; no Binance price data used"}.
- G6 reference long (every 15 minutes, 15-minute hold, no stop, no sizing, no R:R) and every 'net return of a long' figure are a RISK-RULE-NON-COMPLIANT SCREEN.

## What if I had started ($1,000 on Dec 6 2025, Dec 6 2021 and Dec 6 2016, latest close, after fees, beside buy-and-hold)

NOT APPLICABLE. This is a veto/flag study: it builds no strategy, holds no position and produces no equity curve, so there is no account value to compare with buy-and-hold. The data are 14 days of Kraken taker flow (2026-11-19 to 2026-12-02), which also cannot reach back to Dec 2025, Dec 2021 or Dec 2016. Nothing here is a statement about what $1,000 would have become.

## S1 hypotheses

| hypothesis | holdout n | Welch t | cluster t (UTC day, BTC+ETH pooled) | clusters | Holm adj p | gates | DSR at N_log / N_log+own |
|---|---|---|---|---|---|---|---|
| XBTUSD:BUY_BURST | 129 | -2.76 | -4.57 | 5 | 0.1014 | SCREEN GATE NOT MET (information only); not met: ['G2_welch_t<-3_and_cluster_t<-3', 'G3_hour_p<0.01_and_holm<0.05', 'G4_controls_p<=0.05(vol,shuffled,count)', 'G5_walkforward_same_sign_t<-2', 'G6_kept>all_at_cost_and_2x (RISK-RULE-NON-COMPLIANT SCREEN)', 'G7_DSR>=0.95'] | 0.000 / 0.000 |
| XBTUSD:SELL_BURST | 88 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| XBTUSD:ANY_BURST | 91 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| XBTUSD:CLOCKWORK | 110 | 0.75 | 0.28 | 5 | 1 | SCREEN GATE NOT MET (information only); not met: ['G2_welch_t<-3_and_cluster_t<-3', 'G3_hour_p<0.01_and_holm<0.05', 'G4_controls_p<=0.05(vol,shuffled,count)', 'G5_walkforward_same_sign_t<-2', 'G6_kept>all_at_cost_and_2x (RISK-RULE-NON-COMPLIANT SCREEN)', 'G7_DSR>=0.95'] | 0.000 / 0.000 |
| XBTUSD:HAWKES_INTENSITY | 84 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| XBTUSD:CONCENTRATION | 114 | 1.10 | 0.52 | 5 | 1 | SCREEN GATE NOT MET (information only); not met: ['G2_welch_t<-3_and_cluster_t<-3', 'G3_hour_p<0.01_and_holm<0.05', 'G4_controls_p<=0.05(vol,shuffled,count)', 'G5_walkforward_same_sign_t<-2', 'G6_kept>all_at_cost_and_2x (RISK-RULE-NON-COMPLIANT SCREEN)', 'G7_DSR>=0.95'] | 0.000 / 0.000 |
| ETHUSD:BUY_BURST | 132 | -2.48 | -4.57 | 5 | 0.1014 | SCREEN GATE NOT MET (information only); not met: ['G2_welch_t<-3_and_cluster_t<-3', 'G3_hour_p<0.01_and_holm<0.05', 'G4_controls_p<=0.05(vol,shuffled,count)', 'G6_kept>all_at_cost_and_2x (RISK-RULE-NON-COMPLIANT SCREEN)', 'G7_DSR>=0.95'] | 0.000 / 0.000 |
| ETHUSD:SELL_BURST | 67 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| ETHUSD:ANY_BURST | 92 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| ETHUSD:CLOCKWORK | 51 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| ETHUSD:HAWKES_INTENSITY | 120 | -3.12 | -9.72 | 5 | 0.005997 | SCREEN GATE NOT MET (information only); not met: ['G7_DSR>=0.95'] | 0.000 / 0.000 |
| ETHUSD:CONCENTRATION | 56 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |

Cluster t by UTC day, S1 XBTUSD:BUY_BURST (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 3 | -0.00037 | -0.00042 |
| 2026-11-29 | 33 | -0.00135 | -0.00092 |
| 2026-11-30 | 43 | -0.00143 | -0.00114 |
| 2026-12-01 | 28 | -0.00147 | -0.00099 |
| 2026-12-02 | 22 | -0.00111 | -0.00090 |

Cluster t by UTC day, S1 XBTUSD:SELL_BURST (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 4 | -0.00036 | -0.00042 |
| 2026-11-29 | 36 | -0.00147 | -0.00088 |
| 2026-11-30 | 17 | -0.00127 | -0.00112 |
| 2026-12-01 | 16 | -0.00134 | -0.00099 |
| 2026-12-02 | 15 | -0.00168 | -0.00093 |

Cluster t by UTC day, S1 XBTUSD:ANY_BURST (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 2 | -0.00027 | -0.00042 |
| 2026-11-29 | 35 | -0.00146 | -0.00083 |
| 2026-11-30 | 32 | -0.00163 | -0.00106 |
| 2026-12-01 | 12 | -0.00171 | -0.00094 |
| 2026-12-02 | 10 | -0.00180 | -0.00093 |

Cluster t by UTC day, S1 XBTUSD:CLOCKWORK (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 7 | -0.00039 | -0.00042 |
| 2026-11-29 | 27 | -0.00099 | -0.00094 |
| 2026-11-30 | 22 | -0.00098 | -0.00112 |
| 2026-12-01 | 30 | -0.00095 | -0.00103 |
| 2026-12-02 | 24 | -0.00082 | -0.00093 |

Cluster t by UTC day, S1 XBTUSD:HAWKES_INTENSITY (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 0 | not measured | -0.00042 |
| 2026-11-29 | 32 | -0.00145 | -0.00092 |
| 2026-11-30 | 28 | -0.00161 | -0.00112 |
| 2026-12-01 | 13 | -0.00235 | -0.00101 |
| 2026-12-02 | 11 | -0.00133 | -0.00093 |

Cluster t by UTC day, S1 XBTUSD:CONCENTRATION (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 8 | -0.00062 | -0.00042 |
| 2026-11-29 | 35 | -0.00097 | -0.00092 |
| 2026-11-30 | 22 | -0.00071 | -0.00114 |
| 2026-12-01 | 25 | -0.00075 | -0.00101 |
| 2026-12-02 | 24 | -0.00097 | -0.00092 |

Cluster t by UTC day, S1 ETHUSD:BUY_BURST (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 5 | -0.00080 | -0.00056 |
| 2026-11-29 | 31 | -0.00155 | -0.00116 |
| 2026-11-30 | 44 | -0.00136 | -0.00129 |
| 2026-12-01 | 27 | -0.00195 | -0.00113 |
| 2026-12-02 | 25 | -0.00127 | -0.00092 |

Cluster t by UTC day, S1 ETHUSD:SELL_BURST (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 3 | -0.00059 | -0.00056 |
| 2026-11-29 | 22 | -0.00238 | -0.00116 |
| 2026-11-30 | 16 | -0.00209 | -0.00128 |
| 2026-12-01 | 15 | -0.00214 | -0.00113 |
| 2026-12-02 | 11 | -0.00205 | -0.00098 |

Cluster t by UTC day, S1 ETHUSD:ANY_BURST (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 3 | -0.00043 | -0.00056 |
| 2026-11-29 | 28 | -0.00192 | -0.00117 |
| 2026-11-30 | 27 | -0.00247 | -0.00120 |
| 2026-12-01 | 23 | -0.00237 | -0.00109 |
| 2026-12-02 | 11 | -0.00183 | -0.00100 |

Cluster t by UTC day, S1 ETHUSD:CLOCKWORK (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 0 | not measured | -0.00056 |
| 2026-11-29 | 9 | -0.00092 | -0.00116 |
| 2026-11-30 | 14 | -0.00173 | -0.00128 |
| 2026-12-01 | 25 | -0.00135 | -0.00115 |
| 2026-12-02 | 3 | -0.00044 | -0.00098 |

Cluster t by UTC day, S1 ETHUSD:HAWKES_INTENSITY (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 3 | -0.00104 | -0.00056 |
| 2026-11-29 | 34 | -0.00189 | -0.00116 |
| 2026-11-30 | 32 | -0.00213 | -0.00129 |
| 2026-12-01 | 26 | -0.00186 | -0.00113 |
| 2026-12-02 | 25 | -0.00146 | -0.00098 |

Cluster t by UTC day, S1 ETHUSD:CONCENTRATION (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 1 | 0.00004 | -0.00056 |
| 2026-11-29 | 11 | -0.00174 | -0.00116 |
| 2026-11-30 | 17 | -0.00117 | -0.00129 |
| 2026-12-01 | 12 | -0.00099 | -0.00113 |
| 2026-12-02 | 15 | -0.00132 | -0.00098 |

## S3 hypotheses

| hypothesis | holdout n | Welch t | cluster t (UTC day, BTC+ETH pooled) | clusters | Holm adj p | gates | DSR at N_log / N_log+own |
|---|---|---|---|---|---|---|---|
| XBTUSD | 90 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |
| ETHUSD | 68 | INSUFFICIENT SAMPLE | | | | INSUFFICIENT SAMPLE (no verdict) | |

Cluster t by UTC day, S3 XBTUSD (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 5 | 0.00042 | 0.00007 |
| 2026-11-29 | 22 | -0.00057 | -0.00107 |
| 2026-11-30 | 22 | -0.00040 | 0.00068 |
| 2026-12-01 | 21 | -0.00067 | -0.00021 |
| 2026-12-02 | 20 | 0.00003 | -0.00072 |

Cluster t by UTC day, S3 ETHUSD (holdout; flagged mean vs grid mean of the primary outcome):

| UTC day | flagged events | flagged mean | grid mean |
|---|---|---|---|
| 2026-11-28 | 3 | -0.00028 | -0.00018 |
| 2026-11-29 | 18 | -0.00034 | -0.00084 |
| 2026-11-30 | 17 | -0.00062 | 0.00052 |
| 2026-12-01 | 13 | 0.00098 | -0.00047 |
| 2026-12-02 | 17 | -0.00118 | -0.00056 |

Rerun: `bash run.sh train` then ONE `bash run.sh holdout`; a second holdout is refused (results/HOLDOUT.LOCK).

---
## POST-RUN REPORT (added by report/postrun_report.py; reads results.json and per-trade-holdout.csv only; no number above was changed) 

### Conditions from Overseer 3 post-lock review 52b0e5ffe31b6cf1 (K1 to K6)
- K1 DSR N read from PREREG-LOG at launch: N_log = 3348 (not 371); N_log + own configs (126) = 3474; the summed value gates. A later launch adds every set already run.
- K2 The key `holdout_pass` in results.json is a legacy field name (it reads true when any hypothesis meets every screen gate). It is false here, and it must never be quoted as a success in the LEDGER, catalog, findings, CFO notes or chat. Wording to use: "SCREEN GATE MET / NOT MET (information only)" and "gates met (screen)".
- K3 The first-lock bytes (15:27 MST lock, CODE-HASHES sha 82ea37274f4e09ff277e4dc7056d6992bb896ecc5dcdba2bfa29e24636efa8c3) were not preserved, so the 16:14 change to code/taker_flow.py is attested, not diffed (only the what-if section was added; the other code files have mtimes before the first lock). "41 PASS" in the log row and earlier note means 40 checks plus the SELFTEST PASS summary line; the correct count is 40 checks, 0 failures. The LOCK note's sentence that the self-test asserts the what-if section is present was WRONG: no check tests it. Checked by eye after this run instead: the section "What if I had started" is present in this results.md and reads NOT APPLICABLE. Before any future re-lock the old lock set is copied aside first.
- K4 S2 majors clockwork/Hawkes, S3 Leg B and S3 Leg C: NOT RUN, NOT TESTED. No verdict. A later run of any of them needs a dated note, a new CODE LOCK and fresh keys. Holm m stays 12 (S1) and 4 (S3), unevaluated slots at p = 1.
- K5 What-if: NOT APPLICABLE (above). No number was computed from 14 days. If a strategy is ever built from a flag, the real 1/5/10-year table after fees beside buy-and-hold is required first.
- K6 Labels kept: 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY; RISK-RULE-NON-COMPLIANT SCREEN. One train run and ONE holdout run were made (results/TRAIN.LOCK and HOLDOUT.LOCK).

### Results table, holdout (UTC 2026-11-28 .. 2026-12-02), S1 veto baseline (what a burst does to the next 5 minutes, flagged vs all grid points)
Trade metrics (win rate, total return, max drawdown, Sharpe) are NOT APPLICABLE to S1: it is a flag/veto baseline with no positions and no equity curve. 'excess adverse move' = flagged mean minus grid mean of the 5-minute maximum adverse excursion (more negative = flagged moments are followed by a larger drop). daily SR is the DSR input (13 daily points).

| hypothesis | n | flagged mean MAE5 | grid mean MAE5 | excess adverse move | Welch t | cluster t (day) | Holm p (m=12) | DSR at N_log / N_log+own | days flagged worse than grid | status |
|---|---|---|---|---|---|---|---|---|---|---|
| XBTUSD:BUY_BURST | 129 | -0.134% | -0.099% | -0.034% | -2.76 | -4.57 | 0.1014 | 5.3e-08 / 5.1e-08 | 4 of 5 | SCREEN GATE NOT MET (information only) |
| XBTUSD:SELL_BURST | 88 | n/a | n/a | n/a | INSUFFICIENT SAMPLE | | | | | INSUFFICIENT SAMPLE (n < 100, no verdict) |
| XBTUSD:ANY_BURST | 91 | n/a | n/a | n/a | INSUFFICIENT SAMPLE | | | | | INSUFFICIENT SAMPLE (n < 100, no verdict) |
| XBTUSD:CLOCKWORK | 110 | -0.090% | -0.097% | 0.007% | 0.75 | 0.28 | 1 | 4e-10 / 3.7e-10 | 1 of 5 | SCREEN GATE NOT MET (information only) |
| XBTUSD:HAWKES_INTENSITY | 84 | n/a | n/a | n/a | INSUFFICIENT SAMPLE | | | | | INSUFFICIENT SAMPLE (n < 100, no verdict) |
| XBTUSD:CONCENTRATION | 114 | -0.085% | -0.095% | 0.010% | 1.10 | 0.52 | 1 | 6.5e-06 / 6.2e-06 | 3 of 5 | SCREEN GATE NOT MET (information only) |
| ETHUSD:BUY_BURST | 132 | -0.148% | -0.113% | -0.036% | -2.48 | -4.57 | 0.1014 | 4.6e-07 / 4.4e-07 | 5 of 5 | SCREEN GATE NOT MET (information only) |
| ETHUSD:SELL_BURST | 67 | n/a | n/a | n/a | INSUFFICIENT SAMPLE | | | | | INSUFFICIENT SAMPLE (n < 100, no verdict) |
| ETHUSD:ANY_BURST | 92 | n/a | n/a | n/a | INSUFFICIENT SAMPLE | | | | | INSUFFICIENT SAMPLE (n < 100, no verdict) |
| ETHUSD:CLOCKWORK | 51 | n/a | n/a | n/a | INSUFFICIENT SAMPLE | | | | | INSUFFICIENT SAMPLE (n < 100, no verdict) |
| ETHUSD:HAWKES_INTENSITY | 120 | -0.183% | -0.114% | -0.070% | -3.12 | -9.72 | 0.005997 | 0.00011 / 0.00011 | 5 of 5 | SCREEN GATE NOT MET (information only) |
| ETHUSD:CONCENTRATION | 56 | n/a | n/a | n/a | INSUFFICIENT SAMPLE | | | | | INSUFFICIENT SAMPLE (n < 100, no verdict) |

### Results table, holdout, S3 Leg A fading (FADE_SLOPE, 60-minute declustering, ceiling about 100 events per pair at 4.2 holdout days)

| pair | n | share of flagged events with 15-min return > 0 | mean gross 15-min return, flagged | mean gross 15-min return, all grid points | Welch t | cluster t (day, pooled) | Holm p (m=4) | DSR at N_log | status |
|---|---|---|---|---|---|---|---|---|---|
| XBTUSD | 90 | 42.2% | -0.036% | -0.028% | INSUFFICIENT SAMPLE (n < 100) | | | | INSUFFICIENT SAMPLE (no verdict) |
| ETHUSD | 68 | 45.6% | -0.037% | -0.032% | INSUFFICIENT SAMPLE (n < 100) | | | | INSUFFICIENT SAMPLE (no verdict) |

Total return, max drawdown and Sharpe for Leg A are NOT computed: the events are 60-minute-declustered flags with no sizing, no stop and no R:R, and chaining them would invent an equity curve. Gross figures above are descriptive only (n < 100, no t is quoted as a claim).

### S3 Leg A: before and after fees, cheapest five venues for this strategy (holdout, direction-neutral because Leg A is a flag, not a placed trade). The short columns are NOT EXECUTABLE BY the Owner (spot only).
Round-trip cost = both sides. 'after fees' = gross 15-min mean of flagged events minus the round-trip cost, shown for a long and for the opposite (short) side. Venue rows are sensitivity rows; only the Kraken taker-taker row is the gate cost (RULES: Kraken primary). Cash App Auto Buy and Strike are buy-only products and are left out.

| venue | round trip cost | BTC gross mean | BTC after fees, long | BTC after fees, short (NOT EXECUTABLE BY the Owner) | ETH gross mean | ETH after fees, long | ETH after fees, short (NOT EXECUTABLE BY the Owner) |
|---|---|---|---|---|---|---|---|
| Binance.US Advanced taker (all-in, sensitivity only; no Binance price data used) | 0.140% | -0.036% | -0.176% | -0.104% | -0.037% | -0.177% | -0.103% |
| Kraken Pro maker-maker (fills not guaranteed) | 0.800% | -0.036% | -0.836% | -0.764% | -0.037% | -0.837% | -0.763% |
| Coinbase Advanced intro maker, both sides (fills not guaranteed) | 1.000% | -0.036% | -1.036% | -0.964% | -0.037% | -1.037% | -0.963% |
| Kraken Pro mixed maker/taker | 1.200% | -0.036% | -1.236% | -1.164% | -0.037% | -1.237% | -1.163% |
| Kraken Pro taker-taker (gate cost row, BTC / ETH) | 1.657% / 1.626% | -0.036% | -1.693% | -1.621% | -0.037% | -1.662% | -1.589% |

Even at the cheapest round trip (0.14%) the gross 15-minute edge is a few hundredths of a percent, so every row after fees is a loss. n < 100 and no t is a claim.

### Why it failed (one line)
S1: 7 of 12 cells have fewer than 100 holdout events (INSUFFICIENT SAMPLE, no verdict). Of the other 5: BTC CLOCKWORK and BTC CONCENTRATION show no effect (Welch t 0.75 and 1.10); BTC BUY_BURST (Welch t -2.76) and ETH BUY_BURST (-2.48) miss the t < -3 bar and the Holm bar (adjusted p 0.10), and the BTC volatility-matched control could not be formed (NOT MEASURED) while the ETH one gave p 0.084; ETH HAWKES_INTENSITY meets G1 to G6 (Welch -3.12, cluster -9.72 on 5 days, Holm p 0.006, all four controls p 0.0005) and fails only G7: the measured daily Sharpe is 0.16 against a DSR benchmark of 1.03 at N_log 3348 with 13 daily points, so DSR is about 0.0001. Plain words: bursts and Hawkes spikes are followed by larger 5-minute drops than ordinary moments, but 14 days, 2 coins and a 3,348-trial penalty cannot show that this is more than a short-lived effect. S3 Leg A: n = 90 and 68, INSUFFICIENT SAMPLE, no verdict. Nothing here is a validated result.

### Market conditions
Per findings/market-regimes/REGIME-RULE.md view 1 (trailing 90-day move of the coin's own Coinbase daily close up to the day before; Rising > +15%, Sideways within +/-15%, Falling < -15%; hindsight descriptive labels): the 5 holdout days are Falling for BTC and Falling for ETH. So the holdout is ONE mood (Falling); a Rising / Sideways comparison cannot be made from 14 days, and no result here says what happens in other moods. Fees are not mood-split because no Leg A or S1 cell has a gross edge to compare (see the fee table). The by-day tables above give the day-level split; Same-sign train and holdout is gate G5.

| UTC day | BTC trailing 90-day mood | ETH trailing 90-day mood | in holdout |
|---|---|---|---|
| 2026-11-19 | Sideways (-13.7%) | Falling (-23.7%) | no (train) |
| 2026-11-20 | Falling (-21.0%) | Falling (-30.2%) | no (train) |
| 2026-11-21 | Falling (-23.7%) | Falling (-33.1%) | no (train) |
| 2026-11-22 | Falling (-22.7%) | Falling (-31.7%) | no (train) |
| 2026-11-23 | Falling (-22.6%) | Falling (-30.7%) | no (train) |
| 2026-11-24 | Falling (-22.1%) | Falling (-30.1%) | no (train) |
| 2026-11-25 | Falling (-24.4%) | Falling (-33.1%) | no (train) |
| 2026-11-26 | Falling (-24.8%) | Falling (-32.7%) | no (train) |
| 2026-11-27 | Falling (-22.3%) | Falling (-30.9%) | no (train) |
| 2026-11-28 | Falling (-23.5%) | Falling (-32.4%) | yes |
| 2026-11-29 | Falling (-23.6%) | Falling (-31.9%) | yes |
| 2026-11-30 | Falling (-23.7%) | Falling (-32.9%) | yes |
| 2026-12-01 | Falling (-23.1%) | Falling (-31.2%) | yes |
| 2026-12-02 | Falling (-22.7%) | Falling (-30.3%) | yes |

## Corrections per O3 1caaadb2 (2026-12-06, text only; added below the filed report)

O3 results review `raw/reviews/overseer-3/2026-12-06-cb1-results-whatif-fc-review.md` (sha256 1caaadb2025a935f7a0f44a9927fa9ce6e7121dc5bbeb0a8cd148f462fa9b9aa). Wording only. results.json and the locked code are unchanged. The 16:39 MST logged sha of this file was 16a6426b9e2938a40b2856c40bfcf74c6342567622779f579e31d95f95369b32.

- W1: The earlier "Why it failed" line quoted Welch t about -0.2 and -0.1 and "no effect distinguishable from zero" for S3 Leg A. Those cells have n = 90 and 68, under 100, so no t may be quoted as a claim. The line now reads: S3 Leg A is INSUFFICIENT SAMPLE, no verdict.
- W2: In the by-day cluster tables above, the flagged means (and grid means) for cells that are INSUFFICIENT SAMPLE are descriptive only and must not be quoted. Those cells are: XBTUSD SELL_BURST, ANY_BURST, HAWKES_INTENSITY; ETHUSD SELL_BURST, ANY_BURST, CLOCKWORK, CONCENTRATION; and both S3 Leg A pairs (XBTUSD n = 90, ETHUSD n = 68).
- W3: The S3 Leg A "short" columns in the venue table are NOT EXECUTABLE BY the Owner (spot only).
- W5 (ceiling): The holdout span is 4.2 days (BTC and ETH), not 3.9. At 4.2 days the Leg A 60-minute-declustering ceiling is about 100 events per pair (4.2 x 24), not the PREREG estimate of about 94 (3.9 days x 24) printed in the disclosures line above. Observed n is 90 and 68, under 100 either way.
