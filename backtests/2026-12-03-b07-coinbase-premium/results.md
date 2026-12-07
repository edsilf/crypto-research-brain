# B07 item 2: Coinbase premium regime filter (Coinbase vs OKX BTC-USDT; long-only BTC)

Folder: 2026-12-03-b07-coinbase-premium. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md.

**Verdict: FAIL, and CONTEXT ONLY** (OKX global BTC-USDT is not an allowed venue). Primary = `A_W7` (highest fit gross t). Numbers below are the draft-spec run; they are not a venue-valid money result.

## Primary, PF cost (pass/fail)
| segment | window | n | win | gross bps | net bps | t | p(one-sided) | total % | max DD % | Sharpe | buy-hold % | random-entry p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fit | 2018-01-18..2024-04-04 | 39 | 0.333 | 728.78 | 563.82 | 0.98 | 0.1656 | 102.13 | -69.95 | 0.47 | 488.90 | 0.2196 |
| holdout | 2024-04-04..2026-12-03 | 17 | 0.235 | 220.91 | 55.95 | 0.24 | 0.4086 | 2.12 | -24.49 | 0.14 | -14.11 | 0.2687 |

## Holdout cost rows for the primary (PF2x = pass/fail hurdle; others sensitivity only)
| row | RT bps | net bps | t |
|---|---|---|---|
| PF | 164.96 | 55.95 | 0.24 |
| PF2x | 329.91 | -109.00 | -0.46 |
| S_FLOOR70 | 70.00 | 150.91 | 0.63 |
| S_KT1_maker | 80.00 | 140.91 | 0.59 |
| S_KT1_mixed | 124.96 | 95.95 | 0.40 |
| S_BA4 | 4.00 | 216.91 | 0.91 |
| S_BA14 | 14.00 | 206.91 | 0.87 |
| S_OKXUS_70 | 70.00 | 150.91 | 0.63 |
| S_BITSTAMP_80 | 80.00 | 140.91 | 0.59 |
| S_CBA_intro | 181.52 | 39.39 | 0.17 |
| S_BCONV | not measured | not measured | not measured |

## All variants (holdout, PF)
| variant | asset | fit n | fit gross t-basis gross bps | holdout n | holdout net bps | holdout t | within-item Holm p |
|---|---|---|---|---|---|---|---|
| A_W7 | BTC | 39 | 728.78 | 17 | 55.95 | 0.24 | 1.0000 |
| B_W7 | BTC | 6 | -838.12 | 7 | -861.83 | -1.73 | 1.0000 |
| A_W14 | BTC | 29 | 930.28 | 11 | -214.11 | -1.14 | 1.0000 |
| B_W14 | BTC | 4 | -1086.08 | 5 | -862.73 | -1.44 | 1.0000 |
| A_W30 | BTC | 24 | 1329.28 | 10 | -365.79 | -1.80 | 1.0000 |
| B_W30 | BTC | 2 | -1565.24 | 3 | -1095.03 | -1.07 | 1.0000 |

Walk-forward (year, expanding, inside fit, PF): mean net 834.56 bps over 27 trades.
Placebo: {"kind": "circular shift of entry/exit conditions", "shifts": 1000, "min_shift_bars": 30, "fit_p": 0.11588411588411589, "holdout_p": 0.24875124875124874}.
DSR 0.1188 (ok); PBO 0.259 (ok); n_trials 6.
Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}.

## Notes
P_D = Coinbase BTC-USD close / OKX BTC-USDT close - 1 (1Dutc bars, OKX confirmed bars only), W-day mean; Rule A long while Pbar>0 and close>SMA200; Rule B long while z(Pbar, 365d)<-2 and close<SMA200; positions from open D+1. CryptoQuant's index uses Binance; this is a Coinbase-vs-OKX premium, not identical. OKX history starts 2018-01-11.


Exports: exports/trades_all_variants.csv (trade level), exports/holdout_daily_primary.csv. Data: data_source.md.

## Final (batch Holm, 2026-12-03 23:33 MST)
Holm over 11 batch primaries: {"A_W7": {"p_one": 0.4085703056450318, "holm_p": 1.0}}. Gates: {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}. **Final verdict: FAIL, CONTEXT ONLY** (OKX global not an allowed venue). final after batch Holm (G5). Insufficient sample (unproven): holdout n < 100.

## Write-up addendum (2026-12-03 23:53 MST (America/Denver))
Item 2 is **context only**. The comparison venue was OKX global BTC-USDT (USDT-quoted), which is not on the allowlist. Holdout numbers are unchanged and are not a venue-valid pass/fail for a money test. A compliant retest needs Kraken BTC-USD on unseen data (this holdout is spent). Whether Binance.US may be a comparison venue waits on the Owner and is not used here. This run is evidence on the draft spec (2958bbcc…), not the frozen 8c826062… rule (Kraken or Binance.US, variant B dropped).
