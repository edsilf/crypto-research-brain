#!/usr/bin/env python3
"""Build the macro event list -> data/events.csv  (columns: event, date, time_et, source_url)

Official sources (public pages, fetched with a plain descriptive User-Agent; bls.gov returns 403 to browser-spoofing UAs):
  FOMC : https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm (2021+)
         https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm (2020)
         statement time read from each press release page https://www.federalreserve.gov/newsevents/pressreleases/monetary<YYYYMMDD>a.htm
         ("For release at 2:00 p.m. EST/EDT"); scheduled meetings only (the two unscheduled March-2020 emergency actions are excluded).
  CPI/NFP: https://www.bls.gov/schedule/<YYYY>/home.htm  rows 'Consumer Price Index for ..' and 'Employment Situation for ..'
         (2020..2026; release time column, Eastern Time).
Window: 2020-01-01 .. 2026-12-31 (future rows are kept and flagged by date so live events can be pre-registered).
Usage: python3 fetch_events.py [--force]
"""
import re, os, sys, csv, html, time, datetime as dt, requests
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, "data", "raw")
UA = {"User-Agent": "crypto-backtester-research/1.0 (public schedule pages; non-commercial research)"}
force = "--force" in sys.argv
MONTHS = {m: i + 1 for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"])}

def get(url, name):
    p = os.path.join(RAW, name)
    if os.path.exists(p) and not force: return open(p).read()
    for a in range(5):
        r = requests.get(url, headers=UA, timeout=40)
        if r.status_code == 200:
            open(p, "w").write(r.text); time.sleep(0.4); return r.text
        time.sleep(1 + a)
    return None

def text(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h)))

MON3 = {m[:3]: i for m, i in MONTHS.items()}

def fomc():
    """Scheduled FOMC statement dates (= last day of each two-day meeting), 2020-01-01..2026-12-31."""
    out = set()
    t = text(get("https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm", "fomccalendars.html"))
    for m in re.finditer(r"(\d{4}) FOMC Meetings(.*?)(?=\d{4} FOMC Meetings|$)", t):
        yr = int(m.group(1))
        if yr < 2021 or yr > 2026: continue
        # ranges like 'January 26-27', 'Jan/Feb 31-1', 'Oct/Nov 31-1'; minutes-release dates carry a comma and no dash, so they never match
        for mm in re.finditer(r"([A-Z][a-z]{2,8})(?:/([A-Z][a-z]{2,8}))? (\d{1,2})-(\d{1,2})", m.group(2)):
            mon = MON3[(mm.group(2) or mm.group(1))[:3]]
            out.add(dt.date(yr, mon, int(mm.group(4))))
    t = text(get("https://www.federalreserve.gov/monetarypolicy/fomchistorical2020.htm", "fomchistorical2020.html"))
    for mm in re.finditer(r"([A-Z][a-z]{2,8}) (\d{1,2})-(\d{1,2}) Meeting - 2020", t):
        out.add(dt.date(2020, MONTHS[mm.group(1)], int(mm.group(3))))
    return sorted(out)

def fomc_time(d):
    url = f"https://www.federalreserve.gov/newsevents/pressreleases/monetary{d:%Y%m%d}a.htm"
    h = get(url, f"fomc_{d:%Y%m%d}.html")
    if h is None: return None, url
    m = re.search(r"For release at (\d{1,2}:\d{2}) ?([ap])\.m\.", text(h), re.I)
    if not m: return None, url
    hh, mm_ = map(int, m.group(1).split(":")); 
    if m.group(2).lower() == "p" and hh != 12: hh += 12
    return f"{hh:02d}:{mm_:02d}", url

def bls():
    out = []
    for yr in range(2020, 2027):
        url = f"https://www.bls.gov/schedule/{yr}/home.htm"
        t = get(url, f"bls_schedule_{yr}.html")
        if t is None: print("MISSING", url); continue
        t = text(t)
        for m in re.finditer(r"(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), (\w+) (\d{1,2}), (\d{4}) \| (\d{1,2}:\d{2} [AP]M) \| (Consumer Price Index|Employment Situation) for", t):
            pass
        # page text has no pipes after tag stripping: parse by pattern with spaces
        for m in re.finditer(r"(?:Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday), (\w+) (\d{1,2}), (\d{4}) (\d{1,2}:\d{2} [AP]M) (Consumer Price Index|Employment Situation) for ([A-Za-z]+ \d{4})", t):
            mon, day, y, tm, kind, ref = m.groups()
            d = dt.date(int(y), MONTHS[mon], int(day))
            hh, mi = map(int, tm.split()[0].split(":")); 
            if tm.endswith("PM") and hh != 12: hh += 12
            out.append(("CPI" if kind.startswith("Consumer") else "NFP", d, f"{hh:02d}:{mi:02d}", url, ref))
    return out

if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    rows = []
    for d in fomc():
        tm, url = fomc_time(d)
        if tm:
            note = ""
        elif d.isoformat() == "2026-12-09":
            # Amendment 4: this meeting's 14:00 ET time is verified (Overseer 3, Fed calendar JSON). Do not relabel it unverified if this file is rerun.
            note = "statement time 14:00 ET (2:00 p.m. ET) verified 2026-12-03 (Overseer 3: Fed calendar JSON; press conference 2:30 p.m. ET); no press release yet (future meeting)"
        else:
            note = "no press release yet (future meeting); 14:00 ET is the convention, unverified"
        rows.append(("FOMC", d, tm or "14:00", url, note))
    rows += bls()
    rows.sort(key=lambda r: (r[1], r[0]))
    with open(os.path.join(HERE, "data", "events.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["event", "date", "time_et", "source_url", "note"])
        for r in rows: w.writerow([r[0], r[1].isoformat(), r[2], r[3], r[4]])
    import collections
    c = collections.Counter((r[0], r[1].year) for r in rows)
    for k in sorted(c): print(k, c[k])
