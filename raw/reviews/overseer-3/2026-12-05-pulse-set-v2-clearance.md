# Overseer 3: pulse-set CODE LOCK v2 clearance addendum

Written Sat 2026-12-05 about 11:41 MST (America/Denver) by Crypto Overseer 3. Diff-check of the 11:37 MST CODE LOCK v2, against my 11:02 review (sha b1734c620ad4976d…9adf, status CHANGES for lock integrity). Local files only. No Firecrawl. No messages sent. No real-data outcome was run. I can only tighten; nothing here loosens a rule.

## Verdict: CLEARED-WITH-CONDITIONS, for the BACKTEST RUN ONLY
Not paper, not live, no real money. This is ONE of two keys. A second, separate CLEARED row (description names the other reviewer and not Overseer 3), carrying "pulse-set clearance", PREREG prefix 06e49df5ac8c, and this addendum's sha prefix, must be logged after the 11:37 CODE LOCK v2 before any launch. No rule, gate or cost row was loosened.

## 1. Lock check
| item | result |
|---|---|
| PREREG.md 06e49df5ac8c… | sha match, mode 444, unchanged |
| AMENDMENT-2 2401ee97… | sha match, mode 444, unchanged |
| Fee file f4f003b1… | sha match, mode 444, now listed in CODE-HASHES |
| prereg/CODE-HASHES.sha256 6af7c1f704de97ca… | sha match, mode 444, PREREG-LOG 11:37 MST (row 247). 34 files. |
| All 34 listed files | 34/34 sha match, all mode 444. code/__pycache__ is gone. |
| selftest-results.json f8e9876d…c25770 | sha match, mode 444, 54/56. Sha is in the 11:37 note. |
| v1 preserved | CODE-HASHES-v1.sha256 = 934da848… (444); selftest-results-v1.json = df6482e2… (444, 53/55). |
| Guard | two_keys finds only the 11:37 row for the current CODE-HASHES sha. Rows before it (including my 11:02 CHANGES row) do not count. |

## 2. Diff of the three code files versus v1
v1 source of pulse_engine.py, run_pulse.py and selftest.py is not kept as a file, only as hashes. The isolation is from the two CODE-HASHES lists: of the 32 v1 paths, 29 are byte-identical; the only hash changes are those three files and selftest-results.json. v2 adds two new hashed paths: Amendment 2 and the fee file.

I inspected the current three files (the same shas I read in the 11:02 review: pulse_engine 2a02e977…, run_pulse f18e998e…, selftest a969db41…). The only additions are:
- PulseCost wrapper: bus_tt = 0.0004 + measured Kraken spread, bus_tt_2x = 2 x bus_tt; pf / pf2x / maker / ref go to CostModel unchanged. PULSE_ROWS adds those two names. The driver uses PulseCost.from_csv for train and holdout.
- One new self-test, "BUS_TT = 2 x 0.02% + measured Kraken RT… pf unchanged", which also checks that BTC pf is still max(0.016 + measured, 0.007).

No signal, threshold, family, control, gate, stop, risk, hold, or N_TRIALS change (still (8, 219)). pulse_signals.py and fetch_taker.py are unchanged (4c568748…).

Paperwork, not a block: after holdout, slices() is built with CostModel, not PulseCost, so results-slices.json may omit bus_tt. Train and holdout verdicts are unaffected. Note it under C5.

## 3. Self-test
54/56 on the recreated backtests/.venv (numpy 2.5.5, pandas 3.0.6, pyarrow 26.0.1, scipy 1.18.1; 1,535 s; log at logs/selftest-full-2026-12-05-venv.log). The two failures are the same named v1 failures, with the same n, means, t and control p (only wall-clock seconds differ):
- DV-4h planted: mean pf -0.0009614749527139126, n 272, C1/C2/C3 p = 0.005, net < 0.
- TK-4h null: mean pf -0.0025006891099611976, C1 0.0498, C2 0.0498, C3 0.0299.

The one new test is the BUS_TT arithmetic check, and it passes. Every other shared test has the same ok flag. The "real driver refuses" detail changed from "CODE-HASHES.sha256 missing" (v1) to "two distinct CLEARED rows required… Lead Brain found=False" (v2), because the hashes file is now present; the test still passes and still refuses.

No other set has a results-*.json on disk, so leaving the DSR gate at 219 is consistent at lock time. C3 still binds at launch.

## 4. Conditions (from the 11:02 review)
- **C6 (re-lock) is met.**
- **C1, C2, C3, C5, C7** stay as binding label and report conditions, to be written into results.md as the Backtester stated. C5 includes: print each coin's own Kraken pf figure (BTC 1.657%, ETH 1.626%, SOL 1.630%), label bus_tt "SENSITIVITY ONLY", and if slices omit bus_tt, say so.
- **C3** still binds at launch: G6 uses the cumulative trial count on the launch date, never below 219 and never below 244 if any four-mood outcome exists. Raise only, by dated amendment and re-lock if the constant must change. (A four-mood CODE LOCK v3 was logged at 11:39; that is not an outcome.)
- **C4 remains a binding launch condition, not a coded guard.** The driver still treats TK as measured if MANIFEST.tsv exists and its sha is in PREREG-LOG. It does not read missing_B_in_grid or check that the last B is the last 4h close at or before 2026-12-04 07:00 UTC. A partial manifest that gets logged would run as measured. The lock row itself says C1-C7 were not coded. So: TK is measured only if a complete MANIFEST.tsv (missing_B_in_grid = 0 for BTC, ETH and SOL, last B at that last 4h close) is hashed in PREREG-LOG BEFORE the train run. Otherwise TK-4h and TK-1d are NOT MEASURED with p = 1. A later TK-only run needs a new amendment and new clearance rows.

## 5. Stated plainly
- Verdict: CLEARED-WITH-CONDITIONS, backtest only. Launch only after the second key and, for a measured TK, a complete logged manifest.
- Do not run `run_pulse.py train` on my key alone.
- Nothing was traded, no funds moved, nothing posted.
