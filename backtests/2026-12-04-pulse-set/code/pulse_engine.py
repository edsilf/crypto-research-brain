"""PULSE SET engine: features -> signal lists -> round-2 engine.run_book (imported unchanged) -> controls C1/C2/C3 -> statistics and gates G1-G7.
PREREG: ../PREREG.md. Real-data use only through run_pulse.py (guarded). Synthetic self-test: selftest.py.
Import order matters: round2_v4 (Amendment 4 window/split constants) is imported first."""
import os, sys, math
from pathlib import Path
HERE = Path(__file__).resolve().parent; BASE = HERE.parent
R2 = BASE.parent / "round2-2026-12" / "code"
for p in (str(HERE), str(R2)):
    if p not in sys.path: sys.path.insert(0, p)
import round2_v4  # noqa: F401  (must be first: window 2017-01-01 07:00 UTC, SPLIT 2024-01-01 17:00 UTC, END_EXCL 2026-12-04 07:00 UTC)
import numpy as np, pandas as pd
import common_v2 as C, engine as E, stats as ST, pipeline as PL
import pulse_signals as PS

class PulseCost(E.CostModel):
    """Adds Binance.US sensitivity rows (Amendment 2). Does not change pf / pf2x / maker / ref rows. Round-2 engine is not edited."""
    def rt(self, coin, row):
        m = self.meas.get(coin, 0.0)
        if row == "bus_tt":
            return 0.0004 + m
        if row == "bus_tt_2x":
            return 2.0 * (0.0004 + m)
        return super().rt(coin, row)

PULSE_ROWS = E.ROWS + ("bus_tt", "bus_tt_2x")

VARS = ["VS-4h", "VS-1d", "QL-4h", "QL-1d", "DV-4h", "DV-1d", "TK-4h", "TK-1d"]; M_HOLM = 8
N_TRIALS = (8, 219); TK_COINS = ("BTC", "ETH", "SOL"); BES = ("BTC", "ETH", "SOL")
LB8 = ("APT", "ATOM", "ETC", "FIL", "HBAR", "NEAR", "POL", "SHIB")
BLOCK_DAYS = {"4h": 7, "1d": 14}; SEED0 = 20261205
SURV = "SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results)"
BLOCKA_NOTE = "Block A mixed: 2022-23 seen, pre-2022 not verified"
LABEL = {"train": "SCREEN (best possible: candidate, viewed window, forward confirmation required)", "holdout": "INFORMATION-ONLY / SCREEN (Block B fully seen)"}
TK_LABEL = "TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close (real taker side, sampled, not full-bar); BTC/ETH/SOL only"
DV_LABEL = "DV sell volume = total candle volume of the new-low bar (LABELLED CANDLE PROXY)"
S2022 = 1641020400; S2026 = 1767250800   # 2022-01-01 00:00 MST, 2026-01-01 00:00 MST

def rng_for(block_i, var_i, ctrl_i): return np.random.default_rng(SEED0 + 100000 * block_i + 1000 * var_i + ctrl_i)

# ---------------- taker alignment ----------------
def tks_aligned(mkt, coin, tf, df):
    """TKS per native bar (NaN = not valid / not fetched). mkt.taker[coin] = DataFrame(B, taker_buy_base, taker_sell_base, tks, valid)."""
    tk = getattr(mkt, "taker", {}).get(coin)
    if tk is None or not len(tk): return np.full(len(df), np.nan)
    if tf == "4h":
        s = pd.Series(np.where(tk.valid.values, tk.tks.values, np.nan), index=tk.B.values.astype(np.int64))
        return s.reindex(df.index.values + 14400).values.astype(float)
    return PS.tks_1d_from_samples(tk.B.values, tk.taker_buy_base.values, tk.taker_sell_base.values, tk.valid.values, df.index.values)

# ---------------- features ----------------
def features(mkt, name):
    """per coin: (df, elig, atr, signal positions (declustered), computable mask). Cached on the market object."""
    cache = mkt.__dict__.setdefault("_pcache", {})
    if name in cache: return cache[name]
    kind, tf = name.split("-"); d = {}
    coins = [c for c in mkt.coins if (kind != "TK" or (c in TK_COINS and c in getattr(mkt, "taker", {})))]
    for coin in coins:
        df = mkt.native(coin, tf)
        if df.c.notna().sum() == 0: continue
        o, h, l, c, v = (df[k].values.astype(float) for k in "ohlcv")
        atr = C.atr_wilder(h, l, c, 14); elig = C.eligible_from(df, PS.WARM[kind][tf], tf)
        if kind == "VS": f, comp = PS.volspike(o, h, l, c, v, atr, tf)
        elif kind == "QL": f, comp = PS.quietloud(o, h, l, c, v, tf)
        elif kind == "DV": f, comp = PS.diverge(o, h, l, c, v, tf)
        else: f, comp, _ = PS.taker(tks_aligned(mkt, coin, tf, df), c, tf)
        pos = PS.decluster(np.flatnonzero(f), PS.GAP[tf])          # decluster first, then eligibility (round-2 P convention)
        pos = pos[(pos >= elig) & ~np.isnan(atr[pos])] if len(pos) else pos
        d[coin] = (df, elig, atr, pos, comp)
    cache[name] = d; return d

def _mk(coin, tf, df, atr, p, tag):
    return E.Sig(coin, 1, int(df.index[p] + C.BAR[tf]), "market", atr=float(atr[p]), hold_s=C.MAXHOLD[tf] * C.BAR[tf], cooldown_s=C.COOLDOWN[tf] * C.BAR[tf], tag=tag)

def signals(mkt, name, coins=None):
    tf = name.split("-")[1]; out = []
    for coin, (df, elig, atr, pos, comp) in features(mkt, name).items():
        if coins is not None and coin not in coins: continue
        out += [_mk(coin, tf, df, atr, p, name) for p in pos]
    return out

def raw_counts(mkt, name, block, t_end=None):
    t0, t1 = E.block_bounds(block, C.END_EXCL if t_end is None else t_end); d = {}
    for s in signals(mkt, name):
        if t0 <= s.t_sig < t1: d[s.coin] = d.get(s.coin, 0) + 1
    return d

# ---------------- controls (signal construction only) ----------------
def eligible_bars(mkt, name, coin, block):
    df, elig, atr, pos, comp = features(mkt, name)[coin]
    b = C.block_slice(df, elig, block); b = b[~np.isnan(atr[b]) & comp[b]]
    return df, atr, b

def ctrl_vol_matched(mkt, name, block, sigs, rng):
    """C1: each raw signal -> random eligible bar of the same coin and block in the same ATR14/close decile (cuts within coin, within block)."""
    tf = name.split("-")[1]; out = []; by = {}
    for s in sigs: by.setdefault(s.coin, []).append(s)
    for coin, ss in by.items():
        df, atr, pos = eligible_bars(mkt, name, coin, block)
        if len(pos) < 10: continue
        rel = atr[pos] / df.c.values[pos]; cuts = np.quantile(rel, np.linspace(0.1, 0.9, 9)); dec = np.searchsorted(cuts, rel, side="right")
        relall = atr / df.c.values; due = {int(df.index[p] + C.BAR[tf]): p for p in pos}
        for s in ss:
            p0 = int((s.t_sig - C.BAR[tf] - df.index[0]) // C.BAR[tf])
            if not (0 <= p0 < len(df)) or np.isnan(relall[p0]): continue
            dk = int(np.searchsorted(cuts, relall[p0], side="right")); cand = np.flatnonzero(dec == dk)
            if len(cand) == 0: continue
            out.append(_mk(coin, tf, df, atr, pos[int(rng.choice(cand))], "C1"))
    return out

def ctrl_random(mkt, name, block, counts, rng):
    tf = name.split("-")[1]; out = []
    for coin, n in counts.items():
        df, atr, pos = eligible_bars(mkt, name, coin, block)
        if n == 0 or len(pos) == 0: continue
        for p in sorted(rng.choice(pos, size=min(n, len(pos)), replace=False)): out.append(_mk(coin, tf, df, atr, p, "C2"))
    return out

def ctrl_shift(mkt, name, block, sigs, rng):
    tf = name.split("-")[1]; out = []; by = {}
    for s in sigs: by.setdefault(s.coin, []).append(s)
    for coin, ss in by.items():
        df, atr, pos = eligible_bars(mkt, name, coin, block)
        if len(pos) == 0: continue
        idx = {int(df.index[p] + C.BAR[tf]): k for k, p in enumerate(pos)}; off = int(rng.integers(1, max(len(pos), 2)))
        for s in ss:
            k = idx.get(s.t_sig)
            if k is not None: out.append(_mk(coin, tf, df, atr, pos[(k + off) % len(pos)], "C3"))
    return out

# ---------------- book statistics ----------------
def book_stats(R, start_equity=E.BANK):
    d = R.scored(); eq = np.array([e for _, e in R.equity]) if R.equity else np.array([start_equity])
    peak = np.maximum.accumulate(np.r_[start_equity, eq]); dd = float(((np.r_[start_equity, eq] - peak) / peak).min() * 100)
    fe = float(getattr(R, "final_equity", eq[-1])); dr = R.daily_returns(start_equity)
    sh = float(dr.mean() / dr.std(ddof=1)) if len(dr) > 2 and dr.std(ddof=1) > 0 else None
    return dict(n=int(len(d)), win_rate=float((d.net > 0).mean()) if len(d) else None, net_usd=fe - start_equity, net_pct=(fe / start_equity - 1) * 100,
                max_drawdown_pct=dd, sharpe_daily=sh, sharpe_ann_sqrt365=(sh * math.sqrt(365) if sh is not None else None), open_at_end=len(R.open_at_end))

def score(R, Ld):
    return PL.score(R, Ld)

def mean_or0(R):
    d = R.scored(); return float(d.ret_on_eq.mean()) if len(d) else 0.0

def run_variant(mkt, name, block, cost, draws=1000, block_end=None, do_controls=True, rows=PULSE_ROWS):
    """One variant, one block: cost rows, secondaries, C1/C2/C3, bootstrap. Returns a dict (daily_returns and trades kept as objects)."""
    kind, tf = name.split("-"); block_end = C.END_EXCL if block_end is None else block_end
    t0, t1 = E.block_bounds(block, block_end); Ld = BLOCK_DAYS[tf]; bi = 0 if block == "train" else 1; vi = VARS.index(name)
    feats = features(mkt, name); sigs = signals(mkt, name)
    res = dict(variant=name, block=block, label=LABEL[block], tag=SURV, note=BLOCKA_NOTE, coins_in_universe=sorted(feats))
    if kind == "TK": res["taker_label"] = TK_LABEL
    if kind == "DV": res["proxy_label"] = DV_LABEL
    if kind == "TK" and not feats:
        res.update(status="NOT MEASURED (taker data absent)", rows={r: dict(n=0, mean=None, t=None) for r in rows}, ctrl_ps={"C1": 1.0, "C2": 1.0, "C3": 1.0}, p_primary=1.0)
        res["daily_returns"] = None; res["trades"] = pd.DataFrame(); return res
    runs = {r: E.run_book(mkt, sigs, t0, t1, r, cost) for r in rows}
    res["rows"] = {r: score(R, Ld) for r, R in runs.items()}
    Rpf = runs["pf"]; res["book_pf"] = book_stats(Rpf); res["book_2x"] = book_stats(runs["pf2x"]); res["skips"] = Rpf.skips
    res["raw_signals_in_block"] = int(sum(1 for s in sigs if t0 <= s.t_sig < t1))
    res["daily_returns"] = Rpf.daily_returns(); res["trades"] = Rpf.trades_df(); res["fills"] = pd.DataFrame(Rpf.fills)
    d = Rpf.scored()
    res["per_coin"] = {c: dict(n=int(len(g)), win=float((g.net > 0).mean()), net_usd=float(g.net.sum())) for c, g in d.groupby("coin")} if len(d) else {}
    for tagname, coins in (("BTC_ETH_SOL", [c for c in BES if c in feats]), ("ex_lowerbound8", [c for c in feats if c not in LB8])):
        res[tagname] = score(E.run_book(mkt, [s for s in sigs if s.coin in coins], t0, t1, "pf", cost), Ld)
    if not do_controls: return res
    mu = lambda sg: mean_or0(E.run_book(mkt, sg, t0, t1, "pf", cost))
    bsig = [s for s in sigs if t0 <= s.t_sig < t1]; cnt = raw_counts(mkt, name, block, block_end)
    g1, g2, g3 = rng_for(bi, vi, 1), rng_for(bi, vi, 2), rng_for(bi, vi, 3)
    ctrl = {"C1": [mu(ctrl_vol_matched(mkt, name, block, bsig, g1)) for _ in range(draws)],
            "C2": [mu(ctrl_random(mkt, name, block, cnt, g2)) for _ in range(draws)],
            "C3": [mu(ctrl_shift(mkt, name, block, bsig, g3)) for _ in range(draws)]}
    obs = res["rows"]["pf"]["mean"]
    res["ctrl_ps"] = {k: ST.perm_p(obs, v) for k, v in ctrl.items()}; res["p_primary"] = res["ctrl_ps"]["C1"]
    res["ctrl_mean_of_means"] = {k: float(np.mean(v)) for k, v in ctrl.items()}; res["draws"] = draws
    res["bootstrap"] = ST.block_bootstrap(d.ret_on_eq.values, d.fill_t.values, Ld, 10000, rng_for(bi, vi, 5)) if len(d) else None
    return res

# ---------------- family: Holm, DSR, PBO, gates ----------------
def family(results, block):
    """results: name -> run_variant dict for one block. Adds holm8, dsr8/dsr219, set PBO, gates G1-G7 and a verdict line per variant."""
    names = VARS; p = []
    for n in names:
        r = results.get(n)
        ok = r is not None and r.get("rows", {}).get("pf", {}).get("n", 0) > 0 and "ctrl_ps" in r
        p.append(r["p_primary"] if ok else 1.0)
    adj = ST.holm(p, M_HOLM)
    series = {n: results[n]["daily_returns"] for n in names if n in results and results[n].get("daily_returns") is not None}
    idx = sorted(set().union(*[set(s.index) for s in series.values()])) if series else []
    M = np.column_stack([series[n].reindex(idx).fillna(0.0).values if n in series else np.zeros(len(idx)) for n in names]) if idx else np.zeros((0, len(names)))
    srs = [float(M[:, i].mean() / M[:, i].std(ddof=1)) if len(M) > 2 and M[:, i].std(ddof=1) > 0 else 0.0 for i in range(M.shape[1])]
    vsr = float(np.var(srs, ddof=1)) if len(srs) > 1 else 0.0
    pbo = ST.pbo_cscv(M, 16) if len(M) >= 32 else dict(pbo=None, note="too few days")
    out = dict(block=block, holm_m=M_HOLM, var_sharpe_across_8=vsr, pbo=pbo, n_trials=N_TRIALS, not_measured_series=[n for n in names if n not in series])
    for i, n in enumerate(names):
        r = results.get(n, {}); r["holm8"] = adj[i]
        d8 = ST.dsr(M[:, i], N_TRIALS[0], vsr) if len(M) else dict(dsr=None); d219 = ST.dsr(M[:, i], N_TRIALS[1], vsr) if len(M) else dict(dsr=None)
        r["dsr8"] = d8.get("dsr"); r["dsr219"] = d219.get("dsr")
        rows = r.get("rows", {}); pf = rows.get("pf", {}); x2 = rows.get("pf2x", {})
        g = {"G1_n>=100": pf.get("n", 0) >= 100, "G2_cluster_t>3": pf.get("t") is not None and pf["t"] > 3,
             "G3_net>0_pf_and_2x": pf.get("mean") is not None and pf["mean"] > 0 and x2.get("mean") is not None and x2["mean"] > 0,
             "G4_holm8<0.05": adj[i] < 0.05,
             "G5_C1_C2_C3_all<=0.05": bool(r.get("ctrl_ps")) and all(v is not None and v <= 0.05 for v in r["ctrl_ps"].values()),
             "G6_dsr219>=0.95": r["dsr219"] is not None and r["dsr219"] >= 0.95,
             "G7_set_pbo<0.5": pbo.get("pbo") is not None and pbo["pbo"] < 0.5}
        g["passed"] = all(g.values()); r["gates"] = g
        r["verdict_line"] = verdict_line(n, r, block)
        results[n] = r
    return out

def verdict_line(n, r, block):
    pf = r.get("rows", {}).get("pf", {}); g = r.get("gates", {})
    if str(r.get("status", "")).startswith("NOT MEASURED"): st = "NOT MEASURED"
    else:
        fails = [k for k, v in g.items() if k != "passed" and not v]
        st = ("PASS (SCREEN: candidate, viewed window, forward confirmation required)" if g.get("passed") else "FAIL: " + ", ".join(fails))
        if "G3_net>0_pf_and_2x" in fails: st += " (not robust to cost doubling)" if (pf.get("mean") or 0) > 0 else " (net <= 0 at pass/fail cost; not robust to cost doubling)"
    bes = r.get("BTC_ETH_SOL", {})
    return (f"{n} [{r.get('label', LABEL[block])}] {st}. n {pf.get('n')}, mean net/trade {pf.get('mean')}, cluster t {pf.get('t')} ({pf.get('n_clusters')} clusters), "
            f"Holm8 {r.get('holm8')}, DSR219 {r.get('dsr219')}; BTC/ETH/SOL: n {bes.get('n')}, mean {bes.get('mean')}, t {bes.get('t')} ({bes.get('n_clusters')} clusters); {SURV}; {BLOCKA_NOTE}"
            + (f"; {TK_LABEL}" if n.startswith("TK") else "") + (f"; {DV_LABEL}" if n.startswith("DV") else ""))

# ---------------- descriptive slices and baselines (run after the holdout) ----------------
def slices(mkt, cost, end_excl=None):
    end_excl = C.END_EXCL if end_excl is None else end_excl; out = {}
    for n in VARS:
        if not features(mkt, n): out[n] = "NOT MEASURED"; continue
        sg = signals(mkt, n); out[n] = {}
        for sl, lo in (("full_ten_years", C.WINDOW_START), ("2022_2027", S2022), ("2026_only", S2026)):
            out[n][sl] = book_stats(E.run_book(mkt, sg, lo, end_excl, "pf", cost))
    out["baselines"] = baselines(mkt, cost, end_excl); return out

def baselines(mkt, cost, end_excl):
    """lump-sum buy-and-hold: BTC, ETH, SOL, and an equal-weight basket of coins with a bar at the slice start (point-in-time); one PASS/FAIL round trip charged."""
    out = {}
    for sl, lo in (("full_ten_years", C.WINDOW_START), ("2022_2027", S2022), ("2026_only", S2026)):
        rr = {}
        for coin in mkt.coins:
            a = mkt.a[coin]; i0 = np.searchsorted(a["ts"], lo); i1 = np.searchsorted(a["ts"], end_excl) - 1
            if i0 >= a["n"] or a["ts"][i0] != lo or i1 <= i0: continue
            rr[coin] = (a["c"][i1] / a["o"][i0]) * (1 - cost.rt(coin, "pf")) - 1
        out[sl] = {c: rr.get(c) for c in BES}; out[sl]["basket_eq_weight"] = float(np.mean(list(rr.values()))) if rr else None; out[sl]["basket_coins"] = sorted(rr)
    return out
