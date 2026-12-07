"""results.json -> results.md (no computation beyond formatting)."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = json.loads((HERE / "results.json").read_text())
def f(x, nd=2, pct=False):
    if x is None: return "not measured"
    if isinstance(x, str): return x
    if isinstance(x, bool): return str(x)
    return f"{x*100:.1f}%" if pct else (f"{x:,.{nd}f}" if isinstance(x, float) else str(x))
COLS = ["trades", "win_rate", "gross_usd", "fees_usd", "net_usd", "equity_start", "equity_end", "equity_change_pct", "max_dd_pct", "sharpe", "t_stat"]
HDR = "| line | trades | win rate | gross $ | fees $ | net $ | equity start $ | equity end $ | equity chg % | max DD % | Sharpe | t (per-trade net) |\n|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
def row(lbl, s): return "| " + lbl + " | " + " | ".join(f(s.get(c), pct=(c == "win_rate")) for c in COLS) + " |"
LBL = {"dec2025": "Dec 2025 (2025-12-01..12-31, separate line; continuous book)",
       "headline_2026_continuous": "**Headline 2026** (2026-01-01..latest; continuous book carried from Dec 1)",
       "full_run": "Full run (2025-12-01..latest; continuous)", "block_A_first70": "Block A first 70% (slice of continuous)",
       "block_B_last30_holdout": "Block B last 30% holdout (slice of continuous)"}
w = R["window"]
md = [f"# {R['headline']}", "", f"**Status: {R['status']}.** Run at {R['run_at']}. {R['gate_status']}", "",
      f"- Run window: {w['run_start']} to {w['end_exclusive']} (exclusive; data through Dec 3, 2026). Headline year starts {w['headline_year_start']}, cap {w['cap']}.",
      f"- 70/30 split over the full run window at **{w['split_70_30']}**: block A = {w['block_A']}; block B (holdout) = {w['block_B_holdout']}. Registered rules used unchanged on both blocks (no tuning), so block B is a time-split report, not a tuning holdout.",
      f"- Start equity **${R['start_equity_usd']:,.0f}** on 2025-12-01 (continuous book). The headline year is also shown **rebased to $1,000 at 2026-01-01** (a fresh book; Dec 2025 bars used only for indicator warm-up). Fresh $1,000 books are also run inside each block.",
      f"- Costs: {R['costs']['formula']} (rule {R['costs']['rule']}, sha {R['costs']['sha256'][:8]}…{R['costs']['sha256'][-4:]}). Coins without a Kraken measurement are fee-only (lower bound): " + ", ".join(k for k, v in R['costs']['per_coin'].items() if "NOT MEASURED" in v) + ".",
      f"- Risk: {R['risk']}. Shorts are paper shorts, no borrow/funding modelled.",
      f"- R1 paused intervals: {R['r1_gaps']['note']}",
      f"- Options: **{R['options']['status']}**: {R['options']['reason']}.",
      "- Sharpe = mean daily simple equity return / sample SD x sqrt(365), rf 0. t = mean / SE of per-trade net return on equity at entry. 'fees $' = gross − net (all modelled costs).", ""]
for sk, S in R["strategies"].items():
    md += [f"## {sk}: {S['name']}", f"Coins with data: {len(S['coins_with_data'])} ({', '.join(S['coins_with_data'])}).", ""]
    for bn, bk in S["books"].items():
        for rw, e in bk.items():
            md += [f"### {bn} — cost row `{rw}`" + (" (headline net)" if rw == "pf" else " (gross, no costs)" if rw == "gross" else " (2x hurdle)"), "", HDR]
            for p, s in e["continuous_from_dec1"].items(): md.append(row(LBL[p], s))
            if "headline_2026_rebased_1000" in e: md.append(row("**Headline 2026 rebased: fresh $1,000 at 2026-01-01**", e["headline_2026_rebased_1000"]))
            if "block_A_fresh_1000" in e: md.append(row("Block A fresh $1,000", e["block_A_fresh_1000"]))
            if "block_B_fresh_1000" in e: md.append(row("**Block B holdout fresh $1,000**", e["block_B_fresh_1000"]))
            md.append(f"\nOpen at end: {e['open_at_end']} (unrealized ${e['open_unrealized_usd']:,.2f}, not in trade stats). Entry skips: {e['skips']}." + (f" Weeks ranked {e['weeks_ranked']}, traded {e['weeks_traded']}." if "weeks_ranked" in e else ""))
            for sp in ("long_trades_of_combined", "short_trades_of_combined"):
                if sp in e:
                    md += ["", f"Split of the combined `pf` book: **{sp.split('_')[0]} trades only**", "", HDR]
                    for p, s in e[sp].items(): md.append(row(LBL[p], s))
            md.append("")
    pc = S.get("per_coin_pf_combined") or S.get("per_coin_pf")
    md += ["### Per-coin (continuous book, `pf` row; sorted by net $)", "", "| coin | in fleet-19 | trades | win rate | gross $ | net $ | long n / net $ | short n / net $ | Dec 2025 n / net $ | 2026 n / net $ | cost basis |", "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for x in pc:
        md.append(f"| {x['coin']} | {x['in_fleet19']} | {x['trades']} | {f(x['win_rate'], pct=True)} | {x['gross_usd']:,.2f} | {x['net_usd']:,.2f} | {x['long_n']} / {x['long_net']:,.2f} | {x['short_n']} / {x['short_net']:,.2f} | {x['dec2025_n']} / {x['dec2025_net']:,.2f} | {x['y2026_n']} / {x['y2026_net']:,.2f} | {x['cost_basis']} |")
    missing = [c for c in S["coins_with_data"] if c not in {x["coin"] for x in pc}]
    md += ["", f"Coins with no closed trade in this book: {', '.join(missing) or 'none'}.", ""]
md += ["## Reading notes and not-measured items",
       "- S1 under Kraken pass/fail costs loses most of the book in block A, so later trades are tiny (min notional $10 then blocks most entries; see skips). Block B as a slice of the continuous book therefore has few trades; use the **Block B fresh $1,000** line for the holdout. Per-coin $ for S1 are dominated by early trades for the same reason.",
       "- Why S1 bleeds: in the combined pf book the median position is 24.2% of equity (mean 27.5%, max 100% at the 1x cap; i.e. median stop about 2.1% away), so the ~1.63% round-trip cost is about 0.4% of equity per trade at the median, close to the 0.5% risk unit (figures from outputs/s1_combined_pf_trades.csv, first run).",
       "- Not measured: options (Deribit terms); historical Kraken spread/slippage (Dec 3 snapshot used as proxy); Kraken spread for " + ", ".join(k for k, v in R['costs']['per_coin'].items() if "NOT MEASURED" in v) + " (fee-only lower bound); short borrow/funding; DSR/PBO/permutation (descriptive lookback, not a gate test); Dec 2026 after the last complete day.",
       "- S2's 2% daily loss stop cannot bind: entries happen only at the Sunday 00:00 UTC open, before any loss that day.", ""]
md += ["## Charts", "- charts/s1_equity.png, charts/s2_equity.png (Dec 2025 shaded; 70/30 split marked; dashed = 2026 rebased to $1,000).", "",
       "## Files", "- outputs/*_trades.csv (one row per closed trade with equity_after), outputs/*_daily.csv (daily account $), outputs/s2_weekly_picks.csv",
       "- data/ (Coinbase public candles; see DATA-SOURCES.md), terms/ (Deribit terms check)", ""]
(HERE / "results.md").write_text("\n".join(md)); print("ok")
