# ops/cr9 — CR-9 quote-collection keep-alive and coverage watch (Lead Technician, 2026-12-06)

What CR-9 reads: Binance.US BTCUSD/ETHUSD/SOLUSD **L1** (`raw/quotes/binanceus/<UTC day>.csv.gz`) and **depth10**
(`raw/quotes/binanceus/depth10/<UTC day>.csv.gz`), both written by `<workspace>/backup-pulse-logger/logger.py`
(supervised by `supervisor.sh`, started by `ctl.sh`). A UTC day qualifies for a pair at >=1368 of 1440 minutes with >=1 row.

## Files
- `ensure-collector.sh` — idempotent keep-alive, `--check` = report only. Runs every 2 min from `box-watchdog/watchdog.sh` (cron) and from `restore-all.sh`.
  Repairs: pulse venv (from `ops/restore/pip-freeze-pulse-logger.txt`), dead supervisor (`ctl.sh start`), a logger that is alive but whose
  `status.json` is >240 s old even after a 45 s re-check (SIGTERM then SIGKILL on the logger child only; supervisor restarts it), and starts
  `_shared/spread_logger.py` and `forward/depth_logger.py` (the 5-minute REST loggers) if down. Writes `ensure.log`, one ALERTS.md line and one INCIDENTS.csv row per action.
- `coverage_watch.py` — every 2 min: regenerates `COVERAGE.md`; ALERTS.md lines for an open outage of >=3 min and when a day has used >36 / >72 missing minutes.
- `coverage.py` — manual per-day report with gap list: `python3 coverage.py 2026-12-06` (UTC dates).
- `dmesg-balloon-extract-20261206.txt` — evidence for the stall cause (virtio_balloon, systemd watchdog kills).
- `state/` — locks and state. Test-only env overrides: `CR9_PL`, `CR9_ALERTS`, `CR9_STALE_S`, `CR9_RECHECK_S`.

## What it cannot fix
Host-side VM pauses/forks and memory-balloon stalls freeze every process on the box at once; no in-box code can write rows while frozen.
A box replacement wipes cron: nothing runs until `restore-all.sh` (3-hourly "Box restore check" routine) or `ensure-scheduler.sh` is run.

## Hours since last write (SA-02c, 2026-12-06 18:30 MST)
`freshness.py` is the source for the hours-since-last-write line. `coverage_watch.py` appends it to COVERAGE.md; `box-watchdog/watchdog.py` writes the same line to `heartbeat.log` (prefix COLLECTORS) and to `ops/box-watchdog/collector-freshness.txt`.
