# Reliability kit (`ops/reliability/`)

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

Generic, path-free templates for keeping a research brain running smoothly without lagging, crashing silently, or losing multi-day backtest progress.

## Files

| File | Role |
|---|---|
| `auto_restore.py` | 5-minute cron job: checks heartbeat (>10 min stale -> alerts once), verifies `crontab.saved` SHA-256, restores missing/changed crontab, restarts stopped services, refreshes heartbeat. Serialized with `flock` (exit 75 if busy). |
| `restore_all.sh` | Idempotent cron + service bootstrap script with `--check` (read-only) and repair mode. Closes lock fd on spawned children so children never hold the lock. |
| `watchdog.py` | 2-minute box watchdog: checks `MemAvailable` from `/proc/meminfo` and restarts stopped targets defined in a simple TSV file. |
| `heavy_job_lock.sh` | Single-heavy-job slot wrapper (`flock`). Guarantees only one heavy backtest, stress test, or transcription runs at a time. |
| `checkpoint_resume.py` | Reusable atomic checkpoint-and-resume helper for long backtests (temp-file + `os.replace`, deterministic per-item seeds, skip-completed on restart). |
| `BOX-RESTORE-ROUTINE-TEMPLATE.md` | Generic 2-hour routine prompt that bootstraps recovery after a full box replacement. |
| `test_reliability.py` | Self-contained test suite that simulates reboot, crontab loss, stale heartbeat, service restart, lock contention, and mid-run crash-and-resume in `/tmp`. |

## Never kill heavy jobs

`auto_restore.py` and `restore_all.sh` only start stopped background services and repair cron. They never send signals to, kill, or restart active backtest or stress-test jobs.

## Running the test suite

```bash
python3 ops/reliability/test_reliability.py
```
