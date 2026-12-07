"""Pump-pattern veto on Coinbase 1-min candles. Implements test_plan.md. Rerun: bash run.sh"""
import sys, os, json, glob, datetime as dt, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, ".."); sys.path.insert(0, os.path.join(B, "_shared"))
from stats_utils import *; from results_base import make_base; import cost_rules as cr
START = os.environ.get("START", "2026-11-19"); END = os.environ.get("END", "2026-12-02")
T0 = dt.datetime.fromisoformat(START).replace(tzinfo=dt.timezone.utc).timestamp(); T1 = dt.datetime.fromisoformat(END).replace(tzinfo=dt.timezone.utc).timestamp() + 86400
CUT = T0 + 0.7 * (T1 - T0); CUT50 = T0 + 0.5 * (T1 - T0); PURGE = 3700
XS = (20, 50, 100); YS = (0.03, 0.05, 0.08); HOR = (900, 1800, 3600)
rng = np.random.default_rng(20261203); ND = 2000
P = {}
for f in sorted(glob.glob(os.path.join(HERE, "data", "*.csv.gz"))):
    pid = os.path.basename(f)[:-7]; d = pd.read_csv(f).sort_values("t").reset_index(drop=True)
    if len(d) < 2000: continue
    t = d.t.values.astype(float); close = d.close.values; vol = d.volume.values; usd = vol * close
    med = pd.Series(vol).shift(1).rolling(1440, min_periods=300).median().values
    j = np.searchsorted(t, t - 300, side="right") - 1; ok = (j >= 0) & (t - t[np.maximum(j, 0)] <= 600) & (t - t[np.maximum(j, 0)] >= 120); jump = np.where(ok, close / close[np.maximum(j, 0)] - 1, np.nan)
    volx = np.where(med > 0, vol / med, np.nan)
    # next bar open after t+60 (fill), exits
    fi = np.searchsorted(t, t + 60, side="left"); fv = fi < len(t)
    fill = np.where(fv, d.open.values[np.minimum(fi, len(t) - 1)], np.nan); ft = np.where(fv, t[np.minimum(fi, len(t) - 1)], np.nan)
    out = {}
    for H in HOR:
        ei = np.searchsorted(t, ft + H, side="right") - 1; good = fv & (ei >= 0) & (ei < len(t)); ei = np.clip(ei, 0, len(t) - 1)
        good &= (ft + H - t[ei] <= 300) & (ei >= np.minimum(fi, len(t) - 1))
        out[H] = np.where(good, close[ei] / fill - 1, np.nan)
    # MAE 60 min: min low over [fill, exit]
    lows = d.low.values; ei60 = np.clip(np.searchsorted(t, ft + 3600, side="right") - 1, 0, len(t) - 1); mae = np.full(len(t), np.nan)
    cm = np.minimum.accumulate  # placeholder
    sl = pd.Series(lows)
    mins = sl[::-1].rolling(60, min_periods=1).min()[::-1].values  # min over next up-to-60 existing bars (approx, bars not minutes)
    mae = np.where(np.isfinite(out[3600]), np.minimum(mins[np.minimum(fi, len(t) - 1)], fill) / fill - 1, np.nan)
    hour = ((t % 86400) // 3600).astype(int)
    retr = np.full(len(t), np.nan); k = np.searchsorted(t, t + 1800, side="right") - 1; okr = (k > np.arange(len(t))) & (t[np.clip(k, 0, len(t) - 1)] - t - 1800 >= -300); jp = close - np.where(ok, close[np.maximum(j, 0)], np.nan)
    retr = np.where(okr & ok & (jp > 0), (close - close[np.clip(k, 0, len(t) - 1)]) / jp, np.nan)
    P[pid] = dict(t=t, volx=volx, usd=usd, jump=jump, r=out, mae=mae, hour=hour, retr=retr)
pairs = list(P); NB = sum(len(v["t"]) for v in P.values())
def flagged(v, X, Y): return (v["volx"] >= X) & (v["usd"] >= 5000) & (v["jump"] >= Y)
def events(X, Y, lo, hi):
    ev = []
    for pid, v in P.items():
        idx = np.where(flagged(v, X, Y) & (v["t"] >= lo) & (v["t"] < hi) & np.isfinite(v["r"][3600]))[0]; last = -1e18
        for i in idx:
            if v["t"][i] - last >= 3600: ev.append((pid, i)); last = v["t"][i]
    return ev
def pool(pid, h, lo, hi, X):
    v = P[pid]; m = (v["hour"] == h) & (v["t"] >= lo) & (v["t"] < hi) & np.isfinite(v["r"][3600]) & ~(v["volx"] >= X * 0.0 + 1e9) & ~((v["volx"] >= 5))   # non-spike: volume < 5x trailing median
    return np.where(m)[0]
def evalset(ev, lo, hi, X, key="r3600"):
    if len(ev) < 2: return dict(n=len(ev))
    vals = {H: np.array([P[p]["r"][H][i] for p, i in ev]) for H in HOR}; mae = np.array([P[p]["mae"][i] for p, i in ev]); retr = np.array([P[p]["retr"][i] for p, i in ev])
    strata = {}; 
    for n_, (p, i) in enumerate(ev): strata.setdefault((p, P[p]["hour"][i]), []).append(n_)
    res = np.zeros(ND); matched_all = []; ok = True; n_ev = len(ev)
    for (p, h), ids in strata.items():
        pl = pool(p, h, lo, hi, X)
        if len(pl) == 0:
            # fall back: same pair any hour
            v = P[p]; pl = np.where((v["t"] >= lo) & (v["t"] < hi) & np.isfinite(v["r"][3600]) & ~(v["volx"] >= 5))[0]
            if len(pl) == 0: ok = False; break
        rr = P[p]["r"][3600][pl]; res += rr[rng.integers(0, len(pl), (ND, len(ids)))].sum(axis=1); matched_all.append(rr[rng.integers(0, len(pl), (20, len(ids)))])
    if not ok: return dict(n=n_ev, note="no matched pool")
    res /= n_ev; obs = float(vals[3600].mean()); p_ = float((1 + (res <= obs).sum()) / (ND + 1))
    m = np.concatenate(matched_all, axis=1); tt = float(np.mean([welch_t(vals[3600], m[k]) for k in range(20)]))
    return dict(n=n_ev, mean_gross={H: float(vals[H].mean()) for H in HOR}, matched_mean_60=float(res.mean()), t_vs_matched=tt, p_perm=p_, mae_mean=float(np.nanmean(mae)), retrace50_share=float(np.nanmean(retr >= 0.5)) if np.isfinite(retr).any() else None, median_60=float(np.median(vals[3600])), win_rate_60=float((vals[3600] > 0).mean()),
                n_pairs=len({p for p, _ in ev}))
tune = []; best = None
for X in XS:
    for Y in YS:
        ev = events(X, Y, T0 + 86400, CUT - PURGE)  # first 24 h used for trailing median warm-up
        r = evalset(ev, T0 + 86400, CUT - PURGE, X); r.update(X=X, Y=Y); tune.append(r)
        if r.get("t_vs_matched") is not None and r["n"] >= 100 and (best is None or r["t_vs_matched"] < best["t_vs_matched"]): best = r
if best is None: best = sorted(tune, key=lambda r: -r["n"])[0]; selected = False
else: selected = True
X, Y = best["X"], best["Y"]
ins_r = best; ev_ho = events(X, Y, CUT, T1 - 3700); ho = evalset(ev_ho, CUT, T1 - 3700, X)
ev_wf = events(X, Y, CUT50, CUT - PURGE); wf = evalset(ev_wf, CUT50, CUT - PURGE, X)   # walk-forward: config frozen on the first 50% would need a refit; here grid selected on first 70% is compared with refit-on-50%:
tune50 = []
for X5 in XS:
    for Y5 in YS:
        e5 = events(X5, Y5, T0 + 86400, CUT50 - PURGE); r5 = evalset(e5, T0 + 86400, CUT50 - PURGE, X5); r5.update(X=X5, Y=Y5); tune50.append(r5)
c50 = [r for r in tune50 if r.get("t_vs_matched") is not None and r["n"] >= 100]; b50 = min(c50, key=lambda r: r["t_vs_matched"]) if c50 else sorted(tune50, key=lambda r: -r["n"])[0]
ev_wf = events(b50["X"], b50["Y"], CUT50, CUT - PURGE); wf = evalset(ev_wf, CUT50, CUT - PURGE, b50["X"]); wf.update(X=b50["X"], Y=b50["Y"])
ho_pass = bool(ho["n"] >= 100 and ho.get("t_vs_matched", 0) < -3 and ho.get("p_perm", 1) < 0.01)
all_bar = np.concatenate([P[p]["r"][3600][np.isfinite(P[p]["r"][3600]) & (P[p]["t"] >= CUT)] for p in pairs]).mean()
now = dt.datetime.now().astimezone().isoformat(); U = json.load(open(os.path.join(HERE, "data", "universe.json")))
def f3(x): return "not measured" if x is None or x != x else f"{x:.4f}"
def pc(x): return "not measured" if x is None or x != x else f"{100*x:.2f}%"
rows = cr.cex_rows("BTC"); floor = cr.FLOOR_CEX
md = ["# Results — pump-pattern VETO on Coinbase 1-minute candles", f"Run: {now}", "",
      "**Hypothesis:** a 1-minute volume spike (>= X × trailing median) with a >= Y% 5-minute price jump precedes WORSE forward returns than matched random non-spike bars on the same pair and hour, so vetoing buys right after such bars helps. Veto only, not an entry rule.",
      "**Source note:** `raw/research/2026-12-03-backup-whale-coordinated-pump-groups.md` (test design); plan `test_plan.md` (sha256 in `../PREREG-LOG.md`).",
      f"**Data:** Coinbase Exchange public candles `GET /products/<id>/candles?granularity=60`, {START} to {END} UTC, universe = online USD pairs ranked 21-180 by 24h USD volume at pull time ({U['pulled_at'][:16]}); {len(pairs)} pairs with >= 2,000 bars, {NB:,} bars. Split by time: tuning first 70% (purged 3,700 s at the cut), holdout last 30% run once.",
      f"**Venue:** Coinbase Exchange spot USD pairs. **Cost rows (pass/fail rule: CEX = max(fees both legs + measured spread + slippage, 0.70% RT); pair spread/slippage NOT measured for these small caps, so fees-only rows are provisional):** Binance.US-row floor {100*floor:.2f}% RT (2x {200*floor:.2f}%); Coinbase Advanced Intro taker 1.80% RT fees only (2x 3.60%); Kraken T1 1.60% RT fees only. Gross forward returns are labelled GROSS; the veto classification uses gross returns vs matched baseline (cost-independent). **Rerun:** `bash run.sh`.", "",
      "## Tuning grid (first 70%, declustered 60 min per pair, GROSS 60-min forward return from next-bar open)", "| X (volume ×) | Y (jump) | events | mean fwd60 | matched random mean | t vs matched | perm p (worse) | retrace>=50% share |", "|---|---|---|---|---|---|---|---|"]
for r in tune: md.append(f"| {r['X']} | {pc(r['Y'])} | {r['n']} | {pc(r.get('mean_gross',{}).get(3600))} | {pc(r.get('matched_mean_60'))} | {f3(r.get('t_vs_matched'))} | {f3(r.get('p_perm'))} | {f3(r.get('retrace50_share'))} |")
md += ["", f"Selected on tuning: X={X}, Y={pc(Y)} ({'rule met: >=100 events, min t' if selected else 'no config reached 100 events; most-events config reported'}).", "", "## Holdout (run once) and walk-forward", "| segment | config | events | pairs | mean fwd15 / fwd30 / fwd60 (GROSS) | matched random mean fwd60 | t vs matched | perm p | MAE60 mean | win rate 60 | retrace>=50% share |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for nm, r, cfg in (("tuning (selected)", ins_r, (X, Y)), ("walk-forward 50-70% (refit on first 50%)", wf, (wf.get("X"), wf.get("Y"))), ("HOLDOUT last 30%", ho, (X, Y))):
    mg = r.get("mean_gross", {}); md.append(f"| {nm} | X={cfg[0]}, Y={pc(cfg[1])} | {r['n']} | {r.get('n_pairs','n/a')} | {pc(mg.get(900))} / {pc(mg.get(1800))} / {pc(mg.get(3600))} | {pc(r.get('matched_mean_60'))} | {f3(r.get('t_vs_matched'))} | {f3(r.get('p_perm'))} | {pc(r.get('mae_mean'))} | {f3(r.get('win_rate_60'))} | {f3(r.get('retrace50_share'))} |")
md += ["", f"All-bars mean GROSS fwd60 in holdout window (any pair/time): {pc(all_bar)}.", "", "## Net view of the flagged set (hypothetical buy-after-flag, 60-min hold) under the cost rows", "| row | round-trip cost | holdout mean net fwd60 | at 2x cost |", "|---|---|---|---|"]
fm = ho.get("mean_gross", {}).get(3600) if ho["n"] > 1 else None
for nm, c in (("Binance.US row (0.70% floor binds; pair spread unmeasured)", floor), ("Coinbase Advanced Intro taker (fees only; spread unmeasured)", 0.018), ("Kraken T1 taker (fees only; spread unmeasured)", 0.016)):
    md.append(f"| {nm} | {100*c:.2f}% | {pc(((1+fm)*(1-c/2)/(1+c/2)-1) if fm is not None else None)} | {pc(((1+fm)*(1-c)/(1+c)-1) if fm is not None else None)} |")
md += ["", "## Pass bar (veto classification) and verdict", f"- holdout declustered flags >= 100: {'MET' if ho['n']>=100 else 'NOT MET (' + str(ho['n']) + ')'}", f"- Welch t < -3 vs matched random (gross): {f3(ho.get('t_vs_matched'))} → {'MET' if ho.get('t_vs_matched', 0) < -3 else 'NOT MET'}", f"- matched permutation p < 0.01: {f3(ho.get('p_perm'))} → {'MET' if ho.get('p_perm', 1) < 0.01 else 'NOT MET'}",
       f"- **Classification verdict: {'PASS' if ho_pass else ('FAIL (insufficient events)' if ho['n'] < 100 else 'FAIL')}** vs the pre-registered bar. Money claim: BLOCKED/provisional (pair spread and slippage not measured; costs shown at fee floors only). Pending Overseer review (not self-approved).", "",
       "Limits: 14 days, one regime, no catalyst filter (news/listing pumps look the same); minutes without trades have no bar; MAE60 uses the next up-to-60 existing bars; retrace share is an outcome, not part of the flag; the research note's pump groups trade mostly sub-$1M-cap Binance/Poloniex coins, which Coinbase mostly does not list."]
open(os.path.join(HERE, "results.md"), "w").write("\n".join(md))
led = [dict(date=now[:16].replace("T", " "), test="Pump-pattern veto (Coinbase 1-min candles)", folder="2026-12-03-pump-pattern-veto-coinbase", data_range=f"{START} to {END} (holdout from {dt.datetime.fromtimestamp(CUT, dt.timezone.utc).strftime('%Y-%m-%d')})", n=f"{len(pairs)} pairs, {NB:,} bars; holdout flags {ho['n']}",
            metrics=f"X={X}, Y={pc(Y)}; holdout mean gross fwd60 {pc(fm)} vs matched {pc(ho.get('matched_mean_60'))}; perm p {f3(ho.get('p_perm'))}; net not measured (pair spread unmeasured)", t_stat=f3(ho.get("t_vs_matched")), verdict=("PASS" if ho_pass else "FAIL") + " vs bar (classification); money provisional - pending Overseer")]
base = make_base("Pump-pattern veto flags (volume spike x jump) vs matched random bars, Coinbase 1-min candles, time split 70/30", "experimental", "backtested", START, END, "Coinbase Exchange spot USD pairs (cost rows Binance.US floor / Coinbase Advanced Intro / Kraken T1, fees-only; pair spread unmeasured)",
                 "binding rule: CEX = max(fees both legs + measured spread + slippage, 0.70% RT) and 2x; pair spread/slippage not measured -> floor/fees-only, provisional", 9, "PASS" if ho_pass else "FAIL", [] if ho_pass else [], classification_verdict=("PASS" if ho_pass else "FAIL"), holdout_pass=bool(ho_pass),
                 cost_passfail=dict(binance_us_floor_rt=floor, binance_us_2x_rt=2 * floor, coinbase_adv_intro_fees_only_rt=0.018, kraken_t1_fees_only_rt=0.016, pair_spread_slippage="not measured"), cost_sensitivity=cr.sensitivity("BTC"), t_stat=ho.get("t_vs_matched"), trade_count=None,
                 rugs_caught=None, good_tokens_wrongly_flagged=None, summary=dict(selected=dict(X=X, Y=Y), holdout=ho, walk_forward=wf, tuning=tune), dsr_pbo_reason="veto study: no strategy return series; n_trials = 9")
if not ho_pass and ho["n"] >= 100: pass
append_results_json(os.path.join(HERE, "results.json"), base, dict(date=now, tune=tune, holdout=ho, walk_forward=wf, ledger=led, rerun="bash run.sh")); print("\n".join(md[8:40]))
