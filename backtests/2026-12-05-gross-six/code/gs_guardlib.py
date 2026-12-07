"""GROSS-SIX two-key clearance logic (PREREG sec 12). Ported from 2026-12-05-winter-2/code/w2_guardlib.py (itself from 2026-12-04-four-mood/code/fm_guardlib.py (four-mood CODE LOCK v3, O3 review
aaa80965 hardening) with job = "gross-six"). Pure functions on PREREG-LOG.md text (no file access).
Rules:
 - the latest 'gross-six CODE LOCK' row must quote the current CODE-HASHES sha (first 8 hex);
 - a clearance row must come AFTER the latest of (last 'gross-six CODE LOCK' row, last gross-six AMENDMENT row); a row whose description names
   'clearance' is never treated as an amendment;
 - its DESCRIPTION column must contain 'gross-six clearance' and the word CLEARED; a row containing NOT CLEARED or UNCLEARED anywhere never counts;
 - the PREREG sha prefix (first 12 hex) and the review sha prefix (>= 8 hex) must both appear in the DESCRIPTION or NOTE column of that row;
 - two DISTINCT rows: one whose description names OVERSEER 3 and not LEAD-BRAIN, one whose description names LEAD-BRAIN and not OVERSEER."""
import re
JOB = "gross-six"

def table_rows(text): return [r for r in text.splitlines() if r.startswith("|")]

def cols(r):
    c = r.split("|")
    return dict(logged=c[1].strip() if len(c) > 1 else "", desc=c[2].strip() if len(c) > 2 else "", path=c[3].strip() if len(c) > 3 else "",
                sha=c[4].strip() if len(c) > 4 else "", note="|".join(c[5:]).strip() if len(c) > 5 else "")

def is_amendment(r):
    d = cols(r)["desc"].upper(); return JOB.upper() in d and "AMENDMENT" in d and "CLEARANCE" not in d

def is_code_lock(r): return f"{JOB} CODE LOCK".upper() in cols(r)["desc"].upper()

def is_cleared(r, prereg12, review_prefix):
    u = r.upper(); c = cols(r); du = c["desc"].upper()
    if re.search(r"NOT\s+CLEARED|UNCLEARED", u): return False
    if f"{JOB} CLEARANCE".upper() not in du or not re.search(r"\bCLEARED\b", du): return False
    txt = c["desc"] + " " + c["note"]
    return prereg12 in txt and review_prefix in txt

def two_keys(text, prereg_sha, codehash_sha, review_prefix):
    """(ok, reasons)"""
    rows = table_rows(text); why = []
    if not re.fullmatch(r"[0-9a-f]{8,64}", review_prefix or ""):
        return False, ["--review <sha256 prefix of the clearance review, >= 8 lowercase hex> is required"]
    if not re.fullmatch(r"[0-9a-f]{64}", prereg_sha or ""): return False, ["PREREG sha missing"]
    p12 = prereg_sha[:12]
    locks = [i for i, r in enumerate(rows) if is_code_lock(r)]
    if not locks: return False, [f"no '{JOB} CODE LOCK' row in PREREG-LOG.md"]
    if codehash_sha[:8] not in rows[locks[-1]]: why.append(f"the latest {JOB} CODE LOCK row does not quote the current CODE-HASHES sha {codehash_sha[:8]}")
    amend = max([i for i, r in enumerate(rows) if is_amendment(r)], default=-1); fl = max(locks[-1], amend)
    cand = [(i, r) for i, r in enumerate(rows) if i > fl and is_cleared(r, p12, review_prefix)]
    o3 = [i for i, r in cand if "OVERSEER 3" in cols(r)["desc"].upper() and "LEAD-BRAIN" not in cols(r)["desc"].upper()]
    sar = [i for i, r in cand if "LEAD-BRAIN" in cols(r)["desc"].upper() and "OVERSEER" not in cols(r)["desc"].upper()]
    if not o3 or not sar or set(o3) & set(sar):
        why.append(f"two distinct keys required after the last CODE LOCK (row {locks[-1]}) and last {JOB} AMENDMENT (row {amend}) quoting PREREG {p12} "
                   f"and review {review_prefix}: Overseer 3 CLEARED row found={bool(o3)}, Lead Brain CLEARED row found={bool(sar)}; a single row naming both does not count")
    return (not why), why
