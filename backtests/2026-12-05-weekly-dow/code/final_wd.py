"""WEEKLY-DOW final report (PREREG secs 8-10): merges results-train.json + results-holdout.json, the set-level verdicts, results.json, results.md, regime
split (the Owner’s 12:54 MST standing rule; descriptive only, never changes a verdict) and its chart. Reads saved outputs only; no price is read."""
import sys, json
sys.dont_write_bytecode = True
from pathlib import Path
import numpy as np, pandas as pd
import wd_common as W, wd_pipeline as PP
CHART_DIR = W.BRAIN / "findings" / "market-regimes" / "charts"; CHART_NAME = "2026-12-05-weekly-dow-regimes.png"

def f(x, d=4, pct=False):
    if x is None: return "not measured"
    try:
        if isinstance(x, float) and not np.isfinite(x): return "not measured"
        return f"{x * 100:.{d}f}%" if pct else f"{x:.{d}f}"
    except Exception: return str(x)
def usd(x): return "not measured" if x is None else (f"-${-x:,.2f}" if x < 0 else f"${x:,.2f}")

def chart(tables, groups, path, title):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    regs = W.REGIMES[:3]; fig, axes = plt.subplots(len(groups), 3, figsize=(16, 3.4 * len(groups) + 1.2), squeeze=False)
    for gi, (gname, keys) in enumerate(groups.items()):
        for ax, r in zip(axes[gi], regs):
            y = np.arange(len(keys)); g = [tables[k]["cells"][r].get("mean_gross", np.nan) * 100 for k in keys]; ne = [tables[k]["cells"][r].get("mean_net", np.nan) * 100 for k in keys]
            ax.barh(y - 0.2, g, 0.4, label="before fees (gross)", color="#7fa7d9"); ax.barh(y + 0.2, ne, 0.4, label="after Kraken fees (net)", color="#d97f7f")
            for i, k in enumerate(keys):
                n = tables[k]["cells"][r]["n"]; ax.text(0, i, f" n={n}" + (" (too few)" if n < W.MIN_N else ""), va="center", fontsize=7)
            ax.axvline(0, color="k", lw=0.6); ax.set_yticks(y); ax.set_yticklabels([k.split(":", 1)[1] for k in keys] if r == "Rising" else [""] * len(keys), fontsize=8)
            ax.set_title(f"{r} | {gname}", fontsize=9); ax.set_xlabel("mean return per buy, held to block end (%)", fontsize=8)
    axes[0][0].legend(fontsize=8, loc="lower left"); fig.suptitle(title, fontsize=10); fig.tight_layout(); Path(path).parent.mkdir(parents=True, exist_ok=True); fig.savefig(path, dpi=110); plt.close(fig)

COVERAGE = """| M-0008 item | what it covered (from lookback-2026/dca/engine.py and ten-year/dca/run_dca10.py) |
|---|---|
| named biweekly priors | B1 = every 14 days, Friday 01:00 Denver; B1u = Friday 08:00 UTC; B2 = Monday 00:00 UTC plus Friday 01:00 Denver (two buys per 14 days); C0 = Wednesday 13:00 UTC |
| grid | biweekly K = 1..3 on every weekday Mon..Sun at 00/06/12/18 UTC (84 cells) and monthly day-of-month cells; only ONE pick per (family, K, asset) (the highest Block A net) was evaluated on the holdout |
| so, individually evaluated on the holdout at Denver 01:00 | Friday only (B1). Every other biweekly weekday (Mon, Tue, Wed, Thu, Sat, Sun at 01:00 Denver) was NOT evaluated on its own. This study evaluates all 7 on one clock (Denver 01:00, the clock of M1, M2 and B1) |"""

def table_variants(res, names, title):
    L = [f"**{title}** (Kraken pass/fail row, $1,000 per coin per window; pooled = sum of the coin books)", "",
         "| variant | coins | scheduled | filled | skipped | net $ pooled | return on capital | win rate (buys net > 0) |", "|---|---|---:|---:|---:|---:|---:|---|"]
    for n in names:
        p = res["variants"][n]["pooled"]
        L.append(f"| {n} | {','.join(res['coins'])} | {p['n_scheduled']} | {p['n_filled']} | {p['n_skipped']} | {usd(p['net_usd'])} | {f(p['ret_pct'] / 100 if p['ret_pct'] is not None else None, 2, True)} | {f(p['win_rate_buys'], 1, True)} |")
    return L

def table_coins(res, names):
    L = ["| variant | coin | scheduled | filled | net $ | return | max drawdown | Sharpe (daily x sqrt365) | win rate |", "|---|---|---:|---:|---:|---:|---:|---:|---|"]
    for n in names:
        for c in res["coins"]:
            x = res["variants"][n]["coins"][c]
            if not x.get("n_scheduled"): L.append(f"| {n} | {c} | 0 | not measured | | | | | |"); continue
            L.append(f"| {n} | {c} | {x['n_scheduled']} | {x['n_filled']} | {usd(x['net_usd'])} | {f(x['ret_pct'], 2)}% | {f(x['max_dd_pct'], 2)}% | {f(x['sharpe'], 3)} | {f(x['win_rate_buys'], 1, True)} |")
    return L

def table_vs(res, names, ctrl):
    L = [f"| variant | vs | delta net $ (pooled) | t (month clusters) | months | sign-flip p | bootstrap 95% CI of delta $ | random-weekday p |", "|---|---|---:|---:|---:|---:|---|---:|"]
    for n in names:
        e = res["variants"][n]["vs"].get(ctrl)
        if not e: continue
        pf = e["pf"]; ci = pf.get("ci95_total")
        L.append(f"| {n} | {pf['ctrl']} | {usd(pf.get('total'))} | {f(pf.get('t'), 2)} | {pf['n_months']} | {f(pf.get('p_sign'), 4)} | {('[' + usd(ci[0]) + ', ' + usd(ci[1]) + ']') if ci else 'not measured'} | {f(res['variants'][n].get('p_random_weekday'), 4)} |")
    return L

def table_rows(res, names, ctrl="M1"):
    rows = res["rows"]; L = [f"| variant | " + " | ".join(f"delta vs {ctrl}, {r}" for r in rows) + " |", "|---|" + "---:|" * len(rows)]
    for n in names:
        e = res["variants"][n]["vs"].get(ctrl)
        if not e: continue
        L.append(f"| {n} | " + " | ".join(usd(e[r]["total"]) for r in rows) + " |")
    return L

def regime_md(tabs, title, names):
    L = [f"**{title}** (descriptive only; buys held to block end; cells with n < {W.MIN_N} are marked too few to judge; labels per REGIME-RULE View 1)", "",
         "| variant | regime | n | mean gross | mean net (Kraken) | mean BUS-like (gross - 0.10%) | win rate (net) | judge |", "|---|---|---:|---:|---:|---:|---:|---|"]
    for n in names:
        t = tabs.get(n)
        if not t: continue
        for r in W.REGIMES:
            c = t["cells"][r]
            if c["n"] == 0: continue
            L.append(f"| {n} | {r} | {c['n']} | {f(c.get('mean_gross'), 2, True)} | {f(c.get('mean_net'), 2, True)} | {f(c.get('mean_bus_like'), 2, True)} | {f(c.get('win_rate_net'), 1, True)} | {c['judge']} |")
    return L

def main(BASE, n_cum, meta, tr=None, ho=None, out_dir=None, save_chart=True):
    BASE = Path(BASE); R = Path(out_dir) if out_dir else BASE / "results"
    tr = tr or json.loads((R / "results-train.json").read_text()); ho = ho or json.loads((R / "results-holdout.json").read_text())
    A, B, T, P22 = tr["block_A"], ho["block_B"], ho["ten_year"], tr["pre2022_unseen"]
    verd = {}; sA, sB = A["set"], B["set"]
    for n in W.WEEKLY:
        nA, nB = A["variants"][n]["pooled"]["n_filled"], B["variants"][n]["pooled"]["n_filled"]
        verd[n] = PP.verdict(sA["per"][n], sB["per"][n], nA, nB)
    # biweekly descriptive Holm family (m = 7) on the vs-M1 paired p
    bi = {}
    for blk, res in (("block_A", A), ("block_B", B)):
        pv = [res["variants"][n]["vs"]["M1"]["pf"].get("p_sign") or 1.0 for n in W.BIWEEKLY]; bi[blk] = dict(zip(W.BIWEEKLY, PP.ST.holm(pv, W.M_HOLM)))
    # secondary families (descriptive): weekly vs M2, vs B1, vs same-day biweekly
    sec = {}
    for cn in ("M2", "B1", "SAME"):
        for blk, res in (("block_A", A), ("block_B", B)):
            pv = [res["variants"][n]["vs"][cn]["pf"].get("p_sign") if cn in res["variants"][n]["vs"] else 1.0 for n in W.WEEKLY]
            sec[f"{cn}|{blk}"] = dict(zip(W.WEEKLY, PP.ST.holm([p if p is not None else 1.0 for p in pv], W.M_HOLM)))
    picks = dict(rule_blockA=A["picks"], hindsight_blockB=B["picks"], hindsight_ten_year=T["picks"])
    # regime split from the saved per-buy files
    tabs = {}; pbs = {}
    for blk in ("block_A", "block_B"):
        p = R / f"per-buy-{blk}.csv"
        if p.exists(): pb = pd.read_csv(p); pbs[blk] = pb; tabs[blk] = PP.regime_tables(pb)
    chart_path = None
    if tabs and save_chart:
        t2 = {f"{b}:{n}": tabs[b][n] for b in tabs for n in tabs[b]}
        groups = {}
        for b in ("block_A", "block_B"):
            if b in tabs:
                groups[f"{b} weekly (+M1, M2)"] = [f"{b}:{n}" for n in W.WEEKLY + ("M1", "M2") if n in tabs[b]]
                groups[f"{b} biweekly (+B1)"] = [f"{b}:{n}" for n in W.BIWEEKLY + ("B1",) if n in tabs[b]]
        chart_path = str(CHART_DIR / CHART_NAME) if not out_dir else str(R / CHART_NAME)
        chart(t2, groups, chart_path, "WEEKLY-DOW: mean return per buy by market conditions (Rising / Sideways / Falling), before and after Kraken fees. Descriptive only.")
    out = dict(meta=meta, n_cum=n_cum, verdicts=verd, picks=picks, biweekly_holm_descriptive=bi, secondary_holm_descriptive=sec, regime_split=tabs, chart=chart_path,
               holm_m=W.M_HOLM, label=PP.LABEL, contamination=PP.CONTAM, sol_note=PP.SOL_NOTE)
    PP.jdump(out, R / "results.json")
    L = [f"# WEEKLY-DOW results (BACKTEST ONLY, SCREEN, info-only)", "", f"Label: {PP.LABEL}", f"Contamination: {PP.CONTAM}", f"Data note: {PP.SOL_NOTE}.",
         f"Run meta: PREREG sha {meta.get('prereg_sha')}, CODE-HASHES {str(meta.get('code_hashes_sha'))[:12]}, review prefix {meta.get('review_prefix')}, DSR at N_CUM {n_cum}, Holm m = {W.M_HOLM}.", "",
         "## 1. Verdicts (weekly variants vs M1, pooled over BTC, ETH, SOL; Kraken pass/fail row)", "",
         "| variant | filled buys A / B | t A / B | raw sign-flip p A / B | Holm(7) p A / B | random-weekday p A / B | DSR A / B at N_CUM (gate) | DSR leave-one-out var A / B (descriptive) | failed gates A | failed gates B | verdict |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for n in W.WEEKLY:
        a, b = sA["per"][n], sB["per"][n]; fa = [k for k, v in a["gates"].items() if k != "passed" and not v]; fb = [k for k, v in b["gates"].items() if k != "passed" and not v]
        L.append(f"| {n} | {A['variants'][n]['pooled']['n_filled']} / {B['variants'][n]['pooled']['n_filled']} | {f(a['t'], 2)} / {f(b['t'], 2)} | {f(a['raw_p'], 4)} / {f(b['raw_p'], 4)} | {f(a['holm_p'], 4)} / {f(b['holm_p'], 4)} | "
                 f"{f(A['variants'][n].get('p_random_weekday'), 4)} / {f(B['variants'][n].get('p_random_weekday'), 4)} | {f(a['dsr_cum'].get('dsr'), 4)} / {f(b['dsr_cum'].get('dsr'), 4)} | {f(a['dsr_loo_descriptive'].get('dsr'), 4)} / {f(b['dsr_loo_descriptive'].get('dsr'), 4)} | {', '.join(fa) or 'none'} | {', '.join(fb) or 'none'} | {verd[n]} |")
    L += ["", f"Set statistics: PBO Block A {f(sA['pbo'].get('pbo'), 3)}, Block B {f(sB['pbo'].get('pbo'), 3)} (16-block CSCV over the 7 monthly paired series); var of monthly Sharpe across the 7: A {f(sA['var_sr'], 6)}, B {f(sB['var_sr'], 6)}. "
          f"DSR also at 340 and 352 (the counts the team had seen earlier): see results.json (dsr_340, dsr_352) and at N_SET 7 (dsr_set7); the gate uses N_CUM {n_cum}.",
          "The edge bar (100+ buys, t > 3 in both blocks, Holm m = 7, random-weekday p <= 0.05, DSR >= 0.95, PBO <= 0.5) is the team bar for a SCREEN candidate; a pass is never 'confirmed'.", ""]
    L += ["## 2. Best weekly day and best biweekly day (rule fixed in PREREG sec 7)", "",
          f"- Rule: highest pooled Kraken-pass/fail net $ in Block A (train only; ties go to the earlier weekday). **Best weekly day (Block A rule): {picks['rule_blockA']['weekly']['best']}**; **best biweekly day (Block A rule): {picks['rule_blockA']['biweekly']['best']}**.",
          f"- Their Block B (holdout) rows: {picks['rule_blockA']['weekly']['best']}: net {usd(B['variants'][picks['rule_blockA']['weekly']['best']]['pooled']['net_usd'])}, delta vs M1 {usd(B['variants'][picks['rule_blockA']['weekly']['best']]['vs']['M1']['pf'].get('total'))}; "
          f"{picks['rule_blockA']['biweekly']['best']}: net {usd(B['variants'][picks['rule_blockA']['biweekly']['best']]['pooled']['net_usd'])}, delta vs M1 {usd(B['variants'][picks['rule_blockA']['biweekly']['best']]['vs']['M1']['pf'].get('total'))}.",
          f"- HINDSIGHT (descriptive, in-sample, not a rule): best over the full ten years: weekly {picks['hindsight_ten_year']['weekly']['best']}, biweekly {picks['hindsight_ten_year']['biweekly']['best']}; best in Block B: weekly {picks['hindsight_blockB']['weekly']['best']}, biweekly {picks['hindsight_blockB']['biweekly']['best']}.",
          "- Rankings (pooled net $, Kraken pf): "]
    for lab, pk in (("Block A weekly", picks["rule_blockA"]["weekly"]), ("Block A biweekly", picks["rule_blockA"]["biweekly"]), ("Block B weekly", picks["hindsight_blockB"]["weekly"]), ("Block B biweekly", picks["hindsight_blockB"]["biweekly"]),
                    ("ten-year weekly", picks["hindsight_ten_year"]["weekly"]), ("ten-year biweekly", picks["hindsight_ten_year"]["biweekly"])):
        L.append(f"  - {lab}: " + ", ".join(f"{n} {usd(v)}" for n, v in pk["ranking"]))
    L += ["", "## 3. M-0008 coverage of biweekly weekdays", "", COVERAGE, ""]
    for res, nm in ((A, "Block A (train, fresh $1,000 per coin)"), (B, "Block B (holdout, fresh $1,000 per coin)")):
        L += [f"## 4. {nm}: books", ""] + table_variants(res, W.WEEKLY + W.BIWEEKLY + W.CONTROLS, nm) + [""] + table_coins(res, W.WEEKLY + W.BIWEEKLY + W.CONTROLS) + [""]
        c3 = res["c3"]; L += ["**Buy-and-hold (C3, lump sum at window start, one Kraken pass/fail round trip)**", "", "| coin | net $ | return | max drawdown | Sharpe |", "|---|---:|---:|---:|---:|"]
        for c in res["coins"]:
            x = c3[c]["pf"]; L.append(f"| {c} | {usd(x['net_usd'])} | {f(x['ret_pct'], 2)}% | {f(x['max_dd_pct'], 2)}% | {f(x['sharpe'], 3)} |")
        L += [f"", f"Pooled C3 net $ (pf): {usd(res['c3_pooled_net_pf'])}.", ""]
        rw = res.get("random_weekday")
        if rw: L += [f"Random-weekday control ({rw['draws']} draws; one buy per Denver week on a random weekday): pooled net $ median {usd(rw['median'])}, 5th..95th {usd(rw['p05'])} .. {usd(rw['p95'])}.", ""]
        for cn in ("M1", "M2", "B1", "SAME"):
            L += [f"**Weekly vs {cn if cn != 'SAME' else 'the same weekday biweekly'}, {nm.split(' (')[0]}** (paired monthly differences, pooled)", ""] + table_vs(res, W.WEEKLY, cn) + [""]
        L += [f"**Biweekly vs M1, {nm.split(' (')[0]}** (descriptive; Holm(7) adjusted p in results.json)", ""] + table_vs(res, W.BIWEEKLY, "M1") + [""]
        L += [f"**Cost rows: delta vs M1 by cost row, {nm.split(' (')[0]}** (Kraken pf is the primary; the others are sensitivity and never rescue a failure)", ""] + table_rows(res, W.WEEKLY + W.BIWEEKLY) + [""]
    L += ["## 5. Descriptive windows (fresh $1,000 per coin; never gated)", ""]
    for res, nm in ((T, "ten_year (2017-01-01 .. 2026-12-04, includes the holdout)"), (P22, "pre2022_unseen (2017-01-01 .. 2022-01-01; SOL only from its listing)")):
        L += table_variants(res, W.WEEKLY + W.BIWEEKLY + W.CONTROLS, nm) + [""] + table_vs(res, W.WEEKLY, "M1") + [""]
    L += ["## 6. Market-conditions split (the Owner’s 12:54 MST standing rule; descriptive only; never changes a verdict)", ""]
    for blk, tt in tabs.items(): L += regime_md(tt, f"{blk}", list(W.WEEKLY) + ["M1", "M2"]) + [""] + regime_md(tt, f"{blk} biweekly", list(W.BIWEEKLY) + ["B1"]) + [""]
    L += [f"Chart: {chart_path}" if chart_path else "Chart: not produced", "", "Per-buy output files: results/per-buy-block_A.csv and results/per-buy-block_B.csv (variant, block, coin, entry and exit time, gross, net, BUS-like, regime).", "",
          "## 7. Not measured / limits", "", "- Historical Kraken spreads and fee tiers: not measured (one 2026-12-03 snapshot proxy for all years; Coinbase prices with Kraken costs).", f"- {PP.SOL_NOTE}.",
          "- Skipped buys (missing or zero-volume placeholder 1h bar) leave their cash undeployed (M-0008 rule); counts per variant are in the books tables.", "- Survivorship: BTC, ETH, SOL only, the 2026 survivors.",
          "- Biweekly phase is fixed by each window's first weekday occurrence; the other 14-day phase is not measured.", ""]
    if meta.get("bus") and meta["bus"].get("status") != "measured": L.append(f"- BUS_TT and BUS_TT_2X rows: {meta['bus'].get('status')}")
    (R / "results.md").write_text("\n".join(L)); print("wrote results.json, results.md")
    return out
