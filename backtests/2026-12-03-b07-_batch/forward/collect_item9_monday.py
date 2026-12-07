#!/usr/bin/env python3
"""Monday collector for item 9 (Strategy / MSTR BTC-purchase 8-Ks).
Public, keyless: SEC EDGAR submissions + 8-K documents (User-Agent required) and Coinbase/Kraken public BTC prices.
Uses the item-9 plan parser plus Amendment 1 (BTC Update table).
Registered start: each Monday from 2026-12-07. Refuses to write a forward log before that date.
Record-only (F3). No trades, no orders, no accounts.
Usage: python3 collect_item9_monday.py [--dry-run]
"""
import argparse, hashlib, json, re, html, sys, time, datetime as dt
from pathlib import Path
from zoneinfo import ZoneInfo
import requests

START = dt.datetime(2026, 12, 7, tzinfo=ZoneInfo("America/Denver"))
HERE = Path(__file__).resolve().parent
LOGDIR = HERE / "item9_monday"
UA = {"User-Agent": "the Owner Research [email redacted]", "Accept-Encoding": "gzip, deflate"}
# Placeholder contact string in the User-Agent, same as the backtest fetch (Overseer 1 noted it is a placeholder, not a verified mailbox).
PAT = re.compile(r'(acquired|purchased)[^.]{0,200}?bitcoin|bitcoin[^.]{0,200}?(acquired|purchased)', re.I)
AMT = re.compile(r'approximately\s+[0-9][0-9,]*\s+bitcoins?', re.I)
TAB = re.compile(r'BTC (?:Acquired|Purchased)[^$]{0,400}?Average Purchase Price(?: \(\d\))? ([0-9][0-9,]*) \$')

def now_pair():
    utc = dt.datetime.now(dt.timezone.utc)
    mst = utc.astimezone(ZoneInfo("America/Denver"))
    return utc, mst

def classify(text):
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text)))
    a = bool(PAT.search(t)) and bool(AMT.search(t))
    m = TAB.search(t[t.find("BTC Update"):]) if "BTC Update" in t else None
    b = bool(m and int(m.group(1).replace(",", "")) > 0)
    return {"sentence_regex": a, "btc_update_table_positive": b, "purchase": bool(a or b), "table_amount": (int(m.group(1).replace(",", "")) if m and b else (0 if m else None))}

def get(session, url):
    for a in range(6):
        r = session.get(url, timeout=60)
        if r.status_code == 200:
            return r
        time.sleep(2 + 2 * a)
    raise RuntimeError(f"{url} -> {r.status_code}")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dry-run", action="store_true"); args = ap.parse_args()
    utc, mst = now_pair()
    print(f"collect_item9_monday: now {mst.isoformat()} ({utc.strftime('%Y-%m-%d %H:%M:%S UTC')}); registered start {START.isoformat()}")
    if mst < START and not args.dry_run:
        print("REFUSE: will not write a forward log before the registered start 2026-12-07 America/Denver (first Monday).")
        return 2
    if args.dry_run:
        print("DRY-RUN: public GETs only; will not write under", LOGDIR)
    else:
        LOGDIR.mkdir(parents=True, exist_ok=True)
    S = requests.Session(); S.headers.update(UA)
    sub = get(S, "https://data.sec.gov/submissions/CIK0001050446.json")
    h_sub = hashlib.sha256(sub.content).hexdigest()
    print(f"  EDGAR submissions: {len(sub.content)} bytes sha256={h_sub}")
    data = sub.json(); recent = data["filings"]["recent"]
    # last few 8-Ks (dry-run: do not fetch every history)
    rows = []
    for i, form in enumerate(recent["form"]):
        if form == "8-K":
            rows.append(dict(acc=recent["accessionNumber"][i], filingDate=recent["filingDate"][i],
                             accepted=recent["acceptanceDateTime"][i], doc=recent["primaryDocument"][i]))
    rows = sorted(rows, key=lambda x: x["filingDate"], reverse=True)[:5]
    classified = []
    for x in rows:
        url = f"https://www.sec.gov/Archives/edgar/data/1050446/{x['acc'].replace('-', '')}/{x['doc']}"
        r = get(S, url); time.sleep(0.3)
        c = classify(r.text); c.update(x); c["doc_sha256"] = hashlib.sha256(r.content).hexdigest(); c["bytes"] = len(r.content)
        classified.append(c)
        print(f"  8-K {x['filingDate']} {x['acc']} purchase={c['purchase']} table={c['btc_update_table_positive']} sha256={c['doc_sha256'][:16]}…")
    # public prices (Coinbase + Kraken), keyless
    cb = requests.get("https://api.exchange.coinbase.com/products/BTC-USD/ticker", timeout=30)
    kr = requests.get("https://api.kraken.com/0/public/Ticker", params={"pair": "XBTUSD"}, timeout=30)
    print(f"  Coinbase BTC-USD ticker HTTP {cb.status_code} sha256={hashlib.sha256(cb.content).hexdigest()[:16]}…")
    print(f"  Kraken XBTUSD ticker HTTP {kr.status_code} sha256={hashlib.sha256(kr.content).hexdigest()[:16]}…")
    rec = {"fetched_at_utc": utc.isoformat(), "fetched_at_america_denver": mst.isoformat(), "dry_run": bool(args.dry_run),
           "submissions_sha256": h_sub, "recent_8k_sample": classified,
           "coinbase_ticker_sha256": hashlib.sha256(cb.content).hexdigest(),
           "kraken_ticker_sha256": hashlib.sha256(kr.content).hexdigest()}
    if args.dry_run:
        print("DRY-RUN complete: no files written to", LOGDIR)
        return 0
    day = mst.strftime("%Y-%m-%dT%H%M%S")
    (LOGDIR / f"{day}-snapshot.json").write_text(json.dumps(rec, indent=2))
    (LOGDIR / f"{day}-submissions.json").write_bytes(sub.content)
    print("wrote", LOGDIR / f"{day}-snapshot.json")
    return 0

if __name__ == "__main__":
    sys.exit(main())
