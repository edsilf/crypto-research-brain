"""HEDGE v2 runner pieces (PREREG-HEDGE-V2-R1.md / R2). Import only after sf_env.init(). Family m = 8: hedge sets {NF, FF} x units {BTC, ETH, SOL, BASKET}.
Regime: locked four-mood fm_regime (BASE params) on Coinbase 1h. Spot: Coinbase. Short leg: OKX USDT swap bars; funding OKX rates, PRIMARY mode paid-only (HV1).
No data is read at import. Nothing here places an order."""
import json, re
from pathlib import Path
import numpy as np, pandas as pd
import sf_params as P, sf_carry as CY, sf_data as SD, sf_stats as SS
import hv2_engine as HE
import stats as ST
H, D = P.H, P.D
UNITS = {"BTC": ["BTC"], "ETH": ["ETH"], "SOL": ["SOL"], "BASKET": ["BTC", "ETH", "SOL"]}
FAMILY = [f"HV2-{s}|{u}" for s in ("NF", "FF") for u in UNITS]
assert len(FAMILY) == 8
HERE = Path(__file__).resolve().parent.parent
VENUES_FILE = HERE / "data-meta" / "venues.json"
# HV3 trailing windows (Denver-midnight starts), end = END_EXCL. start ts UTC.
WHATIF = [("1y", "2025-12-06", 1765004400), ("2.5y", "2024-06-06", 1717653600), ("5y", "2021-12-06", 1638774000), ("10y", "2016-12-06", 1481007600)]
DSR_FLOOR = 3474
_RX = [re.compile(r"(?:N_CUM|n_trials|DSR N)\s*=?\s*(\d{3,5})\b"), re.compile(r"own configs\s*=?\s*(\d{3,5})\b")]
def dsr_n(log_text, floor=DSR_FLOOR):
    """R1 sec 7.4: n_trials = max(3474, largest N figure on the log), raise-only; '>= n' requirements are not figures."""
    best, row = floor, None
    for line in log_text.splitlines():
        if not line.startswith("|"): continue
        for rx in _RX:
            for m in rx.finditer(line):
                v = int(m.group(1))
                if v > best: best, row = v, line[:160]
    return best, row

# ---------------- data ----------------
def atr_hourly(coin, G, snap=None):
    """Wilder ATR14 on Coinbase daily bars; value at hour g = ATR of the last COMPLETE UTC day before the signal (closed bars only). Also the 200d trend state."""
    d = pd.read_parquet(Path(snap or P.R2_SNAP) / "1d" / f"{coin}.parquet")
    if "placeholder" in d: d = d[~d.placeholder.astype(bool)]
    d = d.sort_values("ts").reset_index(drop=True); h, l, c = d.h.values.astype(float), d.l.values.astype(float), d.c.values.astype(float)
    pc = np.concatenate([[c[0]], c[:-1]]); tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc))); atr = np.full(len(d), np.nan)
    if len(d) >= 14:
        atr[13] = tr[:14].mean()
        for i in range(14, len(d)): atr[i] = (atr[i - 1] * 13 + tr[i]) / 14
    sma = pd.Series(c).rolling(200).mean().values
    trend = np.where(np.isnan(sma), 0, np.where(c > sma, 1, -1)).astype(np.int8)
    dts = d.ts.values.astype(np.int64); last = (G // D - 1) * D
    j = np.searchsorted(dts, last, side="right") - 1; ok = j >= 0; j = np.clip(j, 0, len(d) - 1)
    a = np.where(ok, atr[j], np.nan); tr_ = np.where(ok, trend[j], 0)
    return a, tr_

def load(cdir=None, spread=None, fund="okx", fm_coins=None, snap=None, funding_override=None):
    """-> ({coin: HCoin}, {coin: trend array}, meas RT dict) on the Coinbase grid of the four-mood coins."""
    import sa_pipeline as SP
    coins = fm_coins or SP.fm_coins(P.MAJORS, shorts=False)
    G = coins[0].G; out = {}; trend = {}
    F = None if funding_override else CY.Funding(fund, P.MAJORS)
    for c in coins:
        sw = SD.on_grid(SD.okx_1h(c.name, "SWAP", cdir), G); ok = ~np.isnan(sw["o"])
        a, tr_ = atr_hourly(c.name, G, snap); trend[c.name] = tr_
        T, r = funding_override[c.name] if funding_override else (F.T[c.name], F.r[c.name])
        out[c.name] = HE.HCoin(c.name, G, c.o, c.c, sw["o"], sw["h"], sw["l"], sw["c"], ok, a, c.conf, T, r)
    return out, trend, {c: SD.meas_rt(c, spread) for c in P.MAJORS}

def venues():
    return json.loads(VENUES_FILE.read_text())["venues"]

def idx(G, t): return int(max(0, min(len(G), (t - G[0]) // H)))
def daily(eq, G, ga):
    ts = G[ga:ga + len(eq)] + H; k = np.flatnonzero(ts % D == 0)
    return np.concatenate([[eq[0]], eq[k], [eq[-1]]]) if len(k) else eq[[0, -1]]
def daily_ts(G, ga, n):
    ts = G[ga:ga + n] + H; k = np.flatnonzero(ts % D == 0)
    return np.concatenate([[G[ga]], ts[k], [G[ga + n - 1] + H]])

# ---------------- runs ----------------
def parts(v):
    s, u = v[4:].split("|"); return s, UNITS[u]

def run_row(v, hc, meas, a, b, bus, row="PF", fund=HE.FUND_PAID_ONLY, order="A", masks=None, spot_taker=None, light=False, maxseg=4000):
    s, names = parts(v); G = hc[names[0]].G; ga, gb = idx(G, a), idx(G, b)
    m = masks or {n: HE.hedge_mask(hc[n], HE.SETS[s], ga, gb) for n in names}
    rs = {}; rp = {}
    for n in names:
        rs[n], rp[n] = HE.row_params(row, meas[n], bus, spot_fees=spot_taker)
    r = HE.run_unit([hc[n] for n in names], ga, gb, m, rs, rp, row=row if row in ("GROSS", "PF_ROLL_LO") else "PF", fund_mode=fund, order=order, light=light, maxseg=maxseg)
    r["masks"] = m; r["ga"], r["gb"] = ga, gb; r["rt_spot"] = rs; return r

def seg_stats(r, G, trend):
    sg = r["segments"]
    for s_ in sg:
        s_["year"] = int(pd.Timestamp(s_["entry_ts"], unit="s", tz="UTC").year)
        j = int(s_["entry_h"]); s_["trend"] = int(trend[s_["coin"]][r["ga"] + j]) if trend else 0
    return sg

def summ(r, G):
    sg = r["segments"]; x = [s_["ret"] for s_ in sg]; et = [s_["entry_ts"] for s_ in sg]
    eh = daily(r["eq_hedged"], G, r["ga"]); eu = daily(r["eq_unhedged"], G, r["ga"])
    s = SS.summary(x, et, eh); su = SS.summary([], [], eu)
    s.update(unhedged_total=su["total_return"], unhedged_mdd=su["max_dd"], unhedged_sharpe=su["sharpe_ann"],
             d_mdd=(s["max_dd"] - su["max_dd"]) if s["max_dd"] is not None else None,
             return_cost=(s["total_return"] - su["total_return"]) if s["total_return"] is not None else None,
             hedged_hours=int(sum(q["hours"] for q in sg)), max_adverse=(float(max(q["max_adverse"] for q in sg)) if sg else None),
             net_usd=float(sum(q["net"] for q in sg)), ctr=r["ctr"])
    s["loss_gt_0p5pct"] = int(sum(1 for q in sg if q["loss_frac_equity"] > 0.005))
    s["loss_gt_0p55pct"] = int(sum(1 for q in sg if q["loss_frac_equity"] > 0.0055))      # margin opening/rollover fees and funding are not in the 0.5% sizing, so most stops read just above 0.5%
    s["reasons"] = {k: int(sum(1 for q in sg if q["reason"] == k)) for k in HE.REASON.values()}
    s["loss_gt_0p5pct_reasons"] = {k: int(sum(1 for q in sg if q["loss_frac_equity"] > 0.005 and q["reason"] == k)) for k in HE.REASON.values()}
    s.pop("daily", None); return s

def controls(v, hc, meas, a, b, bus, base, B, seed):
    """B draws per kind (PRIMARY row, ORDER A, paid-only funding) -> {kind: dict(mean=..., dmdd=...)}"""
    out = {}; s, names = parts(v); G = hc[names[0]].G; ga, gb = base["ga"], base["gb"]
    mu_u = HE.mdd(daily(base["eq_unhedged"], G, ga))
    for j, kind in enumerate(("random", "shift")):
        rng = np.random.default_rng(seed + 7919 * j); mu = np.zeros(B); dm = np.zeros(B)
        for k in range(B):
            mm = HE.random_masks(base["masks"], ga, gb, rng, kind)
            r = run_row(v, hc, meas, a, b, bus, masks=mm, light=True)
            mu[k] = float(np.mean(r["rets"])) if r["n"] else 0.0
            dm[k] = HE.mdd(daily(r["eq_hedged"], G, ga)) - mu_u
        out[kind] = dict(mean=mu, dmdd=dm)
    return out

def venue_values(v, hc, meas, a, b, bus, base):
    """R1 7.3 / R2: repricing of the SAME segment log; only the spot fee changes. hedged_v = unhedged_v + sum(segment net) (valid if no conversion)."""
    s, names = parts(v); G = hc[names[0]].G; ga, gb = base["ga"], base["gb"]; cs = [hc[n] for n in names]
    conv = base["ctr"]["conv_events"] > 0; net = float(sum(q["net"] for q in base["segments"])); out = []
    for ven in venues():
        rs = {n: 2 * ven[1] + meas[n] for n in names}
        eu = HE.unhedged(cs, ga, gb, rs)[-1]; bh = HE.full_bh(cs, ga, gb, rs)[-1]
        out.append(dict(venue=ven[0], taker=ven[1], jurisdiction=ven[5], hedged=None if conv else float(eu + net), unhedged=float(eu), buy_hold=float(bh),
                        note=("not computed: conversion occurred" if conv else None)))
    return out

def evaluate_variant(v, hc, hc_hl, meas, a, b, bus, B, seed, trend=None, full=True):
    s, names = parts(v); G = hc[names[0]].G
    A_ = run_row(v, hc, meas, a, b, bus); B_ = run_row(v, hc, meas, a, b, bus, order="B")
    ev = summ(A_, G); evB = summ(B_, G)
    ev["d_mdd_A"] = ev["d_mdd"]; ev["d_mdd_B"] = evB["d_mdd"]
    ev["d_mdd_worse"] = min(x for x in (ev["d_mdd_A"], ev["d_mdd_B"]) if x is not None) if ev["d_mdd_A"] is not None else None
    ev["orders_identical"] = bool(np.array_equal(A_["eq_hedged"], B_["eq_hedged"]))
    ev["order_B"] = {k: evB[k] for k in ("n", "total_return", "max_dd", "d_mdd", "return_cost", "mean")}; ev["order_B"]["ctr"] = evB["ctr"]
    seg_stats(A_, G, trend); ev["trades"] = A_["segments"]
    ev["daily_eq"] = list(map(float, daily(A_["eq_hedged"], G, A_["ga"]))); ev["daily_eq_unhedged"] = list(map(float, daily(A_["eq_unhedged"], G, A_["ga"])))
    ev["daily_ts"] = list(map(int, daily_ts(G, A_["ga"], len(A_["eq_hedged"]))))
    r2 = run_row(v, hc, meas, a, b, bus, row="PF_2X"); ev["mean_2x"] = float(np.mean([q["ret"] for q in r2["segments"]])) if r2["segments"] else None
    rows = {}
    for name, kw in (("GROSS_before_fee", dict(row="GROSS")), ("FUND_two_way", dict(fund=HE.FUND_TWO_WAY)), ("FUND_none", dict(fund=HE.FUND_NONE)),
                     ("MARGIN_LO_support_rates", dict(row="PF_ROLL_LO")), ("BUS_spot_sleeve", dict(row="BUS"))):
        rr = run_row(v, hc, meas, a, b, bus, **kw); sm = summ(rr, G); rows[name] = {k: sm[k] for k in ("n", "mean", "total_return", "max_dd", "d_mdd", "unhedged_total", "net_usd", "win_rate", "t_cluster")}
        rows[name]["final_hedged"] = float(rr["eq_hedged"][-1]); rows[name]["final_unhedged"] = float(rr["eq_unhedged"][-1])
    rh = run_row(v, hc_hl, meas, a, b, bus, fund=HE.FUND_TWO_WAY); sm = summ(rh, G)
    rows["FUND_HL_two_way"] = {k: sm[k] for k in ("n", "mean", "total_return", "max_dd", "d_mdd", "unhedged_total", "net_usd", "win_rate", "t_cluster")}
    ev["rows"] = rows
    ev["final_hedged_PF"] = float(A_["eq_hedged"][-1]); ev["final_unhedged_PF"] = float(A_["eq_unhedged"][-1])
    ev["final_buy_hold_PF"] = float(HE.full_bh([hc[n] for n in names], A_["ga"], A_["gb"], A_["rt_spot"])[-1])
    ev["venues"] = venue_values(v, hc, meas, a, b, bus, A_)
    ctrl = controls(v, hc, meas, a, b, bus, A_, B, seed) if full else {}
    ev["ctrl_p"] = {}
    for k, c in ctrl.items():
        ev["ctrl_p"][f"{k}_mean"] = ST.perm_p(ev["mean"], c["mean"]) if ev["n"] else 1.0
        ev["ctrl_p"][f"{k}_dmdd"] = ST.perm_p(ev["d_mdd_worse"], c["dmdd"]) if ev["d_mdd_worse"] is not None else 1.0
    ev["label"] = "SCREEN"; return ev

def whatif(v, hc, meas, bus, end):
    """HV3: $1,000, locked rules re-run on each trailing window. 5y and 10y: NOT APPLICABLE when the start precedes the registered data window."""
    s, names = parts(v); G = hc[names[0]].G; res = {}
    for lab, date, st in WHATIF:
        if st < P.FW_START: res[lab] = dict(start=date, status="NOT APPLICABLE (no history before 2022-01-17), not back-filled"); continue
        pf = run_row(v, hc, meas, st, end, bus); gr = run_row(v, hc, meas, st, end, bus, row="GROSS")
        cs = [hc[n] for n in names]
        res[lab] = dict(start=date, start_ts=st, end_ts=end, status="ok", n_segments=len(pf["segments"]),
                        after_fee=dict(hedged=float(pf["eq_hedged"][-1]), unhedged=float(pf["eq_unhedged"][-1]), buy_hold=float(HE.full_bh(cs, pf["ga"], pf["gb"], pf["rt_spot"])[-1])),
                        before_fee=dict(hedged=float(gr["eq_hedged"][-1]), unhedged=float(gr["eq_unhedged"][-1]), buy_hold=float(HE.full_bh(cs, gr["ga"], gr["gb"], gr["rt_spot"])[-1])),
                        venues=venue_values(v, hc, meas, st, end, bus, pf), conv_events=pf["ctr"]["conv_events"])
    return res

# ---------------- set statistics ----------------
def set_stats(res, n_trials, m=8):
    names = list(res); pv = [res[n]["ctrl_p"].get("random_mean", 1.0) if res[n]["n"] else 1.0 for n in names]
    adj = ST.holm(pv, m)
    daily_r = {n: (np.diff(np.array(res[n]["daily_eq"])) / np.array(res[n]["daily_eq"])[:-1]) for n in names if len(res[n]["daily_eq"]) > 2}
    d, pbo, var_sr = SS.family_dsr_pbo(daily_r, n_trials)
    pbo_ok = pbo is not None and pbo.get("pbo") is not None and pbo["pbo"] <= 0.5; gates = {}
    for n, a_ in zip(names, adj):
        r = res[n]; ex = {"G7_pbo<=0.5": pbo_ok, "G8_dmdd_worse_order>0": (r.get("d_mdd_worse") if r.get("d_mdd_worse") is not None else -1) > 0}
        g = SS.gate(r["n"], r["t_cluster"], r.get("mean_2x"), a_, r["ctrl_p"], (d.get(n) or {}).get("dsr"), 100, ex)
        g["verdict"] = "INSUFFICIENT SAMPLE (no verdict)" if r["n"] < 100 else ("gates all met in this block" if g["passed"] else "gates not met")
        gates[n] = g
    return dict(holm_m=m, holm_adj=dict(zip(names, adj)), dsr_n_trials=n_trials, dsr={n: d[n].get("dsr") for n in d}, pbo=pbo, var_sr=var_sr, gates=gates)

def write_results(out, stage, res, ss, meta):
    """results-<stage>.json and per-trade-<stage>.csv (res is consumed: 'trades' moved to the CSV)."""
    out = Path(out); out.mkdir(parents=True, exist_ok=True); rows = []
    for n, r in res.items():
        for t in r.pop("trades"): t = dict(t); t["variant"] = n; rows.append(t)
    pd.DataFrame(rows).to_csv(out / f"per-trade-{stage}.csv", index=False)
    (out / f"results-{stage}.json").write_text(json.dumps(dict(meta=meta, variants=res, set=ss), default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o), indent=1))
    return out / f"results-{stage}.json"
