#!/bin/bash
# Box-local Sunday honesty-check loop (not a routine). First fire: Sun 2026-12-06 18:00 America/Denver.
# Logs to memory/sunday-check/sunday_loop.log. Failures also go to ALERTS.md via sunday_check.py.
set -euo pipefail
DIR=<brain-root>/memory
ROOT=<brain-root>
LOG=$DIR/sunday-check/sunday_loop.log
PIDFILE=$DIR/sunday_loop.pid
LOCK=$DIR/sunday_loop.lock
mkdir -p "$DIR/sunday-check"
echo $$ > "$PIDFILE"
exec 9>"$LOCK"
if ! flock -n 9; then
  echo "$(date '+%F %T %Z') already holds sunday_loop.lock" | tee -a "$LOG"
  exit 1
fi
cd "$DIR"
PY=<brain-root>/backtests/paper-fleet/venv/bin/python
"$PY" - "$DIR" "$LOG" "$ROOT" << 'PY'
import os, sys, time, subprocess, traceback
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from pathlib import Path

DENVER = ZoneInfo("America/Denver")
DIR, LOG, ROOT = sys.argv[1], sys.argv[2], sys.argv[3]
script = Path(DIR) / "sunday_check.py"
alerts = Path(ROOT) / "ALERTS.md"
first = datetime(2026, 12, 6, 18, 0, 0, tzinfo=DENVER)

def log(msg):
    ts = datetime.now(DENVER).strftime("%Y-%m-%d %H:%M:%S %Z")
    line = f"{ts} {msg}\n"
    with open(LOG, "a") as f:
        f.write(line)
    print(line, end="", flush=True)

def next_sunday_1800(now=None):
    now = now or datetime.now(DENVER)
    # first allowed fire
    if now < first:
        return first
    # next Sunday 18:00 strictly after now, or today if Sunday and still before 18:00
    d = now
    days_since_sun = (d.weekday() + 1) % 7
    cand = (d - timedelta(days=days_since_sun)).replace(hour=18, minute=0, second=0, microsecond=0)
    if cand <= now:
        cand += timedelta(days=7)
    if cand < first:
        cand = first
    return cand

log(f"sunday_loop start pid={os.getpid()} first_fire={first.isoformat()}")
while True:
    nxt = next_sunday_1800()
    now = datetime.now(DENVER)
    wait = max(0, (nxt - now).total_seconds())
    log(f"sleeping {wait:.0f}s until {nxt.isoformat()}")
    # release is implicit; sleep in chunks so a restart can be noticed; close inherited locks not applicable
    end = time.time() + wait
    while time.time() < end:
        time.sleep(min(3600, end - time.time()))
    log("running sunday_check.py")
    try:
        r = subprocess.run([sys.executable, str(script)], cwd=DIR, capture_output=True, text=True)
        log(f"exit={r.returncode} stdout={r.stdout.strip()!r} stderr={r.stderr.strip()!r}")
        if r.returncode != 0:
            ts = datetime.now(DENVER).strftime("%Y-%m-%d %H:%M:%S %Z")
            with open(alerts, "a") as f:
                f.write(f"\n## [{ts}] [Crypto Backtester] Sunday honesty check loop: sunday_check.py exit {r.returncode}\n\n```\n{r.stderr}\n```\n")
    except Exception:
        ts = datetime.now(DENVER).strftime("%Y-%m-%d %H:%M:%S %Z")
        tb = traceback.format_exc()
        log("exception " + tb)
        with open(alerts, "a") as f:
            f.write(f"\n## [{ts}] [Crypto Backtester] Sunday honesty check loop exception\n\n```\n{tb}\n```\n")
    # avoid a tight loop if the clock is wrong
    time.sleep(5)
PY
