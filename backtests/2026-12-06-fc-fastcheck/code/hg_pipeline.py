"""HEDGE runner (PREREG-HEDGE.md). Family m = 8: hedge sets {NF = NERVOUS+FREE FALL, FF = FREE FALL only} x units {BTC, ETH, SOL, BASKET}.
Regime: locked four-mood fm_regime (BASE params) on Coinbase 1h (locked ten-year snapshot). Spot: Coinbase. Perp: OKX USDT swap + OKX funding.
Import only after sf_env.init()."""
import numpy as np
import sf_params as P, sf_carry as CY, sf_data as SD, sf_stats as SS, hg_engine as HG
import stats as ST
import sa_pipeline as SP
H, D = P.H, P.D
UNITS = {"BTC": ["BTC"], "ETH": ["ETH"], "SOL": ["SOL"], "BASKET": ["BTC", "ETH", "SOL"]}
FAMILY = [f"HG-{s}|{u}" for s in ("NF", "FF") for u in UNITS]
assert len(FAMILY) == P.M["HG"] == 8
ROWS = ("PF", "PF_2X", "KRF", "BUS", "GROSS")

def rt_rows(row, meas, bus):
    pf_s = max(2 * P.KRK_TAKER + meas, P.TEAM_FLOOR_RT); krf = 2 * P.KRF_TAKER + meas; pf_f = max(krf, P.TEAM_FLOOR_RT)
    return {"PF": (pf_s, pf_f), "PF_2X": (2 * pf_s, 2 * pf_f), "KRF": (pf_s, krf),
            "BUS": ((2 * bus / 100 + meas, krf) if bus is not None else None), "GROSS": (0.0, 0.0)}[row]

def load(cdir=None, spread=None, fund="okx", fm_coins=None):
    """-> {coin: HG.HCoin} on the Coinbase global grid of the four-mood coins, plus meas RT."""
    coins = fm_coins or SP.fm_coins(P.MAJORS, shorts=False)
    G = coins[0].G; F = CY.Funding(fund, P.MAJORS); out = {}
    for c in coins:
        sw = SD.on_grid(SD.okx_1h(c.name, "SWAP", cdir), G)
        out[c.name] = HG.HCoin(c.name, G, c.o, c.c, sw["o"], sw["h"], c.conf, F.T[c.name], F.r[c.name])
    return out, {c: SD.meas_rt(c, spread) for c in P.MAJORS}

def idx(G, t): return int(max(0, min(len(G), (t - G[0]) // H)))

def run_variant(v, hc, meas, a, b, bus, row="PF", masks=None, fund_mode="perp"):
    s, u = v[3:].split("|"); names = UNITS[u]; G = hc[names[0]].G; ga, gb = idx(G, a), idx(G, b)
    m = masks or {n: HG.hedge_mask(hc[n], HG.SETS[s], ga, gb) for n in names}
    rl = {n: rt_rows(row, meas[n], bus) for n in names}
    if any(x is None for x in rl.values()): return None
    r = HG.run_unit([hc[n] for n in names], ga, gb, m, {n: rl[n][0] for n in names}, {n: rl[n][1] for n in names}, fund_mode)
    r["masks"] = m; r["ga"], r["gb"] = ga, gb; return r

def daily(eq, G, ga):
    """sample hourly-close equity at UTC midnights"""
    ts = G[ga:ga + len(eq)] + H; k = np.flatnonzero(ts % D == 0)
    return np.concatenate([[eq[0]], eq[k], [eq[-1]]]) if len(k) else eq[[0, -1]]

CTRL = ("random", "shift")
def controls(v, hc, meas, a, b, bus, base, B, seed):
    """B draws per kind -> {kind: dict(mean=array of mean segment net, dmdd=array of hedged-minus-unhedged MDD)}"""
    out = {}; G = hc[next(iter(base["masks"]))].G
    for j, kind in enumerate(CTRL):
        rng = np.random.default_rng(seed + 7919 * j); mu = np.zeros(B); dm = np.zeros(B)
        for k in range(B):
            mm = HG.random_masks(base["masks"], base["ga"], base["gb"], rng, kind)
            r = run_variant(v, hc, meas, a, b, bus, masks=mm)
            x = [sgm["ret"] for sgm in r["segments"]]; mu[k] = float(np.mean(x)) if x else 0.0
            dm[k] = HG.mdd(daily(r["eq_hedged"], G, r["ga"])) - HG.mdd(daily(r["eq_unhedged"], G, r["ga"]))
        out[kind] = dict(mean=mu, dmdd=dm)
    return out

def evaluate(v, r, r2x, ctrl, G):
    sg = r["segments"]; x = [s_["ret"] for s_ in sg]; et = [s_["entry_ts"] for s_ in sg]
    eh = daily(r["eq_hedged"], G, r["ga"]); eu = daily(r["eq_unhedged"], G, r["ga"])
    s = SS.summary(x, et, eh); su = SS.summary([], [], eu)
    s.update(unhedged_total=su["total_return"], unhedged_mdd=su["max_dd"], unhedged_sharpe=su["sharpe_ann"],
             d_mdd=(s["max_dd"] - su["max_dd"]) if s["max_dd"] is not None else None,
             return_cost=(s["total_return"] - su["total_return"]) if s["total_return"] is not None else None,
             hedged_hours=int(sum(s_["hours"] for s_ in sg)), max_adverse=(float(max(s_["max_adverse"] for s_ in sg)) if sg else None))
    s["mean_2x"] = float(np.mean([s_["ret"] for s_ in r2x["segments"]])) if r2x and r2x["segments"] else None
    if ctrl:
        s["ctrl_p"] = {f"{k}_mean": ST.perm_p(s["mean"], c["mean"]) for k, c in ctrl.items()}
        s["ctrl_p"].update({f"{k}_dmdd": ST.perm_p(s["d_mdd"], c["dmdd"]) for k, c in ctrl.items()})
    else: s["ctrl_p"] = {}
    return s
