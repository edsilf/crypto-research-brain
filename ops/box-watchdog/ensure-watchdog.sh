#!/usr/bin/env bash
# Idempotent: make sure cron is installed+running and the box-watchdog crontab line exists.
# Run after a box replacement (apt packages, incl. cron, do not survive). Touches only the
# watchdog's own crontab line; never edits or removes other lines.
set -euo pipefail
LINE='*/2 * * * * <brain-root>/ops/box-watchdog/watchdog.sh >> <brain-root>/ops/box-watchdog/state/cron.err 2>&1 # box-watchdog (Technician 2026-12-04)'
MARK='<brain-root>/ops/box-watchdog/watchdog.sh'
if ! command -v cron >/dev/null 2>&1 && [ ! -x /usr/sbin/cron ]; then
  sudo apt-get update -qq && sudo DEBIAN_FRONTEND=noninteractive apt-get install -y cron
fi
pgrep -x cron >/dev/null || sudo /usr/sbin/cron
cur="$(crontab -l 2>/dev/null || true)"
if ! printf '%s\n' "$cur" | grep -qF "$MARK"; then
  { printf '%s\n' "$cur"; echo "$LINE"; } | crontab -
  echo "added watchdog cron line"
else
  echo "watchdog cron line already present"
fi
pgrep -a -x cron
