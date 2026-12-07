# B07 item 13: Solana DEX volume regime (long SOL, 7-day hold)

Folder: 2026-12-03-b07-sol-dex-volume. Plan: test_plan.md (sha256 in PREREG-LOG.md). Common rules: 2026-12-03-b07-_batch/test_plan-COMMON.md.

**Verdict: FAIL** (provisional until batch Holm (G5) is applied by 2026-12-03-b07-_batch/batch_holm.py). Primary = `solana_dexvol_7d` (highest fit gross t).

## Primary, PF cost (pass/fail)
| segment | window | n | win | gross bps | net bps | t | p(one-sided) | total % | max DD % | Sharpe | buy-hold % | random-entry p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fit | 2022-06-22..2025-08-02 | 67 | 0.493 | 418.83 | 258.83 | 1.16 | 0.1243 | 87.52 | -75.86 | 0.64 | 346.94 | 0.0829 |
| holdout | 2025-08-02..2026-12-03 | 29 | 0.379 | -83.32 | -243.32 | -1.23 | 0.8847 | -58.48 | -77.00 | -1.14 | -55.53 | 0.5054 |

## Holdout cost rows for the primary (PF2x = pass/fail hurdle; others sensitivity only)
| row | RT bps | net bps | t |
|---|---|---|---|
| PF | 160.00 | -243.32 | -1.23 |
| PF2x | 320.00 | -403.32 | -2.03 |
| S_FLOOR70 | 70.00 | -153.32 | -0.77 |
| S_KT1_maker | 80.00 | -163.32 | -0.82 |
| S_KT1_mixed | 120.00 | -203.32 | -1.02 |
| S_BA4 | 4.00 | -87.32 | -0.44 |
| S_BA14 | 18.00 | -101.32 | -0.51 |
| S_OKXUS_70 | 70.00 | -153.32 | -0.77 |
| S_BITSTAMP_80 | 80.00 | -163.32 | -0.82 |
| S_CBA_intro | 180.00 | -263.32 | -1.33 |
| S_BCONV | not measured | not measured | not measured |

## All variants (holdout, PF)
| variant | asset | fit n | fit gross t-basis gross bps | holdout n | holdout net bps | holdout t | within-item Holm p |
|---|---|---|---|---|---|---|---|
| solana_dexvol_7d | SOL | 67 | 418.83 | 29 | -243.32 | -1.23 | 0.8847 |

Walk-forward (year, expanding, inside fit, PF): mean net 416.68 bps over 55 trades.
Placebo: {"kind": "circular shift of entry/exit conditions", "shifts": 1000, "min_shift_bars": 30, "fit_p": 0.03196803196803197, "holdout_p": 0.5054945054945055}.
DSR not measured (fewer than 2 trial Sharpes); PBO not measured (fewer than 3 variants); n_trials 1.
Gates: {"G1_fit_permutation": true, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}.

## Notes
C_D = 7-day sum of Solana DEX volume vs prior 7 days; entry top tercile of trailing 180 C, used at open D+2; hold 7 days; re-entry after exit. SOL/alts pass/fail cost is 160 bps fee-only, a lower bound (Kraken spread and slippage not measured); a PASS would be BLOCKED. Pump.fun graduation: not measured (Dune key).


Exports: exports/trades_all_variants.csv (trade level), exports/holdout_daily_primary.csv. Data: data_source.md.

Ethereum-volume placebo on SOL: {"note": "same rule driven by Ethereum DEX volume, traded on SOL, same split dates (reported, not a variant)", "fit": {"n": 72, "mean_gross_bps": 131.11400787097338, "mean_net_bps": -28.88599212902675, "t": -0.1684890055074765, "rand_p": 0.626937306269373}, "holdout": {"n": 29, "mean_gross_bps": -128.7725419685079, "mean_net_bps": -288.772541968508, "t": -1.5093890401174563, "rand_p": 0.6134386561343865}}

## Final (batch Holm, 2026-12-03 23:33 MST)
Holm over 11 batch primaries: {"solana_dexvol_7d": {"p_one": 0.8846996656458785, "holm_p": 1.0}}. Gates: {"G1_fit_permutation": true, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}. **Final verdict: FAIL**. final after batch Holm (G5). Insufficient sample (unproven): holdout n < 100.

## Write-up addendum (2026-12-03 23:53 MST (America/Denver))
Holdout numbers are unchanged (not recosted). The earlier “70 floor” wording for SOL is not used. SOL/alts pass/fail cost on this spent holdout remains 160 bps fee-only, a lower bound. Kraken SOL/USD book (short session): implied PF 166.924 bps (12 Depth snaps); depth10_log n=6 spread p90 2.21485 bps. Sample is thin. No stop was on this rule. Evidence on the draft spec (2958bbcc…), not the frozen 8c826062… form.
