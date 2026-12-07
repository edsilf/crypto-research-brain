# B07 item 3: cross-sectional momentum, long-only top quintile, weekly, Coinbase USD top-20 by 30d quote volume (co-primaries J/K=(1,1),(2,2))

**Verdict: FAIL** (by co-primary {'J1K1': 'FAIL', 'J2K2': 'FAIL'}; provisional until batch Holm).

| co-primary | segment | weeks | entries | strat net bps/wk | EW bench net bps/wk | excess net bps/wk | excess t | strat total % | max DD % | Sharpe | random-quintile p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| J1K1 | fit | 242 | 719 | 47.33 | 117.11 | -69.77 | -1.45 | -75.58 | -98.82 | 0.23 | 0.0995 |
| J1K1 | holdout | 104 | 314 | -144.57 | -91.70 | -52.87 | -0.80 | -90.07 | -94.70 | -0.83 | 0.1244 |
| J2K2 | fit | 242 | 724 | 86.29 | 117.11 | -30.82 | -0.83 | -10.23 | -96.87 | 0.45 | 0.1990 |
| J2K2 | holdout | 104 | 332 | -171.30 | -91.70 | -79.60 | -1.62 | -92.00 | -93.99 | -1.04 | 0.8209 |

Holdout cost rows (weekly excess): {"J1K1": {"PF2x": {"rt_bps": 320.0, "net_excess_bps": -162.00601961140757, "t": -2.443325411953128}, "S_FLOOR70": {"rt_bps": 70.0, "net_excess_bps": 8.51874543802592, "t": 0.12973144495754138}, "S_KT1_maker": {"rt_bps": 80.0, "net_excess_bps": 1.697754836048583, "t": 0.025847829730497682}, "S_KT1_mixed": {"rt_bps": 120.0, "net_excess_bps": -25.586207571860736, "t": -0.38907400244824025}, "S_BA4": {"rt_bps": 4.0, "net_excess_bps": 53.53728341107634, "t": 0.8166168682459283}, "S_BA14": {"rt_bps": 18.0, "net_excess_bps": 43.98789656830807, "t": 0.6707540831933042}, "S_OKXUS_70": {"rt_bps": 70.0, "net_excess_bps": 8.51874543802592, "t": 0.12973144495754138}, "S_BITSTAMP_80": {"rt_bps": 80.0, "net_excess_bps": 1.697754836048583, "t": 0.025847829730497682}, "S_CBA_intro": {"rt_bps": 180.0, "net_excess_bps": -66.51215118372478, "t": -1.0093029664577113}, "S_BCONV": {"rt_bps": null, "net_excess_bps": null, "t": null, "note": "not measured for alts"}}, "J2K2": {"PF2x": {"rt_bps": 320.0, "net_excess_bps": -131.78582865767285, "t": -2.684446796254573}, "S_FLOOR70": {"rt_bps": 70.0, "net_excess_bps": -50.23818340156994, "t": -1.0262401977316997}, "S_KT1_maker": {"rt_bps": 80.0, "net_excess_bps": -53.500089211814064, "t": -1.0927970857739924}, "S_KT1_mixed": {"rt_bps": 120.0, "net_excess_bps": -66.54771245279052, "t": -1.3588824649192437}, "S_BA4": {"rt_bps": 4.0, "net_excess_bps": -28.709605053958796, "t": -0.5866791934418212}, "S_BA14": {"rt_bps": 18.0, "net_excess_bps": -33.27627318830054, "t": -0.6799553263265764}, "S_OKXUS_70": {"rt_bps": 70.0, "net_excess_bps": -50.23818340156994, "t": -1.0262401977316997}, "S_BITSTAMP_80": {"rt_bps": 80.0, "net_excess_bps": -53.500089211814064, "t": -1.0927970857739924}, "S_CBA_intro": {"rt_bps": 180.0, "net_excess_bps": -86.11914731425523, "t": -1.7575038371419143}, "S_BCONV": {"rt_bps": null, "net_excess_bps": null, "t": null, "note": "not measured for alts"}}}

Gates: {"J1K1": {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": false, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}, "J2K2": {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": false, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}}
PBO 0.02857142857142857 (ok; CSCV S=8 over 16 variants incl. phases and reversal). DSR J1K1 0.016738584711835924, J2K2 0.0018270552073816337.

## Secondary (reported, not primary): reversal and 7-phase sensitivity (net excess bps/wk, t)
- REV_J1K1: fit -137.4442709453634 (t -4.084099013814399); holdout -161.70671016466616 (t -3.1009087772910044)
- J1K1_phase0: fit -67.02044648298795 (t -1.4468405901284715); holdout 3.1768719041510063 (t 0.0451729775823258)
- J1K1_phase1: fit -96.18185394998834 (t -2.288428616443697); holdout 5.3456901724508645 (t 0.08515258368013826)
- J1K1_phase2: fit -105.35823621994116 (t -2.5919163373013707); holdout -2.861055417098857 (t -0.04303571307744416)
- J1K1_phase3: fit -131.1498623514433 (t -3.289783723568753); holdout 33.34138420989631 (t 0.4983376088156341)
- J1K1_phase4: fit -62.570057678161064 (t -1.4238873623041866); holdout -26.042889150391847 (t -0.4690074656969966)
- J1K1_phase5: fit -103.49132369116268 (t -2.282408543770368); holdout -90.96972861537931 (t -1.6826872489358904)
- REV_J2K2: fit -74.31146920447073 (t -2.7583639705387406); holdout -61.959598024248635 (t -1.4586988269856629)
- J2K2_phase0: fit -22.00985219330859 (t -0.5931076752874644); holdout -40.147688957018296 (t -0.7874772743948768)
- J2K2_phase1: fit -13.244182762758735 (t -0.3776515713289842); holdout -92.83605330094717 (t -1.8632912328828748)
- J2K2_phase2: fit -9.515513115812341 (t -0.26858652744788436); holdout -50.35501451365025 (t -0.9711914297494899)
- J2K2_phase3: fit -28.829408942179125 (t -0.8037530048613875); holdout -2.6491292052866156 (t -0.045057395157933465)
- J2K2_phase4: fit 20.451909595570182 (t 0.45784587464725857); holdout -12.207666811725204 (t -0.2387285743628784)
- J2K2_phase5: fit 29.623445731235122 (t 0.6944084641698293); holdout -47.15304465893097 (t -0.9290440209775962)

Universe: 483 Coinbase USD products after exclusions (12 excluded: stablecoins/wrapped by plan list, plus pegged-USD by median 0.97-1.03 and CV<2%). Weeks with <10 eligible names are skipped. Exports: exports/weeks_*.csv (weekly series with picks).

## Final (batch Holm, 2026-12-03 23:33 MST)
Holm over 11 batch primaries: {"J1K1": {"p_one": 0.7880528386652915, "holm_p": 1.0}, "J2K2": {"p_one": 0.9463591771368706, "holm_p": 1.0}}. Gates: {"J1K1": {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": false, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}, "J2K2": {"G1_fit_permutation": false, "G2_walk_forward_net_mean_gt0": false, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}}. **Final verdict: FAIL**. final after batch Holm (G5).

## Write-up addendum (2026-12-03 23:53 MST (America/Denver))
Holdout trades and net statistics are unchanged. Second computation on existing outputs (primaries not re-selected), 2026-12-03 23:46 MST: random-quintile N=10,000 and PBO S=16 (the run used 200 draws and S=8). J1K1 holdout rand_p = 0.11898810118988101 (was 0.12437810945273632). J2K2 holdout rand_p = 0.8306169383061693 (was 0.8208955223880597). PBO S=16 = 0.046775446775446775. The S=8 check is still 0.02857142857142857; Overseer 2 called that S=8 figure unverified. S=16 is the plan-count figure and is still not a pass. File: `recompute_plan_counts.json`. This test is evidence on the draft spec (2958bbcc…, Coinbase USD top 20), not the frozen 8c826062… Binance.US-listed universe. S_BA14 is 18 bps on the whole book; t is on weekly excess. No stop.
