"""results.json + bh_results10.json -> results.md (ten-year; hindsight lookback, NOT a gate pass)."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent; R = json.loads((H / "results.json").read_text()); BH = R["bh"]
def f(x, d=2): return "not measured" if x is None else (f"{x:,.{d}f}" if isinstance(x, (int, float)) else str(x))
L = [f"# {R['headline']}", "", f"Status: **{R['status']}**. Run {R['run_at']}. Window {R['window']['run_start']} .. {R['window']['end_exclusive']} (latest complete America/Denver day). Fixed 70/30 split: {R['window']['split_fixed']} = {R['window']['split_utc']}.",
     f"Amendment: `{R['amendment']['file']}` sha256 `{R['amendment']['sha256']}`.", "", f"**Disclosure.** {R['disclosure']}", "", f"Costs: {R['cost_rows']}. Options: {R['options']}. Start $1,000; 0.5% risk from stop, 1x max exposure, 2% daily loss stop, max 5 open.", "",
     "## Net after fees (pf = Kraken taker, MAIN) — USD", "", "| strategy | ten-year continuous (2017-01-01→) trades / net / end equity | 2022–2027 fresh $1,000 trades / net | 2026 fresh $1,000 trades / net | maker ten-year (sensitivity) | gross ten-year |", "|---|---|---|---|---:|---:|"]
for k, V in R["strategies"].items():
    c = V["rows"]["pf"]["continuous_slices"]["full_run"]; a = V["rows"]["pf"]["fresh_1000"]["y2022_2027"]; b = V["rows"]["pf"]["fresh_1000"]["y2026"]
    L.append(f"| {k} | {c['trades']} / {f(c['net_usd'])} / {f(c['equity_end'])} | {a['trades']} / {f(a['net_usd'])} | {b['trades']} / {f(b['net_usd'])} | {f(V['rows']['maker']['continuous_slices']['full_run']['net_usd'])} | {f(V['rows']['gross']['continuous_slices']['full_run']['net_usd'])} |")
L += ["", "## Holdout and gate (fresh $1,000 per block, pf; Holm over 8 strategies per block)", "", "| strategy | block | trades | net USD | t | raw p | Holm p | pf2x net | verdict | contamination |", "|---|---|---:|---:|---:|---:|---:|---:|---|---|"]
for k, V in R["strategies"].items():
    for blk, g in V["gate_check"].items():
        b = V["rows"]["pf"]["fresh_1000"][blk]; b2 = V["rows"]["pf2x"]["fresh_1000"][blk]
        L.append(f"| {k} | {blk} | {b['trades']} | {f(b['net_usd'])} | {f(b['t_stat'])} | {f(g['raw_p'], 4)} | {f(g['holm_adjusted_p'], 4)} | {f(b2['net_usd'])} | {g['verdict']} | {g['contamination']} |")
L += ["", "Notes: V1 and V6 short-only choice is holdout-informed. A mechanical PASS here would still be hindsight, NOT a gate pass, and not the Owner’s approval.", "", "## Each calendar year (fresh $1,000, pf net USD / trades)", "", "| strategy | " + " | ".join(str(y) for y in range(2017, 2027)) + " |", "|---|" + "---:|" * 10]
for k, V in R["strategies"].items():
    fr = V["rows"]["pf"]["fresh_1000"]; L.append(f"| {k} | " + " | ".join(f"{f(fr[f'y{y}']['net_usd'])} / {fr[f'y{y}']['trades']}" for y in range(2017, 2027)) + " |")
L += ["", "S2/V5 rank only when >=10 coins have 365 daily bars among the top 20; weeks without a ranking are counted, not filled:", ""]
for k in ("S2_J1K1_stop2ATR", "V5_S2_biweekly"):
    p = R["strategies"][k]["rows"]["pf"]; L.append(f"- {k}: {p['weeks_ranked']} rank dates, {p['weeks_insufficient_universe']} with too few eligible coins; first picks {p['first_week_with_picks_utc']} (UTC).")
L += ["", "## Lump-sum buy-and-hold (C3), pf net USD on $1,000", "", "Starts: " + "; ".join(f"{a}: {s['effective_start']} ({s['note']})" for a, s in BH["starts"].items()), "", "| window | " + " | ".join(BH["starts"]) + " |", "|---|" + "---:|" * len(BH["starts"])]
for w, row in BH["books"].items():
    L.append(f"| {w} | " + " | ".join((f(x["pf"]["net_usd"]) if isinstance(x["pf"], dict) else x["pf"]) + (" *" if isinstance(x["pf"], dict) and "effective_start_note" in x["pf"] else "") for x in row.values()) + " |")
L += ["", "`*` = asset starts after the window start (SOL/basket from 2021-06-17 MDT).", "", "## Per coin (pf net USD; trades; first entry)", ""]
for k, V in R["strategies"].items():
    L.append(f"### {k}"); L.append(""); L.append("| coin | ten-year continuous | 2022–2027 fresh | 2026 fresh |"); L.append("|---|---|---|---|")
    d = {s: {x["coin"]: x for x in V.get(s, [])} for s in ("per_coin_pf_ten_year_continuous", "per_coin_pf_fresh_y2022_2027", "per_coin_pf_fresh_y2026")}
    coins = sorted(set().union(*[set(x) for x in d.values()]))
    for c in coins:
        L.append(f"| {c} | " + " | ".join((f"{f(d[s][c]['net_usd'])} ({d[s][c]['trades']}; from {d[s][c]['first_entry_mst'][:10]})" if c in d[s] else "no trades") for s in d) + " |")
    L.append("")
L += ["## Coin start dates (Coinbase, no back-fill)", "", "| coin | first daily (UTC) | window entry (UTC) |", "|---|---|---|"] + [f"| {s['coin']} | {s['coinbase_first_daily_utc']} | {s['window_entry_utc']} |" for s in R["coin_start_dates"]]
L += ["", "Suspensions removed from the engine view (Amendment 5): " + "; ".join(f"{s['coin']} {s['tf']} {s['from_utc']}..{s['to_utc']} UTC ({s['bars']} bars)" for s in R["suspensions_removed"]), "",
      "## Files", "", "- `results.json`, `bh_results10.json`, `outputs/<strategy>_pf_trades.csv`, `outputs/<strategy>_pf_daily.csv`, `outputs/<strategy>_pf_fresh_y2022_2027_daily.csv`, `outputs/<strategy>_pf_fresh_y2026_daily.csv`, `outputs/BH_<asset>_<window>_pf_daily.csv`", "- Charts: `charts/<strategy>.png` (8), `charts/overlay.png` (with B&H dashed)", "- Data: `<brain-root>/raw/history10y/` (DATA-SOURCES.md); engine view `data/`"]
(H / "results.md").write_text("\n".join(L) + "\n"); print("results.md written")
