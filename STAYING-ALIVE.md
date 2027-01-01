# Staying alive: crash, lag, and restart protection

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

This page explains, in plain words, how the Crypto Research Brain avoids lagging, crashing, or staying dead after a reboot or host replacement.

## Why things stop (and how v1.1 handles each one)

1. **A background loop crashes or gets killed.**
   - A 5-minute cron job (`ops/reliability/auto_restore.py`) checks every configured background service and restarts any stopped one without launching duplicates.
   - A 2-minute box watchdog (`ops/reliability/watchdog.py`) checks service targets and memory health.
2. **Crontab gets wiped or overwritten.**
   - `auto_restore.py` compares the live crontab against `crontab.saved` (verified by SHA-256). If anything is missing or changed, it saves a copy of the unexpected crontab in `crontab-replaced/` and restores the approved `crontab.saved`.
3. **The whole machine restarts or is replaced (cron itself is gone).**
   - On a replaced container or VM, persistent files survive but `cron` and running processes are gone, so `@reboot` never runs.
   - A 2-hour external routine (`ops/reliability/BOX-RESTORE-ROUTINE-TEMPLATE.md`) acts as the bootstrap: it checks the persistent heartbeat first, runs `ops/reliability/restore_all.sh` to reinstall/start cron and services, and runs `auto_restore.py` to restore the exact saved crontab.
4. **Memory pressure or two heavy jobs colliding (OOM crashes and lag).**
   - The watchdog reads `MemAvailable` from `/proc/meminfo` (not raw `MemFree`, which triggers false alarms from normal Linux page caching).
   - Heavy jobs (long backtests, stress tests, or large audio/data jobs) run through `ops/reliability/heavy_job_lock.sh` (`flock`). Only **one** heavy job runs at a time, preventing OOM kills and system lag.
5. **A multi-day backtest gets interrupted mid-run.**
   - Long backtests and stress tests must use `ops/reliability/checkpoint_resume.py` (modeled on the OPTC g3 and Batch 4 checkpoint designs): write atomic checkpoints every ~10–15 minutes using temp-file + rename, derive per-item random seeds deterministically from item index, skip finished items on restart, and pass a kill-and-resume bit-exact test before full-scale execution.
6. **Stuck team handoffs (packet deadlocks).**
   - Unsent wake packets expire after 1 round (4 hours), code-lock packets and research/backtest wakes run in separate lanes, stale pending flags clear automatically on every weekly reset, and two consecutive expirations or burn >5% behind pace auto-escalate instead of silently stalling. There is no automatic retry of expired packets. See `pacing-kit/WAKE-RELAY-ROUTINE-TEMPLATE.md`.

## Quick test (safe, runs only in /tmp)

```bash
python3 ops/reliability/test_reliability.py
```

This simulates crontab loss, stale heartbeat, stopped services, heavy-job lock contention, and a mid-run crash-and-resume — all inside temporary `/tmp` folders without touching your live crontab or processes.
