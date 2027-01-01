# Box-restore-check routine template (every 2 hours)

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.

Use this prompt for an external 2-hour scheduled routine. It bootstraps recovery after a full box replacement (when `cron` and running processes are gone, while persistent files survive).

## Routine prompt

Every 2 hours, check the box and recover scheduled jobs and background services if needed:

1. Check the persistent heartbeat **before** anything refreshes it:
   ```bash
   PYTHONDONTWRITEBYTECODE=1 python3 -B ops/reliability/auto_restore.py --check-heartbeat
   ```
   - Exit 0 = fresh.
   - Exit 1 = missing or >10 minutes old (already appended `BOX HEARTBEAT STALE` once to `ALERTS.md`).

2. Check the cron daemon and saved crontab:
   ```bash
   pgrep -x cron
   ops/reliability/restore_all.sh --check
   ```

3. If `cron` is not running, `crontab` is missing, or `restore_all.sh --check` reports anything missing, run:
   ```bash
   ops/reliability/restore_all.sh
   ```

4. If step 1 found a stale/missing heartbeat, step 3 ran a recovery, or live crontab differs from `box-health/crontab.saved`, run:
   ```bash
   PYTHONDONTWRITEBYTECODE=1 python3 -B ops/reliability/auto_restore.py
   ```
   If it exits 75 (another restore holds the lock), wait 10 seconds and retry up to 3 times.

5. Verify with:
   ```bash
   PYTHONDONTWRITEBYTECODE=1 python3 -B ops/reliability/auto_restore.py --dry-run
   ```

**Hard safety rules:** Never kill, stop, signal, or restart active heavy backtest or stress-test processes (anything holding the heavy-job lock). Do not trade or post anywhere. Stay silent when healthy; send the Lead Brain one short summary only if something was stale, recovered, or failed.
