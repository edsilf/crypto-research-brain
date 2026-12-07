# results-summary (research-only, no path to paper or live without a new prereg on an approved venue)

**RESEARCH ONLY (Hyperliquid fees on Coinbase spot prices): research-only, no path to paper or live without a new prereg on an approved venue (Coinbase, Kraken, Binance.US)**

Disclosures:
- viewed window (price-path level; Block B/holdout is not unseen)
- survivorship: 3 majors only
- split = 70% of the frozen span (BTC/ETH 2023-12-13 11:18Z, SOL 2025-04-15 01:44Z), not 2024-01-01 17:00Z as in round 2
- costs measured on train (2017-2023 for BTC/ETH) and applied to holdout; zero-latency next-open fills; base-tier fees only
- funding covered share: BTC/ETH train 8.5% holdout 100%, SOL train 50% holdout 100% (primary gate row excludes funding)
- trade-level screen: no 2% daily stop, no 5-position cap, no 0.5% sizing modelled (loss days reported instead)
- pulse bursts (c1/c2) widen real spreads beyond the flat Corwin-Schultz allowance; random-entry control is not volatility-matched
- ETH 2017 is 7.6% zero-volume bars (2019: 2.3%); BTC Roll estimate is dominated by one 2017-04-15 23:02Z bar at $0.06
- SOL venue-noise caution: Coinbase-vs-Kraken SOL closes diverged 22:48-22:57 UTC on 2026-12-04 (corr 0.840 vs 0.969 without 9 bars); a SOL-only pass is information-only
- this family adds 126 trials (m=126) to the team's cumulative trial count

Train finished 2026-12-04T22:06:58.436472 (wall 30.7 s). Holdout finished 2026-12-04T22:07:21.681404 (wall 21.5 s).

## BTC-USD

Buy-and-hold train: {"ret": 41.284619415022036, "max_dd_frac": 0.838015349610509, "sharpe": 1.091391892472885}; holdout: {"ret": 0.1162722611597049, "max_dd_frac": 0.6316217379253014, "sharpe": 0.2871899337527104}
Costs per side: {"HL_TT": 0.00045, "HL_MM": 0.00015, "HL_TT_SLIP": 0.0005550799928753294, "HL_TT_SLIP_2X": 0.0011101599857506587, "HL_TT_RANGE": 0.0007456338704499581, "TEAM_FLOOR": 0.0035, "TEAM_FLOOR_2X": 0.007, "KRK_TT": 0.008, "KRK_TT_2X": 0.016, "KRK_MM": 0.004}

Variants 42; underpowered (n<100 on gate row) 0; train gates pass (n, net>0, t_gate>3, Holm<0.05) 0; holdout confirm (t>3) 0; RESEARCH-ONLY pass 0; cost-fragile 0; bad-print sensitive 0; robust to 2x 0; TEAM_FLOOR pass 0; Kraken floor pass 0; TRADABLE-CANDIDATE 0.

By signal family (train, gate row HL_TT_SLIP): positive-net variants / total; best t_gate

| family | variants | net>0 | best t_gate (variant) | train_pass | research pass |
|---|---|---|---|---|---|
| a MOM | 12 | 0 | -81.84 (a2-x15) | 0 | 0 |
| b MR | 12 | 0 | -51.87 (b2-x15) | 0 | 0 |
| c PULSE | 12 | 0 | -34.55 (c1-x15) | 0 | 0 |
| r1 Kalman | 6 | 0 | -46.52 (r1-x15) | 0 | 0 |

### BTC-USD: top 5 variants by train t_gate on HL_TT_SLIP

**c1-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0081 | exit shares null
- train HL_TT_SLIP: n=43343 win=0.2930 net/trade=-0.000914 total=-39.6268 maxDD=39.8388 Sharpe=-12.045 t_trade=-34.55 t_day=-31.76 t_gate=-34.55 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=43343 win=0.1949 net/trade=-0.002024 total=-87.7479 maxDD=87.8507 Sharpe=-22.963 t_trade=-76.50 t_day=-60.55 t_gate=-76.50 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=43343 win=0.2516 net/trade=-0.001295 total=-56.1463 maxDD=56.3184 Sharpe=-16.364 t_trade=-48.95 t_day=-43.15 t_gate=-48.95 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=43343 win=0.2930 net/trade=-0.000923 total=-39.9951 maxDD=40.1899 Sharpe=-12.715 t_trade=-36.79 t_day=-33.53 t_gate=-36.79 p_rand=n/a p_shuf=n/a
- train HL_TT: n=43343 win=0.3200 net/trade=-0.000704 total=-30.5172 maxDD=30.7631 Sharpe=-9.438 t_trade=-26.61 t_day=-24.89 t_gate=-26.61 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=43343 win=0.0558 net/trade=-0.006805 total=-294.9282 maxDD=294.9282 Sharpe=-36.252 t_trade=-257.06 t_day=-95.59 t_gate=-257.06 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=43343 win=0.0174 net/trade=-0.013805 total=-598.3506 maxDD=598.3506 Sharpe=-38.213 t_trade=-521.34 t_day=-100.77 t_gate=-521.34 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=43343 win=0.0126 net/trade=-0.015805 total=-685.0428 maxDD=685.0428 Sharpe=-38.361 t_trade=-596.81 t_day=-101.16 t_gate=-596.81 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.2052, p1 trade -0.0139, loss days>=2% 1023, by side {"long": {"n": 19748, "mean_net": -0.0007401398501321461, "total_return": -14.61628176040962}, "short": {"n": 23595, "mean_net": -0.0010599921725431593, "total_return": -25.010515311155842}}
- train funding row: n=43343 win=0.2931 net/trade=-0.000914 total=-39.6256 maxDD=39.8376 Sharpe=-12.045 t_trade=-34.55 t_day=-31.76 t_gate=-34.55 covered share 0.0579
- holdout HL_TT_SLIP: n=10164 win=0.2294 net/trade=-0.001157 total=-11.7587 maxDD=11.8312 Sharpe=-16.661 t_trade=-33.52 t_day=-28.77 t_gate=-33.52
- holdout HL_TT_SLIP_2X: n=10164 win=0.1364 net/trade=-0.002267 total=-23.0428 maxDD=23.0903 Sharpe=-26.452 t_trade=-65.69 t_day=-45.67 t_gate=-65.69
- holdout HL_TT_RANGE: n=10164 win=0.1928 net/trade=-0.001538 total=-15.6324 maxDD=15.6957 Sharpe=-20.715 t_trade=-44.56 t_day=-35.76 t_gate=-44.56
- holdout HL_TT_SLIP_WINS: n=10164 win=0.2294 net/trade=-0.001157 total=-11.7587 maxDD=11.8312 Sharpe=-16.661 t_trade=-33.52 t_day=-28.77 t_gate=-33.52
- holdout HL_TT: n=10164 win=0.2571 net/trade=-0.000947 total=-9.6226 maxDD=9.7007 Sharpe=-14.083 t_trade=-27.43 t_day=-24.31 t_gate=-27.43
- holdout TEAM_FLOOR: n=10164 win=0.0284 net/trade=-0.007047 total=-71.6249 maxDD=71.6474 Sharpe=-37.148 t_trade=-204.15 t_day=-64.14 t_gate=-204.15
- holdout TEAM_FLOOR_2X: n=10164 win=0.0059 net/trade=-0.014047 total=-142.7751 maxDD=142.7897 Sharpe=-38.961 t_trade=-406.86 t_day=-67.27 t_gate=-406.86
- holdout KRK_TT: n=10164 win=0.0043 net/trade=-0.016047 total=-163.1037 maxDD=163.1164 Sharpe=-39.126 t_trade=-464.75 t_day=-67.55 t_gate=-464.75
- holdout risk: worst -0.0470, p1 -0.0101, loss days>=2% 206, by side {"long": {"n": 5010, "mean_net": -0.0010951977523383975, "total_return": -5.486940739215371}, "short": {"n": 5154, "mean_net": -0.0012168812507641748, "total_return": -6.271805966438556}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**r1-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0034 | exit shares null
- train HL_TT_SLIP: n=47222 win=0.3357 net/trade=-0.001128 total=-53.2606 maxDD=53.2701 Sharpe=-17.642 t_trade=-43.27 t_day=-46.52 t_gate=-46.52 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=47222 win=0.2087 net/trade=-0.002238 total=-105.6880 maxDD=105.6907 Sharpe=-33.667 t_trade=-85.88 t_day=-88.78 t_gate=-88.78 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=47222 win=0.2854 net/trade=-0.001509 total=-71.2585 maxDD=71.2653 Sharpe=-23.343 t_trade=-57.90 t_day=-61.55 t_gate=-61.55 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=47222 win=0.3357 net/trade=-0.001124 total=-53.0955 maxDD=53.1050 Sharpe=-19.596 t_trade=-47.03 t_day=-51.67 t_gate=-51.67 p_rand=n/a p_shuf=n/a
- train HL_TT: n=47222 win=0.3678 net/trade=-0.000918 total=-43.3358 maxDD=43.3467 Sharpe=-14.427 t_trade=-35.21 t_day=-38.04 t_gate=-38.04 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=47222 win=0.0430 net/trade=-0.007018 total=-331.4089 maxDD=331.4089 Sharpe=-77.977 t_trade=-269.43 t_day=-205.62 t_gate=-269.43 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=47222 win=0.0095 net/trade=-0.014019 total=-661.9847 maxDD=661.9847 Sharpe=-98.913 t_trade=-538.58 t_day=-260.83 t_gate=-538.58 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=47222 win=0.0069 net/trade=-0.016019 total=-756.4349 maxDD=756.4349 Sharpe=-101.412 t_trade=-615.55 t_day=-267.42 t_gate=-615.55 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.1454, p1 trade -0.0179, loss days>=2% 1255, by side {"long": {"n": 23784, "mean_net": -0.0009971034935883092, "total_return": -23.715109491504343}, "short": {"n": 23438, "mean_net": -0.0012605809617388605, "total_return": -29.545496581235412}}
- train funding row: n=47222 win=0.3358 net/trade=-0.001128 total=-53.2597 maxDD=53.2691 Sharpe=-17.642 t_trade=-43.27 t_day=-46.52 t_gate=-46.52 covered share 0.0772
- holdout HL_TT_SLIP: n=19565 win=0.2885 net/trade=-0.001085 total=-21.2250 maxDD=21.2537 Sharpe=-27.586 t_trade=-47.38 t_day=-47.63 t_gate=-47.63
- holdout HL_TT_SLIP_2X: n=19565 win=0.1486 net/trade=-0.002195 total=-42.9456 maxDD=42.9457 Sharpe=-51.472 t_trade=-95.88 t_day=-88.87 t_gate=-95.88
- holdout HL_TT_RANGE: n=19565 win=0.2277 net/trade=-0.001466 total=-28.6815 maxDD=28.6999 Sharpe=-36.412 t_trade=-64.03 t_day=-62.87 t_gate=-64.03
- holdout HL_TT_SLIP_WINS: n=19565 win=0.2885 net/trade=-0.001085 total=-21.2193 maxDD=21.2480 Sharpe=-27.696 t_trade=-47.65 t_day=-47.82 t_gate=-47.82
- holdout HL_TT: n=19565 win=0.3287 net/trade=-0.000875 total=-17.1132 maxDD=17.1476 Sharpe=-22.479 t_trade=-38.20 t_day=-38.81 t_gate=-38.81
- holdout TEAM_FLOOR: n=19565 win=0.0152 net/trade=-0.006975 total=-136.4614 maxDD=136.4614 Sharpe=-99.467 t_trade=-304.73 t_day=-171.73 t_gate=-304.73
- holdout TEAM_FLOOR_2X: n=19565 win=0.0018 net/trade=-0.013975 total=-273.4184 maxDD=273.4184 Sharpe=-113.730 t_trade=-610.77 t_day=-196.36 t_gate=-610.77
- holdout KRK_TT: n=19565 win=0.0012 net/trade=-0.015975 total=-312.5489 maxDD=312.5489 Sharpe=-115.168 t_trade=-698.24 t_day=-198.84 t_gate=-698.24
- holdout risk: worst -0.0596, p1 -0.0112, loss days>=2% 476, by side {"long": {"n": 9911, "mean_net": -0.001056703121166224, "total_return": -10.472984633878445}, "short": {"n": 9654, "mean_net": -0.0011137361874359823, "total_return": -10.752009153506974}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**c2-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0081 | exit shares null
- train HL_TT_SLIP: n=43343 win=0.3182 net/trade=-0.001306 total=-56.6153 maxDD=56.6186 Sharpe=-15.987 t_trade=-49.37 t_day=-42.16 t_gate=-49.37 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=43343 win=0.1977 net/trade=-0.002416 total=-104.7364 maxDD=104.7375 Sharpe=-24.661 t_trade=-91.33 t_day=-65.03 t_gate=-91.33 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=43343 win=0.2685 net/trade=-0.001687 total=-73.1349 maxDD=73.1374 Sharpe=-19.491 t_trade=-63.77 t_day=-51.40 t_gate=-63.77 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=43343 win=0.3182 net/trade=-0.001296 total=-56.1535 maxDD=56.1568 Sharpe=-16.496 t_trade=-51.79 t_day=-43.50 t_gate=-51.79 p_rand=n/a p_shuf=n/a
- train HL_TT: n=43343 win=0.3499 net/trade=-0.001096 total=-47.5057 maxDD=47.5094 Sharpe=-13.801 t_trade=-41.42 t_day=-36.39 t_gate=-41.42 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=43343 win=0.0406 net/trade=-0.007196 total=-311.9167 maxDD=311.9167 Sharpe=-35.542 t_trade=-272.06 t_day=-93.72 t_gate=-272.06 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=43343 win=0.0081 net/trade=-0.014197 total=-615.3392 maxDD=615.3392 Sharpe=-37.669 t_trade=-536.88 t_day=-99.33 t_gate=-536.88 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=43343 win=0.0058 net/trade=-0.016197 total=-702.0313 maxDD=702.0313 Sharpe=-37.870 t_trade=-612.58 t_day=-99.86 t_gate=-612.58 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.1511, p1 trade -0.0189, loss days>=2% 1193, by side {"long": {"n": 23595, "mean_net": -0.001160272135557003, "total_return": -27.376621038467487}, "short": {"n": 19748, "mean_net": -0.0014805911310609137, "total_return": -29.238713656190924}}
- train funding row: n=43343 win=0.3182 net/trade=-0.001306 total=-56.6165 maxDD=56.6198 Sharpe=-15.988 t_trade=-49.37 t_day=-42.16 t_gate=-49.37 covered share 0.0579
- holdout HL_TT_SLIP: n=10164 win=0.2825 net/trade=-0.001063 total=-10.8093 maxDD=10.8093 Sharpe=-15.955 t_trade=-30.82 t_day=-27.55 t_gate=-30.82
- holdout HL_TT_SLIP_2X: n=10164 win=0.1494 net/trade=-0.002174 total=-22.0933 maxDD=22.0933 Sharpe=-26.780 t_trade=-62.99 t_day=-46.24 t_gate=-62.99
- holdout HL_TT_RANGE: n=10164 win=0.2245 net/trade=-0.001445 total=-14.6830 maxDD=14.6830 Sharpe=-20.421 t_trade=-41.86 t_day=-35.26 t_gate=-41.86
- holdout HL_TT_SLIP_WINS: n=10164 win=0.2825 net/trade=-0.001063 total=-10.8093 maxDD=10.8093 Sharpe=-15.955 t_trade=-30.82 t_day=-27.55 t_gate=-30.82
- holdout HL_TT: n=10164 win=0.3209 net/trade=-0.000853 total=-8.6731 maxDD=8.6731 Sharpe=-13.148 t_trade=-24.73 t_day=-22.70 t_gate=-24.73
- holdout TEAM_FLOOR: n=10164 win=0.0187 net/trade=-0.006954 total=-70.6755 maxDD=70.6755 Sharpe=-37.935 t_trade=-201.53 t_day=-65.50 t_gate=-201.53
- holdout TEAM_FLOOR_2X: n=10164 win=0.0030 net/trade=-0.013954 total=-141.8256 maxDD=141.8256 Sharpe=-39.433 t_trade=-404.49 t_day=-68.08 t_gate=-404.49
- holdout KRK_TT: n=10164 win=0.0020 net/trade=-0.015954 total=-162.1543 maxDD=162.1543 Sharpe=-39.545 t_trade=-462.50 t_day=-68.27 t_gate=-462.50
- holdout risk: worst -0.0377, p1 -0.0123, loss days>=2% 175, by side {"long": {"n": 5154, "mean_net": -0.001003557132687085, "total_return": -5.172333461869236}, "short": {"n": 5010, "mean_net": -0.0011251388388610138, "total_return": -5.636945582693679}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**b2-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0044 | exit shares null
- train HL_TT_SLIP: n=48806 win=0.3397 net/trade=-0.001235 total=-60.2995 maxDD=60.3058 Sharpe=-19.672 t_trade=-48.08 t_day=-51.87 t_gate=-51.87 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=48806 win=0.2117 net/trade=-0.002346 total=-114.4861 maxDD=114.4861 Sharpe=-36.908 t_trade=-91.30 t_day=-97.32 t_gate=-97.32 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=48806 win=0.2881 net/trade=-0.001617 total=-78.9012 maxDD=78.9041 Sharpe=-25.683 t_trade=-62.92 t_day=-67.72 t_gate=-67.72 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=48806 win=0.3397 net/trade=-0.001229 total=-59.9729 maxDD=59.9793 Sharpe=-20.557 t_trade=-51.11 t_day=-54.21 t_gate=-54.21 p_rand=n/a p_shuf=n/a
- train HL_TT: n=48806 win=0.3720 net/trade=-0.001025 total=-50.0417 maxDD=50.0499 Sharpe=-16.332 t_trade=-39.90 t_day=-43.07 t_gate=-43.07 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=48806 win=0.0404 net/trade=-0.007126 total=-347.7807 maxDD=347.7807 Sharpe=-92.314 t_trade=-277.46 t_day=-243.43 t_gate=-277.46 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=48806 win=0.0083 net/trade=-0.014126 total=-689.4485 maxDD=689.4485 Sharpe=-122.995 t_trade=-550.36 t_day=-324.33 t_gate=-550.36 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=48806 win=0.0061 net/trade=-0.016126 total=-787.0679 maxDD=787.0679 Sharpe=-126.611 t_trade=-628.39 t_day=-333.87 t_gate=-628.39 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.1952, p1 trade -0.0193, loss days>=2% 1386, by side {"long": {"n": 25547, "mean_net": -0.0010854989224641596, "total_return": -27.731240972191888}, "short": {"n": 23259, "mean_net": -0.0014002430168282623, "total_return": -32.568252328408555}}
- train funding row: n=48806 win=0.3398 net/trade=-0.001235 total=-60.2994 maxDD=60.3056 Sharpe=-19.672 t_trade=-48.08 t_day=-51.87 t_gate=-51.87 covered share 0.0796
- holdout HL_TT_SLIP: n=20041 win=0.2911 net/trade=-0.001077 total=-21.5809 maxDD=21.5818 Sharpe=-27.728 t_trade=-47.40 t_day=-47.87 t_gate=-47.87
- holdout HL_TT_SLIP_2X: n=20041 win=0.1486 net/trade=-0.002187 total=-43.8300 maxDD=43.8300 Sharpe=-53.223 t_trade=-96.27 t_day=-91.89 t_gate=-96.27
- holdout HL_TT_RANGE: n=20041 win=0.2310 net/trade=-0.001458 total=-29.2188 maxDD=29.2188 Sharpe=-36.991 t_trade=-64.17 t_day=-63.87 t_gate=-64.17
- holdout HL_TT_SLIP_WINS: n=20041 win=0.2911 net/trade=-0.001077 total=-21.5809 maxDD=21.5818 Sharpe=-27.728 t_trade=-47.40 t_day=-47.87 t_gate=-47.87
- holdout HL_TT: n=20041 win=0.3305 net/trade=-0.000867 total=-17.3691 maxDD=17.3706 Sharpe=-22.447 t_trade=-38.15 t_day=-38.75 t_gate=-38.75
- holdout TEAM_FLOOR: n=20041 win=0.0144 net/trade=-0.006967 total=-139.6209 maxDD=139.6209 Sharpe=-108.061 t_trade=-306.74 t_day=-186.57 t_gate=-306.74
- holdout TEAM_FLOOR_2X: n=20041 win=0.0019 net/trade=-0.013967 total=-279.9098 maxDD=279.9098 Sharpe=-123.808 t_trade=-615.19 t_day=-213.76 t_gate=-615.19
- holdout KRK_TT: n=20041 win=0.0010 net/trade=-0.015967 total=-319.9924 maxDD=319.9924 Sharpe=-125.230 t_trade=-703.36 t_day=-216.21 t_gate=-703.36
- holdout risk: worst -0.0490, p1 -0.0115, loss days>=2% 502, by side {"long": {"n": 10300, "mean_net": -0.001050371093707424, "total_return": -10.818822265186467}, "short": {"n": 9741, "mean_net": -0.001104825683818666, "total_return": -10.762106986077626}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**c1-x5** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0081 | exit shares null
- train HL_TT_SLIP: n=55395 win=0.2310 net/trade=-0.000956 total=-52.9610 maxDD=52.9633 Sharpe=-18.479 t_trade=-56.12 t_day=-48.73 t_gate=-56.12 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=55395 win=0.1341 net/trade=-0.002066 total=-114.4612 maxDD=114.4612 Sharpe=-28.699 t_trade=-121.28 t_day=-75.68 t_gate=-121.28 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=55395 win=0.1884 net/trade=-0.001337 total=-74.0734 maxDD=74.0734 Sharpe=-23.243 t_trade=-78.49 t_day=-61.29 t_gate=-78.49 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=55395 win=0.2310 net/trade=-0.000964 total=-53.3790 maxDD=53.3813 Sharpe=-19.585 t_trade=-60.24 t_day=-51.64 t_gate=-60.24 p_rand=n/a p_shuf=n/a
- train HL_TT: n=55395 win=0.2607 net/trade=-0.000746 total=-41.3186 maxDD=41.3482 Sharpe=-15.132 t_trade=-43.79 t_day=-39.90 t_gate=-43.79 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=55395 win=0.0290 net/trade=-0.006846 total=-379.2443 maxDD=379.2443 Sharpe=-34.648 t_trade=-401.60 t_day=-91.36 t_gate=-401.60 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=55395 win=0.0080 net/trade=-0.013847 total=-767.0280 maxDD=767.0280 Sharpe=-35.035 t_trade=-811.56 t_day=-92.39 t_gate=-811.56 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=55395 win=0.0058 net/trade=-0.015847 total=-877.8233 maxDD=877.8233 Sharpe=-35.049 t_trade=-928.56 t_day=-92.42 t_gate=-928.56 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.1324, p1 trade -0.0099, loss days>=2% 1248, by side {"long": {"n": 25295, "mean_net": -0.0008363087853478729, "total_return": -21.154430725374446}, "short": {"n": 30100, "mean_net": -0.00105669558338644, "total_return": -31.806537059931845}}
- train funding row: n=55395 win=0.2310 net/trade=-0.000956 total=-52.9609 maxDD=52.9632 Sharpe=-18.479 t_trade=-56.12 t_day=-48.73 t_gate=-56.12 covered share 0.0558
- holdout HL_TT_SLIP: n=12099 win=0.1827 net/trade=-0.001108 total=-13.4085 maxDD=13.5058 Sharpe=-21.997 t_trade=-51.13 t_day=-37.98 t_gate=-51.13
- holdout HL_TT_SLIP_2X: n=12099 win=0.0893 net/trade=-0.002218 total=-26.8405 maxDD=26.9079 Sharpe=-29.974 t_trade=-102.34 t_day=-51.75 t_gate=-102.34
- holdout HL_TT_RANGE: n=12099 win=0.1408 net/trade=-0.001489 total=-18.0196 maxDD=18.1055 Sharpe=-25.806 t_trade=-68.71 t_day=-44.55 t_gate=-68.71
- holdout HL_TT_SLIP_WINS: n=12099 win=0.1827 net/trade=-0.001108 total=-13.4085 maxDD=13.5058 Sharpe=-21.997 t_trade=-51.13 t_day=-37.98 t_gate=-51.13
- holdout HL_TT: n=12099 win=0.2108 net/trade=-0.000898 total=-10.8657 maxDD=10.9693 Sharpe=-19.155 t_trade=-41.43 t_day=-33.07 t_gate=-41.43
- holdout TEAM_FLOOR: n=12099 win=0.0141 net/trade=-0.006998 total=-84.6708 maxDD=84.6913 Sharpe=-34.959 t_trade=-322.73 t_day=-60.36 t_gate=-322.73
- holdout TEAM_FLOOR_2X: n=12099 win=0.0019 net/trade=-0.013998 total=-169.3651 maxDD=169.3708 Sharpe=-35.555 t_trade=-645.18 t_day=-61.39 t_gate=-645.18
- holdout KRK_TT: n=12099 win=0.0012 net/trade=-0.015998 total=-193.5635 maxDD=193.5652 Sharpe=-35.608 t_trade=-737.24 t_day=-61.48 t_gate=-737.24
- holdout risk: worst -0.0373, p1 -0.0072, loss days>=2% 201, by side {"long": {"n": 5948, "mean_net": -0.001075892974293519, "total_return": -6.3994114110978515}, "short": {"n": 6151, "mean_net": -0.0011394995678633973, "total_return": -7.009061841927757}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

### BTC-USD: variants with train gates passed or research pass: none

## ETH-USD

Buy-and-hold train: {"ret": 265.9938725490196, "max_dd_frac": 0.940116304238034, "sharpe": 1.302535322780619}; holdout: {"ret": -0.3547115252214622, "max_dd_frac": 0.7090001738684064, "sharpe": 0.09751970976416074}
Costs per side: {"HL_TT": 0.00045, "HL_MM": 0.00015, "HL_TT_SLIP": 0.000602448175248532, "HL_TT_SLIP_2X": 0.001204896350497064, "HL_TT_RANGE": 0.0008487929649342107, "TEAM_FLOOR": 0.0035, "TEAM_FLOOR_2X": 0.007, "KRK_TT": 0.008, "KRK_TT_2X": 0.016, "KRK_MM": 0.004}

Variants 42; underpowered (n<100 on gate row) 0; train gates pass (n, net>0, t_gate>3, Holm<0.05) 0; holdout confirm (t>3) 0; RESEARCH-ONLY pass 0; cost-fragile 0; bad-print sensitive 0; robust to 2x 0; TEAM_FLOOR pass 0; Kraken floor pass 0; TRADABLE-CANDIDATE 0.

By signal family (train, gate row HL_TT_SLIP): positive-net variants / total; best t_gate

| family | variants | net>0 | best t_gate (variant) | train_pass | research pass |
|---|---|---|---|---|---|
| a MOM | 12 | 0 | -60.38 (a2-x15) | 0 | 0 |
| b MR | 12 | 0 | -52.44 (b2-x15) | 0 | 0 |
| c PULSE | 12 | 0 | -30.31 (c1-x15) | 0 | 0 |
| r1 Kalman | 6 | 0 | -46.52 (r1-x15) | 0 | 0 |

### ETH-USD: top 5 variants by train t_gate on HL_TT_SLIP

**c1-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0465 | exit shares null
- train HL_TT_SLIP: n=43966 win=0.3275 net/trade=-0.000947 total=-41.6375 maxDD=41.6811 Sharpe=-11.299 t_trade=-30.31 t_day=-29.79 t_gate=-30.31 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=43966 win=0.2291 net/trade=-0.002152 total=-94.6157 maxDD=94.6501 Sharpe=-21.565 t_trade=-68.88 t_day=-56.87 t_gate=-68.88 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=43966 win=0.2829 net/trade=-0.001440 total=-63.3006 maxDD=63.3398 Sharpe=-16.169 t_trade=-46.08 t_day=-42.64 t_gate=-46.08 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=43966 win=0.3275 net/trade=-0.000956 total=-42.0169 maxDD=42.0606 Sharpe=-11.771 t_trade=-32.18 t_day=-31.04 t_gate=-32.18 p_rand=n/a p_shuf=n/a
- train HL_TT: n=43966 win=0.3647 net/trade=-0.000642 total=-28.2314 maxDD=28.2793 Sharpe=-7.861 t_trade=-20.55 t_day=-20.73 t_gate=-20.73 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=43966 win=0.0770 net/trade=-0.006743 total=-296.4432 maxDD=296.4591 Sharpe=-32.300 t_trade=-215.74 t_day=-85.17 t_gate=-215.74 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=43966 win=0.0245 net/trade=-0.013743 total=-604.2271 maxDD=604.2271 Sharpe=-34.010 t_trade=-439.54 t_day=-89.68 t_gate=-439.54 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=43966 win=0.0187 net/trade=-0.015743 total=-692.1654 maxDD=692.1654 Sharpe=-34.137 t_trade=-503.45 t_day=-90.02 t_gate=-503.45 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.1056, p1 trade -0.0178, loss days>=2% 1109, by side {"long": {"n": 20148, "mean_net": -0.0007679803933783663, "total_return": -15.473268965787323}, "short": {"n": 23818, "mean_net": -0.0010985049992307365, "total_return": -26.164192071677682}}
- train funding row: n=43966 win=0.3275 net/trade=-0.000947 total=-41.6371 maxDD=41.6807 Sharpe=-11.299 t_trade=-30.31 t_day=-29.79 t_gate=-30.31 covered share 0.0618
- holdout HL_TT_SLIP: n=10615 win=0.2757 net/trade=-0.001221 total=-12.9615 maxDD=13.0203 Sharpe=-13.259 t_trade=-22.02 t_day=-22.89 t_gate=-22.89
- holdout HL_TT_SLIP_2X: n=10615 win=0.1778 net/trade=-0.002426 total=-25.7526 maxDD=25.8046 Sharpe=-23.501 t_trade=-43.74 t_day=-40.58 t_gate=-43.74
- holdout HL_TT_RANGE: n=10615 win=0.2300 net/trade=-0.001714 total=-18.1918 maxDD=18.2472 Sharpe=-17.869 t_trade=-30.90 t_day=-30.85 t_gate=-30.90
- holdout HL_TT_SLIP_WINS: n=10615 win=0.2757 net/trade=-0.001216 total=-12.9131 maxDD=12.9719 Sharpe=-14.051 t_trade=-25.26 t_day=-24.26 t_gate=-25.26
- holdout HL_TT: n=10615 win=0.3092 net/trade=-0.000916 total=-9.7248 maxDD=9.7862 Sharpe=-10.145 t_trade=-16.52 t_day=-17.52 t_gate=-17.52
- holdout TEAM_FLOOR: n=10615 win=0.0536 net/trade=-0.007017 total=-74.4817 maxDD=74.5235 Sharpe=-39.255 t_trade=-126.41 t_day=-67.77 t_gate=-126.41
- holdout TEAM_FLOOR_2X: n=10615 win=0.0139 net/trade=-0.014017 total=-148.7930 maxDD=148.8280 Sharpe=-43.448 t_trade=-252.25 t_day=-75.01 t_gate=-252.25
- holdout KRK_TT: n=10615 win=0.0102 net/trade=-0.016017 total=-170.0248 maxDD=170.0578 Sharpe=-43.839 t_trade=-288.15 t_day=-75.69 t_gate=-288.15
- holdout risk: worst -0.2218, p1 -0.0133, loss days>=2% 298, by side {"long": {"n": 5078, "mean_net": -0.001045532228475839, "total_return": -5.309212656200311}, "short": {"n": 5537, "mean_net": -0.0013820285579370386, "total_return": -7.652292125297382}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**r1-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0113 | exit shares null
- train HL_TT_SLIP: n=46411 win=0.3574 net/trade=-0.001394 total=-64.6970 maxDD=64.6970 Sharpe=-17.643 t_trade=-41.52 t_day=-46.52 t_gate=-46.52 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=46411 win=0.2363 net/trade=-0.002599 total=-120.6224 maxDD=120.6224 Sharpe=-31.422 t_trade=-77.42 t_day=-82.86 t_gate=-82.86 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=46411 win=0.3028 net/trade=-0.001887 total=-87.5653 maxDD=87.5653 Sharpe=-23.493 t_trade=-56.19 t_day=-61.95 t_gate=-61.95 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=46411 win=0.3574 net/trade=-0.001401 total=-65.0434 maxDD=65.0434 Sharpe=-18.635 t_trade=-45.95 t_day=-49.14 t_gate=-49.14 p_rand=n/a p_shuf=n/a
- train HL_TT: n=46411 win=0.3956 net/trade=-0.001089 total=-50.5453 maxDD=50.5453 Sharpe=-13.896 t_trade=-32.43 t_day=-36.64 t_gate=-36.64 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=46411 win=0.0630 net/trade=-0.007190 total=-333.6771 maxDD=333.6771 Sharpe=-65.572 t_trade=-214.28 t_day=-172.91 t_gate=-214.28 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=46411 win=0.0165 net/trade=-0.014190 total=-658.5826 maxDD=658.5826 Sharpe=-83.660 t_trade=-423.31 t_day=-220.61 t_gate=-423.31 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=46411 win=0.0124 net/trade=-0.016190 total=-751.4127 maxDD=751.4127 Sharpe=-85.907 t_trade=-483.10 t_day=-226.53 t_gate=-483.10 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.1255, p1 trade -0.0232, loss days>=2% 1452, by side {"long": {"n": 23683, "mean_net": -0.0012184969623770337, "total_return": -28.85766355997529}, "short": {"n": 22728, "mean_net": -0.001576882324089949, "total_return": -35.83938146191636}}
- train funding row: n=46411 win=0.3573 net/trade=-0.001394 total=-64.6961 maxDD=64.6961 Sharpe=-17.642 t_trade=-41.52 t_day=-46.52 t_gate=-46.52 covered share 0.0806
- holdout HL_TT_SLIP: n=19572 win=0.3401 net/trade=-0.001235 total=-24.1693 maxDD=24.1693 Sharpe=-22.672 t_trade=-39.07 t_day=-39.14 t_gate=-39.14
- holdout HL_TT_SLIP_2X: n=19572 win=0.1971 net/trade=-0.002440 total=-47.7517 maxDD=47.7517 Sharpe=-42.461 t_trade=-77.20 t_day=-73.31 t_gate=-77.20
- holdout HL_TT_RANGE: n=19572 win=0.2714 net/trade=-0.001728 total=-33.8123 maxDD=33.8123 Sharpe=-31.130 t_trade=-54.66 t_day=-53.75 t_gate=-54.66
- holdout HL_TT_SLIP_WINS: n=19572 win=0.3401 net/trade=-0.001226 total=-23.9950 maxDD=23.9950 Sharpe=-23.095 t_trade=-40.13 t_day=-39.87 t_gate=-40.13
- holdout HL_TT: n=19572 win=0.3919 net/trade=-0.000930 total=-18.2019 maxDD=18.2019 Sharpe=-17.230 t_trade=-29.42 t_day=-29.75 t_gate=-29.75
- holdout TEAM_FLOOR: n=19572 win=0.0267 net/trade=-0.007030 total=-137.5917 maxDD=137.5917 Sharpe=-87.961 t_trade=-222.51 t_day=-151.87 t_gate=-222.51
- holdout TEAM_FLOOR_2X: n=19572 win=0.0039 net/trade=-0.014030 total=-274.5965 maxDD=274.5965 Sharpe=-108.848 t_trade=-444.29 t_day=-187.93 t_gate=-444.29
- holdout KRK_TT: n=19572 win=0.0027 net/trade=-0.016030 total=-313.7407 maxDD=313.7407 Sharpe=-111.253 t_trade=-507.69 t_day=-192.08 t_gate=-507.69
- holdout risk: worst -0.1230, p1 -0.0158, loss days>=2% 564, by side {"long": {"n": 10068, "mean_net": -0.0012233739885994645, "total_return": -12.316929317219408}, "short": {"n": 9504, "mean_net": -0.0012470955437900277, "total_return": -11.852396048180424}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**c2-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0465 | exit shares null
- train HL_TT_SLIP: n=43966 win=0.3373 net/trade=-0.001463 total=-64.3190 maxDD=64.3210 Sharpe=-15.860 t_trade=-46.83 t_day=-41.82 t_gate=-46.83 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=43966 win=0.2226 net/trade=-0.002668 total=-117.2973 maxDD=117.2975 Sharpe=-23.467 t_trade=-85.41 t_day=-61.88 t_gate=-85.41 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=43966 win=0.2849 net/trade=-0.001956 total=-85.9822 maxDD=85.9831 Sharpe=-19.539 t_trade=-62.61 t_day=-51.52 t_gate=-62.61 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=43966 win=0.3373 net/trade=-0.001450 total=-63.7529 maxDD=63.7549 Sharpe=-16.197 t_trade=-48.91 t_day=-42.71 t_gate=-48.91 p_rand=n/a p_shuf=n/a
- train HL_TT: n=43966 win=0.3748 net/trade=-0.001158 total=-50.9130 maxDD=50.9205 Sharpe=-13.129 t_trade=-37.07 t_day=-34.62 t_gate=-37.07 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=43966 win=0.0600 net/trade=-0.007258 total=-319.1248 maxDD=319.1248 Sharpe=-31.772 t_trade=-232.43 t_day=-83.78 t_gate=-232.43 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=43966 win=0.0146 net/trade=-0.014259 total=-626.9087 maxDD=626.9087 Sharpe=-33.560 t_trade=-456.78 t_day=-88.50 t_gate=-456.78 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=43966 win=0.0112 net/trade=-0.016259 total=-714.8470 maxDD=714.8470 Sharpe=-33.729 t_trade=-520.91 t_day=-88.94 t_gate=-520.91 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.1879, p1 trade -0.0223, loss days>=2% 1299, by side {"long": {"n": 23818, "mean_net": -0.0013111595883941922, "total_return": -31.22919907637287}, "short": {"n": 20148, "mean_net": -0.0016423390634010297, "total_return": -33.08984744940395}}
- train funding row: n=43966 win=0.3373 net/trade=-0.001463 total=-64.3195 maxDD=64.3212 Sharpe=-15.860 t_trade=-46.83 t_day=-41.82 t_gate=-46.83 covered share 0.0618
- holdout HL_TT_SLIP: n=10615 win=0.3501 net/trade=-0.001189 total=-12.6206 maxDD=12.6206 Sharpe=-12.983 t_trade=-21.45 t_day=-22.41 t_gate=-22.41
- holdout HL_TT_SLIP_2X: n=10615 win=0.2129 net/trade=-0.002394 total=-25.4117 maxDD=25.4117 Sharpe=-23.397 t_trade=-43.19 t_day=-40.40 t_gate=-43.19
- holdout HL_TT_RANGE: n=10615 win=0.2837 net/trade=-0.001682 total=-17.8509 maxDD=17.8509 Sharpe=-17.661 t_trade=-30.34 t_day=-30.49 t_gate=-30.49
- holdout HL_TT_SLIP_WINS: n=10615 win=0.3501 net/trade=-0.001191 total=-12.6474 maxDD=12.6474 Sharpe=-13.934 t_trade=-24.77 t_day=-24.06 t_gate=-24.77
- holdout HL_TT: n=10615 win=0.3961 net/trade=-0.000884 total=-9.3839 maxDD=9.3839 Sharpe=-9.832 t_trade=-15.95 t_day=-16.97 t_gate=-16.97
- holdout TEAM_FLOOR: n=10615 win=0.0381 net/trade=-0.006985 total=-74.1408 maxDD=74.1408 Sharpe=-39.413 t_trade=-126.11 t_day=-68.05 t_gate=-126.11
- holdout TEAM_FLOOR_2X: n=10615 win=0.0062 net/trade=-0.013985 total=-148.4521 maxDD=148.4521 Sharpe=-43.577 t_trade=-252.80 t_day=-75.24 t_gate=-252.80
- holdout KRK_TT: n=10615 win=0.0043 net/trade=-0.015985 total=-169.6839 maxDD=169.6839 Sharpe=-43.957 t_trade=-289.04 t_day=-75.89 t_gate=-289.04
- holdout risk: worst -0.1682, p1 -0.0174, loss days>=2% 273, by side {"long": {"n": 5537, "mean_net": -0.0010279774405067305, "total_return": -5.691911088085766}, "short": {"n": 5078, "mean_net": -0.0013644526055174877, "total_return": -6.928690330817802}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**c1-x5** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0477 | exit shares null
- train HL_TT_SLIP: n=57084 win=0.2644 net/trade=-0.000982 total=-56.0558 maxDD=56.0829 Sharpe=-16.478 t_trade=-51.15 t_day=-43.45 t_gate=-51.15 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=57084 win=0.1583 net/trade=-0.002187 total=-124.8399 maxDD=124.8466 Sharpe=-25.576 t_trade=-113.92 t_day=-67.44 t_gate=-113.92 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=57084 win=0.2134 net/trade=-0.001475 total=-84.1820 maxDD=84.1971 Sharpe=-21.460 t_trade=-76.82 t_day=-56.59 t_gate=-76.82 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=57084 win=0.2644 net/trade=-0.000986 total=-56.3098 maxDD=56.3369 Sharpe=-16.926 t_trade=-53.26 t_day=-44.63 t_gate=-53.26 p_rand=n/a p_shuf=n/a
- train HL_TT: n=57084 win=0.3086 net/trade=-0.000677 total=-38.6501 maxDD=38.6902 Sharpe=-12.198 t_trade=-35.27 t_day=-32.17 t_gate=-35.27 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=57084 win=0.0399 net/trade=-0.006777 total=-386.8817 maxDD=386.8817 Sharpe=-30.479 t_trade=-352.93 t_day=-80.37 t_gate=-352.93 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=57084 win=0.0110 net/trade=-0.013778 total=-786.4918 maxDD=786.4918 Sharpe=-30.923 t_trade=-717.15 t_day=-81.54 t_gate=-717.15 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=57084 win=0.0083 net/trade=-0.015778 total=-900.6661 maxDD=900.6661 Sharpe=-30.947 t_trade=-821.16 t_day=-81.61 t_gate=-821.16 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.0886, p1 trade -0.0120, loss days>=2% 1285, by side {"long": {"n": 26289, "mean_net": -0.0008430240470705595, "total_return": -22.16225917343794}, "short": {"n": 30795, "mean_net": -0.0011006170444221779, "total_return": -33.89350188298097}}
- train funding row: n=57084 win=0.2644 net/trade=-0.000982 total=-56.0562 maxDD=56.0834 Sharpe=-16.479 t_trade=-51.16 t_day=-43.45 t_gate=-51.16 covered share 0.0590
- holdout HL_TT_SLIP: n=12628 win=0.2286 net/trade=-0.001218 total=-15.3820 maxDD=15.4377 Sharpe=-19.577 t_trade=-36.45 t_day=-33.80 t_gate=-36.45
- holdout HL_TT_SLIP_2X: n=12628 win=0.1326 net/trade=-0.002423 total=-30.5983 maxDD=30.6467 Sharpe=-30.320 t_trade=-72.49 t_day=-52.35 t_gate=-72.49
- holdout HL_TT_RANGE: n=12628 win=0.1803 net/trade=-0.001711 total=-21.6040 maxDD=21.6567 Sharpe=-24.965 t_trade=-51.19 t_day=-43.10 t_gate=-51.19
- holdout HL_TT_SLIP_WINS: n=12628 win=0.2286 net/trade=-0.001214 total=-15.3272 maxDD=15.3829 Sharpe=-20.240 t_trade=-38.85 t_day=-34.94 t_gate=-38.85
- holdout HL_TT: n=12628 win=0.2650 net/trade=-0.000913 total=-11.5316 maxDD=11.5904 Sharpe=-15.430 t_trade=-27.33 t_day=-26.64 t_gate=-27.33
- holdout TEAM_FLOOR: n=12628 win=0.0282 net/trade=-0.007013 total=-88.5664 maxDD=88.6030 Sharpe=-39.566 t_trade=-209.69 t_day=-68.31 t_gate=-209.69
- holdout TEAM_FLOOR_2X: n=12628 win=0.0056 net/trade=-0.014014 total=-176.9669 maxDD=176.9897 Sharpe=-41.017 t_trade=-418.56 t_day=-70.82 t_gate=-418.56
- holdout KRK_TT: n=12628 win=0.0043 net/trade=-0.016014 total=-202.2242 maxDD=202.2431 Sharpe=-41.134 t_trade=-478.16 t_day=-71.02 t_gate=-478.16
- holdout risk: worst -0.1381, p1 -0.0097, loss days>=2% 319, by side {"long": {"n": 6073, "mean_net": -0.0011114012951699054, "total_return": -6.749540065566835}, "short": {"n": 6555, "mean_net": -0.001316933416986787, "total_return": -8.632498548348389}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**b2-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0205 | exit shares null
- train HL_TT_SLIP: n=48824 win=0.3538 net/trade=-0.001532 total=-74.7782 maxDD=74.7863 Sharpe=-19.885 t_trade=-48.25 t_day=-52.44 t_gate=-52.44 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=48824 win=0.2325 net/trade=-0.002737 total=-133.6118 maxDD=133.6163 Sharpe=-35.164 t_trade=-86.22 t_day=-92.72 t_gate=-92.72 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=48824 win=0.2993 net/trade=-0.002024 total=-98.8356 maxDD=98.8423 Sharpe=-26.211 t_trade=-63.77 t_day=-69.12 t_gate=-69.12 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=48824 win=0.3538 net/trade=-0.001522 total=-74.3097 maxDD=74.3179 Sharpe=-20.895 t_trade=-52.08 t_day=-55.10 t_gate=-55.10 p_rand=n/a p_shuf=n/a
- train HL_TT: n=48824 win=0.3935 net/trade=-0.001227 total=-59.8905 maxDD=59.8995 Sharpe=-15.936 t_trade=-38.64 t_day=-42.02 t_gate=-42.02 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=48824 win=0.0588 net/trade=-0.007327 total=-357.7459 maxDD=357.7459 Sharpe=-82.267 t_trade=-230.98 t_day=-216.93 t_gate=-230.98 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=48824 win=0.0139 net/trade=-0.014328 total=-699.5473 maxDD=699.5473 Sharpe=-116.713 t_trade=-452.05 t_day=-307.77 t_gate=-452.05 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=48824 win=0.0105 net/trade=-0.016328 total=-797.2049 maxDD=797.2049 Sharpe=-121.505 t_trade=-515.27 t_day=-320.40 t_gate=-515.27 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.1910, p1 trade -0.0234, loss days>=2% 1620, by side {"long": {"n": 25665, "mean_net": -0.001329673683720493, "total_return": -34.12607509268645}, "short": {"n": 23159, "mean_net": -0.0017553478115413064, "total_return": -40.652099967485114}}
- train funding row: n=48824 win=0.3538 net/trade=-0.001532 total=-74.7765 maxDD=74.7846 Sharpe=-19.885 t_trade=-48.25 t_day=-52.44 t_gate=-52.44 covered share 0.0836
- holdout HL_TT_SLIP: n=21024 win=0.3457 net/trade=-0.001189 total=-25.0060 maxDD=25.0069 Sharpe=-21.776 t_trade=-35.97 t_day=-37.60 t_gate=-37.60
- holdout HL_TT_SLIP_2X: n=21024 win=0.1994 net/trade=-0.002394 total=-50.3383 maxDD=50.3383 Sharpe=-42.750 t_trade=-72.43 t_day=-73.81 t_gate=-73.81
- holdout HL_TT_RANGE: n=21024 win=0.2763 net/trade=-0.001682 total=-35.3645 maxDD=35.3649 Sharpe=-30.569 t_trade=-50.88 t_day=-52.78 t_gate=-52.78
- holdout HL_TT_SLIP_WINS: n=21024 win=0.3457 net/trade=-0.001189 total=-25.0019 maxDD=25.0028 Sharpe=-23.432 t_trade=-39.62 t_day=-40.46 t_gate=-40.46
- holdout HL_TT: n=21024 win=0.3945 net/trade=-0.000885 total=-18.5958 maxDD=18.5969 Sharpe=-16.234 t_trade=-26.75 t_day=-28.03 t_gate=-28.03
- holdout TEAM_FLOOR: n=21024 win=0.0274 net/trade=-0.006985 total=-146.8447 maxDD=146.8447 Sharpe=-97.792 t_trade=-211.42 t_day=-168.84 t_gate=-211.42
- holdout TEAM_FLOOR_2X: n=21024 win=0.0045 net/trade=-0.013985 total=-294.0156 maxDD=294.0156 Sharpe=-126.064 t_trade=-423.70 t_day=-217.65 t_gate=-423.70
- holdout KRK_TT: n=21024 win=0.0026 net/trade=-0.015985 total=-336.0645 maxDD=336.0645 Sharpe=-129.235 t_trade=-484.42 t_day=-223.13 t_gate=-484.42
- holdout risk: worst -0.1682, p1 -0.0155, loss days>=2% 610, by side {"long": {"n": 10971, "mean_net": -0.0011519979995168424, "total_return": -12.638570052699277}, "short": {"n": 10053, "mean_net": -0.0012302249925946781, "total_return": -12.3674518505543}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

### ETH-USD: variants with train gates passed or research pass: none

## SOL-USD

Buy-and-hold train: {"ret": 2.2027160493827163, "max_dd_frac": 0.9627458330595952, "sharpe": 0.826999299019035}; holdout: {"ret": -0.5648754914809961, "max_dd_frac": 0.7720148650832122, "sharpe": -0.371973264087421}
Costs per side: {"HL_TT": 0.00045, "HL_MM": 0.00015, "HL_TT_SLIP": 0.0006775007287878363, "HL_TT_SLIP_2X": 0.0013550014575756727, "HL_TT_RANGE": 0.0011467022758940451, "TEAM_FLOOR": 0.0035, "TEAM_FLOOR_2X": 0.007, "KRK_TT": 0.008, "KRK_TT_2X": 0.016, "KRK_MM": 0.004}

Variants 42; underpowered (n<100 on gate row) 0; train gates pass (n, net>0, t_gate>3, Holm<0.05) 0; holdout confirm (t>3) 0; RESEARCH-ONLY pass 0; cost-fragile 0; bad-print sensitive 0; robust to 2x 0; TEAM_FLOOR pass 0; Kraken floor pass 0; TRADABLE-CANDIDATE 0.

By signal family (train, gate row HL_TT_SLIP): positive-net variants / total; best t_gate

| family | variants | net>0 | best t_gate (variant) | train_pass | research pass |
|---|---|---|---|---|---|
| a MOM | 12 | 0 | -68.08 (a2-x15) | 0 | 0 |
| b MR | 12 | 0 | -31.07 (b2-x15) | 0 | 0 |
| c PULSE | 12 | 0 | -16.05 (c1-x15) | 0 | 0 |
| r1 Kalman | 6 | 0 | -29.26 (r1-x15) | 0 | 0 |

### SOL-USD: top 5 variants by train t_gate on HL_TT_SLIP

**c1-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0106 | exit shares null
- train HL_TT_SLIP: n=10299 win=0.3536 net/trade=-0.001353 total=-13.9396 maxDD=13.9730 Sharpe=-7.687 t_trade=-16.05 t_day=-15.05 t_gate=-16.05 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=10299 win=0.2646 net/trade=-0.002709 total=-27.8959 maxDD=27.8980 Sharpe=-14.644 t_trade=-32.13 t_day=-28.67 t_gate=-32.13 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=10299 win=0.2890 net/trade=-0.002292 total=-23.6050 maxDD=23.6100 Sharpe=-12.614 t_trade=-27.18 t_day=-24.69 t_gate=-27.18 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=10299 win=0.3536 net/trade=-0.001406 total=-14.4773 maxDD=14.5049 Sharpe=-8.644 t_trade=-18.21 t_day=-16.92 t_gate=-18.21 p_rand=n/a p_shuf=n/a
- train HL_TT: n=10299 win=0.3852 net/trade=-0.000898 total=-9.2532 maxDD=9.3495 Sharpe=-5.156 t_trade=-10.66 t_day=-10.09 t_gate=-10.66 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=10299 win=0.1131 net/trade=-0.006999 total=-72.0822 maxDD=72.0822 Sharpe=-29.239 t_trade=-83.02 t_day=-57.24 t_gate=-83.02 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=10299 win=0.0358 net/trade=-0.014000 total=-144.1812 maxDD=144.1812 Sharpe=-37.800 t_trade=-166.08 t_day=-74.00 t_gate=-166.08 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=10299 win=0.0277 net/trade=-0.016000 total=-164.7809 maxDD=164.7809 Sharpe=-38.851 t_trade=-189.81 t_day=-76.06 t_gate=-189.81 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.0867, p1 trade -0.0213, loss days>=2% 392, by side {"long": {"n": 4904, "mean_net": -0.0011805994066982383, "total_return": -5.789659490448161}, "short": {"n": 5395, "mean_net": -0.0015106515287067216, "total_return": -8.149964997372763}}
- train funding row: n=10299 win=0.3537 net/trade=-0.001354 total=-13.9409 maxDD=13.9743 Sharpe=-7.687 t_trade=-16.05 t_day=-15.05 t_gate=-16.05 covered share 0.4651
- holdout HL_TT_SLIP: n=5617 win=0.2831 net/trade=-0.001301 total=-7.3069 maxDD=7.3847 Sharpe=-14.015 t_trade=-19.05 t_day=-17.95 t_gate=-19.05
- holdout HL_TT_SLIP_2X: n=5617 win=0.1752 net/trade=-0.002656 total=-14.9184 maxDD=14.9835 Sharpe=-23.605 t_trade=-38.90 t_day=-30.24 t_gate=-38.90
- holdout HL_TT_RANGE: n=5617 win=0.2044 net/trade=-0.002239 total=-12.5782 maxDD=12.6450 Sharpe=-21.214 t_trade=-32.79 t_day=-27.18 t_gate=-32.79
- holdout HL_TT_SLIP_WINS: n=5617 win=0.2831 net/trade=-0.001295 total=-7.2753 maxDD=7.3405 Sharpe=-13.963 t_trade=-19.51 t_day=-17.89 t_gate=-19.51
- holdout HL_TT: n=5617 win=0.3372 net/trade=-0.000846 total=-4.7509 maxDD=4.8523 Sharpe=-9.556 t_trade=-12.39 t_day=-12.24 t_gate=-12.39
- holdout TEAM_FLOOR: n=5617 win=0.0554 net/trade=-0.006946 total=-39.0170 maxDD=39.0742 Sharpe=-33.715 t_trade=-101.72 t_day=-43.19 t_gate=-101.72
- holdout TEAM_FLOOR_2X: n=5617 win=0.0148 net/trade=-0.013947 total=-78.3387 maxDD=78.3891 Sharpe=-36.441 t_trade=-204.21 t_day=-46.68 t_gate=-204.21
- holdout KRK_TT: n=5617 win=0.0103 net/trade=-0.015947 total=-89.5735 maxDD=89.6219 Sharpe=-36.699 t_trade=-233.48 t_day=-47.01 t_gate=-233.48
- holdout risk: worst -0.0955, p1 -0.0136, loss days>=2% 168, by side {"long": {"n": 2687, "mean_net": -0.0011536862787046825, "total_return": -3.0999550308794817}, "short": {"n": 2930, "mean_net": -0.0014358011122939135, "total_return": -4.206897259021167}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**c2-x15** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0106 | exit shares null
- train HL_TT_SLIP: n=10299 win=0.4160 net/trade=-0.001357 total=-13.9730 maxDD=14.0008 Sharpe=-7.772 t_trade=-16.09 t_day=-15.22 t_gate=-16.09 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=10299 win=0.3052 net/trade=-0.002712 total=-27.9293 maxDD=27.9449 Sharpe=-14.895 t_trade=-32.16 t_day=-29.16 t_gate=-32.16 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=10299 win=0.3341 net/trade=-0.002295 total=-23.6384 maxDD=23.6569 Sharpe=-12.807 t_trade=-27.22 t_day=-25.07 t_gate=-27.22 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=10299 win=0.4160 net/trade=-0.001297 total=-13.3601 maxDD=13.3879 Sharpe=-8.095 t_trade=-16.86 t_day=-15.85 t_gate=-16.86 p_rand=n/a p_shuf=n/a
- train HL_TT: n=10299 win=0.4570 net/trade=-0.000902 total=-9.2865 maxDD=9.3189 Sharpe=-5.205 t_trade=-10.69 t_day=-10.19 t_gate=-10.69 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=10299 win=0.1118 net/trade=-0.007002 total=-72.1156 maxDD=72.1156 Sharpe=-29.981 t_trade=-83.04 t_day=-58.70 t_gate=-83.04 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=10299 win=0.0292 net/trade=-0.014003 total=-144.2145 maxDD=144.2145 Sharpe=-38.590 t_trade=-166.03 t_day=-75.55 t_gate=-166.03 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=10299 win=0.0195 net/trade=-0.016003 total=-164.8142 maxDD=164.8142 Sharpe=-39.599 t_trade=-189.74 t_day=-77.53 t_gate=-189.74 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.1533, p1 trade -0.0262, loss days>=2% 354, by side {"long": {"n": 5395, "mean_net": -0.0011995621497256019, "total_return": -6.471637797769622}, "short": {"n": 4904, "mean_net": -0.0015296399836984011, "total_return": -7.50135448005696}}
- train funding row: n=10299 win=0.4159 net/trade=-0.001357 total=-13.9717 maxDD=13.9995 Sharpe=-7.771 t_trade=-16.09 t_day=-15.21 t_gate=-16.09 covered share 0.4651
- holdout HL_TT_SLIP: n=5617 win=0.3269 net/trade=-0.001409 total=-7.9163 maxDD=7.9204 Sharpe=-15.515 t_trade=-20.64 t_day=-19.88 t_gate=-20.64
- holdout HL_TT_SLIP_2X: n=5617 win=0.1894 net/trade=-0.002764 total=-15.5279 maxDD=15.5291 Sharpe=-25.308 t_trade=-40.49 t_day=-32.42 t_gate=-40.49
- holdout HL_TT_RANGE: n=5617 win=0.2211 net/trade=-0.002348 total=-13.1877 maxDD=13.1893 Sharpe=-22.885 t_trade=-34.39 t_day=-29.32 t_gate=-34.39
- holdout HL_TT_SLIP_WINS: n=5617 win=0.3269 net/trade=-0.001413 total=-7.9395 maxDD=7.9437 Sharpe=-15.643 t_trade=-21.32 t_day=-20.04 t_gate=-21.32
- holdout HL_TT: n=5617 win=0.3927 net/trade=-0.000954 total=-5.3604 maxDD=5.3677 Sharpe=-10.952 t_trade=-13.98 t_day=-14.03 t_gate=-14.03
- holdout TEAM_FLOOR: n=5617 win=0.0443 net/trade=-0.007055 total=-39.6264 maxDD=39.6264 Sharpe=-35.027 t_trade=-103.33 t_day=-44.87 t_gate=-103.33
- holdout TEAM_FLOOR_2X: n=5617 win=0.0068 net/trade=-0.014055 total=-78.9482 maxDD=78.9482 Sharpe=-37.206 t_trade=-205.89 t_day=-47.66 t_gate=-205.89
- holdout KRK_TT: n=5617 win=0.0037 net/trade=-0.016055 total=-90.1829 maxDD=90.1829 Sharpe=-37.378 t_trade=-235.19 t_day=-47.88 t_gate=-235.19
- holdout risk: worst -0.0652, p1 -0.0175, loss days>=2% 175, by side {"long": {"n": 2930, "mean_net": -0.0012743112123823138, "total_return": -3.733731852280179}, "short": {"n": 2687, "mean_net": -0.0015565896037430076, "total_return": -4.182556265257461}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**c1-xB**  | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0059 | exit shares {"stop": 0.36362918509159825, "target": 0.2326279216677195, "time": 0.40374289324068224}
- train HL_TT_SLIP: n=12664 win=0.3722 net/trade=-0.001286 total=-16.2799 maxDD=16.3412 Sharpe=-10.093 t_trade=-20.56 t_day=-19.76 t_gate=-20.56 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=12664 win=0.3079 net/trade=-0.002641 total=-33.4412 maxDD=33.4424 Sharpe=-18.977 t_trade=-42.24 t_day=-37.15 t_gate=-42.24 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=12664 win=0.3269 net/trade=-0.002224 total=-28.1649 maxDD=28.1675 Sharpe=-16.515 t_trade=-35.58 t_day=-32.33 t_gate=-35.58 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=12664 win=0.3722 net/trade=-0.001296 total=-16.4159 maxDD=16.4771 Sharpe=-10.444 t_trade=-21.09 t_day=-20.45 t_gate=-21.09 p_rand=n/a p_shuf=n/a
- train HL_TT: n=12664 win=0.3939 net/trade=-0.000830 total=-10.5173 maxDD=10.6231 Sharpe=-6.623 t_trade=-13.29 t_day=-12.97 t_gate=-13.29 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=12664 win=0.1349 net/trade=-0.006931 total=-87.7745 maxDD=87.7745 Sharpe=-32.455 t_trade=-110.85 t_day=-63.54 t_gate=-110.85 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=12664 win=0.0257 net/trade=-0.013932 total=-176.4304 maxDD=176.4304 Sharpe=-37.019 t_trade=-222.76 t_day=-72.48 t_gate=-222.76 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=12664 win=0.0174 net/trade=-0.015932 total=-201.7607 maxDD=201.7607 Sharpe=-37.429 t_trade=-254.72 t_day=-73.28 t_gate=-254.72 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.0577, p1 trade -0.0173, loss days>=2% 398, by side {"long": {"n": 6021, "mean_net": -0.0010947859822200347, "total_return": -6.59170639894683}, "short": {"n": 6643, "mean_net": -0.0014584097672293442, "total_return": -9.688216083704534}}
- train funding row: n=12664 win=0.3722 net/trade=-0.001286 total=-16.2815 maxDD=16.3429 Sharpe=-10.095 t_trade=-20.57 t_day=-19.76 t_gate=-20.57 covered share 0.4611
- holdout HL_TT_SLIP: n=7149 win=0.3172 net/trade=-0.001314 total=-9.3910 maxDD=9.4223 Sharpe=-17.730 t_trade=-28.36 t_day=-22.71 t_gate=-28.36
- holdout HL_TT_SLIP_2X: n=7149 win=0.2049 net/trade=-0.002669 total=-19.0783 maxDD=19.1041 Sharpe=-26.283 t_trade=-57.61 t_day=-33.67 t_gate=-57.61
- holdout HL_TT_RANGE: n=7149 win=0.2325 net/trade=-0.002252 total=-16.1000 maxDD=16.1274 Sharpe=-24.435 t_trade=-48.62 t_day=-31.30 t_gate=-48.62
- holdout HL_TT_SLIP_WINS: n=7149 win=0.3172 net/trade=-0.001314 total=-9.3924 maxDD=9.4237 Sharpe=-17.754 t_trade=-28.38 t_day=-22.74 t_gate=-28.38
- holdout HL_TT: n=7149 win=0.3582 net/trade=-0.000859 total=-6.1381 maxDD=6.1752 Sharpe=-12.697 t_trade=-18.54 t_day=-16.27 t_gate=-18.54
- holdout TEAM_FLOOR: n=7149 win=0.0408 net/trade=-0.006959 total=-49.7488 maxDD=49.7575 Sharpe=-32.370 t_trade=-150.19 t_day=-41.47 t_gate=-150.19
- holdout TEAM_FLOOR_2X: n=7149 win=0.0039 net/trade=-0.013959 total=-99.7939 maxDD=99.7939 Sharpe=-33.642 t_trade=-301.13 t_day=-43.10 t_gate=-301.13
- holdout KRK_TT: n=7149 win=0.0025 net/trade=-0.015959 total=-114.0925 maxDD=114.0925 Sharpe=-33.757 t_trade=-344.23 t_day=-43.25 t_gate=-344.23
- holdout risk: worst -0.0385, p1 -0.0102, loss days>=2% 223, by side {"long": {"n": 3461, "mean_net": -0.0012252142016161013, "total_return": -4.2404663517933265}, "short": {"n": 3688, "mean_net": -0.0013965736169365293, "total_return": -5.15056349926192}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**c2-xB**  | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0064 | exit shares {"stop": 0.38995993044530125, "target": 0.1784985257427988, "time": 0.4315415438118999}
- train HL_TT_SLIP: n=13227 win=0.3940 net/trade=-0.001293 total=-17.1072 maxDD=17.1144 Sharpe=-10.193 t_trade=-21.99 t_day=-19.96 t_gate=-21.99 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=13227 win=0.3123 net/trade=-0.002648 total=-35.0311 maxDD=35.0343 Sharpe=-18.494 t_trade=-45.04 t_day=-36.21 t_gate=-45.04 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=13227 win=0.3348 net/trade=-0.002232 total=-29.5203 maxDD=29.5248 Sharpe=-16.240 t_trade=-37.95 t_day=-31.79 t_gate=-37.95 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=13227 win=0.3940 net/trade=-0.001293 total=-17.1056 maxDD=17.1128 Sharpe=-10.219 t_trade=-22.13 t_day=-20.01 t_gate=-22.13 p_rand=n/a p_shuf=n/a
- train HL_TT: n=13227 win=0.4239 net/trade=-0.000838 total=-11.0884 maxDD=11.0988 Sharpe=-6.804 t_trade=-14.26 t_day=-13.32 t_gate=-14.26 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=13227 win=0.1207 net/trade=-0.006939 total=-91.7790 maxDD=91.7790 Sharpe=-30.736 t_trade=-118.03 t_day=-60.17 t_gate=-118.03 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=13227 win=0.0263 net/trade=-0.013939 total=-184.3748 maxDD=184.3748 Sharpe=-35.463 t_trade=-237.19 t_day=-69.43 t_gate=-237.19 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=13227 win=0.0172 net/trade=-0.015939 total=-210.8307 maxDD=210.8307 Sharpe=-35.971 t_trade=-271.25 t_day=-70.42 t_gate=-271.25 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.0726, p1 trade -0.0166, loss days>=2% 400, by side {"long": {"n": 6987, "mean_net": -0.0011585166232906195, "total_return": -8.094555646931559}, "short": {"n": 6240, "mean_net": -0.0014443261571188636, "total_return": -9.012595220421709}}
- train funding row: n=13227 win=0.3940 net/trade=-0.001293 total=-17.1062 maxDD=17.1134 Sharpe=-10.193 t_trade=-21.99 t_day=-19.96 t_gate=-21.99 covered share 0.4596
- holdout HL_TT_SLIP: n=7430 win=0.3256 net/trade=-0.001345 total=-9.9965 maxDD=10.0386 Sharpe=-18.829 t_trade=-28.95 t_day=-24.12 t_gate=-28.95
- holdout HL_TT_SLIP_2X: n=7430 win=0.1913 net/trade=-0.002700 total=-20.0646 maxDD=20.1030 Sharpe=-27.497 t_trade=-58.12 t_day=-35.22 t_gate=-58.12
- holdout HL_TT_RANGE: n=7430 win=0.2258 net/trade=-0.002284 total=-16.9691 maxDD=17.0083 Sharpe=-25.659 t_trade=-49.15 t_day=-32.87 t_gate=-49.15
- holdout HL_TT_SLIP_WINS: n=7430 win=0.3256 net/trade=-0.001347 total=-10.0089 maxDD=10.0510 Sharpe=-18.716 t_trade=-29.16 t_day=-23.98 t_gate=-29.16
- holdout HL_TT: n=7430 win=0.3826 net/trade=-0.000890 total=-6.6157 maxDD=6.6596 Sharpe=-13.625 t_trade=-19.16 t_day=-17.45 t_gate=-19.16
- holdout TEAM_FLOOR: n=7430 win=0.0382 net/trade=-0.006991 total=-51.9408 maxDD=51.9736 Sharpe=-33.216 t_trade=-150.53 t_day=-42.55 t_gate=-150.53
- holdout TEAM_FLOOR_2X: n=7430 win=0.0055 net/trade=-0.013991 total=-103.9533 maxDD=103.9789 Sharpe=-34.237 t_trade=-301.52 t_day=-43.86 t_gate=-301.52
- holdout KRK_TT: n=7430 win=0.0034 net/trade=-0.015991 total=-118.8140 maxDD=118.8376 Sharpe=-34.319 t_trade=-344.71 t_day=-43.96 t_gate=-344.71
- holdout risk: worst -0.0466, p1 -0.0100, loss days>=2% 223, by side {"long": {"n": 3833, "mean_net": -0.0012534810655657786, "total_return": -4.80459292431363}, "short": {"n": 3597, "mean_net": -0.001443393173331372, "total_return": -5.191885244472945}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

**c1-x5** NON-COMPLIANT SCREEN (no stop) | tier: no edge | Holm p (m=126) 1.0000, per-coin Holm (m=42) 1.0000 | zero-volume fill/exit share 0.0101 | exit shares null
- train HL_TT_SLIP: n=11829 win=0.3052 net/trade=-0.001343 total=-15.8871 maxDD=15.8988 Sharpe=-11.671 t_trade=-24.29 t_day=-22.85 t_gate=-24.29 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_2X: n=11829 win=0.1982 net/trade=-0.002698 total=-31.9165 maxDD=31.9165 Sharpe=-21.095 t_trade=-48.79 t_day=-41.30 t_gate=-48.79 p_rand=n/a p_shuf=n/a
- train HL_TT_RANGE: n=11829 win=0.2231 net/trade=-0.002282 total=-26.9882 maxDD=26.9882 Sharpe=-18.529 t_trade=-41.26 t_day=-36.28 t_gate=-41.26 p_rand=n/a p_shuf=n/a
- train HL_TT_SLIP_WINS: n=11829 win=0.3052 net/trade=-0.001357 total=-16.0486 maxDD=16.0603 Sharpe=-12.304 t_trade=-25.63 t_day=-24.09 t_gate=-25.63 p_rand=n/a p_shuf=n/a
- train HL_TT: n=11829 win=0.3538 net/trade=-0.000888 total=-10.5046 maxDD=10.5302 Sharpe=-7.879 t_trade=-16.06 t_day=-15.43 t_gate=-16.06 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR: n=11829 win=0.0641 net/trade=-0.006988 total=-82.6661 maxDD=82.6661 Sharpe=-34.489 t_trade=-126.37 t_day=-67.52 t_gate=-126.37 p_rand=n/a p_shuf=n/a
- train TEAM_FLOOR_2X: n=11829 win=0.0159 net/trade=-0.013989 total=-165.4744 maxDD=165.4744 Sharpe=-38.831 t_trade=-252.95 t_day=-76.02 t_gate=-252.95 p_rand=n/a p_shuf=n/a
- train KRK_TT: n=11829 win=0.0123 net/trade=-0.015989 total=-189.1339 maxDD=189.1339 Sharpe=-39.225 t_trade=-289.11 t_day=-76.79 t_gate=-289.11 p_rand=n/a p_shuf=n/a
- train risk (gate row): worst trade -0.0841, p1 trade -0.0164, loss days>=2% 365, by side {"long": {"n": 5594, "mean_net": -0.0012065041060329278, "total_return": -6.7491839691481985}, "short": {"n": 6235, "mean_net": -0.0014655857413792665, "total_return": -9.137927097499727}}
- train funding row: n=11829 win=0.3053 net/trade=-0.001343 total=-15.8872 maxDD=15.8989 Sharpe=-11.671 t_trade=-24.29 t_day=-22.85 t_gate=-24.29 covered share 0.4651
- holdout HL_TT_SLIP: n=6596 win=0.2220 net/trade=-0.001300 total=-8.5726 maxDD=8.6431 Sharpe=-19.234 t_trade=-29.66 t_day=-24.64 t_gate=-29.66
- holdout HL_TT_SLIP_2X: n=6596 win=0.1210 net/trade=-0.002655 total=-17.5105 maxDD=17.5747 Sharpe=-27.849 t_trade=-60.58 t_day=-35.68 t_gate=-60.58
- holdout HL_TT_RANGE: n=6596 win=0.1431 net/trade=-0.002238 total=-14.7625 maxDD=14.8284 Sharpe=-26.071 t_trade=-51.08 t_day=-33.40 t_gate=-51.08
- holdout HL_TT_SLIP_WINS: n=6596 win=0.2220 net/trade=-0.001300 total=-8.5743 maxDD=8.6445 Sharpe=-19.254 t_trade=-29.70 t_day=-24.67 t_gate=-29.70
- holdout HL_TT: n=6596 win=0.2844 net/trade=-0.000845 total=-5.5713 maxDD=5.6581 Sharpe=-13.816 t_trade=-19.28 t_day=-17.70 t_gate=-19.28
- holdout TEAM_FLOOR: n=6596 win=0.0302 net/trade=-0.006945 total=-45.8085 maxDD=45.8642 Sharpe=-33.232 t_trade=-158.43 t_day=-42.57 t_gate=-158.43
- holdout TEAM_FLOOR_2X: n=6596 win=0.0059 net/trade=-0.013945 total=-91.9823 maxDD=92.0243 Sharpe=-34.198 t_trade=-317.95 t_day=-43.81 t_gate=-317.95
- holdout KRK_TT: n=6596 win=0.0044 net/trade=-0.015945 total=-105.1748 maxDD=105.2129 Sharpe=-34.279 t_trade=-363.49 t_day=-43.91 t_gate=-363.49
- holdout risk: worst -0.0458, p1 -0.0102, loss days>=2% 189, by side {"long": {"n": 3196, "mean_net": -0.0012159019610718737, "total_return": -3.8860226675857086}, "short": {"n": 3400, "mean_net": -0.0013784036856855436, "total_return": -4.686572531330848}}; funding row covered share 1.0000
- verdict gates: {"train_pass": false, "holdout_confirm": false, "range_gate": false, "winsorised_gate": false, "robust_2x": false, "edge_pass": false, "cost_fragile": false, "bad_print_sensitive": false, "team_floor_pass": false, "tradable_candidate": false}

### SOL-USD: variants with train gates passed or research pass: none

