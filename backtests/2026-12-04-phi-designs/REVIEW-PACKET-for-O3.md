# Overseer 3 review packet — phi-designs (BACKTEST ONLY, not run)

Prepared 2026-12-05 00:10 MST (America/Denver) by the Crypto Backtester, after the CODE LOCK and Appendix A counts. No strategy outcome has been computed. The driver refuses until two distinct CLEARED rows (Overseer 3, then Lead Brain) are logged after the CODE LOCK. This packet is for review only; it is not itself a clearance.

Folder: `<brain-root>/backtests/2026-12-04-phi-designs/`

## What to review
- PREREG.md (chmod 444) — frozen rules, Holm m = 7, DSR n_trials 7 and 209, PBO gate, costs, controls, two-key guard, SCREEN / information-only labels.
- CODE-HASHES.sha256 (chmod 444) and the 8 locked code files plus selftest/selftest-results.json it lists.
- selftest/selftest-results.json (106/106 PASS).
- APPENDIX-A-counts.json — Block A signal counts only (no return, P&L or stop outcome).
- backtests/PREREG-LOG.md rows at 22:42 MST (PREREG lock), 22:48 MST (BINANCEUS-FEES.md sha f4f003b1), 00:05 MST (CODE LOCK), 00:10 MST (APPENDIX A).

## Hashes
| file | sha256 |
|---|---|
| PREREG.md | 6ac2bd786b9905522b86499d9152dc0fd78e8e348bd177439142972590707c71 |
| CODE-HASHES.sha256 | f770bc55bc37c5daaa3f3e62d8947c343b9d165e417aab74608cdc256c859e23 |
| selftest/selftest-results.json | 155468251ea1fc9a7d85c5e157496a0e2fe6dc3d535084922d543c4f1054f92c |
| APPENDIX-A-counts.json | acac984973f8266fdf84c4f941c04fe3fad71c3951f7841d202de9b926e41bfe |
| references/SOURCES.md (cited in PREREG §0b at lock) | f70d2903690cb83e0fb64f5e2b768e1e90f324ee8c1f8ada1da9f2fdf28edb2a |
| data-snapshot/MANIFEST-10y.tsv | 4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb |
| backtests/_shared/fees/BINANCEUS-FEES.md (run-time fee source) | f4f003b198eb0ccf10d672ba768fac4ddc99c47a225096c51408b7aaa60ff551 |

A clearance row must quote the first 8 hex of the PREREG sha (`6ac2bd78`) and of the CODE-HASHES sha (`f770bc55`), and a review sha prefix of 8+ hex from the review you file. The event column must start with "phi-designs clearance". Lead Brain's key must carry the same prefixes, must not name Overseer 3, and must be a different row from Overseer 3's. A combined row naming both satisfies neither key.

## Sources
PREREG §0b cites references/SOURCES.md section 3 "D. Winter's golden-ratio market idea" plus the 22:07 MST update confirming the Owner's sources: the 2014 FractalWAVE talk (https://www.youtube.com/watch?v=VobGOe-RHqg, uploaded Mar 8, 2014), the essay https://www.goldenmean.info/stockmkt/ (signed "Spring 96"), and https://www.fractaleconomics.net/. Poster: D. Winter. The cited file sha at lock (22:41 MST) is f70d2903690cb83e0fb64f5e2b768e1e90f324ee8c1f8ada1da9f2fdf28edb2a. Later append-only updates have changed the live file sha; the cited section remains the binding source line. PHI-TIME also points at the Fibonacci time-cycles note in the same section; PHI-CONF's 0.618/1.618 price levels also cite "Fibonacci retracement levels" (Batchelor and Ramyar; Tsinaslanidis et al. 2022; found by the Researcher, not from the Owner). Fidelity note in §0b: these four designs are the team's specs from decisions.md 21:30, not Winter's literal method.

## Self-test (synthetic only)
106/106 PASS (unit 75/75, plantA 18/18, plantB 13/13). Guard refusals include zero rows, one combined row naming both keys, keys before the CODE LOCK, NOT CLEARED, and wrong shas. After this CODE LOCK row, `code/run_phi.py train` still refuses: Lead Brain row found=False, Overseer 3 row found=False; no price was read. The Binance.US fee-file guard accepts the logged file (sha f4f003b1…; parser yields 0.0002 per side) and refuses when that sha is absent from the log, the file is missing, or registered copies differ.

## Block A counts (train window, counts only)
Threshold 240 = ceil(100 / 0.41761). UPPER = per-coin entries spaced by cooldown + 1 bar, no cap. LOWER = cap 5, one per coin, held to the full hold. Expected Block B upper = 0.41761 × UPPER (Block B was not counted).

| variant | label | raw signals | UPPER | LOWER | flag | expected Block B upper |
|---|---|---:|---:|---:|---|---:|
| PHI-TIME-4h | SCREEN | 1614 | 1607 | 990 | OK-BY-COUNT | 671.1 |
| PHI-TIME-1d | SCREEN | 238 | 238 | 194 | UNDERPOWERED-BY-COUNT | 99.4 |
| PHI-SWING-4h-ST | SCREEN | 36 | 36 | 36 | UNDERPOWERED-BY-COUNT | 15.0 |
| PHI-SWING-4h-S | INFORMATION-ONLY | 253 | 252 | 246 | OK-BY-COUNT | 105.2 |
| PHI-SWING-4h-T | SCREEN | 533 | 533 | 470 | OK-BY-COUNT | 222.6 |
| PHI-CONF-4h | INFORMATION-ONLY | 75 | 75 | 70 | UNDERPOWERED-BY-COUNT | 31.3 |
| PHI-NEST-4h | SCREEN | 92 | 92 | 51 | UNDERPOWERED-BY-COUNT | 38.4 |

4 UNDERPOWERED-BY-COUNT, 0 AT-RISK, 3 OK-BY-COUNT. The PREREG's pre-count structural expectation (from synthetic random-walk rates only) named PHI-SWING-4h-ST, PHI-CONF-4h and PHI-NEST-4h; those three are under the bar, and PHI-TIME-1d is also under it (UPPER 238). A count never changes a rule. Variants under about 240 train trades are flagged by count only. Per-coin raw counts are in APPENDIX-A-counts-script.json (the locked script's native dump).

## Cost and Binance.US
Kraken-primary pass/fail is unchanged: team floor max(2 × 0.80% + measured, 0.70%) plus the 2x hurdle. Binance.US BUS_TT / BUS_TT_2X rows are sensitivity only, read at run time from BINANCEUS-FEES.md (sole copy at backtests/_shared/fees/, sha f4f003b198eb0ccf10d672ba768fac4ddc99c47a225096c51408b7aaa60ff551, logged 22:48 MST). The 0.70% floor is not applied to BUS_TT. No Binance or Binance.US price data. The guard requires that file's full sha to be logged and a single unambiguous base taker value.

## What is still required before any real-data run
1. Overseer 3 review, then a CLEARED row whose event column starts with "phi-designs clearance", naming only Overseer 3, quoting PREREG sha prefix `6ac2bd78` and CODE-HASHES sha prefix `f770bc55`, plus the review sha prefix (8+ hex).
2. A separate CLEARED row naming only Lead Brain, after the CODE LOCK, with the same prefixes.
3. Then, and only then: `nice -n 19 python3 code/run_phi.py train`, then holdout once, then final. BACKTEST ONLY: no paper, no live, no real money.
