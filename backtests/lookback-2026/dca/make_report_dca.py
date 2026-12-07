"""Write dca/results.md, heatmaps and an overlay from results.json (Amendment 3 controls/deltas)."""
from __future__ import annotations
import json, math
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DEN = ZoneInfo("America/Denver")
R = json.loads((HERE / "results.json").read_text())
CH = HERE / "charts"; CH.mkdir(exist_ok=True)
ASSETS = ("BTC", "ETH", "SOL", "basket")
WINDOWS_MAIN = ("five_year", "y2026", "dec2025_onward")
YEARS = ("y2022", "y2023", "y2024", "y2025", "y2026")
NAMED = ("B1", "B1u", "B2", "C0")

def money(x, nd=2):
    if x is None: return "not measured"
    return f"{x:,.{nd}f}"

def parse_ts(s):
    s = str(s).replace(" MST", "").replace(" MDT", "")
    return datetime.strptime(s, "%Y-%m-%d %H:%M").replace(tzinfo=DEN)

def load_csv(p):
    d = pd.read_csv(p)
    return [parse_ts(s) for s in d["day_end_mst"]], d["equity_usd"].astype(float).tolist()

def vs_cell(vs, key):
    d = (vs or {}).get(key)
    if not d or d.get("status") == "not measured" or d.get("delta_net_usd") is None:
        return "not measured"
    ci = d.get("ci95_delta_net_usd") or [None, None]
    flag = ""
    fr = d.get("frequency") or ""
    if "mixed" in fr:
        flag = " †"
    p = d.get("paired_sign_p")
    p_s = "not measured" if p is None else f"{p:.3f}"
    lo, hi = ci
    return f"{money(d['delta_net_usd'])} ({money(d['delta_pct'])}%) [{money(lo)}, {money(hi)}] p={p_s}{flag}"

def net_of(cell):
    pf = (cell or {}).get("pf")
    if not pf: return None
    return pf.get("net_usd")

def ctrl_net(name, asset, w):
    s = R["control_levels"][name][asset][w]["pf"]
    return None if not s else s["net_usd"]

def bh_net(asset, w):
    s = R["bh_levels"][asset][w]["pf"]
    return None if not s else s["net_usd"]

def delta_table(wname, title):
    lines = [f"### {title}", "",
             "| schedule | asset | net $ | vs M1 (control) Δ$ (Δ%) [95% CI] p | vs M2 (control) Δ$ (Δ%) [95% CI] p | vs C3 (lump-sum B&H) Δ$ (Δ%) [95% CI] p |",
             "|---|---|---:|---|---|---|"]
    # named
    for sch in NAMED:
        for asset in ASSETS:
            cell = R["named"][sch][asset][wname]
            lines.append(f"| {sch} | {asset} | {money(net_of(cell))} | {vs_cell(cell.get('vs'), 'M1')} | {vs_cell(cell.get('vs'), 'M2')} | {vs_cell(cell.get('vs'), 'BH')} |")
    # grid picks for this asset already in key
    for key, info in sorted(R["grid_picks"].items()):
        cell = info["windows"][wname]
        lab = f"pick {info['S']} K={info['K']} {info['timing']}"
        lines.append(f"| {lab} | {info['asset']} | {money(net_of(cell))} | {vs_cell(cell.get('vs'), 'M1')} | {vs_cell(cell.get('vs'), 'M2')} | {vs_cell(cell.get('vs'), 'BH')} |")
    lines.append("")
    lines.append("† Frequency mixed with timing (buy count differs from that control). Uncertainty is a paired monthly block-bootstrap 95% CI on Δ net $, with a two-sided paired-sign permutation p (1,000 resamples; seed recipe in Amendment 3). Total spend is $1,000 on every schedule.")
    lines.append("")
    return lines

def control_table(wname, title):
    lines = [f"### {title} — control levels, including C3 (lump-sum B&H) — stand-alone nets", "",
             "| schedule | asset | net $ | end equity $ | max DD % | Sharpe | n buys | vs C3 (lump-sum B&H) Δ$ (Δ%) [95% CI] p |",
             "|---|---|---:|---:|---:|---:|---:|---|"]
    for name in ("M1", "M2"):
        for asset in ASSETS:
            s = R["control_levels"][name][asset][wname]["pf"]
            if not s:
                lines.append(f"| {name} (control) | {asset} | not measured | not measured | not measured | not measured | not measured | not measured |")
                continue
            vs = R["controls_vs_bh"][name][asset][wname]
            lines.append(f"| {name} (control) | {asset} | {money(s['net_usd'])} | {money(s['equity_end'])} | {money(s.get('max_dd_pct'))} | {money(s.get('sharpe'), 4) if s.get('sharpe') is not None else 'not measured'} | {s.get('n_scheduled','')} | {vs_cell({'BH': vs}, 'BH')} |")
    for asset in ASSETS:
        s = R["bh_levels"][asset][wname]["pf"]
        if not s:
            lines.append(f"| C3 (lump-sum B&H) | {asset} | not measured | not measured | not measured | not measured | 1 | — |")
            continue
        lines.append(f"| C3 (lump-sum B&H) | {asset} | {money(s['net_usd'])} | {money(s['equity_end'])} | {money(s.get('max_dd_pct'))} | {money(s.get('sharpe'), 4) if s.get('sharpe') is not None else 'not measured'} | 1 | — |")
    # M2 vs M1
    lines.append("")
    lines.append("M2 vs M1 (control vs control; frequency mixed, 1st+15th vs 1st only):")
    bits = []
    for asset in ASSETS:
        bits.append(f"{asset} {vs_cell({'M1': R['M2_vs_M1'][asset][wname]}, 'M1')}")
    lines.append("; ".join(bits))
    lines.append("")
    return lines

md = []
md += [
    "# DCA / recurring-buy benchmarks — hindsight lookback, NOT a gate pass",
    "",
    f"**{R.get('status','INTERIM')}.** Run {R.get('run_at')}. Parent plan `dca/PLAN-2026-12-04-1232-DCA.md` sha `a393e42ad3e317087763c9c03e8cdc6b498f420cb590514a294f4ea0f5fb5b84`. Amendments: priors sha `6b5813cc…45dd`; M1/M2 sha `50f47971…f48e`; **Amendment 3 (controls and deltas, hashed before any outcome)** `dca/AMENDMENT-2026-12-04-1239-DCA-CONTROLS-DELTAS.md` sha `2088eebc384883ff27fafdd039f7cfbee1777499cd268bffffca158d0d134b15`.",
    "",
    f"- Window: {R['window']['run_start']} to {R['window']['end_exclusive']} (exclusive). 70/30 split {R['window']['split_70_30']}. {R['window']['block_A']}. {R['window']['block_B']}.",
    f"- Fill: {R['fill_convention']} Budget $1,000 per asset, deployed evenly over scheduled buys; undeployed cash earns 0. MAIN cost = Kraken taker both legs + measured spread (2326). Maker is sensitivity only.",
    "- **Controls:** M1 = monthly on the 1st at 01:00 America/Denver (DST-aware). M2 = 1st and 15th at 01:00 America/Denver. **C3 (lump-sum B&H)** is the formal third control (`dca/NOTE-2026-12-04-C3-LABEL.md`; labelling only, no numbers or tests changed). They are not discovery candidates.",
    "- Every other schedule (B1, B1u, B2, the 24 grid picks selected on block A only, and C0 / the random-day reference) is reported as a **difference** versus M1, versus M2, and versus C3 (lump-sum B&H).",
    "- B1 / B1u / B2 were named from the Researcher note (sha fee9d6b8a1f8341ad6e20ad75945e93f27b779822d0718aa663802d20e7c0865) without our data; no selection step. C0 is a frozen noise reference (every other Wednesday 13:00 UTC), not a Holm member.",
    "- This is not a gate pass. None of these schedules is a 100-trade / t>3 test of an entry rule.",
    "",
    "## Control-level nets (M1, M2, and C3 (lump-sum B&H))",
    "",
]
for w, title in (("five_year", "Five-year"), ("y2026", "2026 slice"), ("dec2025_onward", "Dec 2025 onward")):
    md += control_table(w, title)

md += ["## Delta tables (pf taker MAIN)", ""]
for w, title in (("five_year", "Five-year"), ("y2026", "2026 slice"), ("dec2025_onward", "Dec 2025 onward")):
    md += delta_table(w, title)

md += ["## Per-year fresh $1,000 (pf taker MAIN)", ""]
for w, title in (("y2022", "2022"), ("y2023", "2023"), ("y2024", "2024"), ("y2025", "2025")):
    md += control_table(w, title)
    md += delta_table(w, title)

# holdout
md += [
    "## Holdout (block B, fresh $1,000) and block A (selection / less-contaminated)",
    "",
    "Grid timings were chosen on block A only (highest pf net $ per S × K × asset; ties: earlier weekday or month-day, then earlier hour). Holdout numbers for those 24 picks are out of the selection sample but still sit inside a window the team has already looked at for other work. Named priors had no selection step. Holm families are as in Amendment 3: (1) B1, B1u, B2 × 4 assets = 12 holdout tests vs a frequency-matched random slot; (2) the same 12, paired-sign p of Δ vs M1; (3) vs M2; (4) the 24 grid-pick holdout tests vs random with the same S and K. If a Holm-adjusted p is not < 0.05, the schedule does not beat that baseline on the holdout.",
    "",
]
md += control_table("block_A", "Block A (first 70%)")
md += delta_table("block_A", "Block A deltas")
md += control_table("block_B", "Block B (last 30%, holdout)")
md += delta_table("block_B", "Holdout (block B) deltas")

# holdout perm / Holm compact table
md += [
    "### Holdout frequency-matched random tests and Holm",
    "",
    "| schedule | asset | holdout net $ | random median $ | p vs random (K-matched) | Holm p (family 1) | p of Δ vs M1 (paired-sign) | Holm p vs M1 | p of Δ vs M2 (paired-sign) | Holm p vs M2 |",
    "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
]
h1 = R["holm"]["named_priors_holdout_vs_random_Kmatched"]
h2 = R["holm"]["named_priors_holdout_delta_vs_M1"]
h3 = R["holm"]["named_priors_holdout_delta_vs_M2"]
for sch in ("B1", "B1u", "B2"):
    for asset in ASSETS:
        k = f"{sch}_{asset}"
        cell = R["named"][sch][asset]["block_B"]
        perm = R["permutation"][sch][asset]["block_B"]
        p_rand = (perm.get("vs_random_net") or {}).get("p")
        med = (perm.get("vs_random_net") or {}).get("median")
        p_m1 = (cell.get("vs") or {}).get("M1", {}).get("paired_sign_p")
        p_m2 = (cell.get("vs") or {}).get("M2", {}).get("paired_sign_p")
        md.append(f"| {sch} | {asset} | {money(net_of(cell))} | {money(med)} | {money(p_rand, 4) if p_rand is not None else 'not measured'} | {money(h1.get(k), 4) if h1.get(k) is not None else 'not measured'} | {money(p_m1, 4) if p_m1 is not None else 'not measured'} | {money(h2.get(k), 4) if h2.get(k) is not None else 'not measured'} | {money(p_m2, 4) if p_m2 is not None else 'not measured'} | {money(h3.get(k), 4) if h3.get(k) is not None else 'not measured'} |")

md += ["", "Plain language (family 1, frequency-matched random, holdout):"]
for k, msg in R.get("holdout_plain_language", {}).items():
    md.append(f"- {k}: {msg}")
md += ["", "### Grid-pick holdout vs random (same S and K)", "",
       "| pick | asset | timing | holdout net $ | random median $ | p vs random | Holm p |",
       "|---|---|---|---:|---:|---:|---:|"]
hg = R["holm"]["grid_picks_holdout_vs_random"]
for key, info in sorted(R["grid_picks"].items()):
    cell = info["windows"]["block_B"]
    perm = R["permutation"]["grid_picks"][key]["block_B"]
    p = (perm.get("vs_random_net") or {}).get("p")
    med = (perm.get("vs_random_net") or {}).get("median")
    hp = hg.get(key)
    md.append(f"| {info['S']} K={info['K']} | {info['asset']} | {info['timing']} | {money(net_of(cell))} | {money(med)} | {money(p, 4) if p is not None else 'not measured'} | {money(hp, 4) if hp is not None else 'not measured'} |")

# C0 perm (not Holm)
md += ["", "C0 (noise reference, not in Holm), holdout vs random K=1 biweekly:"]
bits = []
for asset in ASSETS:
    perm = R["permutation"]["C0"][asset]["block_B"]
    p = (perm.get("vs_random_net") or {}).get("p")
    med = (perm.get("vs_random_net") or {}).get("median")
    bits.append(f"{asset} net {money(net_of(R['named']['C0'][asset]['block_B']))}, random median {money(med)}, p={money(p, 4) if p is not None else 'not measured'}")
md.append("; ".join(bits))
md += ["",
       "## Grid selection (block A, pf net $)",
       "",
       "Best timing on the first 70% of the five-year window, one pick per (schedule family, K, asset):",
       ""]
for key, t in sorted(R["grid_selection"].items()):
    md.append(f"- {key}: {t}")

md += [
    "",
    "## Charts",
    "- charts/overlay.png — five-year pf equity for M1, M2, B1, B1u, B2, C0 and C3 (lump-sum B&H) (BTC, ETH, SOL, basket).",
    "- charts/heatmap_block_A_<asset>.png — 528-cell pf net $ on block A (selection window).",
    "",
    "## Files",
    "- results.json, outputs/<prior>_<asset>_<window>_pf_daily.csv, this results.md, charts/.",
    "",
    "## Not measured / caveats",
    "- Options (Deribit). Historical Kraken spreads and fee tiers (2026-12-03 snapshot used in every year). Maker fill rates. This is a timing lookback with equal $1,000 spend, not a statistical gate.",
    "- Engine fix (not a plan change): buys_monthly first computed month length from the chosen mid-month day to the next 1st, so K>1 on days 15 and 22 collapsed to K=1. It now spaces K buys from this month's slot to the next month's same slot (same pattern as biweekly). Figures here use the corrected engine. Named priors and M1/M2 were unaffected.",
    "",
]
(HERE / "results.md").write_text("\n".join(md))
print("wrote results.md", len(md), "lines")

# ---- overlay ----
OUT = HERE / "outputs"
fig, ax = plt.subplots(figsize=(13, 6.5))
styles = {"M1": ("#1f4e79", "-", 2.0), "M2": ("#2e7d4f", "-", 2.0),
          "B1": ("#c47b00", "-", 1.2), "B1u": ("#c47b00", "--", 1.2),
          "B2": ("#8b0000", "-", 1.2), "C0": ("#666666", ":", 1.2)}
for name, (col, ls, lw) in styles.items():
    p = OUT / f"{name}_basket_five_year_pf_daily.csv"
    if p.exists():
        ax.plot(*load_csv(p), color=col, ls=ls, lw=lw, label=f"{name} basket")
bh_dir = ROOT / "benchmarks" / "outputs"
colors = {"BTC": "#e6a817", "ETH": "#4a6fa5", "SOL": "#7a4ea3", "basket": "#111"}
for a in ("BTC", "ETH", "SOL", "basket"):
    p = bh_dir / f"five_year_{a}_pf_daily.csv"
    if p.exists():
        ax.plot(*load_csv(p), color=colors[a], ls="--", lw=1.3, label=f"C3 (lump-sum B&H) {a}")
# split
split_s = R["window"]["split_70_30"].replace(" MDT", "").replace(" MST", "")
try:
    sp = parse_ts(R["window"]["split_70_30"][:16])
    ax.axvline(sp, color="k", ls=":", label="70/30 split")
    ax.axvspan(sp, parse_ts("2026-12-04 00:00"), color="orange", alpha=0.08, label="block B")
except Exception:
    pass
ax.axhline(1000, color="grey", lw=0.5)
ax.set_ylabel("USD")
ax.set_title("DCA five-year pf equity (basket schedules + C3 (lump-sum B&H)) — INTERIM — NOT a gate pass\nM1, M2 and C3 (lump-sum B&H) are the controls")
ax.legend(fontsize=7)
fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / "overlay.png", dpi=110); plt.close(fig)
print("wrote overlay")

# ---- heatmaps ----
DOW = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
HOURS = (0, 6, 12, 18)
MDS = (1, 8, 15, 22)
heat = R["heatmap_block_A_net_usd"]
for asset in ASSETS:
    fig, axs = plt.subplots(2, 3, figsize=(14, 8))
    for i, K in enumerate((1, 2, 3)):
        # biweekly
        mat = np.full((7, 4), np.nan)
        for di, dow in enumerate(DOW):
            for hi, h in enumerate(HOURS):
                t = f"{dow}{h:02d}UTC"
                v = heat[asset]["biweekly"].get(str(K), heat[asset]["biweekly"].get(K, {})).get(t)
                # json keys for K may be ints then dumped as str
                if v is None:
                    blk = heat[asset]["biweekly"]
                    blk = blk.get(K, blk.get(str(K), {}))
                    v = blk.get(t)
                if v is not None:
                    mat[di, hi] = v
        ax = axs[0, i]
        im = ax.imshow(mat, aspect="auto", cmap="RdYlGn")
        ax.set_xticks(range(4), [f"{h:02d} UTC" for h in HOURS])
        ax.set_yticks(range(7), DOW)
        ax.set_title(f"{asset} biweekly K={K}")
        fig.colorbar(im, ax=ax, fraction=0.046)
        # monthly
        mat2 = np.full((4, 4), np.nan)
        for di, md in enumerate(MDS):
            for hi, h in enumerate(HOURS):
                t = f"D{md:02d}_{h:02d}UTC"
                blk = heat[asset]["monthly"]
                blk = blk.get(K, blk.get(str(K), {}))
                v = blk.get(t)
                if v is not None:
                    mat2[di, hi] = v
        ax = axs[1, i]
        im = ax.imshow(mat2, aspect="auto", cmap="RdYlGn")
        ax.set_xticks(range(4), [f"{h:02d} UTC" for h in HOURS])
        ax.set_yticks(range(4), [f"day {d}" for d in MDS])
        ax.set_title(f"{asset} monthly K={K}")
        fig.colorbar(im, ax=ax, fraction=0.046)
    fig.suptitle(f"Block A pf net $ grid — {asset} — selection window only — not a gate pass")
    fig.tight_layout(); fig.savefig(CH / f"heatmap_block_A_{asset}.png", dpi=110); plt.close(fig)
    print("wrote heatmap", asset)
