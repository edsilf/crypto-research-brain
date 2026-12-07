"""PHI-DESIGNS pipeline: one variant x one block end to end (signals -> locked round-2 engine -> controls -> statistics), plus set-level Holm / DSR / PBO,
gates, descriptive windows, buy-and-hold baselines and fixed-parameter walk-forward folds. Spec: PREREG.md sections 8-12.
Used by run_phi.py (guarded, real data) and self_test_phi.py (synthetic data). The engine, cost model, cluster t, bootstrap, DSR, PBO, Holm and gate
functions are the LOCKED round-2 ones (engine.py, stats.py); nothing here re-implements them."""
import phi_common as P
import numpy as np, pandas as pd
import phi_signals as X
C, E, ST, R4 = P.C, P.E, P.ST, P.R4
PL = R4.PL                                   # locked round-2 pipeline (score, mean_or0 only)
ROWS = ("gross", "pf", "pf2x", "maker", "ref070", "ref140")
BLOCK_DAYS = {"4h": 7, "1d": 14, "1w": 28}
BES = ("BTC", "ETH", "SOL"); LB8 = ("APT", "ATOM", "ETC", "FIL", "HBAR", "NEAR", "POL", "SHIB")
SURV = "SURVIVORSHIP: universe = 2026 coin list, eligibility point-in-time, membership not"
MIXED_A = ("BLOCK A IS MIXED: 2022-01-01..2024-01-01 17:00 UTC was viewed by earlier studies (five-year lookback, Fib round 1 for BTC/ETH/SOL, round 2); "
           "2017-2021 is not known to be viewed, not verified")
SPLIT_NOTE = "The 70/30 split (2024-01-01 17:00 UTC) was moved to that instant at 14:16 MST on 2026-12-04, after ten-year lookback outcomes existed (round-2 Amendment 4); this set inherits it."
LABEL = {"PHI-TIME-4h": "SCREEN", "PHI-TIME-1d": "SCREEN", "PHI-SWING-4h-ST": "SCREEN", "PHI-SWING-4h-S": "INFORMATION-ONLY", "PHI-SWING-4h-T": "SCREEN",
         "PHI-CONF-4h": "INFORMATION-ONLY", "PHI-NEST-4h": "SCREEN"}
M_HOLM = 7; N_TRIALS_SET = 7; N_TRIALS_CUM = 209
S2022 = 1641020400; S2026 = 1767250800

# ---------------- Binance.US COST row (sensitivity only; the Owner, decisions.md 2026-12-04 22:26; no Binance price data) ----------------
import re, hashlib
from pathlib import Path
BUS_FILE_CANDIDATES = (Path("<brain-root>/lookback-2026/terms/BINANCEUS-FEES.md"), Path("<brain-root>/backtests/lookback-2026/terms/BINANCEUS-FEES.md"),
                       Path("<brain-root>/backtests/_shared/fees/BINANCEUS-FEES.md"))
def bus_fee_file():
    hits = [p for p in BUS_FILE_CANDIDATES if p.exists()]
    if not hits: return None
    return hits[0] if len({hashlib.sha256(p.read_bytes()).hexdigest() for p in hits}) == 1 else "AMBIGUOUS"     # copies allowed only if byte-identical
def parse_bus_taker(text):
    """base taker fee per side, as a FRACTION, read from BINANCEUS-FEES.md text. Rules, in order (the first rule that matches decides; never a default):
    (1) machine line 'BUS_BASE_TAKER_PER_SIDE_PCT: <x>' (percent); (2) the BUS_TT fee-leg line '2 x <f> = <rt> round-trip fee' (fractions, 2f must equal rt);
    (3) every '<x>%' on lines naming both 'base' and 'taker'. Any disagreement inside the deciding rule -> None."""
    m = re.findall(r"BUS_BASE_TAKER_PER_SIDE_PCT\s*[:=]\s*([0-9]*\.?[0-9]+)", text)
    if m:
        vals = {float(x) / 100.0 for x in m}; return vals.pop() if len(vals) == 1 else None
    m = re.findall(r"2\s*[×xX\*]\s*([0-9]*\.[0-9]+)\s*=\s*\**\s*([0-9]*\.[0-9]+)\s*\**\s*round-trip fee", text)
    if m:
        vals = {float(f) for f, rt in m if abs(2 * float(f) - float(rt)) < 1e-12}
        return vals.pop() if len(vals) == 1 and len(vals) == len({float(f) for f, _ in m}) else None
    vals = {float(x) / 100.0 for ln in text.splitlines() if re.search(r"base", ln, re.I) and re.search(r"taker", ln, re.I) for x in re.findall(r"([0-9]*\.?[0-9]+)\s*%", ln)}
    return vals.pop() if len(vals) == 1 else None

class CostPhi(E.CostModel):
    """locked round-2 CostModel plus two SENSITIVITY rows: bus = 2 x Binance.US base taker + the coin's Kraken measured spread proxy; bus2x = 2 x bus. Never pass/fail."""
    bus_taker = None
    def rt(self, coin, row):
        if row in ("bus", "bus2x"):
            base = 2 * self.bus_taker + self.meas.get(coin, 0.0); return base * (2 if row == "bus2x" else 1)
        return super().rt(coin, row)
def load_cost(spread_csv, bus_text=None):
    c = CostPhi(E.CostModel.from_csv(spread_csv).meas)
    if bus_text is not None: c.bus_taker = parse_bus_taker(bus_text)
    return c
def rows_for(cost): return ROWS + (("bus", "bus2x") if getattr(cost, "bus_taker", None) is not None else ())

def score(R, Ld): return PL.score(R, Ld)
def mean_or0(R): return PL.mean_or0(R)

# ---------------- controls (signal construction only; outcomes from the same locked engine) ----------------
def raw_counts(sigs, t0, t1):
    d = {}
    for s in sigs:
        if t0 <= s.t_sig < t1: d[s.coin] = d.get(s.coin, 0) + 1
    return d

def matched_random(mkt, name, block, counts, rng, tag="rand"):
    d, tf, _ = X.parse(name); out = []
    for coin in sorted(counts):
        n = counts[coin]; df, atr, pos = X.eligible_positions(mkt, coin, name, block)
        if n == 0 or len(pos) == 0: continue
        for p in sorted(rng.choice(pos, size=min(n, len(pos)), replace=False)): out.append(X._sig(coin, tf, df, atr, int(p), tag))
    return out

def circular_shift(mkt, name, block, sigs, t0, t1, rng, tag="shift"):
    d, tf, _ = X.parse(name); out = []; by = {}
    for s in sigs:
        if t0 <= s.t_sig < t1: by.setdefault(s.coin, []).append(s)
    for coin in sorted(by):
        df, atr, pos = X.eligible_positions(mkt, coin, name, block)
        if len(pos) == 0: continue
        idx = {int(df.index[p] + C.BAR[tf]): k for k, p in enumerate(pos)}
        off = int(rng.integers(1, max(len(pos), 2)))
        for s in by[coin]:
            k = idx.get(s.t_sig)
            if k is None: continue
            out.append(X._sig(coin, tf, df, atr, int(pos[(k + off) % len(pos)]), tag))
    return out

def placebo_signals(mkt, name, rng, which="joint"):
    """primary placebo draw: non-phi ratio base q (all designs); PHI-CONF also a non-Fib retracement r (joint). which='q' or 'r' = CONF component placebos (gating, PREREG sec 8)."""
    d = X.parse(name)[0]
    if d == "CONF":
        q = P.placebo_q(rng) if which in ("joint", "q") else P.PHI
        r = float(rng.choice(P.FIB_GRID)) if which in ("joint", "r") else 0.618
        return X.signals_for(mkt, name, q=q, r=r), dict(q=q, r=r)
    q = P.placebo_q(rng); return X.signals_for(mkt, name, q=q), dict(q=q)

# ---------------- one variant, one block ----------------
def run_variant(mkt, name, block, cost, draws=1000, comp_draws=None, do_controls=True, bootB=10000):
    d, tf, _ = X.parse(name); Ld = BLOCK_DAYS[tf]; t0, t1 = E.block_bounds(block); bi = 0 if block == "train" else 1; vi = X.VARIANTS.index(name)
    g = lambda c: P.rng_for(bi, vi, c)
    sigs = X.signals_for(mkt, name)
    res = dict(variant=name, block=block, t0=t0, t1=t1, label=LABEL[name], tags=[SURV, MIXED_A, SPLIT_NOTE])
    runs = {row: E.run_book(mkt, sigs, t0, t1, row, cost) for row in rows_for(cost)}
    res["rows"] = {row: score(R, Ld) for row, R in runs.items()}
    res["final_equity"] = {row: float(R.final_equity) for row, R in runs.items()}
    Rpf = runs["pf"]; res["skips"] = Rpf.skips; res["open_at_end"] = len(Rpf.open_at_end)
    res["n_signals_in_block"] = int(sum(1 for s in sigs if t0 <= s.t_sig < t1))
    res["daily_returns"] = Rpf.daily_returns(); res["trades"] = Rpf.trades_df(); res["fills"] = pd.DataFrame(Rpf.fills)
    dr = res["daily_returns"]; sd = float(dr.std(ddof=1)) if len(dr) > 2 else 0.0
    res["book"] = {row: dict(total_return=float(R.final_equity / E.BANK - 1), net_usd=float(R.final_equity - E.BANK), max_dd=max_dd(R)) for row, R in runs.items()}
    res["sharpe_daily_pf"] = float(dr.mean() / sd) if sd > 0 else None
    res["sharpe_ann365_pf"] = float(dr.mean() / sd * np.sqrt(365)) if sd > 0 else None
    for tagname, coins in (("BTC_ETH_SOL", [c for c in BES if c in mkt.coins]), ("ex_lowerbound8", [c for c in mkt.coins if c not in LB8])):
        s2 = [s for s in sigs if s.coin in coins]; res[tagname] = score(E.run_book(mkt, s2, t0, t1, "pf", cost), Ld)
    res["signal_level_uncapped"] = score(E.run_book(mkt, sigs, t0, t1, "pf", cost, mode="signal"), Ld)
    if not do_controls: return res
    mu = lambda sg: mean_or0(E.run_book(mkt, sg, t0, t1, "pf", cost))
    ctrl = {}; rr = g(1); prim = []; pars = []
    for _ in range(draws):
        sg, pa = placebo_signals(mkt, name, rr); prim.append(mu(sg)); pars.append(pa)
    ctrl["primary_placebo"] = prim; res["placebo_params"] = pars
    cnt = raw_counts(sigs, t0, t1); rr = g(2); ctrl["random_entry"] = [mu(matched_random(mkt, name, block, cnt, rr)) for _ in range(draws)]
    rr = g(3); ctrl["shuffle"] = [mu(circular_shift(mkt, name, block, sigs, t0, t1, rr)) for _ in range(draws)]
    if d == "CONF":                                            # PREREG sec 8 (gating): each phi component must matter on its own
        for c_i, which in ((7, "q"), (8, "r")):
            rr = g(c_i); ctrl[f"placebo_{which}_only"] = [mu(placebo_signals(mkt, name, rr, which)[0]) for _ in range(comp_draws or draws)]
    obs = res["rows"]["pf"]["mean"]
    res["ctrl_ps"] = {k: ST.perm_p(obs, v) for k, v in ctrl.items()}
    res["ctrl_means"] = ctrl
    dd = Rpf.scored()
    res["bootstrap"] = ST.block_bootstrap(dd.ret_on_eq.values, dd.fill_t.values, Ld, bootB, g(5)) if len(dd) else None
    return res

# ---------------- set level ----------------
def set_stats(results):
    """results: name -> run_variant output (one block). Adds Holm m=7, DSR (set and cumulative), PBO, gates G1..G7 and the verdict line."""
    names = [n for n in X.VARIANTS if n in results]
    pv = [results[n]["ctrl_ps"]["primary_placebo"] if results[n]["rows"]["pf"]["n"] > 0 else 1.0 for n in names]
    adj = ST.holm(pv, M_HOLM)
    series = pd.concat([results[n]["daily_returns"].rename(n) for n in names], axis=1).fillna(0.0)
    srs = [float(series[n].mean() / series[n].std(ddof=1)) if series[n].std(ddof=1) > 0 else 0.0 for n in names]
    var_sr = float(np.var(srs, ddof=1)) if len(srs) > 1 else 0.0
    pbo = ST.pbo_cscv(series.values, 16) if len(names) >= 2 and len(series) >= 32 else dict(pbo=None)
    out = dict(holm_m=M_HOLM, holm_adj=dict(zip(names, adj)), var_sr=var_sr, pbo=pbo, n_trials_set=N_TRIALS_SET, n_trials_cum=N_TRIALS_CUM, per={})
    for n, a in zip(names, adj):
        r = results[n]; pf = r["rows"]["pf"]
        ds7 = ST.dsr(series[n].values, N_TRIALS_SET, var_sr); dsc = ST.dsr(series[n].values, N_TRIALS_CUM, var_sr)
        gt = ST.gates(dict(n=pf["n"], t=pf["t"], mean_pf=pf["mean"], mean_2x=r["rows"]["pf2x"]["mean"], p_holm12=a, ctrl_ps=r.get("ctrl_ps"), dsr76=dsc["dsr"]))
        gt = {k.replace("holm12", f"holm{M_HOLM}").replace("dsr76", f"dsr{N_TRIALS_CUM}"): v for k, v in gt.items()}
        gt["G7_pbo<=0.5(set)"] = pbo.get("pbo") is not None and pbo["pbo"] <= 0.5
        gt["passed"] = all(v for k, v in gt.items() if k != "passed")
        notes = []
        if pf["n"] < 100: notes.append("insufficient sample (<100 scored trades)")
        if pf["mean"] is not None and pf["mean"] > 0 and not (r["rows"]["pf2x"]["mean"] is not None and r["rows"]["pf2x"]["mean"] > 0): notes.append("not robust to cost doubling")
        b = r.get("BTC_ETH_SOL", {})
        if gt["passed"] and (b.get("n", 0) < 30 or b.get("mean") is None or b["mean"] <= 0): notes.append("survivorship-suspect")
        if not gt["passed"] and r["rows"]["maker"]["mean"] is not None and r["rows"]["maker"]["mean"] > 0 and (pf["mean"] is None or pf["mean"] <= 0): notes.append("positive only on the maker sensitivity row (status unchanged)")
        out["per"][n] = dict(dsr_set=ds7, dsr_cum=dsc, gates=gt, notes=notes, label=LABEL[n])
    return out

def verdict(gA, gB, n):
    """overall status from the two blocks' gate dicts (PREREG sec 12). Never 'confirmed'."""
    if gA is None or gB is None: return "not measured"
    if gA["passed"] and gB["passed"]:
        return f"CANDIDATE ({LABEL[n]}), viewed window, forward confirmation required" if LABEL[n] == "SCREEN" else "information-only pass: no weight; forward or paper confirmation required (paper only with the Owner’s approval)"
    return "FAIL"

# ---------------- descriptive extras (no p-value, no gate) ----------------
def window_books(mkt, name, cost):
    """fresh $1,000 books over the full window, 2022-01-01 00:00 MST onward and 2026-01-01 00:00 MST onward; pf and 2x rows; net $ after fees."""
    sigs = X.signals_for(mkt, name); out = {}
    for w, lo in (("full_10y", C.WINDOW_START), ("2022_2027", S2022), ("2026_only", S2026)):
        o = {}
        for row in ("pf", "pf2x", "maker", "gross") + rows_for(cost)[len(ROWS):]:
            R = E.run_book(mkt, sigs, lo, C.END_EXCL, row, cost); d = R.scored()
            o[row] = dict(net_usd=float(R.final_equity - E.BANK), n=int(len(d)), win=float((d.net > 0).mean()) if len(d) else None,
                          max_dd=max_dd(R), open_at_end=len(R.open_at_end))
        out[w] = o
    return out

def max_dd(R):
    if not R.equity: return 0.0
    e = np.array([x[1] for x in R.equity], float); e = np.concatenate([[E.BANK], e]); pk = np.maximum.accumulate(e)
    return float(((e - pk) / pk).min())

def buy_hold(mkt, cost, t0, t1):
    """equal-weight basket of coins with a 1h bar at or before t0 (+24 h tolerance) and BTC/ETH/SOL separately; one pass/fail round trip; SOL from its first bar if later (labelled)."""
    out = {}; basket = []
    for coin in mkt.coins:
        a = mkt.a[coin]; i0 = int(np.searchsorted(a["ts"], t0)); i1 = int(np.searchsorted(a["ts"], t1)) - 1
        if i0 >= a["n"] or i1 <= i0: continue
        late = a["ts"][i0] - t0 > 24 * 3600
        ret = a["c"][i1] / a["o"][i0] * (1 - cost.rt(coin, "pf")) - 1
        if not late: basket.append(ret)
        if coin in BES: out[coin] = dict(ret=float(ret), from_utc=str(pd.Timestamp(int(a["ts"][i0]), unit="s", tz="UTC")), late_start=bool(late))
    out["basket_eq_weight"] = dict(ret=float(np.mean(basket)) if basket else None, n_coins=len(basket))
    return out

def folds(trades, block):
    """fixed-parameter walk-forward folds by entry fill time (calendar years in UTC, the split year cut at SPLIT): n, mean net, trade-level t."""
    if not len(trades): return {}
    d = trades[trades.scored]; out = {}
    yrs = pd.to_datetime(d.fill_t, unit="s", utc=True).dt.year
    for y, g in d.groupby(yrs.values):
        x = g.ret_on_eq.values; t = float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if len(x) > 2 and x.std(ddof=1) > 0 else None
        out[f"{block}:{y}"] = dict(n=int(len(x)), mean=float(x.mean()), trade_t=t)
    return out

def per_coin(trades):
    if not len(trades): return {}
    d = trades[trades.scored]; out = {}
    for c, g in d.groupby("coin"):
        x = g.ret_on_eq.values
        out[c] = dict(n=int(len(x)), mean=float(x.mean()), win=float((g.net > 0).mean()), lower_bound_cost=c in LB8,
                      trade_t=float(x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))) if len(x) > 2 and x.std(ddof=1) > 0 else None)
    return out
