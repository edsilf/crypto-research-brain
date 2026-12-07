"""results.json -> results.md (formatting only)."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = json.loads((HERE / "results.json").read_text())
def f(x, nd=2, pct=False):
    if x is None: return "not measured"
    if isinstance(x, (str, bool)): return str(x)
    return f"{x*100:.1f}%" if pct else (f"{x:,.{nd}f}" if isinstance(x, float) else str(x))
HDR = "| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | one-sided p |\n|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
def line(lbl, s): return f"| {lbl} | {s['trades']} | {f(s['win_rate'], pct=True)} | {f(s['gross_usd'])} | {f(s['net_usd'])} | {f(s['equity_end'])} | {f(s['max_dd_pct'])} | {f(s['sharpe'])} | {f(s['t_stat'])} | {f(s.get('p_one_sided'), 4)} |"
w = R["window"]
md = [f"# {R['headline']}", "", f"**{R['status']}.** Run {R['run_at']}. Plan `{R['plan']['file']}` sha256 {R['plan']['sha256']}.", "",
      f"- Window {w['run_start']} to {w['end_exclusive']} (exclusive). Headline year starts {w['headline_year_start']}. 70/30 split at {w['split_70_30']}; block B (holdout) = {w['block_B']}. $1,000 start. Equity carried continuously from 2025-12-01; the 2026 headline is also rebased to a fresh $1,000 at 2026-01-01; Dec 2025 is its own line.",
      f"- **DISCLOSURE:** {R['disclosure']}", f"- Cost rows: {R['cost_rows']}", f"- n_trials = {R['n_trials']} (Holm across all 6). Options: {R['options']}.", ""]
md += ["## Gate check summary (block B holdout = fresh $1,000 run, pf taker row; mechanical, NOT clean evidence)", "",
       "| variant | block B trades | net $ | t | raw p | **Holm p (6)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |", "|---|---:|---:|---:|---:|---:|---|---|---|---|---|---|"]
for k, V in R["variants"].items():
    b = V["rows"]["pf"]["block_B_fresh_1000"]; g = V["gate_check_block_B"]; c = g["conditions"]
    md.append(f"| {k} | {b['trades']} | {f(b['net_usd'])} | {f(b['t_stat'])} | {f(g['raw_p'], 6)} | {g['holm_adjusted_p']} | {c['n_ge_100']} | {c['t_gt_3']} | {c['net_gt_0']} | {c['holm_p_lt_0_05']} | {c['pf2x_net_gt_0']} | {g['verdict']} |")
md += ["", "No variant passes. V1 and V6 (short-only) are holdout-informed. Holm over the full-window p-values (hindsight context): " + ", ".join(f"{k} {V['holm_adjusted_p_full_window_hindsight']}" for k, V in R["variants"].items()), ""]
for k, V in R["variants"].items():
    md += [f"## {k}: {V['desc']}", (f"**{V['note']}**" if "note" in V else ""), "", f"Chart: charts/{k}.png. Trades CSV (equity_after per trade): outputs/{k}_pf_trades.csv", ""]
    for part, key in (("Full run, continuous book from 2025-12-01", "full_run"), ("Dec 2025 line (continuous book)", "dec2025"), ("2026 headline slice of the continuous book", "headline_2026_continuous")):
        md += [f"### {part}", "", HDR]
        for row in ("pf", "maker", "pf2x", "gross"):
            lbl = {"pf": "pf taker (MAIN)", "maker": "maker 0.80% RT (SENSITIVITY only)", "pf2x": "pf 2x hurdle", "gross": "gross"}[row]
            md.append(line(lbl, V["rows"][row]["continuous_from_dec1"][key]))
        md.append("")
    for part, key in (("2026 headline rebased to fresh $1,000 on 2026-01-01", "headline_2026_rebased_1000"), ("Block A first 70% (fresh $1,000)", "block_A_fresh_1000"), ("**Block B last 30% holdout (fresh $1,000; time split, not clean)**", "block_B_fresh_1000")):
        md += [f"### {part}", "", HDR]
        for row in ("pf", "maker", "pf2x", "gross"):
            lbl = {"pf": "pf taker (MAIN)", "maker": "maker 0.80% RT (SENSITIVITY only)", "pf2x": "pf 2x hurdle", "gross": "gross"}[row]
            md.append(line(lbl, V["rows"][row][key]))
        md.append("")
    pc = V["per_coin_pf"]; md += [f"Per-coin (pf, continuous): top 3 {[(x['coin'], x['trades'], x['net_usd']) for x in pc[:3]]}; bottom 3 {[(x['coin'], x['trades'], x['net_usd']) for x in pc[-3:]]}. Entry skips (pf): {V['rows']['pf']['skips']}.", ""]
md += ["## Charts", "- charts/overlay.png (all variants), charts/<variant>.png", "## Not measured", "- options (Deribit terms); historical Kraken spread/slippage (2026-12-03 snapshot proxy; fee-only lower bound for POL, ATOM, NEAR, SHIB, APT, FIL, ETC, HBAR); short borrow/funding; maker fill rates (the maker row assumes every leg fills as a maker; stops would be taker); DSR/PBO/permutation.", ""]
(HERE / "results.md").write_text("\n".join(md)); print("ok")
