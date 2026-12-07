# B07 item 11: rebound after liquidation-style hours (price/volume proxy, 24h hold)

Folder: 2026-12-03-b07-liquidation-proxy. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md.

**Verdict: FAIL, and DISALLOWED as a buy/primary (no stop)** (provisional until batch Holm (G5) is applied by 2026-12-03-b07-_batch/batch_holm.py). Primary = `SOL_liq_proxy_24h` (highest fit gross t).

## Primary, PF cost (pass/fail)
| segment | window | n | win | gross bps | net bps | t | p(one-sided) | total % | max DD % | Sharpe | buy-hold % | random-entry p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fit | 2021-08-30..2025-05-06 | 116 | 0.414 | 22.65 | -137.35 | -2.16 | 0.9836 | -85.04 | -87.16 | -1.12 | 46.55 | 0.4559 |
| holdout | 2025-05-06..2026-12-03 | 72 | 0.264 | -35.37 | -195.37 | -4.29 | 1.0000 | -76.90 | -78.09 | -3.20 | -51.68 | 0.7560 |

## Holdout cost rows for the primary (PF2x = pass/fail hurdle; others sensitivity only)
| row | RT bps | net bps | t |
|---|---|---|---|
| PF | 160.00 | -195.37 | -4.29 |
| PF2x | 320.00 | -355.37 | -7.80 |
| S_FLOOR70 | 70.00 | -105.37 | -2.31 |
| S_KT1_maker | 80.00 | -115.37 | -2.53 |
| S_KT1_mixed | 120.00 | -155.37 | -3.41 |
| S_BA4 | 4.00 | -39.37 | -0.86 |
| S_BA14 | 18.00 | -53.37 | -1.17 |
| S_OKXUS_70 | 70.00 | -105.37 | -2.31 |
| S_BITSTAMP_80 | 80.00 | -115.37 | -2.53 |
| S_CBA_intro | 180.00 | -215.37 | -4.72 |
| S_BCONV | not measured | not measured | not measured |

## All variants (holdout, PF)
| variant | asset | fit n | fit gross t-basis gross bps | holdout n | holdout net bps | holdout t | within-item Holm p |
|---|---|---|---|---|---|---|---|
| BTC_liq_proxy_24h | BTC | 270 | -4.49 | 118 | -183.51 | -7.35 | 1.0000 |
| ETH_liq_proxy_24h | ETH | 251 | -17.19 | 126 | -207.58 | -6.20 | 1.0000 |
| SOL_liq_proxy_24h | SOL | 116 | 22.65 | 72 | -195.37 | -4.29 | 1.0000 |

Walk-forward (year, expanding, inside fit, PF): mean net -159.98 bps over 122 trades.
Placebo: {"kind": "circular shift of entry/exit conditions", "shifts": 300, "min_shift_bars": 720, "fit_p": 0.43521594684385384, "holdout_p": 0.760797342192691}.
DSR 0.0000 (ok); PBO 0.062 (ok); n_trials 3.
Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": false, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}.

## Notes
Trigger: 1h return <= trailing 2160-bar 1st percentile (prior bars only) AND volume >= 3x prior-24-bar median; long next open, exit +24 bars; non-overlapping. Empty Coinbase hours filled flat (volume 0). Proxy only: no liquidation data.


Exports: exports/trades_all_variants.csv (trade level), exports/holdout_daily_primary.csv. Data: data_source.md.

Pooled BTC/ETH/SOL: {"fit": {"n": 637, "net_bps": -167.67586686536993, "gross_bps": -4.55213794122313, "t": -7.703695709426424}, "holdout": {"n": 316, "net_bps": -195.80838562886137, "gross_bps": -32.922478467839774, "t": -10.164022807461418}}

## Final (batch Holm, 2026-12-03 23:33 MST)
Holm over 11 batch primaries: {"SOL_liq_proxy_24h": {"p_one": 0.9999718798924033, "holm_p": 1.0}}. Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": false, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}. **Final verdict: FAIL, and DISALLOWED as a buy/primary (no stop).** final after batch Holm (G5). Insufficient sample (unproven): holdout n < 100.

## Write-up addendum (2026-12-03 23:53 MST (America/Denver))
Item 11 is **DISALLOWED** as a buy rule or money primary because it has no stop. Holdout numbers are unchanged and are not a candidate for paper or live use. No tested batch-07 rule has a stop. This run is evidence on the draft spec (2958bbcc…), not the frozen 8c826062… form (event study / not tradable / stop required).
