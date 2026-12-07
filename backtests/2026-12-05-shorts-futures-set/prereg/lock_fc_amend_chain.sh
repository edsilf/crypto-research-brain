#!/bin/bash
# Wait for logs/pipeline-fcw.log to say DONE, then run lock_fc_amend.sh (amendment rows, self-test,
# CODE LOCK v2, Appendix FC-W train-only counts with N_eff, driver refusal check) and write
# REVIEW-PACKET-for-O3-v2.md. If the pipeline fails, stop and do not lock. BACKTEST ONLY.
# Usage: nice -n 19 bash prereg/lock_fc_amend_chain.sh [pipeline_pid]
set -uo pipefail
cd "$(dirname "$0")/.."
LOG=logs/lock-fc-amend-chain.log
PIPE=logs/pipeline-fcw.log
PIPELINE_PID="${1:-}"
SOURCES=../../references/SOURCES.md
SOURCES_PREFIX_SHA=9fb28085bac4d5001aafdeecb7e9ee4cd5d6b784be9264722827cc601fda1825   # first 304 lines of SOURCES.md (Brain Architect 01:27 MST entry, lines 294-304); the file keeps growing

say() { echo "$(date '+%Y-%m-%d %H:%M:%S MST') $*" | tee -a "$LOG"; }
fail() { say "STOP: $*"; echo "$(date '+%Y-%m-%d %H:%M:%S MST') CHAIN STOPPED: $*" >> logs/progress.log; exit 1; }
strip() { awk '/^## 0b/{s=1} /^## 1\./{s=0} !s' "$1"; }

preflight_docs() {
  local got H LAST f d
  got=$(head -n 304 "$SOURCES" | sha256sum | cut -d' ' -f1)
  [ "$got" = "$SOURCES_PREFIX_SHA" ] || fail "SOURCES.md first 304 lines changed: $got != $SOURCES_PREFIX_SHA"
  for f in prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md; do
    if grep -q "MISSING" <(sed -n '/^## 0b/,/^## 1\./p' "$f"); then
      fail "$f sec 0b still has MISSING"
    fi
    d="prereg/drafts/$(basename "$f")"
    [ -f "$d" ] || fail "frozen draft $d missing"
    diff -q <(strip "$f") <(strip "$d") > /dev/null || fail "$f differs from frozen draft outside sec 0b"
    H=$(sha256sum "$d" | cut -d' ' -f1)
    LAST=$(awk '/^frozen /{b=""} {b=b $0 ORS} END{printf "%s",b}' prereg/AMENDMENT-DRAFT-SHAS.txt)
    echo "$LAST" | grep -q "^${H}  drafts/$(basename "$f")$" || fail "$d sha $H is not in the latest freeze block of AMENDMENT-DRAFT-SHAS.txt"
  done
  say "preflight docs ok"
}

wait_pipeline() {
  say "waiting for $PIPE to say DONE (pipeline pid ${PIPELINE_PID:-unknown})"
  while true; do
    if [ -f "$PIPE" ]; then
      if grep -q ' STOP:' "$PIPE"; then
        fail "pipeline reported failure; not locking. last lines: $(tail -8 "$PIPE" | tr '\n' ' | ')"
      fi
      if tail -n 1 "$PIPE" | grep -q ' DONE$'; then
        say "pipeline DONE: $(tail -1 "$PIPE")"
        return 0
      fi
    fi
    if [ -n "$PIPELINE_PID" ] && ! kill -0 "$PIPELINE_PID" 2>/dev/null; then
      sleep 2
      if [ -f "$PIPE" ] && tail -n 1 "$PIPE" | grep -q ' DONE$'; then
        say "pipeline DONE after pid exit: $(tail -1 "$PIPE")"
        return 0
      fi
      fail "pipeline pid $PIPELINE_PID exited without DONE; not locking. log: $( [ -f "$PIPE" ] && tail -8 "$PIPE" | tr '\n' ' | ' )"
    fi
    sleep 30
  done
}

preflight_data() {
  [ -f data-binance/MANIFEST-binance.sha256 ] || fail "MANIFEST-binance.sha256 missing after pipeline DONE; not locking"
  [ -f data-binance/universe/TOP25-monthly.csv ] || fail "TOP25-monthly.csv missing after pipeline DONE; not locking"
  [ -f data-binance/COVERAGE-BN.md ] || fail "COVERAGE-BN.md missing after pipeline DONE; not locking"
  [ -f APPENDIX-FC-W-counts-prelock.json ] || fail "APPENDIX-FC-W-counts-prelock.json missing after pipeline DONE; not locking"
  sha256sum -c --quiet data-binance/MANIFEST-binance.sha256 || fail "data-binance manifest check failed; not locking"
  say "preflight data ok"
}

mkdir -p logs
say "chain start (pid $$)"
preflight_docs
wait_pipeline
preflight_docs
preflight_data
say "running prereg/lock_fc_amend.sh"
if ! bash prereg/lock_fc_amend.sh >> "$LOG" 2>&1; then
  fail "lock_fc_amend.sh failed; not treating the set as locked. see this log."
fi
say "lock_fc_amend.sh finished"
if ! grep -q "driver refuses for SA, FC and HG" "$LOG"; then
  fail "lock finished but driver-refuse confirmation not found in the log"
fi
say "writing REVIEW-PACKET-for-O3-v2.md"
if ! python3 code/write_review_packet_v2.py >> "$LOG" 2>&1; then
  fail "write_review_packet_v2.py failed after a successful lock"
fi
echo "$(date '+%Y-%m-%d %H:%M:%S MST') REVIEW-PACKET-for-O3-v2.md written: $(sha256sum REVIEW-PACKET-for-O3-v2.md | cut -d' ' -f1)" >> logs/progress.log
say "CHAIN COMPLETE"
echo "$(date '+%Y-%m-%d %H:%M:%S MST') CHAIN COMPLETE" >> logs/progress.log
exit 0
