"""WINTER-2 final step (PREREG secs 3f, 7, 9): verdicts from results-train.json + results-holdout.json (no re-run of either block), baselines,
descriptive windows and the anchored-Fibonacci descriptive table -> results.json, results.md. Called only by run_w2.py final (guarded)."""
import json, time, calendar
from pathlib import Path
import numpy as np, pandas as pd
import wc_common as W, w2_signals as G, w2_pipeline as PP, w2_dca as D
C, E = W.C, W.E
S2022 = 1641020400; S2026 = 1767250800
HALVINGS = {"2016-07-09": calendar.timegm((2016, 7, 9, 0, 0, 0)), "2020-05-11": calendar.timegm((2020, 5, 11, 0, 0, 0)), "2024-04-20": calendar.timegm((2024, 4, 20, 0, 0, 0))}
FIB_DAYS = (21, 34, 55, 89, 144, 233, 377); FWD = 21

def anchored_fib(mkt):
    """DESCRIPTIVE ONLY: BTC log return from the daily close of anchor + F to the close 21 days later; reference = all 21-day BTC log returns."""
    d = mkt.native("BTC", "1d"); c = d.c; out = dict(note="descriptive only: no p-value, no gate, no Holm, no DSR", rows=[])
    for name, a in HALVINGS.items():
        for F in FIB_DAYS:
            t0 = a + F * 86400; t1 = t0 + FWD * 86400
            if t1 + 86400 > C.END_EXCL or t0 not in c.index or t1 not in c.index or np.isnan(c[t0]) or np.isnan(c[t1]):
                out["rows"].append(dict(anchor=name, F=F, fwd21_logret="not measured")); continue
            out["rows"].append(dict(anchor=name, F=F, day=str(pd.Timestamp(t0, unit="s", tz="UTC").date()), fwd21_logret=float(np.log(c[t1] / c[t0]))))
    w = c[(c.index >= C.WINDOW_START - 86400) & (c.index + 86400 <= C.END_EXCL)].dropna(); lr = np.log(w.shift(-FWD) / w).dropna()
    out["reference_all_21d"] = dict(n=int(len(lr)), mean=float(lr.mean()), q10=float(lr.quantile(0.1)), median=float(lr.median()), q90=float(lr.quantile(0.9)))
    return out

def window_books(mkt, name, cost):
    sigs = G.signals_for(mkt, name); out = {}
    for w, lo in (("full_10y", C.WINDOW_START), ("2022_2027", S2022), ("2026_only", S2026)):
        o = {}
        for row in PP.rows_for(cost):
            R = E.run_book(mkt, PP.in_block(sigs, lo, C.END_EXCL), lo, C.END_EXCL, row, cost); d = R.scored()
            o[row] = dict(net_usd=float(R.final_equity - E.BANK), n=int(len(d)), win=float((d.net > 0).mean()) if len(d) else None, max_dd=PP.max_dd(R), open_at_end=len(R.open_at_end))
        out[w] = o
    return out

# ---------------- AMENDMENT 1: market-conditions split (descriptive; never changes a verdict) ----------------
def regime_split(BASE, chart_dir):
    import w2_regime as RG
    tabs = {}; per_block = {}
    for n in G.VARIANTS:
        parts = [pd.read_csv(BASE / "results" / n / f"per-trade-{b}.csv") for b in ("train", "holdout") if (BASE / "results" / n / f"per-trade-{b}.csv").exists()]
        pt = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=["scored", "regime", "gross_ret", "net_ret", "bus_like_ret"])
        comp = n in G.TRADE_VARIANTS
        tabs[n] = RG.split(pt, compound=comp)
        per_block[n] = {b: RG.split(pt[pt.block == b], compound=comp) for b in ("train", "holdout")} if len(pt) else {}
    path = None
    if chart_dir is not None:
        path = RG.chart(tabs, Path(chart_dir) / "winter-2_regime_split.png", "WINTER-2: mean return per trade / DCA buy by market condition (own coin, trailing 90 d, +-15%), train + holdout, before and after Kraken fees. Descriptive only.",
                        groups={"DCA buys (held to block-end sale)": [n for n in G.DCA_VARIANTS], "trading variants": [n for n in G.TRADE_VARIANTS]})
    return dict(rule="findings/market-regimes/REGIME-RULE.md (View 1)", note="descriptive only; never changes a verdict; DCA rows: buy held to block-end liquidation", chart=path, all_blocks=tabs, per_block=per_block)

def regime_md(rs):
    L = ["## Market conditions (Rising / Sideways / Falling), DESCRIPTIVE ONLY", "",
         "Rule: findings/market-regimes/REGIME-RULE.md View 1 (own coin, close(D-1)/close(D-91) - 1, +-15%). Train + holdout together; per-block tables are in results.json. Never changes a verdict. "
         "Trading: mean return per trade on its own size. DCA: each buy held to the block-end sale (gross / after Kraken fees). Cells under 30 trades: too few to judge." + (f" Chart: {rs['chart']}" if rs.get("chart") else ""), "",
         "| variant | Rising n | Rising gross | Rising net | Sideways n | Sideways gross | Sideways net | Falling n | Falling gross | Falling net | Unlabeled n | sums to total |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for n, t in rs["all_blocks"].items():
        c = t["cells"]; cell = lambda r, k: f(c[r].get(k), 4) if c[r]["n"] >= 30 else ("too few to judge" if c[r]["n"] else "-")
        L.append(f"| {n} | {c['Rising']['n']} | {cell('Rising', 'mean_gross')} | {cell('Rising', 'mean_net')} | {c['Sideways']['n']} | {cell('Sideways', 'mean_gross')} | {cell('Sideways', 'mean_net')} | "
                 f"{c['Falling']['n']} | {cell('Falling', 'mean_gross')} | {cell('Falling', 'mean_net')} | {c['Unlabeled']['n']} | {t['buckets_sum_to_total']} |")
    return L

def f(x, nd=4):
    if x is None: return "not measured"
    if isinstance(x, str): return x
    return f"{x:.{nd}f}"

def main(BASE, ch, prereg_sha, bus, info, n_cum, chart_dir=None):
    tr = json.loads((BASE / "results-train.json").read_text()); ho = json.loads((BASE / "results-holdout.json").read_text())
    mkt = E.Market.from_snapshot(); cost = W.WCCost.build(bus)
    appx = json.loads((BASE / "APPENDIX-A-counts.json").read_text()) if (BASE / "APPENDIX-A-counts.json").exists() else {}
    out = dict(prereg_sha=prereg_sha, code_hashes_sha=ch, n_cum=max(n_cum, PP.N_CUM_MIN), binance_us=info, made=time.strftime("%Y-%m-%d %H:%M %Z"), variants={})
    for n in G.VARIANTS:
        a, b = tr["variants"][n], ho["variants"][n]; sa, sb = tr["set"]["per"].get(n), ho["set"]["per"].get(n)
        nA, nB = PP._n(a), PP._n(b)
        v = PP.verdict(sa, sb, nA, nB, n)
        rec = dict(verdict=v, label=PP.LABEL[n], power=appx.get(n, {}).get("flag", "not measured"), train=dict(n=nA, mean=PP._mean(a), t=PP._t(a), gates=sa), holdout=dict(n=nB, mean=PP._mean(b), t=PP._t(b), gates=sb))
        if n in G.TRADE_VARIANTS: rec["windows"] = window_books(mkt, n, cost)
        out["variants"][n] = rec
    out["buy_hold"] = {blk: PP.buy_hold(mkt, cost, *E.block_bounds(blk)) for blk in ("train", "holdout")}
    out["anchored_fib_descriptive"] = anchored_fib(mkt)
    out["regime_split"] = regime_split(BASE, chart_dir)
    (BASE / "results.json").write_text(json.dumps(out, indent=1, default=str))
    L = ["# WINTER-2 results (BACKTEST ONLY)", "", f"PREREG {prereg_sha}; CODE-HASHES {ch}; DSR at N = {out['n_cum']} (raise-only); Holm m = {PP.M_HOLM}. Labels: SCREEN. {PP.SURV}. {PP.MIXED_A}. {PP.SPLIT_NOTE} {PP.DCA_BLOCK_NOTE}", "",
         "| variant | power (App. A) | Block A n | A mean | A t | B n | B mean | B t | verdict |", "|---|---|---|---|---|---|---|---|---|"]
    for n, r in out["variants"].items():
        L.append(f"| {n} | {r['power']} | {r['train']['n']} | {f(r['train']['mean'], 5)} | {f(r['train']['t'], 2)} | {r['holdout']['n']} | {f(r['holdout']['mean'], 5)} | {f(r['holdout']['t'], 2)} | {r['verdict']} |")
    L += ["", "DCA rows: unit = paired buy vs M1, mean = mean ln(P_M1 / P_X), t = month-cluster t; cost-invariant. Trading rows: mean net return on equity per trade on the Kraken pass/fail row, 14-day (1d) / 7-day (4h) cluster t.",
          "", "## Gates per block", ""]
    for n, r in out["variants"].items():
        for blk in ("train", "holdout"):
            g = r[blk]["gates"]
            if g: L.append(f"- {n} {blk}: " + ", ".join(f"{k}={v}" for k, v in g["gates"].items()) + f"; Holm p {f(g['holm_p'])}; DSR(N) {f(g['dsr_cum'].get('dsr'))}; notes: {'; '.join(g['notes']) or 'none'}")
    for blk, rr in (("train", tr), ("holdout", ho)):
        L += ["", f"## {blk}: trade-level detail (pass/fail row), controls and books", ""]
        for n in G.VARIANTS:
            v = rr["variants"][n]
            if "stats" in v:
                s = v["stats"]; bk = v["book"].get("pf", {})
                L.append(f"- {n}: pairs {s['n']}, share g>0 {f(s['win'])}, mean g {f(s['mean'], 5)}, median g {f(s['median'], 5)}, t {f(s['t'], 2)} ({s['n_clusters']} months), dropped {s['dropped']}; controls p {v['ctrl_ps']}; "
                         f"book X ret on invested {f(bk.get('X', {}).get('ret_on_invested'))} vs M1 {f(bk.get('M1', {}).get('ret_on_invested'))} (delta {f(bk.get('delta_ret_on_invested'))}), X max DD {f(bk.get('X', {}).get('max_dd'))}; BTC/ETH/SOL pairs {v['BTC_ETH_SOL']['n']} mean g {f(v['BTC_ETH_SOL']['mean'], 5)}")
            else:
                p = v["rows"]["pf"]; bk = v["book"]["pf"]
                L.append(f"- {n}: trades {p['n']}, win {f(p.get('win'))}, mean {f(p['mean'], 5)}, t {f(p['t'], 2)} ({p['n_clusters']} clusters), total return {f(bk['total_return'])}, max DD {f(bk['max_dd'])}, Sharpe x sqrt(365) {f(v.get('sharpe_ann365_pf'), 2)}; "
                         f"2x mean {f(v['rows']['pf2x']['mean'], 5)}; controls p {v['ctrl_ps']}; skips {v['skips']}; {v['rr_note']}")
    L += ["", "## Buy-and-hold baselines (one pass/fail round trip)", "", "```", json.dumps(out["buy_hold"], indent=1), "```",
          ""] + regime_md(out["regime_split"]) + ["", "## Anchored Fibonacci day counts (DESCRIPTIVE ONLY)", "", "```", json.dumps(out["anchored_fib_descriptive"], indent=1), "```", ""]
    (BASE / "results.md").write_text("\n".join(L)); print("wrote results.json, results.md")
