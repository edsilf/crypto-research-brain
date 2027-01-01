# Logging helper (G8) and safety-trigger status helper (G7)

Built 2026-12-29 (late evening, MT) by the executor for Brain Architect, under the Owner's approval at 10:09 PM MT Dec 29, 2026. Both were approved on Dec 16, 2026 (RULES.md, Gatekeeping Audit Amendments G7 and G8) but never built.

## G8: ops/logging-helper/log_helper.py
- `append-decision`: appends one decisions.md entry whose header time is the box clock at the moment of writing, so header times are no longer typed by hand.
- `append-correction`: appends the decisions.md entry and the matching decisions/CORRECTIONS-INDEX.md row, numbered with the next free row number (highest existing number + 1), pointing back to that entry.
- Lock convention: takes `decisions.md.lock`, then `.decisions.lock` (and `decisions/CORRECTIONS-INDEX.md.lock` for a correction row).
- Append-only. Backs up each file before appending to `<workspace>/crypto-log-helper-backups/` (outside the brain). `--dry-run` prints and writes nothing. `--brain` points it at a copy for tests.
- Refuses a body line starting with `## ` and multi-line row fields; escapes `|` inside row fields.
- Example: `python3 -B ops/logging-helper/log_helper.py append-correction --who "Lead Technician" --title "Fix X" --body-file note.md --wrong "what went wrong" --fix "the fix" --approved "the Owner" --dry-run`

## G7: ops/logging-helper/safety_trigger_status.py
- Classifies a round's SAFETY-TRIGGER AUDIT status. It writes no log.
- RED only for real process misses: a missed overflow split, an unsent wake, a newly stale review or key, or a HOLD without a same-round fix that is not a gate failure.
- Reviews or keys that were already stale in the previous round are "carried-over stale": listed as INFO, not RED again.
- READY under 3 because families failed gates, HOLDs caused by a failed gate (such as BK-TOP6 at G10), or items sitting in the Stage 2 queue: "blocked by gate" (INFO), not RED.
- Optionally shows the count of packets that expired unsent today as INFO.
- The Crypto team work nudge routine writes the audit line itself; it will use this helper only once its instructions say so. Until then the routine may keep writing RED for old items.

## Test
`PYTHONDONTWRITEBYTECODE=1 python3 -B ops/logging-helper/test_logging_helper.py` (27 of 27 checks passed on 2026-12-29, on temp copies only).

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
