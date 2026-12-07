#!/usr/bin/env python3
"""Time-of-day / weekday backtest.  One command:  python3 run_backtest.py   (needs data/ from fetch_data.py; ~2-4 min)
Writes results.md, results.json (appends a record to 'runs'), tables/*.csv.  See test_plan.md for the pre-registered design.
Holdout (last 30% by time) is evaluated once, at the end of main(), with parameters chosen on train only."""
import os, sys, json, math, datetime as dt, csv
import numpy as np, pandas as pd
from bt_common import *

HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data")
ASSETS = ["BTC-USD", "ETH-USD"]
UTC = dt.timezone.utc
rng = np.random.default_rng(SEED)
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

def load(p):
    df = pd.read_csv(os.path.join(D, f"coinbase_{p}_1h.csv"))
    full = pd.RangeIndex(df.ts.min(), df.ts.max() + 3600, 3600)
    df = df.set_index("ts").reindex(full)
    return df

class Series:
    def __init__(self, p):
        df = load(p); self.p = p
        self.ts = df.index.values.astype(np.int64); self.open = df.open.values; self.close = df.close.values
        self.vol = df.volume.values; self.n = len(self.ts)
        self.missing = int(np.isnan(self.open).sum())
        self.hour = (self.ts // 3600) % 24; self.wd = (self.ts // 86400 + 3) % 7   # Monday=0
        self.start = self.ts[0]; self.end = self.ts[-1] + 3600
        sp = self.start + int(0.7 * (self.end - self.start)); sp -= sp % 3600
        self.split = sp; self.split_i = int((sp - self.start) // 3600)
    def R(self, k):  # open-to-open gross return over k hours, entry at bar i open, exit at open of bar i+k
        r = np.full(self.n, np.nan); r[:self.n - k] = self.open[k:] / self.open[:self.n - k] - 1; return r
    def dtm(self, i): return dt.datetime.fromtimestamp(int(self.ts[i]), UTC)

def seg_mask(S, k, seg):
    i = np.arange(S.n)
    if seg == "train": return (i + k <= S.split_i)
    return (i >= S.split_i) & (i + k < S.n)

def cell_table(S, key_vals, mask_base, k, keys):
    """t-stat table for cells defined by key_vals (array of cell ids), restricted to base mask."""
    r = S.R(k); out = []
    for c in keys:
        m = mask_base & (key_vals == c) & ~np.isnan(r)
        x = r[m]; n = len(x)
        t = tstat(x) if n > 2 else None
        out.append(dict(cell=int(c), n=n, mean_bps=float(x.mean() * 1e4) if n else None, t=t, p=norm_p(t) if t is not None else None))
    return out

def perm_maxt(S, family, seg_end_i, n_perm=2000):
    """Family-wise permutation p for the largest abs t among cells (labels shuffled within day (H24) or within week (W7, HW168))."""
    if family == "H24":
        r = S.R(1)[:seg_end_i]; L = 24
    elif family == "HW168":
        r = S.R(1)[:seg_end_i]; L = 168
    else:  # W7: daily 24h returns from 00:00 UTC; cells = weekday
        r = S.R(24)[:seg_end_i][::24]; L = 7
    m = len(r) // L; M = r[:m * L].reshape(m, L)
    M = M[~np.isnan(M).any(axis=1)]
    def maxt(A):
        mu = A.mean(0); sd = A.std(0, ddof=1); return np.max(np.abs(mu / (sd / math.sqrt(len(A)))))
    obs = maxt(M); r_ = np.random.default_rng(SEED)
    cnt = sum(maxt(r_.permuted(M, axis=1)) >= obs for _ in range(n_perm))
    return float(obs), float((1 + cnt) / (1 + n_perm))

def trades_for(S, mask_sched, k, direction="long"):
    """entry at open of bar i, exit at open of i+k. returns (entry_idx, exit_idx, net_ret, gross_ret)"""
    r = S.R(k); idx = np.where(mask_sched & ~np.isnan(r))[0]
    ent = S.open[idx]; ex = S.open[idx + k]
    net = long_net(ent, ex); return idx, idx + k, net, r[idx]

def run_strategy(S, name, mask_sched, k, seg, pool_mask_extra=None):
    base = seg_mask(S, k, seg)
    idx, xi, net, gross = trades_for(S, mask_sched & base, k)
    if seg == "train": a, b = S.start, S.split
    else: a, b = S.split, S.end
    times_exit = [dt.datetime.fromtimestamp(int(S.ts[j]) , UTC) for j in xi]
    st = summarize(times_exit, net, dt.datetime.fromtimestamp(a, UTC), dt.datetime.fromtimestamp(b - 1, UTC), name)
    st["gross_total_pct"] = float((np.prod(1 + gross) - 1) * 100) if len(gross) else 0.0
    st["gross_mean_bps"] = float(gross.mean() * 1e4) if len(gross) else None
    # random-entry baseline: same n, same k, any eligible bar in the segment
    r = S.R(k); pool = long_net(S.open[:S.n - k], S.open[k:])
    pool_full = np.full(S.n, np.nan); pool_full[:S.n - k] = pool
    pm = base & ~np.isnan(r); pool_seg = pool_full[pm]
    if len(net) > 0:
        sm, stot = random_baseline(pool_seg, len(net), rng)
        st["rand_mean_bps"] = float(sm.mean() * 1e4); st["rand_total_pct"] = float(stot.mean() * 100)
        st["perm_p"] = perm_p(float(net.mean()), sm)
    else: st["rand_mean_bps"] = st["rand_total_pct"] = st["perm_p"] = None
    # buy & hold same segment (one round trip)
    seg_idx = np.arange(S.n); sm_ = (seg_idx >= (0 if seg == "train" else S.split_i)) & (seg_idx < (S.split_i if seg == "train" else S.n))
    first_i = np.where(sm_)[0][0]; last_i = np.where(sm_)[0][-1]
    days = {}
    for j in np.where(sm_)[0]:
        d = dt.datetime.fromtimestamp(int(S.ts[j]), UTC).date().isoformat(); days[d] = S.close[j]
    bh = buy_hold(S.open[first_i], sorted(days.items()), a, b)
    st["bh"] = bh
    st["n_sched"] = int((mask_sched & base).sum())
    return st

def main():
    out = {}; md = []
    T = {}  # tables for md
    S_all = {p: Series(p) for p in ASSETS}
    res = dict(assets={}, strategies={}, wf={}, profile={}, monday={})
    # ------------------ selection on TRAIN only ------------------
    sel = {}
    for p, S in S_all.items():
        hrs = np.arange(24); 
        tr1 = seg_mask(S, 1, "train"); tr3 = seg_mask(S, 3, "train"); tr24 = seg_mask(S, 24, "train")
        H = cell_table(S, S.hour, tr1, 1, hrs)
        H3 = cell_table(S, S.hour, tr3, 3, hrs)
        W = cell_table(S, S.wd, tr24 & (S.hour == 0), 24, np.arange(7))
        cid = S.wd * 24 + S.hour
        HW = cell_table(S, cid, tr1, 1, np.arange(168))
        best = lambda tab: max(tab, key=lambda c: (c["t"] if c["t"] is not None else -9))
        sel[p] = dict(S1=best(H)["cell"], S2=best(H3)["cell"], S3=best(W)["cell"], S4=best(HW)["cell"], H=H, H3=H3, W=W, HW=HW)
        # permutation family-wise p on train
        sel[p]["perm"] = {f: perm_maxt(S, f, S.split_i) for f in ("H24", "W7", "HW168")}
    # ------------------ HOLDOUT: evaluated once ------------------
    def sched(S, kind, p):
        if kind == "S0": return (S.hour == 21), 2
        if kind == "S1": return (S.hour == sel[p]["S1"]), 1
        if kind == "S2": return (S.hour == sel[p]["S2"]), 3
        if kind == "S3": return ((S.wd == sel[p]["S3"]) & (S.hour == 0)), 24
        if kind == "S4": return ((S.wd * 24 + S.hour) == sel[p]["S4"]), 1
    names = {"S0": "S0 popular 21->23 UTC (pre-registered)", "S1": "S1 best UTC hour (train-selected)", "S2": "S2 best 3h window start", "S3": "S3 best weekday (24h)", "S4": "S4 best hour x weekday cell"}
    for p, S in S_all.items():
        for kind in names:
            m, k = sched(S, kind, p)
            tr = run_strategy(S, names[kind], m, k, "train"); ho = run_strategy(S, names[kind], m, k, "holdout")
            res["strategies"][(p, kind)] = dict(train=tr, holdout=ho, k=k)
    # ------------------ walk-forward S1 ------------------
    for p, S in S_all.items():
        yrs = range(2021, 2027); chain_t, chain_r = [], []; rows = []
        for y in yrs:
            y0 = int(dt.datetime(y, 1, 1, tzinfo=UTC).timestamp()); y1 = int(dt.datetime(y + 1, 1, 1, tzinfo=UTC).timestamp())
            i0 = int((y0 - S.start) // 3600); i1 = min(S.n, int((y1 - S.start) // 3600))
            r = S.R(1); pm = (np.arange(S.n) < i0 - 1)
            tab = cell_table(S, S.hour, pm, 1, np.arange(24)); h = max(tab, key=lambda c: c["t"])["cell"]
            m = (S.hour == h) & (np.arange(S.n) >= i0) & (np.arange(S.n) + 1 < i1) & ~np.isnan(r)
            idx = np.where(m)[0]; net = long_net(S.open[idx], S.open[idx + 1])
            chain_t += [dt.datetime.fromtimestamp(int(S.ts[j + 1]), UTC) for j in idx]; chain_r += list(net)
            rows.append((y, h, len(net), float((np.prod(1 + net) - 1) * 100) if len(net) else 0.0))
        a = dt.datetime(2021, 1, 1, tzinfo=UTC); b = dt.datetime.fromtimestamp(int(S.end) - 1, UTC)
        res["wf"][p] = dict(rows=rows, summ=summarize(chain_t, chain_r, a, b, "walk-forward S1"))
    # ------------------ holdout cell replication (for tables) ------------------
    for p, S in S_all.items():
        ho1 = seg_mask(S, 1, "holdout"); ho24 = seg_mask(S, 24, "holdout") & (S.hour == 0)
        sel[p]["H_ho"] = cell_table(S, S.hour, ho1, 1, np.arange(24))
        sel[p]["W_ho"] = cell_table(S, S.wd, ho24, 24, np.arange(7))
        sel[p]["HW_ho"] = cell_table(S, S.wd * 24 + S.hour, ho1, 1, np.arange(168))
    # ------------------ 1A profile & 1C Monday ------------------
    for p, S in S_all.items():
        res["profile"][p] = profile(S); res["monday"][p] = monday_reg(S)
    write_outputs(S_all, sel, res)

def profile(S):
    df = pd.DataFrame({"ts": S.ts, "vol": S.vol, "ar": np.abs(np.log(S.close / S.open))})
    df["t"] = pd.to_datetime(df.ts, unit="s", utc=True)
    ny = df.t.dt.tz_convert("America/New_York"); df["nyh"] = ny.dt.hour; df["utch"] = df.t.dt.hour; df["m"] = df.t.dt.month
    df["nywd"] = ny.dt.weekday; df["utcwd"] = df.t.dt.weekday
    df = df.dropna()
    def prof(d, col, val):
        g = d.groupby(col)[val].mean(); return (g / g.sum()).reindex(range(24)).values
    out = {}
    for lab, d in [("all", df), ("winter(Dec-Feb)", df[df.m.isin([12, 1, 2])]), ("summer(Jun-Aug)", df[df.m.isin([6, 7, 8])]),
                   ("pre 2024-01-11", df[df.t < "2024-01-11"]), ("post 2024-01-11", df[df.t >= "2024-01-11"])]:
        pv = prof(d, "nyh", "vol"); pu = prof(d, "utch", "vol"); pa = d.groupby("nyh")["ar"].mean().reindex(range(24)).values
        out[lab] = dict(vol_ny=pv, vol_utc=pu, ar_ny=pa, peak_ny=int(np.argmax(pv)), peak_utc=int(np.argmax(pu)), trough_ny=int(np.argmin(pv)), peak_trough=float(pv.max() / pv.min()), n=len(d))
    w, s = out["winter(Dec-Feb)"], out["summer(Jun-Aug)"]
    out["corr_ny_aligned"] = float(np.corrcoef(w["vol_ny"], s["vol_ny"])[0, 1]); out["corr_utc_aligned"] = float(np.corrcoef(w["vol_utc"], s["vol_utc"])[0, 1])
    # sum of squared diff (lower = better aligned)
    out["ssd_ny"] = float(((w["vol_ny"] - s["vol_ny"]) ** 2).sum()); out["ssd_utc"] = float(((w["vol_utc"] - s["vol_utc"]) ** 2).sum())
    dly = df.assign(d=df.t.dt.floor("D")).groupby("d").agg(vol=("vol", "sum"), ar=("ar", "mean")); dly["wd"] = dly.index.weekday
    g = dly.groupby("wd").mean(); out["wd_vol"] = (g.vol / g.vol.sum()).values; out["wd_ar"] = g.ar.values
    out["wkend_vol_ratio"] = float(g.vol.loc[[5, 6]].mean() / g.vol.loc[[0, 1, 2, 3, 4]].mean()); out["wkend_ar_ratio"] = float(g.ar.loc[[5, 6]].mean() / g.ar.loc[[0, 1, 2, 3, 4]].mean())
    return out

def nw_ols(y, x, lags=4):
    X = np.column_stack([np.ones(len(x)), x]); b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b; n = len(y)
    XtXi = np.linalg.inv(X.T @ X); S = (X * e[:, None]).T @ (X * e[:, None])
    for l in range(1, lags + 1):
        w = 1 - l / (lags + 1); G = (X[l:] * e[l:, None]).T @ (X[:-l] * e[:-l, None]); S += w * (G + G.T)
    V = XtXi @ S @ XtXi; return float(b[1]), float(b[1] / math.sqrt(V[1, 1])), n

def monday_reg(S):
    t = pd.to_datetime(S.ts, unit="s", utc=True); ny = t.tz_convert("America/New_York")
    lr = pd.Series(np.log(S.close / S.open), index=ny)  # within-hour log return, indexed by NY local time
    lr = lr.dropna(); rv = lr ** 2
    dates = sorted(set(d for d in lr.index.normalize() if d.weekday() == 0))
    rows = []
    for m in dates:
        sess = rv[(rv.index.normalize() == m) & (rv.index.hour >= 10) & (rv.index.hour <= 15)]
        wk = rv[(rv.index >= m - pd.Timedelta(days=2)) & (rv.index < m)]
        if len(sess) == 6 and len(wk) >= 45: rows.append((m, math.log(sess.sum()), math.log(wk.sum())))
    df = pd.DataFrame(rows, columns=["d", "y", "x"]); out = {}
    for lab, d in [("all", df), ("pre 2024", df[df.d < "2024-01-01"]), ("post 2024", df[df.d >= "2024-01-01"])]:
        b, t_, n = nw_ols(d.y.values, d.x.values); out[lab] = dict(slope=b, t=t_, n=n)
    return out

# ------------------------------------------------------------------ output
def tbl(headers, rows):
    s = "| " + " | ".join(headers) + " |\n|" + "|".join("---" for _ in headers) + "|\n"
    for r in rows: s += "| " + " | ".join(str(x) for x in r) + " |\n"
    return s

def passes(ho, cell_sig=True):
    return bool(ho["trades"] >= 100 and ho["t_stat"] is not None and ho["t_stat"] > 3 and ho["total_return_pct"] > 0 and ho["perm_p"] is not None and ho["perm_p"] < 0.05 and cell_sig)

def write_outputs(S_all, sel, res):
    now = dt.datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    os.makedirs(os.path.join(HERE, "tables_v0_legacy"), exist_ok=True)
    f = lambda x, d=2: fmt(x, d)
    md = []
    S0 = S_all["BTC-USD"]
    a = lambda t: dt.datetime.fromtimestamp(int(t), UTC).strftime("%Y-%m-%d")
    md.append("# Results: time-of-day / weekday effects (Coinbase hourly BTC-USD, ETH-USD)\n")
    md.append(f"Run: {now}. Plan: `test_plan.md` (written before results). Rerun: `python3 run_backtest.py` (data via `python3 fetch_data.py`).\n")
    md.append("## Hypothesis\nVolume and volatility cluster by hour (NY-clock anchored) and weekday; and some hour/weekday cell has a directional return edge that survives costs. Source note: `raw/research/2026-12-03-timing-time-of-day-sessions.md` (tests 1A-1C); Overseer 1 verdict (SHRINK; activity calendar allowed, directional entry rejected) and Overseer 3 review of Batch 01.\n")
    md.append(f"## Data\nCoinbase Exchange `GET https://api.exchange.coinbase.com/products/{{BTC-USD,ETH-USD}}/candles?granularity=3600&start=..&end=..` (300 bars/call), bars 2018-01-01 00:00 UTC to 2026-12-03 23:00 UTC = {S0.n} hourly bars per asset, missing bars: BTC {S_all['BTC-USD'].missing}, ETH {S_all['ETH-USD'].missing}. No Binance data. Train = {a(S0.start)} to {a(S0.split)} (exclusive, first 70% by time, {S0.split_i} bars); holdout = {a(S0.split)} to {a(S0.end - 1)} ({S0.n - S0.split_i} bars).\n")
    md.append("## Method\nEntry at the open of the scheduled bar, exit at the open of the bar k hours later (no lookahead: schedule = clock + train-chosen parameters). Costs 10 bps fee + 5 bps slippage per fill (30 bps round trip). Sharpe = daily closed-trade-equity returns, mean/std x sqrt(365). t-stat = mean net trade return / standard error. Max drawdown on the daily closed-trade equity curve. Random-entry baseline: same trade count and hold, 5,000 uniform draws from eligible bars in the same segment; permutation p on mean net return. Multiple testing: Bonferroni within each cell family (24 hours, 7 weekdays, 168 hour-by-weekday cells) at alpha 0.05, normal-approx p-values, plus a family-wise permutation p on the largest abs t (labels shuffled within day for hours, within week for weekdays and 168 cells; 2,000 shuffles); 10 holdout strategy runs reported, Bonferroni alpha 0.005 per run.\n")
    # ----- 1A
    md.append("## 1A. Activity profile (descriptive)\n")
    for p in ASSETS:
        pr = res["profile"][p]
        rows = []
        for lab in ["all", "winter(Dec-Feb)", "summer(Jun-Aug)", "pre 2024-01-11", "post 2024-01-11"]:
            r = pr[lab]; rows.append([lab, r["n"], f"{r['peak_ny']:02d}:00 ET", f"{r['peak_utc']:02d}:00 UTC", f"{r['trough_ny']:02d}:00 ET", f(r["peak_trough"], 2)])
        md.append(f"### {p}: volume share by hour\n" + tbl(["sample", "bars", "peak vol hour (NY)", "peak vol hour (UTC)", "trough hour (NY)", "peak/trough volume"], rows))
        md.append(f"Winter vs summer profile alignment (24-hour volume-share profile): aligned on NY hour, correlation {f(pr['corr_ny_aligned'],3)}, sum sq diff {pr['ssd_ny']:.6f}; aligned on UTC hour, correlation {f(pr['corr_utc_aligned'],3)}, sum sq diff {pr['ssd_utc']:.6f}. Weekend/weekday mean daily volume ratio {f(pr['wkend_vol_ratio'],3)}; mean absolute hourly return ratio {f(pr['wkend_ar_ratio'],3)}.\n")
        hrs = list(range(24))
        rows = [[f"{h:02d}", f(pr['all']['vol_ny'][h]*100,2)+"%", f(pr['all']['ar_ny'][h]*1e4,1), f(pr['winter(Dec-Feb)']['vol_ny'][h]*100,2)+"%", f(pr['summer(Jun-Aug)']['vol_ny'][h]*100,2)+"%"] for h in hrs]
        md.append(f"{p} by NY hour (hour starting):\n" + tbl(["NY hour", "volume share (all)", "mean abs hourly return bps (all)", "vol share winter", "vol share summer"], rows))
        rows = [[DAYS[i], f(pr['wd_vol'][i]*100,2)+"%", f(pr['wd_ar'][i]*1e4,1)] for i in range(7)]
        md.append(f"{p} by UTC weekday:\n" + tbl(["weekday", "daily volume share", "mean abs hourly return bps"], rows))
    # ----- 1B cell tables
    md.append("## 1B. Directional cells (gross mean open-to-open return, bps; t-stat; Bonferroni within family)\n")
    for p in ASSETS:
        s = sel[p]; perm = s["perm"]
        md.append(f"### {p}: train family-wise permutation tests (max abs t)\n" + tbl(["family", "max abs t train", "perm p (family-wise)", "Bonferroni threshold p"], [[k, f(v[0],2), f(v[1],4), {"H24": "0.05/24 = 0.00208", "W7": "0.05/7 = 0.00714", "HW168": "0.05/168 = 0.000298"}[k]] for k, v in perm.items()]))
        rows = []
        for c, c2 in zip(s["H"], s["H_ho"]):
            sig_tr = c["p"] is not None and c["p"] < 0.05 / 24
            rep = sig_tr and c2["t"] is not None and np.sign(c2["t"]) == np.sign(c["t"]) and c2["p"] < 0.05
            rows.append([f"{c['cell']:02d}", c["n"], f(c["mean_bps"],2), f(c["t"],2), f(c["p"],4), "yes" if sig_tr else "no", c2["n"], f(c2["mean_bps"],2), f(c2["t"],2), f(c2["p"],4), "yes" if rep else "no"])
        md.append(f"{p} UTC hour (1h hold):\n" + tbl(["UTC hour", "train n", "train mean bps", "train t", "train p", "Bonf. signif. train", "holdout n", "holdout mean bps", "holdout t", "holdout p", "replicates in holdout"], rows))
        rows = []
        for c, c2 in zip(s["W"], s["W_ho"]):
            sig_tr = c["p"] is not None and c["p"] < 0.05 / 7
            rep = sig_tr and c2["t"] is not None and np.sign(c2["t"]) == np.sign(c["t"]) and c2["p"] < 0.05
            rows.append([DAYS[c["cell"]], c["n"], f(c["mean_bps"],1), f(c["t"],2), f(c["p"],4), "yes" if sig_tr else "no", c2["n"], f(c2["mean_bps"],1), f(c2["t"],2), f(c2["p"],4), "yes" if rep else "no"])
        md.append(f"{p} UTC weekday (24h hold from 00:00 UTC):\n" + tbl(["weekday", "train n", "train mean bps", "train t", "train p", "Bonf. signif. train", "holdout n", "holdout mean bps", "holdout t", "holdout p", "replicates in holdout"], rows))
        sig = [c for c in s["HW"] if c["p"] < 0.05 / 168]; nominal = [c for c in s["HW"] if c["p"] < 0.05]
        rep = [c for c, c2 in zip(s["HW"], s["HW_ho"]) if c["p"] < 0.05 / 168 and c2["t"] is not None and np.sign(c2["t"]) == np.sign(c["t"]) and c2["p"] < 0.05]
        top = sorted(s["HW"], key=lambda c: -abs(c["t"]))[:8]
        rows = [[f"{DAYS[c['cell']//24]} {c['cell']%24:02d}:00", c["n"], f(c["mean_bps"],2), f(c["t"],2), f(c["p"],5), s["HW_ho"][c["cell"]]["n"], f(s["HW_ho"][c["cell"]]["mean_bps"],2), f(s["HW_ho"][c["cell"]]["t"],2), f(s["HW_ho"][c["cell"]]["p"],4)] for c in top]
        md.append(f"{p} 168 hour-by-weekday cells: {len(nominal)} nominal p<0.05 in train (expected by chance {0.05*168:.1f}), {len(sig)} survive Bonferroni (p<0.000298), {len(rep)} of those replicate in holdout. Top 8 train cells by |t|:\n" + tbl(["cell (UTC)", "train n", "train mean bps", "train t", "train p", "holdout n", "holdout mean bps", "holdout t", "holdout p"], rows))
        with open(os.path.join(HERE, "tables_v0_legacy", f"cells_{p}.csv"), "w", newline="") as fh:
            w = csv.writer(fh); w.writerow(["family", "cell", "train_n", "train_mean_bps", "train_t", "train_p", "holdout_n", "holdout_mean_bps", "holdout_t", "holdout_p"])
            for fam, A, B in [("H24", s["H"], s["H_ho"]), ("W7", s["W"], s["W_ho"]), ("HW168", s["HW"], s["HW_ho"])]:
                for c, c2 in zip(A, B): w.writerow([fam, c["cell"], c["n"], c["mean_bps"], c["t"], c["p"], c2["n"], c2["mean_bps"], c2["t"], c2["p"]])
    # ----- strategies
    md.append("## 1B. Strategies (long only; 15 bps per fill)\nSelected on train: " + "; ".join(f"{p}: S1 hour {sel[p]['S1']:02d} UTC, S2 start {sel[p]['S2']:02d} UTC, S3 {DAYS[sel[p]['S3']]}, S4 {DAYS[sel[p]['S4']//24]} {sel[p]['S4']%24:02d}:00" for p in ASSETS) + ".\n")
    verdicts = {}
    for seg in ["train", "holdout"]:
        rows = []
        for p in ASSETS:
            for kind in ["S0", "S1", "S2", "S3", "S4"]:
                r = res["strategies"][(p, kind)][seg]
                cs = True
                if kind != "S0" and seg == "holdout":
                    fam = {"S1": ("H", 24), "S2": ("H3", 24), "S3": ("W", 7), "S4": ("HW", 168)}[kind]; ck = sel[p][{"S1": "S1", "S2": "S2", "S3": "S3", "S4": "S4"}[kind]]
                    cell = [c for c in sel[p][fam[0]] if c["cell"] == ck][0]; cs = cell["p"] is not None and cell["p"] < 0.05 / fam[1]
                if seg == "holdout": verdicts[(p, kind)] = passes(r, cs)
                rows.append([p, r["label"], r["trades"], f(r["win_rate"]*100 if r["win_rate"] is not None else None,1)+"%", f(r["total_return_pct"],1)+"%", f(r["gross_total_pct"],1)+"%", f(r["mean_net_bps"],1), f(r["max_dd_pct"],1)+"%", f(r["sharpe"],2), f(r["t_stat"],2), f(r["bh"]["total_return_pct"],1)+"%", f(r["rand_mean_bps"],1), f(r["rand_total_pct"],1)+"%", f(r["perm_p"],4)] + (["PASS" if verdicts[(p, kind)] else "FAIL"] if seg == "holdout" else []))
        hdr = ["asset", "strategy", "trades", "win rate", "net total return", "gross total return (no costs)", "mean net bps/trade", "max DD", "Sharpe (daily, x sqrt365)", "t-stat (net)", "buy&hold (same segment)", "random-entry mean bps/trade", "random-entry total return (mean of draws)", "permutation p"] + (["verdict"] if seg == "holdout" else [])
        md.append(f"### {seg.upper()} {'(in-sample, tuning)' if seg=='train' else '(final out-of-sample run, once)'}\n" + tbl(hdr, rows))
    # walk-forward
    md.append("### Walk-forward (S1, expanding window: re-select UTC hour each Jan 1 from all prior data, trade that year, 2021-2026)\n")
    for p in ASSETS:
        w = res["wf"][p]; s = w["summ"]
        md.append(f"{p}: " + tbl(["year", "selected UTC hour", "trades", "net return"], [[y, f"{h:02d}", n, f(r,1)+"%"] for y, h, n, r in w["rows"]]) + f"Chained: {s['trades']} trades, win rate {f(s['win_rate']*100,1)}%, net total {f(s['total_return_pct'],1)}%, t {f(s['t_stat'],2)}, Sharpe {f(s['sharpe'],2)}, max DD {f(s['max_dd_pct'],1)}%.\n")
    md.append("## 1C. Weekend volatility -> Monday NY-session volatility (OLS on logs, Newey-West t, 4 lags)\n")
    rows = []
    for p in ASSETS:
        for lab, v in res["monday"][p].items(): rows.append([p, lab, v["n"], f(v["slope"],3), f(v["t"],2)])
    md.append(tbl(["asset", "sample", "Mondays", "slope", "NW t"], rows))
    # verdict
    prim = res["strategies"][("BTC-USD", "S1")]
    n_pass = sum(verdicts.values())
    md.append("## Verdict\n")
    md.append(f"- Directional strategies: {n_pass} of {len(verdicts)} holdout runs pass the stated bar (100+ trades, t > 3, net return > 0, permutation p < 0.05, and train-cell significance after Bonferroni). " + ("Passing runs: " + ", ".join(f"{p} {k}" for (p, k), v in verdicts.items() if v) + "." if n_pass else "No strategy passes.") + "\n")
    md.append(f"- Primary (BTC-USD S1, UTC hour {sel['BTC-USD']['S1']:02d}): holdout {prim['holdout']['trades']} trades, net total {f(prim['holdout']['total_return_pct'],1)}%, t {f(prim['holdout']['t_stat'],2)}, permutation p {f(prim['holdout']['perm_p'],4)}: {'PASS' if verdicts[('BTC-USD','S1')] else 'FAIL'}.\n")
    for p in ASSETS:
        h = sel[p]["S1"]; c1 = sel[p]["H"][h]; c2 = sel[p]["H_ho"][h]
        md.append(f"- {p} selected hour {h:02d} UTC: gross mean {f(c1['mean_bps'],2)} bps/trade in train (t {f(c1['t'],2)}, p {f(c1['p'],4)}; Bonferroni-24 threshold 0.00208) and {f(c2['mean_bps'],2)} bps in holdout (t {f(c2['t'],2)}, p {f(c2['p'],4)}); round-trip cost is 30 bps.\n")
    md.append("- Activity profile (1A) and weekend->Monday volatility (1C) are descriptive calendars; see tables above for peak hours, DST alignment and regression coefficients. They are not tradable signals and carry no pass/fail.\n")
    open(os.path.join(HERE, "results_v0_legacy.md"), "w").write("\n".join(md))
    write_json(S_all, sel, res, verdicts, now)

def jclean(o):
    if isinstance(o, dict): return {str(k): jclean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [jclean(x) for x in o]
    if isinstance(o, (np.floating, float)): return None if (isinstance(o, float) and math.isnan(o)) or (isinstance(o, np.floating) and np.isnan(o)) else float(o)
    if isinstance(o, np.integer): return int(o)
    if isinstance(o, np.bool_): return bool(o)
    return o

def write_json(S_all, sel, res, verdicts, now):
    p = "BTC-USD"; S = S_all[p]; st = res["strategies"][(p, "S1")]; ho, tr = st["holdout"], st["train"]
    path = os.path.join(HERE, "results_v0_legacy.json")
    prev = json.load(open(path)) if os.path.exists(path) else {}
    def pack(r): return dict(trades=r["trades"], win_rate=r["win_rate"], total_return_pct=r["total_return_pct"], max_drawdown_pct=r["max_dd_pct"], sharpe=r["sharpe"], t_stat=r["t_stat"], buy_hold_return_pct=r["bh"]["total_return_pct"], random_entry_mean_bps=r["rand_mean_bps"], permutation_p=r["perm_p"])
    d = dict(
        method="Time-of-day: long best train-selected UTC hour on BTC-USD, 1h hold, daily (S1); Coinbase hourly",
        category="standard", status="backtested",
        test_window=dict(start=dt.datetime.fromtimestamp(int(S.split), UTC).strftime("%Y-%m-%d"), end=dt.datetime.fromtimestamp(int(S.end) - 1, UTC).strftime("%Y-%m-%d")),
        train_window=dict(start=dt.datetime.fromtimestamp(int(S.start), UTC).strftime("%Y-%m-%d"), end=dt.datetime.fromtimestamp(int(S.split) - 1, UTC).strftime("%Y-%m-%d")),
        metrics_basis="top-level metrics and equity_curve = HOLDOUT (final 30%) of the primary strategy, net of 10 bps fee + 5 bps slippage per fill; Sharpe = daily closed-trade equity, annualized x sqrt(365)",
        trade_count=ho["trades"], win_rate=ho["win_rate"], total_return_pct=ho["total_return_pct"], max_drawdown_pct=ho["max_dd_pct"],
        sharpe=ho["sharpe"], t_stat=ho["t_stat"], baseline_return_pct=ho["bh"]["total_return_pct"], baseline_definition="buy-and-hold BTC-USD over the holdout window, one round trip of costs",
        random_entry_baseline_mean_bps_per_trade=ho["rand_mean_bps"], permutation_p=ho["perm_p"],
        holdout_pass=bool(verdicts[(p, "S1")]),
        equity_curve=dict(strategy=[[a, b] for a, b in ho["curve"]], baseline=[[a, b] for a, b in ho["bh"]["curve"]]),
        in_sample=pack(tr), holdout=pack(ho),
        equity_curve_in_sample=dict(strategy=[[a, b] for a, b in tr["curve"]], baseline=[[a, b] for a, b in tr["bh"]["curve"]]),
        selected_hour_utc=sel[p]["S1"],
        all_strategies={f"{a}|{k}": dict(train=pack(v["train"]), holdout=pack(v["holdout"]), holdout_pass=bool(verdicts[(a, k)])) for (a, k), v in res["strategies"].items()},
        folder="2026-12-03-time-of-day",
    )
    runs = prev.get("runs", [])
    if not (runs and runs[-1].get("kind") == "backtest" and runs[-1].get("data_end") == d["test_window"]["end"] and runs[-1].get("trade_count") == ho["trades"] and runs[-1].get("total_return_pct") == ho["total_return_pct"]):
        runs.append(dict(run_at=now, kind="backtest", data_end=d["test_window"]["end"], trade_count=ho["trades"], total_return_pct=ho["total_return_pct"], t_stat=ho["t_stat"], holdout_pass=d["holdout_pass"]))
    d["runs"] = runs
    json.dump(jclean(d), open(path, "w"), indent=1)

if __name__ == "__main__":
    main()
