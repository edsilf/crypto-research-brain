"""HX two-key clearance logic, generic over a job name. Pure functions on PREREG-LOG.md text (no file access). Same rules as the gross-six / winter-2 guards
(four-mood CODE LOCK v3 hardening), with the 16-hex review prefix Overseer 3 asked for on 2026-12-05 (winter-2 results review, disclosure 1):
 - the latest '<job> CODE LOCK' row must quote the current CODE-HASHES sha (first 8 hex);
 - a key row must come AFTER the latest of (last '<job> CODE LOCK' row, last '<job>' row that is an amendment row); a row naming 'clearance' is never an amendment;
 - the key row's DESCRIPTION must contain '<job> clearance' and the word CLEARED; a row with NOT CLEARED / UNCLEARED anywhere never counts;
 - PREREG sha prefix (first 12 hex) and the review sha prefix (>= 16 hex) must both appear in the DESCRIPTION or NOTE column;
 - two DISTINCT rows: one naming OVERSEER 3 and not LEAD-BRAIN, one naming LEAD-BRAIN and not OVERSEER."""
import re

def table_rows(text): return [r for r in text.splitlines() if r.startswith("|")]

def cols(r):
    c = r.split("|")
    return dict(logged=c[1].strip() if len(c) > 1 else "", desc=c[2].strip() if len(c) > 2 else "", path=c[3].strip() if len(c) > 3 else "",
                sha=c[4].strip() if len(c) > 4 else "", note="|".join(c[5:]).strip() if len(c) > 5 else "")

def is_amend_row(r, job):
    d = cols(r)["desc"].upper(); return job.upper() in d and "AMENDMENT" in d and "CLEARANCE" not in d

def is_code_lock(r, job): return f"{job} CODE LOCK".upper() in cols(r)["desc"].upper()

def is_cleared(r, job, prereg12, review_prefix):
    u = r.upper(); c = cols(r); du = c["desc"].upper()
    if re.search(r"NOT\s+CLEARED|UNCLEARED", u): return False
    if f"{job} CLEARANCE".upper() not in du or not re.search(r"\bCLEARED\b", du): return False
    txt = c["desc"] + " " + c["note"]
    return prereg12 in txt and review_prefix in txt

def two_keys(text, job, prereg_sha, codehash_sha, review_prefix):
    """(ok, reasons)"""
    rows = table_rows(text); why = []
    if not re.fullmatch(r"[0-9a-f]{16,64}", review_prefix or ""):
        return False, ["--review <sha256 prefix of the clearance review, >= 16 lowercase hex> is required"]
    if not re.fullmatch(r"[0-9a-f]{64}", prereg_sha or ""): return False, ["PREREG sha missing"]
    p12 = prereg_sha[:12]
    locks = [i for i, r in enumerate(rows) if is_code_lock(r, job)]
    if not locks: return False, [f"no '{job} CODE LOCK' row in PREREG-LOG.md"]
    if codehash_sha[:8] not in rows[locks[-1]]: why.append(f"the latest {job} CODE LOCK row does not quote the current CODE-HASHES sha {codehash_sha[:8]}")
    amend = max([i for i, r in enumerate(rows) if is_amend_row(r, job)], default=-1); fl = max(locks[-1], amend)
    cand = [(i, r) for i, r in enumerate(rows) if i > fl and is_cleared(r, job, p12, review_prefix)]
    o3 = [i for i, r in cand if "OVERSEER 3" in cols(r)["desc"].upper() and "LEAD-BRAIN" not in cols(r)["desc"].upper()]
    sar = [i for i, r in cand if "LEAD-BRAIN" in cols(r)["desc"].upper() and "OVERSEER" not in cols(r)["desc"].upper()]
    if not o3 or not sar or set(o3) & set(sar):
        why.append(f"two distinct keys required after the last CODE LOCK (row {locks[-1]}) quoting PREREG {p12} and review {review_prefix}: "
                   f"Overseer 3 CLEARED row found={bool(o3)}, Lead Brain CLEARED row found={bool(sar)}; a single row naming both does not count")
    return (not why), why
