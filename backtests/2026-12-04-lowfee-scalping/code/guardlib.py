#!/usr/bin/env python3
"""Two-key clearance logic for the lowfee-scalping driver (ported from backtests/round2-2026-12/drafts/run_round2_v5.py, tightened by AMENDMENT 3).
Pure functions on the PREREG-LOG.md lines: no file access, so the self-test can feed synthetic logs."""
import re

def _desc(r):
    c = r.split("|")
    return c[2].upper() if len(c) > 2 else ""

def _is_cleared(r, review_prefix):
    u = r.upper()
    return bool(re.search(r"\bCLEARED\b", u)) and not re.search(r"NOT CLEARED|UNCLEARED", u) and review_prefix in r

def last_index(rows, needle):
    idx = [i for i, r in enumerate(rows) if needle.upper() in _desc(r)]
    return max(idx) if idx else -1

def two_keys(rows, review_prefix, job="lowfee-scalping"):
    """Returns (ok, reasons). Needs, AFTER both the last '<job> CODE LOCK' row and the last '<job> AMENDMENT' row:
    (a) one CLEARED row whose description column names LEAD-BRAIN and not OVERSEER, and (b) a SEPARATE CLEARED row whose description column names
    OVERSEER 3 and not LEAD-BRAIN; each row carries the review sha256 prefix (>= 8 hex) and names the job. One row can never satisfy both keys."""
    why = []
    if not re.fullmatch(r"[0-9a-f]{8,64}", review_prefix or ""):
        return False, ["--review <sha256 prefix of the clearance review, >= 8 hex> is required"]
    lock = last_index(rows, f"{job} CODE LOCK"); amend = last_index(rows, f"{job} AMENDMENT")
    if lock < 0: why.append(f"no '{job} CODE LOCK' row in PREREG-LOG.md")
    floor = max(lock, amend)
    job_u = job.upper()
    cand = [(i, r) for i, r in enumerate(rows) if i > floor and job_u in _desc(r) and _is_cleared(r, review_prefix)]
    sar = [i for i, r in cand if "LEAD-BRAIN" in _desc(r) and "OVERSEER" not in _desc(r)]
    o3 = [i for i, r in cand if "OVERSEER 3" in _desc(r) and "LEAD-BRAIN" not in _desc(r)]
    if not sar or not o3 or set(sar) & set(o3):
        why.append(f"two distinct keys required after the last CODE LOCK (row {lock}) and last AMENDMENT (row {amend}) for review {review_prefix}: "
                   f"Lead Brain CLEARED row found={bool(sar)}, Overseer 3 CLEARED row found={bool(o3)}; a single row naming both does not count")
    return (not why), why
