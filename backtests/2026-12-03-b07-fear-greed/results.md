# B07 item 4: Fear & Greed extreme-fear entries (long-only)

Folder: 2026-12-03-b07-fear-greed. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md.

**Verdict: FAIL** (provisional until batch Holm (G5) is applied by 2026-12-03-b07-_batch/batch_holm.py). Primary = `SOL_H7` (highest fit gross t).

## Primary, PF cost (pass/fail)
| segment | window | n | win | gross bps | net bps | t | p(one-sided) | total % | max DD % | Sharpe | buy-hold % | random-entry p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fit | 2021-06-17..2025-04-13 | 12 | 0.500 | 71.46 | -88.54 | -0.24 | 0.5932 | -18.02 | -46.89 | -0.04 | 226.47 | 0.5917 |
| holdout | 2025-04-13..2026-12-03 | 5 | 0.000 | -730.89 | -890.89 | -3.02 | 0.9805 | -37.62 | -40.65 | -1.36 | -45.08 | 0.9579 |

## Holdout cost rows for the primary (PF2x = pass/fail hurdle; others sensitivity only)
| row | RT bps | net bps | t |
|---|---|---|---|
| PF | 160.00 | -890.89 | -3.02 |
| PF2x | 320.00 | -1050.89 | -3.57 |
| S_FLOOR70 | 70.00 | -800.89 | -2.72 |
| S_KT1_maker | 80.00 | -810.89 | -2.75 |
| S_KT1_mixed | 120.00 | -850.89 | -2.89 |
| S_BA4 | 4.00 | -734.89 | -2.49 |
| S_BA14 | 18.00 | -748.89 | -2.54 |
| S_OKXUS_70 | 70.00 | -800.89 | -2.72 |
| S_BITSTAMP_80 | 80.00 | -810.89 | -2.75 |
| S_CBA_intro | 180.00 | -910.89 | -3.09 |
| S_BCONV | not measured | not measured | not measured |

## All variants (holdout, PF)
| variant | asset | fit n | fit gross t-basis gross bps | holdout n | holdout net bps | holdout t | within-item Holm p |
|---|---|---|---|---|---|---|---|
| BTC_H7 | BTC | 24 | -340.08 | 9 | -124.72 | -0.39 | 1.0000 |
| BTC_H30 | BTC | 19 | -298.05 | 7 | -355.48 | -0.55 | 1.0000 |
| BTC_H90 | BTC | 11 | -956.18 | 5 | 274.75 | 0.28 | 1.0000 |
| ETH_H7 | ETH | 24 | -504.84 | 9 | -240.71 | -0.80 | 1.0000 |
| ETH_H30 | ETH | 19 | -717.19 | 7 | -1157.67 | -1.68 | 1.0000 |
| ETH_H90 | ETH | 11 | -1360.25 | 5 | -388.14 | -0.39 | 1.0000 |
| SOL_H7 | SOL | 12 | 71.46 | 5 | -890.89 | -3.02 | 1.0000 |
| SOL_H30 | SOL | 11 | -261.01 | 3 | -2508.51 | -4.21 | 1.0000 |
| SOL_H90 | SOL | 6 | -1545.71 | 3 | -1502.64 | -0.79 | 1.0000 |

Walk-forward (year, expanding, inside fit, PF): mean net -650.69 bps over 6 trades.
Placebo: {"kind": "circular shift of entry/exit conditions", "shifts": 1000, "min_shift_bars": 30, "fit_p": 0.5844155844155844, "holdout_p": 0.9550102249488752}.
DSR 0.0061 (ok); PBO 0.561 (ok); n_trials 9.
Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": false, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}.

## Notes
Event = first day F<=24 after 7 consecutive days F>24; enter open D+1, hold H days, non-overlapping per variant. alternative.me value dated D used at D+1.


Exports: exports/trades_all_variants.csv (trade level), exports/holdout_daily_primary.csv. Data: data_source.md.

Pooled BTC/ETH/SOL (primary horizon, clustered by entry date): {"horizon_days": 7, "note": "BTC+ETH+SOL trades pooled, PF cost, SE clustered by entry date", "fit": {"n": 60, "clusters": 28, "net_bps": -486.69905874593576, "gross_bps": -323.67811288566986, "t_clustered": -1.9959982551824942}, "holdout": {"n": 23, "clusters": 9, "net_bps": -336.6684694405891, "gross_bps": -173.713196316416, "t_clustered": -1.12251661164069}}

## Final (batch Holm, 2026-12-03 23:33 MST)
Holm over 11 batch primaries: {"SOL_H7": {"p_one": 0.9804926621558292, "holm_p": 1.0}}. Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": false, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}. **Final verdict: FAIL**. final after batch Holm (G5). Insufficient sample (unproven): holdout n < 100.


## Write-up addendum (2026-12-03 23:53 MST (America/Denver))
Holdout numbers unchanged. No tested batch-07 rule, including this one, has a stop. This run is evidence on the draft spec (2958bbcc…), not the frozen 8c826062… form.
