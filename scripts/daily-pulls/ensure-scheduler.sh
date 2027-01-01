#!/usr/bin/env bash
# Reinstall and restart the 06:00 America/Denver scheduler if it is missing.
# Prefers cron; falls back to a nohup loop if cron cannot be installed or run.
# Box replacements can wipe packages and processes, so run this after a fresh box.
# Does not message anyone. Does not trade.
set -euo pipefail
export TZ=America/Denver
export LC_ALL=C.UTF-8

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_DIR="$DIR/logs"
MODE_FILE="$DIR/scheduler-mode.txt"
PIDFILE="$DIR/scheduler-loop.pid"
mkdir -p "$LOG_DIR"
log="$LOG_DIR/ensure-scheduler.log"

ts() { date '+%Y-%m-%d %H:%M:%S %Z'; }
say() { echo "$(ts) $*" | tee -a "$log"; }

CRON_LINE="0 6 * * * TZ=America/Denver $DIR/run-daily-pull.sh >> $DIR/logs/cron.log 2>&1"
# The unique token we look for when installing/updating the crontab:
CRON_MARK="$DIR/run-daily-pull.sh"

cron_running() {
  pgrep -x cron >/dev/null 2>&1 || pgrep -x crond >/dev/null 2>&1
}

start_cron_daemon() {
  if cron_running; then
    return 0
  fi
  if command -v service >/dev/null 2>&1; then
    sudo service cron start >>"$log" 2>&1 || true
  fi
  if cron_running; then
    return 0
  fi
  # Package postinst may be blocked by policy-rc.d; start the binary directly.
  if [ -x /usr/sbin/cron ]; then
    sudo /usr/sbin/cron >>"$log" 2>&1 || true
  elif [ -x /usr/sbin/crond ]; then
    sudo /usr/sbin/crond >>"$log" 2>&1 || true
  fi
  cron_running
}

install_cron_package() {
  if command -v cron >/dev/null 2>&1 || [ -x /usr/sbin/cron ]; then
    return 0
  fi
  say "cron package missing; trying apt-get install"
  if ! command -v apt-get >/dev/null 2>&1; then
    say "apt-get not available"
    return 1
  fi
  sudo apt-get update -qq >>"$log" 2>&1 || true
  if ! sudo DEBIAN_FRONTEND=noninteractive apt-get install -y cron >>"$log" 2>&1; then
    say "apt-get install cron failed"
    return 1
  fi
  return 0
}

install_crontab() {
  local tmp existing
  tmp="$(mktemp)"
  existing="$(crontab -l 2>/dev/null || true)"
  if printf '%s\n' "$existing" | grep -F "$CRON_MARK" >/dev/null 2>&1; then
    # Refresh the line in case the path or wrappers changed.
    printf '%s\n' "$existing" | grep -vF "$CRON_MARK" >"$tmp" || true
  else
    printf '%s\n' "$existing" >"$tmp"
  fi
  # Ensure MAILTO and CRON_TZ once.
  if ! grep -q '^MAILTO=' "$tmp" 2>/dev/null; then
    # Prepend env lines.
    local body
    body="$(cat "$tmp")"
    {
      echo 'MAILTO=""'
      echo 'CRON_TZ=America/Denver'
      printf '%s\n' "$body"
    } >"$tmp"
  elif ! grep -q '^CRON_TZ=' "$tmp" 2>/dev/null; then
    local body
    body="$(cat "$tmp")"
    {
      echo 'CRON_TZ=America/Denver'
      printf '%s\n' "$body"
    } >"$tmp"
  fi
  echo "$CRON_LINE" >>"$tmp"
  # Drop extra blank lines at start from an empty prior crontab.
  crontab "$tmp"
  rm -f "$tmp"
}

loop_running() {
  if [ -f "$PIDFILE" ]; then
    local pid
    pid="$(cat "$PIDFILE" 2>/dev/null || true)"
    if [ -n "${pid:-}" ] && kill -0 "$pid" 2>/dev/null; then
      # Confirm it is our script, not a recycled PID.
      if [ -r "/proc/$pid/cmdline" ] && tr '\0' ' ' <"/proc/$pid/cmdline" | grep -q 'scheduler-loop.sh'; then
        return 0
      fi
    fi
  fi
  pgrep -f "$DIR/scheduler-loop.sh" >/dev/null 2>&1
}

start_loop() {
  if loop_running; then
    say "fallback loop already running"
    return 0
  fi
  say "starting nohup fallback loop (sleep-until-06:00)"
  nohup "$DIR/scheduler-loop.sh" >>"$LOG_DIR/scheduler-loop.log" 2>&1 &
  disown || true
  sleep 1
  if loop_running; then
    return 0
  fi
  say "failed to start fallback loop"
  return 1
}

# --- Technician 2026-12-04 (added; existing behavior above/below is unchanged) ---
# On every exit path, also (1) make sure the box-watchdog cron line exists and (2) catch up today's daily pull if
# the 06:00 slot was missed (box pause/replacement). Both are idempotent, best-effort, and never change the exit code.
WATCHDOG_ENSURE="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)/ops/box-watchdog/ensure-watchdog.sh"
WATCHDOG_CATCHUP="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)/ops/box-watchdog/catchup-daily-pull.sh"
post_hooks() {
  local rc=$?
  set +e
  if [ -x "$WATCHDOG_ENSURE" ]; then
    say "post-hook: ensure-watchdog.sh"
    "$WATCHDOG_ENSURE" 2>&1 | tee -a "$log"
  fi
  if [ -x "$WATCHDOG_CATCHUP" ]; then
    say "post-hook: catchup-daily-pull.sh"
    "$WATCHDOG_CATCHUP" 2>&1 | tee -a "$log"
  fi
  return $rc
}
trap post_hooks EXIT

say "ensure-scheduler: begin (TZ=$TZ)"

if install_cron_package && start_cron_daemon; then
  install_crontab
  say "cron daemon is running (pid $(pgrep -x cron || pgrep -x crond || echo unknown))"
  say "crontab installed:"
  crontab -l | tee -a "$log"
  printf 'cron\nverified_at=%s\ncrontab_line=%s\n' "$(ts)" "$CRON_LINE" >"$MODE_FILE"
  # If a leftover fallback loop is running, leave it. Two schedulers are still
  # safe because the pull is date-idempotent; prefer not to kill unknown PIDs
  # if this script is ever run in a shared box. Stop our loop only if we own it.
  if [ -f "$PIDFILE" ]; then
    pid="$(cat "$PIDFILE" 2>/dev/null || true)"
    if [ -n "${pid:-}" ] && [ -r "/proc/$pid/cmdline" ] && tr '\0' ' ' <"/proc/$pid/cmdline" | grep -q 'scheduler-loop.sh'; then
      say "stopping leftover fallback loop pid=$pid because cron is active"
      kill "$pid" 2>/dev/null || true
      rm -f "$PIDFILE"
    fi
  fi
  say "ensure-scheduler: using cron"
  exit 0
fi

say "cron unavailable; falling back to nohup loop"
if start_loop; then
  printf 'loop\nverified_at=%s\npidfile=%s\n' "$(ts)" "$PIDFILE" >"$MODE_FILE"
  say "ensure-scheduler: using fallback loop"
  exit 0
fi

say "ensure-scheduler: FAILED to start any scheduler"
printf 'failed\nverified_at=%s\n' "$(ts)" >"$MODE_FILE"
exit 1
