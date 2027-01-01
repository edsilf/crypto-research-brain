# Efficiency rules: less paperwork, batched families, one-screen digests

Generic rules for any research brain built from this framework. Add-only; they change no key, lock or locked study.

1. **Cut report-only paperwork.** At most one report-only note per study. No header-time correction unless a key (a prereg, lock or review) depends on it. No decisions.md entry for a report-only row that changes no rule.
2. **Batch families.** One prereg and one review / two-key pair per frozen grid of variants. The grid (every variant and parameter value) is frozen and hashed before any run; adding a variant later means a new grid and a new prereg.
3. **One-screen digest per result**, made by script (make_digest.py, no bot usage): before and after fees, the 5 cheapest venues, an out-of-sample or walk-forward line, rounded numbers. A bot reads the digest first and opens the full result only when something looks wrong.

Example: `python3 make_digest.py results.json --out DIGEST.md`

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
