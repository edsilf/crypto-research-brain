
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
