# APPENDIX B (Amendment 4 sec 7): ten-year Block A signal counts and power flags
Written 2026-12-04 by the Crypto Backtester executor. SIGNALS ONLY: no return, P&L, stop/target outcome or test statistic was computed. Block B was not counted.
Data: data-snapshot-10y (MANIFEST-10y.tsv sha 4fdab7a7...4fb). Block A = 2017-01-01 07:00 UTC to before 2024-01-01 17:00 UTC (2,556.42 days). Block B = 2024-01-01 17:00 UTC to before 2026-12-04 07:00 UTC (1,067.58 days). R = 0.41761. Threshold = ceil(100 / R) = 240 (was 245 in Appendix A).
Code: code/count_signals_v4.py (sha 41822b41...87a2) with Amendment 4 overrides (round2_v4.py, sha 2f538c7c...baa0). Outputs: COUNTS-blockA-10y.tsv, COUNTS-blockA-10y.json.
Definitions are unchanged from Appendix A. UPPER = entries spaced by at least cooldown + 1 native bar per coin, with no cap. LOWER = approximate count with cap 5, one position per coin, and every position held to its maximum hold (outcome-free). F counts only orders filled before cancel, with fill time in Block A. Flags: UNDERPOWERED-BY-COUNT if UPPER < 240. AT-RISK if LOWER < 240 <= UPPER.

| variant | raw entries | UPPER | LOWER approx | expected Block B (R x UPPER / R x LOWER) | flag | Appendix A (five-year train) UPPER / LOWER / flag |
|---|---|---|---|---|---|---|
| W-4h | 372 | 372 | 281 | 155.4 / 117.3 | ok | 382 / 267 / ok |
| W-1d | 69 | 69 | 49 | 28.8 / 20.5 | UNDERPOWERED-BY-COUNT | 55 / 39 / underpowered |
| W-1w | 30 | 30 | 20 | 12.5 / 8.4 | UNDERPOWERED-BY-COUNT | 47 / 25 / underpowered |
| F-4h | 1,151 | 1,150 | 827 | 480.3 / 345.4 | ok | 1,210 / 662 / ok |
| F-1d | 167 | 167 | 131 | 69.7 / 54.7 | UNDERPOWERED-BY-COUNT | 178 / 111 / underpowered |
| F-1w | 12 | 12 | 12 | 5.0 / 5.0 | UNDERPOWERED-BY-COUNT | 16 / 15 / underpowered |
| P-4h | 2,860 | 2,644 | 1,204 | 1,104.2 / 502.8 | ok | 2,566 / 859 / ok |
| P-1d | 538 | 454 | 231 | 189.6 / 96.5 | AT-RISK | 380 / 147 / AT-RISK |

F detail: uncrossed setups 1,978 / 297 / 27 (4h / 1d / 1w); filled before cancel 1,152 / 169 / 12.
P-veto (Amendment 1; S1 entry signals in Block A, conditions only): UPPER 32,685 signals, LOWER 8,734 (48 h spacing per coin). The 3-closed-4h-bar BURST rule would veto 4,889 (UPPER) or 623 (LOWER). Both are at least 100, so P-veto is not flagged. The risk-compliant re-run count is reported at run time (Amendment 2 D3).
Coins with hourly data before each year end: 2017 4, 2018 5, 2019 8, 2020 12, 2021 18, 2022 21, 2023 23, 2024 26, 2025 27, 2026 27. Block A is thin before 2020 (4 to 8 coins), which matters for the cap-5 book and the cluster counts.

Notes
- The flags are the same as in Appendix A: W-1d, W-1w, F-1d and F-1w are UNDERPOWERED-BY-COUNT; P-1d is AT-RISK; W-4h, F-4h, P-4h and P-veto are not flagged.
- W-1w has fewer flags over seven Block A years (30) than over the 3.5-year five-year train (47). Recount check: on the ten-year snapshot, the OLD train window (2022-01-01..2025-06-30) gives W 381 / 55 / 47 flags (4h / 1d / 1w), against Appendix A's 382 / 55 / 47. The signal code therefore reproduces the earlier counts. The difference is in where the flags fall in time, not a code change. The single 4h difference is not explained (the data was re-fetched and re-seeded from the same source). It is disclosed, not chased.
- S1 parity on the ten-year snapshot: 69,831 vs 69,831 signals, 0 differences (parity-s1-results-10y-snapshot.txt). That file's window labels say "Amendment-3 Block A/B (2024-01-01)", because the label text comes from the locked parity_s1.py. The actual cut uses the Amendment-4 SPLIT, 2024-01-01 17:00 UTC.
- Erratum (Amendment 4 sec 6.2, locked): "23 of 1,000 placebo draws" should read 22 of 1,000 (p = (1 + 22) / 1,001 = 0.022977).
