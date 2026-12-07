#!/usr/bin/env python3
"""Repeat-mistake checks (Lead Technician, 2026-12-06). Add-only module wired into ops/catalog_check.py.
Each check takes a brain root so tests can point it at a fixture. Each message names the violated rule and the location.
Never edits anything under backtests/. Rules:
  R-LAG   catalog status must not trail the real run state (stale 'not run yet' claim, or results nested in a per-variant folder).
  R-TRADE every backtest study that has results must save per-trade output (RULES.md line 170, the Owner’s standing rule 2026-12-05 12:54 MST).
          Legacy studies are listed in ops/per_trade_legacy.txt (add-only list); anything not listed must comply.
  R-PYC   no __pycache__ under a study's code/ before train/holdout (pre-train state: no results-holdout.json and no results.md);
          also no __pycache__ or *.pyc under backtests/_harness (clean with: python3 ops/pretrain_clean.py --include-harness).
  R-RESEARCH a references/*.md file that names an M-#### (or an *-errata.md beside such a file) must be linked from that method's catalog page.
          IDs that appear only in a skip/coverage list ("were skipped", "next block starts at", "Covers M-x to M-y" pointer in SOURCES.md) are allowed to stay unlinked.
          Manual extras: ops/research_link_exclusions.txt.
Run alone:  python3 ops/repeat_checks.py [--selftest]
"""
import os, re, csv, sys, glob, shutil, tempfile

RES = re.compile(r'^(results\.md|results\.json|results-train\.json|results-holdout\.json)$')
TR = re.compile(r'(?i)^(per[-_]?trade|trades|per[-_]?buys?|trade[-_]?log|all[-_]?trades)[^/]*\.(csv|parquet|jsonl?|tsv)$')
SKIP = ('code', 'data', 'data-binance', 'selftest', 'data-snapshot', 'logs', 'charts', 'report')
STALE = re.compile(r'not run yet|not yet run|no results file yet|not run\b', re.I)
MEASURED = re.compile(r'not measured', re.I)

def _walk(d, maxd, skip=SKIP):
    for r, ds, fs in os.walk(d):
        depth = r[len(d):].count(os.sep)
        ds[:] = [x for x in ds if x not in skip and not x.startswith('__') and depth < maxd]
        yield r, fs

def _split(s): return [x for x in (s or "").split(";") if x]

def studies(root):
    B = os.path.join(root, "backtests")
    out = []
    if not os.path.isdir(B): return out
    for d in sorted(os.listdir(B)):
        p = os.path.join(B, d)
        if not os.path.isdir(p) or d.startswith((".", "_")) or d in ("preregs", "paper-fleet"): continue
        if d == "lookback-2026":
            out += [os.path.join(p, s) for s in sorted(os.listdir(p))
                    if os.path.isdir(os.path.join(p, s)) and s not in ("data", "state")]
            continue
        out.append(p)
    return out

def has_results(u): return any(RES.match(f) for r, fs in _walk(u, 3) for f in fs)

# ---------- R-LAG ----------
def status_lag(root):
    """Extra cases the older catalog_check item 3 missed: (a) row says queued/running with a stale 'not run yet' claim while
    <study>/results.md exists; (b) per-variant results (study/results/<ALIAS>/results.md, e.g. SA) exist for a row whose alias is that folder."""
    gaps = []
    f = os.path.join(root, "methods-catalog.csv")
    if not os.path.exists(f): return gaps
    for r in csv.DictReader(open(f, newline="")):
        st = r["status"].lower()
        if st not in ("running", "queued"): continue
        out = (r.get("outcome") or "")
        folders = [p for p in _split(r["study_paths"]) if os.path.isdir(os.path.join(root, p))
                   and p.startswith("backtests/") and "paper-fleet" not in p]
        aliases = [a.strip() for a in re.split(r"[;,]", r.get("aliases") or "") if a.strip()]
        for p in folders:
            top = os.path.join(root, p, "results.md")
            if os.path.exists(top) and STALE.search(out) and not MEASURED.search(out):
                gaps.append(f"R-LAG status lags results: {r['id']} {r['name']} is '{st}' and its outcome says not run, "
                            f"but {p}/results.md exists")
                break
            sub = os.path.join(root, p, "results")
            if os.path.isdir(sub):
                for d in sorted(os.listdir(sub)):
                    if os.path.exists(os.path.join(sub, d, "results.md")) and \
                       any(a == d or a.startswith(d + "-") for a in aliases):
                        gaps.append(f"R-LAG status lags results: {r['id']} {r['name']} is '{st}' but {p}/results/{d}/results.md exists")
                        break
    return gaps

# ---------- R-TRADE ----------
def per_trade(root):
    gaps = []
    legacy = set()
    lf = os.path.join(root, "ops", "per_trade_legacy.txt")
    if os.path.exists(lf):
        legacy = {l.split("#")[0].strip() for l in open(lf) if l.split("#")[0].strip()}
    B = os.path.join(root, "backtests")
    for u in studies(root):
        rel = os.path.relpath(u, B)
        if rel in legacy or not has_results(u): continue
        if not any(TR.match(f) for r, fs in _walk(u, 4) for f in fs):
            gaps.append(f"R-TRADE no per-trade output: backtests/{rel} has results but no per-trade/trades/per-buy file "
                        f"(RULES.md line 170; legacy list ops/per_trade_legacy.txt)")
    return gaps

# ---------- R-PYC ----------
def pycache(root):
    gaps = []
    B = os.path.join(root, "backtests")
    for u in studies(root):
        code = os.path.join(u, "code")
        if not os.path.isdir(code): continue
        done = any(f in ("results-holdout.json", "results.md") for r, fs in _walk(u, 3) for f in fs)
        if done: continue
        for r, ds, fs in os.walk(code):
            if "__pycache__" in ds:
                gaps.append(f"R-PYC __pycache__ before train: {os.path.relpath(os.path.join(r, '__pycache__'), root)} "
                            f"(run: python3 ops/pretrain_clean.py {os.path.relpath(u, B)})")
    h = os.path.join(B, "_harness")
    if os.path.isdir(h):
        hint = "(run: python3 ops/pretrain_clean.py --include-harness)"
        for r, ds, fs in os.walk(h):
            if "__pycache__" in ds:
                gaps.append(f"R-PYC __pycache__ under harness: {os.path.relpath(os.path.join(r, '__pycache__'), root)} "
                            f"{hint}")
            for f in fs:
                if f.endswith(".pyc") and os.path.basename(r) != "__pycache__":
                    gaps.append(f"R-PYC .pyc under harness: {os.path.relpath(os.path.join(r, f), root)} {hint}")
    return gaps

# ---------- R-RESEARCH ----------
ID_RE = re.compile(r"\bM-(\d{4})\b")
RANGE_RE = re.compile(r"\bM-(\d{4})\s+to\s+M-(\d{4})\b")
SKIP_RE = re.compile(
    r"were skipped|was skipped|skipped by rule|"
    r"onward not started|not started|"
    r"Next block starts at|"
    r"was not opened|not opened in this job|"
    r"queued \(not tested\)",
    re.I,
)
# Pointer inventory in SOURCES.md (or similar): "Covers M-0001 to M-0008..." after a sha/sidecar line.
POINTER_RE = re.compile(r"\bCovers M-\d{4}\b")

def _ids_in(text):
    ids = set()
    for a, b in RANGE_RE.findall(text):
        for n in range(int(a), int(b) + 1):
            ids.add(f"M-{n:04d}")
    for m in ID_RE.findall(text):
        ids.add(f"M-{m}")
    return ids

def _manual_exclusions(root):
    out = set()  # (relpath, id)
    f = os.path.join(root, "ops", "research_link_exclusions.txt")
    if not os.path.exists(f):
        return out
    for line in open(f):
        raw = line.split("#")[0].strip()
        if not raw:
            continue
        parts = raw.split()
        if len(parts) >= 2:
            out.add((parts[0], parts[1]))
    return out

NEXT_RE = re.compile(r"Next block starts at\s+(M-\d{4})", re.I)
HEADING_ID = True  # subject heading = markdown heading with exactly one M-#### and no range

def discussed_ids(path):
    """Return (discussed, excluded) M-#### sets for one references file."""
    discussed, skipped, headings = set(), set(), set()
    for line in open(path, errors="replace"):
        if line.lstrip().startswith("#") and not RANGE_RE.search(line):
            hid = _ids_in(line)
            if len(hid) == 1:
                headings |= hid
        for sent in re.split(r"(?<=[.;])\s+", line):
            ids = _ids_in(sent)
            if not ids:
                continue
            nxt = NEXT_RE.search(sent)
            if nxt:
                skipped.add(nxt.group(1))
            elif SKIP_RE.search(sent):
                skipped |= ids
            elif POINTER_RE.search(sent):
                pass  # index pointer, not a discussion in this file
            else:
                discussed |= ids
    # A skip mention wins over a title-range that happens to include the same ID
    # (e.g. "block 1 (M-0001 to M-0018)" plus "M-0009 and M-0010 were skipped"),
    # but a dedicated heading (### M-0039 ...) always counts as discussed.
    skipped -= headings
    return (discussed - skipped) | headings, skipped

def research_coverage(root, path):
    """IDs a references/*.md file should be linked from, plus exclusions."""
    discussed, excluded = discussed_ids(path)
    rel = path
    if rel.startswith(root.rstrip("/") + "/"):
        rel = os.path.relpath(path, root)
    base = os.path.basename(path)
    if base.endswith("-errata.md"):
        sib = os.path.join(os.path.dirname(path), base[:-len("-errata.md")] + ".md")
        if os.path.exists(sib):
            d2, e2 = discussed_ids(sib)
            discussed |= d2
            excluded |= e2
    for frel, mid in _manual_exclusions(root):
        if frel in (rel, base, path) or os.path.normpath(frel) == os.path.normpath(rel):
            if mid in discussed:
                discussed.discard(mid)
            excluded.add(mid)
    return discussed, excluded

def method_page(root, mid):
    hits = sorted(glob.glob(os.path.join(root, "methods", mid + "-*.md")))
    return hits[0] if hits else None

def research_link(root):
    """Flag a references/*.md that names (or, as errata, inherits) an M-#### whose method page does not link it."""
    gaps = []
    ref = os.path.join(root, "references")
    if not os.path.isdir(ref):
        return gaps
    for f in sorted(glob.glob(os.path.join(ref, "*.md"))):
        rel = os.path.relpath(f, root)
        discussed, _ = research_coverage(root, f)
        for mid in sorted(discussed):
            page = method_page(root, mid)
            if not page:
                continue
            text = open(page, errors="replace").read()
            # Require the path references/<file> (not a bare basename, which also matches DATA-SOURCES.md).
            if rel not in text:
                gaps.append(f"R-RESEARCH {rel} names {mid} but {os.path.relpath(page, root)} does not link it")
    return gaps



def blocks(root):
    """R-BLOCKS (audit SA-03/04/05): tested method pages must carry the three added blocks
    (five-venue fee ranking, $1,000 what-if with a 2.5-year column, Rising/Sideways/Falling split).
    A block counts when it shows data, a supplied file, or a stated 'not applicable / not measured' reason;
    NOT YET SUPPLIED or a missing section is a gap. One line per block kind."""
    import method_extras as MX
    labels = {"venues": "five-venue fee ranking", "whatif": "what-if $1,000 (1 / 2.5 / 5 / 10 years)", "regimes": "Rising / Sideways / Falling split"}
    pages = sorted(glob.glob(os.path.join(root, "methods", "M-*.md")))
    bad = {k: [] for k in labels}; n = 0
    for f in pages:
        try: txt = open(f, errors="replace").read()
        except OSError: continue
        if not re.search(r"Status: \*\*tested\*\*", txt[:600]): continue
        n += 1
        mid = re.match(r"M-\d{4}", os.path.basename(f)).group(0)
        for k, v in MX.page_block_states(txt).items():
            if v != "ok": bad[k].append(mid)
    out = []
    for k, ids in bad.items():
        if ids:
            more = f", +{len(ids) - 8} more" if len(ids) > 8 else ""
            out.append(f"R-BLOCKS {labels[k]}: {len(ids)} of {n} tested method pages have no block or show NOT YET SUPPLIED (first: {', '.join(ids[:8])}{more}; Backtester data needed, see ops/method_blocks/README.md)")
    return out

def run(root="<brain-root>"):
    return status_lag(root) + per_trade(root) + pycache(root) + research_link(root) + blocks(root)

# ---------- fixtures ----------
def _mk(root, path, text="x"):
    p = os.path.join(root, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(text)

def selftest():
    res = []
    def case(name, got, expect_fail, tag):
        fail = any(g.startswith(tag) for g in got)
        res.append((name, "PASS" if fail == expect_fail else "FAIL", "; ".join(got)[:160] or "clean"))
    t = tempfile.mkdtemp(prefix="repeat-fix-")
    try:
        # R-LAG
        hdr = "id,name,aliases,status,outcome,study_paths\n"
        def cat(rows): open(os.path.join(t, "methods-catalog.csv"), "w").write(hdr + rows)
        _mk(t, "backtests/s-done/results.md"); _mk(t, "backtests/s-set/results/SA/results.md")
        _mk(t, "backtests/s-set/results/FC/.keep")
        cat("M-1,stale,X-1,queued,Not run yet. PREREG locked,backtests/s-done\n"); case("lag: queued + 'Not run yet' + results.md (original)", status_lag(t), True, "R-LAG")
        cat("M-1,fixed,X-1,tested,Done,backtests/s-done\n"); case("lag: fixed row tested", status_lag(t), False, "R-LAG")
        cat("M-2,notmeasured,X-1,queued,NOT MEASURED in this run,backtests/s-done\n"); case("lag: allowed 'NOT MEASURED' in a run set", status_lag(t), False, "R-LAG")
        cat("M-3,sa,SA-S1; SA-V1,queued,No results file yet,backtests/s-set\n"); case("lag: nested results/SA/results.md for alias SA (original)", status_lag(t), True, "R-LAG")
        cat("M-4,fc,FC-SIGN,queued,No results file yet,backtests/s-set\n"); case("lag: allowed FC still pending beside finished SA", status_lag(t), False, "R-LAG")
        shutil.rmtree(os.path.join(t, "backtests")); os.remove(os.path.join(t, "methods-catalog.csv"))
        # R-TRADE
        _mk(t, "backtests/new-run/results.md"); case("trade: results, no per-trade file (original)", per_trade(t), True, "R-TRADE")
        _mk(t, "backtests/new-run/results/per-trade-train.csv"); case("trade: per-trade file added (fix)", per_trade(t), False, "R-TRADE")
        _mk(t, "backtests/buys/results.json"); _mk(t, "backtests/buys/results/per-buy-block_A.csv"); case("trade: allowed DCA per-buy file", [g for g in per_trade(t) if "buys" in g], False, "R-TRADE")
        _mk(t, "backtests/old-run/results.md"); _mk(t, "ops/per_trade_legacy.txt", "old-run  # legacy\n"); case("trade: allowed legacy-listed study", [g for g in per_trade(t) if "old-run" in g], False, "R-TRADE")
        _mk(t, "backtests/no-results/code/a.py"); case("trade: allowed study with no results yet", [g for g in per_trade(t) if "no-results" in g], False, "R-TRADE")
        shutil.rmtree(os.path.join(t, "backtests")); shutil.rmtree(os.path.join(t, "ops"))
        # R-PYC
        _mk(t, "backtests/pre/code/a.py"); _mk(t, "backtests/pre/code/__pycache__/a.pyc"); case("pycache: before train (original)", pycache(t), True, "R-PYC")
        _mk(t, "backtests/pre/code/r2/__pycache__/b.pyc"); case("pycache: nested code/r2 also found", [g for g in pycache(t) if "r2" in g], True, "R-PYC")
        shutil.rmtree(os.path.join(t, "backtests/pre/code/__pycache__")); shutil.rmtree(os.path.join(t, "backtests/pre/code/r2/__pycache__")); case("pycache: removed (fix)", pycache(t), False, "R-PYC")
        _mk(t, "backtests/fin/code/__pycache__/a.pyc"); _mk(t, "backtests/fin/results.md"); case("pycache: allowed in a finished study", [g for g in pycache(t) if "fin" in g], False, "R-PYC")
        _mk(t, "backtests/pre/__pycache__/x.pyc"); case("pycache: allowed outside code/", [g for g in pycache(t) if "pre/__pycache__" in g], False, "R-PYC")
        _mk(t, "backtests/_harness/hx_core.py"); _mk(t, "backtests/_harness/__pycache__/hx_core.cpython-313.pyc"); case("pycache: harness __pycache__ is flagged", [g for g in pycache(t) if "_harness" in g], True, "R-PYC")
        shutil.rmtree(os.path.join(t, "backtests/_harness/__pycache__")); _mk(t, "backtests/_harness/tests/loose.pyc"); case("pycache: harness loose .pyc is flagged", [g for g in pycache(t) if "loose.pyc" in g], True, "R-PYC")
        os.remove(os.path.join(t, "backtests/_harness/tests/loose.pyc")); case("pycache: harness clean after removal", [g for g in pycache(t) if "_harness" in g], False, "R-PYC")
        shutil.rmtree(os.path.join(t, "backtests"))
        # R-RESEARCH
        _mk(t, "references/2026-12-06-block1.md", "### M-0001 Monthly on the 1st\nA real section.\n")
        _mk(t, "methods/M-0001-monthly.md", "# M-0001\nno research link yet\n")
        case("research: file names M-0001, page has no link (original)", research_link(t), True, "R-RESEARCH")
        _mk(t, "methods/M-0001-monthly.md", "# M-0001\nSee `references/2026-12-06-block1.md`\n")
        case("research: page links the file (fix)", research_link(t), False, "R-RESEARCH")
        _mk(t, "references/2026-12-06-block1.md",
            "### M-0001 Monthly\nA real section.\n"
            "M-0009 and M-0010 are queued (not tested) and were skipped; M-0019 onward not started.\n")
        _mk(t, "methods/M-0009-cycle.md", "# M-0009\nno link\n")
        case("research: allowed ID only in a were-skipped list",
             [g for g in research_link(t) if "M-0009" in g], False, "R-RESEARCH")
        _mk(t, "references/2026-12-06-block1-errata.md", "# errata, no IDs\n")
        # page links block1 but not errata
        _mk(t, "methods/M-0001-monthly.md", "# M-0001\nSee `references/2026-12-06-block1.md`\n")
        case("research: errata inherits coverage, page missing errata link (original)",
             [g for g in research_link(t) if "errata" in g], True, "R-RESEARCH")
        _mk(t, "methods/M-0001-monthly.md",
            "# M-0001\nSee `references/2026-12-06-block1.md` and `references/2026-12-06-block1-errata.md`\n")
        case("research: errata linked (fix)", [g for g in research_link(t) if "errata" in g], False, "R-RESEARCH")
        _mk(t, "references/SOURCES.md",
            "Appended because this file is add-only. sha256 `abc`. Covers M-0001 to M-0008 and M-0123.\n")
        case("research: allowed Covers-range pointer in SOURCES.md",
             [g for g in research_link(t) if "SOURCES" in g], False, "R-RESEARCH")
        _mk(t, "references/2026-12-07-block3.md", "### M-0040 Pulse volume spike\nA future file.\n")
        _mk(t, "methods/M-0040-pulse.md", "# M-0040\nno link yet\n")
        case("research: future block 3 file is flagged until linked",
             [g for g in research_link(t) if "block3" in g], True, "R-RESEARCH")
        _mk(t, "references/2026-12-06-block2.md",
            "### M-0022 Turns\nA real section.\nThe team's older DCA test M-0010 already used Fibonacci day counts.\n")
        _mk(t, "methods/M-0022-turns.md", "# M-0022\nSee `references/2026-12-06-block2.md`\n")
        _mk(t, "methods/M-0010-fib.md", "# M-0010\nno link\n")
        _mk(t, "ops/research_link_exclusions.txt",
            "references/2026-12-06-block2.md  M-0010  # brief cross-reference\n")
        case("research: allowed manual exclusion of a brief cross-reference",
             [g for g in research_link(t) if "M-0010" in g], False, "R-RESEARCH")
    finally:
        shutil.rmtree(t, ignore_errors=True)
    # ---- R-BLOCKS (audit SA-03/04/05)
    import method_extras as MX
    t2 = tempfile.mkdtemp(prefix="rc-blocks-")
    try:
        hd = lambda k: "## " + MX.HEADINGS[k] + "\n\n"
        head = lambda st: "# M-0001 x\n\n[back](../METHODS-CATALOG.md) \u00b7 Category: **c** \u00b7 Status: **" + st + "**\n\n"
        _mk(t2, "methods/M-0001-orig.md", head("tested") + "## Results at a glance\n\nnothing\n")
        case("blocks: tested page with no blocks (original)", blocks(t2), True, "R-BLOCKS")
        ph = MX.PLACEHOLDER
        _mk(t2, "methods/M-0001-orig.md", head("tested") + hd("venues") + "**" + ph + ".** x\n\n" + hd("whatif") + "**" + ph + ".** x\n\n" + hd("regimes") + "**" + ph + ".** x\n")
        case("blocks: placeholder blocks are flagged (original)", blocks(t2), True, "R-BLOCKS")
        _mk(t2, "methods/M-0001-orig.md", head("tested") + hd("venues") + "| rank | venue |\n|---|---|\n| 1 | A |\n\n" + hd("whatif") + "| 1 year | 2.5 years |\n|---|---|\n| $1 | $2 |\n\n" + hd("regimes") + "Rising / Sideways / Falling table\n")
        case("blocks: data present (fix)", blocks(t2), False, "R-BLOCKS")
        _mk(t2, "methods/M-0001-orig.md", head("tested") + hd("venues") + "Not measured: no trades.\n\n" + hd("whatif") + "NOT APPLICABLE because it is a veto study.\n\n" + hd("regimes") + "Per-trade data not kept, so no split.\n")
        case("blocks: allowed stated not-applicable reasons", blocks(t2), False, "R-BLOCKS")
        _mk(t2, "methods/M-0001-orig.md", head("descriptive only") + "nothing\n")
        case("blocks: allowed descriptive-only page without blocks", blocks(t2), False, "R-BLOCKS")
        # supplied file renders instead of the placeholder (builder side)
        _mk(t2, "ops/method_blocks/M-0007.whatif.md", "| 1 year | 2.5 years |\n|---|---|\n| $9 | $8 |\n")
        old_P, old_c = MX.P, dict(MX._cache)
        try:
            MX.P = lambda *a: os.path.join(t2, *a); MX._cache.clear()
            st, body = MX.whatif_block({"id": "M-0007", "status": "tested"}, {"folders": []})
            res.append(("blocks: supplied what-if file is shown (builder)", "PASS" if st == "supplied" and any("$8" in x for x in body) else "FAIL", st))
            st, body = MX.whatif_block({"id": "M-0008", "status": "tested"}, {"folders": []})
            res.append(("blocks: no data and no file gives the placeholder (builder)", "PASS" if st == "placeholder" and MX.PLACEHOLDER in "\n".join(body) else "FAIL", st))
        finally:
            MX.P = old_P; MX._cache.clear(); MX._cache.update(old_c)
    finally:
        shutil.rmtree(t2, ignore_errors=True)
    return res

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        r = selftest()
        for n, v, d in r: print(f"{v}  {n}   [{d}]")
        sys.exit(0 if all(v == "PASS" for _, v, _ in r) else 1)
    g = run()
    for x in g: print(x)
    sys.exit(1 if g else 0)
