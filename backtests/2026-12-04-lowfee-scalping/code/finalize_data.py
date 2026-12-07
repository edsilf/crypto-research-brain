#!/usr/bin/env python3
"""Data bookkeeping (no strategy): per coin-year rows/gaps/flat bars, coin start dates, Kraken 1m spot-check, DATA-QUALITY.md/.json,
MANIFEST.sha256, DATA-COMPLETE.json. Safe to re-run while the pull is in progress (reports what exists)."""
import os, sys, json, glob, hashlib, datetime as dt
import numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_1m as F
CUTOFF = F.epoch("2026-12-04T23:00:00Z")
COINS = ["BTC-USD", "ETH-USD", "SOL-USD"]
def iso(ts): return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).strftime("%Y-%m-%d %H:%M")
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def gaps(times_sorted, lo, hi):
    """missing-minute runs inside [lo, hi): returns (missing_minutes, n_runs, longest, runs_ge_60, runs_ge_1440)"""
    t = np.asarray(times_sorted, np.int64)
    if len(t) == 0: return (int((hi - lo) // 60), 1, int((hi - lo) // 60), 1, int((hi - lo) // 60 >= 1440))
    d = np.diff(t) // 60 - 1; runs = d[d > 0]
    head = int((t[0] - lo) // 60); tail = int((hi - 60 - t[-1]) // 60)
    runs = np.r_[runs, [x for x in (head, tail) if x > 0]]
    return (int(runs.sum()), int(len(runs)), int(runs.max()) if len(runs) else 0, int((runs >= 60).sum()), int((runs >= 1440).sum()))

def main():
    out = {"generated": dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z"), "cutoff_utc": "2026-12-04T23:00:00Z", "coinyears": [], "coins": {}}
    expected = []
    for c in COINS:
        ft = F.epoch(F.STARTS[c] + "T00:00:00Z")
        for y in range(2017, 2027):
            if F.year_chunks(y, CUTOFF, ft): expected.append((c, y))
    missing_files = []
    for c in COINS:
        firsts = []; tot = 0; req_tot = 0
        for y in range(2017, 2027):
            p = os.path.join(ROOT, "data", "coinbase", c, f"{c}-1m-{y}.parquet")
            rl = os.path.join(ROOT, "data", "reqlog", f"{c}-{y}.jsonl")
            nreq = nfail = 0
            if os.path.exists(rl):
                for l in open(rl):
                    j = json.loads(l); nreq += 1; nfail += (not j.get("ok"))
            if not os.path.exists(p):
                if (c, y) in expected: missing_files.append(f"{c}-{y}")
                continue
            d = pd.read_parquet(p); t = d.time.values
            ft = F.epoch(F.STARTS[c] + "T00:00:00Z")
            lo = max(F.epoch(f"{y}-01-01T00:00:00Z"), ft); hi = min(F.epoch(f"{y+1}-01-01T00:00:00Z"), CUTOFF)
            first = int(t[0]) if len(t) else None
            lo_eff = lo if y > 2017 or c != "SOL-USD" else lo
            miss, runs, longest, r60, r1440 = gaps(t, lo, hi)
            flat = int(((d.open == d.high) & (d.high == d.low) & (d.low == d.close)).sum()); zv = int((d.volume == 0).sum())
            neg = int(((d.high < d.low) | (d.close > d.high) | (d.close < d.low) | (d.open > d.high) | (d.open < d.low)).sum())
            exp_min = int((hi - lo) // 60)
            row = {"coin": c, "year": y, "rows": int(len(d)), "expected_minutes": exp_min, "missing_minutes": miss, "gap_runs": runs, "longest_gap_min": longest,
                   "gap_runs_ge60min": r60, "gap_runs_ge1day": r1440, "flat_bars": flat, "zero_volume_bars": zv, "ohlc_inconsistent_bars": neg,
                   "first_bar_utc": iso(first) if first else None, "last_bar_utc": iso(t[-1]) if len(t) else None, "requests": nreq, "failed_requests": nfail,
                   "file_sha256": sha(p)}
            out["coinyears"].append(row); tot += len(d); req_tot += nreq
            if first: firsts.append(first)
        out["coins"][c] = {"first_bar_utc": iso(min(firsts)) if firsts else None, "rows_total": tot, "requests_total": req_tot}
    # Kraken spot-check (latest 1m OHLC snapshot vs Coinbase 2026)
    kr = {}
    for cb, kp in (("BTC-USD", "XBTUSD"), ("ETH-USD", "ETHUSD"), ("SOL-USD", "SOLUSD")):
        fs = sorted(glob.glob(os.path.join(ROOT, "data", "kraken", f"kraken-OHLC-1m-{kp}-*.json")))
        p26 = os.path.join(ROOT, "data", "coinbase", cb, f"{cb}-1m-2026.parquet")
        if not fs or not os.path.exists(p26): kr[cb] = "not measured (file missing)"; continue
        j = json.load(open(fs[-1])); key = [k for k in j["result"] if k != "last"][0]
        k = pd.DataFrame(j["result"][key], columns=["time", "open", "high", "low", "close", "vwap", "volume", "count"]).astype({"time": "int64", "close": float, "open": float, "high": float, "low": float, "volume": float})
        k = k.iloc[:-1]  # drop in-progress bar
        cbd = pd.read_parquet(p26)
        m = k.merge(cbd, on="time", suffixes=("_k", "_c"))
        if len(m) < 10: kr[cb] = "not measured (overlap < 10 bars)"; continue
        bps = (m.close_k / m.close_c - 1) * 1e4
        rk = np.diff(np.log(m.close_k.values)); rc = np.diff(np.log(m.close_c.values))
        kr[cb] = {"kraken_file": os.path.basename(fs[-1]), "overlap_bars": int(len(m)), "median_abs_close_diff_bps": float(np.median(np.abs(bps))),
                  "p95_abs_close_diff_bps": float(np.quantile(np.abs(bps), .95)), "max_abs_close_diff_bps": float(np.abs(bps).max()),
                  "mean_signed_close_diff_bps": float(bps.mean()), "corr_1m_log_returns": float(np.corrcoef(rk, rc)[0, 1]),
                  "kraken_bars_in_snapshot": int(len(k)), "kraken_first": iso(k.time.iloc[0]), "kraken_last": iso(k.time.iloc[-1])}
    out["kraken_spotcheck"] = kr
    out["expected_coinyears"] = len(expected); out["present_coinyears"] = len(out["coinyears"]); out["missing_coinyears"] = missing_files
    json.dump(out, open(os.path.join(ROOT, "data-quality.json"), "w"), indent=1)
    L = ["# DATA-QUALITY (Coinbase Exchange 1m candles; measured by code/finalize_data.py; nothing filled)", "",
         f"Generated {out['generated']}. Frozen cutoff {out['cutoff_utc']}. Coinbase SPOT is a proxy for Hyperliquid PERPS. Gaps = minutes with no candle (Coinbase emits no candle without trades); flat bar = open=high=low=close; none were filled or removed.", "",
         f"Coin-years expected {out['expected_coinyears']}, present {out['present_coinyears']}, missing: {', '.join(missing_files) or 'none'}", "",
         "## Coin start (first bar) and totals"]
    for c, v in out["coins"].items(): L.append(f"- {c}: first bar {v['first_bar_utc']} UTC, rows {v['rows_total']}, requests {v['requests_total']}")
    L += ["", "## Per coin-year", "", "| coin | year | rows | expected min | missing min | gap runs | longest gap (min) | runs >=60m | runs >=1d | flat bars | zero-vol | OHLC-inconsistent | first bar | last bar | requests | failed |", "|" + "---|" * 16]
    for r in out["coinyears"]:
        L.append(f"| {r['coin']} | {r['year']} | {r['rows']} | {r['expected_minutes']} | {r['missing_minutes']} | {r['gap_runs']} | {r['longest_gap_min']} | {r['gap_runs_ge60min']} | {r['gap_runs_ge1day']} | {r['flat_bars']} | {r['zero_volume_bars']} | {r['ohlc_inconsistent_bars']} | {r['first_bar_utc']} | {r['last_bar_utc']} | {r['requests']} | {r['failed_requests']} |")
    L += ["", "## Kraken public 1m OHLC spot-check (Kraken serves only the latest ~720 one-minute bars; compared on overlapping minutes with Coinbase 2026)"]
    for c, v in kr.items(): L.append(f"- {c}: {json.dumps(v)}")
    open(os.path.join(ROOT, "DATA-QUALITY.md"), "w").write("\n".join(L) + "\n")
    complete = (not missing_files) and all(r["failed_requests"] == 0 for r in out["coinyears"]) and out["present_coinyears"] == out["expected_coinyears"]
    # MANIFEST
    paths = []
    for sub in ("data/coinbase", "data/kraken", "data/hl_funding", "data/partial", "data/reqlog", "fees"):
        for dp, _, fn in os.walk(os.path.join(ROOT, sub)):
            for f in fn: paths.append(os.path.join(dp, f))
    paths.sort()
    with open(os.path.join(ROOT, "MANIFEST.sha256"), "w") as f:
        for p in paths: f.write(f"{sha(p)}  {os.path.relpath(p, ROOT)}\n")
    json.dump({"complete": bool(complete), "checked": out["generated"], "files_in_manifest": len(paths), "missing": missing_files}, open(os.path.join(ROOT, "data", "DATA-COMPLETE.json"), "w"))
    print("complete", complete, "coin-years", out["present_coinyears"], "/", out["expected_coinyears"], "manifest files", len(paths))
if __name__ == "__main__": main()
