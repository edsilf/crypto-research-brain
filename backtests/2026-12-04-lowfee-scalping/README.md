# 2026-12-04-lowfee-scalping — STATUS (BACKTEST ONLY; no strategy has run on real data)

Question: does fast, low-fee 1-minute scalping (long+short) make money after Hyperliquid-style fees? Trigger: X post claiming 174 trades/hour, 3.7-min hold.
- PREREG.md (chmod 444) + AMENDMENT-1 (R1 Kalman, R2-X shape, m=126) + AMENDMENT-2 (shuffle B=4,999, control rows) — all hashed in ../PREREG-LOG.md.
- Code: code/ (locked, prereg/CODE-HASHES.sha256, logged "CODE LOCK"). Self-test: selftest-results.json (synthetic only). Scale timing: scale-timing-synthetic.json.
- Data pull: nohup code/fetch_1m.py (logs/fetch.log, data/reqlog). code/after_fetch.sh then writes DATA-QUALITY.md, MANIFEST.sha256, data/DATA-COMPLETE.json and COSTS.json automatically. COSTS.json must be hashed+logged by a reviewer/agent before the run (guard checks).
- To run (only after Overseer 3 AND Lead Brain log "lowfee-scalping clearance ... CLEARED" rows after the CODE LOCK row): `nice -n 19 taskset -c 6,7 python3 code/run_lowfee.py train`, then ONE `... holdout`. The driver refuses otherwise (verified).
- Round-2 files/processes: not touched. All processes nice 19, pinned to cores 6-7 (<= 2 cores).

## Update 2026-12-04 (Amendment 3, after Overseer 3 CHANGES)
- AMENDMENT-3-2026-12-04-O3-CHANGES.md (444, logged): two-key guard (code/guardlib.py, ported from round2 run_round2_v5.py), team-floor tier, second research gate (HL_TT_RANGE), holdout t>3, NON-COMPLIANT labels, winsorised/zero-volume rows, hard-coded research-only label.
- Code lock v2: prereg/CODE-HASHES-v2.sha256 (all code chmod 444). v1 hashes and selftest-results-v1-35checks.json are history.
- Run: `nice -n 19 taskset -c 6,7 python3 code/run_lowfee.py train --review <sha256 prefix of the clearance review>`; each key must be its own CLEARED row after the latest CODE LOCK and AMENDMENT rows. Train runs once.
