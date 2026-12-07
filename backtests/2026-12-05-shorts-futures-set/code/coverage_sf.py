"""DATA STEP: coverage of the raw funding and OKX candle files + data/MANIFEST.sha256. Computes NO strategy statistic (no return, no P&L,
no rule output): only record counts, first/last times, gaps, and archive-vs-recent overlap agreement. Writes data/COVERAGE.md, data/coverage.json."""
import sys, json, hashlib
from pathlib import Path
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
CODE = Path(__file__).resolve().parent; SET = CODE.parent; sys.path.insert(0, str(CODE)); sys.dont_write_bytecode = True
import numpy as np, pandas as pd
import sf_params as P, sf_carry as CY
H, D = P.H, P.D; DEN = ZoneInfo("America/Denver")
def u(t): return datetime.fromtimestamp(int(t), timezone.utc).strftime("%Y-%m-%d %H:%M UTC") if t is not None else "-"
def cov(T, a, b, step):
    T = np.asarray(T); T = T[(T > a) & (T <= b)]
    return round(len(T) / max(1, (b - a) / step), 3) if len(T) else 0.0
def main():
    out = {}; rows = []
    for src, step in (("okx", 8 * H), ("hl", H), ("kraken", H)):
        for c in P.LB_UNIVERSE:
            T, r = CY.LOADERS[src](c)
            if len(T) == 0: rows.append((src, c, 0, None, None, None, "-", "-", "-", "no data")); continue
            gaps = np.diff(T).max() / H if len(T) > 1 else None
            first = int(T[0]); last = int(T[-1])
            gaps_in = lambda a, b: (np.diff(np.concatenate([[a], T[(T > a) & (T <= b)], [b]])).max() / H)
            covA = "yes" if first <= P.FW_START + D and gaps_in(P.FW_START, P.SPLIT) <= 24 else ("partial" if first < P.SPLIT else "no")
            covB = "yes" if first <= P.SPLIT + D and gaps_in(P.SPLIT, P.END_EXCL) <= 24 and last >= P.END_EXCL - D else ("partial" if last > P.SPLIT and first < P.END_EXCL else "no")
            note = ""
            if src == "okx" and covA != "yes": note = "short leg allowed only from first record + 1 day (point-in-time coverage rule)"
            if src == "kraken": note = "descriptive only (API serves 2025-12-03 onward; no paging)"
            rows.append((src, c, len(T), u(first), u(last), round(float(gaps), 1) if gaps is not None else None, covA, covB, f"{cov(T, P.FW_START, P.SPLIT, step)}/{cov(T, P.SPLIT, P.END_EXCL, step)}", note))
    # OKX archive vs recent API overlap agreement
    ov = []
    for c in P.LB_UNIVERSE:
        a = SET / "data" / "funding" / "okx" / f"{c}.csv"; b = SET / "data" / "funding" / "okx" / f"{c}.recent.csv"
        if not (a.exists() and b.exists()): continue
        A = pd.read_csv(a); B = pd.read_csv(b); m = A.merge(B, on="funding_time_ms", suffixes=("_a", "_b"))
        if len(m): ov.append((c, len(m), float((m.funding_rate_a - m.realized_rate).abs().max())))
    cand = []
    import sf_data as SD
    for c in P.MAJORS:
        for it in ("SPOT", "SWAP"):
            df = SD.okx_1h(c, it); ts = df.ts.values
            w = ts[(ts >= P.FW_START - 8 * D) & (ts < P.END_EXCL)]
            exp = (P.END_EXCL - (P.FW_START - 8 * D)) // H
            arc = pd.read_parquet(SET / "data" / "okx-candles" / f"{c}-{it}-1h.parquet"); rec = pd.read_csv(SET / "data" / "okx-candles" / f"{c}-{it}-1h.recent.csv")
            mm = arc.merge(rec[rec.confirm == 1], on="ts", suffixes=("_a", "_r"))
            agree = float((mm.c_a / mm.c_r - 1).abs().max()) if len(mm) else None
            cand.append((c, it, u(ts.min()), u(ts.max()), int(exp - len(w)), len(mm), agree))
    out = dict(funding=rows, okx_overlap=ov, candles=cand, window=dict(FW_START=u(P.FW_START), SPLIT=u(P.SPLIT), END_EXCL=u(P.END_EXCL)))
    (SET / "data" / "coverage.json").write_text(json.dumps(out, indent=1, default=str))
    L = ["# Funding / candle coverage (data step; no strategy statistic)", "", f"Written {datetime.now(DEN).strftime('%Y-%m-%d %H:%M %Z')} by code/coverage_sf.py. Window {u(P.FW_START)} .. {u(P.SPLIT)} (Block A) .. {u(P.END_EXCL)} (Block B, excl).", "",
         "Block A/B = 'yes' when the series starts by the block start + 1 day with no gap > 24 h inside the block (B also needs a record in the last day). Fill = records / expected settlements (OKX 8 h, HL and Kraken 1 h) in A / B.", "",
         "| venue | coin | records | first | last | max gap h | Block A | Block B | fill A/B | note |", "|---|---|---|---|---|---|---|---|---|---|"]
    L += ["| " + " | ".join(str(x) for x in r) + " |" for r in rows]
    L += ["", "OKX archive (funding_rate) vs recent API (realizedRate) on overlapping settlements: " + "; ".join(f"{c} n={n} max|diff|={d:.3g}" for c, n, d in ov), "",
          "| OKX 1h candles | inst | first | last | missing hours in window (incl. 8-day warm-up) | archive/recent overlap bars | max close rel diff |", "|---|---|---|---|---|---|---|"]
    L += [f"| {c} | {it} | {a} | {b} | {m} | {n} | {g} |" for c, it, a, b, m, n, g in cand]
    (SET / "data" / "COVERAGE.md").write_text("\n".join(L) + "\n")
    # MANIFEST
    files = sorted(p for p in (SET / "data").rglob("*") if p.is_file() and p.name not in ("MANIFEST.sha256",) and "okx-candles-raw" not in p.parts[-2:] and p.suffix != ".log")
    man = ["# sha256 of every data file used by the shorts-futures set (paths relative to the set folder). okx-raw/ and okx-candles-raw/ zips included."]
    for p in files: man.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(SET)}")
    for p in sorted((SET / "data" / "okx-candles-raw").rglob("*")):
        if p.is_file(): man.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(SET)}")
    (SET / "data" / "MANIFEST.sha256").write_text("\n".join(man) + "\n")
    print("files", len(man) - 1, "manifest sha", hashlib.sha256((SET / "data" / "MANIFEST.sha256").read_bytes()).hexdigest())
main()
