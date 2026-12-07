# Backup index (read-only guide, add-only)

Written 2026-12-06 18:25 MST by the Lead Technician (audit SA-18). Backups are listed where they are; none was moved or deleted (standing rule: never move or delete existing .bak or .copy files). Rebuild this list with: `find <brain-root> -name '*.bak*' -o -name '*.copy'`.

Counts on this date: 433 backup or copy files in the brain (outside virtual environments and __pycache__); 86 at the top level.

## Backup copies by folder
- backups: 167
- ops: 94
- (top level): 86
- backtests: 48
- dashboard: 15
- references: 6
- raw: 5
- scripts: 3
- methods: 2
- safety: 2
- quarantine: 2
- strategies: 1
- decisions: 1
- reviews: 1

## Top-level backups, by original file (name: how many, last suffix in sort order)
- ALERTS.md: 7 (.bak-20261206e)
- AUDIT.md: 3 (.bak-20261206-1617)
- DATA-INDEX.md: 3 (.bak-20261206-1552)
- EXPORT-README.md: 5 (.bak-20261206-1552)
- FINDINGS.md: 19 (.bak-20261206-audit)
- HOME.md: 5 (.bak-20261206-audit)
- METHODS-CATALOG.md: 8 (.bak-20261206e)
- ROLES.md: 1 (.bak-20261206-1543)
- RULES.md: 10 (.bak-20261206-tvar)
- WHAT-WORKS-WHEN.md: 4 (.bak-20261206-cb1b)
- decisions.md: 10 (.bak-20261206-1601)
- methods-catalog.csv: 9 (.bak-20261206e)
- methods.md: 2 (.bak-20261206-cb23w)

## Notes
- Today's pre-edit copies made by the Lead Technician for audit fixes are listed in `ops/box-watchdog/INCIDENT-2026-12-04.md` (entries of 2026-12-06), suffix `.bak-20261206` plus a letter where one existed. Pre-build tarball of the method pages: `ops/_bak-20261206/`.
- Where each copy of PREREG-LOG.md lives: this brain's `backtests/` (the `.bak-*` files next to `PREREG-LOG.md`) and three study `backups-*` folders; `backtests/PREREG-LOG.md` is the only live one.
- Last export bundle: `<exports>/crypto-brain-20261206.tar.gz` (about 6.9 GB, 16:01 MST). It predates the afternoon catalog, what-if and audit-fix changes. No new export was made (not requested).
