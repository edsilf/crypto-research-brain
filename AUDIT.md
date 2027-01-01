# Brain-audit checklist

A step-by-step audit the **Lead Brain** seat (in this setup styled CFO; held today by Lead Brain) can run on its own. The **Brain Architect** seat (in this setup styled CEO; held today by Brain Architect) has the final say on structure. Another team may rename those styles; the seats stay the same.

Do not move, rename, overwrite, or truncate existing files while you audit. Back up before any append. Do not touch the crontab or existing `ops/` scripts. Research and paper only. If a fix is needed, append or add a new file, or assign the fix; do not quietly rewrite history.

Run this when the owner asks for a brain audit, after a batch of decisions, or before an export or a mirror into another market.

## 1. Rules versus decisions

- Read `decisions.md` (latest entries first) and the dated rulings in `decisions/`.
- Read `RULES.md` all the way through. Later dated lines update earlier ones.
- List any decision that is not yet a dated, plain rule in `RULES.md`. Append each missing one (backup first). Do not edit older rule text in place.
- Confirm these still appear, or append them if they do not:
  - 99% weekly usage stop; only the Brain Architect and the Lead Brain stay available to talk with the owner; resume from checkpoints after a reset or an upgrade; the Lead Brain sends the 90% notice.
  - Pilot versus next-round status, and that live trades need the owner's own approval.
  - Firecrawl: the Lead Researcher uses it only after the Lead Brain messages the owner and the owner okays it, with a credit budget, free reads first, single-page scrape, and no second route on a failed page. The Brain Architect asks the owner before using Firecrawl to find repos.
  - Repo rules: read the matching file before coding.
  - Private study materials stay private; public explanations and a `references/SOURCES.md` entry come before any test.
  - Style: short, phone-readable, neutral, no disclaimers, no prefer/avoid lists.
  - Seats: see `ROLES.md`.
- Log what you appended in `decisions.md`.

## 2. Organization and orphans

- `HOME.md`, `DATA-INDEX.md`, and the folder map in `EXPORT-README.md` should point to every key file and top-level folder. Append any missing entries.
- Look for orphans: research or result files that nothing links to; ideas on `references/SOURCES.md` or in `raw/research/` that have no catalog row; finished `results.md` files that are missing from `FINDINGS.md` and from `WHAT-WORKS-WHEN.md`.
- Every research file that a method covers should be linked in that method's Research section and in `FINDINGS.md`. The Lead Technician seat owns the link fix and the `catalog_check` rule for it; record the gap, do not duplicate that work.
- Each method page should have a plain-English "CFO's note" at the top (`ops/cfo_notes.json`, built by `ops/methods_build.py`). Note any missing notes for the Lead Brain to write; do not invent them.
- `.bak` and `.copy` files stay in place (add-only). List the clutter and propose a tidy plan for the owner; do not move or delete them without approval.

## 3. Purpose view

This brain exists to answer: which strategies might work, in which cases, and what those cases are.

- Open `WHAT-WORKS-WHEN.md`. A new reader should be able to see, quickly, what has worked, under what conditions (market regime, fees, venue, cadence), and what has not.
- If that view is missing or stale, add or append a page built only from existing `FINDINGS.md`, backtest results, and the catalog. Use exact numbers and links. Stay neutral: no prefer/avoid wording.
- Check that `FINDINGS.md` still matches later finished results, or note the lag.
- Confirm `dashboard/what-works.md` and `METHODS-CATALOG.md` agree with the same numbers, or list the mismatches.

## 4. Export readiness

- `EXPORT-README.md` should be self-contained: what the brain is, the folder map, how to read it, seats, core rules, key results with sources, and how to mirror it (which parts are generic, which are market-specific).
- `ROLES.md` and `AUDIT.md` should be current and linked from `HOME.md` and `EXPORT-README.md`.
- Secrets, `*.env` files, and private study-guide PDFs must stay outside the brain and out of any bundle.
- Run `bash <brain-root>/ops/export_bundle.sh` once by hand if you need a portable copy. It is not scheduled. Confirm the tarball path and size, and that secrets and files over 50 MB were excluded.
- If the owner may mirror this into a stock-market brain, check that the generic process (catalog, prereg, overseers, controls, repo rules, usage stop, this audit) is documented separately from crypto-specific venues, funding, and on-chain work.

## 5. Catalog check

- Run `python3 <brain-root>/ops/catalog_check.py` (use `--dry-run` if you only want a report). It should be silent when clean; otherwise it appends gaps to `ALERTS.md`.
- After catalog or note edits, rebuild with `python3 <brain-root>/ops/methods_build.py` only when that is the standing way to regenerate method pages, the index, and the CSV.
- Look methods up with `python3 <brain-root>/ops/methods_lookup.py <words>`.
- Confirm every finished test has per-trade output (or is listed as a legacy exception) and a Rising / Sideways / Falling split where the rule applies.

## 6. Add-only and safety

- No existing file was moved, renamed, overwritten, or truncated in this audit.
- Appends were backed up first.
- The crontab and existing `ops/` scripts were not edited.
- No live trade, withdrawal, or new paid sign-up was made.
- Usage: if weekly use is at or above 99%, stop this audit except for talking with the owner; save a checkpoint.

## 7. Close-out

- Write a short note in `decisions.md`: what you checked, what you appended, gaps left for the owner or for the Lead Technician, and whether a tidy plan (for example a `backups/` folder) is waiting on approval.
- Sync the Brain Architect after you talk with the owner, and after you finish the audit.
- Structure changes that go beyond an append (new folders, a proposed move of `.bak` files, a mirror into another market) wait for the Brain Architect's final say, and for the owner's approval when the change is not reversible.

## Update 2026-12-06 3:43 PM MST — who may run this audit

The Brain Architect audits everything and has the final say on structure. The Lead Brain audits the whole brain and can run this checklist on its own. The Lead Technician seat (the Lead Technician) may also audit everything in the crypto brain whenever the Lead Brain asks. That replaces the older limit of “only data and graphs, only at 90% usage.” When the Lead Brain assigns this audit to the Lead Technician, the Lead Technician follows the same add-only steps and reports the results to the Lead Brain, who syncs the Brain Architect.

## Update 2026-12-06 15:52 MST — notes, links, and the $1,000 start-date view

- As of this afternoon, all 147 method pages carry a plain-English "CFO's note" from `ops/cfo_notes.json` (owned by the Lead Brain). Keep checking that new pages get a note; `ops/methods_build.py` still builds if a note is missing.
- Research links are fully fixed. `catalog_check` flags any gaps. The Lead Technician still owns that checker; the auditor records a new gap rather than re-doing the linker.
- Every finished result should show what $1,000 started 1, 5 and 10 years ago would be worth today after fees, next to buy-and-hold for the same dates (`RULES.md`, 15:50 MT). The lookup view is the added section in `WHAT-WORKS-WHEN.md`. If a window is missing, the cell should say "not yet computed" (the 1-year-ago window was not yet computed as of this note).
- (Dec 6, 2026, the Owner via Lead Brain) what-if also includes a 2.5-year window from Jun 6, 2024 for every result from now on.
- Chart-strategy code-ready rules: `references/2026-12-06-ta-strategies-code-ready-rules.md`.

## Fee and venue check (the Owner, 2026-12-06 16:16 MST)
- Every audit report and Lead Brain synopsis states results before fees and after fees, and ranks the cheapest five venues (fee and net result) for each strategy covered. Flag any result page that is missing either one.

- Seat name (the Owner, 2026-12-06 16:20 MST): the top seat inside the brain is called **Lead Brain**. Earlier text that says "Brain Lead" means the same seat. In this prototype it is held by Lead Brain, styled CFO. In a copy, whoever holds it is the Lead Brain.

## Correction 2026-12-06 18:42 MST (SA-08) — current counts

Add-only note. Nothing above was edited. Backup: `AUDIT.md.bak-20261206-sa0915`.

As of `HOME.md` and `methods.md` (dated line 2026-12-06 18:23 MST, America/Denver; generated from `ops/methods_entries.json` by `ops/methods_build.py`) and `ops/current-counts.md` (generated 2026-12-06 18:26 MST): **152 methods**, **71 tested**, **17 queued**, **13 forward paper**, **51 descriptive only**, 0 running. `ops/current-counts.md` also reports 152 of 152 method pages now carry a CFO's note.

The 15:52 MST line above that says "all 147 method pages carry a plain-English CFO's note" is out of date. The 1-year-ago window is no longer "not yet computed" for the methods in `backtests/2026-12-06-what-if-1-5-10/`; see the 2026-12-06 18:42 MST correction on `WHAT-WORKS-WHEN.md` (SA-09 / SA-15). The earlier line that says research links are fully fixed is a separate open item (SA-07) and is not closed here.

Owner of this note: Brain Architect, closing the AUDIT.md / EXPORT-README.md part of SA-08. `HOME.md` and `methods.md` already carry the dated current-counts line (Lead Technician).

---
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
