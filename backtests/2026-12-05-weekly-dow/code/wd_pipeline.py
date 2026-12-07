"""WEEKLY-DOW pipeline (PREREG secs 3-9): one window end to end (schedules -> simulate -> pooled paired statistics vs M1 / M2 / B1 / same-day other
frequency -> random-weekday control -> per-buy rows) and the set level (Holm m = 7, DSR at N_CUM raise-only, PBO, gates, picks, verdict wording).
OUTCOME CODE: run on real prices only through run_wd.py (guarded); count_wd.py never calls it."""
import sys, importlib.util, hashlib, json
sys.dont_write_bytecode = True
import numpy as np, pandas as pd
import wd_common as W

R2STATS = W.BT / "round2-2026-12" / "code" / "stats.py"; R2STATS_SHA = "8b8c6efe1fa9a31b7a2c6d30df517733043e1eedbfe293e74af0aa0a1bb41031"
def load_stats():
    if W.sha(R2STATS) != R2STATS_SHA: raise SystemExit("REFUSED: locked round-2 stats.py changed")
    spec = importlib.util.spec_from_file_location("r2stats", R2STATS); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
ST = load_stats()
TAG = "weekly-dow-2026-12-05"
INSUFF = "INSUFFICIENT SAMPLE (n < 100): no verdict on edge"
LABEL = "SCREEN, info-only (recurring-buy timing comparison against M1; not a trading signal)"
CONTAM = ("CONTAMINATED: every weekday x hour cell of the M-0008 grid and the 2024-01-01 .. 2026-12-04 holdout were viewed by the ten-year DCA study "
          "(lookback-2026/ten-year/dca/results.md, 2026-12-04); Block A is mixed (2022-2023 viewed, 2017-2021 not known to be viewed); "
          "the 70/30 split (2024-01-01 17:00 UTC) was fixed by M-0008 Amendment 4 after outcomes existed. No parameter is tuned here: every rule is fixed before any count.")
SOL_NOTE = "SOL starts at its first full Denver day after its first Coinbase 1h bar (2021-06-17); earlier SOL is not measured"
COMPARATORS = ("M1", "M2", "B1", "SAME")
def same_of(name): return ("B-" if name.startswith("W-") else "W-") + name[2:]

def run_window(mk, window, cost, draws=1000, nboot=10000, tag=TAG, with_rand=True):
    """returns (res, per_buy_df). res is JSON-safe; the monthly paired series are stored under res['series']."""
    sims = {n: {} for n in W.ALL_SCHEDULES}; c3 = {}; coins = [c for c in mk.coins if mk.eff(c, window)]
    for coin in coins:
        ab = mk.eff(coin, window)
        for name in W.ALL_SCHEDULES:
            buys = W.schedule_fn(name)(*ab); sims[name][coin] = {}
            for row in cost.rows(): sims[name][coin][row] = W.simulate(mk, coin, buys, ab[0], ab[1], cost.rt(coin, row), keep_fills=(row == "pf"))
        c3[coin] = {row: W.simulate_c3(mk, coin, ab[0], ab[1], cost.rt(coin, row)) for row in cost.rows()}
    out = dict(window=window, coins=coins, eff_start={c: mk.eff(c, window)[0] for c in coins}, end=W.WINDOWS[window][1], variants={}, c3={}, series={}, rows=list(cost.rows()))
    pbs = []
    for name in W.ALL_SCHEDULES:
        v = dict(coins={}, vs={}); allpb = []
        for coin in coins:
            s = sims[name][coin]["pf"]
            if s is None: v["coins"][coin] = dict(n_scheduled=0); continue
            pb = W.per_buy(mk, coin, name, window, s, cost.rt(coin, "pf")); allpb.append(pb)
            v["coins"][coin] = dict(n_scheduled=s["n_scheduled"], n_filled=s["n_filled"], n_skipped=s["n_skipped"], net_usd=s["net_usd"], gross_usd=s["gross_usd"], fees_usd=s["fees_usd"],
                                    ret_pct=s["ret_pct"], max_dd_pct=s["max_dd_pct"], sharpe=s["sharpe"], win_rate_buys=(float((pb.net_ret > 0).mean()) if len(pb) else None),
                                    rows={row: (sims[name][coin][row]["net_usd"] if sims[name][coin][row] else None) for row in cost.rows()})
        live = [v["coins"][c] for c in coins if v["coins"][c].get("n_scheduled")]
        pbd = pd.concat(allpb) if allpb else pd.DataFrame(); pbs.append(pbd)
        v["pooled"] = dict(n_scheduled=sum(x["n_scheduled"] for x in live), n_filled=sum(x["n_filled"] for x in live), n_skipped=sum(x["n_skipped"] for x in live),
                           net_usd=sum(x["net_usd"] for x in live), capital=W.BANK * len(live), ret_pct=(sum(x["net_usd"] for x in live) / (W.BANK * len(live)) * 100) if live else None,
                           win_rate_buys=(float((pbd.net_ret > 0).mean()) if len(pbd) else None),
                           rows={row: sum((sims[name][c][row]["net_usd"] if sims[name][c][row] else 0.0) for c in coins) for row in cost.rows()})
        out["variants"][name] = v
    # paired comparisons (pooled over coins, month clusters)
    for name in W.WEEKLY + W.BIWEEKLY:
        for cn in COMPARATORS:
            ctrl = same_of(name) if cn == "SAME" else cn
            if cn != "SAME" and ctrl == name: continue
            e = {}
            for row in cost.rows():
                keys, d = W.pooled_diff([sims[name][c][row] for c in coins], [sims[ctrl][c][row] for c in coins])
                if row == "pf":
                    e["pf"] = W.paired_stats(d, f"{name}|{ctrl}|{window}|{tag}", nboot); e["pf"]["ctrl"] = ctrl
                    if cn == "M1": out["series"][name] = {str(k): float(x) for k, x in zip(keys, d)}
                else:
                    n = len(d); sd = float(d.std(ddof=1)) if n > 2 else 0.0
                    e[row] = dict(total=float(d.sum()), t=(float(d.mean() / (sd / np.sqrt(n))) if sd > 0 else None), n_months=n)
            pc = {}
            for c in coins:
                k2, d2 = W.pooled_diff([sims[name][c]["pf"]], [sims[ctrl][c]["pf"]]); pc[c] = W.paired_stats(d2, f"{name}|{ctrl}|{window}|{c}|{tag}", min(nboot, 5000))
            e["per_coin_pf"] = pc; out["variants"][name]["vs"][cn] = e
    # buy-and-hold level (C3)
    for coin in coins:
        out["c3"][coin] = {row: (None if c3[coin][row] is None else {k: c3[coin][row][k] for k in ("net_usd", "ret_pct", "max_dd_pct", "sharpe")}) for row in cost.rows()}
    out["c3_pooled_net_pf"] = sum(c3[c]["pf"]["net_usd"] for c in coins if c3[c]["pf"])
    # random-weekday control (pooled pf net of one random-weekday-per-week book per coin)
    if with_rand and draws > 0:
        rs = []
        for i in range(draws):
            tot = 0.0
            for coin in coins:
                ab = mk.eff(coin, window); b = W.random_week_buys(ab[0], ab[1], W.rng_from(f"rand|{window}|{coin}|{i}|{tag}"))
                x = W.net_only(mk, coin, b, ab[0], ab[1], cost.rt(coin, "pf")); tot += x if x is not None else 0.0
            rs.append(tot)
        rs = np.array(rs); out["random_weekday"] = dict(draws=draws, median=float(np.median(rs)), p05=float(np.percentile(rs, 5)), p95=float(np.percentile(rs, 95)),
                                                         mean=float(rs.mean()))
        for name in W.WEEKLY + W.BIWEEKLY:
            x = out["variants"][name]["pooled"]["net_usd"]; out["variants"][name]["p_random_weekday"] = float((1 + (rs >= x - 1e-9).sum()) / (1 + draws))
    else: out["random_weekday"] = None
    full = pd.concat([p for p in pbs if len(p)]) if any(len(p) for p in pbs) else pd.DataFrame()
    return out, full

def regime_tables(per_buy_df):
    return {n: W.regime_split(per_buy_df[per_buy_df.variant == n]) for n in per_buy_df.variant.unique()} if len(per_buy_df) else {}

# ---------------- set level ----------------
def _align(series_by, names):
    keys = sorted({k for n in names for k in series_by[n]}, key=int)
    return keys, np.array([[series_by[n].get(k, 0.0) for n in names] for k in keys], float)

def block_set_stats(res, n_cum):
    """Holm m = 7 over the 7 weekly variants (primary p = paired sign-flip p vs M1, Kraken pf), DSR at n_cum / N_REF / N_SET, PBO, per-variant block gates."""
    n_cum = max(int(n_cum), W.N_CUM_MIN); names = list(W.WEEKLY); V = res["variants"]
    pv = [V[n]["vs"]["M1"]["pf"]["p_sign"] if V[n]["vs"]["M1"]["pf"].get("p_sign") is not None else 1.0 for n in names]
    adj = dict(zip(names, ST.holm(pv, W.M_HOLM)))
    keys, M = _align(res["series"], names); srs = [float(M[:, i].mean() / M[:, i].std(ddof=1)) if M[:, i].std(ddof=1) > 0 else 0.0 for i in range(len(names))]
    var_sr = float(np.var(srs, ddof=1)); pbo = ST.pbo_cscv(M, 16) if len(M) >= 32 else dict(pbo=None, note="fewer than 32 months")
    out = dict(holm_m=W.M_HOLM, holm_adj=adj, n_cum=n_cum, var_sr=var_sr, pbo=pbo, per={})
    for i, n in enumerate(names):
        v = V[n]; vs = v["vs"]["M1"]; pf = vs["pf"]; s = M[:, i]
        var_loo = float(np.var([x for k, x in enumerate(srs) if k != i], ddof=1)); dloo = ST.dsr(s, n_cum, var_loo)   # DESCRIPTIVE ONLY (PREREG sec 7); the gate uses var_sr over all 7
        dc = ST.dsr(s, n_cum, var_sr); d340 = ST.dsr(s, W.N_CUM_FLOOR_PREREG, var_sr); d352 = ST.dsr(s, W.N_CUM_352, var_sr); dset = ST.dsr(s, W.N_SET, var_sr)
        g = {"G1_n>=100": v["pooled"]["n_filled"] >= 100, "G2_t>3": pf.get("t") is not None and pf["t"] > 3,
             "G3_delta>0_pf_and_2x": vs["pf"].get("total") is not None and vs["pf"]["total"] > 0 and vs["pf2x"]["total"] > 0,
             f"G4_holm{W.M_HOLM}<0.05": adj[n] < 0.05, "G5_random_weekday_p<=0.05": v.get("p_random_weekday") is not None and v["p_random_weekday"] <= 0.05,
             f"G6_dsr{n_cum}>=0.95": dc.get("dsr") is not None and dc["dsr"] >= 0.95, "G7_pbo<=0.5(set)": pbo.get("pbo") is not None and pbo["pbo"] <= 0.5}
        g["passed"] = all(g.values()); notes = []
        if v["pooled"]["n_filled"] < 100: notes.append(INSUFF)
        out["per"][n] = dict(holm_p=adj[n], raw_p=pf.get("p_sign"), t=pf.get("t"), dsr_cum=dc, dsr_loo_descriptive=dloo, dsr_340=d340, dsr_352=d352, dsr_set7=dset, gates=g, notes=notes, label=LABEL)
    return out

def verdict(a, b, na, nb):
    if a is None or b is None: return "not measured"
    if na < 100 or nb < 100: return INSUFF
    return "CANDIDATE (SCREEN), viewed window, forward confirmation required" if a["gates"]["passed"] and b["gates"]["passed"] else "FAIL"

def picks_from(res):
    """PRE-STATED RULE (PREREG sec 7): best day = highest pooled Kraken-pf net $ (= delta vs M1 + M1's constant) in the window; ties -> earlier weekday."""
    out = {}
    for fam, names in (("weekly", W.WEEKLY), ("biweekly", W.BIWEEKLY)):
        sc = [(res["variants"][n]["pooled"]["net_usd"], -i, n) for i, n in enumerate(names)]
        sc.sort(reverse=True); out[fam] = dict(best=sc[0][2], ranking=[(n, round(v, 6)) for v, _, n in sc])
    return out

def jdump(o, p):
    def f(x):
        if isinstance(x, (np.integer,)): return int(x)
        if isinstance(x, (np.floating,)): return float(x)
        if isinstance(x, np.ndarray): return x.tolist()
        return str(x)
    Path_write(p, json.dumps(o, indent=1, default=f))
def Path_write(p, s):
    from pathlib import Path
    Path(p).parent.mkdir(parents=True, exist_ok=True); Path(p).write_text(s)
