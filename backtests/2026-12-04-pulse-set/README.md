# Pulse set (PULSE-VOLSPIKE, PULSE-TAKER, PULSE-QUIETLOUD, PULSE-DIVERGE): BACKTEST ONLY, NOT RUN
- PREREG.md (sha 06e49df5ac8c306906ca465b03b25fe78e4b2f50943883f12a4883b799d7a3b0, logged 21:46 MST) + AMENDMENT-1 (SOURCES citation, guard, holdout bar, cost floor).
- Code locked: prereg/CODE-HASHES.sha256 (32 files, sha 934da8480393f993c310f99c452c7d2b588aeceaae9c604de5f383c597aaa9a4, logged 22:21 MST).
- Self-test: selftest-results.json (53/55; see selftest-notes.md), selftest-fpr-TK-4h.json, selftest-dv4h-diagnostic.json.
- Counts/power: APPENDIX-A-signal-counts.tsv.
- Taker reach: taker-probe/coverage.tsv; pilots pilot.json, pilot2.json.
- Taker fetch (running, data only): code/fetch_taker.py BTC | SOL | ETH -> data/taker/<COIN>/part-*.parquet, logs/fetch-*.log.

## Next steps (in order)
1. When the three fetches print DONE: `nice -n 19 ../.venv/bin/python code/fetch_taker.py --finalize` -> data/taker/MANIFEST.tsv; log its sha in PREREG-LOG ("pulse-set TAKER DATA" row). Without it TK = NOT MEASURED.
2. Overseer 3 and Lead Brain each add their own CLEARED row (description column names the reviewer; text contains "pulse-set clearance" and 06e49df5ac8c), below the CODE LOCK row.
3. `cd code && nice -n 19 ../../.venv/bin/python run_pulse.py train`, then `... run_pulse.py holdout` once (writes results-slices.json too).
