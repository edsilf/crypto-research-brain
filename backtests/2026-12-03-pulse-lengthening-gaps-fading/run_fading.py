"""Pre-registered 'lengthening gaps = fading' test (Overseer 2 spec). Implements test_plan.md. Rerun: bash run.sh"""
import sys, os, json, datetime as dt
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "_shared"))
from stats_utils import *
from results_base import make_base
import cost_rules as cr
START = os.environ.get('START', '2026-11-19'); END = os.environ.get('END', '2026-12-02')
COSTROWS = {'BTC': cr.cex_rows('BTC'), 'ETH': cr.cex_rows('ETH')}
C = COSTROWS['BTC']['binance_us']['passfail_rt'] / 2
import pulse_engine as pe
DATA = os.path.join(HERE, "..", "2026-12-03-pulse-veto-baseline", "data"); B_DRAW = 2000; PAIRS = ("XBTUSD", "ETHUSD")
def pctf(x, nd=3): return "not measured" if x is None or (isinstance(x, float) and x != x) else f"{100*x:.{nd}f}%"

def legA_configs(fl):
    cf = []
    for W in (300, 900):
        sl = fl.feat_gap_slope(W)
        for q in (0.80, 0.90, 0.95): cf.append(("FADE_SLOPE", dict(W=W, q=q), sl, "ge"))
        ew = fl.feat_ewma_fade(W)
        for x in (0.25, 0.50): cf.append(("FADE_EWMA", dict(W=W, x=x), ew, "x"))
    return cf
def mkflag(cfg, fit):
    cond, p, stat, d = cfg; ok = ~np.isnan(stat)
    if d == "ge": thr = np.quantile(stat[fit & ok], p["q"]); return ok & (stat >= thr), float(thr)
    return ok & (stat <= p["x"]), float(p["x"])
def matched(ev, pool_mask, key, outcome, B=B_DRAW, seed=5):
    rng = np.random.default_rng(seed); keys = key[ev]; res = np.zeros(B)
    for k in np.unique(keys):
        pool = np.where(pool_mask & (key == k))[0]; m = int((keys == k).sum())
        if len(pool) == 0: return float("nan"), float("nan")
        res += outcome[pool][rng.integers(0, len(pool), (B, m))].sum(axis=1)
    res /= len(ev); obs = float(np.nanmean(outcome[ev])); return float((1 + (res <= obs).sum()) / (B + 1)), float(res.mean())
def ev_stats(fl, flag, seg, cnt_dec):
    n = fl.n; idx = np.where(flag & seg)[0]; ev = pe.declust(idx, fl.D, 3600); grid = np.where(seg & ~flag & (np.arange(n) % 360 == 0))[0]
    r = dict(n_events=int(len(ev)), flag_share=float((flag & seg).sum() / max(1, seg.sum())))
    if len(ev) < 2: return r, ev
    pm = seg & ~flag; key = fl.hour * 100 + cnt_dec
    for H, nm in ((300, "5"), (900, "15"), (3600, "60")):
        o = fl.out[H]["ret"]; net = net_multiple(o, C) - 1
        r[f"ret{nm}_flag"] = float(np.nanmean(o[ev])); r[f"ret{nm}_grid"] = float(np.nanmean(o[grid])); r[f"t{nm}"] = welch_t(o[ev], o[grid])
        r[f"net{nm}_flag"] = float(np.nanmean(net[ev])); r[f"net{nm}_grid"] = float(np.nanmean(net[grid]))
        r[f"p{nm}_hour"], r[f"matched{nm}_hour"] = matched(ev, pm, fl.hour, o)
        r[f"p{nm}_count"], r[f"matched{nm}_count"] = matched(ev, pm, key, o)
    return r, ev

def simulate(rate, kind, jit, secs, seed):
    rng = np.random.default_rng(seed); n = int(rate * secs)
    if kind == "poisson": gaps = rng.exponential(1 / rate, n)
    else: gaps = (1 / rate) * (1 + rng.uniform(-jit, jit, n))
    t = 1.8e9 + np.cumsum(gaps); s = rng.choice([-1, 1], n); price = 50000 * np.exp(np.cumsum(rng.normal(0, 1e-5, n)))
    vol = rng.exponential(0.05, n) + 1e-4
    return pd.DataFrame({"t": t, "s": s, "vol": vol, "price": price})

def runA(pair):
    cw = [d for d in pe.common_window(DATA, PAIRS) if START <= d <= END]; o, meta = pe.load_orders(DATA, pair, cw); fl = pe.Flow(o); ins = fl.seg == 0; hold = fl.seg == 1
    cuts = np.quantile(fl.trail_cnt15[ins], np.linspace(0.1, 0.9, 9)); cnt_dec = np.digitize(fl.trail_cnt15, cuts)
    cfgs = legA_configs(fl); table = []; best = {}
    for cfg in cfgs:
        flag, thr = mkflag(cfg, ins); idx = np.where(flag & ins)[0]; ev = pe.declust(idx, fl.D, 3600)
        if len(ev) < 100: table.append(dict(cond=cfg[0], params=cfg[1], thr=thr, n_events=int(len(ev)), t15=float("nan"))); continue
        grid = np.where(ins & ~flag & (np.arange(fl.n) % 360 == 0))[0]; r15 = fl.out[900]["ret"]
        t = welch_t(r15[ev], r15[grid]); table.append(dict(cond=cfg[0], params=cfg[1], thr=thr, n_events=int(len(ev)), t15=t))
        if cfg[0] not in best or t < best[cfg[0]][0]: best[cfg[0]] = (t, cfg)
    res = {}
    for cond, (t, cfg) in best.items():
        flag, thr = mkflag(cfg, ins); r_in, _ = ev_stats(fl, flag, ins, cnt_dec); r_ho, _ = ev_stats(fl, flag, hold, cnt_dec)
        p15h, p15c = r_ho.get("p15_hour", 1), r_ho.get("p15_count", 1)
        passed = bool(r_ho["n_events"] >= 100 and r_ho.get("t15", 0) < -3 and p15h < 0.01 and p15c < 0.01)
        res[cond] = dict(params=cfg[1], thr=thr, in_sample=r_in, holdout=r_ho, passed=passed, flag_share_all=float(flag[ins | hold].mean()), flags_per_day=float(flag[ins | hold].mean() * 8640))
        res[cond]["_flag"] = flag
        # fire-rate check on simulated flow with thresholds frozen from real in-sample
        rate = len(o) / (o.t.iloc[-1] - o.t.iloc[0]); sims = {}
        for nm_, kind, j in (("poisson", "poisson", 0), ("clock_j0", "clock", 0.0), ("clock_j0.25", "clock", 0.25), ("clock_j0.5", "clock", 0.5), ("clock_j1.0", "clock", 1.0)):
            so = simulate(rate, kind, j, 3 * 86400, 17); sf = pe.Flow(so)
            c2 = [c for c in legA_configs(sf) if c[0] == cond and c[1] == cfg[1]][0]
            ok = ~np.isnan(c2[2])
            if c2[3] == "ge": f2 = ok & (c2[2] >= thr)
            else: f2 = ok & (c2[2] <= thr)
            sims[nm_] = float(f2.mean())
        res[cond]["sim_fire_share"] = sims
    return dict(pair=pair, meta=meta, table=table, res=res, n_dec=fl.n, span=[float(fl.D[0]), float(fl.D[-1]), float(fl.cut)], fl=fl)

def runB():
    tok = pd.read_parquet(os.path.join(HERE, "..", "_shared", "token_table.parquet"))
    lab = pd.read_csv(os.path.join(HERE, "..", "2026-12-03-rug-deployer-graveyard", "data", "label.csv"))
    df = tok.merge(lab, left_on="mint", right_on="mint_address").sort_values(["mig_ts", "mint"]).reset_index(drop=True)
    n = len(df); cut_i = int(0.7 * n); ins = np.arange(n) < cut_i; hold = ~ins
    r_lo, r_hi = np.percentile(df.return_ratio[ins], [1, 99]); rw = df.return_ratio.clip(r_lo, r_hi).values
    ln2 = np.log(net_multiple(rw, 0.02)); ln015 = np.log(net_multiple(rw, 0.04)); high = (df.label == "high").values
    wd = pd.to_datetime(df.mig_ts, unit="s", utc=True).dt.weekday.values
    day = pd.to_datetime(df.mig_ts, unit="s", utc=True).dt.strftime("%Y-%m-%d").values
    cfgs = []
    for W in (300, 900):
        for q in (0.80, 0.90, 0.95): cfgs.append(("FADE_SLOPE", dict(W=W, q=q), df[f"slope_{W}"].values, df[f"n_{W}"].values))
        for x in (0.25, 0.50): cfgs.append(("FADE_EWMA", dict(W=W, x=x), df[f"ewma_ratio_{W}"].values, df[f"n_{W}"].values))
    def flagof(cfg, fit):
        cond, p, st, nW = cfg; ok = (nW >= 21) & ~np.isnan(st)
        if cond == "FADE_SLOPE": thr = np.quantile(st[fit & ok], p["q"]); return ok & (st >= thr), float(thr)
        return ok & (st <= p["x"]), float(p["x"])
    best = {}; table = []
    for cfg in cfgs:
        f, thr = flagof(cfg, ins); m = f & ins; elig = (cfg[3] >= 21) & ~np.isnan(cfg[2])
        if m.sum() < 100: table.append(dict(cond=cfg[0], params=cfg[1], thr=thr, n=int(m.sum()), t=float("nan"))); continue
        t = welch_t(ln2[m], ln2[ins & ~f & elig]); table.append(dict(cond=cfg[0], params=cfg[1], thr=thr, n=int(m.sum()), t=t))
        if cfg[0] not in best or t < best[cfg[0]][0]: best[cfg[0]] = (t, cfg)
    out = {}
    for cond, (t, cfg) in best.items():
        f, thr = flagof(cfg, ins); elig = (cfg[3] >= 21) & ~np.isnan(cfg[2]); nW = cfg[3]
        cuts = np.quantile(nW[ins & elig], np.linspace(0.1, 0.9, 9)); key = np.digitize(nW, cuts) * 10 + wd
        r = {}
        for nm_, seg in (("in_sample", ins), ("holdout", hold)):
            m = f & seg; un = seg & ~f & elig; rng = np.random.default_rng(9); d = {}
            d["n_flagged"] = int(m.sum()); d["n_unflagged_eligible"] = int(un.sum())
            if m.sum() >= 2:
                keys = key[m]; res_ = {"ln2": np.zeros(B_DRAW), "minr": np.zeros(B_DRAW), "high": np.zeros(B_DRAW)}
                vals = {"ln2": ln2, "minr": df.min_ratio.values, "high": high.astype(float)}
                ok_ = True
                for k in np.unique(keys):
                    pool = np.where(un & (key == k))[0]; mm = int((keys == k).sum())
                    if len(pool) == 0: ok_ = False; break
                    pick = rng.integers(0, len(pool), (B_DRAW, mm))
                    for nme in res_: res_[nme] += vals[nme][pool][pick].sum(axis=1)
                if ok_:
                    for nme in res_: res_[nme] /= m.sum()
                    d["p_ln2_matched"] = float((1 + (res_["ln2"] <= ln2[m].mean()).sum()) / (B_DRAW + 1)); d["matched_ln2_mean"] = float(res_["ln2"].mean())
                    d["p_minratio_matched"] = float((1 + (res_["minr"] <= df.min_ratio.values[m].mean()).sum()) / (B_DRAW + 1)); d["matched_minratio_mean"] = float(res_["minr"].mean())
                    d["matched_high_rate"] = float(res_["high"].mean())
                d["t_ln2"] = welch_t(ln2[m], ln2[un]); d["t_ln015"] = welch_t(ln015[m], ln015[un]); d["t_minratio"] = welch_t(df.min_ratio.values[m], df.min_ratio.values[un])
                d["flag_ln2"] = float(ln2[m].mean()); d["unflag_ln2"] = float(ln2[un].mean()); d["flag_minratio"] = float(df.min_ratio.values[m].mean()); d["unflag_minratio"] = float(df.min_ratio.values[un].mean())
                d["flag_median_net_ret_2pct"] = float(np.median(net_multiple(rw[m], 0.02) - 1)); d["unflag_median_net_ret_2pct"] = float(np.median(net_multiple(rw[un], 0.02) - 1))
                d["flag_high_rate"] = float(high[m].mean()); d["unflag_high_rate"] = float(high[un].mean()); d["flag_high_wilson"] = list(wilson(int(high[m].sum()), int(m.sum())))
            r[nm_] = d
        h = r["holdout"]; passed = bool(h["n_flagged"] >= 100 and h.get("t_ln2", 0) < -3 and h.get("p_ln2_matched", 1) < 0.01)
        out[cond] = dict(params=cfg[1], thr=thr, in_sample=r["in_sample"], holdout=h, passed=passed)
    return dict(n=n, window=[ts_date(df.mig_ts.min()), ts_date(df.mig_ts.max())], cut=ts_date(df.mig_ts.iloc[cut_i]), table=table, res=out, n_in=int(ins.sum()), n_hold=int(hold.sum()))

def main():
    run_date = dt.datetime.now().strftime("%Y-%m-%d %H:%M %Z"); A = {p: runA(p) for p in PAIRS}; Bm = runB()
    tsf = lambda x: dt.datetime.fromtimestamp(x, dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    L = ["# Pre-registered test: \"lengthening gaps = fading\" (Overseer 2 spec)\n", f"Run: {run_date}. Rerun with ONE command: `bash run.sh` (uses the Kraken cache in ../2026-12-03-pulse-veto-baseline/data and the MELT files via ../_shared/fetch_melt.sh; rewrites this file and results.json; appends to ../LEDGER.md).\n",
         "## Hypothesis\nAn asset or token whose inter-trade gaps are lengthening (activity fading) has weaker forward returns, so the condition is a skip/exit signal for a long. Claim direction: flagged forward return is LOWER than matched non-flagged times. Source: Overseer 2 review of Batch 03 (`raw/reviews/overseer-2/2026-12-03-batch-03-pulse-theories-review.md`, row 1c and 'Conditions before anything advances'); Researcher note `pulse-inter-trade-gaps.md`. Spec and my fixed numeric thresholds: `test_plan.md` (pre-registered; deviations/clarifications in `deviations.md`).\n",
         "## Data\nLeg A: Kraken public trades XBTUSD, ETHUSD (`https://api.kraken.com/0/public/Trades`), same cache and engine as the veto test. Leg B: MELT pump.fun pre-migration trades (github.com/git-disl/MELT, CC BY-NC 4.0) with MELT post-migration labels.\n"]
    L.append("## Leg A — majors (BTC, ETH)\n")
    for p in PAIRS:
        R = A[p]; m = R["meta"]
        L.append(f"### {p}: {R['n_dec']:,} decisions, {tsf(R['span'][0])} → {tsf(R['span'][1])}, cut {tsf(R['span'][2])}; timestamp audit: zero-gap share {100*m['zero_gap_share_raw']:.1f}% raw → {100*m['zero_gap_share_merged']:.1f}% after (time, side) merge\n")
        L.append("| condition | params | threshold | in-sample events | in-sample t (RET15) | holdout events | holdout t RET5 / RET15 / RET60 | holdout p RET15 hour-matched / count-matched | holdout verdict |\n|---|---|---|---|---|---|---|---|---|")
        for cond, r in R["res"].items():
            h = r["holdout"]; i = r["in_sample"]
            L.append(f"| {cond} | {r['params']} | {r['thr']:.4g} | {i['n_events']} | {fnum(i.get('t15'),2)} | {h['n_events']} | {fnum(h.get('t5'),2)} / {fnum(h.get('t15'),2)} / {fnum(h.get('t60'),2)} | {fnum(h.get('p15_hour'),4)} / {fnum(h.get('p15_count'),4)} | {'PASS' if r['passed'] else ('insufficient sample' if h['n_events']<100 else 'FAIL')} |")
        L.append("\nMean forward returns (flagged declustered vs unflagged 60-min grid vs trailing-count-matched random; gross unless 'net'; net = Binance.US-row pass/fail cost, 0.35%/side = 0.70% RT floor; 2x and other rows in results.json):\n")
        L.append("| condition | seg | events | RET5 flag / grid | RET15 flag / grid / count-matched | RET60 flag / grid | net RET15 flag / grid | net RET60 flag / grid |\n|---|---|---|---|---|---|---|---|")
        for cond, r in R["res"].items():
            for nm_ in ("in_sample", "holdout"):
                x = r[nm_]
                if "ret5_flag" not in x: L.append(f"| {cond} | {nm_} | {x['n_events']} | not measured | | | | |"); continue
                L.append(f"| {cond} | {nm_} | {x['n_events']} | {pctf(x['ret5_flag'])} / {pctf(x['ret5_grid'])} | {pctf(x['ret15_flag'])} / {pctf(x['ret15_grid'])} / {pctf(x['matched15_count'])} | {pctf(x['ret60_flag'])} / {pctf(x['ret60_grid'])} | {pctf(x['net15_flag'])} / {pctf(x['net15_grid'])} | {pctf(x['net60_flag'])} / {pctf(x['net60_grid'])} |")
        L.append("\nFire rate / false-positive check (share of decision times flagged), real flow vs simulated flow with the same mean order rate and thresholds frozen from real in-sample (no fading by construction):\n")
        L.append("| condition | real (all decisions) | flags/day real | sim Poisson | sim clockwork jitter 0 | 0.25 | 0.5 | 1.0 |\n|---|---|---|---|---|---|---|---|")
        for cond, r in R["res"].items():
            s_ = r["sim_fire_share"]; L.append(f"| {cond} | {pctf(r['flag_share_all'])} | {r['flags_per_day']:.0f} | {pctf(s_['poisson'])} | {pctf(s_['clock_j0'])} | {pctf(s_['clock_j0.25'])} | {pctf(s_['clock_j0.5'])} | {pctf(s_['clock_j1.0'])} |")
        L.append("")
    L.append(f"## Leg B — pump.fun tokens (MELT; last 5/15 min before migration → post-migration outcomes)\n\n{Bm['n']} labelled tokens, migrations {Bm['window'][0]} to {Bm['window'][1]}, chronological split at {Bm['cut']} (in-sample {Bm['n_in']}, holdout {Bm['n_hold']}). Outcome = ln net multiple of winsorised return_ratio at 2%/side (primary) and 0.15%/side; also min_ratio (post-migration 20-min min price / migration price) and high-risk rate. Lower = worse = claim direction.\n")
    L.append("| condition | params | threshold | holdout flagged | in-sample t (ln net mult) | holdout t (ln net, 2%/side FLOOR, measured DEX all-in missing) | holdout t (ln net, 4%/side = 2x hurdle) | holdout t (min_ratio) | holdout p matched (ln net) | holdout p matched (min_ratio) | verdict |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for cond, r in Bm["res"].items():
        h = r["holdout"]; i = r["in_sample"]
        L.append(f"| {cond} | {r['params']} | {r['thr']:.4g} | {h['n_flagged']} | {fnum(i.get('t_ln2'),2)} | {fnum(h.get('t_ln2'),2)} | {fnum(h.get('t_ln015'),2)} | {fnum(h.get('t_minratio'),2)} | {fnum(h.get('p_ln2_matched'),4)} | {fnum(h.get('p_minratio_matched'),4)} | {'PASS' if r['passed'] else ('insufficient sample' if h['n_flagged']<100 else 'FAIL')} |")
    L.append("\n| condition | seg | flagged | mean ln net flag / unflag | min_ratio flag / unflag / matched | median net return flag / unflag (2%/side) | high-risk rate flag (Wilson) / unflag / matched |\n|---|---|---|---|---|---|---|")
    for cond, r in Bm["res"].items():
        for nm_ in ("in_sample", "holdout"):
            x = r[nm_]
            if "flag_ln2" not in x: L.append(f"| {cond} | {nm_} | {x['n_flagged']} | not measured | | | |"); continue
            L.append(f"| {cond} | {nm_} | {x['n_flagged']} | {fnum(x['flag_ln2'])} / {fnum(x['unflag_ln2'])} | {fnum(x['flag_minratio'])} / {fnum(x['unflag_minratio'])} / {fnum(x.get('matched_minratio_mean'))} | {pctf(x['flag_median_net_ret_2pct'],2)} / {pctf(x['unflag_median_net_ret_2pct'],2)} | {pctf(x['flag_high_rate'],2)} ({pctf(x['flag_high_wilson'][0],1)}–{pctf(x['flag_high_wilson'][1],1)}) / {pctf(x['unflag_high_rate'],2)} / {pctf(x.get('matched_high_rate'),2)} |")
    nA = sum(1 for p in PAIRS for r in A[p]["res"].values() if r["passed"]); nAT = sum(len(A[p]["res"]) for p in PAIRS); nB = sum(1 for r in Bm["res"].values() if r["passed"]); nBT = len(Bm["res"])
    L.append(f"\n## Verdict vs pre-registered bar (≥100 flagged events, t < −3 in the claim direction, matched-baseline permutation p < 0.01, holdout)\nLeg A (majors): **{nA} of {nAT}** pass. Leg B (pump.fun): **{nB} of {nBT}** pass. Net-of-cost: see net RET columns (0.70% RT floor) and 2%/side ln-net columns. This is a flag study: no stop, sizing or risk-limit simulation (stated).\n")
    L.append("## Limits\nLeg A: one venue, 14 days (2026-11-19..2026-12-02), one regime. Leg B: post-migration outcomes only, no entry-latency model, only migrated tokens (survivorship), return_ratio horizon undocumented by MELT; MELT has second-resolution timestamps (many zero gaps → log(1+gap) slope is coarse). Window ends at migration because that is the only pre-trade information in the public files. Spec thresholds were fixed by me because the Overseer spec only gave examples.")
    open(os.path.join(HERE, "results.md"), "w").write("\n".join(L) + "\n")
    hp = A["XBTUSD"]; hr = hp["res"].get("FADE_SLOPE"); fl = hp["fl"]
    rr = np.where(np.arange(fl.n) % 90 == 0)[0]; net = net_multiple(fl.out[900]["ret"][rr], C) - 1; flg = hr["_flag"][rr] if hr else np.zeros(len(rr), bool)
    dd = pd.to_datetime(fl.D[rr], unit="s", utc=True).strftime("%Y-%m-%d").values
    eq_b = pd.Series(100 * net).groupby(dd).sum().cumsum(); eq_s = pd.Series(100 * np.where(flg, 0.0, net)).groupby(dd).sum().cumsum()
    ho = hr["holdout"] if hr else {}
    base = dict(method="Pre-registered 'lengthening gaps = fading' flag test: log-gap slope / EWMA-intensity-below-peak flags vs forward 5/15/60-min returns on BTC/ETH (Kraken) and pump.fun tokens (MELT)", category="experimental", status="backtested",
        test_window=dict(start=tsf(hp["span"][0]), end=tsf(hp["span"][1])), holdout_window=dict(start=tsf(hp["span"][2]), end=tsf(hp["span"][1])), trade_count=None, win_rate=None, total_return_pct=None, max_drawdown_pct=None, sharpe=None,
        t_stat=ho.get("t15"), baseline_return_pct=None, holdout_pass=bool(hr["passed"]) if hr else None, headline="FADE_SLOPE on XBTUSD; t_stat = holdout Welch t of 15-min forward return (flagged vs unflagged); negative = flagged weaker (claim direction)",
        legA_passed=nA, legA_total=nAT, legB_passed=nB, legB_total=nBT,
        legA={p: {c: {k: v for k, v in r.items() if k != "_flag"} for c, r in A[p]["res"].items()} for p in PAIRS}, legB=Bm["res"],
        equity_curve=dict(strategy=[[d, float(v)] for d, v in eq_s.items()], baseline=[[d, float(v)] for d, v in eq_b.items()], note="BTC reference long entries every 15 min, 15-min hold, 0.35%/side, cumulative net return in % points non-compounding; strategy = entries skipped when frozen FADE_SLOPE flag on; flag study not a strategy"),
        notes="trade metrics null: flag study; see results.md")
    base.update(make_base(base["method"], "experimental", "backtested", tsf(hp["span"][0]), tsf(hp["span"][1]), "Leg A: Kraken spot public trades (cost rows Binance.US / Kraken T1 / Coinbase Adv Intro); Leg B: DEX (Solana pump.fun, MELT migrated tokens)",
        "binding rule 2026-12-03 22:20: CEX = max(taker both legs + measured spread + slippage, 0.70% RT), also at 2x; DEX = max(measured all-in, 2%/side), measured components NOT available -> Leg B net figures are at the FLOOR and provisional (not counted)", 20,
        "PASS" if nA else "FAIL", ["Leg B (DEX) net/pass not counted: measured swap fee, priority/gas, tips, MEV, slippage missing; floor 2%/side used, 2x = 4%/side"], classification_verdict="Leg A: " + ("PASS" if nA else "FAIL") + "; Leg B: " + ("provisional PASS at floor, not counted" if nB else "FAIL at floor"),
        holdout_pass=bool(hr["passed"]) if hr else None, cost_passfail=dict(legA_btc=COSTROWS["BTC"], legA_eth=COSTROWS["ETH"], legB_dex=cr.dex(None)), cost_sensitivity=cr.sensitivity("BTC"), rugs_caught=None, good_tokens_wrongly_flagged=None,
        dsr_pbo_reason="flag study: no strategy return series; n_trials = 10 configs (Leg A) + 10 (Leg B)"))
    base["test_window"] = dict(start=tsf(hp["span"][0]), end=tsf(hp["span"][1])); base["t_stat"] = ho.get("t15")
    if nB and not nA: base["verdict"] = "BLOCKED"
    elif nB: base["verdict"] = "PASS (Leg A) / Leg B BLOCKED"
    ledger = [dict(date=run_date, test="Lengthening-gaps=fading (Overseer-2 pre-reg), majors leg", folder=os.path.basename(HERE), data_range=f"{tsf(hp['span'][0])} to {tsf(hp['span'][1])}", n=f"BTC FADE_SLOPE holdout events {ho.get('n_events','not measured')}",
                   metrics=f"{nA}/{nAT} majors configs pass; BTC FADE_SLOPE holdout RET15 flag {pctf(ho.get('ret15_flag'))} vs grid {pctf(ho.get('ret15_grid'))}; count-matched p {fnum(ho.get('p15_count'),4)}", t_stat=fnum(ho.get("t15"), 2), verdict=("PASS" if nA else "FAIL") + " vs bar (pending Overseer)"),
              dict(date=run_date, test="Lengthening-gaps=fading (Overseer-2 pre-reg), pump.fun/MELT leg", folder=os.path.basename(HERE), data_range=f"{Bm['window'][0]} to {Bm['window'][1]} (holdout from {Bm['cut']})", n=f"{Bm['n']} tokens; holdout {Bm['n_hold']}",
                   metrics=f"{nB}/{nBT} configs pass; " + "; ".join(f"{c}: holdout flagged {r['holdout']['n_flagged']}, t(ln net 2%) {fnum(r['holdout'].get('t_ln2'),2)}" for c, r in Bm['res'].items()), t_stat="; ".join(f"{c} {fnum(r['holdout'].get('t_ln2'),2)}" for c, r in Bm['res'].items()), verdict=("provisional PASS at 2%/side floor, NOT counted (DEX measured costs missing)" if nB else "FAIL at 2%/side floor") + " - pending Overseer")]
    append_results_json(os.path.join(HERE, "results.json"), base, dict(ledger=ledger, date=run_date, legA_passed=nA, legB_passed=nB, t_stat=ho.get("t15")))
    print("done", nA, nAT, nB, nBT)
if __name__ == "__main__": main()
