#!/usr/bin/env python3
"""Build the method catalog from ops/methods_entries.json + ops/methods_config.py.
Writes: methods/<ID>-<slug>.md (one per method, with a CFO's note, Research trail + Results at a glance),
        METHODS-CATALOG.md (index), methods-catalog.csv.
Reads only. Never touches backtests/. Run: python3 <brain-root>/ops/methods_build.py
"""
import os, re, sys, json, csv, glob, time, fnmatch, datetime, shutil
# 2026-12-16 (Lead Technician, TEC-27): -h/--help prints usage and exits before any work (before this, --help ran the build).
if __name__ == "__main__" and any(a in ("-h", "--help") for a in sys.argv[1:]):
    print("usage: python3 <brain-root>/ops/methods_build.py [-h | --help]\n"
          "Builds the method catalog from ops/methods_entries.json + ops/methods_config.py.\n"
          "Writes methods/<ID>-<slug>.md, METHODS-CATALOG.md, methods-catalog.csv, ops/current-counts.md.\n"
          "Takes no arguments; -h/--help prints this message and exits without building.")
    sys.exit(0)
BRAIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BRAIN, "ops"))
import methods_config as CFG
import method_extras as MX

P = lambda *a: os.path.join(BRAIN, *a)
ENTRIES = json.load(open(P("ops", "methods_entries.json")))
def load_cfo_notes():
    path = P("ops", "cfo_notes.json")
    try:
        data = json.load(open(path))
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}
CFO_NOTES = load_cfo_notes()
SHARED = {"lookback-2026", "round2-2026-12", "preregs", "paper-fleet", "_shared", "_archive", "2026-12-03-b07-_batch"}
PRUNE = {".venv", "venv", "node_modules", "data", "outputs", "exports", "tools-review", "_archive", ".git", "site-packages", "quarantine", "__pycache__", "methods", "ops", "_bak-20261205"}
GROUP_DIRS_LIST = {"prereg", "report", "drafts", "history", "archived-spec", "forward", "review", "reviews"}
SKIP_NAMES = ("ALERTS.md", "METHODS-CATALOG.md", "methods-catalog.csv")
GENERIC = {"fresh-wallet", "ragged gaps", "heatmap"}

def rel(p): return os.path.relpath(p, BRAIN)
def exists(r): return os.path.exists(P(r))

# ---------------------------------------------------------------------- index of text files
def build_index():
    out = []
    for root, dirs, files in os.walk(BRAIN):
        dirs[:] = [d for d in dirs if d not in PRUNE and not d.startswith("data-snapshot") and "backup" not in d.lower()]
        for f in files:
            if not f.endswith((".md", ".txt", ".tsv")): continue
            if ".bak" in f or f in SKIP_NAMES or f.startswith("usage-"): continue
            fp = os.path.join(root, f)
            try:
                if os.path.getsize(fp) > 3_000_000: continue
            except OSError: continue
            out.append(rel(fp))
    return sorted(out)
INDEX = build_index()
TEXT = {}
def lines(r):
    if r not in TEXT:
        try: TEXT[r] = open(P(r), errors="replace").read().split("\n")
        except Exception: TEXT[r] = []
    return TEXT[r]

# ---------------------------------------------------------------------- dates
def fmt_mtime(r):
    try: return datetime.datetime.fromtimestamp(os.path.getmtime(P(r))).strftime("%Y-%m-%d %H:%M")
    except OSError: return ""
def name_date(r):
    m = re.search(r"(20\d\d)-(\d\d)-(\d\d)", r) or re.search(r"(20\d\d)(\d\d)(\d\d)", r)
    if m:
        y, mo, d = m.groups()
        if 1 <= int(mo) <= 12 and 1 <= int(d) <= 31: return f"{y}-{mo}-{d}"
    return None
def date_of(r):
    d = name_date(os.path.basename(r))
    if d: return d, False
    return fmt_mtime(r), True

# ---------------------------------------------------------------------- classification
def kind_of(r):
    b = os.path.basename(r); u = b.upper(); rl = r.lower()
    if r == "backtests/PREREG-LOG.md": return "PREREG-LOG"
    if rl.startswith("raw/reviews/") or rl.startswith("reviews/") or "REVIEW" in u and "PACKET" not in u: return "Overseer review / clearance"
    if "REVIEW-PACKET" in u: return "Review packet for Overseer 3"
    if rl.startswith("decisions"): return "Decision (Lead Brain / the Owner ruling)"
    if r == "references/SOURCES.md": return "SOURCES.md line"
    if r.startswith("references/"): return "Idea / reference note"
    if r.startswith("raw/research/"): return "Research note"
    if r == "FINDINGS.md": return "FINDINGS.md section"
    if r.startswith("dashboard/"): return "Dashboard row"
    if "AMENDMENT" in u or "ADDENDUM" in u or "-AMEND" in u: return "Amendment / addendum"
    if "APPENDIX" in u: return "Appendix A (counts)"
    if u.startswith("PREREG") or "PREREG" in u or u.startswith("TEST_PLAN") or u.startswith("PLAN") or "TEST_PLAN" in u: return "PREREG / plan"
    if "CODE-HASH" in u or "MANIFEST" in u or u.endswith(".SHA256") or "SHAS" in u: return "Code lock / hashes"
    if u.endswith(".LOCK"): return "Holdout lock"
    if u.startswith("RESULTS") or u.startswith("B07-SUMMARY") or u.startswith("BH_RESULTS"): return "Results"
    if "SELFTEST" in u or "SELF_TEST" in u: return "Self-test"
    if rl.endswith((".png", ".jpg", ".svg")) or "/charts/" in rl: return "Chart"
    if u.startswith("COUNTS"): return "Counts (Appendix A input)"
    if u.startswith("README"): return "README"
    if rl.startswith("paper-fleet"): return "Paper-fleet file"
    if rl.startswith("strategies/"): return "Strategy note"
    return "Study file"

def log_row_kind(t):
    h = t[:95].upper()
    # 2026-12-08 (Lead Technician): report-only and pending-key rows say "NOT a CODE LOCK" / "NOT a key";
    # without this they were labelled "PREREG-LOG: CODE LOCK" on the method page (M-0165, M-0166 M-ID notes).
    if "PENDING KEYS" in h or "NOT FROZEN" in h: return "PREREG-LOG: pending keys (not frozen)"
    if "REPORT ONLY" in h or "NOT A CODE LOCK" in h: return "PREREG-LOG: note (report only)"
    if "RUN COMPLETE" in h: return "PREREG-LOG: run complete"
    if "CLEAR" in h: return "PREREG-LOG: clearance"
    if "APPENDIX" in h: return "PREREG-LOG: Appendix A"
    if "AMENDMENT" in h: return "PREREG-LOG: amendment"
    if "CODE LOCK" in h: return "PREREG-LOG: CODE LOCK"
    if "PREREG" in h or "PRE-REG" in h: return "PREREG-LOG: PREREG"
    return "PREREG-LOG row"

# ---------------------------------------------------------------------- PREREG-LOG
LOG = []
for ln, line in enumerate(lines("backtests/PREREG-LOG.md"), 1):
    if re.match(r"\|\s*20\d\d-\d\d-\d\d", line):
        c = [x.strip() for x in line.split("|")]
        if len(c) >= 5:
            LOG.append(dict(line=ln, ts=c[1], text=c[2], path=c[3], sha=c[4], notes=" | ".join(c[5:]), full=line))

# ---------------------------------------------------------------------- terms
def compile_terms(spec, e):
    ts = []
    for t in spec.get("terms", []):
        if t.startswith("CS:"): ts.append(re.compile(t[3:]))
        else: ts.append(re.compile(re.escape(t), re.I if any(ch.islower() for ch in t) else 0))
    for a in re.split(r";", e.get("aliases", "")):
        a = re.sub(r"\(.*?\)", "", a).replace("*", "").strip()
        if len(a) < 5 or a.lower() in GENERIC: continue
        if any(ch.islower() for ch in a): ts.append(re.compile(re.escape(a), re.I))
        else: ts.append(re.compile(r"(?<![A-Za-z0-9])" + re.escape(a) + r"(?![A-Za-z0-9])"))
    nm = re.sub(r"\(.*?\)", "", e["name"]).strip()
    if len(nm) >= 12 and nm.lower() not in GENERIC: ts.append(re.compile(re.escape(nm), re.I))
    return ts

# ---------------------------------------------------------------------- paths from entry columns
def resolve_tokens(s, bases=()):
    s = re.sub(r"\([^)]*\)", " ", s or "")
    s = re.sub(r"\bnot in files[^;]*", " ", s)
    s = re.sub(r"\bno\s+[\w./\-]*\.(?:md|json|csv|tsv|txt)", " ", s)
    found, missing, prev_dir = [], [], ""
    for tok in re.findall(r"[A-Za-z0-9_./\-+]+\.(?:md|json|csv|tsv|txt|png)", s):
        cands = [tok] + [os.path.join(b, tok) for b in bases] + ["backtests/paper-fleet/preregistration/" + tok]
        d = prev_dir
        while d:
            cands.append(os.path.join(d, tok)); d = os.path.dirname(d)
        hit = next((c for c in cands if exists(c)), None)
        if hit: found.append(hit); prev_dir = os.path.dirname(hit)
        else: missing.append(tok)
    return found, missing

def derive_folders(e):
    out = []
    for col in ("prereg_path", "results_path", "charts_path"):
        for tok in re.findall(r"backtests/[A-Za-z0-9_.\-]+", e.get(col, "") or ""):
            seg = tok.split("/")[1]
            if seg in SHARED or seg.startswith("PREREG-LOG"): continue
            if os.path.isdir(P("backtests", seg)) and "backtests/" + seg not in out: out.append("backtests/" + seg)
    return out

# ---------------------------------------------------------------------- folder walk
def walk_member(folder, other_folders):
    items = []
    base = P(folder)
    if not os.path.isdir(base): return items
    for name in sorted(os.listdir(base)):
        fp = os.path.join(base, name); r = rel(fp)
        if name.endswith((".pyc",)) or name.startswith(".") or name == "__pycache__" or ".bak-" in name: continue
        if os.path.isdir(fp):
            if r in other_folders: continue
            files = [x for x in os.listdir(fp) if not x.startswith(".")]
            if name in GROUP_DIRS_LIST:
                for f2 in sorted(files):
                    if os.path.isfile(os.path.join(fp, f2)): items.append(r + "/" + f2)
            else:
                nfiles = sum(len(fs) for _, _, fs in os.walk(fp))
                items.append(("DIR", r + "/", nfiles))
        else:
            items.append(r)
    return items

# ---------------------------------------------------------------------- results row extraction
def table_groups(rfile, keys, cap=30):
    L = lines(rfile); groups = {}; order = []
    heading = ""; h2 = ""; header = None; sep = None
    kre = []
    for k in keys:
        if k.startswith("ANY:"): kre.append((True, re.compile(k[4:], re.I)))
        else: kre.append((False, re.compile(k)))
    for i, line in enumerate(L):
        if line.startswith("#"):
            t = line.lstrip("# ").strip()
            if line.startswith("## ") or line.startswith("# "): h2 = t; heading = t
            else: heading = (h2[:60] + " › " + t) if h2 else t
            header = None; continue
        if line.startswith("|"):
            nxt = L[i + 1] if i + 1 < len(L) else ""
            if re.match(r"\|\s*:?-{2,}", nxt):
                header = line; sep = nxt; continue
            if re.match(r"\|\s*:?-{2,}", line): continue
            cells = [c.strip(" *`") for c in line.strip().strip("|").split("|")]
            ok = False
            for anyflag, rx in kre:
                if (rx.search(line) if anyflag else (cells and rx.search(cells[0]))): ok = True; break
            if ok:
                key = (heading, header or "", sep or "")
                if key not in groups: groups[key] = []; order.append(key)
                groups[key].append(line)
        elif line.startswith("- "):
            txt = line[2:].strip(" *`")
            for anyflag, rx in kre:
                if (rx.search(line) if anyflag else rx.match(txt)):
                    key = (heading, "", "")
                    if key not in groups: groups[key] = []; order.append(key)
                    groups[key].append(line); break
    return [(k, groups[k]) for k in order]

def md_rows(rfile, keys, rowcap=30):
    gs = table_groups(rfile, keys)
    if not gs: return None
    out = []
    n = 0
    for (heading, header, sep), rows in gs:
        out.append(f"**{rfile.split('/')[-1]} › {heading}**" if heading else f"**{rfile}**")
        out.append("")
        if header: out += [header, sep]
        for r in rows[:rowcap]: out.append(r)
        if len(rows) > rowcap: out.append(f"| ... {len(rows) - rowcap} more matching rows in the file (cap {rowcap}) |" if header else f"- ... {len(rows) - rowcap} more matching lines in the file")
        out.append(""); n += len(rows)
    return out, n

def section_text(rfile, head_re, cap):
    L = lines(rfile)
    for i, line in enumerate(L):
        if line.startswith("#") and re.search(head_re, line):
            j = i + 1
            while j < len(L) and not re.match(r"#{1,2} ", L[j]) and j - i <= cap: j += 1
            return [f"**{rfile.split('/')[-1]} › {line.lstrip('# ').strip()}**", ""] + L[i + 1:j] + [""]
    return None

def wc_json_table(path):
    try: d = json.load(open(P(path)))
    except Exception: return None
    st = d.get("set", {})
    hol = st.get("holm_adj", {}); per = st.get("per", {})
    f = lambda x, p=4: "not in files" if x is None else (f"{x:.{p}g}")
    out = [f"**{os.path.basename(path)} (train block, Kraken pass/fail; family Holm m={st.get('holm_m')}, PBO {f((st.get('pbo') or {}).get('pbo'))})**", "",
           "| variant | label | trades (pf) | mean net/trade | cluster t | book net USD (pf) | primary-control p | Holm adj p | DSR (cumulative) |", "|---|---|---|---|---|---|---|---|---|"]
    for v, x in d.get("variants", {}).items():
        pf = (x.get("rows") or {}).get("pf") or {}
        bk = ((x.get("book") or {}).get("pf") or {})
        cps = x.get("ctrl_ps") or {}
        prim = cps.get(x.get("primary")) if x.get("primary") else None
        dsr = ((per.get(v) or {}).get("dsr_cum") or {}).get("dsr")
        out.append(f"| {v} | {x.get('label')} | {pf.get('n')} | {f(pf.get('mean'))} | {f(pf.get('t'))} | {f(bk.get('net_usd'))} | {f(prim)} | {f(hol.get(v))} | {f(dsr)} |")
    return out + [""]

# ---------------------------------------------------------------------- core build
def slugify(n):
    s = re.sub(r"\(.*?\)", "", n).lower(); s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:48].strip("-")

ALLFOLDERS = {}
SPECS = {}
for e in ENTRIES:
    sp = dict(CFG.S.get(e["id"], {}))
    if "folders" not in sp: sp["folders"] = derive_folders(e)
    SPECS[e["id"]] = sp
    for f in sp["folders"]: ALLFOLDERS.setdefault(f, []).append(e["id"])
FOLDER_SET = set(ALLFOLDERS)
BYID = {e["id"]: e for e in ENTRIES}

def decisions_items(spec_terms, path):
    """one trail item per dated heading in decisions.md that mentions a term"""
    out = []; L = lines(path); head = None; headln = 0; seen = set()
    for i, line in enumerate(L, 1):
        if line.startswith("## "): head = line[3:].strip(); headln = i
        elif head and any(t.search(line) for t in spec_terms) and head not in seen:
            seen.add(head); out.append((head, headln))
    return out

def snippet(line): return re.sub(r"\s+", " ", line).strip()[:110]

def gather(e):
    sp = SPECS[e["id"]]; terms = compile_terms(sp, e)
    items = {}  # path -> dict(date, dated_mtime, kind, note, order)
    def put(path, kind=None, note="", date=None, mt=None):
        if path in items:
            if note and note not in items[path]["note"]: items[path]["note"] += ("; " if items[path]["note"] else "") + note
            return
        d, m = (date, False) if date else date_of(path.rstrip("/"))
        if mt is not None: m = mt
        items[path] = dict(path=path, date=d, mt=m, kind=kind or kind_of(path), note=note)
    missing = []
    # 1 folder members
    for fo in sp["folders"]:
        for it in walk_member(fo, FOLDER_SET - {fo}):
            if isinstance(it, tuple):
                put(it[1], "Study folder (grouped)", f"{it[2]} files (code, logs, data, results csv, charts)")
            else: put(it)
    # 2 files from entry columns + spec
    for col in ("prereg_path", "results_path", "charts_path", "research_path"):
        fnd, miss = resolve_tokens(e.get(col, ""), sp["folders"])
        for x in fnd: put(x, note=f"listed in the catalog ({col})")
        for m in miss: missing.append((col, m))
    for x in sp.get("files", []):
        if any(ch in x for ch in "*?["):
            for g in sorted(glob.glob(P(x))): put(rel(g), note="spec file")
        elif exists(x): put(x, note="spec file")
        else: missing.append(("spec", x))
    for g in sp.get("preregs", []):
        for x in sorted(glob.glob(P(g))): put(rel(x))
    # 3 charts
    for g in sp.get("charts", []):
        fs = sorted(glob.glob(P(g)))
        fs = [x for x in fs if os.path.isfile(x)]
        cre = sp.get("chart_re")
        sel = [x for x in fs if (not cre) or re.search(cre, os.path.basename(x))]
        if cre and not sel and fs:
            put(rel(os.path.dirname(fs[0])) + "/", "Chart", f"{len(fs)} chart files in this folder; none is named for {cre} (charts are per study)")
        for x in sel: put(rel(x), "Chart")
    # 4 content hits
    scope = sp.get("scope", "auto")
    hitnotes = {}
    for r in INDEX:
        if r in items and not (r in ("FINDINGS.md",)): 
            pass
        if scope not in ("auto", None):
            if not any(r == s or r.startswith(s) for s in scope): continue
        if r == "backtests/PREREG-LOG.md": continue
        L = lines(r); hit = []
        for i, line in enumerate(L, 1):
            if any(t.search(line) for t in terms): hit.append(i)
        if not hit: continue
        hitnotes[r] = hit
    cids = set()
    for r, hit in hitnotes.items():
        L = lines(r)
        if r == "decisions.md":
            for head, hl in decisions_items(terms, r):
                m = re.search(r"(20\d\d-\d\d-\d\d)(?:\s+(\d\d:\d\d))?", head)
                d = m.group(1) + (" " + m.group(2) if m and m.group(2) else "") if m else None
                put(f"decisions.md#L{hl}", "Decision (Lead Brain / the Owner ruling)", head[:120], date=d or "2026-12-04", mt=False)
            continue
        if r == "FINDINGS.md":
            head = ""
            for i, line in enumerate(L, 1):
                if re.match(r"#{2,4} ", line): head = line.lstrip("# ").strip()
                if i in hit:
                    m = re.match(r"C-\d+", head)
                    if m: cids.add(m.group(0))
                    for c in re.findall(r"\bC-\d\d\b", line):
                        if re.search(r"\|\s*\[?" + c, line): cids.add(c)
        shown = ", ".join(f"L{n}" for n in hit[:6]) + (f" (+{len(hit) - 6} more)" if len(hit) > 6 else "")
        sn = snippet(L[hit[0] - 1])
        put(r, note=f"mentions {len(hit)} line(s): {shown}; e.g. “{sn}”")
    # 5 PREREG-LOG rows
    fkeys = []
    for fo in sp["folders"]:
        k = fo.replace("backtests/", "", 1)
        fkeys.append(k)
    pnames = [os.path.basename(x) for g in sp.get("preregs", []) for x in glob.glob(P(g))]
    for row in LOG:
        txt = row["full"]; ok = False
        for k in fkeys:
            if k in txt and not (k == "lookback-2026/ten-year" and "ten-year/dca" in txt) and not (k == "lookback-2026" and "/dca" in row["path"]): ok = True
        if not ok and any(n in txt for n in pnames): ok = True
        if not ok and any(t.search(row["text"] + " " + row["path"]) for t in terms): ok = True
        if ok:
            kd = log_row_kind(row["text"])
            put(f"backtests/PREREG-LOG.md#L{row['line']}", kd, f"{row['text'][:170]} (sha {row['sha'][:12]})", date=row["ts"][:16].replace(" MST", ""), mt=False)
    return items, sorted(cids), missing

def result_flags(sp):
    f = []
    for fo in sp["folders"]:
        b = P(fo)
        if not os.path.isdir(b): continue
        names = os.listdir(b)
        # 2026-12-09 (Lead Technician, TECH-FIX-QUEUE item 3): also look in results/ and results/results-*
        # (hedge-v2 keeps results-train/holdout and the holdout LOCK under results/; the ladder keeps REPORT-stage*.md there).
        sub = []
        rb = os.path.join(b, "results")
        if os.path.isdir(rb):
            sub = os.listdir(rb)
            for d in sub:
                if d.startswith("results-") and os.path.isdir(os.path.join(rb, d)): sub = sub + os.listdir(os.path.join(rb, d))
        allx = names + sub
        f.append((fo, {"results.md": "results.md" in allx or any(n.startswith("REPORT") and n.endswith(".md") for n in sub),
                       "results-train": any(n.startswith("results-train") for n in allx),
                       "results-holdout": any(n.startswith("results-holdout") and n.endswith((".json", ".md")) for n in allx),
                       "holdout LOCK": any(n.endswith(".LOCK") for n in allx)}))
    return f

def fmt_date(d, mt):
    return ("~" + d if mt and d else d) or "undated"

def one_liner(e, n=170):
    o = re.sub(r"\s+", " ", e["outcome"]).strip()
    s = re.split(r"(?<=[.])\s", o)[0]
    return (s if len(s) <= n else s[:n - 1].rstrip() + "…")


def _other_diff_is_none(val):
    """Treat empty, 'none', and 'None: …' as no other difference (pure timing)."""
    s = (val or "").strip()
    if not s:
        return True
    low = s.lower()
    if low in ("none", "n/a", "na", "—", "-", "not applicable"):
        return True
    if low.startswith("none:") or low.startswith("none "):
        return True
    return False

_TIMING_OTHER = None

def timing_other_diffs():
    """Parse references/*timing-variants*.md tables; return mid -> [(label, difference, relpath)]."""
    global _TIMING_OTHER
    if _TIMING_OTHER is not None:
        return _TIMING_OTHER
    out = {}
    for fp in sorted(glob.glob(P("references", "*timing-variants*.md"))):
        if fp.endswith((".covers", ".sha256")):
            continue
        relp = rel(fp)
        if not exists(relp):
            continue
        current = None
        in_table = False
        for line in lines(relp):
            if line.startswith("#"):
                m = re.search(r"(M-\d{4})", line)
                if m:
                    current = m.group(1)
            if "Other differences (not timing)" in line and line.lstrip().startswith("|"):
                in_table = True
                continue
            if not in_table:
                continue
            if re.match(r"^\|\s*-+", line):
                continue
            if not line.lstrip().startswith("|"):
                in_table = False
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 4 or cells[0].lower() == "label":
                continue
            label, other = cells[0], cells[3]
            if _other_diff_is_none(other):
                continue
            mid_m = re.match(r"(M-\d{4})", label)
            mid = mid_m.group(1) if mid_m else current
            if not mid:
                continue
            out.setdefault(mid, []).append((label, other, relp))
    _TIMING_OTHER = out
    return out

BLOCK_STATES = {}
def MX_blocks_summary():
    tot = {k: [0, 0] for k in MX.HEADINGS}
    for e in ENTRIES:
        if e["status"] != "tested": continue
        for k, v in BLOCK_STATES.get(e["id"], {}).items():
            tot[k][0 if v != "placeholder" else 1] += 1
    names = {"venues": "five-venue fee ranking", "whatif": "$1,000 what-if with 2.5 years", "regimes": "Rising/Sideways/Falling"}
    return "; ".join(f"{names[k]} {a} / {b}" for k, (a, b) in tot.items())

def build_method(e, meta):
    items, cids, missing = meta["items"], meta["cids"], meta["missing"]
    sp = SPECS[e["id"]]; slug = meta["slug"]
    L = []
    A = L.append
    A(f"# {e['id']} {e['name']}"); A("")
    A(f"[← back to the catalog index](../METHODS-CATALOG.md) · Category: **{e['category']}** · Status: **{e['status']}**"); A("")
    rec = CFO_NOTES.get(e["id"])
    note = ""
    if isinstance(rec, dict):
        note = str(rec.get("note") or "").strip()
    elif isinstance(rec, str):
        note = rec.strip()
    if note:
        A("## CFO's note"); A("")
        A(note); A("")
    A("| Field | Detail |"); A("|---|---|")
    for k, lab in [("aliases", "Also known as"), ("description", "What it is"), ("source_idea", "Where the idea came from"), ("suggested_by", "Suggested by"),
                   ("date_locked", "Pre-registered / locked"), ("date_run", "Run dates"), ("prereg_path", "PREREG file(s)")]:
        A(f"| {lab} | {str(e.get(k, '')).replace('|', '/')} |")
    A("")
    # ---- results
    A("## Results at a glance"); A("")
    A(f"- **Status:** {e['status']} (statuses: tested, running, queued, forward paper, descriptive only, dropped).")
    A(f"- **Power label:** {e.get('power_label') or 'not in files'}")
    A(f"- **In plain words:** {e['outcome']}")
    fl = result_flags(sp)
    if fl:
        for fo, d in fl:
            A(f"- **On disk now ({fo}):** " + "; ".join(f"{k}: {'yes' if v else 'no'}" for k, v in d.items()))
    A(f"- **Results files listed:** {e.get('results_path') or 'not in files'}")
    if e.get("charts_path"): A(f"- **Charts:** {e['charts_path']}")
    rel_ids = sp.get("related", [])
    if rel_ids:
        A("- **Related methods / re-tests:** " + "; ".join(f"[{i}]({BYID[i]['_file'].split('/')[-1]}) {BYID[i]['name']} ({BYID[i]['status']})" for i in rel_ids if i in BYID))
    A("")
    tflags = timing_other_diffs().get(e["id"]) or []
    if tflags:
        A("## Timing variants that change more than timing"); A("")
        srcs = []
        for _lab, _diff, src in tflags:
            if src not in srcs:
                srcs.append(src)
        links = ", ".join(f"[`{src}`](../{src})" for src in srcs)
        A("These source variants list a non-empty \"Other differences (not timing)\" value that is not \"none\". They are not pure timing variants. Source: " + links + "."); A("")
        for lab, diff, _src in tflags:
            A(f"- **{lab}:** changes more than timing — not a pure timing variant: {diff}")
        A("")
    blocks = []; nrows = 0
    if sp.get("json_wc"):
        t = wc_json_table(sp["json_wc"])
        if t: blocks.append(("Train-block summary read from results-train.json (no results.md yet)", t))
    for (rf, head_re, cap) in sp.get("sections", []):
        s = section_text(rf, head_re, cap)
        if s: blocks.append((f"{rf.split('/')[-1]} › {head_re}", s))
    for (rf, keys) in sp.get("rows", []):
        if exists(rf):
            r = md_rows(rf, keys)
            if r: blocks.append((f"Rows for this method in {rf}", r[0])); nrows += r[1]
    for (rf, n) in sp.get("head", []):
        if exists(rf): blocks.append((f"Top of {rf}", lines(rf)[:n] + [""]))
    if not blocks and not sp.get("rows") and not sp.get("sections"):
        # dedicated folder with results.md: embed the top
        for fo in sp["folders"]:
            rf = fo + "/results.md"
            if exists(rf) and not meta["wide"]:
                blocks.append((f"Top of {rf}", lines(rf)[:70] + [""]))
    if not blocks and e["status"] in ("tested", "descriptive only"):
        fnd, _ = resolve_tokens(e.get("results_path", ""), sp["folders"])
        for rf in [x for x in fnd if x.endswith(".md") and (x.startswith("raw/research/") or x.startswith("references/") or x.startswith("raw/reviews/"))][:2]:
            blocks.append((f"Top of {rf} (research note; first 40 lines)", lines(rf)[:40] + [""]))
    if blocks:
        A("### Numbers pulled verbatim from the result files"); A("")
        for title, body in blocks:
            A(f"<details><summary>{title}</summary>"); A("")
            A("\n".join(body)); A(""); A("</details>"); A("")
    else:
        A("No result tables exist for this method in the files (see status and plain-words outcome above).")
        A("")
    if sp.get("rows") and nrows == 0:
        A("_Note: no rows keyed to this method were found in its listed result files._"); A("")
    # ---- page blocks added 2026-12-06 (audit SA-03, SA-04, SA-05): read-only; placeholder until supplied
    nby = {f: len(v) for f, v in ALLFOLDERS.items()}
    for kind, fn in (("venues", lambda: MX.venue_block(e, sp)), ("whatif", lambda: MX.whatif_block(e, sp)), ("regimes", lambda: MX.regime_block(e, sp, nby))):
        _state, _body = fn()
        BLOCK_STATES.setdefault(e["id"], {})[kind] = _state
        A("## " + MX.HEADINGS[kind]); A("")
        for _l in _body: A(_l)
        if _body and _body[-1] != "": A("")
    # ---- trail
    A("## Research trail"); A("")
    A("Every file found for this method by folder, by catalog column, and by searching its IDs and aliases across the brain, sorted by date. "
      "A `~` before a date means it comes from the file's modification time (the box was restored on Dec 4, 2026, so many mtimes read Dec 4 23:14-23:16). "
      "Dates without `~` come from the file name or from the PREREG-LOG row / decisions heading." + (" Rows marked set-wide belong to the whole study set this method is part of." if meta["wide"] else "")); A("")
    order = sorted(items.values(), key=lambda x: ((x["date"] or "9999"), x["path"]))
    A("| Date | Type | File | Notes |"); A("|---|---|---|---|")
    for it in order:
        p = it["path"]
        A(f"| {fmt_date(it['date'], it['mt'])} | {it['kind']} | `{p}` | {it['note'].replace('|', '/')} |")
    A("")
    A(f"Trail size: {len(order)} items. FINDINGS.md conclusion IDs mentioning this method: {', '.join(cids) if cids else 'none found'}.")
    A("")
    kinds = {}
    for it in order: kinds[it["kind"]] = kinds.get(it["kind"], 0) + 1
    A("By type: " + "; ".join(f"{k} ×{v}" for k, v in sorted(kinds.items())) + "."); A("")
    A("## Gaps"); A("")
    gaps = []
    if not any(it["kind"] in ("PREREG / plan",) or it["kind"] == "PREREG-LOG: PREREG" for it in order): gaps.append("No PREREG or plan file found (not in files).")
    if not any(it["kind"] == "Results" for it in order): gaps.append("No results file found (not in files).")
    for col, m in missing: gaps.append(f"Listed path not found on disk: `{m}` ({col}).")
    A("\n".join("- " + g for g in gaps) if gaps else "- None found by the builder."); A("")
    A(f"_Generated by ops/methods_build.py on {time.strftime('%Y-%m-%d %H:%M %Z')}. Do not hand-edit; edit ops/methods_entries.json or ops/methods_config.py and rebuild._")
    return "\n".join(L) + "\n", order, missing

def main():
    t0 = time.time()
    if not os.path.isdir(P("methods")): os.makedirs(P("methods"))
    # slugs first (for cross links)
    for e in ENTRIES:
        e["_file"] = f"methods/{e['id']}-{slugify(e['name'])}.md"
    metas = {}
    for e in ENTRIES:
        items, cids, missing = gather(e)
        sp = SPECS[e["id"]]
        wide = bool(sp.get("wide")) or any(len(ALLFOLDERS.get(f, [])) > 1 for f in sp["folders"])
        metas[e["id"]] = dict(items=items, cids=cids, missing=missing, slug=slugify(e["name"]), wide=wide)
    keep = set()
    for e in ENTRIES:
        txt, order, missing = build_method(e, metas[e["id"]])
        open(P(e["_file"]), "w").write(txt); keep.add(os.path.basename(e["_file"]))
        e["_trail"] = [it["path"] for it in order if "#" not in it["path"] and not it["path"].endswith("/")]
        e["_missing"] = missing
        e["_tcount"] = len(order)
    for f in os.listdir(P("methods")):
        if f.endswith(".md") and f not in keep: os.remove(P("methods", f))  # only our own generated files live here
    # 2026-12-09 (Lead Technician, TECH-FIX-QUEUE item 7): importing backtests/_harness/hx_guard without
    # PYTHONDONTWRITEBYTECODE=1 leaves backtests/_harness/__pycache__, which R-PYC flags every time. Clean it as part
    # of every build with the approved tool (pretrain_clean.py --include-harness: harness only, never study code).
    try:
        import subprocess
        subprocess.run([sys.executable, P("ops", "pretrain_clean.py"), "--include-harness"], check=False,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as ex:
        print(f"note: harness pycache clean skipped ({ex})")
    # ---- index
    cats = []
    for e in ENTRIES:
        if e["category"] not in cats: cats.append(e["category"])
    st = {}
    for e in ENTRIES: st[e["status"]] = st.get(e["status"], 0) + 1
    I = []; A = I.append
    A("# Methods catalog (index)"); A("")
    A(f"One line per research method, with a link to its own file under `methods/`. Each method file holds the plain-words result, the numbers pulled from the result files, and a dated Research trail of every related file. Rebuilt {time.strftime('%Y-%m-%d %H:%M %Z')} by `ops/methods_build.py`.")
    A("")
    A("## How to look a method up"); A("")
    A("- By ID, name or alias: `python3 <brain-root>/ops/methods_lookup.py <words>` (prints the entry and its method file path; add `--status running`, `--id M-0043`, `--csv`).")
    A("- By file: `methods/<ID>-<slug>.md`. Spreadsheet: `methods-catalog.csv` (one row per method, with the file list).")
    A("- Completeness check (run any time; prints nothing when clean, appends gaps to ALERTS.md): `python3 <brain-root>/ops/catalog_check.py`.")
    A("- Adding a method: add its record to `ops/methods_entries.json` (and a line in `ops/methods_config.py`), then `python3 ops/methods_build.py`. Status words: tested, running, queued, forward paper, descriptive only. A set stays `running` until its results.md exists.")
    A("")
    A(f"## Counts: {len(ENTRIES)} methods"); A("")
    A("- " + "; ".join(f"{k}: {v}" for k, v in sorted(st.items()))); A("")
    for c in cats:
        A(f"## {c}"); A("")
        A("| ID | Method | Status | In one line | File |"); A("|---|---|---|---|---|")
        for e in ENTRIES:
            if e["category"] == c:
                A(f"| {e['id']} | {e['name'].replace('|', '/')} | {e['status']} | {one_liner(e).replace('|', '/')} | [{os.path.basename(e['_file'])}]({e['_file']}) |")
        A("")
    A("## Alphabetical index"); A("")
    ix = []
    for e in ENTRIES:
        ix.append((e["name"], e))
        for a in re.split(r";", e.get("aliases", "")):
            a = a.strip()
            if a and a.lower() != e["name"].lower(): ix.append((a, e))
    for nm, e in sorted(ix, key=lambda x: x[0].lower()):
        A(f"- {nm} → [{e['id']}]({e['_file']}){'' if nm == e['name'] else ' (' + e['name'] + ')'}")
    A("")
    open(P("METHODS-CATALOG.md"), "w").write("\n".join(I) + "\n")
    # generated counts file (audit SA-08): HOME.md and methods.md point here instead of repeating numbers that go stale
    _tested = sum(1 for x in ENTRIES if x["status"] == "tested")
    _b = MX_blocks_summary()
    open(P("ops", "current-counts.md"), "w").write(
        "# Current method counts (generated)\n\n"
        f"Generated {time.strftime('%Y-%m-%d %H:%M %Z')} by `ops/methods_build.py` from `ops/methods_entries.json`. Rewritten on every rebuild; do not edit by hand.\n\n"
        f"- **{len(ENTRIES)} methods** and {len(ENTRIES)} method pages.\n"
        "- By status: " + "; ".join(f"{k}: {v}" for k, v in sorted(st.items())) + ".\n"
        f"- Pages with a CFO's note: {sum(1 for x in ENTRIES if x['id'] in CFO_NOTES)} of {len(ENTRIES)}.\n"
        f"- Methods with a research_path: {sum(1 for x in ENTRIES if (x.get('research_path') or '').strip())} of {len(ENTRIES)}; tested methods with none: {sum(1 for x in ENTRIES if x['status'] == 'tested' and not (x.get('research_path') or '').strip())}.\n"
        f"- Tested methods whose page shows each added block (data, supplied file or stated reason) / NOT YET SUPPLIED: {_b}.\n"
    )
    # ---- csv
    cols = ["id", "name", "aliases", "category", "description", "source_idea", "suggested_by", "date_locked", "date_run", "status", "outcome", "power_label", "prereg_path", "results_path", "charts_path", "research_path"]
    with open(P("methods-catalog.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(cols + ["method_file", "study_paths", "trail_files", "trail_count"])
        for e in ENTRIES:
            sp = SPECS[e["id"]]
            study = list(sp["folders"]) + list(sp.get("preregs", [])) + [x for x in sp.get("files", []) if "preregistration/" in x or "/PREREG" in x or "AMENDMENT" in x or "PLAN-" in x]
            w.writerow([e.get(c, "") for c in cols] + [e["_file"], ";".join(study), ";".join(e["_trail"]), e["_tcount"]])
    miss = [(e["id"], m) for e in ENTRIES for m in e["_missing"]]
    print(f"built {len(ENTRIES)} method files + index + csv in {time.time() - t0:.1f}s; missing listed paths: {len(miss)}")
    for i, m in miss[:40]: print("  missing", i, m)

if __name__ == "__main__":
    main()
