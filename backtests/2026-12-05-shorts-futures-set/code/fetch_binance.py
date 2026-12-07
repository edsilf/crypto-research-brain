"""Binance Vision public archive fetcher (data.binance.vision; dataset terms snapshot terms/amend-fc/). DATA ONLY for FUNDING-CARRY
amendments FC-1/FC-2 (the Owner’s 00:58 MST rule change). Plain HTTPS GETs with the default curl/urllib client; no proxy, no header spoofing,
max 2 threads, polite pacing. Each zip is verified against the S3 listing ETag (MD5) when the ETag is a plain MD5.
Stages:
  list      -> data-binance/listing/{um,spot}-symbols.json (all symbols incl. delisted, from the S3 bucket listing)
  um1d      -> USDT-margined perpetual 1d klines (all months listed) for the liquidity rule
  spotlist  -> per-symbol spot 1h key listings for USDT pairs that could match a perp
  members   -> for symbols in data-binance/universe/MEMBERS.txt: perp 1h, spot 1h, fundingRate monthly
Usage: nice -n 19 python3 code/fetch_binance.py <stage> [...]"""
import sys, json, time, hashlib, re, threading, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
SET = Path(__file__).resolve().parent.parent; OUT = SET / "data-binance"
S3 = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"; WEB = "https://data.binance.vision/"
NS = {"s": "http://s3.amazonaws.com/doc/2006-03-01/"}
LOG = OUT / "fetch-log.tsv"; _lk = threading.Lock()
LAST_MONTH = "2026-11"                                  # last complete monthly archive month at fetch time (Dec 2026 not published)

def get(url, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=60) as r: return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 404, 451): return e.code, b""
            time.sleep(2 * (k + 1))
        except Exception:
            time.sleep(2 * (k + 1))
    return -1, b""

def s3_list(prefix, delim=None):
    keys, prefixes, marker = [], [], ""
    while True:
        q = {"prefix": prefix}
        if delim: q["delimiter"] = delim
        if marker: q["marker"] = marker
        st, b = get(S3 + "?" + urllib.parse.urlencode(q))
        if st != 200: raise RuntimeError(f"list {prefix} -> {st}")
        x = ET.fromstring(b)
        for c in x.findall("s:Contents", NS): keys.append((c.find("s:Key", NS).text, c.find("s:ETag", NS).text.strip('"'), int(c.find("s:Size", NS).text)))
        for p in x.findall("s:CommonPrefixes", NS): prefixes.append(p.find("s:Prefix", NS).text)
        if x.find("s:IsTruncated", NS).text != "true": break
        marker = x.find("s:NextMarker", NS).text if x.find("s:NextMarker", NS) is not None else (keys[-1][0] if keys else prefixes[-1])
        time.sleep(0.2)
    return keys, prefixes

def fetch_key(key, etag, dest):
    if dest.exists() and (("-" in etag) or hashlib.md5(dest.read_bytes()).hexdigest() == etag): return "have"
    st, b = get(WEB + urllib.parse.quote(key)); time.sleep(0.05)   # percent-encode non-ASCII symbol names (e.g. 币安人生USDT); same host, same object key
    if st != 200: res = f"http{st}"
    elif "-" not in etag and hashlib.md5(b).hexdigest() != etag: res = "md5_mismatch"
    else:
        dest.parent.mkdir(parents=True, exist_ok=True); dest.write_bytes(b); res = "ok"
    with _lk:
        with open(LOG, "a") as f: f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S %Z')}\t{key}\t{res}\n")
    return res

def month_of(key):
    m = re.search(r"-(\d{4}-\d{2})\.zip$", key); return m.group(1) if m else None

def fetch_series(sym_prefix, dest_dir, months_max=LAST_MONTH):
    keys, _ = s3_list(sym_prefix)
    zs = [(k, e) for k, e, _ in keys if k.endswith(".zip") and (month_of(k) or "9999") <= months_max]
    lst = dest_dir / "_listing.json"; dest_dir.mkdir(parents=True, exist_ok=True)
    lst.write_text(json.dumps([dict(key=k, etag=e) for k, e in zs], indent=0))
    return [(k, e, dest_dir / Path(k).name) for k, e in zs]

def run(jobs):
    res = {}
    with ThreadPoolExecutor(max_workers=2) as ex:
        for r in ex.map(lambda j: fetch_key(*j), jobs): res[r] = res.get(r, 0) + 1
    return res

def stage_list():
    (OUT / "listing").mkdir(parents=True, exist_ok=True)
    _, um = s3_list("data/futures/um/monthly/klines/", "/"); um = sorted(p.split("/")[-2] for p in um)
    _, sp = s3_list("data/spot/monthly/klines/", "/"); sp = sorted(p.split("/")[-2] for p in sp)
    (OUT / "listing" / "um-symbols.json").write_text(json.dumps(um)); (OUT / "listing" / "spot-symbols.json").write_text(json.dumps(sp))
    print("um", len(um), "spot", len(sp))

def um_perp_usdt(um): return [s for s in um if s.endswith("USDT") and "_" not in s]

def stage_um1d():
    um = json.loads((OUT / "listing" / "um-symbols.json").read_text()); syms = um_perp_usdt(um); jobs = []
    for i, s in enumerate(syms):
        jobs += fetch_series(f"data/futures/um/monthly/klines/{s}/1d/", OUT / "um-1d" / s)
        if i % 50 == 0: print("listed", i, len(syms), flush=True)
    print("um1d jobs", len(jobs), flush=True); print(run(jobs), flush=True)

MULT = [(re.compile(r"^1000000(.+)USDT$"), 1e6), (re.compile(r"^1M(.+)USDT$"), 1e6), (re.compile(r"^1000(.+)USDT$"), 1e3)]
def spot_candidates(perp, spot_set):
    """spot pair for a perp: identical symbol first (multiplier 1), else the stripped base with the prefix multiplier"""
    out = []
    if perp in spot_set: out.append((perp, 1.0))
    for rx, m in MULT:
        g = rx.match(perp)
        if g and (g.group(1) + "USDT") in spot_set: out.append((g.group(1) + "USDT", m)); break
    return out

def stage_spotlist():
    um = json.loads((OUT / "listing" / "um-symbols.json").read_text()); sp = set(json.loads((OUT / "listing" / "spot-symbols.json").read_text()))
    m = {}
    for i, p in enumerate(um_perp_usdt(um)):
        for s, mult in spot_candidates(p, sp):
            keys, _ = s3_list(f"data/spot/monthly/klines/{s}/1h/")
            m.setdefault(p, []).append(dict(spot=s, mult=mult, months=sorted(month_of(k) for k, _, _ in keys if k.endswith(".zip"))))
        if i % 50 == 0: print("spotlist", i, flush=True)
    (OUT / "listing" / "perp-spot-map.json").write_text(json.dumps(m, indent=0)); print("mapped", len(m))

def stage_members():
    mem = [l.split("\t") for l in (OUT / "universe" / "MEMBERS.txt").read_text().split("\n") if l.strip() and not l.startswith("#")]
    jobs = []
    for perp, spot in mem:
        jobs += fetch_series(f"data/futures/um/monthly/klines/{perp}/1h/", OUT / "um-1h" / perp)
        jobs += fetch_series(f"data/futures/um/monthly/fundingRate/{perp}/", OUT / "funding" / perp)
        jobs += fetch_series(f"data/spot/monthly/klines/{spot}/1h/", OUT / "spot-1h" / spot)
    print("members jobs", len(jobs), flush=True); print(run(jobs), flush=True)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for st in sys.argv[1:]:
        t0 = time.time(); print("== stage", st, time.strftime("%H:%M:%S"), flush=True)
        {"list": stage_list, "um1d": stage_um1d, "spotlist": stage_spotlist, "members": stage_members}[st]()
        print("== done", st, round(time.time() - t0), "s", flush=True)
