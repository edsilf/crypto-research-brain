"""Read-only: runs the locked guard lib (copy's run_sf.guard_text, same function as locked code) against the LIVE PREREG-LOG for the LOCKED folder's FC and SA.
Prints whether two valid keys still read. Writes nothing to the log or the locked folder. Usage: python3 -B report/guardcheck.py"""
import sys, hashlib, re
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(HERE / "code")); sys.dont_write_bytecode = True
import run_sf as R
LOCK = Path("<brain-root>/backtests/2026-12-05-shorts-futures-set"); LOG = LOCK.parent / "PREREG-LOG.md"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
text = LOG.read_text(); ch = sha(LOCK / "prereg" / "CODE-HASHES.sha256")
am = {k: sha(LOCK / "prereg" / f) for k, f in R.AMEND_FC.items()}
ok = True
for st, pf, a in (("FC", "PREREG-FUNDING-CARRY.md", am), ("SA", "PREREG-SHORT-ALLOWED.md", None)):
    r = R.guard_text(text, st, sha(LOCK / "prereg" / pf), ch, "eed0a9f8482a1d42", a); print(st, r); ok &= r[0]
print("log sha256", hashlib.sha256(text.encode()).hexdigest()[:16], "rows", sum(1 for l in text.splitlines() if l.startswith("|")), "locked CODE-HASHES", ch[:8])
print("TWO VALID KEYS: SA and FC" if ok else "KEY PROBLEM"); sys.exit(0 if ok else 1)
