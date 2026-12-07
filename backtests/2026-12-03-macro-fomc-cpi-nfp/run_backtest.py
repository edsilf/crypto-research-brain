#!/usr/bin/env python3
"""v1 macro-window test (spec Test 2).  One command: python3 run_backtest.py  (needs data/ from fetch_events.py + fetch_candles.py, cost_model.json; ~1-2 min)
Design = test_plan-amendment-20261203-2215.md (hash-logged): 2A multipliers, 2B no-entry-window dummy process, 2C FOMC regression + fixed fade rule. Legacy files: none run."""
import os, json, math, datetime as dt
import numpy as np, pandas as pd
from zoneinfo import ZoneInfo
from bt_common import *
from bt_stats import *
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data"); UTC = dt.timezone.utc; ET = ZoneInfo("America/New_York")
ROWS = {"BUS": "binance_us", "KT1": "kraken_t1"}; ASSETS = ["BTC", "ETH"]; N_TRIALS = 44; rng = np.random.default_rng(SEED)
PROD = {"BTC": "BTC-USD", "ETH": "ETH-USD"}; PRE, LEN = 120, 390          # minute offsets -120..269 (+ end close at 270)
HOLD_START = dt.date(2026, 1, 1)
f = lambda x, d=2: fmt(x, d)

def load():
    ev = pd.read_csv(os.path.join(D, "events.csv")); w = pd.read_csv(os.path.join(D, "windows.csv")); out = {}; miss = {}
    for a in ASSETS:
        df = pd.read_csv(os.path.join(D, f"candles_{PROD[a]}_1m.csv")).drop_duplicates("ts").set_index("ts").sort_index()
        arr = {}; nm = 0
        for r in w.itertuples():
            t0 = int(dt.datetime.fromisoformat(r.t0_utc.replace("Z", "+00:00")).timestamp())
            g = df.reindex(range(t0 - PRE * 60, t0 - PRE * 60 + LEN * 60, 60)); nm += int(g.open.isna().sum())
            c = g.close.ffill().bfill(); o = g.open.fillna(c.shift(1)).fillna(c)
            arr[r.wid] = dict(O=o.values.astype(float), H=g.high.fillna(c).values.astype(float), L=g.low.fillna(c).values.astype(float), C=c.values.astype(float), V=g.volume.fillna(0).values.astype(float), nmiss=int(g.open.isna().sum()))
        out[a] = arr; miss[a] = nm / (len(w) * LEN)
    return ev, w, out, miss

def P(wd, m):  # price at minute offset m (open of that minute; offset 270 = close of the last bar)
    return wd["C"][-1] if m >= 270 else wd["O"][m + PRE]
def ret(wd, a, b): return P(wd, b) / P(wd, a) - 1

def prep(ev, w):
    w = w.copy(); w["t0"] = pd.to_datetime(w.t0_utc, utc=True); w["et_date"] = w.t0.dt.tz_convert(ET).dt.date
    evs = w[w.kind == "event"].copy(); ctrl = w[w.kind == "control"]
    cnt = evs.groupby("et_date").size(); evs["clustered"] = evs.et_date.map(cnt) > 1
    evs["year"] = evs.t0.dt.year; evs["holdout"] = evs.t0.dt.year >= 2026
    evs["ctrls"] = [list(ctrl[(ctrl.ref_event_date == r.ref_event_date) & (ctrl.event == r.event)].wid) for r in evs.itertuples()]
    return evs.reset_index(drop=True)

# ---------------- 2A
WINS = {"pre60 [t-60m,t]": ("abs", -60, 0), "[t,t+30m]": ("abs", 0, 30), "[t,t+60m]": ("abs", 0, 60), "[t+60m,t+4h] (substitute for t+24h, not measured)": ("abs", 60, 240),
        "half-spread proxy mean(high-low)/mid [t,t+60m)": ("hl", 0, 60), "volume sum [t,t+60m) (supplement)": ("vol", 0, 60)}
def wval(wd, kind, a, b):
    if kind == "abs": return abs(ret(wd, a, b))
    sl = slice(a + PRE, b + PRE)
    if kind == "hl": mid = (wd["H"][sl] + wd["L"][sl]) / 2; return float(np.mean((wd["H"][sl] - wd["L"][sl]) / mid))
    return float(wd["V"][sl].sum())

def multiplier(E, Cm, B=5000):
    E, Cm = np.asarray(E, float), np.asarray(Cm, float); n = len(E)
    if n < 3: return None
    est = E.mean() / Cm.mean(); idx = rng.integers(0, n, (B, n)); bs = E[idx].mean(1) / Cm[idx].mean(1)
    return dict(n=n, ratio=float(est), lo=float(np.quantile(bs, 0.025)), hi=float(np.quantile(bs, 0.975)))

def run_2a(evs, data):
    out = {}
    for a in ASSETS:
        for wn, (k, x, y) in WINS.items():
            ev_vals = []; ct_vals = []
            for r in evs.itertuples():
                cv = [wval(data[a][c], k, x, y) for c in r.ctrls]
                if not cv: ev_vals.append(np.nan); ct_vals.append(np.nan); continue
                ev_vals.append(wval(data[a][r.wid], k, x, y)); ct_vals.append(float(np.mean(cv)))
            evs[f"E|{a}|{wn}"] = ev_vals; evs[f"C|{a}|{wn}"] = ct_vals
    for a in ASSETS:
        for wn in WINS:
            for et in ("FOMC", "CPI", "NFP", "pooled (unclustered)"):
                for seg in ("2020-2025", "2026 holdout"):
                    m = (evs.holdout if seg.startswith("2026") else ~evs.holdout) & evs[f"E|{a}|{wn}"].notna()
                    m &= (~evs.clustered) if et.startswith("pooled") else (evs.event == et)
                    out[(a, wn, et, seg)] = multiplier(evs.loc[m, f"E|{a}|{wn}"], evs.loc[m, f"C|{a}|{wn}"])
    return out

# ---------------- 2B
def entries_2b(wd, rts):
    res = []
    for off in (0, 15, 30):
        e = P(wd, off); stop = e * 0.99; ex = None; stopped = False
        for m in range(off + 1, min(off + 240, 269) + 1):
            if wd["O"][m + PRE] <= stop: ex = wd["O"][m + PRE]; stopped = True; break
        if ex is None: ex = P(wd, off + 240)
        res.append((ex / e - 1, stopped))
    return res

def run_2b(evs, data, rts):
    out = {}
    for a in ASSETS:
        rows = {}
        for r in evs[evs.holdout].itertuples():
            ee = entries_2b(data[a][r.wid], rts); cc = [x for c in r.ctrls for x in entries_2b(data[a][c], rts)]
            if not cc: continue
            rows[r.wid] = (ee, cc)
        for row in ROWS:
            rt = rts[a][row] / 1e4; dn = []; dstop = []; en = []; cn = []; es = []; cs = []
            for ee, cc in rows.values():
                emean = np.mean([g - rt for g, s in ee]); cmean = np.mean([g - rt for g, s in cc]); dn.append(emean - cmean)
                dstop.append(np.mean([s for g, s in ee]) - np.mean([s for g, s in cc])); en += [g - rt for g, s in ee]; cn += [g - rt for g, s in cc]; es += [s for g, s in ee]; cs += [s for g, s in cc]
            dn, dstop = np.array(dn), np.array(dstop); n = len(dn)
            bs = dn[rng.integers(0, n, (5000, n))].mean(1); bsp = dstop[rng.integers(0, n, (5000, n))].mean(1)
            out[(a, row)] = dict(events=n, entries_event=len(en), entries_ctrl=len(cn), mean_net_event_bps=float(np.mean(en) * 1e4), mean_net_ctrl_bps=float(np.mean(cn) * 1e4), diff_bps=float(dn.mean() * 1e4), diff_lo=float(np.quantile(bs, .025) * 1e4), diff_hi=float(np.quantile(bs, .975) * 1e4),
                                 stop_event=float(np.mean(es)), stop_ctrl=float(np.mean(cs)), stop_diff=float(dstop.mean()), stop_lo=float(np.quantile(bsp, .025)), stop_hi=float(np.quantile(bsp, .975)))
    return out

# ---------------- 2C
def hc1(x, y):
    X = np.column_stack([np.ones(len(x)), x]); b = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b; n, k = X.shape
    XtXi = np.linalg.inv(X.T @ X); V = XtXi @ (X.T * e ** 2) @ X @ XtXi * n / (n - k); return float(b[1]), float(b[1] / math.sqrt(V[1, 1])), float(b[0])

def fade_trades(evs, data, a, sub=None, side="fade"):
    out = []
    for r in evs.itertuples():
        if sub is not None and not sub(r): continue
        wd = data[a][r.wid]; x = ret(wd, 0, 5)
        if x == 0: continue
        g = ret(wd, 6, 246); s = -np.sign(x) if side == "fade" else np.sign(x)
        out.append((r.t0.to_pydatetime() + dt.timedelta(minutes=246), s * g, r.event, r.clustered))
    return out

def run_2c(evs, data, rts):
    res = dict(reg={}, rule={})
    for a in ASSETS:
        fo = evs[evs.event == "FOMC"]; x = np.array([ret(data[a][w], 0, 5) for w in fo.wid]); y = np.array([ret(data[a][w], 5, 246) for w in fo.wid])
        b, t, c0 = hc1(x, y); res["reg"][(a, "all")] = dict(n=len(x), slope=b, t=t)
        m = ~fo.holdout.values
        if m.sum() > 5: b, t, _ = hc1(x[m], y[m]); res["reg"][(a, "2020-2025")] = dict(n=int(m.sum()), slope=b, t=t)
        m = fo.holdout.values
        res["reg"][(a, "2026")] = dict(n=int(m.sum()), slope=None, t=None)
        ctrl_pool = []
        for r in evs[~evs.clustered].itertuples():
            for c in r.ctrls: ctrl_pool.append(ret(data[a][c], 6, 246))
        ctrl_pool = np.array(ctrl_pool)
        for row in ROWS:
            rt = rts[a][row] / 1e4; tr = fade_trades(evs, data, a, lambda r: r.event == "FOMC" and not r.clustered)
            for seg in ("fit", "holdout", "all"):
                sel = [t for t in tr if (seg == "all") or ((t[0].year >= 2026) == (seg == "holdout"))]
                net = np.array([t[1] - rt for t in sel]); n = len(net)
                if n == 0: res["rule"][(a, row, seg)] = dict(n=0); continue
                s0 = dt.datetime(2020 if seg != "holdout" else 2026, 1, 1, tzinfo=UTC); s1 = dt.datetime(2025 if seg == "fit" else 2026, 12 if seg != "all" else 12, 31 if seg != "all" else 3, tzinfo=UTC)
                sm = summarize([t[0] for t in sel], net, s0, s1)
                sims = (rng.choice([-1.0, 1.0], size=(5000, n)) * rng.choice(ctrl_pool, size=(5000, n))).mean(1) - rt
                lo, hi = week_boot_ci([t[0] for t in sel], net, B=2000)
                res["rule"][(a, row, seg)] = dict(n=n, gross_bps=float((net + rt).mean() * 1e4), mean_gross_bps=float((net + rt).mean() * 1e4), net_bps=float(net.mean() * 1e4), t=tstat(net), win=sm["win_rate"], sd_bps=float(net.std(ddof=1) * 1e4) if n > 1 else None, total=sm["total_return_pct"], dd=sm["max_dd_pct"], sharpe=sm["sharpe"], placebo_p=perm_p(float(net.mean()), sims), ci=(None if lo is None else lo * 1e4, None if hi is None else hi * 1e4), curve=sm["curve"], times=[t[0] for t in sel], net=net)
            byyear = {}
            for t in tr: byyear.setdefault(t[0].year, []).append(t[1] - rt)
            res["rule"][(a, row, "byyear")] = {y_: dict(n=len(v), mean_bps=float(np.mean(v) * 1e4), t=tstat(v)) for y_, v in sorted(byyear.items())}
    return res

def run_switch(evs, data):
    """2C PRIMARY (M2 method): FOMC only. initial 5m return sign vs sign of cumulative return from t at t+Nh; fraction switched vs 0.5 (exact binomial, permutation of initial signs); sign-aligned path."""
    out = {}; fo = evs[evs.event == "FOMC"]
    for a in ASSETS:
        for seg, m in (("2020-2025", ~fo.holdout), ("2026 holdout", fo.holdout), ("all", fo.holdout | ~fo.holdout)):
            sub = fo[m.values]; r5 = np.array([ret(data[a][w], 0, 5) for w in sub.wid]); ok5 = r5 != 0
            for N in (1, 2, 3, 4):
                cum = np.array([ret(data[a][w], 0, 60 * N) for w in sub.wid]); ok = ok5 & (cum != 0); n = int(ok.sum())
                if n < 3: out[(a, seg, N)] = dict(n=n); continue
                s5, sc = np.sign(r5[ok]), np.sign(cum[ok]); k = int((s5 != sc).sum()); fr = k / n
                pb = min(1.0, 2 * sum(math.comb(n, j) for j in range(0, min(k, n - k) + 1)) / 2 ** n)
                perm = np.array([(rng.permutation(s5) != sc).mean() for _ in range(10000)]); pp = float((1 + (np.abs(perm - 0.5) >= abs(fr - 0.5) - 1e-12).sum()) / (1 + len(perm)))
                al = np.sign(r5[ok]) * cum[ok]; bs = al[rng.integers(0, n, (5000, n))].mean(1)
                out[(a, seg, N)] = dict(n=n, k=k, frac=fr, p_binom=pb, p_perm=pp, aligned_mean_bps=float(al.mean() * 1e4), aligned_lo=float(np.quantile(bs, .025) * 1e4), aligned_hi=float(np.quantile(bs, .975) * 1e4))
    return out

def base_rates(evs, data):
    out = {}
    for a in ASSETS:
        for et in ("FOMC", "CPI", "NFP", "all"):
            m = evs if et == "all" else evs[evs.event == et]; v = []; rr = []
            for r in m.itertuples():
                if not r.ctrls: continue
                v.append(abs(ret(data[a][r.wid], 0, 30)) > np.mean([abs(ret(data[a][c], 0, 30)) for c in r.ctrls]))
                x = ret(data[a][r.wid], 0, 5); y = ret(data[a][r.wid], 5, 246); rr.append(np.sign(x) != np.sign(y) if x != 0 and y != 0 else np.nan)
            rr = np.array(rr, float); out[(a, et)] = dict(n=len(v), V=float(np.mean(v)), R=float(np.nanmean(rr)), nR=int((~np.isnan(rr)).sum()))
    return out

def tbl(h, rows):
    s = "| " + " | ".join(h) + " |\n|" + "|".join("---" for _ in h) + "|\n"
    for r in rows: s += "| " + " | ".join(str(x) for x in r) + " |\n"
    return s

def main():
    cm = load_cost_model(); now = dt.datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    rts = {a: {r: rt_bps(cm, k, a) for r, k in ROWS.items()} for a in ASSETS}
    ev, w, data, miss = load(); evs = prep(ev, w)
    a2 = run_2a(evs, data); b2 = run_2b(evs, data, rts); c2 = run_2c(evs, data, rts); sw = run_switch(evs, data); br = base_rates(evs, data)
    nev = evs.groupby("event").size().to_dict()
    md = ["# Results (v1): macro windows around FOMC / CPI / NFP (spec Test 2)\n",
          f"Run {now}. Pre-registration `test_plan.md` + `test_plan-amendment-20261203-2215.md` (hash in `../PREREG-LOG.md`) + `test_plan-amendment-20261203-2225.md` (cost rule, 2C revision; hash logged; no macro return was computed before it was logged). **No result here authorizes a trade, a no-entry rule or any sizing. Verdict = result against the bar, pending Overseer review (never self-approved).**\n",
          "## Hypothesis and source\nVolatility and direction around scheduled releases differ from matched non-event windows (2A), a no-new-entry window around releases would avoid a worse loss/stop rate (2B), and the 5-minute reaction fades over the next hours (2C). Source note `raw/research/2026-12-03-timing-macro-fomc-cpi-nfp.md`; spec `raw/research/2026-12-03-timing-backtest-specs.md` (Test 2).\n",
          f"## Data and venue\nEvent dates: federalreserve.gov FOMC calendar and press releases; bls.gov schedule pages (`data/events.csv`, source URL per row; {nev}). 2020-01-01..2026-12-03 (the spec asks for 2019; 2019 not fetched: deviation). FOMC 2026-12-09 14:00 ET is a future meeting (time from the spec; verify before the event). Prices: Coinbase Exchange `GET https://api.exchange.coinbase.com/products/{{BTC-USD,ETH-USD}}/candles?granularity=60` for [t-2h, t+4h30m) per event ({len(evs)} events) and up to 4 same-weekday same-ET-clock non-event controls ({len(w)-len(evs)} control windows); hourly candles for buy-and-hold. Deviation: spec names Binance.US prices; no Binance data used. Missing 1-minute bars (no trades) are forward-filled: BTC {miss['BTC']*100:.2f}%, ETH {miss['ETH']*100:.2f}% of minutes.\n",
          f"**venue**: Coinbase prices (proxy). Pass/fail cost (COST AMENDMENT 2): BUS = max(Binance.US taker 0.04% RT + measured p90 spread + 2 x p90 slippage at $10k [Kraken book proxy], 0.70% RT); KT1 = max(Kraken Pro T1 taker 1.60% RT + same measurement, 0.70% RT); result must also pass at 2x; sensitivity rows (Binance.US Advanced 0.14%, Kraken maker/mixed, Coinbase Advanced Intro, Buy/Convert null) never decide pass/fail. **cost_model**: {cm['measured_at']}. Round-trip bps: " + "; ".join(f"{a} {r} {rts[a][r]:.3f}" for a in ASSETS for r in ROWS) + ".\n"]
    # 2A tables
    md.append("## 2A: multipliers (mean over events / mean over paired controls; cluster bootstrap by event, 5,000; pooled excludes same-ET-day clustered releases)\nHoldout CI excluding 1 is the only reading that 'informs' a no-entry window; no trade is authorized. Windows [t+60m,t+24h] = not measured (windows end t+4h30m); the [t+60m,t+4h] row is a labelled substitute. The half-spread proxy is a last-resort stand-in (the historical book is not available); event-minute spread is not measured.\n")
    for a in ASSETS:
        rows = []
        for wn in WINS:
            for et in ("FOMC", "CPI", "NFP", "pooled (unclustered)"):
                cells = []
                for seg in ("2020-2025", "2026 holdout"):
                    v = a2[(a, wn, et, seg)]; cells += [("n/a" if v is None else f"{v['ratio']:.2f} [{v['lo']:.2f}, {v['hi']:.2f}] (n={v['n']})")]
                v = a2[(a, wn, et, "2026 holdout")]; flag = "not measured" if v is None else ("CI excludes 1" if (v["lo"] > 1 or v["hi"] < 1) else "CI includes 1")
                rows.append([wn, et] + cells + [flag])
        md.append(f"### {a}-USD\n" + tbl(["window", "release", "2020-2025 multiplier [95% CI]", "2026 holdout multiplier [95% CI]", "holdout reading"], rows))
    md.append("Historical base rates (all events 2020-2026; context for the live predictions): prediction V = |ret(t,t+30m)| above the paired-control mean; R = sign(ret(t+5m,t+4h)) opposite sign(ret(t,t+5m)).\n" + tbl(["asset", "release", "n (V)", "V hit rate", "n (R)", "R hit rate"], [[a, et, v["n"], f(v["V"], 3), v["nR"], f(v["R"], 3)] for (a, et), v in br.items()]))
    # 2B
    md.append("## 2B: no-new-entry window around releases (dummy process; 2026 events only)\nDummy process: a long every 15 minutes, 4h hold, stop when a 1-minute open print is <= entry x 0.99 (exit at that open). Evaluated slots: entries at t, t+15m, t+30m (3 of the 5 slots in [t,t+60m]); slots t+45m and t+60m need prices beyond t+4h30m: not measured. Difference = event-window entries minus the same slots in controls (per event, cluster bootstrap by event, 5,000). **2B cannot pass**: event-minute spread is not measured.\n")
    rows = []
    for (a, row), v in b2.items():
        rows.append([a, row, v["events"], v["entries_event"], v["entries_ctrl"], f(v["mean_net_event_bps"], 1), f(v["mean_net_ctrl_bps"], 1), f"{f(v['diff_bps'],1)} [{f(v['diff_lo'],1)}, {f(v['diff_hi'],1)}]", f"{v['stop_event']*100:.1f}% vs {v['stop_ctrl']*100:.1f}%", f"{v['stop_diff']*100:.1f} pp [{v['stop_lo']*100:.1f}, {v['stop_hi']*100:.1f}]"])
    md.append(tbl(["asset", "row", "events", "event entries blocked by the rule", "control entries", "event net bps/trade", "control net bps/trade", "diff bps [95% CI]", "stop-out rate event vs control", "stop diff [CI]"], rows))
    # 2C
    md.append("## 2C (exploratory, FOMC only, no pass line as a trade; CPI/NFP are not in 2C)\nPRIMARY (M2 method): initial 5-minute return r5 = ret(t, t+5m); 'switched' at t+Nh if sign(ret(t, t+Nh)) differs from sign(r5). Fraction switched vs 0.5: exact two-sided binomial p and permutation p (initial signs shuffled across events, 10,000). Reference only: M2's 4h fraction 0.63 of N=30 (about 19/30), binomial p about 0.20 (Researcher's calculation). Low power: about 8 meetings a year; 2026 n is tiny.\n")
    rows = [[a, seg, N, v["n"], "" if v["n"] < 3 else f"{v['k']}/{v['n']}", "" if v["n"] < 3 else f(v["frac"], 3), "" if v["n"] < 3 else f(v["p_binom"], 3), "" if v["n"] < 3 else f(v["p_perm"], 3), "" if v["n"] < 3 else f"{f(v['aligned_mean_bps'],1)} [{f(v['aligned_lo'],1)}, {f(v['aligned_hi'],1)}]"] for (a, seg, N), v in sw.items()]
    md.append("Reading: a fraction below 0.5 means the initial 5-minute direction persisted (fewer sign switches); above 0.5 means reversal. The N-hour return includes the initial move, so low fractions at 1h are partly mechanical. Multiple tests: 8 binomial tests per sample (4 horizons x 2 assets); Bonferroni threshold 0.05/8 = 0.00625 (2020-2025 BTC 1h binomial p " + f(sw[("BTC", "2020-2025", 1)]["p_binom"], 4) + ", ETH 1h p " + f(sw[("ETH", "2020-2025", 1)]["p_binom"], 4) + "). These are description-sample figures; 2026 n = 7 per asset has no power.\n")
    md.append(tbl(["asset", "sample", "N hours", "FOMC n", "switched", "fraction", "binomial p", "permutation p", "sign-aligned cumulative return t..t+Nh, mean bps [95% CI]"], rows))
    md.append("SUPPLEMENT 1: regression ret(t+5m,t+4h) on ret(t,t+5m), HC1 t (all FOMC):\n" + tbl(["asset", "sample", "FOMC n", "slope", "t"], [[a, s, v["n"], f(v["slope"], 3), f(v["t"], 2)] for (a, s), v in c2["reg"].items()]))
    md.append("SUPPLEMENT 2: fixed fade rule on FOMC statements only (unclustered; reaction = ret(t,t+5m); enter at open of minute t+6, exit at open of minute t+246, side opposite the reaction; no tuning; placebo = random sign x control-window returns, 5,000 draws). n < 100 so it cannot meet the bar. Sharpe = daily closed-trade equity curve x sqrt(365).\n")
    rows = []
    for (a, row, seg), v in c2["rule"].items():
        if seg == "byyear" or v["n"] == 0: continue
        rows.append([a, row, {"fit": "2020-2025 (fit/description)", "holdout": "2026 holdout", "all": "all"}[seg], v["n"], f(v["gross_bps"], 1), f(v["net_bps"], 1), f(v["t"], 2), f"{f(v['ci'][0],1)} to {f(v['ci'][1],1)}", f(v["win"] * 100, 1) + "%", f(v["total"], 1) + "%", f(v["dd"], 1) + "%", f(v["sharpe"], 2), f(v["placebo_p"], 3)])
    md.append(tbl(["asset", "row", "segment", "n", "gross bps", "net bps", "net t", "week-block CI (net bps)", "win", "total return", "max DD", "Sharpe", "placebo p"], rows))
    rows = [[a, row, y_, v["n"], f(v["mean_bps"], 1), f(v["t"], 2)] for (a, row, seg), yv in c2["rule"].items() if seg == "byyear" for y_, v in yv.items()]
    md.append("Walk-forward by year (fixed rule, per-year net):\n" + tbl(["asset", "row", "year", "n", "net bps", "t"], rows))
    # buy and hold + gates + verdict
    verdicts = {}; grows = []
    for a in ASSETS:
        for row in ROWS:
            h = c2["rule"].get((a, row, "holdout"), dict(n=0)); al = c2["rule"].get((a, row, "all"), dict(n=0)); fi = c2["rule"].get((a, row, "fit"), dict(n=0))
            ok4 = bool(h["n"] >= 100 and h.get("t") is not None and h["t"] > 3 and h["net_bps"] > 0 and h["placebo_p"] < 0.05)
            g = dict(G1_in_sample_permutation=None if not fi["n"] else bool(fi["placebo_p"] < 0.05), G2_walk_forward_net_mean_gt0=None if not al["n"] else bool(al["net_bps"] > 0),
                     G3_walk_forward_permutation=None if not al["n"] else bool(al["placebo_p"] < 0.05), G4_holdout_bar=ok4, G5_2x_hurdle=bool(ok4 and h["n"] and bar_at(h, 2 * rts[a][row], h["placebo_p"])))
            # DSR / PBO: variants = {fade, momentum} x {FOMC, CPI, NFP, pooled} for this asset+row; daily series over 2020-01-01..2026-12-03
            nd = (dt.date(2026, 12, 3) - dt.date(2020, 1, 1)).days + 1; rt = rts[a][row] / 1e4; ser = {}
            for sd_ in ("fade", "momentum"):
                for nm, sub in (("FOMC", lambda r: r.event == "FOMC"), ("CPI", lambda r: r.event == "CPI"), ("NFP", lambda r: r.event == "NFP"), ("pooled", lambda r: not r.clustered)):
                    tr = fade_trades(evs, data, a, sub, sd_); ser[f"{sd_}_{nm}"] = day_sum_series([(t[0].date() - dt.date(2020, 1, 1)).days for t in tr], [t[1] - rt for t in tr], nd)
            ho_i = (dt.date(2026, 1, 1) - dt.date(2020, 1, 1)).days
            ds_, dd_ = dsr(ser["fade_FOMC"][ho_i:], [sharpe_pp(v[ho_i:]) for v in ser.values()], N_TRIALS)
            pb, pbd = pbo_cscv(np.column_stack(list(ser.values())))
            reasons = []
            if g["G1_in_sample_permutation"] is None: reasons.append("G1 not computable")
            if ds_ is None: reasons.append(f"DSR not computable: {dd_}")
            if pb is None: reasons.append(f"PBO not computable: {pbd}")
            vv, brs = verdict(g, True, reasons)
            verdicts[(a, row)] = dict(verdict=vv, blocked_reasons=brs, gates=g, dsr=ds_, dsr_reason=None if ds_ is not None else dd_, pbo=pb, pbo_reason=None if pb is not None else pbd)
            grows.append([a, row, h.get("n"), f(h.get("net_bps"), 1), f(h.get("t"), 2), f(h.get("placebo_p"), 3), g["G1_in_sample_permutation"], g["G2_walk_forward_net_mean_gt0"], g["G3_walk_forward_permutation"], ok4, g["G5_2x_hurdle"], f(ds_, 4), f(pb, 3), f"**{vv}**"])
    hb = {}
    for a in ASSETS:
        h1 = pd.read_csv(os.path.join(D, f"coinbase_{PROD[a]}_1h.csv")); h1["d"] = pd.to_datetime(h1.ts, unit="s", utc=True)
        s = h1[h1.d >= "2026-01-01"]; hb[a] = (float(s.close.iloc[-1] / s.open.iloc[0] - 1) * 100, [[d_.date().isoformat(), float(c / s.open.iloc[0])] for d_, c in list(zip(s.d, s.close))[23::24]])
    md.append("## Gates, DSR, PBO, verdict (FOMC fade supplement is the gated candidate; 2A/2B are measurements)\nG1 = placebo permutation on the 2020-2025 events (no selection exists in the fixed rule); G2 = net mean over all out-of-sample years > 0; G3 = placebo permutation over all years; G4 = holdout bar (n >= 100, t > 3, net > 0, placebo p < 0.05). n_trials = 44. PBO over 8 variants (fade/momentum x FOMC/CPI/NFP/pooled).\n" + tbl(["asset", "row", "holdout n", "net bps", "net t", "placebo p", "G1", "G2", "G3", "G4", "G5 (2x)", "DSR", "PBO", "verdict"], grows))
    CTt = {a: cost_tables(cm, a) for a in ASSETS}; srows = []
    for a in ASSETS:
        for k, c in {**CTt[a]["hurdle"], **CTt[a]["sensitivity"]}.items():
            for seg in ("fit", "holdout"):
                x = shifted(c2["rule"][(a, "BUS", seg)], c) if c2["rule"].get((a, "BUS", seg), {}).get("n") else dict(n=0, net_bps=None, t=None); srows.append([a, k, "2x hurdle" if k.endswith("2x") else "sensitivity only", f(c, 2) if c is not None else "null (not measured)", seg, x["n"], f(x["net_bps"], 1), f(x["t"], 2)])
    md.append("Hurdle and sensitivity rows for the FOMC fade supplement (re-costed from gross mean and SD):\n" + tbl(["asset", "row", "kind", "RT bps", "segment", "n", "net bps", "net t"], srows))
    md.append("Buy-and-hold over 2026-01-01..2026-12-03 (hourly closes, no cost): " + "; ".join(f"{a} {hb[a][0]:.2f}%" for a in ASSETS) + ".\n")
    md.append("Not measured: [t+60m,t+24h] window (substitute above); event-minute bid-ask spread; hourly spread profile; 2019 events; 2B slots t+45m and t+60m; Buy/Convert. Coinbase Advanced Intro 0.50%/0.90% is verified (see references/snapshots/) but remains sensitivity only.\n")
    open(os.path.join(HERE, "results.md"), "w").write("\n".join(md))
    # json
    a, row = "BTC", "BUS"; h = c2["rule"][(a, row, "holdout")]; v = verdicts[(a, row)]
    cpf, csens = cost_json(cm, ASSETS)
    d = dict(method="Macro windows: 2A volatility multipliers, 2B no-entry dummy process, 2C fixed 5-minute-reaction fade (enter t+6m, exit t+246m); headline metrics = 2C supplement fixed fade, BTC, FOMC statements (unclustered), 2026 holdout, BUS row", category="experimental", status="backtested",
             venue="Coinbase prices (proxy); pass/fail rows BUS = max(Binance.US taker 0.04% RT + measured spread/slippage, 0.70% RT), KT1 = max(Kraken Pro T1 1.60% RT + measured, 0.70% RT); 2x hurdle (COST AMENDMENT 2)", cost_model=cost_tag(cm), cost_rt_bps_used=rts, cost_passfail=cpf, cost_sensitivity=csens,
             sensitivity_results={a: {k: {seg: shifted(c2["rule"][(a, "BUS", seg)], c) for seg in ("fit", "holdout") if c2["rule"].get((a, "BUS", seg), {}).get("n")} for k, c in {**cost_tables(cm, a)["hurdle"], **cost_tables(cm, a)["sensitivity"]}.items()} for a in ASSETS}, sign_switch={f"{a}|{seg}|{N}h": v_ for (a, seg, N), v_ in sw.items()},
             test_window=dict(start="2026-01-01", end="2026-12-03"), fit_window=dict(start="2020-01-01", end="2025-12-31"), trade_count=h["n"], win_rate=h["win"], total_return_pct=h["total"], max_drawdown_pct=h["dd"], sharpe=h["sharpe"], t_stat=h["t"],
             baseline_return_pct=hb[a][0], baseline_definition="BTC buy-and-hold 2026-01-01..2026-12-03 (no cost)", holdout_pass=bool(v["gates"]["G4_holdout_bar"]),
             equity_curve=dict(strategy=[[x, y] for x, y in h["curve"]], baseline=hb[a][1]), dsr=v["dsr"], dsr_reason=v["dsr_reason"], pbo=v["pbo"], pbo_reason=v["pbo_reason"], n_trials=N_TRIALS, gates=v["gates"], verdict=v["verdict"], blocked_reasons=v["blocked_reasons"],
             verdict_note="result against the bar, pending Overseer review; never self-approved; no trade authorized",
             by_asset_row={f"{a}|{row}": dict(verdict=vv["verdict"], gates=vv["gates"], dsr=vv["dsr"], pbo=vv["pbo"], holdout={k: x for k, x in c2["rule"][(a, row, 'holdout')].items() if k not in ("curve", "times", "net", "ci")}, fit={k: x for k, x in c2["rule"].get((a, row, 'fit'), {}).items() if k not in ("curve", "times", "net", "ci")}) for (a, row), vv in verdicts.items()},
             two_a={f"{a}|{wn}|{et}|{seg}": v_ for (a, wn, et, seg), v_ in a2.items()}, two_b={f"{a}|{row}": v_ for (a, row), v_ in b2.items()}, base_rates={f"{a}|{et}": v_ for (a, et), v_ in br.items()}, folder="2026-12-03-macro-fomc-cpi-nfp")
    path = os.path.join(HERE, "results.json"); prev = json.load(open(path)) if os.path.exists(path) else {}; runs = prev.get("runs", [])
    led = []
    for aa in ASSETS:
        hh = c2["rule"][(aa, "BUS", "holdout")]; hk = c2["rule"][(aa, "KT1", "holdout")]; vv = verdicts[(aa, "BUS")]
        led.append(dict(date=now, test=f"Macro FOMC fixed 5m-reaction fade (supplement) ({aa}; BUS/KT1; exploratory; 2A/2B measurements in results.md)", folder="2026-12-03-macro-fomc-cpi-nfp", data_range="2020-01-01..2026-12-03 (holdout 2026)", n=f"holdout {hh['n']}",
                        metrics=f"BUS net {fmt(hh['net_bps'],1)} bps/trade, KT1 net {fmt(hk['net_bps'],1)}; DSR {fmt(vv['dsr'],4)}, PBO {fmt(vv['pbo'],3)}, n_trials {N_TRIALS}", t_stat=fmt(hh["t"]), verdict=f"{vv['verdict']} (BUS); KT1 {verdicts[(aa,'KT1')]['verdict']}"))
    runs.append(dict(run_at=now, kind="backtest_v1", trade_count=h["n"], t_stat=h["t"], verdict=v["verdict"], ledger=led)); d["runs"] = runs
    import run_legacy_helpers as H
    json.dump(H.jclean(d), open(path, "w"), indent=1)

if __name__ == "__main__":
    main()
