# B07 item 12: Hash Ribbons recovery buy, 90-day hold (descriptive)

Folder: 2026-12-03-b07-hash-ribbons. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md.

**Verdict: FAIL** (provisional until batch Holm (G5) is applied by 2026-12-03-b07-_batch/batch_holm.py). Primary = `ribbon_H90` (highest fit gross t).

## Primary, PF cost (pass/fail)
| segment | window | n | win | gross bps | net bps | t | p(one-sided) | total % | max DD % | Sharpe | buy-hold % | random-entry p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fit | 2015-07-20..2023-07-05 | 9 | 0.667 | 3245.28 | 3080.32 | 1.66 | 0.0673 | 476.27 | -55.24 | 0.77 | 10970.20 | 0.3670 |
| holdout | 2023-07-05..2026-12-03 | 8 | 0.250 | -437.10 | -602.05 | -0.70 | 0.7455 | -49.54 | -63.00 | -0.41 | 92.98 | 0.9535 |

## Holdout cost rows for the primary (PF2x = pass/fail hurdle; others sensitivity only)
| row | RT bps | net bps | t |
|---|---|---|---|
| PF | 164.96 | -602.05 | -0.70 |
| PF2x | 329.91 | -767.01 | -0.89 |
| S_FLOOR70 | 70.00 | -507.10 | -0.59 |
| S_KT1_maker | 80.00 | -517.10 | -0.60 |
| S_KT1_mixed | 124.96 | -562.05 | -0.65 |
| S_BA4 | 4.00 | -441.10 | -0.51 |
| S_BA14 | 14.00 | -451.10 | -0.52 |
| S_OKXUS_70 | 70.00 | -507.10 | -0.59 |
| S_BITSTAMP_80 | 80.00 | -517.10 | -0.60 |
| S_CBA_intro | 181.52 | -618.61 | -0.71 |
| S_BCONV | not measured | not measured | not measured |

## All variants (holdout, PF)
| variant | asset | fit n | fit gross t-basis gross bps | holdout n | holdout net bps | holdout t | within-item Holm p |
|---|---|---|---|---|---|---|---|
| ribbon_H90 | BTC | 9 | 3245.28 | 8 | -602.05 | -0.70 | 0.7455 |

Walk-forward (year, expanding, inside fit, PF): mean net 3888.34 bps over 6 trades.
Placebo: {"kind": "circular shift of entry/exit conditions", "shifts": 1000, "min_shift_bars": 30, "fit_p": 0.3086913086913087, "holdout_p": 0.9240759240759241}.
DSR not measured (fewer than 2 trial Sharpes); PBO not measured (fewer than 3 variants); n_trials 1.
Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}.

## Notes
MA30/MA60 of mempool.space daily avgHashrate (forward-filled gaps); signal day = MA30 crosses back to >= MA60; enter open D+2, hold 90d, non-overlapping. Signals before Coinbase price start (2015-07-20): 13, not measured (no price). Descriptive per spec: n cannot reach 100.


Exports: exports/trades_all_variants.csv (trade level), exports/holdout_daily_primary.csv. Data: data_source.md.

## Final (batch Holm, 2026-12-03 23:33 MST)
Holm over 11 batch primaries: {"ribbon_H90": {"p_one": 0.7454522939528433, "holm_p": 1.0}}. Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}. **Final verdict: FAIL**. final after batch Holm (G5). Insufficient sample (unproven): holdout n < 100.


## Write-up addendum (2026-12-03 23:53 MST (America/Denver))
Holdout numbers unchanged. No tested batch-07 rule, including this one, has a stop. This run is evidence on the draft spec (2958bbcc…), not the frozen 8c826062… form.
