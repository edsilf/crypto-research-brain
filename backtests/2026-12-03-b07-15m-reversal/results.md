# B07 item 6: 15-minute reversal after down/taker-sell candles (long next bar)

Folder: 2026-12-03-b07-15m-reversal. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md.

**Verdict: FAIL** (provisional until batch Holm (G5) is applied by 2026-12-03-b07-_batch/batch_holm.py). Primary = `U_SOL` (highest fit gross t).

## Primary, PF cost (pass/fail)
| segment | window | n | win | gross bps | net bps | t | p(one-sided) | total % | max DD % | Sharpe | buy-hold % | random-entry p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fit | 2023-01-01..2025-09-30 | 31489 | 0.006 | 0.53 | -159.47 | -560.00 | 1.0000 | -100.00 | -100.00 | -242.95 | 2017.40 | 0.3686 |
| holdout | 2025-09-30..2026-12-03 | 13724 | 0.003 | 0.16 | -159.84 | -482.75 | 1.0000 | -100.00 | -100.00 | -293.76 | -67.27 | 0.1538 |

## Holdout cost rows for the primary (PF2x = pass/fail hurdle; others sensitivity only)
| row | RT bps | net bps | t |
|---|---|---|---|
| PF | 160.00 | -159.84 | -482.75 |
| PF2x | 320.00 | -319.84 | -966.00 |
| S_FLOOR70 | 70.00 | -69.84 | -210.93 |
| S_KT1_maker | 80.00 | -79.84 | -241.13 |
| S_KT1_mixed | 120.00 | -119.84 | -361.94 |
| S_BA4 | 4.00 | -3.84 | -11.59 |
| S_BA14 | 18.00 | -17.84 | -53.87 |
| S_OKXUS_70 | 70.00 | -69.84 | -210.93 |
| S_BITSTAMP_80 | 80.00 | -79.84 | -241.13 |
| S_CBA_intro | 180.00 | -179.84 | -543.16 |
| S_BCONV | not measured | not measured | not measured |

## All variants (holdout, PF)
| variant | asset | fit n | fit gross t-basis gross bps | holdout n | holdout net bps | holdout t | within-item Holm p |
|---|---|---|---|---|---|---|---|
| U_BTC | BTC | 32257 | 0.18 | 13916 | -165.08 | -755.18 | 1.0000 |
| T_BTC | BTC | 35 | -0.81 | 28 | -172.27 | -29.81 | 1.0000 |
| U_ETH | ETH | 32093 | -0.08 | 13969 | -162.47 | -572.72 | 1.0000 |
| T_ETH | ETH | 179 | 3.06 | 76 | -156.89 | -44.66 | 1.0000 |
| U_SOL | SOL | 31489 | 0.53 | 13724 | -159.84 | -482.75 | 1.0000 |
| T_SOL | SOL | 236 | -0.98 | 113 | -155.58 | -43.40 | 1.0000 |

Walk-forward (year, expanding, inside fit, PF): mean net -159.68 bps over 20298 trades.
Placebo: not applicable.
DSR 0.0000 (ok); PBO 0.000 (ok); n_trials 6.
Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": false, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}.

## Notes
Arm U = Coinbase 15m (2023-01-01..2026-12-03), trigger red bar; Arm T = Kraken trades 15m bars, trigger red bar AND taker-buy share < prior-96-bar median. Long next bar, 1 bar hold. Arm T windows (plan allowed shortening if the fetch could not finish): {"BTC": {"kraken_pair": "XBTUSD", "window_start": "2026-11-02 00:00:00+00:00", "window_end_exclusive": "2026-11-06 00:30:00+00:00", "bars": 386, "trades_rows": 689977}, "ETH": {"kraken_pair": "ETHUSD", "window_start": "2026-11-02 00:00:00+00:00", "window_end_exclusive": "2026-11-14 12:00:00+00:00", "bars": 1200, "trades_rows": 655790}, "SOL": {"kraken_pair": "SOLUSD", "window_start": "2026-11-02 00:00:00+00:00", "window_end_exclusive": "2026-11-18 19:30:00+00:00", "bars": 1614, "trades_rows": 653955}}. Maker-limit variant not measured (needs book replay). PREDICTION (spec): net <= 0 at the cost.


Exports: exports/trades_all_variants.csv (trade level), exports/holdout_daily_primary.csv. Data: data_source.md.

## Prediction check (holdout): net <= 0?
- U_BTC: {"n": 13916, "gross_bps": -0.1279595569778242, "net_PF_bps": -165.08436994459257, "net_S_BA4_bps": -4.1279595569778245, "net_S_BA14_bps": -14.127959556977824, "confirmed_net_le_0_at_PF": true, "confirmed_net_le_0_at_S_BA4": true}
- T_BTC: {"n": 28, "gross_bps": -7.31449472736829, "net_PF_bps": -172.2709051149831, "net_S_BA4_bps": -11.31449472736829, "net_S_BA14_bps": -21.31449472736829, "confirmed_net_le_0_at_PF": true, "confirmed_net_le_0_at_S_BA4": true}
- U_ETH: {"n": 13969, "gross_bps": 0.12872132445706355, "net_PF_bps": -162.46723293859276, "net_S_BA4_bps": -3.8712786755429365, "net_S_BA14_bps": -13.871278675542936, "confirmed_net_le_0_at_PF": true, "confirmed_net_le_0_at_S_BA4": true}
- T_ETH: {"n": 76, "gross_bps": 5.707343235710103, "net_PF_bps": -156.88861102733972, "net_S_BA4_bps": 1.7073432357101028, "net_S_BA14_bps": -8.292656764289898, "confirmed_net_le_0_at_PF": true, "confirmed_net_le_0_at_S_BA4": false}
- U_SOL: {"n": 13724, "gross_bps": 0.16385844702910649, "net_PF_bps": -159.836141552971, "net_S_BA4_bps": -3.8361415529708935, "net_S_BA14_bps": -17.836141552970894, "confirmed_net_le_0_at_PF": true, "confirmed_net_le_0_at_S_BA4": true}
- T_SOL: {"n": 113, "gross_bps": 4.417217976602403, "net_PF_bps": -155.58278202339764, "net_S_BA4_bps": 0.41721797660240334, "net_S_BA14_bps": -13.582782023397597, "confirmed_net_le_0_at_PF": true, "confirmed_net_le_0_at_S_BA4": false}

## Final (batch Holm, 2026-12-03 23:33 MST)
Holm over 11 batch primaries: {"U_SOL": {"p_one": 1.0, "holm_p": 1.0}}. Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": false, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}. **Final verdict: FAIL**. final after batch Holm (G5).

## Write-up addendum (2026-12-03 23:53 MST (America/Denver))
Holdout trades and net statistics are unchanged (not recosted, primary not re-selected).

- `b07engine.machine()` skips re-entry on the exit bar (`continue` while a position is open; docstring: “no same-bar re-entry”). Consecutive 1-bar triggers therefore skip every other bar.
- No tested batch-07 rule, including this one, has a stop.
- Primary `U_SOL` is the no-taker-filter arm (chosen by fit gross t because n is large). The spec’s taker rule is the T arms.
- Net ≤ 0 holds on every arm at Kraken PF, at PF2x, and at S_BA14 (14 bps BTC/ETH, 18 bps SOL). It does **not** hold at the S_BA4 (4 bps fees-only) row for T_ETH (n=76, net +1.71 bps) or T_SOL (n=113, net +0.42 bps). S_BA4 omits spread and slippage and is sensitivity only. The primary U_SOL is still net negative at 4 bps (−3.84, t −11.59). Those 4 bps residuals are not a near-miss.
- Kraken Arm T trade windows were about 4.0 (BTC, 386 bars, 2026-11-02 to 2026-11-06 00:30 UTC), 12.5 (ETH, 1,200 bars, to 2026-11-14 12:00 UTC) and 16.8 (SOL, 1,614 bars, to 2026-11-18 19:30 UTC) days, versus the planned 30 days.
- Second computation, 2026-12-03 23:49 MST: Arm U random-entry p at the plan’s 10,000 draws (the original run used 1,000 because n>5,000). U_SOL holdout rand_p = 0.1250874912508749 (was 0.15384615384615385). Still not significant. File: `recompute_armU_10000.json`.
