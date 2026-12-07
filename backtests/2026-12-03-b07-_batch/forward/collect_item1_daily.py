#!/usr/bin/env python3
"""Daily DefiLlama stablecoin-supply pull for item 1 / (g).
Public, keyless. Saves raw JSON with fetch time (UTC and America/Denver) and sha256.
Registered start: entry dates from 2026-12-05 (F2 plan). Refuses to write a forward log before that date.
F2 (USDC_BTC) is SHELVED (Amendment 3, sha256 c83e166b…451c): this collector does not score F2.
It only archives the series that (g) also needs. No trades, no orders, no accounts.
Usage: python3 collect_item1_daily.py [--dry-run]
"""
import argparse, hashlib, json, sys, datetime as dt
from pathlib import Path
from zoneinfo import ZoneInfo
import requests

START = dt.datetime(2026, 12, 5, tzinfo=ZoneInfo("America/Denver"))
HERE = Path(__file__).resolve().parent
LOGDIR = HERE / "item1_defillama_daily"
URLS = {
    "all": "https://stablecoins.llama.fi/stablecoincharts/all",
    "usdt": "https://stablecoins.llama.fi/stablecoincharts/all?stablecoin=1",
    "usdc": "https://stablecoins.llama.fi/stablecoincharts/all?stablecoin=2",
}

def now_pair():
    utc = dt.datetime.now(dt.timezone.utc)
    mst = utc.astimezone(ZoneInfo("America/Denver"))
    return utc, mst

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dry-run", action="store_true"); args = ap.parse_args()
    utc, mst = now_pair()
    print(f"collect_item1_daily: now {mst.isoformat()} ({utc.strftime('%Y-%m-%d %H:%M:%S UTC')}); registered start {START.isoformat()}")
    if mst < START and not args.dry_run:
        print("REFUSE: will not write a forward log before the registered start 2026-12-05 America/Denver.")
        return 2
    if args.dry_run:
        print("DRY-RUN: will fetch public endpoints and print hashes; will not write under", LOGDIR)
    else:
        LOGDIR.mkdir(parents=True, exist_ok=True)
    manifest = {"fetched_at_utc": utc.isoformat(), "fetched_at_america_denver": mst.isoformat(), "dry_run": bool(args.dry_run), "files": {}}
    for name, url in URLS.items():
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        raw = r.content
        h = hashlib.sha256(raw).hexdigest()
        day = mst.strftime("%Y-%m-%d")
        fn = f"{day}T{mst.strftime('%H%M%S')}-{name}.json"
        manifest["files"][name] = {"url": url, "bytes": len(raw), "sha256": h, "filename": fn, "http": r.status_code}
        print(f"  {name}: {len(raw)} bytes sha256={h}")
        if not args.dry_run:
            (LOGDIR / fn).write_bytes(raw)
    if args.dry_run:
        print("DRY-RUN complete: no files written to", LOGDIR)
        print(json.dumps(manifest, indent=2))
        return 0
    man_path = LOGDIR / f"{mst.strftime('%Y-%m-%dT%H%M%S')}-manifest.json"
    man_path.write_text(json.dumps(manifest, indent=2))
    print("wrote", man_path)
    return 0

if __name__ == "__main__":
    sys.exit(main())
