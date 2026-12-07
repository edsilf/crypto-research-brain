"""WINTER-2 pipeline: one variant x one block end to end (trading: signals -> LOCKED round-2 engine -> controls -> statistics; DCA: w2_dca) and the
set level (Holm m = 10, DSR at N_CUM raise-only, PBO, gates G1-G7, verdict wording). Spec: PREREG secs 4-9."""
import wc_common as WCC
import numpy as np, pandas as pd
import w2_signals as G, w2_dca as D
C, E, ST, PL = WCC.C, WCC.E, WCC.ST, WCC.PL
BASE_ROWS = ("gross", "pf", "pf2x", "maker", "ref070", "ref140")
BLOCK_DAYS = {"4h": 7, "1d": 14}
BES = ("BTC", "ETH", "SOL"); LB8 = ("APT", "ATOM", "ETC", "FIL", "HBAR", "NEAR", "POL", "SHIB")
SURV = "SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not"
MIXED_A = ("BLOCK A IS MIXED: 2022-01-01..2024-01-01 17:00 UTC was viewed by earlier studies; 2017-2021 is not known to be viewed, not verified; "
           "WINTER-CYCLE train results (same W = 200 rule as ideas A and D) were read before this prereg")
SPLIT_NOTE = "The 70/30 split (2024-01-01 17:00 UTC) was moved to that instant at 14:16 MST on 2026-12-04, after ten-year lookback outcomes existed (round-2 Amendment 4); this set inherits it."
DCA_BLOCK_NOTE = "DCA blocks are calendar months: A = 2017-01..2023-12, B = 2024-01..2026-11; the 2024-01-01 00:00 UTC M1 buy (17 h before SPLIT) is in Block B."
LABEL = {n: "SCREEN" for n in G.VARIANTS}
M_HOLM = 10; N_TRIALS_SET = 10; N_CUM_MIN = 340; N_REF = 330
SEED0 = 26261205
INSUFF = "INSUFFICIENT SAMPLE (n < 100): no verdict on edge"
RR_NOTE = {"W2-C-FW-STRONG": "R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially",
           "W2-C-FW-PHI": "R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially",
           "W2-D-RANK-TOP3": "R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially",
           "W2-D-RANK-TOP5": "R:R not defined at entry (time exit + 5% stop, no target); engine R:R check passes trivially",
           "W2-E-COMP-4h": "explicit target h1 and stop at L; engine skips R:R < 1.5 (count in skips.rr_below_1_5)"}
def rng_for(block_i, var_i, ctrl_i): return np.random.default_rng(SEED0 + 100000 * block_i + 1000 * var_i + ctrl_i)
def rows_for(cost): return BASE_ROWS + (("bus", "bus2x") if getattr(cost, "bus", None) is not None else ())
def max_dd(R):
    if not R.equity: return 0.0
    e = np.concatenate([[E.BANK], np.array([x[1] for x in R.equity], float)]); pk = np.maximum.accumulate(e); return float(((e - pk) / pk).min())
def in_block(sigs, t0, t1): return [s for s in sigs if t0 <= s.t_sig < t1]
def counts(sigs):
    d = {}
    for s in sigs: d[s.coin] = d.get(s.coin, 0) + 1
    return d

# ---------------- trading controls (signal construction only) ----------------
def eligible(mkt, name, coin, block):
    """(df, pos, hold or None, tf)"""
    if name.startswith("W2-C-"): df, pos, hold = G.fw_eligible(mkt, coin, block); return df, pos, hold, "1d"
    if name.startswith("W2-D-"):
        df, pos, hold = G.rank_eligible(mkt, coin, block); return df, pos, hold, "1d"
    df, pos = G.comp_eligible(mkt, coin, block); return df, pos, None, "4h"

def matched_random(mkt, name, block, bs, rng):
    cnt = counts(bs); out = []
    fr = [(s.stop_frac, s.tgt_frac) for s in bs]
    for coin in sorted(cnt):
        df, pos, hold, tf = eligible(mkt, name, coin, block)
        if len(pos) == 0: continue
        for p in sorted(rng.choice(pos, size=min(cnt[coin], len(pos)), replace=False)):
            if hold is not None:
                if hold[p] > 0: out.append(G._sig(coin, tf, df, int(p), int(hold[p]), "rand"))
            else:
                sf, tg = fr[int(rng.integers(0, len(fr)))]
                out.append(G._sig(coin, tf, df, int(p), G.COMP_HOLD, "rand", G.COMP_COOL, stop_frac=sf, tgt_frac=tg))
    return out

def circular_shift(mkt, name, block, sigs, rng):
    by = {}
    for s in sigs: by.setdefault(s.coin, []).append(s)
    out = []
    for coin in sorted(by):
        df, pos, _, tf = eligible(mkt, name, coin, block)
        if len(pos) == 0: continue
        idx = {int(df.index[p] + C.BAR[tf]): k for k, p in enumerate(pos)}; off = int(rng.integers(1, max(len(pos), 2)))
        for s in by[coin]:
            k = idx.get(s.t_sig)
            if k is None: continue
            p = int(pos[(k + off) % len(pos)])
            out.append(E.Sig(coin, 1, int(df.index[p] + C.BAR[tf]), "market", stop_frac=s.stop_frac, tgt_frac=s.tgt_frac, hold_s=s.hold_s, cooldown_s=s.cooldown_s, tag="shift"))
    return out

def control_plan(name):
    """gating controls in order; the first is the PRIMARY (Holm) control (PREREG sec 8)."""
    if name == "W2-C-FW-STRONG": return ["phase_surrogate", "random_entry", "shuffle"]
    if name == "W2-C-FW-PHI": return ["primary_placebo", "random_entry", "shuffle", "phase_surrogate"]
    if name.startswith("W2-D-"): return ["random_rank", "phase_surrogate", "random_entry", "shuffle"]
    return ["primary_placebo", "random_entry", "shuffle"]
CTRL_SEED = {"primary_placebo": 1, "random_rank": 1, "random_entry": 2, "shuffle": 3, "phase_surrogate": 4, "bootstrap": 5}

def control_sigs(mkt, name, c, block, bs, rr):
    if c == "primary_placebo":
        q = WCC.placebo_q(rr)
        return G.signals_for(mkt, name, q=q) if name.startswith("W2-C-") else G.signals_for(mkt, name, r=1.0 / q)
    if c == "random_rank": return G.signals_for(mkt, name, rng=rr)
    if c == "phase_surrogate":
        Ws = G.FW_W if name.startswith("W2-C-") else (G.W200,)
        return G.signals_for(mkt, name, deltas=G.random_deltas(rr, mkt.coins, Ws))
    if c == "random_entry": return matched_random(mkt, name, block, bs, rr)
    if c == "shuffle": return circular_shift(mkt, name, block, bs, rr)
    raise ValueError(c)

def run_trade(mkt, name, block, cost, draws=1000, do_controls=True, bootB=10000, extras=True):
    tf = G.tf_of(name); Ld = BLOCK_DAYS[tf]; t0, t1 = E.block_bounds(block); bi = 0 if block == "train" else 1; vi = G.VARIANTS.index(name)
    sigs = G.signals_for(mkt, name); bs = in_block(sigs, t0, t1)
    res = dict(variant=name, block=block, t0=t0, t1=t1, label=LABEL[name], tags=[SURV, MIXED_A, SPLIT_NOTE], primary=control_plan(name)[0], rr_note=RR_NOTE[name])
    if name == "W2-E-COMP-4h":
        _, downs = G.comp_signals(mkt, with_downs=True); res["downside_breakouts_not_traded_all_blocks"] = downs
    runs = {row: E.run_book(mkt, bs, t0, t1, row, cost) for row in rows_for(cost)}
    res["rows"] = {row: PL.score(R, Ld) for row, R in runs.items()}
    if "bus" not in runs: res["rows"]["bus"] = res["rows"]["bus2x"] = "not measured (BINANCEUS-FEES.md absent, unlogged or unparsable)"
    res["book"] = {row: dict(total_return=float(R.final_equity / E.BANK - 1), net_usd=float(R.final_equity - E.BANK), max_dd=max_dd(R)) for row, R in runs.items()}
    Rpf = runs["pf"]; res["skips"] = Rpf.skips; res["open_at_end"] = len(Rpf.open_at_end); res["n_signals_in_block"] = len(bs)
    res["hold_bars_median"] = float(np.median([s.hold_s / C.BAR[tf] for s in bs])) if bs else None
    res["daily_returns"] = Rpf.daily_returns(); res["trades"] = Rpf.trades_df(); res["fills"] = pd.DataFrame(Rpf.fills)
    dr = res["daily_returns"]; sd = float(dr.std(ddof=1)) if len(dr) > 2 else 0.0
    res["sharpe_daily_pf"] = float(dr.mean() / sd) if sd > 0 else None; res["sharpe_ann365_pf"] = float(dr.mean() / sd * np.sqrt(365)) if sd > 0 else None
    if extras:
        for tag, coins in (("BTC_ETH_SOL", [c for c in BES if c in mkt.coins]), ("ex_lowerbound8", [c for c in mkt.coins if c not in LB8])):
            res[tag] = PL.score(E.run_book(mkt, [s for s in bs if s.coin in coins], t0, t1, "pf", cost), Ld)
        res["signal_level_uncapped"] = PL.score(E.run_book(mkt, bs, t0, t1, "pf", cost, mode="signal"), Ld)
    if not do_controls: return res
    mu = lambda sg: PL.mean_or0(E.run_book(mkt, in_block(sg, t0, t1), t0, t1, "pf", cost))
    ctrl = {}
    for c in control_plan(name):
        rr = rng_for(bi, vi, CTRL_SEED[c]); ctrl[c] = [mu(control_sigs(mkt, name, c, block, bs, rr)) for _ in range(draws)]
    obs = res["rows"]["pf"]["mean"]
    res["ctrl_ps"] = {k: ST.perm_p(obs, v) for k, v in ctrl.items()}; res["ctrl_means"] = {k: float(np.mean(v)) for k, v in ctrl.items()}
    sc = Rpf.scored(); res["bootstrap"] = ST.block_bootstrap(sc.ret_on_eq.values, sc.fill_t.values, Ld, bootB, rng_for(bi, vi, 5)) if len(sc) else None
    return res

def run_variant(mkt, name, block, cost, draws=1000, bootB=10000):
    if name in G.DCA_VARIANTS:
        bi = 0 if block == "train" else 1; vi = G.VARIANTS.index(name)
        r = D.run_variant(mkt, name, block, cost, lambda c: rng_for(bi, vi, c), draws=draws, rows=rows_for(cost), bootB=bootB)
        r.update(label=LABEL[name], tags=[SURV, MIXED_A, SPLIT_NOTE, DCA_BLOCK_NOTE]); return r
    return run_trade(mkt, name, block, cost, draws=draws, bootB=bootB)

# ---------------- set level ----------------
def _n(r): return r["stats"]["n"] if "stats" in r else r["rows"]["pf"]["n"]
def _mean(r): return r["stats"]["mean"] if "stats" in r else r["rows"]["pf"]["mean"]
def _t(r): return r["stats"]["t"] if "stats" in r else r["rows"]["pf"]["t"]
def _mean2x(r): return r["stats"]["mean"] if "stats" in r else r["rows"]["pf2x"]["mean"]
def _series(r): return r["monthly_mean_g"] if "stats" in r else r["daily_returns"]

def set_stats(results, n_cum):
    n_cum = max(int(n_cum), N_CUM_MIN)
    names = [n for n in G.VARIANTS if n in results]
    pv = [results[n]["ctrl_ps"][results[n]["primary"]] if _n(results[n]) > 0 else 1.0 for n in names]
    adj = dict(zip(names, ST.holm(pv, M_HOLM)))
    out = dict(holm_m=M_HOLM, holm_adj=adj, n_trials_set=N_TRIALS_SET, n_trials_cum=n_cum, n_trials_ref=N_REF, groups={}, per={})
    for gname, grp in (("DCA", [n for n in names if n in G.DCA_VARIANTS]), ("TRADING", [n for n in names if n in G.TRADE_VARIANTS])):
        if not grp: continue
        series = pd.concat([pd.Series(_series(results[n])).rename(n) for n in grp], axis=1).fillna(0.0)
        srs = [float(series[n].mean() / series[n].std(ddof=1)) if series[n].std(ddof=1) > 0 else 0.0 for n in grp]
        var_sr = float(np.var(srs, ddof=1)) if len(srs) > 1 else 0.0
        pbo = ST.pbo_cscv(series.values, 16) if len(grp) >= 2 and len(series) >= 32 else dict(pbo=None)
        out["groups"][gname] = dict(variants=grp, var_sr=var_sr, pbo=pbo, series_unit=("monthly mean g" if gname == "DCA" else "daily pf book return"))
        for n in grp:
            r = results[n]; s = series[n].values
            dc = ST.dsr(s, n_cum, var_sr); dref = ST.dsr(s, N_REF, var_sr); dset = ST.dsr(s, N_TRIALS_SET, var_sr)
            gt = {"G1_n>=100": _n(r) >= 100, "G2_t>3": _t(r) is not None and _t(r) > 3,
                  "G3_mean>0_pf_and_2x": _mean(r) is not None and _mean(r) > 0 and _mean2x(r) is not None and _mean2x(r) > 0,
                  f"G4_holm{M_HOLM}<0.05": adj[n] < 0.05,
                  "G5_controls<=0.05": len(r.get("ctrl_ps") or {}) > 0 and all(v is not None and v <= 0.05 for v in r["ctrl_ps"].values()),
                  f"G6_dsr{n_cum}>=0.95": dc.get("dsr") is not None and dc["dsr"] >= 0.95,
                  "G7_pbo<=0.5(group)": pbo.get("pbo") is not None and pbo["pbo"] <= 0.5}
            gt["passed"] = all(v for k, v in gt.items())
            notes = []
            if _n(r) < 100: notes.append(INSUFF)
            if n not in G.DCA_VARIANTS:
                pf = r["rows"]["pf"]
                if pf["mean"] is not None and pf["mean"] > 0 and not (r["rows"]["pf2x"]["mean"] is not None and r["rows"]["pf2x"]["mean"] > 0): notes.append("not robust to cost doubling")
                if not gt["passed"] and r["rows"]["maker"]["mean"] is not None and r["rows"]["maker"]["mean"] > 0 and (pf["mean"] is None or pf["mean"] <= 0): notes.append("positive only on the maker sensitivity row (status unchanged)")
            else: notes.append("paired g is cost-invariant: pass/fail, 2x, maker, gross and BUS rows give the same g")
            b = r.get("BTC_ETH_SOL", {})
            if gt["passed"] and (b.get("n", 0) < 30 or b.get("mean") is None or b["mean"] <= 0): notes.append("survivorship-suspect")
            out["per"][n] = dict(dsr_cum=dc, dsr_ref330=dref, dsr_set10=dset, holm_p=adj[n], gates=gt, notes=notes, label=LABEL[n])
    return out

def verdict(sA, sB, nA, nB, name):
    if sA is None or sB is None: return "not measured"
    if nA < 100 or nB < 100: return INSUFF
    if sA["gates"]["passed"] and sB["gates"]["passed"]: return "CANDIDATE (SCREEN), viewed window, forward confirmation required"
    return "FAIL"

def buy_hold(mkt, cost, t0, t1):
    out = {}; basket = []
    for coin in mkt.coins:
        a = mkt.a[coin]; i0 = int(np.searchsorted(a["ts"], t0)); i1 = int(np.searchsorted(a["ts"], t1)) - 1
        if i0 >= a["n"] or i1 <= i0: continue
        late = a["ts"][i0] - t0 > 24 * 3600; ret = a["c"][i1] / a["o"][i0] * (1 - cost.rt(coin, "pf")) - 1
        if not late: basket.append(ret)
        if coin in BES: out[coin] = dict(ret=float(ret), from_utc=str(pd.Timestamp(int(a["ts"][i0]), unit="s", tz="UTC")), late_start=bool(late))
    out["basket_eq_weight"] = dict(ret=float(np.mean(basket)) if basket else None, n_coins=len(basket)); return out

def per_coin(trades):
    if not len(trades): return {}
    d = trades[trades.scored]; out = {}
    for c, gg in d.groupby("coin"):
        x = gg.ret_on_eq.values
        out[c] = dict(n=int(len(x)), mean=float(x.mean()), win=float((gg.net > 0).mean()), lower_bound_cost=c in LB8,
                      trade_t=float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if len(x) > 2 and x.std(ddof=1) > 0 else None)
    return out

def folds(trades, block):
    if not len(trades): return {}
    d = trades[trades.scored]; out = {}
    for y, gg in d.groupby(pd.to_datetime(d.fill_t, unit="s", utc=True).dt.year.values):
        x = gg.ret_on_eq.values; t = float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if len(x) > 2 and x.std(ddof=1) > 0 else None
        out[f"{block}:{y}"] = dict(n=int(len(x)), mean=float(x.mean()), trade_t=t)
    return out
