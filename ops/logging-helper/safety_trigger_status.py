#!/usr/bin/env python3
"""G7 safety-trigger status helper: decides the status word for a round's SAFETY-TRIGGER AUDIT line.

Approved Dec 16, 2026 (gatekeeping audit rec. 7, RULES.md G7); built 2026-12-29 under the Owner's 10:09 PM MT approval.

Rule (G7): READY that is low because families failed their gates is logged "blocked by gate", not RED, and the
overflow goes to fix preregs. RED stays for real process misses: unsent wakes, stale reviews or keys, missed splits.

What this helper adds, so old waiting items stop producing RED lines:
  - A review or key that was already older than one round in the previous round's audit line is "carried-over stale".
    It is listed as INFO (still open, still counted) and does not make the round RED by itself.
  - A review or key that became older than one round since the previous round is "newly stale" and is RED.
  - A HOLD whose family failed a gate (for example BK-TOP6 refused at G10) is "blocked by gate" (INFO), not RED.
  - A HOLD without a same-round fix that is NOT a gate failure is RED (missed trigger = RED, Dec 15).
  - Items waiting only because their family failed a gate, or sitting in the Stage 2 queue, are "blocked by gate" (INFO).
Status words: RED if any real process miss; else "blocked by gate" if READY is under 3 and the low READY is explained
by gate failures or Stage 2 queue items; else OK.
This helper only classifies. It writes no log. Old audit lines are never edited.

Input: a JSON file (or stdin) with keys:
  ready (int), ready_floor (int, default 3),
  split_due_but_not_fired (bool), unsent_wakes (list of str),
  newly_stale (list of str), carried_over_stale (list of str),
  holds_blocked_by_gate (list of str), holds_without_fix (list of str),
  waiting_blocked_by_gate (list of str), waiting_stage2_queue (list of str),
  packets_expired_unsent_today (int, optional; shown as INFO only).
Usage: python3 -B ops/logging-helper/safety_trigger_status.py input.json
"""
import json
import sys


def classify(d: dict) -> dict:
    ready = int(d.get("ready", 0))
    floor = int(d.get("ready_floor", 3))
    red, info = [], []

    if d.get("split_due_but_not_fired"):
        red.append("overflow split was due but did not fire")
    for w in d.get("unsent_wakes", []) or []:
        red.append(f"unsent wake: {w}")
    for s in d.get("newly_stale", []) or []:
        red.append(f"newly stale review/key (older than one round since the previous round): {s}")
    for h in d.get("holds_without_fix", []) or []:
        red.append(f"HOLD without a same-round fix: {h}")

    carried = d.get("carried_over_stale", []) or []
    if carried:
        info.append(f"carried-over stale reviews/keys still open: {len(carried)} (INFO, already reported; not a new miss)")
    gate_holds = d.get("holds_blocked_by_gate", []) or []
    if gate_holds:
        info.append(f"blocked by gate: HOLD {', '.join(gate_holds)} (family failed a gate)")
    gate_wait = d.get("waiting_blocked_by_gate", []) or []
    s2 = d.get("waiting_stage2_queue", []) or []
    if gate_wait:
        info.append(f"blocked by gate: {len(gate_wait)} waiting items whose family failed a gate")
    if s2:
        info.append(f"blocked by gate: {len(s2)} waiting items sitting in the Stage 2 queue")
    exp = d.get("packets_expired_unsent_today")
    if exp is not None:
        info.append(f"packets expired unsent today: {int(exp)} (INFO, delivery gap; the Dec 25 fix released the lock)")

    if red:
        status = "RED"
    elif ready < floor and (gate_holds or gate_wait or s2):
        status = "blocked by gate"
    else:
        status = "OK"
    return {"status": status, "red_reasons": red, "info": info}


def format_line(res: dict) -> str:
    parts = [res["status"]]
    if res["red_reasons"]:
        parts.append("RED reasons: " + "; ".join(res["red_reasons"]))
    if res["info"]:
        parts.append("INFO: " + "; ".join(res["info"]))
    return " | ".join(parts)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    raw = open(argv[0], encoding="utf-8").read() if argv else sys.stdin.read()
    res = classify(json.loads(raw))
    print(format_line(res))
    print(json.dumps(res, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
