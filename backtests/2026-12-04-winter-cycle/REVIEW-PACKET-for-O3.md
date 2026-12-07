# Overseer 3 review packet — winter-cycle (BACKTEST ONLY, not run)

Prepared 2026-12-04 23:04 MST (America/Denver) by the Crypto Backtester, after the CODE LOCK and Appendix A counts. No strategy outcome has been computed. The driver refuses until two distinct CLEARED rows (Overseer 3, then Lead Brain) are logged after the CODE LOCK. This packet is for review only; it is not itself a clearance.

Folder: `<brain-root>/backtests/2026-12-04-winter-cycle/`

## What to review
- PREREG.md (chmod 444) — frozen rules, TAU = ln(100), family m = 13, costs, controls, gates, two-key guard.
- prereg/CODE-HASHES.sha256 (chmod 444) and the 15 locked files it lists.
- selftest/selftest-results.json (120/120 PASS) and selftest/selftest-notes.md (two superseded first versions of checks).
- APPENDIX-A-counts.json — Block A signal counts only (no return, P&L or stop outcome).
- backtests/PREREG-LOG.md rows at 22:48 MST (PREREG), 23:04 MST (CODE LOCK), 23:04 MST (APPENDIX A).

## Hashes
| file | sha256 |
|---|---|
| PREREG.md | 1d6367e3036ce544c519634b41246e941fa338d326a04ad82d2560cd80ba0efa |
| prereg/CODE-HASHES.sha256 | dd1b06a8fe73615c02e4434431b5b26e2e0848a17169e02f03ce7590e39646e1 |
| selftest/selftest-results.json | 0c2dd124d733947069870171a2dbc4fad7cff6151a66c63c137dd2680da99cfe |
| APPENDIX-A-counts.json | e863748a3797cda2f17dd6e9b6f87b51e78c53404e2d6ed54deb8ddc51bf9ebc |
| references/SOURCES.md (cited in PREREG §0b) | b1f7d167415275f3785e9bb34a35d078d90b90664a5754272eee7680cf2e94ea |
| data-snapshot-10y/MANIFEST-10y.tsv (read in place, not copied) | 4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb |

A clearance row must quote the first 8 hex of the PREREG sha (`1d6367e3`) and a review sha prefix of 8+ hex from the review you file. Lead Brain's key must carry the same review prefix and must not name Overseer 3.

## Sources
references/SOURCES.md lines 218–222, dated §3 update 2026-12-04 22:46 MST, names WINTER-CYCLE, the CX twins of all four phi designs, and backtest as the planned test. Cited in PREREG §0b. The four-phi-designs folder was not edited.

## Self-test (synthetic only, re-run at lock)
120/120 PASS. Guard refusals (21/21) include zero rows, one key, a combined row, the wrong order, NOT CLEARED, a missing prereg or review sha, the wrong set name, an unlogged BUS fee file, and a tampered parquet. After this CODE LOCK row, the real driver still refuses (Lead Brain row found=False, Overseer 3 row found=False). No price was read by that check.

## Block A counts (train window, counts only)
Threshold 240 = ceil(100 / 0.41761). UPPER = per-coin entries spaced by cooldown + 1 bar, no cap. LOWER = cap 5, one per coin, held to the full hold. Expected Block B upper = 0.41761 × UPPER (Block B was not counted).

| variant | raw signals | UPPER | LOWER | flag | expected Block B upper |
|---|---:|---:|---:|---|---:|
| WC-1d-200-PHI-HALF | 88 | 74 | 55 | UNDERPOWERED-BY-COUNT | 30.9 |
| WC-1d-200-PHI-FULL | 107 | 92 | 51 | UNDERPOWERED-BY-COUNT | 38.4 |
| WC-1d-200-STRONG-HALF | 939 | 664 | 421 | OK-BY-COUNT | 277.3 |
| WC-1d-200-PV-HALF | 5 | 4 | 3 | UNDERPOWERED-BY-COUNT | 1.7 |
| WC-1d-200-AMP-HALF | 25 | 25 | 24 | UNDERPOWERED-BY-COUNT | 10.4 |
| WC-1d-MULTI-HALF | 1 | 1 | 1 | UNDERPOWERED-BY-COUNT | 0.4 |
| CX-PHI-TIME-4h | 1614 | 1607 | 1093 | OK-BY-COUNT | 671.1 |
| CX-PHI-TIME-1d | 238 | 238 | 183 | UNDERPOWERED-BY-COUNT | 99.4 |
| CX-PHI-SWING-4h-ST | 36 | 36 | 36 | UNDERPOWERED-BY-COUNT | 15.0 |
| CX-PHI-SWING-4h-S | 253 | 252 | 248 | OK-BY-COUNT | 105.2 |
| CX-PHI-SWING-4h-T | 533 | 533 | 489 | OK-BY-COUNT | 222.6 |
| CX-PHI-CONF-4h | 75 | 75 | 73 | UNDERPOWERED-BY-COUNT | 31.3 |
| CX-PHI-NEST-4h | 92 | 92 | 64 | UNDERPOWERED-BY-COUNT | 38.4 |

9 UNDERPOWERED-BY-COUNT, 0 AT-RISK, 4 OK-BY-COUNT. The 99% strong-cycle threshold (TAU = ln(100)) was left as locked; changing it would need a dated amendment. A count never changes a rule. Variants under about 240 train trades are flagged by count only.

## Cost and Binance.US
Kraken-primary pass/fail is unchanged. Binance.US BUS_TT / BUS_TT 2x rows are sensitivity only, read at run time from BINANCEUS-FEES.md; the guard requires that file's sha to be logged if the file exists. The fee file was not written or edited by this lock. If it is absent or unparsable at run time, those rows are "not measured".

## What is still required before any real-data run
1. Overseer 3 review, then a CLEARED row naming only Overseer 3, quoting PREREG sha prefix `1d6367e3` and the review sha prefix (8+ hex).
2. A separate CLEARED row naming only Lead Brain, after the CODE LOCK, with the same prefixes.
3. Then, and only then: `nice -n 19 python3 code/run_wc.py train --review <prefix>`, then holdout once, then final. BACKTEST ONLY: no paper, no live, no real money.
