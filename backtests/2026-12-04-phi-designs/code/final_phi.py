"""PHI-DESIGNS final step (called by run_phi.py final after both blocks exist). Descriptive only: no new p-value, gate or Holm slot.
Builds results.json and results.md: per-variant verdict (Block A + Block B gates), the required metrics, descriptive fresh-$1,000 windows
(full ten years, 2022-2027, 2026 only), buy-and-hold baselines, walk-forward folds, per-coin tables, labels and disclosures, plus LEDGER-ROWS.md."""
import json
from pathlib import Path
import phi_common as P, phi_pipeline as PP, phi_signals as X
C, E = P.C, P.E

def fmt(x, nd=6):
    if x is None: return "not measured"
    if isinstance(x, float): return f"{x:.{nd}g}"
    return str(x)

def main(BASE, code_sha, prereg_sha):
    A = json.load(open(BASE / "results-train.json")); B = json.load(open(BASE / "results-holdout.json"))
    mkt = E.Market.from_snapshot(); cost = PP.load_cost(BASE / "data-snapshot" / "aux" / "kraken_touch_spread_2026-12-03.csv", Path(__import__("os").environ["PHI_BUS_FILE"]).read_text())
    bh = {"A": PP.buy_hold(mkt, cost, *E.block_bounds("train")), "B": PP.buy_hold(mkt, cost, *E.block_bounds("holdout")),
          "full_10y": PP.buy_hold(mkt, cost, C.WINDOW_START, C.END_EXCL), "2022_2027": PP.buy_hold(mkt, cost, PP.S2022, C.END_EXCL), "2026_only": PP.buy_hold(mkt, cost, PP.S2026, C.END_EXCL)}
    out = dict(prereg_sha=prereg_sha, code_hashes_sha=code_sha, buy_hold=bh, variants={}, holm_m=PP.M_HOLM, n_trials_cum=PP.N_TRIALS_CUM,
               pbo=dict(A=A["set"]["pbo"], B=B["set"]["pbo"]), tags=[PP.SURV, PP.MIXED_A, PP.SPLIT_NOTE])
    md = [f"# PHI-DESIGNS results (backtest only)", f"PREREG sha {prereg_sha}; CODE-HASHES sha {code_sha}. Holm m = {PP.M_HOLM}. DSR gate n_trials = {PP.N_TRIALS_CUM}.",
          f"{PP.SURV}. {PP.MIXED_A}. {PP.SPLIT_NOTE}", f"PBO (set, CSCV S=16): Block A {fmt(A['set']['pbo'].get('pbo'))}, Block B {fmt(B['set']['pbo'].get('pbo'))}.", ""]
    md.append("| variant | label | block | trades | win rate | total return pf | max DD pf | Sharpe (daily, ann. 365) | mean net/trade pf | cluster t (clusters) | trade t | mean 2x | Holm p | ctrl p (placebo / random / shuffle) | DSR cum | gates passed | notes |")
    md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    ledger = []
    for n in X.VARIANTS:
        ga = A["set"]["per"][n]["gates"]; gb = B["set"]["per"][n]["gates"]; v = PP.verdict(ga, gb, n)
        wb = PP.window_books(mkt, n, cost)
        out["variants"][n] = dict(verdict=v, label=PP.LABEL[n], windows=wb, A=A["variants"][n], B=B["variants"][n], set_A=A["set"]["per"][n], set_B=B["set"]["per"][n])
        for blk, R, SS in (("A", A, A["set"]["per"][n]), ("B", B, B["set"]["per"][n])):
            r = R["variants"][n]; pf = r["rows"]["pf"]; cp = r.get("ctrl_ps", {})
            md.append(f"| {n} | {PP.LABEL[n]} | {blk}{' (info-only)' if blk == 'B' else ''} | {pf['n']} | {fmt(pf.get('win'))} | {fmt(r['book']['pf']['total_return'])} | {fmt(r['book']['pf']['max_dd'])} | "
                      f"{fmt(r.get('sharpe_ann365_pf'))} | {fmt(pf['mean'])} | {fmt(pf['t'])} ({pf['n_clusters']}) | {fmt(pf.get('trade_t'))} | {fmt(r['rows']['pf2x']['mean'])} | "
                      f"{fmt(R['set']['holm_adj'][n])} | {fmt(cp.get('primary_placebo'))} / {fmt(cp.get('random_entry'))} / {fmt(cp.get('shuffle'))} | {fmt(SS['dsr_cum'].get('dsr'))} | {SS['gates']['passed']} | {'; '.join(SS['notes']) or '-'} |")
        md.append(f"| {n} | verdict | - | {v} | | | | | | | | | | | | | |")
        ledger.append(f"| 2026-12-04 phi-designs | {n} | {PP.LABEL[n]} | A n={A['variants'][n]['rows']['pf']['n']} mean={fmt(A['variants'][n]['rows']['pf']['mean'])} t={fmt(A['variants'][n]['rows']['pf']['t'])} | "
                      f"B n={B['variants'][n]['rows']['pf']['n']} mean={fmt(B['variants'][n]['rows']['pf']['mean'])} | 10y net pf ${fmt(wb['full_10y']['pf']['net_usd'])} | {v} | backtests/2026-12-04-phi-designs/results.json |")
    md += ["", "## Descriptive windows (fresh $1,000 book each, net $ after fees; no p-value, no gate)", "| variant | window | pf net $ (n) | 2x net $ | maker net $ | gross net $ | Binance.US net $ (sensitivity) | Binance.US 2x net $ | max DD pf |", "|---|---|---|---|---|---|---|---|---|"]
    for n in X.VARIANTS:
        for w, o in out["variants"][n]["windows"].items():
            md.append(f"| {n} | {w} | {fmt(o['pf']['net_usd'])} ({o['pf']['n']}) | {fmt(o['pf2x']['net_usd'])} | {fmt(o['maker']['net_usd'])} | {fmt(o['gross']['net_usd'])} | {fmt(o.get('bus', {}).get('net_usd'))} | {fmt(o.get('bus2x', {}).get('net_usd'))} | {fmt(o['pf']['max_dd'])} |")
    md += ["", "## Buy-and-hold baselines (one pass/fail round trip)", "```", json.dumps(bh, indent=1), "```"]
    json.dump(out, open(BASE / "results.json", "w"), indent=1, default=str)
    (BASE / "results.md").write_text("\n".join(md) + "\n"); (BASE / "LEDGER-ROWS.md").write_text("\n".join(ledger) + "\n")
    print("wrote results.json, results.md, LEDGER-ROWS.md")
