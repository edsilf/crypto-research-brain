# PREREG-LOG hash status index (read-only guide; the log itself is not edited)

Written 2026-12-06 18:24 MST by the Lead Technician (audit SA-13, SA-16, SA-20). Add-only: this file lists rows of `backtests/PREREG-LOG.md` that look odd to an automatic check and says which later row or note explains each. Row numbers are file line numbers of the dated rows at the time of writing (log of 393 rows when written, plus the three report-only rows the Lead Technician appended on 2026-12-06: two re-hash rows and one column-guide row). It is an index, not a tamper test: none of these rows was changed.

## Column meaning (the log's header says: logged, test, path, sha256, note)
1. logged = box clock time the row was written (America/Denver, MST).
2. test = the study or event the row is about.
3. path = the file that was hashed (relative to `backtests/` unless it starts with another folder).
4. sha256 = the full file hash. Exception: key and clearance rows (see section 4) put the hash of the Overseer 3 review file here, with the 16-hex review prefix repeated in the note.
5. note = free text (counts, reasons, corrections).

## 1. Rows with fewer or more than five columns
- Four columns (no note column): rows 181, 182, 184, 195, 197, 198. All are round 2 rows of Dec 4 (reporting addendum, state check, run chain, completion, addendum, ledger); the missing column is the note.
- Seven columns: row 291 (shorts-futures CODE LOCK v2, 2026-12-05 13:49 MST) holds a pasted fragment with extra "|" characters; the correcting row is 299 (2026-12-05 14:06 MST).

## 2. Rows stamped earlier than the rows before them
Rows that carry an earlier time stamp than a row above them: 252, 278, 279, 283, 284, 286, 287, 288, 289, 290, 291, 292 (all 2026-12-05; found by comparing each stamp with the latest stamp above it). The audit lists the rows that were written late and logged ahead of their neighbours as 248, 274, 279 and 282. Reading rule: the stamp in column 1 governs; rows written in a batch were not always logged in clock order. Row 280, note (c), and three decisions.md headings of Dec 5 (lines 122 to 128: "[logged 13:14]", "[logged 13:33]", "[logged 13:37]") use bracket notes for entries written later than their heading time; the time on the row or heading governs and the bracket note gives the real write time.

## 3. First-lock rows replaced by a later re-lock row (same path, different hash later)
| Row | Path | Later row(s) with the same path and a different hash |
|---|---|---|
| 207 | 2026-12-04-four-mood/prereg/CODE-HASHES.sha256 | 222, 248 |
| 213 | 2026-12-04-pulse-set/prereg/CODE-HASHES.sha256 | 247 |
| 222 | 2026-12-04-four-mood/prereg/CODE-HASHES.sha256 | 248 |
| 233 | 2026-12-05-shorts-futures-set/prereg/CODE-HASHES.sha256 | 291, 299 |
| 299 | 2026-12-05-shorts-futures-set/prereg/CODE-HASHES.sha256 (see log row of 13:49 MST) | none found by path; see note column of the row |
| 317 | backtests/_harness/CODE-HASHES.sha256 | none found by path; see note column of the row |
| 327 | backtests/2026-12-06-pulse-taker-flow/CODE-HASHES | 330 (re-lock); 349, 354, 356 are key rows that quote the same CODE-HASHES path |

The audit pairs these with re-lock rows 221, 247, 248, 291, 321 and 330 (for example row 317 harness hashes with cb5 NOTE row 321 "harness file set v2 replaces v1"; row 327 pulse-taker-flow CODE-HASHES with row 330). Where the path match above and the audit pairing differ, the note column of the later row governs.

## 4. Key and clearance rows whose sha256 column is the Overseer 3 review sha
Rows 204, 239, 240, 250, 251, 253, 273, 277, 284, 290, 297, 298. In each, column 3 names the PREREG file, column 4 holds the review file hash, and the note repeats the PREREG, CODE-HASHES and review prefixes. The PREREG and CODE-HASHES hashes themselves are in the lock rows above them.

## 5. Re-hash rows added by the Lead Technician (SA-11)
- references/fees.md: row 22 hash 0036a648... replaced by later versions d7452221... (Dec 5 00:23 MST) and 611f980a... (Dec 6 17:31 MST); see the new row at the end of the log.
- 2026-12-05-weekly-dow/report/report_cond.py: row 280 hash 554622eb... and the later hash 4a2bcead... (Dec 5 13:40:44 MST); see the new row at the end of the log.

## 6. SA-16: pulse-taker-flow run started one minute before its second-key row
`backtests/2026-12-06-pulse-taker-flow/logs/run-20261206.log` shows START train 16:33:53. Both keys existed before it: Lead Brain's first key rows 349 and 350 (16:26 MST), Overseer 3 key rows 354 and 355 (16:32 MST). Rows 356 and 357 (16:34 MST) are Lead Brain's refiled post-lock keys that quote Overseer 3's review. Row counted for the two-key rule: 354 and 355 together with 349 and 350.

## 7. SA-20: dating nuances
- The audit notes a concurrent `ops/restore/restore.log` check at about 17:55 MST (another worker's run; ops/restore was not opened or edited by the Lead Technician).
- Bracket "[logged HH:MM]" notes: see section 2.

## 8. SA-17: three older auxiliary manifests (not edited; no note was added inside those folders)
`backtests/round2-2026-12/data-snapshot-10y/aux/MANIFEST.sha256`, `backtests/2026-12-04-phi-designs/data-snapshot/aux/MANIFEST.sha256` and `backtests/2026-12-04-four-mood/data-snapshot/aux/MANIFEST.sha256` each have 62 lines. They are superseded by the primary manifests beside them (`MANIFEST-10y.tsv` for round 2 and phi-designs, `MANIFEST.tsv` for four-mood), which verify. Checked from inside each aux folder on this date, only 4, 4 and 3 of the 62 entries resolve and verify; the audit counted 134 non-matching entries in total, so the counting method differs, the finding is the same.
