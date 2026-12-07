# 2026-12-04-four-mood — four-mood regime-switching backtest (BACKTEST ONLY, NOT RUN on real data)
- PREREG.md (chmod 444, sha c1f7654e5961f29364febac0d1cd60ee77c052e3082c92aea8da52b906b0692a, logged 21:41 MST). OPEN: The Owner's SOURCES.md rule (relayed 21:52 MST, after the 21:41 lock). Brain Architect's SOURCES.md (21:54 MST) has the entry at section 6, heading "Four-mood regime switching" (lines 148-154), but with no original link and no author on record (it was an image). Draft amendment: drafts/AMENDMENT-1-DRAFT-SOURCES-AND-ZERO-ATR.md. The run driver refuses until the SOURCES entry and a "four-mood SOURCES AMENDMENT" row exist.
- Code: code/ (chmod 444), hashes prereg/CODE-HASHES.sha256 (logged as "four-mood CODE LOCK").
- Self-test (synthetic only): selftest-results.json (30/30), parts selftest-part-*.json, logs/.
- Guard tests: guard-test-results.json (14/14: refuses with zero rows, one combined row, single key, rows before the lock, wrong review, NOT CLEARED, no SOURCES entry/amendment, holdout first, tampered code or data hash; opens only with two distinct rows after the lock and all integrity checks).
- Power: APPENDIX-A-2026-12-04-power-counts.md + COUNTS-train.json (counts only).
- Run (only after both CLEARED rows): `nice -n 19 taskset -c 6,7 python3 code/run_fourmood.py train --review <sha prefix>` then `... holdout --review <sha prefix>` once.
- Rerun self-test: `cd code && nice -n 19 taskset -c 6,7 python3 selftest.py all`; guard tests: `python3 guard_test.py`.
