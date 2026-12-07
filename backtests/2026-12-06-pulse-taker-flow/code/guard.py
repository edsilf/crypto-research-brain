"""Two-key run guard (PREREG section 'Run gate'): refuses train/holdout/label-join unless backtests/PREREG-LOG.md holds
 (a) a CLEARED row naming OVERSEER 3 and (b) a separate CLEARED row naming LEAD-BRAIN, each quoting the first 12 hex of the PREREG file's sha256, and both quoting the same review prefix (>= 16 hex, O3 tightening).
'NOT CLEARED' rows do not count; one row cannot serve as both keys. Both rows must follow the study's CODE LOCK row. Also verifies the locked code against CODE-HASHES before a run."""
import re, os, hashlib, sys
HEX = re.compile(r"\b[0-9a-f]{8,64}\b")
CLEARED = re.compile(r"(?<!NOT )(?<!NOT-)(?<!UN)\bCLEARED\b")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def check_keys(log_text, prereg_sha, lock_sha=None):
    """returns (ok, reason). Row layout: | date | description | file | sha | notes |
    Both CLEARED rows must come AFTER the CODE LOCK row of this study (O3 review: 'the two clearance rows follow the lock'); when lock_sha (sha256 of CODE-HASHES) is given, the lock row must quote it."""
    pre = prereg_sha[:12]; o3 = []; sa = []; lock_at = None; lines = log_text.splitlines()
    for n, line in enumerate(lines):
        if line.startswith("|") and "CODE LOCK" in line and pre in line and not CLEARED.search(line) and lock_sha and lock_sha in line: lock_at = n
    if lock_at is None: return False, "no CODE LOCK row for this study (quoting the PREREG prefix and the CODE-HASHES sha) on the log"
    for n, line in enumerate(lines):
        if n <= lock_at or not line.startswith("|"): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2: continue
        desc = cells[1]; rowtxt = " ".join(cells)
        if not CLEARED.search(desc) or pre not in rowtxt: continue
        up = desc.upper()
        if "OVERSEER 3" in up and "LEAD-BRAIN" not in up: o3.append(rowtxt)
        elif "LEAD-BRAIN" in up and "OVERSEER 3" not in up: sa.append(rowtxt)
    if not o3: return False, "no OVERSEER 3 CLEARED row quoting the PREREG sha prefix"
    if not sa: return False, "no LEAD-BRAIN CLEARED row quoting the PREREG sha prefix"
    def toks(r): return {t[:16] for t in HEX.findall(r) if len(t) >= 16 and not prereg_sha.startswith(t) and not t.startswith(pre)}
    for a in o3:
        for b in sa:
            if toks(a) & toks(b): return True, "ok"
    return False, "no common review prefix (>= 16 hex) between the OVERSEER 3 and LEAD-BRAIN CLEARED rows"
def verify_code(study_dir):
    hp = os.path.join(study_dir, "CODE-HASHES")
    if not os.path.exists(hp): return False, "CODE-HASHES missing"
    for line in open(hp):
        line = line.strip()
        if not line or line.startswith("#"): continue
        h, f = line.split(None, 1); p = os.path.join(study_dir, f.strip())
        if not os.path.exists(p) or sha(p) != h: return False, f"code file changed or missing: {f}"
    return True, "ok"
def require(study_dir, prereg_name="PREREG.md", log_path=None, need_code=True):
    log_path = log_path or os.path.join(os.path.dirname(study_dir), "PREREG-LOG.md")
    hp = os.path.join(study_dir, "CODE-HASHES"); lock_sha = sha(hp) if os.path.exists(hp) else "missing-code-hashes"
    ok, why = check_keys(open(log_path).read(), sha(os.path.join(study_dir, prereg_name)), lock_sha)
    if not ok: sys.exit("REFUSED (two-key guard): " + why)
    if need_code:
        ok, why = verify_code(study_dir)
        if not ok: sys.exit("REFUSED (code lock): " + why)
