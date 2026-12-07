#!/usr/bin/env bash
# One-shot portable bundle of the crypto research brain.
# Not scheduled. Run by hand only:
#   bash <brain-root>/ops/export_bundle.sh
set -euo pipefail

ROOT="<brain-root>"
PARENT="<workspace>/brains"
DEST_DIR="<workspace>/exports"
STAMP="$(TZ=America/Denver date +%Y%m%d)"
OUT="${DEST_DIR}/crypto-brain-${STAMP}.tar.gz"
LIST="$(mktemp)"
trap 'rm -f "${LIST}"' EXIT

mkdir -p "${DEST_DIR}"

if [[ ! -d "${ROOT}" ]]; then
  echo "error: brain folder not found: ${ROOT}" >&2
  exit 1
fi

# Archive paths are relative to <workspace>/brains so the tarball starts with crypto/.
# Exclude secrets and env files, virtualenvs, caches, and any file over 50 MB.
cd "${PARENT}"
find crypto -type f ! -size +50M \
  ! -name '*.env' \
  ! -name '.env' \
  ! -name '.env.*' \
  ! -name '*.pem' \
  ! -name '*.pyc' \
  ! -name '*.pyo' \
  ! -path '*/.venv/*' \
  ! -path '*/.venv-*/*' \
  ! -path '*/venv/*' \
  ! -path '*/venv.*/*' \
  ! -path '*/__pycache__/*' \
  ! -path '*/.cache/*' \
  ! -path '*/secrets/*' \
  ! -path '*/.git/objects/pack/*' \
  -print0 | sort -z > "${LIST}"

# Guard (added 2026-12-06, Lead Technician, per Lead Brain): find -type f never follows symlinks,
# but double-check that every listed path resolves inside ${ROOT}; abort if anything escapes.
while IFS= read -r -d '' f; do
  real="$(realpath -- "${PARENT}/${f}")"
  case "${real}" in
    "${ROOT}"/*) ;;
    *) echo "error: ${f} resolves outside ${ROOT} (${real}); refusing to export" >&2; exit 1 ;;
  esac
done < "${LIST}"

COUNT="$(tr -cd '\0' < "${LIST}" | wc -c)"
echo "packing ${COUNT} files into ${OUT}"

set +e
tar -czf "${OUT}.partial" --null -T "${LIST}"
code=$?
set -e

# GNU tar: 0 = ok, 1 = warning (for example a live file changed) but the archive was written, >=2 = fatal
if [[ ! -s "${OUT}.partial" ]]; then
  echo "error: archive was not written" >&2
  exit 1
fi
if [[ "${code}" -ge 2 ]]; then
  echo "error: tar failed with exit ${code}" >&2
  rm -f "${OUT}.partial"
  exit "${code}"
fi
if [[ "${code}" -eq 1 ]]; then
  echo "warning: tar reported a change or warning; keeping the archive"
fi

mv -f "${OUT}.partial" "${OUT}"
BYTES="$(wc -c < "${OUT}" | tr -d ' ')"
echo "wrote ${OUT} (${BYTES} bytes)"
