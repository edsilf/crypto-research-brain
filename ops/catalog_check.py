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

BRAIN = "<brain-root>"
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

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="print gaps; do not write ALERTS.md")
    ap.add_argument("--selftest", action="store_true", help="run the repeat-mistake fixtures (ops/repeat_checks.py) and exit")
    args = ap.parse_args()
    if args.selftest:
        import repeat_checks as RC
        r = list(RC.selftest())
        r.extend(selftest_alerts_dedupe())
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
        if not ok: G(f"no catalog entry covers {kind} {u}")
    # PREREG-LOG set names
    logrows = []
    for line in open(P("backtests", "PREREG-LOG.md"), errors="replace"):
        if re.match(r"\|\s*20\d\d-\d\d-\d\d", line):
            c = [x.strip() for x in line.split("|")]
            if len(c) >= 5: logrows.append((c[1], c[2], c[3]))
    bad = set()
    for ts, text, pathcol in logrows:
        k = log_key(pathcol)
        if not k: continue
        kind, u = k
        if u.endswith("PREREG-HASH-STATUS.md"): continue  # report-only index file (SA-13), not a study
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
