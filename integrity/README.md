# Integrity tools (template)

Generic, path-free copies of the integrity tools. They live in integrity/ inside the brain folder and find the
brain root relative to their own location. Nothing here contacts the network.

## tamper_check.py: CLEAN / INFO / FLAG

    python3 integrity/tamper_check.py            # check
    python3 integrity/tamper_check.py --accept "approved by <owner> <date>: <why>"   # re-baseline after review

- First run writes integrity/state.json (the baseline) and prints CLEAN (baseline created).
- Later runs compare and print one status line:
  - CLEAN: nothing changed that matters.
  - INFO: routine, expected changes, such as new files or appends to add-only files. Logged, not held.
  - FLAG: something that needs the owner's review, such as an add-only file edited or shrunk, a watched code
    file changed, a locked (read-only) file changed, or a watched file deleted.
- Every run appends a dated line to integrity/LOG.md.
- Add-only files watched: RULES.md, ROLES.md, HOME.md, EXPORT-README.md, decisions.md, parameters.md,
  coherence/COHERENCE-LOG.md. Code watched: *.py and *.sh under ops/, pacing-kit/, integrity/ and scripts/.
- Never accept a flag unless the owner approved that change.

## tamper_check_witness.sh

Keeps a pinned sha256 of tamper_check.py in integrity/witness/tamper_check.sha256 (read-only) and alerts in
integrity/LOG.md if the checker changes.

    bash integrity/tamper_check_witness.sh
    bash integrity/tamper_check_witness.sh --repin "approved by <owner> <date>: <why>"

## backup.sh

    bash integrity/backup.sh [DEST_DIR]

Writes a timestamped .tar.gz of the brain (leaving out backups, data folders, caches, virtual environments,
secrets and *.env files) plus a .sha256 file. DEST_DIR defaults to ../brain-backups next to the brain folder.

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
