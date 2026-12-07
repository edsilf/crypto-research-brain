"""four-mood: reads the saved results-train/ and results-holdout/ JSON (written by the locked run_fourmood.py) and writes results.md.
No strategy is re-run and no price data is read. Report-only; numbers are copied from the JSON, rounded for display only."""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
def f(x, d=2, pct=False):
    if x is None: return "not measured"
    return f"{x*100:.{d}f}%" if pct else f"{x:.{d}f}"
def load(blk):
    agg = json.load(open(R / f"results-{blk}.json")); res = {}
    for p in (R / f"results-{blk}").glob("*.json"):
        d = json.load(open(p)); res[d["member"]] = d
    return agg, res
def short(v):
    if v.startswith("FAIL"): return "FAIL " + v[v.index("("):]
    return v if len(v) < 60 else v[:57] + "..."
L = ["# four-mood results (BACKTEST ONLY), team-limit book vs 'source as written, not team limits'", ""]
tr_agg, tr = load("train"); ho_agg, ho = load("holdout"); T = tr_agg["aggregate"]; H = ho_agg["aggregate"]
fam = list(T["members"])
LAB = tr_agg["labels"]
L += ["Run 2026-12-05 11:45-11:48 MST by the Crypto Backtester executor through the guard (review sha prefix 372c1fd4; CODE LOCK v3 27cb20c9; Amendment 4 d1e2e546). "
      "Train (Block A, 2017-01-01 to 2024-01-01 17:00 UTC) ran first; holdout (Block B, to 2026-12-04 00:00 MST) ran once.", "",
      "**Disclosures on every line below:** " + " | ".join(f"{k}: {v}" for k, v in LAB.items()), "",
      "Verdict wording: SCREEN PASS (viewed window, Coinbase prices / Kraken-cost proxy), FAIL (gates that failed), or INSUFFICIENT SAMPLE (fewer than 100 trades, G1). Nothing is called confirmed. "
      "Primary cost row KRK_PF (Kraken fees + measured Kraken spread proxy, 0.70% floor); BUS rows are sensitivity only.", "",
      f"Holm m = {T['m']}. DSR is shown at n_trials = {T['n_trials']} and at the cumulative count {T['n_trials_cum_gate']} (floor 314 = highest on PREREG-LOG, raised to 314 - 25 + {T['effective_trials']} effective configs evaluated; no --cum-trials was needed because the log's highest count is 314).", ""]
npass = [m for m in fam if T["members"][m]["verdict"].startswith("SCREEN PASS")]
L += ["## In plain words", "",
      f"- **Train:** {len(npass)} of 25 members passed. Members with 100+ train trades: {sum(tr[m]['rows']['KRK_PF']['trades']>=100 for m in fam)}. Members with mean net per trade above zero on KRK_PF: {sum((tr[m]['rows']['KRK_PF']['primary_mean'] or 0)>0 for m in fam)}. Members that cleared the t > 3 screen: {sum(tr[m]['screen_pass'] for m in fam)}.",
      f"- **Holdout (information only, the train survivor list was empty so no holdout control was computed):** {sum((ho[m]['rows']['KRK_PF']['primary_mean'] or 0)>0 for m in fam)} of 25 had mean net above zero on KRK_PF; {len(npass)} SCREEN PASS.",
      "- **Team-limit book (scored) vs source as written (descriptive):** the team-limit book uses a 2% daily stop, 0.5% risk per trade sized from the stop, and skips RANGING entries below R:R 1.5. The source-as-written book uses the prompt's own rules: 3% daily kill, full equity per unit, no R:R check. See the side-by-side tables. It has no gate, no p-value, no Holm slot and is not in m; it never rescues a FAIL.", ""]
def main_table(blk, agg, res, title):
    A = agg["aggregate"]
    L.extend([f"## {title}: team-limit book (scored), row KRK_PF", "",
      "| member | verdict | trades | win rate | total return | max DD | Sharpe | t_gate | B&H return / Sharpe | Holm p | DSR@25 | DSR@cum | days loss>=2% | controls p_rand / p_shuf |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"])
    for m in fam:
        r = res[m]; st = r["rows"]["KRK_PF"]; x = A["members"][m]; c = r["controls"]; bh = st["bh"]
        ctl = f"{f(c['p_rand'],3)} / {f(c['p_shuf'],3)}" if "p_rand" in c else c.get("note", "n/a")
        if "p_rand" not in c: ctl = ("not computed: NON-COMPLIANT" if "NON-COMPLIANT" in c.get("note", "") else "not computed (" + ("screen failed" if blk == "train" else "not a train survivor") + ")")
        tot = st["total_return_pct"] if st.get("total_return_pct") is not None else None
        tt = st["primary_t"]
        L.append(f"| {m} | {short(x['verdict']) if st['trades']>=100 or 'RF-HOLD' in m else 'INSUFFICIENT SAMPLE (n<100)'} | {st['trades']} | {f(st['win_rate'],1,True)} | {f(tot/100 if tot is not None else None,1,True)} | {f(st['max_dd_pct']/100 if st['max_dd_pct'] is not None else None,1,True)} | {f(st['sharpe'])} | {f(tt)} | {f(bh['total_return_pct']/100,0,True)} / {f(bh['sharpe'])} | {f(x['holm_p'],3)} | {x['dsr']:.2e} | {x['dsr_cum']:.2e} | {r['report']['loss_days_2pct']} | {ctl} |" if x['dsr'] is not None else
                 f"| {m} | {short(x['verdict'])} | {st['trades']} | {f(st['win_rate'],1,True)} | not measured | not measured | not measured | {f(tt)} | n/a | {f(x['holm_p'],3)} | not measured | not measured | {r['report']['loss_days_2pct']} | {ctl} |")
    L.append("")
    L.append(f"Labels: RF-HOLD rows = 'NON-COMPLIANT SCREEN (no stop, no 2% daily stop, no 0.5% sizing)' (info-only, Holm p = 1 forced, never a paper candidate on this prereg). FM-CALM, FM-NERV, S2+RF and the CALM/NERVOUS legs of FM-FULL = 'R:R NOT ENFORCED AT ENTRY (trailing exit, no target); no path to paper without a new prereg that adds an entry-time R:R rule'. The total return of RF-HOLD rows is the equity change of the exposure book. Gate letters: G1 n>=100, G2 mean and total net>0, G3 t>3, G4 Holm p<0.05, G5 Sharpe beats B&H, G6 survives 2x fees with a one-bar delay, G7 plateau, G8 walk-forward, G9 DSR>=0.95 at both counts, G10 PBO<0.5. G7-G10 are not computed for members that fail the screen, so they show as failed.")
    L.append("")
    L.extend([f"### {title}: cost rows (Kraken primary, BUS sensitivity): mean net per trade / total net USD / t_gate", "",
      "| member | KRK_PF | KRK_PF_2X_D1 | BUS_TT (sens.) | BUS_TT_2X (sens.) | KRK_MAKER (sens.) | GROSS |", "|---|---|---|---|---|---|---|"])
    for m in fam:
        rows = res[m]["rows"]; cell = lambda k: f"{f(rows[k]['primary_mean'],4)} / {f(rows[k]['total_net_usd'],1)} / {f(rows[k]['primary_t'])}"
        L.append(f"| {m} | {cell('KRK_PF')} | {cell('KRK_PF_2X_D1')} | {cell('BUS_TT')} | {cell('BUS_TT_2X')} | {cell('KRK_MAKER')} | {cell('GROSS')} |")
    L.append("")
for blk, agg, res, title in (("train", tr_agg, tr, "TRAIN (Block A)"), ("holdout", ho_agg, ho, "HOLDOUT (Block B, INFORMATION-ONLY, run once)")):
    main_table(blk, agg, res, title)
    L += [f"### {title}: S1+RF long and short separately (KRK_PF; short side has no borrow/funding cost and cannot be done on US spot)", "",
          "| member | long n | long mean net | long total net USD | short n | short mean net | short total net USD | label |", "|---|---|---|---|---|---|---|---|"]
    for m in fam:
        if m.startswith("S1+RF"):
            s = res[m]["report"]["side_split"]; Lg, Sh = s["long"], s["short"]
            L.append(f"| {m} | {Lg['n']} | {f(Lg['mean_net_ret'],4)} | {f(Lg['total_net_usd'],1)} | {Sh['n']} | {f(Sh['mean_net_ret'],4)} | {f(Sh['total_net_usd'],1)} | {res[m]['report']['s1_label'] or 'long side net-positive'} |")
    L += ["", f"### {title}: RF-HOLD (NON-COMPLIANT SCREEN) worst segment, 1st-percentile segment, max drawdown", "", "| member | segments | worst segment | 1st pct segment | max DD |", "|---|---|---|---|---|"]
    for m in fam:
        if m.startswith("RF-HOLD"):
            e = res[m]["report"]["rf_extremes"]; L.append(f"| {m} | {e['n_segments']} | {f(e['worst_segment_ret'],2,True)} | {f(e['p01_segment_ret'],2,True)} | {f(e['max_dd_pct']/100,1,True)} |")
    L += ["", f"### {title}: entry risk (0.5% sizing) and R-multiples, FM variants (KRK_PF)", "",
          "| member | median risk | max risk | share cut by cap | share below 1 unit | sub | n | mean win R | mean loss R | payoff | exit shares | median cost in R |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in fam:
        if m.split("|")[0].startswith("FM-"):
            rp = res[m]["report"]; er = rp["entry_risk"]
            for sub, x in rp["r_multiples"].items():
                L.append(f"| {m} | {f(er['median_risk_pct']/100 if er['median_risk_pct'] is not None else None,3,True)} | {f(er['max_risk_pct']/100 if er['max_risk_pct'] is not None else None,3,True)} | {f(er['share_cut_by_risk_cap'],3)} | {f(er['share_below_1_unit'],3)} | {sub} | {x['n']} | {f(x['mean_win_R'])} | {f(x['mean_loss_R'])} | {f(x['payoff_ratio'])} | {', '.join(f'{k} {v:.2f}' for k,v in x['exit_share'].items())} | {f(x['median_cost_in_R'])} |")
    L.append("")
    L += [f"## {title}: team-limit book vs 'source as written, not team limits' (FM variants, row KRK_PF), side by side", "",
          "In plain words: the left block is the scored team-limit book (2% daily stop, 0.5% risk per trade, RANGING skipped under R:R 1.5). The right block is the same entries under the prompt's own rules (3% daily kill, full equity per unit, no R:R check). The right block is descriptive only: no gate, no Holm slot, not in m.", "",
          "| member | team limit: n | win | total return | max DD | Sharpe | t | days loss>=2% | source as written, not team limits: n | win | total return | max DD | Sharpe | t | days loss>=2% | max entry risk |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in fam:
        sw = res[m]["report"].get("source_as_written")
        if not sw: continue
        a = res[m]["rows"]["KRK_PF"]; w = sw["rows"]["KRK_PF"]; pc = lambda v: f(v/100 if v is not None else None, 1, True)
        L.append(f"| {m} | {a['trades']} | {f(a['win_rate'],1,True)} | {pc(a['total_return_pct'])} | {pc(a['max_dd_pct'])} | {f(a['sharpe'])} | {f(a['primary_t'])} | {res[m]['report']['loss_days_2pct']} | {w['trades']} | {f(w['win_rate'],1,True)} | {pc(w['total_return_pct'])} | {pc(w['max_dd_pct'])} | {f(w['sharpe'])} | {f(w['t_gate'])} | {w['loss_days_2pct']} | {f(w['entry_risk']['max_risk_pct']/100,2,True)} |")
    L.append("")
Hs = ho_agg["slices"]
L += ["## Descriptive full-window slices (holdout mode, no p-value, no gate): FM and S1/S2 members, KRK_PF total net USD (n trades)", "",
      "| member | 10y | 2022-2027 | 2026 |", "|---|---|---|---|"]
for m in fam:
    s = Hs[m]["KRK_PF"]; L.append(f"| {m} | " + " | ".join(f"{f(s[k]['total_net_usd'],1)} ({s[k]['trades']})" for k in ("10y", "2022_2027", "2026")) + " |")
L += ["", "## Files", "results-train.json / results-train.md and results-holdout.json / results-holdout.md are the locked driver's own outputs (unrounded, every verdict line with all labels). Per-member JSON is in results-train/ and results-holdout/. This file is generated by report/make_results_md.py from those JSONs. Logs: logs/run-train.out, logs/run-holdout.out.", ""]
(R / "results.md").write_text("\n".join(L))
print("written", len(L), "lines")
