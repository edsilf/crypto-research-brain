#!/bin/bash
# Generic, path-free backup of the brain folder.
#   bash integrity/backup.sh [DEST_DIR]
# DEST_DIR defaults to ../brain-backups beside the brain folder.
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
NAME="$(basename "$ROOT")"
if [ "$#" -gt 0 ]; then DEST="$1"; else DEST="$(dirname "$ROOT")/brain-backups"; fi
mkdir -p "$DEST"
STAMP="$(date '+%Y%m%d-%H%M')"
OUT="$DEST/$NAME-backup-$STAMP.tar.gz"
tar -czf "$OUT" -C "$(dirname "$ROOT")" \
  --exclude="$NAME/backups" --exclude='*.bak*' \
  --exclude='*/data' --exclude='*.parquet' --exclude='*.zip' \
  --exclude='__pycache__' --exclude='.git' --exclude='venv' --exclude='.venv' \
  --exclude='*.env' --exclude='.env' --exclude='*secret*' \
  "$NAME"
( cd "$DEST" && sha256sum "$(basename "$OUT")" > "$(basename "$OUT").sha256" )
echo "wrote $OUT"
