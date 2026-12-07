# REPEAT-MISTAKES (Lead Technician, standing job; first pass 2026-12-06 15:04 MST)

Method: references/sources/pstack-recurring-mistake-prompt-2026-12-06/ (cite occurrences, reproduce with exact command, smallest fix, check that fails on the original and passes on the fix and nearby allowed cases, wire into normal validation, PASS/FAIL/NOT_RUN evidence). Add-only. No git here, so the "tested revision" is the sha256 prefix of each file (below). Nothing under backtests/ was edited; no process was stopped or restarted; no one was messaged.

Tested revision: catalog_check.py c5874cb8 (backup catalog_check.py.bak-20261206 b4205f40), repeat_checks.py 96196af0, pretrain_clean.py 78294689, per_trade_legacy.txt e9ad0ce9.
Validation entry point: `python3 <brain-root>/ops/catalog_check.py` (check 4 runs the new checks on live data on every run; `--selftest` runs the fixtures; `--dry-run` writes nothing). The check ids in failure messages (R-LAG, R-TRADE, R-PYC) name the violated rule and the location.
Fixture command (all three candidates): `python3 <brain-root>/ops/catalog_check.py --selftest` -> 15 PASS, 0 FAIL (also `python3 ops/repeat_checks.py --selftest`, exit 0).

Summary: (1) confirmed, fixed and wired. (2) confirmed, wired as a guard for new runs. (3) NOT confirmed twice, nothing done. (4) confirmed, check and cleanup step added.
Update 2026-12-06 15:39 MST: (5) new research not reaching method catalog pages — confirmed, fixed and wired (R-RESEARCH).

---------------------------------------------------------------------

## 1. Catalog status lags the real run state  — CONFIRMED (3 occurrences) — PASS

Invariant: a catalog row's status/outcome must not say queued/running/"not run" once its study has results.

Occurrences
1. M-0026 Winter cycle rules: row said "running", results.md existed. Caught by the old checker: ALERTS.md line 244 (2026-12-05 13:05:50 MST). Row was still "running" in ops/methods_entries.json.bak-20261205-1255 and was only changed to "tested" afterwards (diff of that backup against ops/methods_entries.json).
2. M-0009, M-0010, M-0027, M-0028, M-0029 (Winter-2 rows): status "queued", outcome "Not run yet. PREREG locked", while backtests/2026-12-05-winter-2/results.md exists (written 2026-12-05 14:22 MST; PREREG-LOG.md line 300 "winter-2 RUN COMPLETE"). The old checker exempted any outcome containing "not run", so it stayed silent for about 25 hours.
3. M-0078 Shorts allowed (SA): status "queued", outcome "No results file yet", while backtests/2026-12-05-shorts-futures-set/results/SA/results.md exists (2026-12-05 14:30 MST; ops/RESUME-CHECKPOINT.md "SA train+holdout DONE"). The old checker only looked for study/results.md at the top level.

Reproduce (original checker, live data): `python3 <brain-root>/ops/catalog_check.py.bak-20261206 --dry-run`
Expected: flags M-0009/10/27/28/29 and M-0078. Observed (2026-12-06 15:03 MST): only the two unrelated "no catalog entry covers dir ...2026-12-06-..." lines; no lag flagged. => the mistake is invisible to the original checker (observed mismatch).

Fix (smallest): ops/repeat_checks.py `status_lag()`, called as check 4 in ops/catalog_check.py. (a) "Not run"/"not yet run"/"no results file yet" in the outcome no longer exempts a row when study/results.md exists; only "NOT MEASURED" still does (it is legitimate for a variant skipped inside a finished run, e.g. M-0046). (b) results at study/results/<ALIAS>/results.md count for a row only when one of the row's aliases is that folder (SA matches M-0078 SA-* aliases; FC/HEDGE rows stay clean while their folders have no results).
Not changed: the catalog rows themselves. Their outcome text needs the Backtester's final numbers (checkpoint step "update FINDINGS + catalog"), so I report them to the owner instead of guessing.

Check cases (fixtures in repeat_checks.selftest, all PASS):
- original: queued + "Not run yet" + results.md -> FAIL as expected (message names R-LAG, row id, path)
- original: nested results/SA/results.md for alias SA -> FAIL as expected
- fixed row (tested) -> PASS
- allowed: "NOT MEASURED" outcome beside results.md -> PASS
- allowed: FC still pending beside finished SA -> PASS
Live data: `python3 ops/catalog_check.py --dry-run` now flags exactly M-0009, M-0010, M-0027, M-0028, M-0029 and M-0078 (the real bad rows). Those were also appended to ALERTS.md once (backup ALERTS.md.bak-20261206), tag [Catalog checker].
Wired: ops/catalog_check.py check 4 (runs every time the catalog check runs). Status: PASS (check fails on the original, passes on fix and allowed cases). Open for the owner: 6 rows above need status/outcome updated (then `python3 ops/methods_build.py`).

---------------------------------------------------------------------

## 2. Runs missing per-trade output — CONFIRMED (21 occurrences) — PASS (guard for new runs)

Invariant: every backtest study with results must save per-trade output (RULES.md line 170: "Tests must save per-trade output so this is possible"; the Owner's standing rule 2026-12-05 12:54 MST).

Occurrences (all from findings/market-regimes/REPORT.md section "No per-trade data (summary stats only), listed and skipped", lines 295-302, plus a live scan)
Round 2 (round2-2026-12); low-fee scalping (126 variants); four-mood RF-HOLD / four-mood folder; ETH/BTC rotation; quiet-vol breakout; funding-rate windows; FOMC/CPI/NFP; time-of-day; and the other Dec 3 folders (pulse-*, rug-deployer, launch-bundle, round-number, fib-kraken, phi-coherence, clean-creator, pump-pattern, throwaway-funding), pulse-set, lookback-2026 subfolders. Exact list: ops/per_trade_legacy.txt (21 folders). Amendments written to fix it per set: PREREG-LOG.md line 260 (winter-2 AMENDMENT 1), line 261 (four-mood REPORT-ONLY), line 289 (shorts-futures FC-3).
Since the rule (Dec 5 12:54 MST) every new run complied: winter-2 (per-trade-*.csv), gross-six (per-trade-KRK_TAKER-labeled.csv), weekly-dow (per-buy-block_*.csv), shorts-futures SA (per-trade-*, trades-*).

Reproduce (original, no legacy list): `python3 -c "import repeat_checks as R; ..."` equivalent: a copy of the live tree with an empty ops/ folder, then `R.per_trade(root)` -> 21 R-TRADE messages (run 2026-12-06 15:03 MST, e.g. "backtests/2026-12-03-b07-ethbtc-rotation has results but no per-trade/trades/per-buy file").
Fix (smallest, add-only): ops/repeat_checks.py `per_trade()` + ops/per_trade_legacy.txt. Studies before the rule are listed (grandfathered with evidence); any other study with results.md/results.json/results-train.json/results-holdout.json and no per-trade/trades/per-buy/trade-log file fails. I did not re-run or edit any old study (add-only, and they are locked).
Check cases (fixtures, PASS): results and no per-trade file -> FAIL as expected; per-trade file added -> PASS; allowed DCA per-buy file -> PASS; allowed legacy-listed study -> PASS; allowed study with no results yet -> PASS.
Live data: 0 failures (21 legacy, 6 compliant). New folders 2026-12-06-pulse-taker-flow and 2026-12-06-throwaway-funding-veto have no results yet, so they will be checked when results appear.
Wired: ops/catalog_check.py check 4. Status: PASS. NOT_RUN: nothing re-run on the original old studies (not needed).
Note for owners: the check only tests that a file exists, not that it is complete. FC (shorts-futures) has no results yet, so its per-trade output is unchecked until it finishes.

---------------------------------------------------------------------

## 3. Pasted text or extra pipes in backtests/PREREG-LOG.md rows — NOT CONFIRMED TWICE — nothing done

Search done: every table row of PREREG-LOG.md (296 rows) counted for pipe characters and embedded row starts ("| 2026-.. MST |" inside a cell), plus a repeated-text scan across rows.
Found once: line 291 (2026-12-05 13:49 MST shorts-futures CODE LOCK v2) holds a pasted fragment of the 13:36 gross-six CODE LOCK row (8 pipes instead of 6). Cited by Overseer 3 review raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-review.md line 121 and already handled by the append-only correction row at PREREG-LOG.md line 299 (14:06 MST). That is one occurrence, already corrected, so per the rule I added no validator and did not touch the log.
FYI for the log owner (a different problem, not counted as a repeat of this one): lines 181, 182, 184, 195, 197, 198 (Dec 4) have fewer cells than the header (no notes cell). catalog_check reads only columns 1-3, so nothing breaks. Reported only. If an extra-pipe or pasted row appears a second time, the validator is a 10-line addition to repeat_checks.py (count cells, flag an embedded timestamp cell).
Status: NOT_RUN (prerequisite for a fix not met: fewer than two occurrences).

---------------------------------------------------------------------

## 4. Leftover __pycache__ before train — CONFIRMED (3 occurrences + 2 live leftovers) — PASS

Invariant: no __pycache__ under a study's code/ before train (a stale .pyc can be imported; Overseer 3 condition S9/F11).

Occurrences
1. pulse-set: PREREG-LOG.md line 247 ("code/__pycache__ deleted before hashing", 2026-12-05 11:37 MST) and Overseer 3 raw/reviews/overseer-3/2026-12-05-pulse-set-v2-clearance.md line 15 ("code/__pycache__ is gone").
2. shorts-futures-set: Overseer 3 review raw/reviews/overseer-3/2026-12-05-shorts-futures-v2-review.md line 32 (__pycache__ PRESENT: code/__pycache__/sf_params.cpython-313.pyc 13:46:41 and code/r2/__pycache__/stats.cpython-313.pyc 00:18) and line 96 (condition S9: delete before train); PREREG-LOG.md line 297 ("__pycache__ removed before train"); logs/run_sf_v2.sh line 10 now does `rm -rf code/__pycache__ code/r2/__pycache__` before each step.
3. weekly-dow: backtests/2026-12-05-weekly-dow/REVIEW-PACKET-for-O3.md line 63 (round2-2026-12/code/__pycache__ from 11:06 MST present, not made by that work).
Still on disk (finished studies, not touched): backtests/round2-2026-12/code/__pycache__ (11:06 Dec 5) and backtests/2026-12-04-phi-designs/code/__pycache__ (11:08 Dec 5).
Why it recurs: any import or dsr scan of the locked code (e.g. dsr_log_scan, a selftest without PYTHONDONTWRITEBYTECODE) writes .pyc after the lock; each study then relies on a hand-written rm in its own run script.

Reproduce (original): create backtests/<study>/code/__pycache__/x.pyc in a study with no results, then `python3 <brain-root>/ops/catalog_check.py --dry-run`. Original checker -> clean (no such check existed). New checker -> "R-PYC __pycache__ before train: backtests/<study>/code/__pycache__ (run: python3 ops/pretrain_clean.py <study>)". (Done on a fixture tree, not on a live study.)
Fix (smallest): (a) ops/pretrain_clean.py <study> [--dry-run]: removes __pycache__ only under backtests/<study>/code/, refuses a study that already has results-holdout.json or results.md. First step before any train run. (b) check R-PYC in repeat_checks.pycache().
Check cases (fixtures, PASS): __pycache__ in code/ before train -> FAIL as expected; nested code/r2/__pycache__ -> FAIL as expected; after removal -> PASS; allowed in a finished study -> PASS; allowed outside code/ -> PASS. pretrain_clean fixtures: dry-run lists, real run removes, finished study REFUSED (also REFUSED on live round2-2026-12).
Live data: 0 R-PYC failures (no pre-train study has code/__pycache__). The two finished-study leftovers are allowed; `rm -rf` of them is optional and I left them.
Wired: ops/catalog_check.py check 4 (detects); ops/pretrain_clean.py is the cleanup step for the Backtester's pre-train routine. Status: PASS. Next action for owner: call `python3 ops/pretrain_clean.py <study>` as the first line of each new study's run script (the locked run scripts were not edited).

---------------------------------------------------------------------

## 5. New research not reaching each method's catalog page — CONFIRMED (at least two files, many methods) — PASS

Invariant: a `references/*.md` file that names an M-#### (as a method it actually discusses) must appear on that method's catalog page in the Research trail. Future files (block 3, a TA fold-in, later errata) are covered by the same check.

Occurrences (measured 2026-12-06 15:34 MST, America/Denver, before the fix; raw counts of every M-#### string, including skip lists)
- `references/2026-12-06-method-variants-block1.md` names 20 IDs, of which 17 are genuinely discussed (M-0001–0008, M-0011–0018, M-0123). Only 2 of the 20 named IDs had a page link (M-0019, which is only in the "next block" line, and M-0123). Four method pages contained the path in total (M-0019, M-0095, M-0106, M-0123); M-0095 and M-0106 are alias/name hits, not IDs the file names.
- `references/2026-12-06-method-variants-block1-errata.md` names no IDs (it is corrections to block 1) and was linked from 0 pages.
- `references/2026-12-06-method-variants-block2.md` names 24 IDs, of which 16 are genuinely discussed; 18 of 24 named IDs already had a page link. The six unlinked named IDs are all exclusions (see below).
- `references/2026-12-06-technical-analysis-strategies.md` names 32 IDs, all genuinely discussed; 20 pages already linked it, 12 did not (M-0001, M-0010, M-0011, M-0023, M-0024, M-0027, M-0030, M-0035, M-0036, M-0037, M-0092, M-0123).
- None of the four files was mentioned in FINDINGS.md (0/4).
- Cause: `ops/methods_config.py` `scope` for many methods only searches `references/SOURCES.md`, not later research notes, and `compile_terms` does not always include the raw M-#### id.

Reproduce (original, live tree, before entries were edited and before `methods_build`): `python3 -c "import sys; sys.path.insert(0,'ops'); import repeat_checks as R; g=R.research_link('.'); print('\\n'.join(g)); print(len(g))"`
Expected: gaps for every discussed method whose page does not contain `references/<file>`. Observed (saved in `ops/_bak-20261206/research-link-ORIGINAL-check.txt`): 46 R-RESEARCH gaps (block 1: 16, block 1 errata: 17, technical-analysis: 12, SOURCES.md: 1 for M-0011 — a bare `SOURCES.md` hit on that page was `DATA-SOURCES.md`, not a real link). `python3 ops/catalog_check.py.bak-20261206 --dry-run` (the checker from before this check existed) reported no R-RESEARCH lines.

Exclusions (IDs that appear in a file but are not a subject of that research; recorded, not linked)
- block 1 / block 1 errata: M-0009, M-0010 ("queued (not tested) and were skipped"); M-0019 ("Next block starts at" / "onward not started"). Auto-detected from those phrases.
- block 2: M-0027, M-0028, M-0029, M-0032, M-0033, M-0034 ("were skipped by rule"); M-0040 ("Next block starts at"). Auto-detected. M-0010 is only a brief cross-reference in a phi time-projection row ("the team's older DCA test"); excluded by hand in `ops/research_link_exclusions.txt`.
- SOURCES.md "Covers M-0001 to M-0008 …" (and the block 2 equivalent) is treated as an index pointer, not a discussion in SOURCES itself. The remaining named-but-unlinked IDs there (M-0008, M-0018, M-0030, M-0120) are only in those pointer lines. M-0011 is discussed in SOURCES.md (related-catalog note under M-0128) and was linked.
- Heading IDs such as `### M-0039` always count as discussed, even if the same ID also appears in a "next block" sentence.

Fix (smallest, add-only)
- New catalog column `research_path` on 55 method rows in `ops/methods_entries.json` (same semicolon-separated path format as `prereg_path` / `results_path` / `charts_path`). Each path is a file that actually discusses that method, including the errata file for the same 17 methods as block 1, and `references/SOURCES.md` where SOURCES discusses the method.
- `ops/methods_build.py` now reads `research_path` in the Research trail (and writes the column to `methods-catalog.csv`). Then `python3 ops/methods_build.py` (147 pages + index + csv, 48.5 s, 0 missing listed paths).
- FINDINGS.md: new section "Other ways to run tested methods" (plus a Contents line and a Changelog line). Descriptive wording only; no performance claims and no recommendations. Backup `FINDINGS.md.bak-20261206`.

Check: `ops/repeat_checks.py` `research_link()` / `discussed_ids()`, wired as part of catalog_check check 4. Also `python3 ops/catalog_check.py --selftest`.
Fixture cases (all PASS; 23 total with the earlier checks):
- original: file names M-0001, page has no link -> FAIL as expected
- fixed: page contains `references/…` -> PASS
- allowed: ID only in a "were skipped" list -> PASS
- original errata: inherits coverage from the sibling file, page missing the errata link -> FAIL as expected
- errata linked -> PASS
- allowed: "Covers M-0001 to M-0008" pointer in SOURCES.md -> PASS
- future file `references/2026-12-07-block3.md` naming M-0040, page not linked -> FAIL as expected (this is how block 3 and a later TA fold-in will surface)
- allowed: manual exclusion of a brief cross-reference -> PASS

After counts (2026-12-06 15:38 MST, America/Denver)
- block 1: 20 named / 18 linked (the 2 unlinked are excluded M-0009, M-0010). All 17 discussed methods link it (20 pages contain the path, including the three pre-existing extras).
- block 1 errata: 17/17 discussed methods link it (was 0).
- block 2: 24 named / 18 linked (the 6 unlinked are the exclusions above). All 16 discussed methods link it.
- technical-analysis: 32 named / 32 linked (was 20).
- SOURCES.md: 31 named / 27 linked (was 26); the 4 still unlinked are pointer-only. M-0011 now has a real `references/SOURCES.md` trail link.
- Raw total: 107 named-id mentions, 95 linked (was 66).
- FINDINGS.md mentions of the four files: 4/4 (was 0/4).
- Live R-RESEARCH gaps: 0 (was 46).

Wired: `ops/catalog_check.py` check 4. `python3 ops/catalog_check.py --selftest` -> 23 PASS, 0 FAIL. Full live `python3 ops/catalog_check.py` exit 1 only for two pre-existing coverage gaps (`backtests/2026-12-06-fc-fastcheck` and `backtests/STATUS-CB5-2026-12-06.md`), already in ALERTS.md from 15:29 MST; no R-RESEARCH and no new ALERTS lines. Status: PASS.

Tested revision this item: repeat_checks.py 25777090, catalog_check.py b7aa1e12, methods_build.py 7a670122, methods_entries.json aa9136bf, research_link_exclusions.txt fab69c76, FINDINGS.md 1d72b484.

Follow-up 2026-12-06 16:01 MST (America/Denver), two linking fixes from Lead Brain.

1. The Researcher had hand-added 53 "Variants research" lines on generated method pages (block 1: 17, block 2: 16, block 3: 15, TA code-ready: 5). Coverage was taken from the SOURCES.md companion entry for each file (the paragraph that names the `.sha256` sidecar and lists the methods the file covers); that list matched the 53 hand lines and the section headings exactly. Added 20 new `research_path` links in `ops/methods_entries.json` (block 3 and the TA code-ready file); 33 block 1/2 links were already present and were left as-is (add-only, no duplicates). After `python3 ops/methods_build.py` (147 pages, 0 missing paths) the 53 hand lines are gone, as expected, and all 53 method pages still contain their file path in the Research trail (53/53).

2. The 16 R-RESEARCH flags on `references/2026-12-06-ta-strategies-code-ready-rules.md` were verified in the file. Part A (and the SOURCES sidecar list) covers only M-0125, M-0128, M-0131, M-0136 and M-0139, which are linked. The other 16 IDs are not subjects of this file: M-0126, M-0127, M-0129, M-0130, M-0132–M-0135 and M-0137 appear only inside the title range "M-0125 to M-0141"; M-0036 appears only inside "M-0035 to M-0037 ... not repeated here"; M-0011 is named once as a team control to wrap; M-0035 and M-0037 are in that "not repeated" line and a B2 cross-reference; M-0138 is "untested here; M-0138 in T0"; M-0140 is cited as inputs/style that are not available on the ten-year set; M-0141 is cited only as the source of the log-vs-arithmetic scale switch, with no standalone rule. None was actually discussed as a covered method, so none was linked. All 16 were added to `ops/research_link_exclusions.txt` with a one-line reason.

`python3 ops/catalog_check.py --selftest` → 23 PASS. Full `catalog_check` is clean except the two Backtester-owned gaps (`backtests/2026-12-06-fc-fastcheck` and `STATUS-CB5-2026-12-06.md`). Live R-RESEARCH gaps: 0.

Follow-up 2026-12-06 16:32 MST (America/Denver), linking block 4 and timing variants, plus ALERTS dedupe.

1. Linked two new Researcher files via add-only `research_path` from each file's `.covers` sidecar (sha prefixes verified: block4 `f60878b9`, timing `23a94c6d`). 16 block-4 methods + 36 timing methods = 52 new links; none were already in `research_path`. After `python3 ops/methods_build.py` (150 pages, 0 missing listed paths) every covered method page contains its file path. Live R-RESEARCH before this rebuild: 8 (timing file on M-0011–M-0018 only; the other 44 of the 16+36 were already on the pages from the auto trail). After: 0. ALERTS.md still holds the 16:19 MST batch of 16 block-4 + 36 timing flags (52); catalog_check does not re-append them.

2. Timing file "Other differences (not timing)": 85 T-label rows, 3 treated as none (M-0017-T1 "None: same rule, shorter cadence"; M-0019-T3 "None"; M-0120-T1 "None"), 82 non-pure rows across 24 methods. A visible "## Timing variants that change more than timing" block is now rendered on those 24 method pages (`methods_build.py` reads `references/*timing-variants*.md`). Wording is descriptive only: "changes more than timing — not a pure timing variant: <difference>". FINDINGS.md and the dashboard have no tally that counts these T-labels as pure timing variants, so no tally was changed. The 12 timing-file methods with no source-backed T-row have no flag section.

3. ALERTS.md exact-line dedupe: 968 lines before, 968 after (0 exact non-blank duplicates; blank lines and headings left as they were). The appender of the R-RESEARCH lines is `ops/catalog_check.py` `finish()`; no separate Researcher script was found. The skip-if-already-present guard was already in `finish()` (gap body substring). It is now `alerts_to_append()` / `dedupe_exact_lines()`, which also skip an exact line and a duplicate gap in the same batch. `python3 ops/catalog_check.py --selftest` → 27 PASS (23 prior + 4 new dedupe/skip cases). Live `catalog_check` has no R-RESEARCH; remaining gaps are Backtester-owned: uncovered dir `backtests/2026-12-06-what-if-1-5-10`, `STATUS-CB5-2026-12-06.md`, and M-0075 listed trail file missing `references/2026-12-06-what-if-fee-pages/2026-12-06-1627MST-coinbase-help-fees.txt` (the two already in ALERTS were not re-appended; the missing trail line was appended once at 16:32 MST).

## 6. Audit fixes by the Lead Technician, 2026-12-06 18:26 MST (audit file: ops/AUDIT-LEAD-BRAIN-2026-12-06.md; add-only, every file backed up first; list of backups in ops/box-watchdog/INCIDENT-2026-12-04.md)

Link step: references/2026-12-06-ta-strategies-lead-brain-research.md, sha256 prefix 7f1a044f verified; added to research_path of M-0125 to M-0141 (17 of 17 pages show it after rebuild). M-0035 is named in the file only as a cross-reference to earlier team tests, so it is in ops/research_link_exclusions.txt with that reason, not linked. R-RESEARCH missing-link count: 18 before the rebuild, 0 after.

| Finding | Status | What was done or why open |
|---|---|---|
| SA-01, SA-02 | open, not mine this round | with the other worker (restore kit, venvs, collectors) |
| SA-03, SA-04, SA-05 (page side) | closed on the builder side; data open | Three generated sections on every tested method page (five-venue fee ranking; $1,000 what-if over 1, 2.5, 5, 10 years beside buy-and-hold; Rising / Sideways / Falling split), source order: supplied file in ops/method_blocks/, then existing study tables, then a "NOT YET SUPPLIED" placeholder. New catalog_check rule R-BLOCKS (7 selftest cases; selftest now 37 PASS, 0 FAIL). Live counts (ops/current-counts.md): venues 40 shown / 31 placeholder; what-if 71 / 0; regimes 17 / 54. Placeholders wait on the Backtester; nothing was invented. |
| SA-06 | closed | CFO notes 152 of 152 after rebuild (M-0148 to M-0152 included). |
| SA-07 | closed (Brain Architect's AUDIT / EXPORT statement left to Brain Architect) | The five tested methods with no research path now have real files: M-0009, M-0028, M-0029 (references/2026-12-05-d-winter-fractal-economics-review.md, references/SOURCES.md), M-0146 (SOURCES.md, raw/research pulse inter-trade-gap and Hawkes notes), M-0147 (SOURCES.md, raw/research whale lineage-trace, bloodline-sort and batch-whale notes). Tested methods without a research path: 0. |
| SA-08 | closed | HOME.md and methods.md each got a dated "Current counts" line (152 methods: 71 tested, 17 queued, 13 forward paper, 51 descriptive only); ops/current-counts.md is generated from the entries file on every rebuild. The old lines stay as written; the audit's "17 forward" is 17 queued plus 13 forward paper on the live catalog. |
| SA-10 | closed | New dated status section at the top of ops/RESUME-CHECKPOINT.md (per seat), declared the single source; note at top of ops/ON-DECK-AFTER-RESET.md. Items not re-checked are labelled in the section. |
| SA-11 | closed as to logging; the writer is an inference | PREREG-LOG rows appended with the current hashes: references/fees.md 611f980a... and report_cond.py 4a2bcead.... fees.md: the earlier version d7452221... matches the Dec 5 verdict-wording sweep; today's change is two added Binance.US lines. Writer: the Backtester what-if seat, about 85 percent (timing within 3 ms of that study's scripts, pre-edit copies in its backups folder; no log names the writer). report_cond.py: saved Dec 5 13:40:44 MST, 0.8 s before results.md was written, whose hash still equals the logged row; the older version is not on the box, so the diff is unknown; the Backtester's weekly-dow seat about 80 percent; the Backtester should confirm it was layout only. Files not edited. |
| SA-12 | closed | Three dated lines added to reviews/OVERSEER3-QUEUE.md: PatternPlus (e) answered by O3 on Dec 4 midday (ACCEPT, stays REJECT / DATA-BLOCKED); Hyperliquid row answered by O3 Dec 6 (REJECT, Signal 3 PAUSED); new DexScreener terms-check line (sha 519e9b4f..., needs review). |
| SA-13, SA-16, SA-17, SA-20 | closed as an index | New backtests/PREREG-HASH-STATUS.md (column meaning; short and long rows; out-of-order stamps; superseded locks; key rows; SA-16 key timing: both keys existed before the 16:33:53 run; SA-17 stale aux manifests). One report-only column-guide row appended to PREREG-LOG. No study file or manifest was opened for writing. |
| SA-14 | closed for the three hand-written pages | Dated descriptive notes appended to strategies/recurring-buys-dca.md, safety/rug-checks.md, safety/rug-dev-graveyard.md. The dashboard avoid-list lines (what-works.md 257 and 455) are generated by dashboard/build_data.py (lines about 673 and 1076); changing them is not add-only, so left open for Lead Brain. |
| SA-09, SA-15 | open | Brain Architect's files (AUDIT, EXPORT-README, WHAT-WORKS-WHEN column). |
| SA-18 | partly closed | ops/BACKUP-INDEX.md created (433 backup or copy files, 86 at the top level). Left open: moving .bak files (standing rule: never move or delete), __pycache__ cleanup (mostly inside backtests/ studies), ALERTS trim (not add-only), a new export (not requested). |
| SA-19 | open | Replacing the path text is not add-only; moving the screenshots needs the Owner's OK. |

Also changed: catalog_check.py skips the report-only index file backtests/PREREG-HASH-STATUS.md in its "PREREG-LOG set not in catalog" rule (the first live run flagged it once; that ALERTS.md line of 18:26 MST is stale).
Live catalog_check after the last rebuild: R-RESEARCH 0 gaps; the only gap lines are the two R-BLOCKS lines (five-venue 31 of 71, regime split 54 of 71) that wait on Backtester data.

## 7. Lead Brain 18:27 MST follow-ups (Lead Technician, 2026-12-06 18:33 MST)

| Item | Status | What was done or why open |
|---|---|---|
| 1. .venv-phi.broken-20261206 | pending, not deleted | Dated pending lines added at the top of ops/RESUME-CHECKPOINT.md and in ops/ON-DECK-AFTER-RESET.md: delete only after the first successful real study run on the rebuilt .venv-phi, and log the deletion in ops/INCIDENTS.csv. Checked at 18:31 MST: no such run since the rebuild at about 18:14 MST (interpreter access time 18:14:20 MST, from the rebuild; no process using it; no later study result). 317 MB copy left in place. |
| 2. SA-02(b) data-gap notes | closed for the writable files | Dated note appended to DATA-INDEX.md, backtests/2026-12-03-time-of-day/README.md (the only study README that names the logs) and backtests/2026-12-03-b07-_batch/forward/COLLECTORS.md (the collector study doc; that folder has no README.md). The same figures were added as a generated bullet in dashboard/money_data.py so dashboard/DATA-INDEX.md keeps them after a rebuild. Coverage read from ops/cr9/COVERAGE.md at 18:28 MST (UTC days): 2026-12-05 L1 31.67% and depth10 30.83%; 2026-12-06 L1 81.46% and depth10 80.56%; 2026-12-07 in progress 6.18% and 6.04%; qualifying days 0 and 0. The note points at ops/cr9/COVERAGE.md for live numbers. ops/cr9/ was not edited. Left open: backtests/_shared/spread_log.notes.md and backtests/2026-12-03-b07-_batch/forward/depth10_log.notes.md are mode 444; they were not rewritten. |
| 3. SA-14 avoid-list wording | closed | dashboard/build_data.py: three generator strings changed from "avoid" / "avoid-list" to descriptive "hasn't held up so far as a filter". Regenerated with python3 dashboard/build_data.py and python3 dashboard/make_page.py, both exit 0. what-works.md lines 257 and 455 now use the new wording; the word "avoid" no longer appears in that file. Hashes logged in PREREG-LOG (report-only rows). Before  f7e0bb86...  after  225ff3aa...  (build_data.py). money_data.py before  9f0a9b27...  after  54dcf8ef... (gap bullet only). |
| 4. SA-18 pycache and ALERTS | closed as approved | Removed __pycache__ under idle studies only: backtests/round2-2026-12/code, backtests/2026-12-04-phi-designs/code and report. Skipped (processes in use): paper-fleet (fleet_loop), 2026-12-05-shorts-futures-set (FC train), and no cache was present under the other running studies (cb23, b07 forward, _shared, macro). Did not touch venvs or ops/cr9/. ALERTS.md: 134 lines dated before 2026-12-04 18:30 MST moved, in order, to ALERTS-archive-2026-12-06.md. Counts: original 983 = 134 archived body + 851 new ALERTS - 2 added pointer/blank lines. catalog_check.py and stale_quote_scan.py now also read ALERTS-archive-*.md when skipping already-written findings; writers still append to ALERTS.md. The 433 backups were left where they are. |
| 5. SA-19 path rewrites | closed for the two ops files; screenshots open | The absolute path in ops/RESUME-CHECKPOINT.md and ops/ON-DECK-AFTER-RESET.md was replaced with "Lead Brain's private study folder (path withheld)"; the rest of each line is unchanged. Screenshots were not moved (Lead Brain is asking the Owner). The path remains in ops/AUDIT-LEAD-BRAIN-2026-12-06.md (Lead Brain's audit file, not rewritten). |
| 6. Pre-launch memory | closed as a RULES note | No shared launch-guard script is owned by this seat or used by every study (hx_guard.py is the Backtester's two-key check, not a memory check; study run.sh files were not edited). A dated RULES.md standing-rules bullet tells a seat to delay or refuse a heavy launch when MemAvailable is under 1.5 GB (1,572,864 kB) or another heavy job is running. 1.5 GB is above the observed 250 MB floor so a new ~1 GB job cannot push the 16 GB, no-swap box into that zone, and it leaves room for the standing collectors and paper fleet. |
