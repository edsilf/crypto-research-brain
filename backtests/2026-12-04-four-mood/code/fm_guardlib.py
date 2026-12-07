"""four-mood two-key clearance logic, Amendment 4 item 10 (2026-12-05). Ported from 2026-12-04-lowfee-scalping/code/guardlib.py
(sha recorded in AMENDMENT-4) and hardened per Overseer 3 review aaa80965. Pure functions on PREREG-LOG.md lines (no file access).
Rules:
 - a clearance row must come AFTER the latest of (last 'four-mood CODE LOCK' row, last four-mood AMENDMENT row);
 - its DESCRIPTION column must name four-mood and contain the word CLEARED; a row containing NOT CLEARED or UNCLEARED anywhere never counts;
 - the review sha256 prefix (>= 8 hex) must appear in the DESCRIPTION or NOTE column of that same row (the path and sha columns do not count);
 - two DISTINCT rows: one whose description names OVERSEER 3 and not LEAD-BRAIN, one whose description names LEAD-BRAIN and not OVERSEER."""
import re

def cols(r):
    c = r.split("|")
    # | logged | test | path | sha256 | note | -> c[1]=logged, c[2]=description, c[3]=path, c[4]=sha, c[5:]=note (may contain '|')
    return dict(logged=c[1].strip() if len(c) > 1 else "", desc=c[2].strip() if len(c) > 2 else "", path=c[3].strip() if len(c) > 3 else "",
                sha=c[4].strip() if len(c) > 4 else "", note="|".join(c[5:]).strip() if len(c) > 5 else "")

def is_amendment(r, job="four-mood"):
    d = cols(r)["desc"].upper(); return job.upper() in d and "AMENDMENT" in d

def is_code_lock(r, job="four-mood"):
    return f"{job} CODE LOCK".upper() in cols(r)["desc"].upper()

def is_cleared(r, review_prefix, job="four-mood"):
    u = r.upper(); c = cols(r); du = c["desc"].upper()
    if re.search(r"NOT\s+CLEARED|UNCLEARED", u): return False
    if job.upper() not in du or not re.search(r"\bCLEARED\b", du): return False
    return review_prefix in c["desc"] or review_prefix in c["note"]

def floor_index(rows, job="four-mood"):
    lock = max([i for i, r in enumerate(rows) if is_code_lock(r, job)], default=-1)
    amend = max([i for i, r in enumerate(rows) if is_amendment(r, job)], default=-1)
    return lock, amend, max(lock, amend)

def two_keys(rows, review_prefix, job="four-mood"):
    """(ok, reasons)"""
    if not re.fullmatch(r"[0-9a-f]{8,64}", review_prefix or ""):
        return False, ["--review <sha256 prefix of the clearance review, >= 8 hex> is required"]
    why = []; lock, amend, fl = floor_index(rows, job)
    if lock < 0: why.append(f"no '{job} CODE LOCK' row in PREREG-LOG.md")
    cand = [(i, r) for i, r in enumerate(rows) if i > fl and is_cleared(r, review_prefix, job)]
    o3 = [i for i, r in cand if "OVERSEER 3" in cols(r)["desc"].upper() and "LEAD-BRAIN" not in cols(r)["desc"].upper()]
    sar = [i for i, r in cand if "LEAD-BRAIN" in cols(r)["desc"].upper() and "OVERSEER" not in cols(r)["desc"].upper()]
    if not o3 or not sar or set(o3) & set(sar):
        why.append(f"two distinct keys required after the last CODE LOCK (row {lock}) and last four-mood AMENDMENT (row {amend}) for review {review_prefix}: "
                   f"Overseer 3 CLEARED row found={bool(o3)}, Lead Brain CLEARED row found={bool(sar)}; a single row naming both does not count")
    return (not why), why

def selftest_sha_in_lock_row(row):
    """the CODE LOCK row's note must name 'selftest-results.json <64 hex>'"""
    m = re.search(r"selftest-results\.json\D{0,20}([0-9a-f]{64})", row)
    return m.group(1) if m else None
