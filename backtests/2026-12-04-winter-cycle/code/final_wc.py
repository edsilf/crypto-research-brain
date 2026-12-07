"""final step (after both blocks): descriptive windows (full ten years, 2022-2027, 2026 only), buy-and-hold baselines, verdicts -> results.json,
results.md. Every verdict line carries the label, the survivorship tag, the mixed Block A note and the split-move disclosure. Never 'confirmed'."""
import json
from pathlib import Path
def fmt(x, nd=6):
    return "not measured" if x is None else (f"{x:.{nd}f}" if isinstance(x, float) else str(x))
def main(BASE, ch, prereg_sha, bus, info):
    import wc_common as W, wc_pipeline as PP, wc_signals as G
    A = json.load(open(BASE / "results-train.json")); B = json.load(open(BASE / "results-holdout.json"))
    mkt = W.E.Market.from_snapshot(); cost = W.WCCost.build(bus)
    out = dict(prereg_sha=prereg_sha, code_hashes_sha=ch, binance_us=info, variants={}, baselines={})
    for blk, t0, t1 in (("train", W.C.WINDOW_START, W.C.SPLIT), ("holdout", W.C.SPLIT, W.C.END_EXCL), ("full_10y", W.C.WINDOW_START, W.C.END_EXCL),
                        ("2022_2027", PP.S2022, W.C.END_EXCL), ("2026_only", PP.S2026, W.C.END_EXCL)):
        out["baselines"][blk] = PP.buy_hold(mkt, cost, t0, t1)
    L = ["# WINTER-CYCLE results (BACKTEST ONLY)", "", f"PREREG sha {prereg_sha}; CODE-HASHES sha {ch}; Binance.US rows: {info.get('status')}", "",
         f"- {PP.SURV}", f"- {PP.MIXED_A}", f"- {PP.SPLIT_NOTE}", f"- Holm m = {PP.M_HOLM}; DSR n_trials {PP.N_TRIALS_SET} (set) and {PP.N_TRIALS_CUM} (gate)", "",
         "| variant | label | A n | A mean pf | A cluster t | A Holm p | B n | B mean pf | B cluster t | verdict | notes |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for n in G.VARIANTS:
        a = A["variants"][n]; b = B["variants"][n]; ga = A["set"]["per"][n]["gates"]; gb = B["set"]["per"][n]["gates"]
        v = PP.verdict(ga, gb, n); notes = sorted(set(A["set"]["per"][n]["notes"] + B["set"]["per"][n]["notes"]))
        out["variants"][n] = dict(verdict=v, label=PP.LABEL[n], train=a, holdout=b, gates_train=ga, gates_holdout=gb, notes=notes, windows=PP.window_books(mkt, n, cost),
                                  tags=[PP.SURV, PP.MIXED_A, PP.SPLIT_NOTE])
        L.append(f"| {n} | {PP.LABEL[n]} | {a['rows']['pf']['n']} | {fmt(a['rows']['pf']['mean'])} | {fmt(a['rows']['pf']['t'], 3)} | {fmt(A['set']['holm_adj'][n], 4)} | "
                 f"{b['rows']['pf']['n']} | {fmt(b['rows']['pf']['mean'])} | {fmt(b['rows']['pf']['t'], 3)} | {v} | {'; '.join(notes)} |")
    L += ["", "Every verdict above: label as shown; SURVIVORSHIP tag, mixed Block A note and split-move disclosure apply to every line. No result is called confirmed.",
          "Full per-row, per-control, per-window, per-coin, fold and baseline numbers: results.json."]
    json.dump(out, open(BASE / "results.json", "w"), indent=1, default=str); (BASE / "results.md").write_text("\n".join(L) + "\n"); print("wrote results.json, results.md")
