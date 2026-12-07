"""Two-key guarded driver (addendum 2026-12-04, written after the round-2 run). Same as run_round2_v4.py, plus: refuses unless PREREG-LOG has BOTH
(a) a CLEARED row whose description column names LEAD-BRAIN and (b) a separate CLEARED row whose description column names OVERSEER 3, each for the review given by --review <sha256 prefix, >= 8 hex>. Neither key alone suffices; the same row cannot satisfy both."""
import re, sys
import round2_v4  # noqa: F401  (must be first)
import run_round2 as R
R.NEED["amend4"] = "b61b8e29536e47d9a8055c244edf290a11ddde5811368a58e49ad8642b8f1212"

def two_keys(review_prefix):
    if not re.fullmatch(r"[0-9a-f]{8,64}", review_prefix or ""): sys.exit("REFUSED: --review <sha256 prefix of the clearance review, >= 8 hex> is required.")
    rows = R.LOG.read_text().splitlines()
    def col(r, k): c = r.split("|"); return c[k].upper() if len(c) > k else ""
    def cleared(r): u = r.upper(); return "CLEARED" in u and "NOT CLEARED" not in u and review_prefix in r
    sar = [r for r in rows if cleared(r) and "LEAD-BRAIN" in col(r, 2) and "OVERSEER" not in col(r, 2)]
    o3 = [r for r in rows if cleared(r) and "OVERSEER 3" in col(r, 2) and "LEAD-BRAIN" not in col(r, 2)]
    if not sar or not o3: sys.exit(f"REFUSED: two keys required for review {review_prefix}: Lead Brain CLEARED row found={bool(sar)}, Overseer 3 CLEARED row found={bool(o3)}. Nothing was read.")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("train", "holdout") or "--review" not in a: sys.exit("usage: run_round2_v5.py train|holdout --review <sha-prefix>")
    two_keys(a[a.index("--review") + 1] if a.index("--review") + 1 < len(a) else "")
    sys.argv = [sys.argv[0], a[0]]
    R.main(a[0])
