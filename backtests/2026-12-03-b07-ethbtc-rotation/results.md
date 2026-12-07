# B07 item 10: ETH/BTC-style rotation, weekly (primary ETH_20_100)

**Verdict: FAIL** (provisional until batch Holm). Primary `ETH_20_100` = highest fit gross t of weekly excess.

| segment | weeks | switches | strat net bps/wk | excess net bps/wk | excess t | total % | max DD % | Sharpe | BTC buy-hold % |
|---|---|---|---|---|---|---|---|---|---|
| fit | 374 | 72 | 226.48 | 25.21 | 0.88 | 19536.09 | -88.86 | 1.23 | 5871.20 |
| holdout | 161 | 28 | 23.14 | -19.21 | -0.78 | 1.96 | -65.38 | 0.25 | 74.02 |

Placebo (circular shift) p fit 0.0050, holdout 0.4316; shuffled-signal p fit 0.0040, holdout 0.4086. Walk-forward mean excess 18.490801777404478 bps/wk (7 years). DSR 0.06948071559610397 (ok), PBO 0.4857142857142857 (ok; CSCV S=8 on 4 variants).
Holdout cost rows (weekly excess): {"S_FLOOR70": {"rt_bps": 70.0, "net_excess_bps": -3.81306257357187, "t": -0.15929877330571637}, "S_KT1_maker": {"rt_bps": 80.0, "net_excess_bps": -5.4552873314991635, "t": -0.2272461875705015}, "S_KT1_mixed": {"rt_bps": 124.95641038761478, "net_excess_bps": -12.83814034810723, "t": -0.5269815941833115}, "S_BA4": {"rt_bps": 4.0, "net_excess_bps": 7.025620828748246, "t": 0.29809833785684337}, "S_BA14": {"rt_bps": 14.0, "net_excess_bps": 5.383396070820961, "t": 0.2279777112915966}, "S_OKXUS_70": {"rt_bps": 70.0, "net_excess_bps": -3.81306257357187, "t": -0.15929877330571637}, "S_BITSTAMP_80": {"rt_bps": 80.0, "net_excess_bps": -5.4552873314991635, "t": -0.2272461875705015}, "S_CBA_intro": {"rt_bps": 181.51556274182792, "net_excess_bps": -22.126424376454278, "t": -0.8884222189534479}, "S_BCONV": {"rt_bps": null, "net_excess_bps": null, "t": null}, "PF2x": {"rt_bps": 327.55236465066463, "net_excess_bps": -46.108949542775775, "t": -1.723229389014097}}
Gates: {"G1_fit_permutation": true, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": null}

All variants: see results.json rows. Trade-level weekly series: exports/weeks_all_variants.csv. n (switches) cannot reach 100: fails G3 on sample size.

## Final (batch Holm, 2026-12-03 23:33 MST)
Holm over 11 batch primaries: {"ETH_20_100": {"p_one": 0.7808825212470699, "holm_p": 1.0}}. Gates: {"G1_fit_permutation": true, "G2_walk_forward_net_mean_gt0": true, "G3_holdout_bar_PF": false, "G4_holdout_bar_PF2x": false, "G5_batch_holm": false}. **Final verdict: FAIL**. final after batch Holm (G5). Insufficient sample (unproven): holdout n < 100.


## Write-up addendum (2026-12-03 23:53 MST (America/Denver))
Holdout numbers unchanged. No tested batch-07 rule, including this one, has a stop. This run is evidence on the draft spec (2958bbcc…), not the frozen 8c826062… form.
