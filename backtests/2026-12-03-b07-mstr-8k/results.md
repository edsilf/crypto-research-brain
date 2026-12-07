# B07 item 9: Strategy (MSTR) Monday BTC-purchase 8-K, long BTC (event study + rule)

Folder: 2026-12-03-b07-mstr-8k. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md.

**Verdict: FAIL** (provisional until batch Holm (G5) is applied by 2026-12-03-b07-_batch/batch_holm.py). Primary = `event_24h` (highest fit gross t).

## Primary, PF cost (pass/fail)
| segment | window | n | win | gross bps | net bps | t | p(one-sided) | total % | max DD % | Sharpe | buy-hold % | random-entry p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fit | 2021-03-01..2025-03-12 | 23 | 0.435 | 45.84 | -119.11 | -1.22 | 0.8826 | -25.91 | -32.09 | -0.69 | 73.45 | 0.4326 |
| holdout | 2025-03-12..2026-12-03 | 68 | 0.147 | -13.16 | -178.12 | -7.44 | 1.0000 | -70.74 | -71.10 | -4.89 | -35.88 | 0.4611 |

## Holdout cost rows for the primary (PF2x = pass/fail hurdle; others sensitivity only)
| row | RT bps | net bps | t |
|---|---|---|---|
| PF | 164.96 | -178.12 | -7.44 |
| PF2x | 329.91 | -343.07 | -14.34 |
| S_FLOOR70 | 70.00 | -83.16 | -3.48 |
| S_KT1_maker | 80.00 | -93.16 | -3.89 |
| S_KT1_mixed | 124.96 | -138.12 | -5.77 |
| S_BA4 | 4.00 | -17.16 | -0.72 |
| S_BA14 | 14.00 | -27.16 | -1.14 |
| S_OKXUS_70 | 70.00 | -83.16 | -3.48 |
| S_BITSTAMP_80 | 80.00 | -93.16 | -3.89 |
| S_CBA_intro | 181.52 | -194.67 | -8.14 |
| S_BCONV | not measured | not measured | not measured |

## All variants (holdout, PF)
| variant | asset | fit n | fit gross t-basis gross bps | holdout n | holdout net bps | holdout t | within-item Holm p |
|---|---|---|---|---|---|---|---|
| event_1h | BTC | 23 | 7.43 | 68 | -154.60 | -17.40 | 1.0000 |
| event_24h | BTC | 23 | 45.84 | 68 | -178.12 | -7.44 | 1.0000 |
| event_72h | BTC | 23 | 216.56 | 68 | -166.48 | -3.38 | 1.0000 |

Walk-forward (year, expanding, inside fit, PF): mean net 12.90 bps over 19 trades.
Placebo: not applicable.
DSR 0.0000 (ok); PBO 0.025 (ok); n_trials 3.
Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}.

## Notes
Purchase-8-K Mondays: 91 (first 2021-03-01), control Mondays 210. Entry first hourly open >= max(Mon 09:00 ET, EDGAR acceptance). Event study (Welch, one-sided, Holm over 3 windows): {"1h": {"n_event": 91, "n_control": 210, "event_mean_bps": 9.619159201716757, "control_mean_bps": 7.302552737358713, "diff_bps": 2.3166064643580446, "welch_t": 0.18531028077504264, "p_one": 0.426618330543845, "holm_p": 1.0}, "24h": {"n_event": 91, "n_control": 210, "event_mean_bps": 1.7536004182715517, "control_mean_bps": 27.312971092563256, "diff_bps": -25.559370674291703, "welch_t": -0.6543039907327399, "p_one": 0.743184848966012, "holm_p": 1.0}, "72h": {"n_event": 91, "n_control": 210, "event_mean_bps": 53.59961960767486, "control_mean_bps": 31.48122450183349, "diff_bps": 22.118395105841373, "welch_t": 0.3526221476196351, "p_one": 0.3623895501478887, "holm_p": 1.0}}. Trading rule primary fixed at 24h by plan.


Exports: exports/trades_all_variants.csv (trade level), exports/holdout_daily_primary.csv. Data: data_source.md.

## Final (batch Holm, 2026-12-03 23:33 MST)
Holm over 11 batch primaries: {"event_24h": {"p_one": 0.9999999998795048, "holm_p": 1.0}}. Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}. **Final verdict: FAIL**. final after batch Holm (G5). Insufficient sample (unproven): holdout n < 100.

## Write-up addendum (2026-12-03 23:53 MST (America/Denver))
The split used was COMMON calendar 70/30 of the eligible window, which produced **23 fit events and 68 holdout events**, not a 70/30 split of the 91 events (~64 / 27). Amendment 2 (`test_plan-amendment-20261203-2348-CALENDAR-SPLIT.md`, sha256 2b7daacf…ca60) aligns the item plan to that calendar split. The holdout is spent and is not re-cut. No stop was on the trading-rule form. Evidence on the draft spec (2958bbcc…).
