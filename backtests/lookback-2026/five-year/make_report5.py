"""results.json -> results.md (formatting only)."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = json.loads((HERE / "results.json").read_text())
def f(x, nd=2, pct=False):
    if x is None: return "not measured"
    if isinstance(x, (str, bool)): return str(x)
    return f"{x*100:.1f}%" if pct else (f"{x:,.{nd}f}" if isinstance(x, float) else str(x))
H1 = "| row | trades | win rate | gross $ | net $ | equity end $ | max DD % | Sharpe | t | p (1-sided) |\n|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
def l1(lbl, s): return f"| {lbl} | {s['trades']} | {f(s['win_rate'], pct=True)} | {f(s['gross_usd'])} | {f(s['net_usd'])} | {f(s['equity_end'])} | {f(s['max_dd_pct'])} | {f(s['sharpe'])} | {f(s['t_stat'])} | {f(s.get('p_one_sided'), 4)} |"
RL = {"pf": "pf taker (MAIN)", "maker": "maker 0.80% RT (SENSITIVITY only)", "pf2x": "pf 2x hurdle", "gross": "gross"}
w = R["window"]
md = [f"# {R['headline']}", "", f"**{R['status']}.** Run {R['run_at']}. Amendment `{R['amendment']['file']}` sha256 {R['amendment']['sha256']}.", "",
 f"- Window {w['run_start']} to {w['end_exclusive']} (exclusive). 70/30 split {w['split_70_30']}: **block A (first 70%, less-contaminated in-sample)** = {w['block_A']}; **block B (last 30%, CONTAMINATED holdout)** = {w['block_B']}.",
 f"- **DISCLOSURE:** {R['disclosure']}", f"- $1,000 start at 2022-01-01 (continuous book). Per-year and block rows are FRESH $1,000 books started at that date (primary, because the S1 books lose most equity within months at Kraken taker cost). Cost rows: {R['cost_rows']}. n_trials {R['n_trials']}; Holm across all 8. Options: {R['options']}.", ""]
md += ["## Gate check (pf row, fresh $1,000 per block; mechanical)", ""]
for blk, ttl in (("block_B_last30", "Block B: 30% holdout, CONTAMINATED by selection (gate family)"), ("block_A_first70", "Block A: first 70%, less-contaminated in-sample block (Holm over its own 8 p-values)")):
    md += [f"### {ttl}", "", "| strategy | trades | win | net $ | t | raw p | **Holm p (8)** | n>=100 | t>3 | net>0 | Holm<0.05 | pf2x net>0 | verdict |", "|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|"]
    for k, V in R["strategies"].items():
        b = V["rows"]["pf"]["fresh_1000"][blk]; g = V["gate_check"][blk]; c = g["conditions"]
        md.append(f"| {k} | {b['trades']} | {f(b['win_rate'], pct=True)} | {f(b['net_usd'])} | {f(b['t_stat'])} | {f(g['raw_p'], 6)} | {g['holm_adjusted_p']} | {c['n_ge_100']} | {c['t_gt_3']} | {c['net_gt_0']} | {c['holm_p_lt_0_05']} | {c['pf2x_net_gt_0']} | {g['verdict']} |")
    md.append("")
md += ["Holm over full-window p-values (context only): " + ", ".join(f"{k} {V['holm_adjusted_p_full_window_context']}" for k, V in R["strategies"].items()), ""]
md += ["## Five-year headline (continuous book from $1,000 on 2022-01-01)", ""]
for k, V in R["strategies"].items():
    md += [f"### {k}: {V['desc']}", (f"**{V['note']}**" if "note" in V else ""), "", H1]
    for row in ("pf", "maker", "pf2x", "gross"): md.append(l1(RL[row], V["rows"][row]["continuous_slices"]["full_run"]))
    md.append("")
md += ["## 2026-only slice (fresh $1,000 at 2026-01-01 through the latest day)", "", H1.replace("| row |", "| strategy / row |")]
for k, V in R["strategies"].items():
    for row in ("pf", "maker", "gross"): md.append(l1(f"{k} / {RL[row]}", V["rows"][row]["fresh_1000"]["fresh_y2026"]))
md += ["", "## Per-year table (each year a fresh $1,000 book; net after Kraken taker fees = pf)", "", "| strategy | year | trades | win rate | pf net $ | pf end equity $ | pf max DD % | pf Sharpe | maker net $ (SENSITIVITY) | gross $ |", "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
for k, V in R["strategies"].items():
    for y in ("2022", "2023", "2024", "2025", "2026"):
        p = V["rows"]["pf"]["fresh_1000"]["fresh_y" + y]; m = V["rows"]["maker"]["fresh_1000"]["fresh_y" + y]; g = V["rows"]["gross"]["fresh_1000"]["fresh_y" + y]
        md.append(f"| {k} | {y}{' (to date)' if y == '2026' else ''} | {p['trades']} | {f(p['win_rate'], pct=True)} | {f(p['net_usd'])} | {f(p['equity_end'])} | {f(p['max_dd_pct'])} | {f(p['sharpe'])} | {f(m['net_usd'])} | {f(g['net_usd'])} |")
md += ["", "## Blocks (fresh $1,000)", "", H1.replace("| row |", "| strategy / block / row |")]
for k, V in R["strategies"].items():
    for blk, tag in (("block_A_first70", "A"), ("block_B_last30", "B contaminated")):
        for row in ("pf", "maker", "pf2x"): md.append(l1(f"{k} / {tag} / {RL[row]}", V["rows"][row]["fresh_1000"][blk]))
s1 = R["strategies"]["S1_combined"]
md += ["", "## S1 combined: long vs short trades (pf, continuous book; trade-level split)", "", "| side | slice | trades | win rate | gross $ | net $ | t |", "|---|---|---:|---:|---:|---:|---:|"]
for side in ("long", "short"):
    for sl in ("full_run", "y2022", "y2023", "y2024", "y2025", "y2026", "block_A_first70", "block_B_last30"):
        s = s1[f"{side}_trades_of_combined_pf"][sl]; md.append(f"| {side} | {sl} | {s['trades']} | {f(s['win_rate'], pct=True)} | {f(s['gross_usd'])} | {f(s['net_usd'])} | {f(s['t_stat'])} |")
md += ["", "## Per-coin (pf, continuous book): top 3 and bottom 3 by net $", ""]
for k in ("S1_combined", "S2_J1K1_stop2ATR"):
    pc = R["strategies"][k]["per_coin_pf"]; md.append(f"- {k}: top {[(x['coin'], x['trades'], x['net_usd']) for x in pc[:3]]}; bottom {[(x['coin'], x['trades'], x['net_usd']) for x in pc[-3:]]}")
md += ["", "## Coin first dates (Coinbase USD; coins enter when history starts)", "", "A first daily date of 2020-10-01 is the start of the fetched window (the coin listed earlier; archive start dates are in raw/history/README.md), not its listing date. Hourly rows are contiguous from the first hourly bar (no missing hours).", "", "| coin | first daily bar (UTC) | daily rows | first hourly bar used (UTC) | hourly rows |", "|---|---|---:|---|---:|"]
for c in (R["coin_first_dates"] or []): md.append(f"| {c['coin']} | {c['first_daily_utc']} | {c['daily_rows']} | {c['first_hourly_utc']} | {c['hourly_rows']} |")
md += ["", "## Not measured / caveats", "- Options (Deribit terms). Historical Kraken spreads and fee tiers (2026-12-03 snapshot proxy for all years; fee-only lower bound for POL, ATOM, NEAR, SHIB, APT, FIL, ETC, HBAR). Short borrow/funding. Maker fill rates (maker row assumes every leg fills as maker).",
       "- Survivorship: universe is a frozen 2026 snapshot (MATIC and other delisted coins absent). Coinbase hours with no trades are not filled; S1 needs 300 contiguous bars. S2 needs >=10 eligible names with 365 daily bars (early 2022 uses fewer coins).",
       "- DSR/PBO/permutation not computed (descriptive).", "", "## Charts", "- charts/overlay.png; charts/<strategy>.png", ""]
(HERE / "results.md").write_text("\n".join(md)); print("ok")
