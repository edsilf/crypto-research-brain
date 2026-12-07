"""Two-key guard for HEDGE v2 (PREREG-HEDGE-V2-R1.md sec 6 item 7). Pure functions on PREREG-LOG text; no data access.
Keys count only AFTER the last 'HEDGE-V2 CODE LOCK' row that quotes the current CODE-HASHES sha: one Overseer 3 row and one Lead Brain row, two DISTINCT rows,
each 'HEDGE-V2 CLEARANCE ... CLEARED' (not 'NOT CLEARED') quoting the R1 and R2 prereg sha prefixes (8 hex), the base prefix 95379f7b and the review prefix."""
import re
EV = "HEDGE-V2"
BASE_PREFIX = "95379f7b"
def guard_text(text, r1_sha, r2_sha, codehash_sha, review):
    if not re.fullmatch(r"[0-9a-f]{8,64}", review or ""): return False, "--review <sha256 prefix, >= 8 lowercase hex> is required"
    rows = [r for r in text.splitlines() if r.startswith("|")]
    def col(r, k): c = r.split("|"); return c[k].strip().upper() if len(c) > k else ""
    for tag, sha in (("R1", r1_sha), ("R2", r2_sha)):
        if not any(f"{EV} PREREG {tag}" in col(r, 2) and sha in r for r in rows): return False, f"no '{EV} PREREG {tag}' row quoting the full sha"
    lock_i = [i for i, r in enumerate(rows) if f"{EV} CODE LOCK" in col(r, 2) and codehash_sha in r]
    if not lock_i: return False, f"no '{EV} CODE LOCK' row quoting the full CODE-HASHES sha"
    def cleared(r):
        u = r.upper(); ev = col(r, 2)
        return (ev.startswith(f"{EV} CLEARANCE") and "CLEARED" in ev and "NOT CLEARED" not in u and "UNCLEARED" not in u
                and r1_sha[:8] in r and r2_sha[:8] in r and BASE_PREFIX in r and review in r)
    after = rows[lock_i[-1] + 1:]
    sar = [i for i, r in enumerate(after) if cleared(r) and "LEAD-BRAIN" in col(r, 2) and "OVERSEER" not in col(r, 2)]
    o3 = [i for i, r in enumerate(after) if cleared(r) and "OVERSEER 3" in col(r, 2) and "LEAD-BRAIN" not in col(r, 2)]
    if not sar or not o3 or set(sar) == set(o3):
        return False, f"two distinct CLEARED keys required after the CODE LOCK row: Lead Brain row found={bool(sar)}, Overseer 3 row found={bool(o3)}"
    return True, "both keys present (two distinct rows)"
