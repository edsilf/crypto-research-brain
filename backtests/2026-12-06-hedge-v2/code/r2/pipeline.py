"""Round 2 pipeline: scoring one variant/block end to end (signals -> engine -> controls -> statistics). Used by run_round2.py (guarded for real data)
and by self_test.py (synthetic data). Spec: PREREG sections 7-8, Amendments 1-2."""
import numpy as np, pandas as pd
import common_v2 as C, engine as E, controls as K, stats as ST, variants as V

VARS = ["W-4h", "W-1d", "W-1w", "F-4h", "F-1d", "F-1w", "P-4h", "P-1d", "P-veto"]
BLOCK_DAYS = {"4h": 7, "1d": 14, "1w": 28}
BES = ("BTC", "ETH", "SOL"); LB8 = ("APT", "ATOM", "ETC", "FIL", "HBAR", "NEAR", "POL", "SHIB")
SURV = "SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not"

def signals_for(mkt, name, coins=None):
    kind, tf = name.split("-")
    if kind == "W": return V.w_signals(mkt, tf, coins=coins)
    if kind == "F": return V.f_signals(mkt, tf, coins=coins)
    if kind == "P": return V.p_signals(mkt, tf, coins=coins)
    raise ValueError(name)

def score(R, L_days):
    d = R.scored()
    if len(d) == 0: return dict(n=0, mean=None, t=None, n_clusters=0, trade_t=None)
    ct = ST.cluster_t(d.ret_on_eq.values, d.fill_t.values, L_days)
    tt = float(d.ret_on_eq.mean() / (d.ret_on_eq.std(ddof=1) / np.sqrt(len(d)))) if len(d) > 2 and d.ret_on_eq.std(ddof=1) > 0 else None
    return dict(n=int(len(d)), mean=ct["mean"], t=ct["t"], n_clusters=ct["n_clusters"], trade_t=tt, win=float((d.net > 0).mean()))

def mean_or0(R):
    d = R.scored(); return float(d.ret_on_eq.mean()) if len(d) else 0.0

def run_variant(mkt, name, block, cost, draws=1000, block_end=C.END_EXCL, bank_rows=("gross", "pf", "pf2x", "maker", "ref070", "ref140"), do_controls=True):
    kind, tf = name.split("-"); t0, t1 = E.block_bounds(block, block_end); Ld = BLOCK_DAYS[tf]
    bi = 0 if block == "train" else 1; vi = VARS.index(name)
    sigs = signals_for(mkt, name)
    res = dict(variant=name, block=block, tag=SURV)
    runs = {row: E.run_book(mkt, sigs, t0, t1, row, cost) for row in bank_rows}
    res["rows"] = {row: score(R, Ld) for row, R in runs.items()}
    Rpf = runs["pf"]; res["skips"] = Rpf.skips; res["open_at_end"] = len(Rpf.open_at_end)
    res["daily_returns"] = Rpf.daily_returns()
    res["trades"] = Rpf.trades_df()
    # secondaries: BTC/ETH/SOL only, excluding the eight lower-bound-cost coins
    for tagname, coins in (("BTC_ETH_SOL", [c for c in BES if c in mkt.coins]), ("ex_lowerbound8", [c for c in mkt.coins if c not in LB8])):
        s2 = [s for s in sigs if s.coin in coins]; res[tagname] = score(E.run_book(mkt, s2, t0, t1, "pf", cost), Ld)
    if not do_controls: return res
    ctrl = {}; rng = lambda c: K.rng_for(bi, vi, c)
    mu = lambda sg: mean_or0(E.run_book(mkt, sg, t0, t1, "pf", cost))
    cnt = K.raw_counts(sigs, (t0, t1))
    # F: random entry / shuffle use the Fib trades' own stop/target fractions
    tr = Rpf.trades_df()
    if kind == "F" and len(tr):
        fr = {}; frs = {}
        pseudo = []
        for r_ in tr.itertuples():
            f = ((r_.entry - r_.stop) / r_.entry, (r_.target - r_.entry) / r_.entry, int(r_.hold_s))
            fr.setdefault(r_.coin, []).append(f)
            bar = C.BAR[tf]; s = E.Sig(r_.coin, 1, int(r_.fill_t // bar * bar), "market"); pseudo.append(s); frs[id(s)] = f
        cnt_f = {c: len(v) for c, v in fr.items()}
    # primary placebo
    prim = []
    if kind == "W":
        g = rng(1)
        for _ in range(draws): prim.append(mu(V.w_signals(mkt, tf, rho=K.phi_placebo_rho(g))))
    elif kind == "F":
        g = rng(1)
        for _ in range(draws): prim.append(mu(V.f_signals(mkt, tf, r_fn=K.fib_level_placebo_fn(g))))
    elif kind == "P":
        g = rng(1)
        for _ in range(draws): prim.append(mu(K.vol_matched_entry(mkt, tf, block, sigs, g)))
    ctrl["primary"] = prim
    # matched random entry + shuffled timing
    g = rng(2); ctrl["random_entry"] = [mu(K.matched_random_entry(mkt, tf, kind if kind != "F" else "F", block, cnt if kind != "F" else (cnt_f if len(tr) else {}), g,
                                                                  frac_by_coin=(fr if kind == "F" and len(tr) else None))) for _ in range(draws)]
    g = rng(3)
    if kind == "F": ctrl["shuffle"] = [mu(K.circular_shift(mkt, tf, "F", block, pseudo, g, frac_by_sig=frs)) if len(tr) else 0.0 for _ in range(draws)]
    else: ctrl["shuffle"] = [mu(K.circular_shift(mkt, tf, kind, block, sigs, g)) for _ in range(draws)]
    if kind == "P":
        g = rng(4); ctrl["time_shift"] = [mu(K.time_shifted_pulse(mkt, tf, block, sigs, g)) for _ in range(draws)]
    obs = res["rows"]["pf"]["mean"]
    res["p_primary"] = ST.perm_p(obs, ctrl["primary"])
    res["ctrl_ps"] = {"primary_placebo": res["p_primary"], "random_entry": ST.perm_p(obs, ctrl["random_entry"]), "shuffle": ST.perm_p(obs, ctrl["shuffle"])}
    if kind == "P": res["ctrl_ps"]["time_shift"] = ST.perm_p(obs, ctrl["time_shift"])
    res["ctrl_means"] = ctrl
    d = Rpf.scored()
    res["bootstrap"] = ST.block_bootstrap(d.ret_on_eq.values, d.fill_t.values, Ld, 10000, rng(5)) if len(d) else None
    return res

# ---------------- P-veto ----------------
def veto_label(mkt, trades, shift=None):
    out = []
    for r_ in trades.itertuples():
        sb = 0 if shift is None else shift.get(r_.coin, 0)
        out.append(V.vetoed(mkt, r_.coin, int(r_.fill_t), sb))
    return np.array(out, bool)

def veto_D(x, v):
    if v.sum() == 0 or (~v).sum() == 0: return None
    return float(x[v].mean() - x[~v].mean())

def _boot_D(x, v, fill_t, g, B=10000, L_days=7):
    """block bootstrap of D = mean(vetoed) - mean(kept) over L_days clusters of entry time; returns (se, n_valid)."""
    cid = fill_t // (L_days * 86400); u, inv = np.unique(cid, return_inverse=True); G = len(u)
    sv = np.bincount(inv, weights=x * v, minlength=G); nv = np.bincount(inv, weights=v.astype(float), minlength=G)
    sk = np.bincount(inv, weights=x * (~v), minlength=G); nk = np.bincount(inv, weights=(~v).astype(float), minlength=G)
    idx = g.integers(0, G, size=(B, G)); NV = nv[idx].sum(1); NK = nk[idx].sum(1); ok = (NV > 0) & (NK > 0)
    D = sv[idx].sum(1)[ok] / NV[ok] - sk[idx].sum(1)[ok] / NK[ok]
    return (float(D.std(ddof=1)) if len(D) > 2 else None), int(ok.sum())

def _veto_eval(mkt, d, bi, vi, draws, perm, boot=10000):
    """d = ungated trade table (ret_on_eq, fill_t, coin). Returns D, permutation p, bootstrap t, shifted-veto control p."""
    v = veto_label(mkt, d) if len(d) else np.array([], bool); x = d.ret_on_eq.values if len(d) else np.array([])
    out = dict(n=int(len(d)), n_vetoed=int(v.sum()), D=veto_D(x, v) if len(d) else None)
    if out["D"] is None: out.update(p_perm=1.0, t_D=None, p_shift=None, n_clusters=0); return out
    g = K.rng_for(bi, vi, 6); perms = []
    for _ in range(perm):
        dd = veto_D(x, g.permutation(v))
        if dd is not None: perms.append(dd)
    out["p_perm"] = ST.perm_p_le(out["D"], perms)
    se, nb = _boot_D(x, v, d.fill_t.values, K.rng_for(bi, vi, 5), boot); out["t_D"] = (out["D"] / se) if se else None; out["boot_valid"] = nb
    out["n_clusters"] = int(len(np.unique(d.fill_t.values // (7 * 86400))))
    gs = K.rng_for(bi, vi, 4); cm = []; coins = sorted(set(d.coin))
    for _ in range(draws):
        sh = {c: int(gs.integers(1, 2000)) for c in coins}; dd = veto_D(x, veto_label(mkt, d, sh))
        if dd is not None: cm.append(dd)
    out["p_shift"] = ST.perm_p_le(out["D"], cm) if cm else None
    return out

def run_pveto_signal_level(mkt, block, cost, draws=1000, perm=10000, boot=10000, block_end=C.END_EXCL, elig_from=C.TRAIN_START):
    """Amendment 1 signal-level S1 series. Label: SIGNAL-LEVEL, NOT RISK-COMPLIANT, RESEARCH-ONLY (Amendment 2 D3)."""
    t0, t1 = E.block_bounds(block, block_end); bi = 0 if block == "train" else 1; vi = VARS.index("P-veto")
    sigs = V.s1_signals(mkt, elig_from=elig_from)
    res = dict(variant="P-veto", level="SIGNAL-LEVEL, NOT RISK-COMPLIANT, RESEARCH-ONLY", block=block, tag=SURV)
    R = E.run_book(mkt, sigs, t0, t1, "pf", cost, mode="signal"); d = R.scored().reset_index(drop=True)
    res["pf"] = _veto_eval(mkt, d, bi, vi, draws, perm, boot)
    R2 = E.run_book(mkt, sigs, t0, t1, "pf2x", cost, mode="signal"); d2 = R2.scored().reset_index(drop=True)
    v2 = veto_label(mkt, d2) if len(d2) else np.array([], bool); res["D_2x"] = veto_D(d2.ret_on_eq.values, v2) if len(d2) else None
    # gated series (ungated list minus vetoed; no re-simulation) for daily returns / PBO / STRATEGY-PASS
    v = veto_label(mkt, d) if len(d) else np.array([], bool); res["gated_trades"] = d[~v] if len(d) else d
    return res

def run_pveto_rc(mkt, cost, draws=1000, perm=10000, boot=10000, block_end=C.END_EXCL, years=tuple(range(2017, 2027))):
    """Amendment 2 D3 risk-compliant re-run: fresh $1,000 book per calendar year (UTC years), full risk block; gated = executed ungated list minus vetoed, re-sized on the gated path only."""
    import datetime as dt
    ungated = []; gated = []; sig_all = V.s1_signals(mkt, elig_from=C.TRAIN_START)
    for y in years:
        y0 = int(dt.datetime(y, 1, 1, tzinfo=dt.timezone.utc).timestamp()); y1 = min(int(dt.datetime(y + 1, 1, 1, tzinfo=dt.timezone.utc).timestamp()), block_end)
        if y0 >= block_end: continue
        Ru = E.run_book(mkt, sig_all, y0, y1, "pf", cost, mode="book"); du = Ru.trades_df()
        if len(du): du = du.assign(year=y)
        ungated.append(du)
        ex = {(r.coin, r.fill_t) for r in Ru.trades_df().itertuples()} | {(o["coin"], o["fill_t"]) for o in Ru.open_at_end}
        gs = [s for s in sig_all if (s.coin, s.t_sig) in ex and not V.vetoed(mkt, s.coin, s.t_sig)]
        Rg = E.run_book(mkt, gs, y0, y1, "pf", cost, mode="book"); dg = Rg.trades_df()
        if len(dg): dg = dg.assign(year=y)
        gated.append(dg)
    U = pd.concat([u for u in ungated if len(u)], ignore_index=True) if any(len(u) for u in ungated) else pd.DataFrame()
    G = pd.concat([g for g in gated if len(g)], ignore_index=True) if any(len(g) for g in gated) else pd.DataFrame()
    out = dict(variant="P-veto", level="RISK-COMPLIANT RE-RUN (per-year fresh $1,000 books)", tag=SURV)
    for block in ("train", "holdout"):
        bi = 0 if block == "train" else 1; vi = VARS.index("P-veto")
        if not len(U): out[block] = dict(n=0); continue
        if block == "train": sel = U[(U.fill_t < C.TRAIN_END_EXCL) & (U.exit_t <= C.TRAIN_END_EXCL) & U.scored]
        else: sel = U[(U.fill_t >= C.TRAIN_END_EXCL) & U.scored]
        out[block] = _veto_eval(mkt, sel.reset_index(drop=True), bi, vi, draws, perm, boot)
        if len(G):
            selg = G[(G.fill_t < C.TRAIN_END_EXCL) & (G.exit_t <= C.TRAIN_END_EXCL) & G.scored] if block == "train" else G[(G.fill_t >= C.TRAIN_END_EXCL) & G.scored]
            out[block]["gated_n"] = int(len(selg)); out[block]["gated_mean"] = float(selg.ret_on_eq.mean()) if len(selg) else None
            out[block]["gated_added_trades_check"] = int(len(set(zip(selg.coin, selg.fill_t)) - set(zip(sel.coin, sel.fill_t))))
    return out

def slices(trades, end_excl=C.END_EXCL):
    """Descriptive reporting slices (Amendment 3 sec 4): full window, 2022-01-01..END, 2026-01-01..END, by entry fill time, on the pass/fail row. Cluster t uses the variant's L_days; no p-values."""
    out = {}
    s2022 = 1640995200; s2026 = 1767225600
    for name, lo in (("full", C.WINDOW_START), ("2022_onward", s2022), ("2026_only", s2026)):
        d = trades[(trades.fill_t >= lo) & (trades.fill_t < end_excl) & trades.scored] if len(trades) else trades
        out[name] = dict(n=int(len(d)), mean=float(d.ret_on_eq.mean()) if len(d) else None)
    return out
