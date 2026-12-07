#!/usr/bin/env python3
"""V2 generator (2026-12-06 evening): rebuilds the T-variant DRAFT prereg files from the Researcher's trimmed list
(references/2026-12-06-variants-o3-fixes-da2a346d.md and its .covers sidecar). Reads the catalog and those two files only.
Writes only into ../prereg/. Runs nothing, reads no price data."""
import csv, re, os, sys, hashlib
sys.dont_write_bytecode = True
BRAIN = "<brain-root>"; HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(HERE), "prereg")
MAIN = "references/2026-12-06-variants-o3-fixes-da2a346d.md"; COV = MAIN + ".covers"
OLD = "references/2026-12-06-timing-variants-blocks1-3.md"
def sha(p): return hashlib.sha256(open(os.path.join(BRAIN, p), "rb").read()).hexdigest()
cat = {x["id"]: x for x in csv.DictReader(open(os.path.join(BRAIN, "methods-catalog.csv")))}
cov = open(os.path.join(BRAIN, COV)).read()
main = open(os.path.join(BRAIN, MAIN)).read()
src = {m.group(1): m.group(2).strip() for m in re.finditer(r"^\| (M-\d{4}-T\d+) \| (timing file|block 4) \|", main, re.M)}
src = {}
for m in re.finditer(r"^\| (M-\d{4}-T\d+) \| (timing file|block 4) \|", main, re.M): src[m.group(1)] = m.group(2)
cells = [(m.group(1), m.group(2).strip()) for m in re.finditer(r"^T-label (M-\d{4}-T\d+): (.*)$", cov, re.M)]
ta = [(m.group(1), m.group(2).strip()) for m in re.finditer(r"^TA-cell (\S+) paper cell: (.*)$", cov, re.M)]
assert len(cells) == 26 and len(ta) == 4, (len(cells), len(ta))
parents = [c[0].rsplit("-T", 1)[0] for c in cells]; assert len(set(parents)) == 26
FAM = [("S1S2", "S1 / S2 ten-year active rules", ["M-0011","M-0012","M-0013","M-0015","M-0017"]),
       ("WINTER", "Winter phi and cycle rules", ["M-0020","M-0024","M-0025","M-0120"]),
       ("FIB", "Fibonacci and round-number level rules", ["M-0035","M-0036","M-0039"]),
       ("PULSE", "Volume-and-range pulse rules", ["M-0040","M-0041","M-0044","M-0045"]),
       ("EVENT", "Calendar, event and Batch-07 screens (each has its own harness)", ["M-0084","M-0085","M-0089","M-0092","M-0095","M-0096","M-0098","M-0099"]),
       ("OTHER", "Shorts-futures and four-mood parents (own harness / own data)", ["M-0078","M-0082"])]
assert sorted(sum([f[2] for f in FAM], [])) == sorted(parents)
NOTE = {
 "M-0011": "O3's lead cell; the Researcher says source results show breakouts earn little after costs on short windows, so this is a COST TEST, not an edge claim.",
 "M-0012": "Label is T4 (not T1): the source row is the top-30 study with a 3-week formation window and weekly rebalance.",
 "M-0013": "Locked parent is short-only; cell is a daily 20/10 short breakdown, no funding gate.",
 "M-0017": "Pure-timing cell (the old file marks 'Other differences: None'). Parent was re-run in the what-if with 419 trades vs 415 locked (data-gap exclusion list): reconcile first.",
 "M-0024": "NEEDS 15-MINUTE BARS. `raw/history10y/` holds only 1d and 1h directories (listed this run), so ten-year 15-minute coverage is not on the box: not measured. Cell also swaps the entry chart and the hold, not only timing.",
 "M-0025": "Also adds a daily trend filter and a new exit (first negative hourly candle): more than timing, kept as the Researcher defined it.",
 "M-0041": "Label is T3: exit becomes a close below the 10-bar low; this replaces the 2 ATR / 3 ATR exits, so it changes exit logic, not only timing.",
 "M-0044": "NR7 replaces the quiet window and ATR stop/target; hold 10 days. Changes entry logic as well as timing.",
 "M-0045": "Label is T3: exit becomes a close below SMA(50) on daily bars; changes exit logic as well as timing.",
 "M-0078": "Label is T3. Parent is the locked SA short-allowed set (OKX funding paid, borrowing costs). A run needs the SA runner; locked SA files are never touched. The existing what-if for M-0078 says 'not measured' (no spot-book function).",
 "M-0082": "NEEDS 15-MINUTE BARS (the parent's own four-mood data folder, not `raw/history10y/`). The cell adds 3-bar persistence and a one-bar position lag.",
 "M-0084": "Label is T3. Parent holdout: 337 trades, return -90.37% (catalog).",
 "M-0085": "Parent's result file is `raw/research/2026-12-03-timing-time-of-day-sessions.md` (not a backtests folder). Chicago/New York reopen times and a Friday 17:00 New York exit need weekend-gap data whose location is not confirmed: not measured.",
 "M-0089": "Parent holdout was 7 trades (catalog). Uses 5-minute data around FOMC/CPI/NFP; the cell compares the +5 min and +1 h directions, so it changes the signal as well as timing.",
 "M-0092": "Label is T7. Fill timing only (next open to close entry), 4h parent unchanged. Parent holdout 18 trades (catalog).",
 "M-0095": "Parent: Batch-07 long-only cross-sectional momentum, co-primaries J1K1 (314 entries) and J2K2 (332 entries) over 104 weeks. B07 harness reports per-week excess returns; no $1,000 book function exists.",
 "M-0096": "Parent holdout n = 5 (catalog). Needs the Fear & Greed series. Uses the 30-day horizon only (7, 90 and 180 days are not drafted).",
 "M-0098": "Parent holdout n = 68. Needs the MSTR filing dates. The cell changes the measured window to the announcement-day return.",
 "M-0099": "Parent holdout: 28 switches over 161 weeks. Daily check against the 50-day average; B07 harness, no $1,000 book function.",
 "M-0120": "Label is T2. Parent is a raw/research pilot (`raw/research/2026-12-03-backup-phi-winter-harmonic-pilot-test.md`), underpowered (17 holdout trades in v1).",
 "M-0035": "Time exit after 15 days (90 4h bars).", "M-0036": "Time exit after 15 days on daily bars.", "M-0039": "Daily bars; bounce = close returns to the same side (no 24-bar clock).",
 "M-0040": "Label is T2. Same 4h timeframe; hold cap 8 candles.", "M-0015": "Exit on the opposite channel; no time stop.", "M-0020": "Only MEASURED survivor for this method (per the Researcher).",
}
def first_results(mid):
    for p in re.split(r";\s*", cat[mid]["results_path"]):
        p = re.sub(r"\s*\(.*", "", p).strip()
        if p.endswith((".md", ".json")) and os.path.exists(os.path.join(BRAIN, p)): return p, sha(p)[:12]
    return "not on disk", "not measured"
def slot(label): return "T1 slot, single cell; T2: none" if label.endswith("-T1") else "single cell (Researcher label kept: " + label + "); T2: none"
HEAD = "STATUS: DRAFT, NOT LOCKED, NOT RUN, NOT LOGGED. Rebuilt 2026-12-06 evening (America/Denver, box clock) by the Crypto Backtester executor from the Researcher's trimmed list. Not chmod 444. No PREREG-LOG row exists or is implied. Filing, CODE LOCK, the Overseer 3 review and Lead Brain's separate key come later, in that order, after review. BACKTEST ONLY: no real trades, no fund movement, no posting, no paper trading.\n"
def w(name, body):
    assert "amend" + "ment" not in body.lower(), name
    open(os.path.join(OUT, name), "w").write(body)

# ---------- cell map
rows = ""
for i, (lab, txt) in enumerate(cells, 1):
    par = lab.rsplit("-T", 1)[0]; c = cat[par]
    rows += f"| {i} | {lab} | {par} | {c['name'][:48]} | {c['status']} | {slot(lab)} | {src.get(lab,'?')} | {txt} |\n"
tarows = ""
TAPAR = {"DMA-D": ("B1 dual moving-average crossover (daily EMA 9/21)", "no finished parent; nearest catalog row M-0143 EMA fast/slow cross (queued, CB-5, not run)"),
         "RSI-D": ("B2 plain RSI (RSI14, buy back above 30, sell above 70)", "no finished parent; no catalog row found for plain RSI"),
         "MACD-D": ("B3 MACD 12/26/9 signal-line cross", "no finished parent; no catalog row found for MACD"),
         "DON-W": ("B4 weekly Donchian 20-in / 10-out", "no finished parent; nearest catalog row M-0144 Donchian breakout, daily (queued, CB-5, not run)")}
for j, (lab, txt) in enumerate(ta, 27):
    tarows += f"| {j} | {lab} | {TAPAR[lab][0]} | {TAPAR[lab][1]} | stop/exit paper cell, not a timing variant of a finished parent | {txt} |\n"
nonone = [l for l, _ in cells if not l.endswith("-T1")]
w("CELL-TO-PARENT-MAP.md", f"""# Map of the Researcher's 30 ready cells to parents and T-slots (DRAFT)
{HEAD}
Source: `{MAIN}` (sha256 {sha(MAIN)}), section 6.4, and its `.covers` sidecar (sha256 {sha(COV)[:16]}…). The list is "one default per idea": 26 timing cells plus 4 TA paper cells.

**T1/T2 mapping.** Every parent has exactly one cell, so the T2 slot is empty for all 26. The Researcher's labels are kept verbatim as the registry IDs. {len(nonone)} of the 26 labels are not "-T1" ({', '.join(nonone)}), because the surviving default cell was that row of the old timing file or of block 4; I did not renumber them to T1, because a renumbered ID would collide with a different, dropped row that already has that label. Lead Brain to confirm: keep the Researcher labels (current draft) or renumber.

## A. 26 timing cells
| # | Cell (registry ID) | Parent | Parent name | Catalog status | T1/T2 slot | Source file | Cell text (Researcher's words) |
|---|---|---|---|---|---|---|---|
{rows}
## B. 4 TA paper cells (Researcher: "queued only if the Owner wants them (O3)"; Part B defaults)
| # | Cell | TA-file entry | Parent mapping | Kind | Cell text (Researcher's words) |
|---|---|---|---|---|---|
{tarows}
## C. Not covered by any cell (parents the list leaves uncovered)
See `ELIGIBLE-PARENTS.md` section C. No variant was invented for them.
""")

# ---------- definitions
w("DEFINITIONS-T1-T2.md", f"""# Where the T-variant definitions come from (rewritten; the earlier first-two-rows rule is WITHDRAWN)
{HEAD}
## Source of record (replaces my earlier PROPOSED rule)
The Researcher's trimmed list: `{MAIN}` (sha256 {sha(MAIN)}), review id da2a346daed7846e (Overseer 3's review of the variant catalogs). Section 6.4 and the `.covers` sidecar list the 30 ready cells: one default per idea, 26 timing cells (taken from the older timing file `{OLD}` sha256 {sha(OLD)[:16]}… and from block 4) and 4 TA paper cells. Each timing cell is a parent's locked rule with the change printed in the cell text; the draft preregs copy that text verbatim and do not strip or re-split it.
Rules from RULES.md still apply: only buy/sell strategies, never DCA (the Owner, 4:13 PM); one plain-words comparison line per variant against its parent per $1,000 after fees (the Owner via Brain Architect, 4:15 PM).

## What changed from my first drafts
- Withdrawn: "T1 and T2 are the first two rows of the old timing table, 'Change from parent' only, 'Other differences' stripped" (42 variants, 21 parents).
- Withdrawn: the invented fallback T1/T2 (coarser cadence, one-bar delay). No fallback is used. Parents the list does not cover are flagged uncovered (ELIGIBLE-PARENTS.md, section C), not given a variant.
- New count: 26 timing cells on 26 parents (not 42 variants on 21), plus 4 TA cells that have no finished parent.

## Other definitions in the same file (used as written, nothing changed by me)
- DOW-CONF (section 4.1, M-0125): default swing detector stays daily closing-price fractal pivots, k = 5. The "3 ATR zigzag alternative" is replaced by a non-repainting, confirmed-pivot zigzag with a defined start state (UNSET until the first 3 x ATR14 retrace is confirmed; no Dow signal before then; a confirmed pivot is never moved by later bars). "Specification fix only. It is not a new cb23 cell."
- CH-PAR fade arm (4.2) STRUCK; CH-REG fit is point-in-time (4.3).
- WY-D (4.4, B7 Wyckoff spring): range = highest high and lowest low of the previous 20 bars excluding today; L is a confirmed pivot low (k = 6, known after bar i+6 closes) that is the lowest low of that window; "bottom of the range" = at that lowest low, tolerance 0 ATR by default; if that low sits inside the last 6 bars no spring is armed until it is confirmed or leaves the window; any non-zero tolerance is a pre-registered team default, not from a source.
- VR-SC (4.5, M-0136): the 20-day average volume used in "volume >= m x 20-day average" is the mean of bars t-20 through t-1 (signal bar excluded); placeholder bars (v = 0) stay dropped.
- Stop and exit cells for the TA paper cells (4.6): DMA-D, RSI-D, MACD-D, DON-W; stop 2 ATR14, take-profit 3 ATR14 where no source states one (team default, R:R 1.5), 0.5% risk at the stop. See `PREREG-TV-TAPAPER.md`.
""")

# ---------- eligibility
covered = sorted(set(parents))
unc = {"M-0019": "all three timing rows dropped as CLAIM (M-0019-T1, T2, T3)", "M-0026": "all three timing rows dropped as CLAIM or SIM (M-0026-T1, T2, T3)",
       "M-0075": "T1 to T4 'hard-trim survivors, not queued' (team 1-minute scalping set already failed, 126 trials; intraday costs)",
       "M-0051": "T1 to T3 dropped: data not in the ten-year Coinbase/Kraken set", "M-0065": "T1, T2, T4 dropped as data-lack; T3 and T5 as CLAIM/SIM", "M-0074": "T1 and T2 dropped: data not in the set",
       "M-0086": "T1, T3 to T6 dropped (funding data); T2 dropped (CLAIM/MEASURED mix)", "M-0090": "T1 to T6 not queued: no listing-announcement history in the ten-year set",
       "M-0093": "T1 to T5 dropped (data lack)", "M-0094": "T1 to T4 dropped (data lack)", "M-0097": "T1 to T3 dropped (data lack)", "M-0100": "T1 to T5 dropped (data lack)", "M-0101": "T1 to T4 dropped (data lack)"}
w("ELIGIBLE-PARENTS.md", f"""# Eligible parents and what the trimmed list covers (DRAFT, rebuilt)
{HEAD}
Eligibility rule (RULES.md, the Owner 4:13 / 4:15 PM): buy AND sell rules, not DCA, finished result (catalog status tested). Catalog status read from `methods-catalog.csv` this run; I did not re-open every parent's results file to confirm a train and a holdout block (not measured).

## A. Covered: 26 parents, one cell each
{chr(10).join(f"- {p} {cat[p]['name']} ({cat[p]['status']})" for p in covered)}

## B. TA paper cells (4): DMA-D, RSI-D, MACD-D, DON-W
No finished parent (see CELL-TO-PARENT-MAP.md, part B). They are stop/exit paper cells, "queued only if the Owner wants them".

## C. UNCOVERED parents (eligible by rule or named in the Researcher's drop lists, no ready cell; no variant invented)
{chr(10).join(f"- {k} {cat[k]['name']} ({cat[k]['status']}): {v}" for k, v in unc.items())}
Also uncovered with no row anywhere in the Researcher's lists (tested buy/sell candidates, ask the Researcher if wanted): M-0014, M-0016, M-0018, M-0021, M-0022, M-0023, M-0027, M-0028, M-0029, M-0030, M-0037, M-0038, M-0042, M-0043, M-0066, M-0102 (M-0102 'no source-backed timing variant' in the Researcher's file), M-0146, M-0147. Several are filters, vetoes or screens (M-0042, M-0043, M-0146, M-0147); whether each has a buy/sell rule is Lead Brain's or the Researcher's call. M-0086 appears in the drop lists above because it has timing rows, all dropped.

## D. Excluded by rule
DCA and recurring buys M-0001 to M-0010 and M-0123 (the Owner 4:13 PM); not buy/sell rules M-0031, M-0048, M-0055; every method not finished (queued, descriptive only, forward paper).
""")

# ---------- common
common = f"""# PREREG-TV-COMMON (DRAFT): timing variants (Researcher's 26 cells) versus their parent strategies
{HEAD}
Rule source: The Owner via Brain Architect, 2026-12-06 4:15 PM MST (RULES.md, "Timing-variant (T-variant) result wording"), the Owner 4:13 PM (buy/sell only, never DCA). Variant definitions: `{MAIN}` (sha256 {sha(MAIN)}), see `DEFINITIONS-T1-T2.md` and `CELL-TO-PARENT-MAP.md`.

## 1. Question
For each of the 26 parents, when the one default cell is applied (cell text copied verbatim from the Researcher), does the after-fee result per $1,000 improve or get worse against the parent on the same data? The answer is the one-line comparison (FORMAT-COMPARISON-LINES.md). It is descriptive unless the edge bar in section 9 is met. M-0011-T1 is, per the Researcher and O3, a cost test and not an edge claim.

## 2. Variants (frozen once locked)
26 cells, one per parent (T2 slot empty). Nothing is stripped, split or invented by the Backtester: where a cell also changes rule logic (flagged in the family files), it stays as the Researcher defined it and the flag goes to Lead Brain. Where a cell text offers several values the cell says which single default to use (for example M-0096-T2 uses the 30-day hold only). The 4 TA paper cells are a separate, conditional family (`PREREG-TV-TAPAPER.md`): they have no finished parent and are queued only if the Owner wants them.

## 3. Data and split
Each parent's own locked data, coins, bars and data-gap exclusion list (read from the parent's prereg and results at lock: not measured in this draft). Split: first 70% train, last 30% holdout used once for all variants together; the boundary is the parent's own (the ten-year studies use Jan 1, 2024 as the official holdout start per WHAT-WORKS-WHEN.md; other parents' boundaries are copied at lock). Parent and variant are re-run in the same driver on the same data; the parent re-run must reproduce its locked trade count and win rate, otherwise the difference and its reason are reported before any variant result is read (the M-0017 what-if had 419 vs 415 trades from the data-gap exclusion list). Parents whose harness reports per-trade or pooled statistics and has no $1,000 book function (Batch-07 parents M-0095, 0096, 0098, 0099, and possibly M-0084, 0085, 0089, 0092) report the comparison in their own units (bps per trade or per week) and write the $1,000 figures as "not measured" until a book function is built.
Two cells need 15-minute bars (M-0024-T1, M-0082-T1): `raw/history10y/` holds only 1d and 1h, so those two are blocked until a 15-minute source is named: not measured.

## 4. Fills and lookahead
Signals use closed bars only; fills at the next bar's open, except where the cell changes fill timing (M-0092-T7 close entry; M-0120-T2 and others per the cell text). No same-bar information. The DOW-CONF zigzag, WY-D pivot, and VR-SC average definitions (DEFINITIONS-T1-T2.md) are used as written where those rules appear.

## 5. Costs
Pass/fail row: Kraken-primary round trip = max(1.60% + measured Kraken spread for the coin, 0.70%), half on each fill, with the 2x hurdle. Sensitivity row (not pass/fail): 10 bps fee per fill plus the measured spread. Before-fee row: no fee, no spread. Kraken is the only pass/fail venue; no other venue is ever a gate.

## 6. Statistics
Trade count, win rate, total return, max drawdown, Sharpe, t-stat (cluster t where trades overlap). Baselines: buy-and-hold of the same coin(s) and block, and the parent. Paired comparison to the parent: daily after-fee net-return differences on the same days, stationary block bootstrap, 10,000 draws, mean block length 10 days, seed 20261206, one-sided (PROPOSED values; fix at review). Parent controls re-run per variant. Holm: m = 26 (the timing cells; the 4 TA cells are their own family, m = 4, only if run). DSR: N_CUM = max(3348, PREREG-LOG max at launch) + own configs, raise-only (3348 is the last N_CUM row on the log at this draft); own configs = 26 cells x each parent's coin cells (+ 4 x coins if the TA cells run), counted at lock: not measured here. The what-if windows are descriptive and never enter Holm or DSR.

## 7. "What if I had started" table: FOUR windows (the Owner’s rule a; the 2.5-year window added by the Owner on 2026-12-06)
Every result file has a table with four windows: 1 year (start 2025-12-06 00:00 MST), 2.5 years (start 2024-06-06 00:00 MST), 5 years (start 2021-12-06 00:00 MST), 10 years (start 2016-12-06 00:00 MST, or the earliest data date when later, written). All end at the latest closed bar at run time (end written). Each cell: $1,000 valued at the latest close after fees (Kraken-primary row) for the parent, the variant and buy-and-hold of the same coin(s) from the same start; before-fee table too. A cell with no data or no book function says "not measured" with the first-entry date. The 1y and 2.5y windows sit wholly inside a 2024-01-01 holdout, so the table is never a test. Re-use `backtests/2026-12-06-what-if-1-5-10/code/whatif_lib.py` (already carries 1y, 2.5y, 5y, 10y) by read-only import.

## 8. Venue table (the Owner’s rule c, Binance.US row per the Owner 2026-12-06 5:26 PM MST)
For the parent and each variant: before-fee and after-fee result and a ranking of the five cheapest venues on the SAME trade log (only the fee schedule changes), as filed in the CB-23 venue notes (NOTE 2, NOTE 4 sha prefix c1eece115e69, NOTE 5; read-only, not edited):
1. Binance.US (Advanced, 0.00% maker / 0.02% taker, binance.us/fees, filed 2026-12-04 23:30 MST, re-read at run time with the fetch time written) gets a FULL row, same columns as every venue, labelled **"status per owner"**, and is RANKED by fee with the jurisdiction-usable group, not a footnote.
2. jurisdiction-usable ranking group (NOTE 5): Kraken Pro, Gemini, OKX US (by exclusion) and Binance.US. Coinbase Advanced and Bitstamp follow, marked "not confirmed" (other team files rank Coinbase Advanced as usable; both statuses are printed and Lead Brain may confirm). Order inside the group: cheapest published taker fee first.
3. Kraken is the only pass/fail venue. The Binance.US row is descriptive: never used to select a rule, config, coin or leg, never a gate, no verdict, Holm family, DSR count or catalog status depends on it. Table label: "venue table, descriptive; Kraken-primary remains pass/fail".
4. Binance (global) is data-only. No bot opens an account or trades on Binance or Binance.US.
Fee schedules from free published pages with tier and date noted (`references/2026-12-05-venue-cost-ranking.md` and its data folder).

## 9. Gates and wording
A variant is an edge only with 100+ trades and t > 3 on the holdout, Holm-adjusted p <= 0.05, DSR >= 0.95, controls passed, positive at the 2x hurdle, and two keys (Overseer 3 and Lead Brain, both filed after the CODE LOCK row). Fewer than 100 trades: INSUFFICIENT SAMPLE, no verdict (several parents' own holdouts were already under 100, listed in the family files). The comparison line is arithmetic on after-fee dollars, always written, pass or fail, with the paired-test result beside it. Failed variants are catalogued fully (why each failed, and the rising / sideways / falling split from `findings/market-regimes`).

## 10. Deliverables per run
`results.md`, `results.json`, per-trade CSVs, the four-window table, the venue table, comparison lines on the method page (via `ops/methods_entries.json` under the catalog lock), in FINDINGS.md, and handed to Lead Brain for WHAT-WORKS-WHEN.md (Brain Architect's file); catalog rows for the variants; PREREG-LOG rows (PREREG, CODE LOCK, keys, RUN COMPLETE); data source and a SOURCES.md entry. `ops/pretrain_clean.py` first in every run script; at most 2 workers, `nice -n 19`.

## 11. Order of work (after review)
Review and edits; hash final files (chmod 444); PREREG rows; code and synthetic self-test; CODE LOCK row; O3 review and Lead Brain key after the CODE LOCK row; one train; one holdout. Not before the official funding-carry run finishes and the O3 / Lead Brain batch is clear. CB-23 files are read-only for this work (see `CB23-INTERACTION-NOTES.md`).
"""
w("PREREG-TV-COMMON.md", common)

def fam(code, title, ids):
    s = f"# PREREG-TV-{code} (DRAFT): {title}\n{HEAD}\nCommon rules: `PREREG-TV-COMMON.md` (apply in full). Cell text is the Researcher's, verbatim, from `{MAIN}`.\n\n"
    for pid in ids:
        lab, txt = [c for c in cells if c[0].startswith(pid + "-T")][0]
        rp, rs = first_results(pid)
        s += f"### {lab} (parent {pid} {cat[pid]['name']})\n- Catalog status: {cat[pid]['status']}. Parent results file: `{rp}` (sha256 prefix {rs}). Source file of the cell: {src.get(lab, '?')}.\n- Cell: {txt}\n- Notes: {NOTE.get(pid, 'none')}\n- Slot: {slot(lab)}.\n\n"
    return s + f"Family cell count: {len(ids)}.\n"
for code, title, ids in FAM: w(f"PREREG-TV-{code}.md", fam(code, title, ids))

# TA paper family
s = f"# PREREG-TV-TAPAPER (DRAFT): the four TA paper cells DMA-D, RSI-D, MACD-D, DON-W (conditional)\n{HEAD}\nCommon rules: `PREREG-TV-COMMON.md`. These are NOT timing variants of a finished parent (no finished parent exists; see CELL-TO-PARENT-MAP.md part B). The Researcher: Part B defaults 'are queued only if the Owner wants them (O3); B2 RSI and B3 MACD were named as lowest priority on source results.' So this family is conditional on the Owner, and has its own Holm family (m = 4). Comparison baselines: buy-and-hold and a random-timing control with the same trades and mean hold (1,000 draws), as the TA file's matched controls state. No parent comparison line applies; the one-line wording would compare against the matched control or buy-and-hold, not a parent (Lead Brain to confirm).\n\n"
for lab, txt in ta: s += f"### {lab}\n- {TAPAR[lab][0]}. {TAPAR[lab][1]}.\n- Stop and exit cell (Researcher, section 4.6): {txt}\n\n"
s += "Risk per trade 0.5% of equity at the stop (team convention, as stated in the source file). All four daily or weekly BTC/ETH tests would add configs to DSR N.\n"
w("PREREG-TV-TAPAPER.md", s)

# CB-23 notes
w("CB23-INTERACTION-NOTES.md", f"""# How the Researcher's new definitions and the 4 TA cells interact with CB-23 (read-only notes, DRAFT)
{HEAD}
I read these CB-23 files only and edited none: `backtests/2026-12-06-cb23-ta-fib/prereg/PREREG-DOW.md`, `PREREG-VR.md`, `PREREG-CH.md`, `PREREG-CB23-COMMON.md`. Another worker is building CB-23 code. Definitions are from `{MAIN}` sections 4.1 to 4.6.

| Item | CB-23 primary it touches | What the CB-23 prereg says now (as read) | Interaction | Action needed |
|---|---|---|---|---|
| DOW-CONF (M-0125) | PREREG-DOW (BTC and ETH Dow-style confirmation; primary) | Default swings: closing-price fractal pivots, k = 5. Its grid (576 configs) also lists swing `zz3` = the round-2 VARIANT-F ATR zigzag, N = 3.0, sha256 bec22fc4... | The errata keeps k = 5 as the default (matches) and replaces only the 'ATR zigzag 3 ATR alternative' with a confirmed-pivot zigzag with a start state. It says this is NOT a new cb23 cell. The cb23 `zz3` option is a different, already-filed definition; whether VARIANT-F is non-repainting and has the UNSET start state is NOT measured here. | O3 / the CB-23 worker decide whether `zz3` stays as filed. I changed nothing. |
| VR-SC (M-0136) | PREREG-VR | Average volume of the previous 20 days (bars t-20..t-1); signal bar excluded | Already identical to the errata (4.5). The errata also keeps placeholder bars (v = 0) dropped; whether PREREG-VR states that is not confirmed by my read. | None for the average. Confirm the placeholder-bar sentence. |
| CH-REG / CH-PAR (M-0131) | PREREG-CH | Band for the break signal comes from the fit ending at t-1; CH-PAR 'NOT REGISTERED' | Consistent with errata 4.3 (point-in-time fit) and 4.2 (CH-PAR fade arm struck). | None. |
| WY-D (B7 Wyckoff spring) | none | No Wyckoff or WY-D text in any cb23 prereg, note or script I searched | No CB-23 interaction. A WY-D test would be a new cell outside CB-23 (daily BTC/ETH, k = 6 pivot) and would raise DSR N. | None for CB-23. |
| DMA-D, RSI-D, MACD-D | none | Not in any cb23 primary. PREREG-CB23-COMMON lists 'CB-5 EMA/Donchian/TSMOM: not run' | EMA 9/21 (DMA-D) sits outside the CB-5 grid (fast 10 to 30, slow 40 to 100). RSI-D and MACD-D have no CB-5 or CB-23 counterpart. All three use the same Coinbase BTC/ETH daily data as CB-23. | None for CB-23; shared data and DSR N only. |
| DON-W (weekly 20/10) | none as a primary | PREREG-CH's active matched control is a close-based daily Donchian breakout, n in 5..200 | Different timeframe and rule (weekly, close breakout, 2 ATR stop, 3 ATR target); not the CH control. CB-5 DONCHIAN is daily, close-based. | None for CB-23. |
| The 4 TA cells overall | no primary | Researcher: Part A of the TA file is under cb23 and 'must not gain variants' | The four are Part B, not Part A. No variants are added to any cb23 primary by this draft. | None. |
| DSR N | all | cb23 set DSR N_CUM 3348 | Any timing-variant or TA-cell run raises N above 3348 by its own config count (counted at lock, not measured here). | Raise-only; no CB-23 change. |

Correction to the brief: of the items you listed, only DOW-CONF, VR-SC (and CH) touch CB-23 primaries. WY-D, DMA-D, RSI-D, MACD-D and DON-W do not appear in any CB-23 file.
""")

w("README.md", f"""# 2026-12-06 timing variants (T-slot) — DRAFT PREREG PACKAGE, v2 (trimmed list)
STATUS: drafts only. Nothing locked, hashed into the log, run or filed; no PREREG-LOG row. Rebuilt 2026-12-06 evening by the Crypto Backtester executor. The first set (first-two-rows rule, 42 variants) is saved in `../prereg-bak-20261206-1745-first-two-rows/`.
Source of the cells: `{MAIN}` (sha256 {sha(MAIN)[:16]}…) and its `.covers` sidecar.
Files: DEFINITIONS-T1-T2.md; CELL-TO-PARENT-MAP.md; ELIGIBLE-PARENTS.md (uncovered parents in section C); PREREG-TV-COMMON.md; PREREG-TV-S1S2 / WINTER / FIB / PULSE / EVENT / OTHER / TAPAPER .md; CB23-INTERACTION-NOTES.md; FORMAT-COMPARISON-LINES.md; SHA256SUMS.txt.
Code: `code/gen_v2_drafts.py` (reads the catalog and the two Researcher files; runs nothing). Previous generators are in `code-bak-20261206-1745/`.
""")
print("ok")
