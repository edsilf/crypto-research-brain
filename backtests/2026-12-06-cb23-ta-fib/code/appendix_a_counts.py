"""CB-23 Appendix A: Block A trade COUNTS only (no price outcome, return, win rate or statistic is computed or written).
Reads only bars whose open is before 2024-01-01 00:00 UTC (loader truncate_a=True). Run after the PREREG rows are logged."""
import sys, json, hashlib, datetime
sys.path.insert(0, "<brain-root>/backtests/2026-12-06-cb23-ta-fib/code")
import numpy as np, cb23_data as D, cb23_sets as X
OUT = "<brain-root>/backtests/2026-12-06-cb23-ta-fib/APPENDIX-A-counts.json"
d1 = D.load("1d", truncate_a=True); dh = D.load("1h", truncate_a=True)
def cnt(rows):
    rows = np.asarray(rows); return int((rows[:, 2] >= 0).sum()) if len(rows) else 0, int((rows[:, 2] < 0).sum()) if len(rows) else 0
def flag(n): return "UNDERPOWERED (n < 100)" if n < 100 else ("AT-RISK (n < 240)" if n < 240 else "ok")
res = {}
def rec(setname, cfg, per):
    n = sum(v[0] for v in per.values()); cz = sum(v[1] for v in per.values())
    res.setdefault(setname, []).append(dict(cfg=cfg, BTC=per["BTC"][0], ETH=per["ETH"][0], pooled=n, censored=cz, flag=flag(n)))
for cfg in X.tl_grid(): rec("TL", cfg, {c: cnt(X.tl_trades(d1[c], cfg)) for c in D.COINS})
for cfg in X.ch_grid(): rec("CH", cfg, {c: cnt(X.ch_trades(d1[c], cfg)) for c in D.COINS})
for cfg in X.wt_grid(): rec("WT", cfg, {c: cnt(X.wt_trades(d1[c], cfg)) for c in D.COINS})
for cfg in X.dow_grid():
    r = X.dow_trades_both(d1, cfg); rec("DOW", cfg, {c: cnt(r[c][0]) for c in D.COINS})
ny = {c: X.ny_days(dh[c]) for c in D.COINS}
for cfg in X.vr_grid():
    src = ny if cfg["day"] == "ny" else d1
    rec("VR", cfg, {c: cnt(X.vr_trades(src[c], cfg)) for c in D.COINS})
for cfg in X.FIB_GRID:
    if cfg["var"] == "L0382": per = {c: cnt(X.fib_a_trades(d1[c], dh[c], cfg["res"])) for c in D.COINS}
    else: per = {c: cnt(X.fib_gp_trades(d1[c], cfg["k"])) for c in D.COINS}
    rec("FIB", cfg, per)
prim = {"TL": X.TL_DEFAULT, "CH": X.CH_DEFAULT, "WT": X.WT_DEFAULT, "DOW": X.DOW_DEFAULT, "VR": X.VR_DEFAULT,
        "FR-L0382": dict(var="L0382", res="1d"), "FR-GP": dict(var="GP", k=5)}
def find(s, cfg): return next(r for r in res[s] if r["cfg"] == cfg)
summary = {}
for s, rows in res.items():
    ns = [r["pooled"] for r in rows]
    summary[s] = dict(configs=len(rows), min=int(min(ns)), median=float(np.median(ns)), max=int(max(ns)),
                      under_100=int(sum(n < 100 for n in ns)), under_240=int(sum(n < 240 for n in ns)), zero=int(sum(n == 0 for n in ns)))
primaries = {}
for p, cfg in prim.items():
    s = "FIB" if p.startswith("FR") else p; r = find(s, cfg); primaries[p] = {k: r[k] for k in ("BTC", "ETH", "pooled", "censored", "flag")}
code = {f: hashlib.sha256(open(f"<brain-root>/backtests/2026-12-06-cb23-ta-fib/code/{f}", "rb").read()).hexdigest()
        for f in ("cb23_data.py", "cb23_ind.py", "cb23_tl.py", "cb23_sets.py", "appendix_a_counts.py")}
blk = {c: dict(first_bar_utc=str(datetime.datetime.fromtimestamp(int(d1[c]["ts"][0]), datetime.UTC))[:10],
               last_blockA_bar_utc=str(datetime.datetime.fromtimestamp(int(d1[c]["ts"][-1]), datetime.UTC))[:10],
               blockA_bars_from_window=int((d1[c]["ts"] >= D.WIN0).sum())) for c in D.COINS}
json.dump(dict(note="Block A complete-trade COUNTS only (fill at or after 2017-01-01 UTC, closed before 2024-01-01 UTC); censored = open at the Block A end. No return, win rate or statistic. Flags: UNDERPOWERED n < 100, AT-RISK n < 240 (pooled BTC+ETH).",
               written_mst=datetime.datetime.now().strftime("%Y-%m-%d %H:%M MST"), data=blk, code_sha256=code,
               primaries=primaries, summary=summary, total_configs=sum(len(v) for v in res.values()), per_config=res), open(OUT, "w"), indent=1)
print(json.dumps(dict(primaries=primaries, summary=summary, total=sum(len(v) for v in res.values())), indent=1))
