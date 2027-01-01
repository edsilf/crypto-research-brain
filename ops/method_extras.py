#!/usr/bin/env python3
"""Page blocks for the method catalog (Lead Technician, 2026-12-06, audit SA-03 / SA-04 / SA-05).

Three generated sections per method page, read-only from existing files; no figure is created here:
  1. "Fees: before and after, five cheapest venues"          (SA-03)
  2. "What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold"   (SA-04)
  3. "Rising, Sideways and Falling markets"                  (SA-05)

Source order for each block:
  a) a file the Backtester (or anyone) supplies: ops/method_blocks/<M-ID>.venues.md | .whatif.md | .regimes.md
     (shown as written; a file may also state "NOT APPLICABLE because ...");
  b) data that already sits in the study files (what-if master table, WHAT-IF-1-5-10.md, a market-conditions /
     regime section of results.md or results-regimes.md), quoted with its source path;
  c) otherwise a clear placeholder that contains the words NOT YET SUPPLIED.
Used by ops/methods_build.py (render) and ops/catalog_check.py (R-BLOCKS rule). Never writes anything.
"""
import os, re, glob

BRAIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(BRAIN, *a)

H_VENUES = "Fees: before and after, five cheapest venues"
H_WHATIF = "What if I had started: $1,000 over 1, 2.5, 5 and 10 years, beside buy-and-hold"
H_REGIMES = "Rising, Sideways and Falling markets"
HEADINGS = {"venues": H_VENUES, "whatif": H_WHATIF, "regimes": H_REGIMES}
PLACEHOLDER = "NOT YET SUPPLIED"
MASTER = "backtests/2026-12-06-what-if-1-5-10/results.md"
MAX_LINES = 45

_cache = {}

def _read(rel):
    if rel not in _cache:
        try:
            _cache[rel] = open(P(rel), errors="replace").read().split("\n")
        except OSError:
            _cache[rel] = None
    return _cache[rel]

def supplied(mid, kind):
    rel = f"ops/method_blocks/{mid}.{kind}.md"
    L = _read(rel)
    if L is None:
        return None
    txt = "\n".join(L).strip()
    return (rel, txt) if txt else None

def find_section(L, head_re, level_max=3):
    """First section whose heading matches head_re; returns (heading, body_lines) up to the next heading of the same or higher level."""
    if not L:
        return None
    rx = re.compile(head_re, re.I)
    for i, line in enumerate(L):
        m = re.match(r"^(#{1,6})\s+(.*)", line)
        if m and rx.search(m.group(2)):
            lvl = len(m.group(1)); body = []
            for nxt in L[i + 1:]:
                m2 = re.match(r"^(#{1,6})\s", nxt)
                if m2 and len(m2.group(1)) <= lvl:
                    break
                body.append(nxt)
            while body and not body[-1].strip():
                body.pop()
            return m.group(2).strip(), body
    return None

def tables(body):
    """List of markdown tables (each a list of lines) in a body."""
    out, cur = [], []
    for line in body:
        if line.lstrip().startswith("|"):
            cur.append(line)
        else:
            if cur: out.append(cur); cur = []
    if cur: out.append(cur)
    return out

# ---------------------------------------------------------------- what-if master (Backtester's file, read only)
_master = None
def master():
    global _master
    if _master is not None:
        return _master
    L = _read(MASTER) or []
    files, rows, notmeas = {}, {}, {}
    sec = None
    for line in L:
        if line.startswith("## "):
            sec = line[3:].strip(); continue
        if sec and sec.startswith("Tables written") and line.startswith("| `"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) >= 2:
                fpath = c[0].strip("`")
                for mid in re.findall(r"M-\d{4}", c[1]):
                    files.setdefault(mid, [])
                    if fpath not in files[mid]: files[mid].append(fpath)
                files.setdefault("_n:" + fpath, len(set(re.findall(r"M-\d{4}", c[1]))))
        elif sec and sec.startswith("One-line results") and line.startswith("- **M-"):
            m = re.match(r"- \*\*(M-\d{4})[^*]*\*\*:\s*(.*)", line)
            if m: rows[m.group(1)] = m.group(2)
        elif sec and sec.startswith("Not measured") and line.startswith("| M-"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) >= 4: notmeas[c[0]] = (c[2], c[3])
    _master = dict(files=files, rows=rows, notmeas=notmeas)
    return _master

# ---------------------------------------------------------------- 1. venues
def _whatif_files(mid, sp):
    m = master()
    out = list(m["files"].get(mid, []))
    for fo in sp.get("folders", []):
        for cand in (fo + "/WHAT-IF-1-5-10.md", os.path.dirname(fo) + "/WHAT-IF-1-5-10.md"):
            if cand not in out and os.path.exists(P(cand)):
                out.append(cand)
    return [f for f in out if os.path.exists(P(f))]

def venue_block(e, sp):
    mid = e["id"]
    s = supplied(mid, "venues")
    if s:
        return "supplied", [f"Supplied file: `{s[0]}`.", ""] + s[1].split("\n")
    m = master()
    for f in _whatif_files(mid, sp):
        L = _read(f)
        sec = find_section(L, r"before fees, after fees and venues")
        if not sec:
            continue
        body = sec[1]
        tbs = tables(body)
        rank = next((t for t in tbs if "Rank among" in t[0]), None)
        res = next((t for t in tbs if "Before fees" in t[0] and "Rank among" not in t[0]), None)
        if not rank:
            continue
        nset = m["files"].get("_n:" + f, 1)
        out = [f"Source: `{f}`, section \"{sec[0]}\" (Backtester's what-if file; read only). "
               + ("Set-wide: this file covers " + str(nset) + " methods, so its rows are keyed by strategy cell, not by method ID." if nset > 1 else ""), ""]
        out += ["Venues ranked by fee (as written in that file):", ""] + rank + [""]
        if res:
            hdr, sep, rows = res[0], res[1], res[2:]
            keep = rows
            if nset > 1:
                al = set()
                for a in (e.get("aliases") or "").split(";"):
                    a = a.strip().lower()
                    if a: al.add(a); al.add(a.split()[0])
                def _hit(r):
                    lab = r.split("|")[1].strip()
                    return bool(re.search(r"\b" + re.escape(mid) + r"\b", lab)) or lab.split(",")[0].strip().lower() in al
                keep = [r for r in rows if _hit(r)]
            if keep:
                out += ["Values are what a starting $1,000 would be worth, 1 year / 2.5 years / 5 years / 10 years, before fees and after fees on each venue:", ""]
                out += [hdr, sep] + keep[:MAX_LINES] + [""]
            else:
                out += [f"The per-venue value rows for this set are in `{f}` (rows are keyed by strategy cell, none carries this method's ID or alias).", ""]
        return "data", out
    return "placeholder", [
        f"**{PLACEHOLDER}.** No five-venue fee ranking (before fees, after fees, net result on each of the five cheapest jurisdiction-usable venues) has been supplied for this method. "
        "No figure is shown and none is estimated here. When the Backtester supplies it, save it as "
        f"`ops/method_blocks/{mid}.venues.md` (or the Backtester's what-if file for this method) and rebuild with `python3 ops/methods_build.py`.", ""]

# ---------------------------------------------------------------- 2. what-if
_SEG = re.compile(r"^(?P<label>.*?)\s*\$(?P<a>[\d,\.]+)/\$(?P<b>[\d,\.]+)/\$(?P<c>[\d,\.]+)/\$(?P<d>[\d,\.]+)\s*$")

def _row_table(text):
    segs = [s.strip() for s in text.split(" | ")]
    out = ["| Asset | Series | 1 year | 2.5 years | 5 years | 10 years |", "|---|---|---:|---:|---:|---:|"]
    for sg in segs:
        mm = re.match(r"What-if \$1,000 \((?P<asset>[^,]+), 1y/2\.5y/5y/10y\):\s*(?P<rest>.*)$", sg)
        if not mm: return None
        for part in [x.strip() for x in mm.group("rest").split("; ")]:
            part = re.sub(r"\s*\[.*\]$", "", part)
            pm = _SEG.match(part)
            if not pm: return None
            lab = pm.group("label").rstrip(": ").strip() or "value"
            out.append(f"| {mm.group('asset')} | {lab} | ${pm.group('a')} | ${pm.group('b')} | ${pm.group('c')} | ${pm.group('d')} |")
    return out

def whatif_block(e, sp):
    mid = e["id"]; status = e.get("status", "")
    s = supplied(mid, "whatif")
    if s:
        return "supplied", [f"Supplied file: `{s[0]}`.", ""] + s[1].split("\n")
    m = master()
    if mid in m["rows"]:
        tab = _row_table(m["rows"][mid])
        files = [f for f in m["files"].get(mid, [])]
        out = [f"Source: `{MASTER}`, \"One-line results by method\" (Backtester; read only). $1,000 start, trailing windows ending 2026-12-06 16:00 MST, after fees (Kraken-primary cost row), beside buy-and-hold."
               + (" Full table: " + ", ".join(f"`{f}`" for f in files) + "." if files else ""), ""]
        out += tab if tab else ["- " + x.strip() for x in m["rows"][mid].split(" | ")]
        return "data", out + [""]
    stale = None
    if mid in m["notmeas"]:
        st, why = m["notmeas"][mid]
        if st == "tested" and why.lower().startswith("queued"):
            stale = why
        else:
            return "stated", [f"Not measured, with the reason as the Backtester wrote it in `{MASTER}` (\"Not measured, with the reason\"): {why}", ""]
    for fo in sp.get("folders", []):
        for cand in (fo + "/results.md", fo + "/results/results.md"):
            sec = find_section(_read(cand), r"what if i had started")
            if sec and sec[1]:
                body = [x for x in sec[1] if x.strip()][:MAX_LINES]
                return "data", [f"Source: `{cand}`, section \"{sec[0]}\" (quoted as written).", ""] + body + [""]
    if stale:
        return "placeholder", [f"**{PLACEHOLDER}.** The what-if master (`{MASTER}`) still lists this tested method as \"{stale}\", and its own results file has no what-if section. No figure is shown and none is estimated here."
                               " The Backtester can supply the table, or a statement that it does not apply and why, as "
                               f"`ops/method_blocks/{mid}.whatif.md`.", ""]
    return "placeholder", [
        f"**{PLACEHOLDER}.** No \"what if I had started\" table for $1,000 over 1, 2.5, 5 and 10 years (beside buy-and-hold), and no statement that it does not apply, has been supplied for this method. "
        "No figure is shown and none is estimated here. When the Backtester supplies the table (or a \"not applicable because ...\" line), save it as "
        f"`ops/method_blocks/{mid}.whatif.md` and rebuild.", ""]

# ---------------------------------------------------------------- 3. regimes
def regime_block(e, sp, nmethods_by_folder):
    mid = e["id"]
    s = supplied(mid, "regimes")
    if s:
        return "supplied", [f"Supplied file: `{s[0]}`.", ""] + s[1].split("\n")
    for fo in sp.get("folders", []):
        for cand in (fo + "/results.md", fo + "/results/results.md", fo + "/results-regimes.md", fo + "/results/regimes.md"):
            L = _read(cand)
            sec = find_section(L, r"market.condition|regime|rising\s*/\s*sideways")
            if sec and sec[1] and re.search(r"Rising", "\n".join(sec[1])):
                body = sec[1]
                shared = nmethods_by_folder.get(fo, 1) > 1
                out = [f"Source: `{cand}`, section \"{sec[0]}\" (descriptive only; quoted as written)."
                       + (" Set-wide: this study folder serves several methods." if shared else ""), ""]
                if len(body) > MAX_LINES:
                    out += body[:MAX_LINES] + ["", f"_(first {MAX_LINES} of {len(body)} lines; the rest is in the source file.)_"]
                else:
                    out += body
                return "data", out + [""]
    return "placeholder", [
        f"**{PLACEHOLDER}.** No Rising / Sideways / Falling split (REGIME-RULE view 1), and no statement such as \"per-trade data not kept, so no split\", has been supplied for this method. "
        "No figure is shown and none is estimated here. When the Backtester supplies it, save it as "
        f"`ops/method_blocks/{mid}.regimes.md` and rebuild.", ""]

# ---------------------------------------------------------------- page text helpers (used by catalog_check)
def page_block_states(page_text):
    """kind -> 'ok' | 'placeholder' | 'missing' for one generated method page."""
    out = {}
    for kind, head in HEADINGS.items():
        m = re.search(r"^## " + re.escape(head) + r"\s*$", page_text, re.M)
        if not m:
            out[kind] = "missing"; continue
        rest = page_text[m.end():]
        n = re.search(r"^## ", rest, re.M)
        sec = rest[:n.start()] if n else rest
        out[kind] = "placeholder" if PLACEHOLDER in sec else "ok"
    return out
