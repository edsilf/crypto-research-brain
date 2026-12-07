"""ten-year/dca/results.json -> results.md, charts/overlay.png, charts/heatmap_block_A_<asset>.png. hindsight lookback, NOT a gate pass."""
import json, csv
from pathlib import Path
from datetime import datetime
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = Path(__file__).resolve().parent; R = json.loads((H / "results.json").read_text()); CH = H / "charts"; CH.mkdir(exist_ok=True); OUT = H / "outputs"
C3 = R["C3_label"]; ASSETS = list(R["asset_starts"]); W = R["window"]["windows"]
def f(x, d=2): return "not measured" if x is None else (f"{x:,.{d}f}" if isinstance(x, (int, float)) else str(x))
def lv(d, k="net_usd"): return "not measured" if not d else f(d.get(k))
def dl(v): return "not measured" if not v or "delta_net_usd" not in v else f"{f(v['delta_net_usd'])} [{f(v['ci95_delta_net_usd'][0])}, {f(v['ci95_delta_net_usd'][1])}] p={f(v['paired_sign_p'], 3)}"
L = [f"# {R['headline']}", "", f"Status **{R['status']}**. Run {R['run_at']}. Window {R['window']['run_start']} .. {R['window']['end_exclusive']}. Fixed 70/30 split {R['window']['split_fixed']} = {R['window']['split_utc']} (unix {R['window']['split_unix']}).",
     f"Amendment `{R['amendment']['file']}` sha256 `{R['amendment']['sha256']}`. Builds on: " + "; ".join(R["builds_on"]) + ".", "", f"**Contamination.** {R['disclosure']}", "", f"Fill convention: {R['fill_convention']}", "",
     f"Controls: M1 (control), M2 (control), {C3}. Deltas = schedule net minus control net (USD on $1,000 total deployed), with paired monthly block-bootstrap 95% CI and two-sided paired-sign p. Kraken taker (pf) is MAIN; maker is sensitivity only.", "",
     "## Asset starts", ""] + [f"- {a}: {s['effective_start']} — {s['note']}" for a, s in R["asset_starts"].items()]
L += ["", "## Control levels (pf net USD; maker in brackets)", "", "| asset | window | M1 (control) | M2 (control) | " + C3 + " |", "|---|---|---:|---:|---:|"]
for a in ASSETS:
    for w in W:
        cl = R["control_levels"]; L.append(f"| {a} | {w} | {lv(cl['M1'][a][w]['pf'])} [{lv(cl['M1'][a][w]['maker'])}] | {lv(cl['M2'][a][w]['pf'])} [{lv(cl['M2'][a][w]['maker'])}] | {lv(R['C3_levels'][a][w]['pf'])} [{lv(R['C3_levels'][a][w]['maker'])}] |")
for w in W:
    L += ["", f"## Window {w} ({W[w][0]} .. {W[w][1]}) — deltas, pf", "", f"| schedule | asset | net | buys | Δ vs M1 [CI] p | Δ vs M2 [CI] p | Δ vs {C3} [CI] p | frequency vs M1 |", "|---|---|---:|---:|---|---|---|---|"]
    for n, A in R["named"].items():
        for a in ASSETS:
            x = A[a][w]; v = x["vs"]
            L.append(f"| {n} | {a} | {lv(x['pf'])} | {(x['pf'] or {}).get('n_scheduled', 'not measured')} | {dl(v['M1'])} | {dl(v['M2'])} | {dl(v['C3'])} | {v['M1'].get('frequency', 'not measured')} |")
    L.append(f"| M2 vs M1 | — | | | " + "; ".join(f"{a}: {dl(R['M2_vs_M1'][a][w])}" for a in ASSETS) + " | | | |")
for blk in ("block_B", "pre2022_unseen"):
    hm = R["holm"][blk]
    L += ["", f"## {'HOLDOUT block B (2024-01-01 17:00 UTC onward; CONTAMINATED)' if blk == 'block_B' else 'pre2022_unseen (2017-01-01..2022-01-01; least contaminated)'} — Holm-adjusted p (family of 15 per column)", "",
          f"| test | net | random median | p vs K-matched random | Holm | Holm Δ vs M1 | Holm Δ vs M2 | Holm Δ vs {C3} |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for k in hm["vs_random_Kmatched"]:
        n, a = k.split("_", 1); p = R["permutation"][n][a][blk]; vr = p.get("vs_random_net") or {}
        L.append(f"| {k} | {lv(R['named'][n][a][blk]['pf'])} | {f(vr.get('median'))} | {f(vr.get('p'), 4)} | {f(hm['vs_random_Kmatched'][k], 4)} | {f(hm['delta_vs_M1'][k], 4)} | {f(hm['delta_vs_M2'][k], 4)} | {f(hm['delta_vs_C3'][k], 4)} |")
    if "grid_picks_vs_random" in hm:
        L += ["", "Grid picks (selected on block A) vs K-matched random on block B, Holm over 30:", ""] + [f"- {k} ({R['grid_selection'][k]}): block-B net {lv(R['grid_picks'][k]['windows']['block_B']['pf'])}, raw p {f((R['permutation']['grid_picks'][k]['block_B'].get('vs_random_net') or {}).get('p'), 4)}, Holm {f(p, 4)}" for k, p in hm["grid_picks_vs_random"].items()]
L += ["", "Plain language (block B vs random): " + "; ".join(f"{k}: {v}" for k, v in R["holdout_plain_language"].items()), "",
      "## Grid picks (best timing on block A per schedule/K/asset), pf net USD", "", "| pick | timing | block A | block B | ten_year | y2022_2027 | y2026 | Δ vs M1 ten_year | Δ vs C3 ten_year |", "|---|---|---:|---:|---:|---:|---:|---|---|"]
for k, g in R["grid_picks"].items():
    ww = g["windows"]; L.append(f"| {k} | {g['timing']} | {lv(ww['block_A']['pf'])} | {lv(ww['block_B']['pf'])} | {lv(ww['ten_year']['pf'])} | {lv(ww['y2022_2027']['pf'])} | {lv(ww['y2026']['pf'])} | {dl(ww['ten_year']['vs']['M1'])} | {dl(ww['ten_year']['vs'].get('C3', ww['ten_year']['vs']['BH']))} |")
L += ["", "## Files", "", "- `results.json` (keys control_levels, C3_levels/bh_levels, named[..].vs.{M1,M2,C3,BH}, controls_vs_bh, M2_vs_M1, grid_picks, permutation, holm, labels)", "- `outputs/<schedule>_<asset>_<window>_pf_daily.csv`, `outputs/C3_<asset>_<window>_pf_daily.csv`", "- `charts/overlay.png`, `charts/heatmap_block_A_<asset>.png`"]
(H / "results.md").write_text("\n".join(L) + "\n")
def rd(p):
    with open(p) as fh: r = list(csv.DictReader(fh))
    return [datetime.strptime(x["day_end_mst"][:16], "%Y-%m-%d %H:%M") for x in r], [float(x["equity_usd"]) for x in r]
panels = [("BTC", "ten_year"), ("basket_btceth", "ten_year"), ("basket", "y2022_2027"), ("basket", "y2026")]
fig, axs = plt.subplots(1, 4, figsize=(24, 6))
for ax, (a, w) in zip(axs, panels):
    for n in ("M1", "M2", "B1", "B1u", "B2", "C0"):
        p = OUT / f"{n}_{a}_{w}_pf_daily.csv"
        if p.exists(): ax.plot(*rd(p), lw=1.6 if n in ("M1", "M2") else 0.9, ls="-" if n not in ("M1", "M2") else "--", label=f"{n} (control)" if n in ("M1", "M2") else n)
    p = OUT / f"C3_{a}_{w}_pf_daily.csv"
    if p.exists(): ax.plot(*rd(p), color="k", lw=1.2, label=C3)
    sp = datetime.strptime(R["window"]["split_fixed"][:16], "%Y-%m-%d %H:%M"); xs = ax.get_xlim()
    ax.axvline(sp, color="grey", ls=":", label="70/30 split") if W[w][0] < R["window"]["split_fixed"] else None
    ax.set_yscale("log"); ax.set_title(f"{a}, {w} (from {R['effective_windows'][a][w][0]}), pf", fontsize=9); ax.legend(fontsize=7); ax.set_ylabel("USD (log)")
fig.suptitle(f"Ten-year DCA vs controls M1, M2, {C3} — hindsight lookback, NOT a gate pass — INTERIM through {R['window']['end_exclusive']}"); fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / "overlay.png", dpi=110); plt.close(fig)
for a in ASSETS:
    fig, axs = plt.subplots(2, 1, figsize=(16, 6))
    for ax, S in zip(axs, ("biweekly", "monthly")):
        hm = R["heatmap_block_A_net_usd"][a][S]; cols = list(hm["1"]); M = np.array([[np.nan if hm[k][c] is None else hm[k][c] for c in cols] for k in ("1", "2", "3")])
        im = ax.imshow(M, aspect="auto", cmap="RdYlGn"); ax.set_yticks(range(3)); ax.set_yticklabels(["K=1", "K=2", "K=3"]); ax.set_xticks(range(len(cols))); ax.set_xticklabels(cols, rotation=90, fontsize=6)
        fig.colorbar(im, ax=ax, label="pf net USD"); ax.set_title(f"{a} {S} grid, block A ({R['effective_windows'][a]['block_A'][0]} .. split) — selection only; C3 reference block A net {lv(R['C3_levels'][a]['block_A']['pf'])} ({C3})", fontsize=8)
    fig.tight_layout(); fig.savefig(CH / f"heatmap_block_A_{a}.png", dpi=100); plt.close(fig)
print("dca10 report written")
