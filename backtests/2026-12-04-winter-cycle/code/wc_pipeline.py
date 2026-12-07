"""WINTER-CYCLE pipeline: one variant x one block end to end (signals -> LOCKED round-2 engine -> controls -> statistics) and set-level Holm (m = 13),
DSR, PBO, gates and verdicts. Spec: PREREG secs 8-12. The engine, cost rows, cluster t, bootstrap, DSR, PBO, Holm, perm p and gates are the locked
round-2 ones; this file only builds signal lists and calls them."""
import wc_common as WCC
import numpy as np, pandas as pd
import wc_signals as G, phi_signals as X
C, E, ST, PL = WCC.C, WCC.E, WCC.ST, WCC.PL
BASE_ROWS = ("gross", "pf", "pf2x", "maker", "ref070", "ref140")
BLOCK_DAYS = {"4h": 7, "1d": 14}
BES = ("BTC", "ETH", "SOL"); LB8 = ("APT", "ATOM", "ETC", "FIL", "HBAR", "NEAR", "POL", "SHIB")
SURV = "SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not"
MIXED_A = ("BLOCK A IS MIXED: 2022-01-01..2024-01-01 17:00 UTC was viewed by earlier studies (five-year lookback, Fib round 1 for BTC/ETH/SOL, round 2, "
           "low-fee scalping BTC/ETH/SOL 1m); 2017-2021 is not known to be viewed, not verified")
SPLIT_NOTE = "The 70/30 split (2024-01-01 17:00 UTC) was moved to that instant at 14:16 MST on 2026-12-04, after ten-year lookback outcomes existed (round-2 Amendment 4); this set inherits it."
LABEL = {n: "SCREEN" for n in G.VARIANTS}
for n in ("CX-PHI-SWING-4h-S", "CX-PHI-CONF-4h"): LABEL[n] = "INFORMATION-ONLY"     # same reasons as the phi-designs prereg sec 1
M_HOLM = 13; N_TRIALS_SET = 13; N_TRIALS_CUM = 264
S2022 = 1641020400; S2026 = 1767250800

def tf_of(name): return "1d" if name in G.WC or name.endswith("-1d") else "4h"
def rows_for(cost): return BASE_ROWS + (("bus", "bus2x") if getattr(cost, "bus", None) is not None else ())
def score(R, Ld): return PL.score(R, Ld)
def mean_or0(R): return PL.mean_or0(R)
def max_dd(R):
    if not R.equity: return 0.0
    e = np.concatenate([[E.BANK], np.array([x[1] for x in R.equity], float)]); pk = np.maximum.accumulate(e); return float(((e - pk) / pk).min())

def in_block(sigs, t0, t1): return [s for s in sigs if t0 <= s.t_sig < t1]
def counts(sigs):
    d = {}
    for s in sigs: d[s.coin] = d.get(s.coin, 0) + 1
    return d

# ---------------- controls (signal construction only) ----------------
def matched_random(mkt, name, block, cnt, rng):
    out = []
    for coin in sorted(cnt):
        if name in G.WC:
            df, pos, hold = G.wc_eligible(mkt, coin, name, block); tf = "1d"
            if len(pos) == 0: continue
            for p in sorted(rng.choice(pos, size=min(cnt[coin], len(pos)), replace=False)):
                if hold[p] > 0: out.append(G._sig(coin, tf, df, int(p), int(hold[p]), "rand"))
        else:
            df, pos, tf = G.cx_eligible(mkt, coin, name, block)
            if len(pos) == 0: continue
            for p in sorted(rng.choice(pos, size=min(cnt[coin], len(pos)), replace=False)):
                out.append(G._sig(coin, tf, df, int(p), G.cx_hold(mkt, coin, tf, int(p)), "rand", C.COOLDOWN[tf]))
    return out

def circular_shift(mkt, name, block, sigs, rng):
    """each coin's signal bars shifted by one random offset within its eligible block bars (spacing kept); each signal keeps its hold and cooldown."""
    by = {}
    for s in sigs: by.setdefault(s.coin, []).append(s)
    out = []
    for coin in sorted(by):
        if name in G.WC: df, pos, _ = G.wc_eligible(mkt, coin, name, block); tf = "1d"
        else: df, pos, tf = G.cx_eligible(mkt, coin, name, block)
        if len(pos) == 0: continue
        idx = {int(df.index[p] + C.BAR[tf]): k for k, p in enumerate(pos)}; off = int(rng.integers(1, max(len(pos), 2)))
        for s in by[coin]:
            k = idx.get(s.t_sig)
            if k is None: continue
            p = int(pos[(k + off) % len(pos)])
            out.append(E.Sig(coin, 1, int(df.index[p] + C.BAR[tf]), "market", stop_frac=s.stop_frac, tgt_frac=s.tgt_frac, hold_s=s.hold_s, cooldown_s=s.cooldown_s, tag="shift"))
    return out

def hold_permutation(sigs, rng):
    """CX only: same entries, the measured holds permuted across the variant's signals in the block."""
    if not sigs: return []
    hs = rng.permutation([s.hold_s for s in sigs])
    return [E.Sig(s.coin, 1, s.t_sig, "market", stop_frac=s.stop_frac, tgt_frac=s.tgt_frac, hold_s=int(h), cooldown_s=s.cooldown_s, tag="holdperm") for s, h in zip(sigs, hs)]

def placebo(mkt, name, rng, which="joint"):
    if name in G.WC: q = WCC.placebo_q(rng); return G.signals_for(mkt, name, q=q), dict(q=q)
    d = X.parse(G.CX[name])[0]
    if d == "CONF":
        q = WCC.placebo_q(rng) if which in ("joint", "q") else WCC.PHI
        r = float(rng.choice(WCC.P.FIB_GRID)) if which in ("joint", "r") else 0.618
        return G.signals_for(mkt, name, q=q, r=r), dict(q=q, r=r)
    q = WCC.placebo_q(rng); return G.signals_for(mkt, name, q=q), dict(q=q)

def control_plan(name):
    """gating controls, in order; the first is the PRIMARY (Holm) control."""
    if name in G.WC:
        if G.WC[name][1] is None: return ["phase_surrogate", "random_entry", "shuffle"]
        return ["primary_placebo", "random_entry", "shuffle", "phase_surrogate"]
    ctl = ["primary_placebo", "random_entry", "shuffle", "hold_permutation"]
    if X.parse(G.CX[name])[0] == "CONF": ctl += ["placebo_q_only", "placebo_r_only"]
    return ctl
CTRL_SEED = {"primary_placebo": 1, "random_entry": 2, "shuffle": 3, "phase_surrogate": 4, "bootstrap": 5, "hold_permutation": 6, "placebo_q_only": 7, "placebo_r_only": 8, "data_surrogate": 9}

def run_variant(mkt, name, block, cost, draws=1000, do_controls=True, bootB=10000, surrB=200, extras=True):
    tf = tf_of(name); Ld = BLOCK_DAYS[tf]; t0, t1 = E.block_bounds(block); bi = 0 if block == "train" else 1; vi = G.VARIANTS.index(name)
    g = lambda c: WCC.rng_for(bi, vi, c)
    sigs = G.signals_for(mkt, name); bs = in_block(sigs, t0, t1)
    res = dict(variant=name, block=block, t0=t0, t1=t1, label=LABEL[name], tags=[SURV, MIXED_A, SPLIT_NOTE], primary=control_plan(name)[0])
    runs = {row: E.run_book(mkt, bs, t0, t1, row, cost) for row in rows_for(cost)}
    res["rows"] = {row: score(R, Ld) for row, R in runs.items()}
    if "bus" not in runs: res["rows"]["bus"] = res["rows"]["bus2x"] = "not measured (BINANCEUS-FEES.md absent, unlogged or unparsable)"
    res["book"] = {row: dict(total_return=float(R.final_equity / E.BANK - 1), net_usd=float(R.final_equity - E.BANK), max_dd=max_dd(R)) for row, R in runs.items()}
    Rpf = runs["pf"]; res["skips"] = Rpf.skips; res["open_at_end"] = len(Rpf.open_at_end); res["n_signals_in_block"] = len(bs)
    d = Rpf.trades_df(); res["hold_bars_median"] = float(np.median([s.hold_s / C.BAR[tf] for s in bs])) if bs else None
    res["daily_returns"] = Rpf.daily_returns(); res["trades"] = d; res["fills"] = pd.DataFrame(Rpf.fills)
    dr = res["daily_returns"]; sd = float(dr.std(ddof=1)) if len(dr) > 2 else 0.0
    res["sharpe_daily_pf"] = float(dr.mean() / sd) if sd > 0 else None; res["sharpe_ann365_pf"] = float(dr.mean() / sd * np.sqrt(365)) if sd > 0 else None
    if extras:
        for tag, coins in (("BTC_ETH_SOL", [c for c in BES if c in mkt.coins]), ("ex_lowerbound8", [c for c in mkt.coins if c not in LB8])):
            res[tag] = score(E.run_book(mkt, [s for s in bs if s.coin in coins], t0, t1, "pf", cost), Ld)
        res["signal_level_uncapped"] = score(E.run_book(mkt, bs, t0, t1, "pf", cost, mode="signal"), Ld)
    if not do_controls: return res
    mu = lambda sg: mean_or0(E.run_book(mkt, in_block(sg, t0, t1), t0, t1, "pf", cost))
    ctrl = {}; cnt = counts(bs)
    for c in control_plan(name):
        rr = g(CTRL_SEED[c]); v = []
        for _ in range(draws):
            if c == "primary_placebo": v.append(mu(placebo(mkt, name, rr)[0]))
            elif c == "placebo_q_only": v.append(mu(placebo(mkt, name, rr, "q")[0]))
            elif c == "placebo_r_only": v.append(mu(placebo(mkt, name, rr, "r")[0]))
            elif c == "random_entry": v.append(mu(matched_random(mkt, name, block, cnt, rr)))
            elif c == "shuffle": v.append(mu(circular_shift(mkt, name, block, bs, rr)))
            elif c == "phase_surrogate": v.append(mu(G.signals_for(mkt, name, deltas=G.random_deltas(mkt, rr, name))))
            elif c == "hold_permutation": v.append(mu(hold_permutation(bs, rr)))
        ctrl[c] = v
    obs = res["rows"]["pf"]["mean"]
    res["ctrl_ps"] = {k: ST.perm_p(obs, v) for k, v in ctrl.items()}; res["ctrl_means"] = ctrl
    sc = Rpf.scored(); res["bootstrap"] = ST.block_bootstrap(sc.ret_on_eq.values, sc.fill_t.values, Ld, bootB, g(5)) if len(sc) else None
    if name in G.WC and surrB:
        import wc_surrogate as SU; res["data_surrogate_diagnostic"] = SU.run(mkt, name, block, cost, B=surrB, seed=int(g(9).integers(2**31)))
    return res

def set_stats(results):
    names = [n for n in G.VARIANTS if n in results]
    pv = [results[n]["ctrl_ps"][results[n]["primary"]] if results[n]["rows"]["pf"]["n"] > 0 else 1.0 for n in names]
    adj = ST.holm(pv, M_HOLM)
    series = pd.concat([results[n]["daily_returns"].rename(n) for n in names], axis=1).fillna(0.0)
    srs = [float(series[n].mean() / series[n].std(ddof=1)) if series[n].std(ddof=1) > 0 else 0.0 for n in names]
    var_sr = float(np.var(srs, ddof=1)) if len(srs) > 1 else 0.0
    pbo = ST.pbo_cscv(series.values, 16) if len(names) >= 2 and len(series) >= 32 else dict(pbo=None)
    out = dict(holm_m=M_HOLM, holm_adj=dict(zip(names, adj)), var_sr=var_sr, pbo=pbo, n_trials_set=N_TRIALS_SET, n_trials_cum=N_TRIALS_CUM, per={})
    for n, a in zip(names, adj):
        r = results[n]; pf = r["rows"]["pf"]
        ds = ST.dsr(series[n].values, N_TRIALS_SET, var_sr); dc = ST.dsr(series[n].values, N_TRIALS_CUM, var_sr)
        gt = ST.gates(dict(n=pf["n"], t=pf["t"], mean_pf=pf["mean"], mean_2x=r["rows"]["pf2x"]["mean"], p_holm12=a, ctrl_ps=r.get("ctrl_ps"), dsr76=dc["dsr"]))
        gt = {k.replace("holm12", f"holm{M_HOLM}").replace("dsr76", f"dsr{N_TRIALS_CUM}"): v for k, v in gt.items()}
        gt["G7_pbo<=0.5(set)"] = pbo.get("pbo") is not None and pbo["pbo"] <= 0.5
        gt["passed"] = all(v for k, v in gt.items() if k != "passed")
        notes = []
        if pf["n"] < 100: notes.append("insufficient sample (<100 scored trades)")
        if pf["mean"] is not None and pf["mean"] > 0 and not (r["rows"]["pf2x"]["mean"] is not None and r["rows"]["pf2x"]["mean"] > 0): notes.append("not robust to cost doubling")
        b = r.get("BTC_ETH_SOL", {})
        if gt["passed"] and (b.get("n", 0) < 30 or b.get("mean") is None or b["mean"] <= 0): notes.append("survivorship-suspect")
        if not gt["passed"] and r["rows"]["maker"]["mean"] is not None and r["rows"]["maker"]["mean"] > 0 and (pf["mean"] is None or pf["mean"] <= 0): notes.append("positive only on the maker sensitivity row (status unchanged)")
        out["per"][n] = dict(dsr_set=ds, dsr_cum=dc, gates=gt, notes=notes, label=LABEL[n])
    return out

def verdict(gA, gB, n):
    if gA is None or gB is None: return "not measured"
    if gA["passed"] and gB["passed"]:
        return "CANDIDATE (SCREEN), viewed window, forward confirmation required" if LABEL[n] == "SCREEN" else "information-only pass: no weight; forward or paper confirmation required (paper only with the Owner’s approval)"
    return "FAIL"

def window_books(mkt, name, cost):
    sigs = G.signals_for(mkt, name); out = {}
    for w, lo in (("full_10y", C.WINDOW_START), ("2022_2027", S2022), ("2026_only", S2026)):
        o = {}
        for row in ("pf", "pf2x", "maker", "gross") + (("bus", "bus2x") if getattr(cost, "bus", None) is not None else ()):
            R = E.run_book(mkt, in_block(sigs, lo, C.END_EXCL), lo, C.END_EXCL, row, cost); d = R.scored()
            o[row] = dict(net_usd=float(R.final_equity - E.BANK), n=int(len(d)), win=float((d.net > 0).mean()) if len(d) else None, max_dd=max_dd(R), open_at_end=len(R.open_at_end))
        out[w] = o
    return out

def buy_hold(mkt, cost, t0, t1):
    out = {}; basket = []
    for coin in mkt.coins:
        a = mkt.a[coin]; i0 = int(np.searchsorted(a["ts"], t0)); i1 = int(np.searchsorted(a["ts"], t1)) - 1
        if i0 >= a["n"] or i1 <= i0: continue
        late = a["ts"][i0] - t0 > 24 * 3600; ret = a["c"][i1] / a["o"][i0] * (1 - cost.rt(coin, "pf")) - 1
        if not late: basket.append(ret)
        if coin in BES: out[coin] = dict(ret=float(ret), from_utc=str(pd.Timestamp(int(a["ts"][i0]), unit="s", tz="UTC")), late_start=bool(late))
    out["basket_eq_weight"] = dict(ret=float(np.mean(basket)) if basket else None, n_coins=len(basket)); return out

def folds(trades, block):
    if not len(trades): return {}
    d = trades[trades.scored]; out = {}
    for y, gg in d.groupby(pd.to_datetime(d.fill_t, unit="s", utc=True).dt.year.values):
        x = gg.ret_on_eq.values; t = float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if len(x) > 2 and x.std(ddof=1) > 0 else None
        out[f"{block}:{y}"] = dict(n=int(len(x)), mean=float(x.mean()), trade_t=t)
    return out

def per_coin(trades):
    if not len(trades): return {}
    d = trades[trades.scored]; out = {}
    for c, gg in d.groupby("coin"):
        x = gg.ret_on_eq.values
        out[c] = dict(n=int(len(x)), mean=float(x.mean()), win=float((gg.net > 0).mean()), lower_bound_cost=c in LB8,
                      trade_t=float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if len(x) > 2 and x.std(ddof=1) > 0 else None)
    return out
