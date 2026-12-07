# WINTER-CYCLE results (BACKTEST ONLY)

Written 2026-12-05 13:07 MST (America/Denver) by the Crypto Backtester from saved train, holdout and final outputs. Report-layer completion of the locked `final_wc.py` draft (kept at report/results-final_wc-first.md). No locked file was edited. No result is called confirmed.

BLOCK B (holdout) was fully viewed by earlier studies; it is info-only and can fail a variant or keep it at its label, never promote it.
BLOCK A IS MIXED: 2022-01-01..2024-01-01 17:00 UTC was viewed by earlier studies (five-year lookback, Fib round 1, round 2, low-fee scalping BTC/ETH/SOL 1m); 2017-2021 is not known to be viewed, not verified.
SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not.
The 70/30 split (2024-01-01 17:00 UTC) was moved to that instant at 14:16 MST on 2026-12-04, after ten-year lookback outcomes existed (round-2 Amendment 4); this set inherits it.
STRONG-HALF noise fraction: 57% of 200-day windows on pure noise have at least one strong cycle (PREREG sec 3, from the null table). STRONG-HALF is a timing layer, close to "any cycle".
R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop). This overrides the PREREG sec 1 route to paper for all 13 variants. None of these 13 is eligible for paper under this prereg.
same entries as the other family, differs only in exit; not independent confirmation. A pass in one set is not cited as confirming the other. No de-duplication of trial counts.
Binance.US (BUS_TT / BUS_TT_2X) rows: sensitivity only, below the 0.70% team floor, never rescues a failure.
Cost-spread caveat: one 2026-12-03 Kraken spread snapshot is used for all years; Coinbase prices with Kraken costs (basis mismatch disclosed, not modelled). Eight coins with no measured spread use the 1.60% fee-only lower bound.
SOURCES.md entry now at lines 273-277 (the Overseer 3 review quoted 273-276; the Planned test bullet is line 277); file sha 9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825 at 2026-12-05 11:00 MST (prefix 9fb28085, unchanged at this report); lock-time sha b1f7d167415275f3785e9bb34a35d078d90b90664a5754272eee7680cf2e94ea. The 22:46 MST entry text itself is unchanged.

PREREG sha 1d6367e3036ce544c519634b41246e941fa338d326a04ad82d2560cd80ba0efa; CODE-HASHES sha dd1b06a8fe73615c02e4434431b5b26e2e0848a17169e02f03ce7590e39646e1; Amendment 1 sha a596359742848a10cddb1384ced2aa61106d67ce54793224418f6b792f25a8ed; review sha prefix ca42c21b50634dad.
results-train.json sha a457335a5f535ecf3951e08ebebed24d6898b65a7a2e4ae551590c606b64494f; results-holdout.json sha e133c030881b85f822a509451a87dbf99052b07acb5e66a9b65375f1cc12e032; results.json (locked final step) sha 453e57c263365244bcb2ef2ce10cffae9c42957ebf8adbb82e903202dc35f8ac.
Binance.US rows: measured; file sha f4f003b198eb0ccf10d672ba768fac4ddc99c47a225096c51408b7aaa60ff551; line BUS_BASE_TAKER_PCT: 0.02%; base taker 0.0002.

Holm m = 13 (unchanged). DSR is reported at n=13 (set), n=264 (coded G6 floor), n=314 (prior high on the log), and N* = 330 (highest cumulative on the report date: four-mood RUN COMPLETE row 2026-12-05 11:51 MST, code raised itself to 330 via effective configs). Binding DSR for a CANDIDATE is DSR >= 0.95 at N* = 330. This run's 13 trials are already inside the 264 / 314 / 330 figures; they are not added a second time.
PBO (set, CSCV S=16, 12,870 splits): Block A 0.708780; Block B 0.244833. G7 (PBO <= 0.5) fails on Block A and holds on Block B.
Nine Appendix A UNDERPOWERED-BY-COUNT series flagged next to PBO and G7: WC-1d-200-PHI-HALF, WC-1d-200-PHI-FULL, WC-1d-200-PV-HALF, WC-1d-200-AMP-HALF, WC-1d-MULTI-HALF, CX-PHI-TIME-1d, CX-PHI-SWING-4h-ST, CX-PHI-CONF-4h, CX-PHI-NEST-4h. CX-PHI-TIME-1d was UNDERPOWERED-BY-COUNT in Appendix A but scored 224 / 256 trades (both blocks >= 100). Actual n < 100 in either block (INSUFFICIENT SAMPLE): WC-1d-200-PHI-HALF, WC-1d-200-PHI-FULL, WC-1d-200-PV-HALF, WC-1d-200-AMP-HALF, WC-1d-MULTI-HALF, CX-PHI-SWING-4h-ST, CX-PHI-CONF-4h, CX-PHI-NEST-4h. All 13 series remain in Holm, DSR and PBO; Holm m stays 13. A PBO number is not read as meaningful for the near-empty series.
var_sr (set, from saved results): Block A 0.00067197; Block B 0.00287116.
A p-value from under 100 scored trades is not quoted as evidence and is never used as evidence against Winter's method.
Joint Holm over 20 variants (13 winter-cycle + 7 phi-designs) is computed below from the saved primary p-values. No CANDIDATE claim is made for any twin pair. No de-duplication of trial counts.

## Per-variant results (pass/fail = Kraken-primary cost row)

| variant | label | block | trades | win rate | total return pf | max DD pf | Sharpe (daily, ann. 365) | cluster t (clusters) | trade t | mean net/trade pf | mean 2x | Holm p (m=13) | primary ctrl p | DSR n=13 | DSR floor (264) | DSR 314 | DSR N*=330 | coded gates passed | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WC-1d-200-PHI-HALF | SCREEN | A | 62 | 0.354839 | -0.018645 | -0.058623 | -0.004579, -0.087487 | -0.255730 (21) | -0.252168 | -0.000260 | -0.001919 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 0.007171 | 3.929482e-05 | 2.910234e-05 | 2.670292e-05 | False | positive only on the maker sensitivity row (status unchanged); R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-PHI-HALF | SCREEN | B (info-only) | 41 | 0.121951 | -0.134625 | -0.175122 | -0.056861, -1.086326 | -3.279292 (14) | -3.007826 | -0.003480 | -0.005043 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 8.423460e-05 | 4.924458e-08 | 3.258527e-08 | 2.895556e-08 | False | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-PHI-HALF | SCREEN | verdict | INSUFFICIENT SAMPLE (no verdict) | | | | | | | | | | | | | | | | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-PHI-FULL | SCREEN | A | 67 | 0.358209 | -0.033071 | -0.072861 | -0.006117, -0.116860 | -0.409152 (23) | -0.435934 | -0.000456 | -0.002113 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 0.005409 | 2.432353e-05 | 1.782623e-05 | 1.630758e-05 | False | positive only on the maker sensitivity row (status unchanged); R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-PHI-FULL | SCREEN | B (info-only) | 46 | 0.130435 | -0.096198 | -0.216732 | -0.029579, -0.565100 | -0.752867 (14) | -0.758129 | -0.002029 | -0.003611 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 0.000241 | 6.724542e-08 | 4.222542e-08 | 3.695790e-08 | False | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-PHI-FULL | SCREEN | verdict | INSUFFICIENT SAMPLE (no verdict) | | | | | | | | | | | | | | | | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-STRONG-HALF | SCREEN | A | 503 | 0.300199 | -0.162567 | -0.473392 | -0.008529, -0.162949 | -0.262398 (108) | -0.269050 | -0.000196 | -0.002524 | 1.000000 | phase_surrogate=0.237762 | 0.004536 | 2.175487e-05 | 1.603110e-05 | 1.468873e-05 | False | positive only on the maker sensitivity row (status unchanged); R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-STRONG-HALF | SCREEN | B (info-only) | 577 | 0.211438 | -0.775045 | -0.788821 | -0.142433, -2.721176 | -5.067011 (71) | -7.759227 | -0.002499 | -0.004084 | 1.000000 | phase_surrogate=0.252747 | 2.037793e-11 | 3.576039e-17 | 1.767719e-17 | 1.445751e-17 | False | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-STRONG-HALF | SCREEN | verdict | FAIL | | | | | | | | | | | | | | | | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-PV-HALF | SCREEN | A | 4 | 0.000000 | -0.020701 | -0.025238 | -0.036241, -0.692388 | -3.873718 (3) | -3.625480 | -0.005213 | -0.006877 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 6.866061e-09 | 3.491705e-15 | 1.572696e-15 | 1.252044e-15 | False | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-PV-HALF | SCREEN | B (info-only) | 5 | 0.400000 | 0.012195 | -0.018619 | 0.023969, 0.457931 | 0.476570 (5) | 0.426258 | 0.002495 | 0.000826 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 0.010217 | 4.413372e-06 | 2.744894e-06 | 2.394720e-06 | False | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-PV-HALF | SCREEN | verdict | INSUFFICIENT SAMPLE (no verdict) | | | | | | | | | | | | | | | | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-AMP-HALF | SCREEN | A | 24 | 0.375000 | 0.005944 | -0.037265 | 0.003129, 0.059772 | 0.146957 (21) | 0.154594 | 0.000286 | -0.001377 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 0.018448 | 0.000156 | 0.000118 | 0.000109 | False | not robust to cost doubling; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-AMP-HALF | SCREEN | B (info-only) | 20 | 0.150000 | -0.094169 | -0.099230 | -0.101335, -1.935999 | -6.688247 (16) | -6.971593 | -0.004926 | -0.006537 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 4.264911e-17 | 2.119110e-28 | 5.159094e-29 | 3.445805e-29 | False | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-200-AMP-HALF | SCREEN | verdict | INSUFFICIENT SAMPLE (no verdict) | | | | | | | | | | | | | | | | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-MULTI-HALF | SCREEN | A | 1 | 0.000000 | -0.002320 | -0.002449 | -0.028205, -0.538861 | not measured | not measured | -0.002320 | -0.003996 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 8.863242e-09 | 8.816885e-16 | 3.589576e-16 | 2.775902e-16 | False | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-MULTI-HALF | SCREEN | B (info-only) | 0 | not measured | 0.000000 | 0.000000 | not measured | not measured | not measured | not measured | not measured | not quoted as evidence (n<100) | not quoted as evidence (n<100) | not measured | not measured | not measured | not measured | False | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| WC-1d-MULTI-HALF | SCREEN | verdict | INSUFFICIENT SAMPLE (no verdict) | | | | | | | | | | | | | | | | R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-TIME-4h | SCREEN | A | 1289 | 0.293251 | -0.796741 | -0.840970 | -0.072126, -1.377974 | -3.581763 (318) | -4.907853 | -0.001159 | -0.002919 | 1.000000 | primary_placebo=0.659341 | 1.095485e-08 | 1.010331e-12 | 6.176858e-13 | 5.367815e-13 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-TIME-4h | SCREEN | B (info-only) | 1212 | 0.290429 | -0.860454 | -0.865920 | -0.147654, -2.820924 | -5.018890 (154) | -7.599077 | -0.001555 | -0.003142 | 1.000000 | primary_placebo=0.844156 | 1.051713e-13 | 1.250103e-20 | 5.362061e-21 | 4.211478e-21 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-TIME-4h | SCREEN | verdict | FAIL | | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| CX-PHI-TIME-1d | SCREEN | A | 224 | 0.156250 | -0.358960 | -0.525447 | -0.036071, -0.689137 | -1.465211 (91) | -1.894184 | -0.001824 | -0.003463 | 1.000000 | primary_placebo=0.910090 | 5.470000e-05 | 5.527428e-08 | 3.788634e-08 | 3.400935e-08 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-TIME-1d | SCREEN | B (info-only) | 256 | 0.191406 | -0.428751 | -0.464078 | -0.059798, -1.142437 | -2.035091 (61) | -2.653839 | -0.002030 | -0.003506 | 0.012987 | primary_placebo=0.000999 | 1.002391e-06 | 1.081439e-11 | 5.728915e-12 | 4.776982e-12 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-TIME-1d | SCREEN | verdict | FAIL | | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| CX-PHI-SWING-4h-ST | SCREEN | A | 36 | 0.250000 | -0.046958 | -0.080577 | -0.021232, -0.405630 | -0.997790 (33) | -0.986683 | -0.001305 | -0.002955 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 0.000948 | 3.027690e-06 | 2.196447e-06 | 2.003740e-06 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-SWING-4h-ST | SCREEN | B (info-only) | 33 | 0.333333 | -0.014924 | -0.064980 | -0.007578, -0.144781 | -0.180574 (27) | -0.202166 | -0.000384 | -0.002041 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 0.000968 | 2.389493e-07 | 1.472128e-07 | 1.281256e-07 | False | positive only on the maker sensitivity row (status unchanged); same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-SWING-4h-ST | SCREEN | verdict | INSUFFICIENT SAMPLE (no verdict) | | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| CX-PHI-SWING-4h-S | INFORMATION-ONLY | A | 247 | 0.287449 | -0.333624 | -0.466916 | -0.061201, -1.169235 | -3.091562 (167) | -3.375937 | -0.001611 | -0.003250 | 1.000000 | primary_placebo=0.982018 | 8.549164e-07 | 4.100625e-10 | 2.727109e-10 | 2.427389e-10 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-SWING-4h-S | INFORMATION-ONLY | B (info-only) | 255 | 0.290196 | -0.352550 | -0.355365 | -0.082629, -1.578633 | -3.197151 (127) | -3.622315 | -0.001665 | -0.003318 | 1.000000 | primary_placebo=0.784216 | 1.100928e-07 | 1.107615e-12 | 5.902511e-13 | 4.930787e-13 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-SWING-4h-S | INFORMATION-ONLY | verdict | FAIL | | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| CX-PHI-SWING-4h-T | SCREEN | A | 518 | 0.297297 | -0.562388 | -0.608756 | -0.073328, -1.400929 | -4.091551 (228) | -5.066841 | -0.001556 | -0.003173 | 1.000000 | primary_placebo=1.000000 | 1.015074e-08 | 9.968694e-13 | 6.117616e-13 | 5.322099e-13 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-SWING-4h-T | SCREEN | B (info-only) | 494 | 0.293522 | -0.544720 | -0.565797 | -0.100546, -1.920921 | -3.206609 (135) | -4.752489 | -0.001542 | -0.003085 | 1.000000 | primary_placebo=0.712288 | 1.671588e-09 | 2.716658e-15 | 1.319351e-15 | 1.073395e-15 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-SWING-4h-T | SCREEN | verdict | FAIL | | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| CX-PHI-CONF-4h | INFORMATION-ONLY | A | 72 | 0.361111 | -0.066677 | -0.097554 | -0.021926, -0.418892 | -1.198630 (55) | -1.291907 | -0.000937 | -0.002590 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 0.000517 | 9.500105e-07 | 6.682255e-07 | 6.042349e-07 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-CONF-4h | INFORMATION-ONLY | B (info-only) | 65 | 0.400000 | -0.075070 | -0.083020 | -0.036214, -0.691869 | -1.411351 (45) | -1.537526 | -0.001176 | -0.002776 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 1.286695e-05 | 2.113206e-10 | 1.131991e-10 | 9.467372e-11 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-CONF-4h | INFORMATION-ONLY | verdict | INSUFFICIENT SAMPLE (no verdict) | | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |
| CX-PHI-NEST-4h | SCREEN | A | 71 | 0.380282 | -0.046842 | -0.101525 | -0.008568, -0.163693 | -0.725650 (45) | -0.806729 | -0.000646 | -0.002299 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 0.005068 | 2.822474e-05 | 2.098131e-05 | 1.927267e-05 | False | positive only on the maker sensitivity row (status unchanged); same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-NEST-4h | SCREEN | B (info-only) | 55 | 0.163636 | -0.163617 | -0.164215 | -0.098469, -1.881241 | -4.786188 (39) | -4.771963 | -0.003226 | -0.004872 | not quoted as evidence (n<100) | not quoted as evidence (n<100) | 7.825431e-12 | 2.044948e-19 | 7.923458e-20 | 6.043399e-20 | False | same entries as the other family, differs only in exit; not independent confirmation; R:R-NON-COMPLIANT SCREEN (no profit target; engine R:R check bypassed; planned WC reward 3% vs 5% stop) |
| CX-PHI-NEST-4h | SCREEN | verdict | INSUFFICIENT SAMPLE (no verdict) | | | | | | | | | | | | | | | | same entries as the other family, differs only in exit; not independent confirmation |

## Sensitivity rows (never a gate): Binance.US BUS_TT / BUS_TT_2X

sensitivity only, below the 0.70% team floor, never rescues a failure

| variant | block | BUS_TT n | BUS_TT mean | BUS_TT cluster t | BUS_TT win | BUS_TT total return | BUS_TT max DD | BUS_TT_2X n | BUS_TT_2X mean | BUS_TT_2X total return |
|---|---|---|---|---|---|---|---|---|---|---|
| WC-1d-200-PHI-HALF | A | 62 | 0.001311 | 1.277316 | 0.435484 | 0.081448 | -0.045131 | 62 | 0.001223 | 0.075585 |
| WC-1d-200-PHI-HALF | B | 41 | -0.001934 | -1.808532 | 0.146341 | -0.077718 | -0.135261 | 41 | -0.002004 | -0.080359 |
| WC-1d-200-PHI-FULL | A | 67 | 0.001114 | 0.991645 | 0.373134 | 0.074046 | -0.058205 | 67 | 0.001026 | 0.067756 |
| WC-1d-200-PHI-FULL | B | 46 | -0.000472 | -0.173707 | 0.173913 | -0.028840 | -0.162575 | 46 | -0.000544 | -0.032051 |
| WC-1d-200-STRONG-HALF | A | 504 | 0.001360 | 1.828352 | 0.369048 | 0.825761 | -0.165877 | 504 | 0.001283 | 0.756585 |
| WC-1d-200-STRONG-HALF | B | 562 | -0.001018 | -1.998917 | 0.254448 | -0.458781 | -0.500608 | 562 | -0.001116 | -0.488010 |
| WC-1d-200-PV-HALF | A | 4 | -0.003680 | -2.713670 | 0.250000 | -0.014653 | -0.019979 | 4 | -0.003812 | -0.015175 |
| WC-1d-200-PV-HALF | B | 5 | 0.004087 | 0.774655 | 0.400000 | 0.020256 | -0.014855 | 5 | 0.004011 | 0.019867 |
| WC-1d-200-AMP-HALF | A | 24 | 0.001861 | 0.948502 | 0.375000 | 0.044647 | -0.028247 | 24 | 0.001773 | 0.042440 |
| WC-1d-200-AMP-HALF | B | 20 | -0.003392 | -4.569390 | 0.200000 | -0.065814 | -0.075487 | 20 | -0.003468 | -0.067242 |
| WC-1d-MULTI-HALF | A | 1 | -0.000765 | not measured | 0.000000 | -0.000765 | -0.001929 | 1 | -0.000886 | -0.000886 |
| WC-1d-MULTI-HALF | B | 0 | not measured | not measured | not measured | 0.000000 | 0.000000 | 0 | not measured | 0.000000 |
| CX-PHI-TIME-4h | A | 1302 | 0.000405 | 1.246951 | 0.387097 | 0.540332 | -0.264510 | 1301 | 0.000304 | 0.351150 |
| CX-PHI-TIME-4h | B | 1218 | 0.000164 | 0.520793 | 0.392447 | 0.120769 | -0.254530 | 1216 | 5.169019e-05 | -0.022948 |
| CX-PHI-TIME-1d | A | 224 | -0.000178 | -0.141520 | 0.160714 | -0.073191 | -0.343100 | 224 | -0.000261 | -0.090156 |
| CX-PHI-TIME-1d | B | 255 | -0.000389 | -0.377451 | 0.207843 | -0.129166 | -0.283026 | 257 | -0.000637 | -0.182661 |
| CX-PHI-SWING-4h-ST | A | 36 | 0.000257 | 0.195135 | 0.333333 | 0.008205 | -0.045907 | 36 | 0.000170 | 0.005050 |
| CX-PHI-SWING-4h-ST | B | 33 | 0.001185 | 0.552484 | 0.393939 | 0.037373 | -0.049091 | 33 | 0.001099 | 0.034410 |
| CX-PHI-SWING-4h-S | A | 247 | -5.710506e-05 | -0.108716 | 0.368421 | -0.021648 | -0.255327 | 247 | -0.000136 | -0.040520 |
| CX-PHI-SWING-4h-S | B | 255 | -0.000105 | -0.199796 | 0.384314 | -0.035385 | -0.118069 | 255 | -0.000193 | -0.056866 |
| CX-PHI-SWING-4h-T | A | 518 | -1.283217e-05 | -0.033342 | 0.368726 | -0.026042 | -0.264423 | 518 | -9.141132e-05 | -0.064864 |
| CX-PHI-SWING-4h-T | B | 493 | 7.500232e-06 | 0.015445 | 0.383367 | -0.016523 | -0.255374 | 493 | -8.589604e-05 | -0.061011 |
| CX-PHI-CONF-4h | A | 72 | 0.000628 | 0.796791 | 0.430556 | 0.045489 | -0.030253 | 72 | 0.000541 | 0.038961 |
| CX-PHI-CONF-4h | B | 65 | 0.000573 | 0.726518 | 0.461538 | 0.036156 | -0.045978 | 65 | 0.000485 | 0.030302 |
| CX-PHI-NEST-4h | A | 71 | 0.000922 | 1.028004 | 0.450704 | 0.065360 | -0.049445 | 71 | 0.000837 | 0.058974 |
| CX-PHI-NEST-4h | B | 55 | -0.001678 | -2.470420 | 0.236364 | -0.089018 | -0.092265 | 55 | -0.001777 | -0.093953 |

## Buy-and-hold baselines (same window, Coinbase prices; from the locked final step)

| window | BTC return | ETH return | SOL return (SOL late-start if listed after window start) | equal-weight basket (n coins in the saved baseline) |
|---|---|---|---|---|
| train (Block A) | 42.358794 | 267.609252 | 1.590900 (late start 2021-06-17 00:00:00+00:00) | 108.442986 (n=3) |
| holdout (Block B, info-only) | 0.181437 | -0.338778 | -0.376414 | -0.476305 (n=23) |
| full ten-year | 51.084459 | 179.545735 | 0.642417 (late start 2021-06-17 00:00:00+00:00) | 79.489816 (n=3) |
| 2022 through window end | 0.074718 | -0.588334 | -0.614210 | -0.716046 (n=17) |
| 2026 only | -0.422879 | -0.485897 | -0.466491 | -0.451623 (n=27) |

## CX / phi-designs twin overlap (counts only, from saved trade files)

Entry key = (coin, fill_t). A pass in one family is not confirmation of the other. Overlap is less than 100% of booked trades because the 5-position cap and different exits admit different fills from the same entry rule.

| CX variant | phi twin | block | CX trades | phi trades | intersection | CX only | phi only |
|---|---|---|---|---|---|---|---|
| CX-PHI-TIME-4h | PHI-TIME-4h | train | 1289 | 1239 | 1135 | 154 | 104 |
| CX-PHI-TIME-1d | PHI-TIME-1d | train | 224 | 211 | 207 | 17 | 4 |
| CX-PHI-SWING-4h-ST | PHI-SWING-4h-ST | train | 36 | 36 | 36 | 0 | 0 |
| CX-PHI-SWING-4h-S | PHI-SWING-4h-S | train | 247 | 250 | 246 | 1 | 4 |
| CX-PHI-SWING-4h-T | PHI-SWING-4h-T | train | 518 | 511 | 505 | 13 | 6 |
| CX-PHI-CONF-4h | PHI-CONF-4h | train | 72 | 71 | 71 | 1 | 0 |
| CX-PHI-NEST-4h | PHI-NEST-4h | train | 71 | 67 | 62 | 9 | 5 |
| CX-PHI-TIME-4h | PHI-TIME-4h | holdout | 1212 | 1146 | 981 | 231 | 165 |
| CX-PHI-TIME-1d | PHI-TIME-1d | holdout | 256 | 214 | 203 | 53 | 11 |
| CX-PHI-SWING-4h-ST | PHI-SWING-4h-ST | holdout | 33 | 33 | 33 | 0 | 0 |
| CX-PHI-SWING-4h-S | PHI-SWING-4h-S | holdout | 255 | 254 | 254 | 1 | 0 |
| CX-PHI-SWING-4h-T | PHI-SWING-4h-T | holdout | 494 | 503 | 479 | 15 | 24 |
| CX-PHI-CONF-4h | PHI-CONF-4h | holdout | 65 | 66 | 65 | 0 | 1 |
| CX-PHI-NEST-4h | PHI-NEST-4h | holdout | 55 | 58 | 53 | 2 | 5 |

## Joint Holm over 20 variants (13 winter-cycle + 7 phi-designs)

Computed from the saved primary control p-values of each set (zero-trade variants enter at p = 1). Holm m = 20. This is a report-time requirement for any CANDIDATE claim on a twin pair. No variant in this set is a CANDIDATE, so no claim is tested against this bar. P-values from variants with under 100 scored trades in that block are included in the family (as required) but are not quoted as evidence in the table below.

| variant | set | Holm-20 train | Holm-20 holdout |
|---|---|---|---|
| WC-1d-200-PHI-HALF | winter-cycle | not quoted as evidence (n<100) | not quoted as evidence (n<100) |
| WC-1d-200-PHI-FULL | winter-cycle | not quoted as evidence (n<100) | not quoted as evidence (n<100) |
| WC-1d-200-STRONG-HALF | winter-cycle | 1.000000 | 1.000000 |
| WC-1d-200-PV-HALF | winter-cycle | not quoted as evidence (n<100) | not quoted as evidence (n<100) |
| WC-1d-200-AMP-HALF | winter-cycle | not quoted as evidence (n<100) | not quoted as evidence (n<100) |
| WC-1d-MULTI-HALF | winter-cycle | not quoted as evidence (n<100) | not quoted as evidence (n<100) |
| CX-PHI-TIME-4h | winter-cycle | 1.000000 | 1.000000 |
| CX-PHI-TIME-1d | winter-cycle | 1.000000 | 0.019980 |
| CX-PHI-SWING-4h-ST | winter-cycle | not quoted as evidence (n<100) | not quoted as evidence (n<100) |
| CX-PHI-SWING-4h-S | winter-cycle | 1.000000 | 1.000000 |
| CX-PHI-SWING-4h-T | winter-cycle | 1.000000 | 1.000000 |
| CX-PHI-CONF-4h | winter-cycle | not quoted as evidence (n<100) | not quoted as evidence (n<100) |
| CX-PHI-NEST-4h | winter-cycle | not quoted as evidence (n<100) | not quoted as evidence (n<100) |
| PHI-TIME-4h | phi-designs | 1.000000 | 1.000000 |
| PHI-TIME-1d | phi-designs | 1.000000 | 1.000000 |
| PHI-SWING-4h-ST | phi-designs | not quoted as evidence (n<100) | not quoted as evidence (n<100) |
| PHI-SWING-4h-S | phi-designs | 1.000000 | 1.000000 |
| PHI-SWING-4h-T | phi-designs | 1.000000 | 0.161838 |
| PHI-CONF-4h | phi-designs | not quoted as evidence (n<100) | not quoted as evidence (n<100) |
| PHI-NEST-4h | phi-designs | not quoted as evidence (n<100) | not quoted as evidence (n<100) |

## Market-conditions split (descriptive only; not a gate; no verdict change)

Added after the holdout and after the locked final step, from saved trade files only, following findings/market-regimes/REGIME-RULE.md exactly. This block does not change any verdict, gate, cost row or Holm m. It is not a signal.

View 1 label: for coin C on UTC day D, R = close(D-1) / close(D-91) - 1 from raw/history10y/1d Coinbase daily closes (placeholder bars dropped). Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%. First 91 days of a coin's history are Unlabeled and are left out of the Rising/Sideways/Falling table, counted separately. A trade gets the label of its own coin on its entry day (UTC).
Per-trade mean = average of each trade's return on its own position size (gross/notional or net/notional). Regime total = those trades compounded on account equity (P&L / equity at entry), in entry-time order, as if only those trades happened; overlaps are ignored, so totals are a rough guide. Win rate = share of trades with net > 0 after Kraken-primary costs (gross win rate also shown). Cells with fewer than 30 trades are marked "too few to judge". Scored trades only.
Per-trade CSV: <brain-root>/backtests/2026-12-04-winter-cycle/report/trades-all.csv (entry/exit time, coin, variant, block, gross and net return, regime). Chart: <brain-root>/findings/market-regimes/charts/winter-cycle-mood-split-train-holdout.png.

### All 13 variants pooled

| block | regime | trades | mean gross | mean net (Kraken) | win rate (net) | win rate (gross) | total gross (on equity) | total net (on equity) | note |
|---|---|---|---|---|---|---|---|---|---|
| train | Rising | 1065 | 0.008411 | -0.008049 | 0.280751 | 0.345540 | 1.243093 | -0.610917 |  |
| train | Sideways | 780 | 0.005080 | -0.011415 | 0.310256 | 0.405128 | 0.447340 | -0.600264 |  |
| train | Falling | 1158 | 0.003312 | -0.013125 | 0.289292 | 0.361831 | 0.409695 | -0.789972 |  |
| train | Unlabeled | 115 | 0.002394 | -0.014009 | 0.260870 | 0.347826 | 0.022555 | -0.153278 |  |
| holdout | Rising | 861 | -0.005242 | -0.021728 | 0.254355 | 0.313589 | -0.377400 | -0.849679 |  |
| holdout | Sideways | 737 | -0.000640 | -0.017122 | 0.248304 | 0.316147 | -0.076203 | -0.726005 |  |
| holdout | Falling | 1436 | -0.000459 | -0.016987 | 0.275070 | 0.363510 | -0.103891 | -0.916634 |  |
| holdout | Unlabeled | 25 | -0.002547 | -0.019747 | 0.280000 | 0.280000 | -0.007119 | -0.048943 | too few to judge |

### Per variant (Rising / Sideways / Falling only)

| variant | block | regime | trades | mean gross | mean net (Kraken) | win rate (net) | total gross (on equity) | total net (on equity) | note |
|---|---|---|---|---|---|---|---|---|---|
| WC-1d-200-PHI-HALF | train | Rising | 19 | 0.007051 | -0.009322 | 0.315789 | 0.012651 | -0.018360 | too few to judge |
| WC-1d-200-PHI-HALF | train | Sideways | 23 | 0.029883 | 0.012948 | 0.434783 | 0.070415 | 0.029617 | too few to judge |
| WC-1d-200-PHI-HALF | train | Falling | 20 | 0.002295 | -0.014105 | 0.300000 | 0.004013 | -0.028393 | too few to judge |
| WC-1d-200-PHI-HALF | holdout | Rising | 4 | -0.043134 | -0.058940 | 0.000000 | -0.017145 | -0.023371 | too few to judge |
| WC-1d-200-PHI-HALF | holdout | Sideways | 5 | 0.033104 | 0.016562 | 0.200000 | 0.016333 | 0.007987 | too few to judge |
| WC-1d-200-PHI-HALF | holdout | Falling | 32 | -0.023668 | -0.039802 | 0.125000 | -0.073671 | -0.120416 |  |
| WC-1d-200-PHI-FULL | train | Rising | 19 | -0.005594 | -0.021846 | 0.263158 | -0.011162 | -0.041263 | too few to judge |
| WC-1d-200-PHI-FULL | train | Sideways | 26 | 0.012773 | -0.004026 | 0.384615 | 0.032893 | -0.011220 | too few to judge |
| WC-1d-200-PHI-FULL | train | Falling | 22 | 0.026325 | 0.009742 | 0.409091 | 0.058517 | 0.020678 | too few to judge |
| WC-1d-200-PHI-FULL | holdout | Rising | 4 | -0.050000 | -0.065750 | 0.000000 | -0.019850 | -0.026042 | too few to judge |
| WC-1d-200-PHI-FULL | holdout | Sideways | 5 | 0.207780 | 0.189814 | 0.200000 | 0.102576 | 0.092978 | too few to judge |
| WC-1d-200-PHI-FULL | holdout | Falling | 37 | -0.027644 | -0.043763 | 0.135135 | -0.097920 | -0.150320 |  |
| WC-1d-200-STRONG-HALF | train | Rising | 190 | 0.026825 | 0.010223 | 0.289474 | 0.590435 | 0.161474 |  |
| WC-1d-200-STRONG-HALF | train | Sideways | 119 | 0.011561 | -0.004959 | 0.285714 | 0.135118 | -0.067281 |  |
| WC-1d-200-STRONG-HALF | train | Falling | 194 | 0.004296 | -0.012058 | 0.319588 | 0.081070 | -0.212860 |  |
| WC-1d-200-STRONG-HALF | holdout | Rising | 151 | -0.011671 | -0.028156 | 0.185430 | -0.165176 | -0.349431 |  |
| WC-1d-200-STRONG-HALF | holdout | Sideways | 120 | -0.017006 | -0.033450 | 0.175000 | -0.186505 | -0.332493 |  |
| WC-1d-200-STRONG-HALF | holdout | Falling | 306 | -0.003553 | -0.020112 | 0.238562 | -0.112572 | -0.465593 |  |
| WC-1d-200-PV-HALF | train | Rising | 1 | -0.050000 | -0.066560 | 0.000000 | -0.005000 | -0.006656 | too few to judge |
| WC-1d-200-PV-HALF | train | Sideways | 3 | -0.030647 | -0.047317 | 0.000000 | -0.009177 | -0.014139 | too few to judge |
| WC-1d-200-PV-HALF | train | Falling | 0 | not measured | not measured | not measured | not measured | not measured | too few to judge |
| WC-1d-200-PV-HALF | holdout | Rising | 1 | -0.022534 | -0.038609 | 0.000000 | -0.002253 | -0.003861 | too few to judge |
| WC-1d-200-PV-HALF | holdout | Sideways | 1 | 0.261005 | 0.242549 | 1.000000 | 0.026101 | 0.024255 | too few to judge |
| WC-1d-200-PV-HALF | holdout | Falling | 3 | -0.010088 | -0.026397 | 0.333333 | -0.003071 | -0.007944 | too few to judge |
| WC-1d-200-AMP-HALF | train | Rising | 10 | 0.024933 | 0.008293 | 0.400000 | 0.024706 | 0.007830 | too few to judge |
| WC-1d-200-AMP-HALF | train | Sideways | 4 | 0.057969 | 0.040894 | 0.750000 | 0.023270 | 0.016340 | too few to judge |
| WC-1d-200-AMP-HALF | train | Falling | 10 | -0.001328 | -0.017783 | 0.200000 | -0.001615 | -0.017919 | too few to judge |
| WC-1d-200-AMP-HALF | holdout | Rising | 3 | 0.032732 | 0.015993 | 1.000000 | 0.009848 | 0.004802 | too few to judge |
| WC-1d-200-AMP-HALF | holdout | Sideways | 6 | -0.045980 | -0.062430 | 0.000000 | -0.027275 | -0.036880 | too few to judge |
| WC-1d-200-AMP-HALF | holdout | Falling | 11 | -0.044135 | -0.059877 | 0.000000 | -0.047504 | -0.063941 | too few to judge |
| WC-1d-MULTI-HALF | train | Rising | 0 | not measured | not measured | not measured | not measured | not measured | too few to judge |
| WC-1d-MULTI-HALF | train | Sideways | 0 | not measured | not measured | not measured | not measured | not measured | too few to judge |
| WC-1d-MULTI-HALF | train | Falling | 1 | -0.006431 | -0.023197 | 0.000000 | -0.000643 | -0.002320 | too few to judge |
| WC-1d-MULTI-HALF | holdout | Rising | 0 | not measured | not measured | not measured | not measured | not measured | too few to judge |
| WC-1d-MULTI-HALF | holdout | Sideways | 0 | not measured | not measured | not measured | not measured | not measured | too few to judge |
| WC-1d-MULTI-HALF | holdout | Falling | 0 | not measured | not measured | not measured | not measured | not measured | too few to judge |
| CX-PHI-TIME-4h | train | Rising | 417 | 0.006230 | -0.010208 | 0.285372 | 0.273149 | -0.358448 |  |
| CX-PHI-TIME-4h | train | Sideways | 319 | 0.005977 | -0.010519 | 0.319749 | 0.201329 | -0.290244 |  |
| CX-PHI-TIME-4h | train | Falling | 485 | 0.004081 | -0.012384 | 0.286598 | 0.196473 | -0.461650 |  |
| CX-PHI-TIME-4h | holdout | Rising | 352 | 6.881977e-06 | -0.016524 | 0.261364 | -0.009166 | -0.446476 |  |
| CX-PHI-TIME-4h | holdout | Sideways | 312 | 0.000164 | -0.016293 | 0.275641 | -0.003671 | -0.403964 |  |
| CX-PHI-TIME-4h | holdout | Falling | 535 | 0.002516 | -0.014034 | 0.319626 | 0.130186 | -0.533914 |  |
| CX-PHI-TIME-1d | train | Rising | 82 | 0.002917 | -0.013513 | 0.146341 | 0.011836 | -0.115631 |  |
| CX-PHI-TIME-1d | train | Sideways | 45 | -0.011011 | -0.027300 | 0.133333 | -0.050689 | -0.117877 |  |
| CX-PHI-TIME-1d | train | Falling | 93 | -0.005626 | -0.022048 | 0.172043 | -0.057132 | -0.190778 |  |
| CX-PHI-TIME-1d | holdout | Rising | 84 | -0.023651 | -0.040020 | 0.166667 | -0.181464 | -0.286918 |  |
| CX-PHI-TIME-1d | holdout | Sideways | 64 | 0.019903 | 0.003232 | 0.187500 | 0.124878 | 0.011282 |  |
| CX-PHI-TIME-1d | holdout | Falling | 107 | -0.001924 | -0.018461 | 0.214953 | -0.027631 | -0.185379 |  |
| CX-PHI-SWING-4h-ST | train | Rising | 14 | 0.004321 | -0.012138 | 0.214286 | 0.005696 | -0.017217 | too few to judge |
| CX-PHI-SWING-4h-ST | train | Sideways | 8 | -0.017535 | -0.033946 | 0.250000 | -0.013998 | -0.026891 | too few to judge |
| CX-PHI-SWING-4h-ST | train | Falling | 14 | 0.014556 | -0.002032 | 0.285714 | 0.019905 | -0.003483 | too few to judge |
| CX-PHI-SWING-4h-ST | holdout | Rising | 8 | 0.003482 | -0.012874 | 0.375000 | 0.002624 | -0.010413 | too few to judge |
| CX-PHI-SWING-4h-ST | holdout | Sideways | 11 | -0.014628 | -0.030925 | 0.272727 | -0.016122 | -0.033638 | too few to judge |
| CX-PHI-SWING-4h-ST | holdout | Falling | 13 | 0.045033 | 0.028088 | 0.384615 | 0.058615 | 0.035650 | too few to judge |
| CX-PHI-SWING-4h-S | train | Rising | 90 | -0.001482 | -0.017884 | 0.266667 | -0.015805 | -0.150973 |  |
| CX-PHI-SWING-4h-S | train | Sideways | 71 | -0.011114 | -0.027431 | 0.253521 | -0.076642 | -0.177829 |  |
| CX-PHI-SWING-4h-S | train | Falling | 73 | 0.009121 | -0.007324 | 0.356164 | 0.066495 | -0.054107 |  |
| CX-PHI-SWING-4h-S | holdout | Rising | 69 | -0.004843 | -0.021209 | 0.318841 | -0.034432 | -0.137641 |  |
| CX-PHI-SWING-4h-S | holdout | Sideways | 64 | -0.007576 | -0.024018 | 0.234375 | -0.048406 | -0.143579 |  |
| CX-PHI-SWING-4h-S | holdout | Falling | 117 | 0.006206 | -0.010324 | 0.299145 | 0.071002 | -0.117313 |  |
| CX-PHI-SWING-4h-T | train | Rising | 163 | 0.001353 | -0.015025 | 0.276074 | 0.016800 | -0.221519 |  |
| CX-PHI-SWING-4h-T | train | Sideways | 129 | 0.003459 | -0.013003 | 0.333333 | 0.042805 | -0.156766 |  |
| CX-PHI-SWING-4h-T | train | Falling | 201 | -0.000302 | -0.016731 | 0.293532 | -0.010113 | -0.288655 |  |
| CX-PHI-SWING-4h-T | holdout | Rising | 140 | 0.002340 | -0.014231 | 0.328571 | 0.028601 | -0.184433 |  |
| CX-PHI-SWING-4h-T | holdout | Sideways | 122 | 0.000142 | -0.016298 | 0.295082 | -0.000873 | -0.182552 |  |
| CX-PHI-SWING-4h-T | holdout | Falling | 227 | 0.000106 | -0.016458 | 0.268722 | -0.002785 | -0.315474 |  |
| CX-PHI-CONF-4h | train | Rising | 30 | 0.002708 | -0.013841 | 0.400000 | 0.007634 | -0.041188 |  |
| CX-PHI-CONF-4h | train | Sideways | 15 | 0.005025 | -0.011507 | 0.333333 | 0.007382 | -0.017298 | too few to judge |
| CX-PHI-CONF-4h | train | Falling | 22 | 0.018598 | 0.002055 | 0.363636 | 0.041101 | 0.003936 | too few to judge |
| CX-PHI-CONF-4h | holdout | Rising | 19 | -0.002411 | -0.018824 | 0.368421 | -0.004972 | -0.035551 | too few to judge |
| CX-PHI-CONF-4h | holdout | Sideways | 13 | -0.001284 | -0.017853 | 0.461538 | -0.001828 | -0.023118 | too few to judge |
| CX-PHI-CONF-4h | holdout | Falling | 33 | 0.011255 | -0.005285 | 0.393939 | 0.037143 | -0.017925 |  |
| CX-PHI-NEST-4h | train | Rising | 30 | 0.018920 | 0.002335 | 0.466667 | 0.057422 | 0.006163 |  |
| CX-PHI-NEST-4h | train | Sideways | 18 | 0.023564 | 0.006957 | 0.500000 | 0.042847 | 0.012187 | too few to judge |
| CX-PHI-NEST-4h | train | Falling | 23 | -0.012037 | -0.028426 | 0.173913 | -0.027555 | -0.063597 | too few to judge |
| CX-PHI-NEST-4h | holdout | Rising | 26 | -0.017116 | -0.033562 | 0.153846 | -0.043876 | -0.083992 | too few to judge |
| CX-PHI-NEST-4h | holdout | Sideways | 14 | -0.021460 | -0.037880 | 0.071429 | -0.029779 | -0.051891 | too few to judge |
| CX-PHI-NEST-4h | holdout | Falling | 15 | -0.008221 | -0.024753 | 0.266667 | -0.012462 | -0.036684 | too few to judge |

## Verdict summary

| variant | label | Block A n | Block B n | verdict |
|---|---|---|---|---|
| WC-1d-200-PHI-HALF | SCREEN | 62 | 41 | INSUFFICIENT SAMPLE (no verdict) |
| WC-1d-200-PHI-FULL | SCREEN | 67 | 46 | INSUFFICIENT SAMPLE (no verdict) |
| WC-1d-200-STRONG-HALF | SCREEN | 503 | 577 | FAIL |
| WC-1d-200-PV-HALF | SCREEN | 4 | 5 | INSUFFICIENT SAMPLE (no verdict) |
| WC-1d-200-AMP-HALF | SCREEN | 24 | 20 | INSUFFICIENT SAMPLE (no verdict) |
| WC-1d-MULTI-HALF | SCREEN | 1 | 0 | INSUFFICIENT SAMPLE (no verdict) |
| CX-PHI-TIME-4h | SCREEN | 1289 | 1212 | FAIL |
| CX-PHI-TIME-1d | SCREEN | 224 | 256 | FAIL |
| CX-PHI-SWING-4h-ST | SCREEN | 36 | 33 | INSUFFICIENT SAMPLE (no verdict) |
| CX-PHI-SWING-4h-S | INFORMATION-ONLY | 247 | 255 | FAIL |
| CX-PHI-SWING-4h-T | SCREEN | 518 | 494 | FAIL |
| CX-PHI-CONF-4h | INFORMATION-ONLY | 72 | 65 | INSUFFICIENT SAMPLE (no verdict) |
| CX-PHI-NEST-4h | SCREEN | 71 | 55 | INSUFFICIENT SAMPLE (no verdict) |

CANDIDATE or information-only pass: 0 of 13. INSUFFICIENT SAMPLE (no verdict): 8 of 13. FAIL: 5 of 13. 0 of 13 is eligible for paper under this prereg. After this run, later studies must include these 13 trials in the team's cumulative count (already inside N* = 330).

Every line carries the SURVIVORSHIP tag, the mixed Block A note, the split-move disclosure, the R:R-NON-COMPLIANT label, and (for CX-*) the twin sentence. Block B is info-only and cannot promote a variant. No result is called confirmed.

BACKTEST ONLY.

