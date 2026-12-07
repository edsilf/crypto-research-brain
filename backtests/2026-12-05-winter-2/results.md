# WINTER-2 results (BACKTEST ONLY)

PREREG c854a44bad08f0111050b6b3269c823d80ab7458d2df3d57ad1335be70384471; CODE-HASHES 67f5dcf0185de9e27f61c002714392fc4e9b470efc9fe8b98c04e89a21ca9ce1; DSR at N = 371 (raise-only); Holm m = 10. Labels: SCREEN. SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not. BLOCK A IS MIXED: 2022-01-01..2024-01-01 17:00 UTC was viewed by earlier studies; 2017-2021 is not known to be viewed, not verified; WINTER-CYCLE train results (same W = 200 rule as ideas A and D) were read before this prereg. The 70/30 split (2024-01-01 17:00 UTC) was moved to that instant at 14:16 MST on 2026-12-04, after ten-year lookback outcomes existed (round-2 Amendment 4); this set inherits it. DCA blocks are calendar months: A = 2017-01..2023-12, B = 2024-01..2026-11; the 2024-01-01 00:00 UTC M1 buy (17 h before SPLIT) is in Block B.

| variant | power (App. A) | Block A n | A mean | A t | B n | B mean | B t | verdict |
|---|---|---|---|---|---|---|---|---|
| W2-A-DCA-PHASE | OK-BY-COUNT | 784 | -0.01389 | -1.60 | 870 | -0.00089 | -0.08 | FAIL |
| W2-B-FIBGAP-13 | OK-BY-COUNT | 1836 | 0.00202 | 0.12 | 2038 | 0.00011 | 0.00 | FAIL |
| W2-B-FIBGAP-21 | OK-BY-COUNT | 1133 | -0.00990 | -0.47 | 1267 | 0.00952 | 0.42 | FAIL |
| W2-B-FIBGAP-34 | OK-BY-COUNT | 710 | 0.00349 | 0.15 | 771 | -0.01680 | -0.60 | FAIL |
| W2-B-FIBGAP-55 | OK-BY-COUNT | 435 | -0.01582 | -0.59 | 473 | 0.02088 | 0.69 | FAIL |
| W2-C-FW-STRONG | UNDERPOWERED-BY-COUNT | 102 | -0.00125 | -0.97 | 240 | -0.00143 | -1.39 | FAIL |
| W2-C-FW-PHI | UNDERPOWERED-BY-COUNT | 0 | not measured | not measured | 1 | -0.00656 | not measured | INSUFFICIENT SAMPLE (n < 100): no verdict on edge |
| W2-D-RANK-TOP3 | AT-RISK | 332 | 0.00025 | 0.18 | 261 | -0.00268 | -3.19 | FAIL |
| W2-D-RANK-TOP5 | AT-RISK | 298 | -0.00178 | -2.03 | 435 | -0.00231 | -3.49 | FAIL |
| W2-E-COMP-4h | UNDERPOWERED-BY-COUNT | 12 | -0.00125 | -1.09 | 22 | -0.00022 | -0.18 | INSUFFICIENT SAMPLE (n < 100): no verdict on edge |

DCA rows: unit = paired buy vs M1, mean = mean ln(P_M1 / P_X), t = month-cluster t; cost-invariant. Trading rows: mean net return on equity per trade on the Kraken pass/fail row, 14-day (1d) / 7-day (4h) cluster t.

## Gates per block

- W2-A-DCA-PHASE train: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr359>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.0000; notes: paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g
- W2-A-DCA-PHASE holdout: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr371>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.0867; notes: paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g
- W2-B-FIBGAP-13 train: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=True, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr359>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.0002; notes: paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g
- W2-B-FIBGAP-13 holdout: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=True, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr371>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.1429; notes: paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g
- W2-B-FIBGAP-21 train: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr359>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.0004; notes: paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g
- W2-B-FIBGAP-21 holdout: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=True, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr371>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.1091; notes: paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g
- W2-B-FIBGAP-34 train: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=True, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr359>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.0061; notes: paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g
- W2-B-FIBGAP-34 holdout: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr371>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.0179; notes: paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g
- W2-B-FIBGAP-55 train: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr359>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.0003; notes: paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g
- W2-B-FIBGAP-55 holdout: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=True, G4_holm10<0.05=True, G5_controls<=0.05=False, G6_dsr371>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 0.0300; DSR(N) 0.2560; notes: paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g
- W2-C-FW-STRONG train: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr359>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.0008; notes: none
- W2-C-FW-STRONG holdout: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr371>=0.95=False, G7_pbo<=0.5(group)=True, passed=False; Holm p 1.0000; DSR(N) 0.0000; notes: none
- W2-C-FW-PHI train: G1_n>=100=False, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr359>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) not measured; notes: INSUFFICIENT SAMPLE (n < 100): no verdict on edge
- W2-C-FW-PHI holdout: G1_n>=100=False, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr371>=0.95=False, G7_pbo<=0.5(group)=True, passed=False; Holm p 1.0000; DSR(N) 0.0000; notes: INSUFFICIENT SAMPLE (n < 100): no verdict on edge
- W2-D-RANK-TOP3 train: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr359>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 0.0899; DSR(N) 0.0148; notes: not robust to cost doubling
- W2-D-RANK-TOP3 holdout: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr371>=0.95=False, G7_pbo<=0.5(group)=True, passed=False; Holm p 1.0000; DSR(N) 0.0000; notes: none
- W2-D-RANK-TOP5 train: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr359>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 0.5305; DSR(N) 0.0000; notes: none
- W2-D-RANK-TOP5 holdout: G1_n>=100=True, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr371>=0.95=False, G7_pbo<=0.5(group)=True, passed=False; Holm p 1.0000; DSR(N) 0.0000; notes: none
- W2-E-COMP-4h train: G1_n>=100=False, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr359>=0.95=False, G7_pbo<=0.5(group)=False, passed=False; Holm p 1.0000; DSR(N) 0.0005; notes: INSUFFICIENT SAMPLE (n < 100): no verdict on edge
- W2-E-COMP-4h holdout: G1_n>=100=False, G2_t>3=False, G3_mean>0_pf_and_2x=False, G4_holm10<0.05=False, G5_controls<=0.05=False, G6_dsr371>=0.95=False, G7_pbo<=0.5(group)=True, passed=False; Holm p 0.6114; DSR(N) 0.0001; notes: INSUFFICIENT SAMPLE (n < 100): no verdict on edge; positive only on the maker sensitivity row (status unchanged)

## train: trade-level detail (pass/fail row), controls and books

- W2-A-DCA-PHASE: pairs 784, share g>0 0.3776, mean g -0.01389, median g 0.00000, t -1.60 (84 months), dropped 30; controls p {'random_day': 0.35064935064935066, 'phase_surrogate': 0.9250749250749251, 'shuffle': 0.07892107892107893}; book X ret on invested 2.1042 vs M1 2.2830 (delta -0.1788), X max DD -0.9114; BTC/ETH/SOL pairs 191 mean g -0.02470
- W2-B-FIBGAP-13: pairs 1836, share g>0 0.5180, mean g 0.00202, median g 0.00649, t 0.12 (84 months), dropped 70; controls p {'random_day_month': 0.6333666333666333, 'anchor_offset': 0.16783216783216784}; book X ret on invested 2.1355 vs M1 2.2796 (delta -0.1441), X max DD -0.9108; BTC/ETH/SOL pairs 448 mean g -0.01897
- W2-B-FIBGAP-21: pairs 1133, share g>0 0.4934, mean g -0.00990, median g 0.00000, t -0.47 (84 months), dropped 43; controls p {'random_day_month': 0.8831168831168831, 'anchor_offset': 0.7502497502497503}; book X ret on invested 2.1832 vs M1 2.2796 (delta -0.0964), X max DD -0.9109; BTC/ETH/SOL pairs 277 mean g -0.02775
- W2-B-FIBGAP-34: pairs 710, share g>0 0.5225, mean g 0.00349, median g 0.00568, t 0.15 (76 months), dropped 27; controls p {'random_day_month': 0.32367632367632365, 'anchor_offset': 0.24575424575424576}; book X ret on invested 2.3097 vs M1 2.3849 (delta -0.0751), X max DD -0.9144; BTC/ETH/SOL pairs 173 mean g -0.00912
- W2-B-FIBGAP-55: pairs 435, share g>0 0.5034, mean g -0.01582, median g 0.00164, t -0.59 (47 months), dropped 17; controls p {'random_day_month': 0.9370629370629371, 'anchor_offset': 0.7152847152847153}; book X ret on invested 2.5122 vs M1 2.7012 (delta -0.1890), X max DD -0.9157; BTC/ETH/SOL pairs 107 mean g -0.04020
- W2-C-FW-STRONG: trades 102, win 0.2255, mean -0.00125, t -0.97 (40 clusters), total return -0.1278, max DD -0.1969, Sharpe x sqrt(365) -0.34; 2x mean -0.00278; controls p {'phase_surrogate': 0.7772227772227772, 'random_entry': 0.7952047952047953, 'shuffle': 0.6183816183816184}; skips {'coin_open': 112, 'cooldown': 36, 'cap_skipped': 1, 'daily_stop_block': 1}; R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially
- W2-C-FW-PHI: trades 0, win not measured, mean not measured, t not measured (0 clusters), total return 0.0000, max DD 0.0000, Sharpe x sqrt(365) not measured; 2x mean not measured; controls p {'primary_placebo': 1.0, 'random_entry': 1.0, 'shuffle': 1.0, 'phase_surrogate': 1.0}; skips {}; R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially
- W2-D-RANK-TOP3: trades 332, win 0.2199, mean 0.00025, t 0.18 (88 clusters), total return 0.0003, max DD -0.4977, Sharpe x sqrt(365) 0.07; 2x mean -0.00135; controls p {'random_rank': 0.008991008991008992, 'phase_surrogate': 0.4835164835164835, 'random_entry': 0.06293706293706294, 'shuffle': 0.3116883116883117}; skips {'coin_open': 753, 'cooldown': 199, 'daily_stop_block': 2}; R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially
- W2-D-RANK-TOP5: trades 298, win 0.2282, mean -0.00178, t -2.03 (55 clusters), total return -0.4216, max DD -0.5553, Sharpe x sqrt(365) -0.66; 2x mean -0.00350; controls p {'random_rank': 0.058941058941058944, 'phase_surrogate': 0.5314685314685315, 'random_entry': 0.997002997002997, 'shuffle': 0.8581418581418582}; skips {'coin_open': 680, 'cooldown': 170, 'daily_stop_block': 4, 'cap_skipped': 8}; R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially
- W2-E-COMP-4h: trades 12, win 0.3333, mean -0.00125, t -1.09 (11 clusters), total return -0.0150, max DD -0.0330, Sharpe x sqrt(365) -0.38; 2x mean -0.00191; controls p {'primary_placebo': 0.44555444555444557, 'random_entry': 0.7102897102897103, 'shuffle': 0.6913086913086913}; skips {'rr_below_1_5': 1}; explicit target h1 and stop at L; engine skips R:R < 1.5 (count in skips.rr_below_1_5)

## holdout: trade-level detail (pass/fail row), controls and books

- W2-A-DCA-PHASE: pairs 870, share g>0 0.4299, mean g -0.00089, median g 0.00000, t -0.08 (35 months), dropped 0; controls p {'random_day': 0.9760239760239761, 'phase_surrogate': 0.44755244755244755, 'shuffle': 0.994005994005994}; book X ret on invested -0.4503 vs M1 -0.4502 (delta -0.0002), X max DD -0.7823; BTC/ETH/SOL pairs 105 mean g 0.00552
- W2-B-FIBGAP-13: pairs 2038, share g>0 0.5108, mean g 0.00011, median g 0.00338, t 0.00 (35 months), dropped 0; controls p {'random_day_month': 0.43656343656343655, 'anchor_offset': 0.6923076923076923}; book X ret on invested -0.4494 vs M1 -0.4502 (delta 0.0008), X max DD -0.7849; BTC/ETH/SOL pairs 246 mean g -0.00755
- W2-B-FIBGAP-21: pairs 1267, share g>0 0.5201, mean g 0.00952, median g 0.00557, t 0.42 (35 months), dropped 0; controls p {'random_day_month': 0.6343656343656343, 'anchor_offset': 0.2517482517482518}; book X ret on invested -0.4432 vs M1 -0.4502 (delta 0.0070), X max DD -0.7822; BTC/ETH/SOL pairs 153 mean g 0.00483
- W2-B-FIBGAP-34: pairs 771, share g>0 0.4630, mean g -0.01680, median g -0.00074, t -0.60 (31 months), dropped 0; controls p {'random_day_month': 1.0, 'anchor_offset': 0.8191808191808192}; book X ret on invested -0.4519 vs M1 -0.4435 (delta -0.0085), X max DD -0.7859; BTC/ETH/SOL pairs 93 mean g -0.01055
- W2-B-FIBGAP-55: pairs 473, share g>0 0.6216, mean g 0.02088, median g 0.03470, t 0.69 (19 months), dropped 0; controls p {'random_day_month': 0.002997002997002997, 'anchor_offset': 0.24875124875124874}; book X ret on invested -0.4558 vs M1 -0.4625 (delta 0.0067), X max DD -0.7875; BTC/ETH/SOL pairs 57 mean g 0.01006
- W2-C-FW-STRONG: trades 240, win 0.2083, mean -0.00143, t -1.39 (42 clusters), total return -0.3125, max DD -0.3996, Sharpe x sqrt(365) -0.85; 2x mean -0.00312; controls p {'phase_surrogate': 0.7722277722277723, 'random_entry': 0.03696303696303696, 'shuffle': 0.08691308691308691}; skips {'coin_open': 382, 'cooldown': 122, 'cap_skipped': 201, 'daily_stop_block': 32}; R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially
- W2-C-FW-PHI: trades 1, win 0.0000, mean -0.00656, t not measured (1 clusters), total return -0.0066, max DD -0.0066, Sharpe x sqrt(365) -0.58; 2x mean -0.00812; controls p {'primary_placebo': 0.5914085914085914, 'random_entry': 0.5774225774225774, 'shuffle': 0.6133866133866134, 'phase_surrogate': 0.6413586413586414}; skips {}; R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially
- W2-D-RANK-TOP3: trades 261, win 0.1724, mean -0.00268, t -3.19 (67 clusters), total return -0.5105, max DD -0.5721, Sharpe x sqrt(365) -1.58; 2x mean -0.00425; controls p {'random_rank': 0.8991008991008991, 'phase_surrogate': 0.6313686313686314, 'random_entry': 0.98001998001998, 'shuffle': 0.7992007992007992}; skips {'coin_open': 490, 'cooldown': 142, 'cap_skipped': 3, 'daily_stop_block': 2}; R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially
- W2-D-RANK-TOP5: trades 435, win 0.2000, mean -0.00231, t -3.49 (73 clusters), total return -0.6471, max DD -0.6729, Sharpe x sqrt(365) -1.72; 2x mean -0.00421; controls p {'random_rank': 0.5684315684315684, 'phase_surrogate': 0.44555444555444557, 'random_entry': 0.8721278721278721, 'shuffle': 0.7272727272727273}; skips {'coin_open': 808, 'cooldown': 266, 'cap_skipped': 37, 'daily_stop_block': 7}; R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially
- W2-E-COMP-4h: trades 22, win 0.3636, mean -0.00022, t -0.18 (17 clusters), total return -0.0053, max DD -0.0327, Sharpe x sqrt(365) -0.10; 2x mean -0.00120; controls p {'primary_placebo': 0.06793206793206794, 'random_entry': 0.16483516483516483, 'shuffle': 0.1888111888111888}; skips {}; explicit target h1 and stop at L; engine skips R:R < 1.5 (count in skips.rr_below_1_5)

## Buy-and-hold baselines (one pass/fail round trip)

```
{
 "train": {
  "BTC": {
   "ret": 42.35879393196348,
   "from_utc": "2017-01-01 07:00:00+00:00",
   "late_start": false
  },
  "ETH": {
   "ret": 267.6092523616548,
   "from_utc": "2017-01-01 07:00:00+00:00",
   "late_start": false
  },
  "SOL": {
   "ret": 1.5908999919012343,
   "from_utc": "2021-06-17 00:00:00+00:00",
   "late_start": true
  },
  "basket_eq_weight": {
   "ret": 108.4429858134082,
   "n_coins": 3
  }
 },
 "holdout": {
  "BTC": {
   "ret": 0.18143664257021253,
   "from_utc": "2024-01-01 17:00:00+00:00",
   "late_start": false
  },
  "ETH": {
   "ret": -0.3387776934850799,
   "from_utc": "2024-01-01 17:00:00+00:00",
   "late_start": false
  },
  "SOL": {
   "ret": -0.3764141540076873,
   "from_utc": "2024-01-01 17:00:00+00:00",
   "late_start": false
  },
  "basket_eq_weight": {
   "ret": -0.47630478259943976,
   "n_coins": 23
  }
 }
}
```

## Market conditions (Rising / Sideways / Falling), DESCRIPTIVE ONLY

Rule: findings/market-regimes/REGIME-RULE.md View 1 (own coin, close(D-1)/close(D-91) - 1, +-15%). Train + holdout together; per-block tables are in results.json. Never changes a verdict. Trading: mean return per trade on its own size. DCA: each buy held to the block-end sale (gross / after Kraken fees). Cells under 30 trades: too few to judge. Chart: <brain-root>/findings/market-regimes/charts/winter-2_regime_split.png

| variant | Rising n | Rising gross | Rising net | Sideways n | Sideways gross | Sideways net | Falling n | Falling gross | Falling net | Unlabeled n | sums to total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W2-A-DCA-PHASE | 530 | 1.0012 | 0.9685 | 458 | 0.7895 | 0.7603 | 663 | 0.6238 | 0.5973 | 3 | True |
| W2-B-FIBGAP-13 | 1260 | 0.9886 | 0.9561 | 1047 | 0.7980 | 0.7686 | 1560 | 0.6650 | 0.6379 | 7 | True |
| W2-B-FIBGAP-21 | 759 | 0.9225 | 0.8911 | 622 | 1.0619 | 1.0283 | 1014 | 0.6129 | 0.5865 | 5 | True |
| W2-B-FIBGAP-34 | 490 | 1.0777 | 1.0438 | 396 | 0.9271 | 0.8957 | 593 | 0.7454 | 0.7169 | 2 | True |
| W2-B-FIBGAP-55 | 286 | 1.4776 | 1.4372 | 262 | 0.2441 | 0.2238 | 359 | 1.1700 | 1.1346 | 1 | True |
| W2-C-FW-STRONG | 134 | 0.0051 | -0.0116 | 81 | 0.0111 | -0.0055 | 127 | -0.0049 | -0.0214 | 0 | True |
| W2-C-FW-PHI | 0 | - | - | 0 | - | - | 1 | too few to judge | too few to judge | 0 | True |
| W2-D-RANK-TOP3 | 213 | 0.0157 | -0.0009 | 133 | 0.0164 | -0.0002 | 247 | -0.0076 | -0.0240 | 0 | True |
| W2-D-RANK-TOP5 | 244 | -0.0072 | -0.0236 | 168 | 0.0083 | -0.0083 | 321 | -0.0091 | -0.0255 | 0 | True |
| W2-E-COMP-4h | 16 | too few to judge | too few to judge | 6 | too few to judge | too few to judge | 11 | too few to judge | too few to judge | 1 | True |

## Anchored Fibonacci day counts (DESCRIPTIVE ONLY)

```
{
 "note": "descriptive only: no p-value, no gate, no Holm, no DSR",
 "rows": [
  {
   "anchor": "2016-07-09",
   "F": 21,
   "day": "2016-07-30",
   "fwd21_logret": -0.11971554349040399
  },
  {
   "anchor": "2016-07-09",
   "F": 34,
   "day": "2016-08-12",
   "fwd21_logret": -0.019812495653987978
  },
  {
   "anchor": "2016-07-09",
   "F": 55,
   "day": "2016-09-02",
   "fwd21_logret": 0.04537868195034424
  },
  {
   "anchor": "2016-07-09",
   "F": 89,
   "day": "2016-10-06",
   "fwd21_logret": 0.12190750012271913
  },
  {
   "anchor": "2016-07-09",
   "F": 144,
   "day": "2016-11-30",
   "fwd21_logret": 0.11655401290398186
  },
  {
   "anchor": "2016-07-09",
   "F": 233,
   "day": "2017-02-27",
   "fwd21_logret": -0.13484517285993244
  },
  {
   "anchor": "2016-07-09",
   "F": 377,
   "day": "2017-07-21",
   "fwd21_logret": 0.3190436648151287
  },
  {
   "anchor": "2020-05-11",
   "F": 21,
   "day": "2020-06-01",
   "fwd21_logret": -0.052094975691837034
  },
  {
   "anchor": "2020-05-11",
   "F": 34,
   "day": "2020-06-14",
   "fwd21_logret": -0.027242805269025047
  },
  {
   "anchor": "2020-05-11",
   "F": 55,
   "day": "2020-07-05",
   "fwd21_logret": 0.09121145896915377
  },
  {
   "anchor": "2020-05-11",
   "F": 89,
   "day": "2020-08-08",
   "fwd21_logret": -0.02586631796750814
  },
  {
   "anchor": "2020-05-11",
   "F": 144,
   "day": "2020-10-02",
   "fwd21_logret": 0.20178344835194537
  },
  {
   "anchor": "2020-05-11",
   "F": 233,
   "day": "2020-12-30",
   "fwd21_logret": 0.20586741717005222
  },
  {
   "anchor": "2020-05-11",
   "F": 377,
   "day": "2021-05-23",
   "fwd21_logret": 0.115523301735377
  },
  {
   "anchor": "2024-04-20",
   "F": 21,
   "day": "2024-05-11",
   "fwd21_logret": 0.1075406878360916
  },
  {
   "anchor": "2024-04-20",
   "F": 34,
   "day": "2024-05-24",
   "fwd21_logret": -0.037810057164905306
  },
  {
   "anchor": "2024-04-20",
   "F": 55,
   "day": "2024-06-14",
   "fwd21_logret": -0.15301586919040175
  },
  {
   "anchor": "2024-04-20",
   "F": 89,
   "day": "2024-07-18",
   "fwd21_logret": -0.0362408705680948
  },
  {
   "anchor": "2024-04-20",
   "F": 144,
   "day": "2024-09-11",
   "fwd21_logret": 0.05559092486218117
  },
  {
   "anchor": "2024-04-20",
   "F": 233,
   "day": "2024-12-09",
   "fwd21_logret": -0.04954117451850892
  },
  {
   "anchor": "2024-04-20",
   "F": 377,
   "day": "2025-05-02",
   "fwd21_logret": 0.10191745850846443
  }
 ],
 "reference_all_21d": {
  "n": 3603,
  "mean": 0.024507713588884848,
  "q10": -0.1816037178236716,
  "median": 0.014301518888274046,
  "q90": 0.24622574657385327
 }
}
```

---
# REPORT ADDENDUM (report-only; built by report/build_addendum.py from the saved results JSON; locked code untouched)

Runs: train --cum-trials 359 (highest on PREREG-LOG when it launched 13:34 MST), holdout --cum-trials 371 (highest on PREREG-LOG at its 13:56 MST launch; the log gained N_CUM 371 from shorts-futures between the two launches), final 371. Review prefix passed to the guard: 23af8ccf (the 8-hex prefix both clearance rows quote). The first attempt with the 16-hex prefix 23af8ccfdb220ec1 was REFUSED by the guard (Lead Brain row quotes only 23af8ccf in its description/note); nothing was read or written. Binance.US taker (BINANCEUS-FEES, sha f4f003b1...): BUS_BASE_TAKER_PCT 0.02% (BUS_TT = 2 x 0.02% + the Kraken measured spread RT; BUS_TT_2X = 2 x that).

## 1. Headline table per block (Kraken pass/fail row = primary cost)
Trading rows: trades, win rate, total return and max drawdown of the $1,000 book, daily Sharpe x sqrt(365), cluster t (14-day clusters for 1d, 7-day for 4h). DCA rows: pairs, share of pairs with g > 0 (win rate), total return on invested and max drawdown of the marked X book ($100 per coin-month), MONTHLY Sharpe of the X book (not annualised), month-cluster t of paired g. Labels in the last column per C1/C2/C4.

| block | variant | n | win rate | total return | max DD | Sharpe | t (clusters) | label |
|---|---|---|---|---|---|---|---|---|
| train | W2-A-DCA-PHASE | 784 | 0.3776 | 2.1042 | -0.9114 | 0.297 (monthly) | -1.60 (84) | DCA TIMING STUDY |
| train | W2-B-FIBGAP-13 | 1836 | 0.5180 | 2.1355 | -0.9108 | 0.300 (monthly) | 0.12 (84) | DCA TIMING STUDY |
| train | W2-B-FIBGAP-21 | 1133 | 0.4934 | 2.1832 | -0.9109 | 0.299 (monthly) | -0.47 (84) | DCA TIMING STUDY |
| train | W2-B-FIBGAP-34 | 710 | 0.5225 | 2.3097 | -0.9144 | 0.301 (monthly) | 0.15 (76) | DCA TIMING STUDY |
| train | W2-B-FIBGAP-55 | 435 | 0.5034 | 2.5122 | -0.9157 | 0.302 (monthly) | -0.59 (47) | DCA TIMING STUDY |
| train | W2-C-FW-STRONG | 102 | 0.2255 | -0.1278 | -0.1969 | -0.34 | -0.97 (40) | R:R-NON-COMPLIANT SCREEN |
| train | W2-C-FW-PHI | 0 | not measured | 0.0000 | 0.0000 | not measured | not measured (0) | INSUFFICIENT SAMPLE (no verdict) |
| train | W2-D-RANK-TOP3 | 332 | 0.2199 | 0.0003 | -0.4977 | 0.07 | 0.18 (88) | R:R-NON-COMPLIANT SCREEN |
| train | W2-D-RANK-TOP5 | 298 | 0.2282 | -0.4216 | -0.5553 | -0.66 | -2.03 (55) | R:R-NON-COMPLIANT SCREEN |
| train | W2-E-COMP-4h | 12 | 0.3333 | -0.0150 | -0.0330 | -0.38 | -1.09 (11) | INSUFFICIENT SAMPLE (no verdict) |
| holdout | W2-A-DCA-PHASE | 870 | 0.4299 | -0.4503 | -0.7823 | 0.054 (monthly) | -0.08 (35) | DCA TIMING STUDY |
| holdout | W2-B-FIBGAP-13 | 2038 | 0.5108 | -0.4494 | -0.7849 | 0.053 (monthly) | 0.00 (35) | DCA TIMING STUDY |
| holdout | W2-B-FIBGAP-21 | 1267 | 0.5201 | -0.4432 | -0.7822 | 0.051 (monthly) | 0.42 (35) | DCA TIMING STUDY |
| holdout | W2-B-FIBGAP-34 | 771 | 0.4630 | -0.4519 | -0.7859 | 0.041 (monthly) | -0.60 (31) | DCA TIMING STUDY |
| holdout | W2-B-FIBGAP-55 | 473 | 0.6216 | -0.4558 | -0.7875 | 0.045 (monthly) | 0.69 (19) | DCA TIMING STUDY |
| holdout | W2-C-FW-STRONG | 240 | 0.2083 | -0.3125 | -0.3996 | -0.85 | -1.39 (42) | R:R-NON-COMPLIANT SCREEN |
| holdout | W2-C-FW-PHI | 1 | 0.0000 | -0.0066 | -0.0066 | -0.58 | not measured (1) | INSUFFICIENT SAMPLE (no verdict) |
| holdout | W2-D-RANK-TOP3 | 261 | 0.1724 | -0.5105 | -0.5721 | -1.58 | -3.19 (67) | R:R-NON-COMPLIANT SCREEN |
| holdout | W2-D-RANK-TOP5 | 435 | 0.2000 | -0.6471 | -0.6729 | -1.72 | -3.49 (73) | R:R-NON-COMPLIANT SCREEN |
| holdout | W2-E-COMP-4h | 22 | 0.3636 | -0.0053 | -0.0327 | -0.10 | -0.18 (17) | INSUFFICIENT SAMPLE (no verdict) |

## 2. DCA paired differences against M1 (same coin, same month, 00:00 UTC day-1 buy; g = ln(P_M1/P_X); positive g = X bought cheaper)

| block | variant | pairs | mean g | median g | 95% CI of mean g (month-cluster bootstrap) | t | g=0 pairs | X return on invested | M1 return on invested | delta | X monthly Sharpe | M1 monthly Sharpe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| train | W2-A-DCA-PHASE | 784 | -0.01389 | 0.00000 | [-0.03195, 0.00300] | -1.60 | 140 | 2.1042 | 2.2830 | -0.1788 | 0.297 | 0.302 |
| train | W2-B-FIBGAP-13 | 1836 | 0.00202 | 0.00649 | [-0.03098, 0.03300] | 0.12 | 53 | 2.1355 | 2.2796 | -0.1441 | 0.300 | 0.302 |
| train | W2-B-FIBGAP-21 | 1133 | -0.00990 | 0.00000 | [-0.05141, 0.03131] | -0.47 | 16 | 2.1832 | 2.2796 | -0.0964 | 0.299 | 0.302 |
| train | W2-B-FIBGAP-34 | 710 | 0.00349 | 0.00568 | [-0.04254, 0.04988] | 0.15 | 18 | 2.3097 | 2.3849 | -0.0751 | 0.301 | 0.303 |
| train | W2-B-FIBGAP-55 | 435 | -0.01582 | 0.00164 | [-0.07099, 0.03475] | -0.59 | 19 | 2.5122 | 2.7012 | -0.1890 | 0.302 | 0.303 |
| holdout | W2-A-DCA-PHASE | 870 | -0.00089 | 0.00000 | [-0.02247, 0.02064] | -0.08 | 160 | -0.4503 | -0.4502 | -0.0002 | 0.054 | 0.037 |
| holdout | W2-B-FIBGAP-13 | 2038 | 0.00011 | 0.00338 | [-0.04283, 0.04233] | 0.00 | 73 | -0.4494 | -0.4502 | 0.0008 | 0.053 | 0.037 |
| holdout | W2-B-FIBGAP-21 | 1267 | 0.00952 | 0.00557 | [-0.03587, 0.05438] | 0.42 | 57 | -0.4432 | -0.4502 | 0.0070 | 0.051 | 0.037 |
| holdout | W2-B-FIBGAP-34 | 771 | -0.01680 | -0.00074 | [-0.07497, 0.03315] | -0.60 | 27 | -0.4519 | -0.4435 | -0.0085 | 0.041 | 0.038 |
| holdout | W2-B-FIBGAP-55 | 473 | 0.02088 | 0.03470 | [-0.03921, 0.07845] | 0.69 | 1 | -0.4558 | -0.4625 | 0.0067 | 0.045 | 0.036 |

BTC/ETH/SOL secondary (mean g, pairs): train DCA-PHASE -0.02470 (191); train FIBGAP-13 -0.01897 (448); train FIBGAP-21 -0.02775 (277); train FIBGAP-34 -0.00912 (173); train FIBGAP-55 -0.04020 (107); holdout DCA-PHASE 0.00552 (105); holdout FIBGAP-13 -0.00755 (246); holdout FIBGAP-21 0.00483 (153); holdout FIBGAP-34 -0.01055 (93); holdout FIBGAP-55 0.01006 (57)

## 3. Controls (1,000 draws, one-sided p), Holm (m = 10), DSR, PBO
DSR columns: at the run's cumulative count, at 340, 330 and 10 (340 recomputed from saved sr/T/skew/kurt/group var_sr, same formula as round-2 stats.dsr). Per C4, no control p-value is quoted as evidence for a block with n < 100 (shown as 'n<100: not quoted'). PBO (CSCV, S = 16) is per group: DCA set and TRADING set.

| block | variant | controls p (primary first) | Holm p | DSR cum (N) | DSR 340 | DSR 330 | DSR 10 | gates passed | PBO (group) |
|---|---|---|---|---|---|---|---|---|---|
| train | W2-A-DCA-PHASE | random_day* 0.3506; phase_surrogate 0.9251; shuffle 0.0789 | 1.0000 | 0.0000 (N=359) | 0.0000 | 0.0000 | 0.0003 | 1/7 | DCA 0.5596 |
| train | W2-B-FIBGAP-13 | random_day_month* 0.6334; anchor_offset 0.1678 | 1.0000 | 0.0002 (N=359) | 0.0002 | 0.0002 | 0.0048 | 2/7 | DCA 0.5596 |
| train | W2-B-FIBGAP-21 | random_day_month* 0.8831; anchor_offset 0.7502 | 1.0000 | 0.0004 (N=359) | 0.0004 | 0.0004 | 0.0063 | 1/7 | DCA 0.5596 |
| train | W2-B-FIBGAP-34 | random_day_month* 0.3237; anchor_offset 0.2458 | 1.0000 | 0.0061 (N=359) | 0.0063 | 0.0064 | 0.0509 | 2/7 | DCA 0.5596 |
| train | W2-B-FIBGAP-55 | random_day_month* 0.9371; anchor_offset 0.7153 | 1.0000 | 0.0003 (N=359) | 0.0003 | 0.0003 | 0.0057 | 1/7 | DCA 0.5596 |
| train | W2-C-FW-STRONG | phase_surrogate* 0.7772; random_entry 0.7952; shuffle 0.6184 | 1.0000 | 0.0008 (N=359) | 0.0008 | 0.0008 | 0.0179 | 2/7 | TRADING 0.7129 |
| train | W2-C-FW-PHI | n<100: not quoted | n<100: not quoted | not measured (N=359) | not measured | not measured | not measured | 0/7 | TRADING 0.7129 |
| train | W2-D-RANK-TOP3 | random_rank* 0.0090; phase_surrogate 0.4835; random_entry 0.0629; shuffle 0.3117 | 0.0899 | 0.0148 (N=359) | 0.0153 | 0.0156 | 0.1414 | 2/7 | TRADING 0.7129 |
| train | W2-D-RANK-TOP5 | random_rank* 0.0589; phase_surrogate 0.5315; random_entry 0.9970; shuffle 0.8581 | 0.5305 | 0.0000 (N=359) | 0.0000 | 0.0000 | 0.0014 | 2/7 | TRADING 0.7129 |
| train | W2-E-COMP-4h | n<100: not quoted | n<100: not quoted | 0.0005 (N=359) | 0.0005 | 0.0005 | 0.0131 | 1/7 | TRADING 0.7129 |
| holdout | W2-A-DCA-PHASE | random_day* 0.9760; phase_surrogate 0.4476; shuffle 0.9940 | 1.0000 | 0.0867 (N=371) | 0.0887 | 0.0893 | 0.2289 | 1/7 | DCA 0.7835 |
| holdout | W2-B-FIBGAP-13 | random_day_month* 0.4366; anchor_offset 0.6923 | 1.0000 | 0.1429 (N=371) | 0.1456 | 0.1466 | 0.3241 | 2/7 | DCA 0.7835 |
| holdout | W2-B-FIBGAP-21 | random_day_month* 0.6344; anchor_offset 0.2517 | 1.0000 | 0.1091 (N=371) | 0.1114 | 0.1122 | 0.2693 | 2/7 | DCA 0.7835 |
| holdout | W2-B-FIBGAP-34 | random_day_month* 1.0000; anchor_offset 0.8192 | 1.0000 | 0.0179 (N=371) | 0.0185 | 0.0187 | 0.0789 | 1/7 | DCA 0.7835 |
| holdout | W2-B-FIBGAP-55 | random_day_month* 0.0030; anchor_offset 0.2488 | 0.0300 | 0.2560 (N=371) | 0.2598 | 0.2611 | 0.4818 | 3/7 | DCA 0.7835 |
| holdout | W2-C-FW-STRONG | phase_surrogate* 0.7722; random_entry 0.0370; shuffle 0.0869 | 1.0000 | 0.0000 (N=371) | 0.0000 | 0.0000 | 0.0006 | 3/7 | TRADING 0.4374 |
| holdout | W2-C-FW-PHI | n<100: not quoted | n<100: not quoted | 0.0000 (N=371) | 0.0000 | 0.0000 | 0.0000 | 1/7 | TRADING 0.4374 |
| holdout | W2-D-RANK-TOP3 | random_rank* 0.8991; phase_surrogate 0.6314; random_entry 0.9800; shuffle 0.7992 | 1.0000 | 0.0000 (N=371) | 0.0000 | 0.0000 | 0.0000 | 3/7 | TRADING 0.4374 |
| holdout | W2-D-RANK-TOP5 | random_rank* 0.5684; phase_surrogate 0.4456; random_entry 0.8721; shuffle 0.7273 | 1.0000 | 0.0000 (N=371) | 0.0000 | 0.0000 | 0.0000 | 3/7 | TRADING 0.4374 |
| holdout | W2-E-COMP-4h | n<100: not quoted | n<100: not quoted | 0.0001 (N=371) | 0.0001 | 0.0002 | 0.0217 | 2/7 | TRADING 0.4374 |

(* = primary control.) Gate letters per variant and block are in the Gates section above.

## 4. Cost rows (Kraken primary + Binance.US sensitivity)
Trading: mean net return on equity per trade and book total return per cost row: GROSS, KRK pass/fail (primary; max(2 x 0.80% + measured spread, 0.70%)), KRK 2x, KRK maker (0.80% + spread, sensitivity), BUS_TT, BUS_TT_2X. DCA: paired g is identical on every row (both legs pay the same percentage); the book return on invested per row is shown for X.

| block | variant | GROSS | KRK pass/fail (primary) | KRK 2x | KRK maker | BUS_TT | BUS_TT_2X |
|---|---|---|---|---|---|---|---|
| train | W2-A-DCA-PHASE | X ret 2.1556; g -0.01389 | X ret 2.1042; g -0.01389 | X ret 2.0532; g -0.01389 | X ret 2.1293; g -0.01389 | X ret 2.1532; g -0.01389 | X ret 2.1508; g -0.01389 |
| train | W2-B-FIBGAP-13 | X ret 2.1875; g 0.00202 | X ret 2.1355; g 0.00202 | X ret 2.0839; g 0.00202 | X ret 2.1608; g 0.00202 | X ret 2.1850; g 0.00202 | X ret 2.1825; g 0.00202 |
| train | W2-B-FIBGAP-21 | X ret 2.2360; g -0.00990 | X ret 2.1832; g -0.00990 | X ret 2.1309; g -0.00990 | X ret 2.2089; g -0.00990 | X ret 2.2335; g -0.00990 | X ret 2.2310; g -0.00990 |
| train | W2-B-FIBGAP-34 | X ret 2.3646; g 0.00349 | X ret 2.3097; g 0.00349 | X ret 2.2554; g 0.00349 | X ret 2.3365; g 0.00349 | X ret 2.3620; g 0.00349 | X ret 2.3594; g 0.00349 |
| train | W2-B-FIBGAP-55 | X ret 2.5703; g -0.01582 | X ret 2.5122; g -0.01582 | X ret 2.4544; g -0.01582 | X ret 2.5405; g -0.01582 | X ret 2.5676; g -0.01582 | X ret 2.5649; g -0.01582 |
| train | W2-C-FW-STRONG | mean 0.00039; book 0.0314; t 0.30 | mean -0.00125; book -0.1278; t -0.97 | mean -0.00278; book -0.2545; t -2.22 | mean -0.00045; book -0.0534; t -0.34 | mean 0.00031; book 0.0231; t 0.24 | mean 0.00024; book 0.0149; t 0.18 |
| train | W2-C-FW-PHI | mean not measured; book 0.0000; t not measured | mean not measured; book 0.0000; t not measured | mean not measured; book 0.0000; t not measured | mean not measured; book 0.0000; t not measured | mean not measured; book 0.0000; t not measured | mean not measured; book 0.0000; t not measured |
| train | W2-D-RANK-TOP3 | mean 0.00206; book 0.8093; t 1.43 | mean 0.00025; book 0.0003; t 0.18 | mean -0.00135; book -0.4131; t -0.96 | mean 0.00104; book 0.3000; t 0.74 | mean 0.00198; book 0.7618; t 1.38 | mean 0.00190; book 0.7156; t 1.32 |
| train | W2-D-RANK-TOP5 | mean -0.00012; book -0.0469; t -0.14 | mean -0.00178; book -0.4216; t -2.03 | mean -0.00350; book -0.6571; t -4.12 | mean -0.00097; book -0.2603; t -1.10 | mean -0.00020; book -0.0700; t -0.23 | mean -0.00029; book -0.0925; t -0.32 |
| train | W2-E-COMP-4h | mean -0.00059; book -0.0072; t -0.51 | mean -0.00125; book -0.0150; t -1.09 | mean -0.00191; book -0.0228; t -1.67 | mean -0.00093; book -0.0112; t -0.81 | mean -0.00062; book -0.0075; t -0.54 | mean -0.00064; book -0.0078; t -0.56 |
| holdout | W2-A-DCA-PHASE | X ret -0.4412; g -0.00089 | X ret -0.4503; g -0.00089 | X ret -0.4594; g -0.00089 | X ret -0.4459; g -0.00089 | X ret -0.4416; g -0.00089 | X ret -0.4421; g -0.00089 |
| holdout | W2-B-FIBGAP-13 | X ret -0.4402; g 0.00011 | X ret -0.4494; g 0.00011 | X ret -0.4585; g 0.00011 | X ret -0.4449; g 0.00011 | X ret -0.4407; g 0.00011 | X ret -0.4412; g 0.00011 |
| holdout | W2-B-FIBGAP-21 | X ret -0.4339; g 0.00952 | X ret -0.4432; g 0.00952 | X ret -0.4524; g 0.00952 | X ret -0.4387; g 0.00952 | X ret -0.4344; g 0.00952 | X ret -0.4349; g 0.00952 |
| holdout | W2-B-FIBGAP-34 | X ret -0.4428; g -0.01680 | X ret -0.4519; g -0.01680 | X ret -0.4610; g -0.01680 | X ret -0.4475; g -0.01680 | X ret -0.4433; g -0.01680 | X ret -0.4438; g -0.01680 |
| holdout | W2-B-FIBGAP-55 | X ret -0.4467; g 0.02088 | X ret -0.4558; g 0.02088 | X ret -0.4648; g 0.02088 | X ret -0.4514; g 0.02088 | X ret -0.4472; g 0.02088 | X ret -0.4477; g 0.02088 |
| holdout | W2-C-FW-STRONG | mean 0.00010; book -0.0059; t 0.10 | mean -0.00143; book -0.3125; t -1.39 | mean -0.00312; book -0.5417; t -3.14 | mean -0.00079; book -0.1966; t -0.76 | mean 0.00000; book -0.0290; t 0.00 | mean -0.00010; book -0.0523; t -0.10 |
| holdout | W2-C-FW-PHI | mean -0.00500; book -0.0050; t not measured | mean -0.00656; book -0.0066; t not measured | mean -0.00812; book -0.0081; t not measured | mean -0.00578; book -0.0058; t not measured | mean -0.00504; book -0.0050; t not measured | mean -0.00508; book -0.0051; t not measured |
| holdout | W2-D-RANK-TOP3 | mean -0.00108; book -0.2562; t -1.30 | mean -0.00268; book -0.5105; t -3.19 | mean -0.00425; book -0.6793; t -5.18 | mean -0.00193; book -0.4044; t -2.33 | mean -0.00118; book -0.2740; t -1.41 | mean -0.00127; book -0.2913; t -1.52 |
| holdout | W2-D-RANK-TOP5 | mean -0.00080; book -0.3225; t -1.19 | mean -0.00231; book -0.6471; t -3.49 | mean -0.00421; book -0.8455; t -7.65 | mean -0.00164; book -0.5270; t -2.44 | mean -0.00086; book -0.3397; t -1.28 | mean -0.00096; book -0.3655; t -1.42 |
| holdout | W2-E-COMP-4h | mean 0.00075; book 0.0163; t 0.59 | mean -0.00022; book -0.0053; t -0.18 | mean -0.00120; book -0.0265; t -0.94 | mean 0.00025; book 0.0050; t 0.19 | mean 0.00069; book 0.0149; t 0.54 | mean 0.00063; book 0.0135; t 0.49 |

## 5. Report items C1 to C7 (conditions of Overseer 3's review 23af8ccfdb220ec1, accepted by Lead Brain) and paperwork

- **C1 R:R label.** W2-C-FW-STRONG, W2-C-FW-PHI, W2-D-RANK-TOP3 and W2-D-RANK-TOP5 carry: R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned reward = projected move >= 3% vs 5% stop). This replaces the code's 'engine R:R check passes trivially' wording above. No variant passed, so the 'not eligible for paper without a new prereg with a bracket exit of at least 1.5 gross' line is stated for completeness only.
- **C2 DCA label.** W2-A-DCA-PHASE and W2-B-FIBGAP-13/21/34/55 carry: DCA TIMING STUDY: per-buy stop and 0.5% risk sizing not modelled; paired g is cost-invariant. Any pass would be a timing finding for the recurring-buys track, not the trading path.
- **C3 DSR.** Train N = 359 (log max at its launch), holdout and final N = 371 (log max at the holdout launch; the log rose from 359 to 371 between the two). The train/holdout N differ for that reason; DSR at 340, 330 and 10 are in section 3. No de-duplication of twin or overlapping sets.
- **C4 Insufficient sample.** Blocks under 100 observations read INSUFFICIENT SAMPLE (no verdict): W2-C-FW-PHI (train: 0); W2-E-COMP-4h (train: 12); W2-C-FW-PHI (holdout: 1); W2-E-COMP-4h (holdout: 22). Never a fail of Winter, no p-value from them quoted as evidence. W2-C-FW-STRONG has 102 (train) and 240 (holdout), so the registered verdict logic gives FAIL; it carries UNDERPOWERED-BY-COUNT (Appendix A: 240 needed) and its train count is only just above 100.
- **C5 FW notes.** W2-C-FW-STRONG and W2-C-FW-PHI: controls not power-tested on a planted cycle (self-test checks detection only); registered full-cycle hold captures little of a stationary cycle by construction (planted: full 0.0218 vs half 0.0375 gross mean); a fail is a fail of the registered hold only.
- **C6 Headers and extras.** BLOCK B (holdout) was fully viewed by earlier studies; it is info-only and can fail a variant or keep it at its label, never promote it. The mixed Block A, split-move and SURVIVORSHIP tags are in the header above. Historical Kraken spread = one 2026-12-03 snapshot (proxy) used for every year.
  - First RANK trade entry (UTC; first ranking date itself was not saved separately, so this is the first TRADE after ranking began; counts only): TOP3 2019-10-01 00:00:00+00:00; TOP5 2021-06-27 00:00:00+00:00.
  - DCA-PHASE day-7 fallback share (1 - share of coin-months where the rule qualified): train 0.5098 (399 qualified coin-months), holdout 0.5540 (388 qualified). Pairs with g = 0 exactly (day-1 buys and any equal fills): train 140, holdout 160.
- **C7 Twin / overlap and paperwork.**
  - RANK-TOP3/TOP5, DCA-PHASE and FW-STRONG/FW-PHI: same spectral rule as WINTER-CYCLE (0 of 13 CANDIDATE, read before this prereg); not independent confirmation. W2-E-COMP-4h: phi-designs zigzag pivots.
  - No variant is a CANDIDATE, so the Holm-over-23 (WINTER-CYCLE 13 + WINTER-2 10) requirement for a RANK pass is not triggered (not computed).
  - SOURCES.md is now `references/SOURCES.md` sha256 2e1187b23308649d924a2fedbb7f251e7b62950797f83a5620f535c7de6725aa (332 lines at this report). The Dec 5 Winter section header is on line 306 (lines 306-314 as cited in the PREREG); line 332 now names the WINTER-2 set (added after the lock; the dated SOURCES line C7 asked Brain Architect for exists).
  - PREREG header-time fix: the PREREG header says 'Written 12:20-12:45 MST'; the file was locked and logged at 12:22 MST (sha c854a44b...). The log row and sha govern. PREREG.md is locked and unchanged.
  - decisions.md carries '2026-12-05 12:14 MST - WINTER-2 approved (the Owner) [logged 13:14]' (decisions.md sha256 fb0731971f598bb7829c8703b85250228c1ba554d42093ac6786a213386c80c7 at this report).
  - Firecrawl approval cited in SOURCES line 306 (t328u/t329u): Lead Brain to confirm or deny; not verified by me. No scraped content enters the run.
