"""v2 (split fixed at 2024-01-01 UTC per Overseer 3 C-o5; v1 used the pooled-70% date and is logged as superseded).
CB-23 WIDENING feasibility: Block A trade COUNTS only (descriptive; no return, win rate, price outcome or statistic is computed or written).
27 coins x {1d, 4h}; each rule = the registered CB-23 primary, bar-count identity at 4h (see PREREG-CB23-WIDENING.md).
Block A = bars whose open is before CUT (the pooled-70% date, from bar timestamps only). Reads no bar at or after CUT."""
import sys, os, json, hashlib, datetime
sys.dont_write_bytecode = True
BT = "<brain-root>/backtests"
sys.path.insert(0, BT + "/2026-12-06-cb23-ta-fib/code"); sys.path.insert(0, BT + "/_harness")
import numpy as np, pandas as pd
import cb23_data as D, cb23_sets as X
COINS = ["AAVE","ADA","APT","ATOM","AVAX","BCH","BONK","BTC","DOGE","DOT","ETC","ETH","FIL","HBAR","LINK","LTC","NEAR","PEPE","POL","SHIB","SOL","SUI","TRUMP","UNI","WIF","XLM","XRP"]
assert len(COINS) == 27
m = D._manifest()
def rd(tf, coin):
    r = m[(m.tf == tf) & (m.coin == coin)].iloc[0]; p = f"{D.SNAP}/{r.file}"
    assert D.sha(p) == r.sha256, p
    return pd.read_parquet(p).sort_values("ts").drop_duplicates("ts").reset_index(drop=True)
def bars_1d(coin, truncate=None):
    d = rd("1d", coin); ts = d.ts.values.astype(np.int64); brk = np.where(np.diff(ts) != 86400)[0]
    s0 = int(brk[-1] + 1) if len(brk) else 0; d = d.iloc[s0:]
    if truncate: d = d[d.ts < truncate]
    return d.reset_index(drop=True)
def bars_4h(coin, truncate=None):
    d = rd("1h", coin)
    if truncate: d = d[d.ts < truncate]
    g = d.assign(k=d.ts // 14400 * 14400).groupby("k", sort=True)
    a = g.agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), v=("v", "sum"), ph=("placeholder", "max"), n=("ts", "size")).reset_index().rename(columns={"k": "ts"})
    a = a[a.n == 4]; ts = a.ts.values.astype(np.int64); brk = np.where(np.diff(ts) != 14400)[0]
    s0 = int(brk[-1] + 1) if len(brk) else 0
    return a.iloc[s0:].reset_index(drop=True)
def mk(d, coin):
    return dict(ts=d.ts.values.astype(np.int64), o=d.o.values.astype(float), h=d.h.values.astype(float), l=d.l.values.astype(float),
                c=d.c.values.astype(float), v=d.v.values.astype(float), coin=coin, cs=0.0, rt=0.0)
# ---- cut: pooled 70% of 27-coin daily bars from the window start (timestamps only)
allts = np.sort(np.concatenate([b.ts.values[b.ts.values >= D.WIN0] for b in (bars_1d(c) for c in COINS)]))
CUT = D.SPLIT; NPOOL = int(len(allts)); FRAC_A = float((allts < CUT).sum() / NPOOL)  # split fixed at 2024-01-01 UTC per O3 C-o5
CUT_UTC = datetime.datetime.fromtimestamp(CUT, datetime.UTC).strftime("%Y-%m-%d %H:%M")
# ---- 4h weekly (Monday anchor, complete weeks only) generalised from cb23_sets.weekly
def weekly_g(d, anchor="mon"):
    step = int(d["ts"][1] - d["ts"][0]); per = 7 * (86400 // step)
    day = d["ts"] // 86400; off = 3 if anchor == "mon" else 4; wid = (day + off) // 7; n = len(day)
    starts = np.r_[0, np.where(np.diff(wid) != 0)[0] + 1]; ends = np.r_[starts[1:] - 1, n - 1]
    full = (ends - starts + 1) == per
    W = dict(s=starts[full], e=ends[full]); W["o"] = d["o"][W["s"]]; W["c"] = d["c"][W["e"]]
    W["h"] = np.array([d["h"][a:b+1].max() for a, b in zip(W["s"], W["e"])]); W["l"] = np.array([d["l"][a:b+1].min() for a, b in zip(W["s"], W["e"])])
    W["ts"] = d["ts"][W["s"]]; return W
X.weekly = weekly_g
def cnt(rows):
    rows = np.asarray(rows)
    return (int((rows[:, 2] >= 0).sum()), int((rows[:, 2] < 0).sum())) if len(rows) else (0, 0)
MINDAYS = 300  # ex-ante eligibility: >= 300 calendar days of Block A bars from the window start (1d: 300 bars; 4h: 1,800 bars)
def elig(d): return len(d["c"][d["ts"] >= D.WIN0]) >= MINDAYS * (86400 // int(d["ts"][1] - d["ts"][0])) if len(d["c"]) > 1 else False
FIB_L = lambda d: X.fib_a_trades(d, None, "1d")
RULES = {"TL": lambda d: X.tl_trades(d, X.TL_DEFAULT), "CH": lambda d: X.ch_trades(d, X.CH_DEFAULT), "WT": lambda d: X.wt_trades(d, X.WT_DEFAULT),
         "VR": lambda d: X.vr_trades(d, X.VR_DEFAULT), "FR-L0382": FIB_L, "FR-GP": lambda d: X.fib_gp_trades(d, 5)}
out = dict(blockA_share_of_pooled_daily_bars=FRAC_A, cut_utc=CUT_UTC, cut_ts=CUT, pooled_daily_bars_from_window=NPOOL, legs={})
for leg, loader in (("1d", bars_1d), ("4h", bars_4h)):
    D1 = {c: mk(loader(c, CUT), c) for c in COINS}
    per = {r: {} for r in list(RULES) + ["DOW-X"]}
    for c in COINS:
        d = D1[c]
        for r, f in RULES.items():
            per[r][c] = cnt(f(d)) if elig(d) else (0, 0)
    btc = D1["BTC"]
    for c in COINS:
        if c == "BTC": per["DOW-X"][c] = (0, 0); continue
        X._dow_cache.clear()
        dd = {"BTC": btc, "ETH": D1[c]}
        if not elig(D1[c]): per["DOW-X"][c] = (0, 0); continue
        r = X.dow_trades_both(dd, X.DOW_DEFAULT)
        per["DOW-X"][c] = cnt(r["ETH"][0])
    # BTC+ETH exact pair (primary rule at this timeframe)
    X._dow_cache.clear(); rp = X.dow_trades_both({"BTC": D1["BTC"], "ETH": D1["ETH"]}, X.DOW_DEFAULT)
    pair = {"BTC": cnt(rp["BTC"][0]), "ETH": cnt(rp["ETH"][0])}
    leg_out = {}
    for r, v in per.items():
        leg_out[r] = dict(pooled_complete=sum(a for a, b in v.values()), pooled_censored=sum(b for a, b in v.values()),
                          coins_with_ge1=sum(1 for a, b in v.values() if a >= 1), coins_with_ge10=sum(1 for a, b in v.values() if a >= 10),
                          btc_eth_only=sum(v[c][0] for c in ("BTC", "ETH")), per_coin={c: v[c][0] for c in COINS})
    leg_out["DOW-PAIR(BTC+ETH both sleeves)"] = dict(pooled_complete=pair["BTC"][0] + pair["ETH"][0], per_coin=dict(BTC=pair["BTC"][0], ETH=pair["ETH"][0]))
    leg_out["eligible_coins"] = [c for c in COINS if elig(D1[c])]
    leg_out["bars_in_blockA"] = {c: int((D1[c]["ts"] >= D.WIN0).sum()) for c in COINS}
    out["legs"][leg] = leg_out
code = {f: hashlib.sha256(open(f"{BT}/2026-12-06-cb23-ta-fib/code/{f}", "rb").read()).hexdigest() for f in ("cb23_data.py", "cb23_ind.py", "cb23_tl.py", "cb23_sets.py")}
out["code_sha256"] = code; out["written"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M %Z")
json.dump(out, open(os.path.dirname(os.path.abspath(__file__)) + "/WIDENING-counts-split2024.json", "w"), indent=1)
print("CUT", CUT_UTC, "pooled bars", NPOOL, "BlockA share", FRAC_A)
for leg, L in out["legs"].items():
    print("==", leg)
    for r, v in L.items():
        if r in ("bars_in_blockA", "eligible_coins"): continue
        print(r, {k: v[k] for k in v if k != "per_coin"})
