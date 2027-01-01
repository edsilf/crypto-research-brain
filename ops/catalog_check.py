#!/usr/bin/env python3
"""Completeness check for the methods catalog. Prints NOTHING when clean (exit 0).
When it finds gaps it prints them, appends them to ALERTS.md with a timestamp (once per gap text), exit 1.

Checks
  1. Coverage: every study folder under backtests/ (and paper-fleet/, backtests/preregs/*, paper-fleet/preregistration/*),
     every PREREG-LOG set/path, every references/*prereg* file and every raw/research/<dir> that holds a prereg file
     must be covered by a catalog row (study_paths / trail_files in methods-catalog.csv).
  2. Entries: every row's method file exists; every file it lists exists; globs match; catalog columns resolve;
     every methods/*.md has a row; every ID is in the METHODS-CATALOG.md index; the CSV is newer than the entries/config.
  4. Repeat-mistake checks (ops/repeat_checks.py): R-LAG (stale or nested status lag), R-TRADE (per-trade output), R-PYC (__pycache__ before train), R-RESEARCH (references/*.md naming a method must be linked from that method page).
  3. Status lag: a row marked running/queued whose study folder already has results.md (unless the row says NOT MEASURED / not run);
     a row marked tested with a study folder that holds no results file.

Run:  python3 <brain-root>/ops/catalog_check.py            (appends gaps to ALERTS.md)
      python3 <brain-root>/ops/catalog_check.py --dry-run  (prints gaps, writes nothing)
Never edits anything under backtests/. Fix a gap by editing ops/methods_entries.json / ops/methods_config.py, then run ops/methods_build.py.
"""
import os, re, sys, csv, glob, time, fnmatch, argparse
sys.dont_write_bytecode = True  # 2026-12-09: never leave __pycache__ behind (ops/ or backtests/_harness via imports)

BRAIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BRAIN, "ops"))
P = lambda *a: os.path.join(BRAIN, *a)

def load():
    rows = list(csv.DictReader(open(P("methods-catalog.csv"), newline="")))
    return rows

def split(s): return [x for x in (s or "").split(";") if x]

def covered_dir(d, paths):
    d = d.rstrip("/")
    for sp in paths:
        sp = sp.rstrip("/")
        if any(ch in sp for ch in "*?["):
            if fnmatch.fnmatch(d, sp) or fnmatch.fnmatch(d + "/x", sp): return True
            continue
        if sp == d or sp.startswith(d + "/") or d.startswith(sp + "/"): return True
    return False

def covered_file(f, paths):
    for sp in paths:
        sp = sp.rstrip("/")
        if sp == f or fnmatch.fnmatch(f, sp) or f.startswith(sp + "/"): return True
    return False

def log_key(pathcol):
    p = re.split(r"[,\s]+", pathcol.strip())[0] if pathcol.strip() else ""
    p = p.strip("`").lstrip("./")
    if not p or p in ("-", "—", "n/a"): return None
    if p.startswith("backtests/"): p = p[len("backtests/"):]
    if p.startswith("preregs/"): return ("file", "backtests/" + p)
    seg = p.split("/")
    if seg[0].startswith(("_", "COST-RULE", "test_plan", "PREREG-LOG", "LEDGER", "workspace")): return None
    if p.startswith(("references/", "quarantine/", "raw/reviews/", "raw/coinmetrics")): return None
    # Team files outside backtests/ (dashboard, ops, etc.) are not a study set.
    if p.startswith(("dashboard/", "ops/", "methods/", "safety/", "strategies/", "reviews/", "memory/", "scripts/", "decisions/")): return None
    if os.path.exists(P(p)) and not os.path.abspath(P(p)).startswith(os.path.abspath(P("backtests")) + os.sep):
        return None
    if p.startswith("raw/research/"):
        if len(seg) > 3: return ("dir", "raw/research/" + seg[2])
        return ("file", p) if "prereg" in p.lower() else None
    if p.startswith("raw/"): return None
    if seg[0] == "lookback-2026" and len(seg) > 1: return ("dir", "backtests/lookback-2026/" + seg[1])
    return ("dir", "backtests/" + seg[0])

def rejoin_pipe_row(c):
    """Tolerant parse for rows whose description or note holds an unescaped pipe (2026-12-07, backtests/mu gap: O3 review row 463 writes E|mu|).
    Only called for rows whose field count is not 5. Uses a 64-hex sha256 field to locate the path column. Returns fixed [_, ts, desc, path, sha, note, _] or None.
    Rows with fewer than 7 fields (rows that end without a trailing pipe) are left as parsed."""
    if len(c) < 7: return None
    for j in range(3, len(c)):
        if re.fullmatch(r"[0-9a-fA-F]{64}", c[j]):
            path = c[j - 1]; ts = c[1]; desc = " | ".join(c[2:j - 1]); note = " | ".join(c[j + 1:-1] if c[-1] == "" else c[j + 1:])
            return ["", ts, desc, path, c[j], note, ""]
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="print gaps; do not write ALERTS.md")
    ap.add_argument("--selftest", action="store_true", help="run the repeat-mistake fixtures (ops/repeat_checks.py) and exit")
    args = ap.parse_args()
    if args.selftest:
        import repeat_checks as RC
        r = list(RC.selftest())
        r.extend(selftest_alerts_dedupe())
        r.extend(selftest_onhold())
        r.extend(selftest_report_only())
        for n, v, d in r: print(f"{v}  {n}")
        return 0 if all(v == "PASS" for _, v, _ in r) else 1
    gaps = []
    G = gaps.append
    for need in ("methods-catalog.csv", "METHODS-CATALOG.md", "ops/methods_entries.json"):
        if not os.path.exists(P(need)):
            G(f"missing {need}; run ops/methods_build.py"); break
    if gaps: return finish(gaps, args)
    rows = load()
    ids = [r["id"] for r in rows]
    spaths = [p for r in rows for p in split(r["study_paths"])]
    tfiles = set(p for r in rows for p in split(r["trail_files"]))
    allcover = list(spaths) + sorted(tfiles)

    # ---- 1. coverage
    units = []
    bt = P("backtests")
    for d in sorted(os.listdir(bt)):
        fp = os.path.join(bt, d)
        if not os.path.isdir(fp) or d.startswith((".", "_")) or d in ("preregs",): continue
        if d == "lookback-2026":
            for sub in sorted(os.listdir(fp)):
                if os.path.isdir(os.path.join(fp, sub)) and sub not in ("data", "state"):
                    units.append(("dir", f"backtests/lookback-2026/{sub}"))
            continue
        units.append(("dir", f"backtests/{d}"))
    for f in sorted(glob.glob(P("backtests", "preregs", "*"))): units.append(("file", os.path.relpath(f, BRAIN)))
    for f in sorted(glob.glob(P("backtests", "paper-fleet", "preregistration", "*.md"))): units.append(("file", os.path.relpath(f, BRAIN)))
    for f in sorted(glob.glob(P("references", "**", "*prereg*"), recursive=True)):
        if os.path.isfile(f) and "backup" not in f.lower(): units.append(("file", os.path.relpath(f, BRAIN)))
    for d in sorted(glob.glob(P("raw", "research", "*", ""))):
        if glob.glob(os.path.join(d, "**", "*[Pp][Rr][Ee][Rr][Ee][Gg]*"), recursive=True):
            units.append(("dir", os.path.relpath(d.rstrip("/"), BRAIN)))
    seen = set()
    for kind, u in units:
        if (kind, u) in seen: continue
        seen.add((kind, u))
        ok = covered_dir(u, spaths) if kind == "dir" else (covered_file(u, spaths) or u in tfiles)
        if not ok and kind == "dir": ok = covered_dir(u, [t for t in tfiles]) and False
        if not ok and onhold_reason(u): continue  # ON HOLD, not a study set (see ONHOLD_EXCLUDE)
        if not ok and report_only_reason(u): continue  # sprint / report-only folder, not a study (see REPORT_ONLY_DIRS)
        if not ok: G(f"no catalog entry covers {kind} {u}")
    # PREREG-LOG set names
    logrows = []
    for line in open(P("backtests", "PREREG-LOG.md"), errors="replace"):
        if re.match(r"\|\s*20\d\d-\d\d-\d\d", line):
            c = [x.strip() for x in line.split("|")]
            ncols = len(c) - (1 if c[0] == "" else 0) - (1 if c[-1] == "" else 0)
            if ncols >= 4:  # require at least 4 data cols (ts, desc, path, sha); skip malformed <=3-col rows (e.g. superseded row 739)
                if not (c[0] == "" and len(c) == 7 and c[-1] == ""):
                    fx = rejoin_pipe_row(c)
                    if fx is not None: c = fx
                logrows.append((c[1], c[2], c[3]))
    bad = set()
    for ts, text, pathcol in logrows:
        k = log_key(pathcol)
        if not k: continue
        kind, u = k
        u = PREREG_LOG_PATH_ALIASES.get(u, u)
        if u.endswith("PREREG-HASH-STATUS.md"): continue  # report-only index file (SA-13), not a study
        if onhold_reason(u): continue  # ON HOLD files are not a study set
        ok = covered_dir(u, spaths) if kind == "dir" else (covered_file(u, spaths) or u in tfiles)
        if not ok: bad.add((kind, u, ts, text[:70]))
    for kind, u, ts, text in sorted(bad):
        if (kind, u) in seen and False: continue
        G(f"PREREG-LOG set not in catalog: {u} (first seen {ts}: {text})")

    # ---- 2. entries
    import methods_build as MB
    mdfiles = set(os.listdir(P("methods"))) if os.path.isdir(P("methods")) else set()
    idx = open(P("METHODS-CATALOG.md"), errors="replace").read()
    if len(set(ids)) != len(ids): G("duplicate IDs in methods-catalog.csv")
    for r in rows:
        i = r["id"]; mf = r.get("method_file", "")
        if not mf or not os.path.isfile(P(mf)): G(f"{i} {r['name']}: method file missing ({mf or 'no method_file column'})")
        if mf and os.path.basename(mf) not in idx: G(f"{i}: not linked from the METHODS-CATALOG.md index")
        for t in split(r["trail_files"]):
            if not os.path.exists(P(t)): G(f"{i}: listed trail file missing: {t}")
        for sp in split(r["study_paths"]):
            if any(ch in sp for ch in "*?["):
                if not glob.glob(P(sp)): G(f"{i}: study glob matches nothing: {sp}")
            elif not os.path.exists(P(sp)): G(f"{i}: study path missing: {sp}")
        folders = [p for p in split(r["study_paths"]) if os.path.isdir(P(p))]
        for col in ("prereg_path", "results_path", "charts_path", "research_path"):
            _, miss = MB.resolve_tokens(r.get(col, ""), folders)
            for m in miss: G(f"{i}: {col} lists a file that is not on disk: {m}")
    rowfiles = {os.path.basename(r["method_file"]) for r in rows if r.get("method_file")}
    for f in sorted(mdfiles):
        if f.endswith(".md") and f not in rowfiles: G(f"methods/{f} has no row in methods-catalog.csv")
    for f in ("ops/methods_entries.json", "ops/methods_config.py"):
        if os.path.getmtime(P(f)) > os.path.getmtime(P("methods-catalog.csv")) + 1:
            G(f"{f} is newer than methods-catalog.csv; run python3 ops/methods_build.py")

    # ---- 3. status lag
    for r in rows:
        i, st, out = r["id"], r["status"].lower(), (r.get("outcome") or "").lower()
        folders = [p for p in split(r["study_paths"]) if os.path.isdir(P(p)) and p.startswith("backtests/") and "paper-fleet" not in p]
        has_md = [p for p in folders if os.path.exists(P(p, "results.md"))]
        if st in ("running", "queued") and has_md and not re.search(r"not measured|not run|not yet run", out):
            G(f"status lags results: {i} {r['name']} is '{st}' but {has_md[0]}/results.md exists")
        if st == "tested" and folders:
            has_any = any(glob.glob(P(p, "results*")) or glob.glob(P(p, "*SUMMARY*")) or glob.glob(P(p, "*results*")) for p in folders)
            if not has_any: G(f"status lags results: {i} {r['name']} is 'tested' but no results file exists in {folders[0]}")
    # ---- 4. repeat-mistake checks (Lead Technician 2026-12-06; ops/repeat_checks.py, ops/REPEAT-MISTAKES.md)
    import repeat_checks as RC
    for g in RC.run(BRAIN):
        if g not in gaps: G(g)
    return finish(gaps, args)



# 2026-12-08 (Lead Technician): unreviewed, ON HOLD logger files (Lead Brain hold, Overseer 3 SPLIT review 55e69e20).
# They are not a study set and must never be required to have a catalog entry, and never scheduled.
ONHOLD_EXCLUDE = {
    "scripts/predmarkets/pm_us_snapshot_v2.py": "v2 logger, unreviewed, ON HOLD (scripts/predmarkets/V2-ONHOLD.md)",
    "forward/predmarkets/dry-run-not-counted": "dry-run folders, not counted, ON HOLD (forward/predmarkets/dry-run-not-counted/ONHOLD.md)",
}
ONHOLD_MARKERS = ("ONHOLD.md", "V2-ONHOLD.md")

def onhold_reason(u, root=None):
    """Reason string when path u (relative to the brain) is an ON HOLD file or sits in a folder with an ONHOLD marker; else None."""
    u = (u or "").strip().strip("`").lstrip("./").rstrip("/")
    for k, why in ONHOLD_EXCLUDE.items():
        if u == k or u.startswith(k + "/"): return why
    root = root or BRAIN
    d = os.path.join(root, u)
    d = d if os.path.isdir(d) else os.path.dirname(d)
    rootn = os.path.normpath(root)
    while d and os.path.normpath(d).startswith(rootn) and os.path.normpath(d) != rootn:
        for m in ONHOLD_MARKERS:
            if os.path.isfile(os.path.join(d, m)): return f"folder has {m} (ON HOLD)"
        d = os.path.dirname(d)
    return None

# 2026-12-09 (Lead Technician, TECH-FIX-QUEUE item 7): sprint / report-only folders under backtests/ hold eligibility
# lists and job tables, not a study, so they never need a catalog entry. EXPLICIT list only (no wildcard), so real
# studies stay strictly checked; add a new sprint folder here by name when one is created.

# 2026-12-11 (Lead Researcher, Lead Brain 8:10 AM check-in): explicit alias for add-only PREREG-LOG row 604
# typo path ("backup-phi-timing/CANDIDATE-SHAS.sha256"), corrected by O3 add-only row 635 to
# backtests/2026-12-08-backup-phi-timing/CANDIDATE-SHAS.sha256 (M-0173).
PREREG_LOG_PATH_ALIASES = {
    "backtests/backup-phi-timing": "backtests/2026-12-08-backup-phi-timing",
}

REPORT_ONLY_DIRS = {
    "backtests/SPRINT-2026-12-09": "sprint report-only folder (ELIGIBILITY.md, jobs.csv); not a study",
}

def report_only_reason(u):
    u = (u or "").strip().strip("`").lstrip("./").rstrip("/")
    for k, why in REPORT_ONLY_DIRS.items():
        if u == k or u.startswith(k + "/"): return why
    return None

def selftest_report_only():
    rows = []
    r1 = report_only_reason("backtests/SPRINT-2026-12-09")
    rows.append(("report-only: listed sprint folder is skipped", "PASS" if r1 and "report-only" in r1 else "FAIL", repr(r1)))
    r2 = report_only_reason("backtests/SPRINT-2026-12-09/jobs.csv")
    rows.append(("report-only: file inside the sprint folder is skipped", "PASS" if r2 else "FAIL", repr(r2)))
    r3 = report_only_reason("backtests/2026-12-08-btc-drawdown-dca")
    rows.append(("report-only: real study folder is NOT skipped", "PASS" if r3 is None else "FAIL", repr(r3)))
    r4 = report_only_reason("backtests/SPRINT-2026-12-10")
    rows.append(("report-only: unlisted sprint-looking folder is NOT skipped (explicit list)", "PASS" if r4 is None else "FAIL", repr(r4)))
    r5 = report_only_reason("backtests/SPRINT-2026-12-09-extra")
    rows.append(("report-only: prefix lookalike is NOT skipped", "PASS" if r5 is None else "FAIL", repr(r5)))
    return rows

def selftest_onhold():
    import tempfile
    rows = []
    t = tempfile.mkdtemp(prefix="onhold-")
    os.makedirs(os.path.join(t, "scripts/predmarkets"), exist_ok=True)
    os.makedirs(os.path.join(t, "forward/x/dry"), exist_ok=True)
    open(os.path.join(t, "forward/x/ONHOLD.md"), "w").write("on hold")
    os.makedirs(os.path.join(t, "backtests/live-study"), exist_ok=True)
    r1 = onhold_reason("scripts/predmarkets/pm_us_snapshot_v2.py", t)
    rows.append(("onhold: listed v2 logger is excluded with a reason", "PASS" if r1 and "ON HOLD" in r1 else "FAIL", repr(r1)))
    r2 = onhold_reason("forward/x/dry", t)
    rows.append(("onhold: folder under an ONHOLD.md marker is excluded", "PASS" if r2 and "ONHOLD.md" in r2 else "FAIL", repr(r2)))
    r3 = onhold_reason("backtests/live-study", t)
    rows.append(("onhold: ordinary study is not excluded", "PASS" if r3 is None else "FAIL", repr(r3)))
    try:
        import methods_build as MB
        k1 = MB.log_row_kind("btc-x M-ID NOTE (add-only, REPORT ONLY, NOT a key, NOT a CODE LOCK): ...")
        k2 = MB.log_row_kind("btc-x CODE LOCK (BACKTEST ONLY, NOT RUN)")
        k3 = MB.log_row_kind("phi-y PENDING KEYS (V1 ...; NOT FROZEN, NOT a key, NOT a CODE LOCK)")
        rows.append(("builder: report-only row is not labelled CODE LOCK", "PASS" if k1 == "PREREG-LOG: note (report only)" else "FAIL", k1))
        rows.append(("builder: real CODE LOCK row still labelled CODE LOCK", "PASS" if k2 == "PREREG-LOG: CODE LOCK" else "FAIL", k2))
        rows.append(("builder: pending-keys row labelled not frozen", "PASS" if k3.startswith("PREREG-LOG: pending keys") else "FAIL", k3))
    except Exception as ex:
        rows.append(("builder: log_row_kind import", "FAIL", repr(ex)))
    return rows

def alerts_existing_text():
    """ALERTS.md plus any ALERTS-archive-*.md in the brain root, for dedupe after an archive move."""
    chunks = []
    p = P("ALERTS.md")
    if os.path.exists(p):
        chunks.append(open(p, errors="replace").read())
    root = BRAIN
    if os.path.isdir(root):
        for name in sorted(os.listdir(root)):
            if name.startswith("ALERTS-archive-") and name.endswith(".md"):
                chunks.append(open(os.path.join(root, name), errors="replace").read())
    return "\n".join(chunks)

def alerts_to_append(existing, gaps, ts, tag="Catalog checker"):
    """Lines to append to ALERTS.md. Skip a gap whose body, or the exact line, is already in the file."""
    acc = existing or ""
    out = []
    for g in gaps:
        line = f"- {ts} [{tag}] {g}"
        if g in acc or line in acc:
            continue
        out.append(line)
        acc = acc + ("\n" if acc and not acc.endswith("\n") else "") + line + "\n"
    return out

def dedupe_exact_lines(lines):
    """Keep the first occurrence of each exact non-blank line; leave blank lines and headings as they are."""
    seen = set()
    out = []
    for line in lines:
        if line.strip():
            if line in seen:
                continue
            seen.add(line)
        out.append(line)
    return out

def selftest_alerts_dedupe():
    """Fixtures for the ALERTS skip/dedupe helpers. Returns (name, PASS/FAIL, detail) rows."""
    rows = []
    ts = "2026-12-06 16:00:00 MST"
    g = "R-RESEARCH references/example.md names M-0001 but methods/M-0001.md does not link it"
    # skip when the gap body is already in ALERTS.md
    existing = f"- 2026-12-06 15:00:00 MST [Catalog checker] {g}\n"
    got = alerts_to_append(existing, [g], ts)
    rows.append(("alerts skip when gap text already present", "PASS" if got == [] else "FAIL", repr(got)))
    # append when the file does not yet have this gap
    got = alerts_to_append("", [g], ts)
    expect = [f"- {ts} [Catalog checker] {g}"]
    rows.append(("alerts append new gap once", "PASS" if got == expect else "FAIL", repr(got)))
    # two identical gaps in one run: only one line
    got = alerts_to_append("", [g, g], ts)
    rows.append(("alerts skip duplicate gap in same batch", "PASS" if got == expect else "FAIL", repr(got)))
    # exact-line dedupe keeps first, preserves order, leaves blanks
    raw = ["# Alerts", "", "- same", "- other", "- same", "", "- last"]
    want = ["# Alerts", "", "- same", "- other", "", "- last"]
    got = dedupe_exact_lines(raw)
    rows.append(("ALERTS exact-line dedupe keeps first, leaves blanks", "PASS" if got == want else "FAIL", repr(got)))
    return rows

def finish(gaps, args):
    if not gaps: return 0
    ts = time.strftime("%Y-%m-%d %H:%M:%S %Z")
    for g in gaps: print(g)
    if not args.dry_run:
        existing = alerts_existing_text()
        new = alerts_to_append(existing, gaps, ts)
        if new:
            with open(P("ALERTS.md"), "a") as fh:
                if existing and not existing.endswith("\n"): fh.write("\n")
                fh.write("\n".join(new) + "\n")
    return 1

if __name__ == "__main__":
    sys.exit(main())
