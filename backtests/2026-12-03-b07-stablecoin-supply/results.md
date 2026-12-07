# B07 item 1: stablecoin supply growth regime (long-only, daily)

Folder: 2026-12-03-b07-stablecoin-supply. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md.

**Verdict: FAIL** (provisional until batch Holm (G5) is applied by 2026-12-03-b07-_batch/batch_holm.py). Primary = `USDC_BTC` (highest fit gross t).

## Primary, PF cost (pass/fail)
| segment | window | n | win | gross bps | net bps | t | p(one-sided) | total % | max DD % | Sharpe | buy-hold % | random-entry p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fit | 2019-09-19..2024-10-04 | 80 | 0.438 | 329.86 | 164.91 | 1.39 | 0.0837 | 145.91 | -44.07 | 0.65 | 498.11 | 0.0447 |
| holdout | 2024-10-04..2026-12-03 | 28 | 0.107 | -53.33 | -218.29 | -1.73 | 0.9524 | -48.66 | -61.37 | -1.06 | -5.21 | 0.7090 |

## Holdout cost rows for the primary (PF2x = pass/fail hurdle; others sensitivity only)
| row | RT bps | net bps | t |
|---|---|---|---|
| PF | 164.96 | -218.29 | -1.73 |
| PF2x | 329.91 | -383.24 | -3.04 |
| S_FLOOR70 | 70.00 | -123.33 | -0.98 |
| S_KT1_maker | 80.00 | -133.33 | -1.06 |
| S_KT1_mixed | 124.96 | -178.29 | -1.41 |
| S_BA4 | 4.00 | -57.33 | -0.45 |
| S_BA14 | 14.00 | -67.33 | -0.53 |
| S_OKXUS_70 | 70.00 | -123.33 | -0.98 |
| S_BITSTAMP_80 | 80.00 | -133.33 | -1.06 |
| S_CBA_intro | 181.52 | -234.84 | -1.86 |
| S_BCONV | not measured | not measured | not measured |

## All variants (holdout, PF)
| variant | asset | fit n | fit gross t-basis gross bps | holdout n | holdout net bps | holdout t | within-item Holm p |
|---|---|---|---|---|---|---|---|
| total_BTC | BTC | 81 | 308.34 | 33 | -10.93 | -0.09 | 1.0000 |
| total_ETH | ETH | 81 | 416.53 | 33 | 106.26 | 0.60 | 1.0000 |
| total_SOL | SOL | 53 | 305.71 | 20 | -25.65 | -0.17 | 1.0000 |
| USDT_BTC | BTC | 86 | 358.87 | 26 | 63.82 | 0.47 | 1.0000 |
| USDT_ETH | ETH | 86 | 346.93 | 26 | 87.50 | 0.38 | 1.0000 |
| USDT_SOL | SOL | 47 | -24.11 | 17 | -100.72 | -0.43 | 1.0000 |
| USDC_BTC | BTC | 80 | 329.86 | 28 | -218.29 | -1.73 | 1.0000 |
| USDC_ETH | ETH | 80 | 460.10 | 28 | -172.74 | -0.95 | 1.0000 |
| USDC_SOL | SOL | 58 | 263.24 | 19 | -210.19 | -1.30 | 1.0000 |

Walk-forward (year, expanding, inside fit, PF): mean net 79.46 bps over 69 trades.
Placebo: {"kind": "circular shift of entry/exit conditions", "shifts": 1000, "min_shift_bars": 30, "fit_p": 0.03196803196803197, "holdout_p": 0.7512487512487512}.
DSR 0.0093 (ok); PBO 0.628 (ok); n_trials 9.
Gates: {"G1_fit_permutation": true, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}.

## Notes
Signal S_D = 7-day % change of DefiLlama circulating USD supply, used at open D+2; entry top tercile of trailing 365 S, exit below trailing median or 14 days. Coinbase daily opens (00:00 UTC). Open position at data end dropped. SOL/alts pass/fail cost is 160 bps fee-only, a lower bound (Kraken spread and slippage not measured); a PASS would be BLOCKED.


Exports: exports/trades_all_variants.csv (trade level), exports/holdout_daily_primary.csv. Data: data_source.md.

## Final (batch Holm, 2026-12-03 23:33 MST)
Holm over 11 batch primaries: {"USDC_BTC": {"p_one": 0.9523996485718347, "holm_p": 1.0}}. Gates: {"G1_fit_permutation": true, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}. **Final verdict: FAIL**. final after batch Holm (G5). Insufficient sample (unproven): holdout n < 100.

## Write-up addendum (2026-12-03 23:53 MST (America/Denver))
Holdout numbers are unchanged (not recosted). The earlier “70 floor” wording for SOL is not used. SOL/alts pass/fail cost on this spent holdout remains 160 bps fee-only, a lower bound. A short-session Kraken SOL/USD book was measured afterwards: implied PF 166.924 bps from 12 Depth(500) snaps at 23:47–23:48 MST (p90 spread 2.94933, p90 slip/side 1.98734, all-in 6.92402); depth10_log Kraken SOL n=6 pre-restart spreads, p90 2.21485 bps (no slippage in the log). Sample is thin. No stop was on this rule. F2 is SHELVED (Amendment 3, sha256 c83e166b…451c). This test is evidence on the draft spec (2958bbcc…), not the frozen 8c826062… item-1 rule. Item-1 trial log sha256 be3a0512…9396.
