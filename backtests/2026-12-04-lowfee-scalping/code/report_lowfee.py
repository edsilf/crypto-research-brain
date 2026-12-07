#!/usr/bin/env python3
"""Reporting addendum (written and locked BEFORE any result existed). Reads results-train.json / results-holdout.json; writes results-summary.md.
No new computation of returns: only selection, counting and formatting of numbers already in the result files."""
import os, json, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LABEL = "research-only, no path to paper or live without a new prereg on an approved venue"
ROWS = ["HL_TT_SLIP", "HL_TT_SLIP_2X", "HL_TT_RANGE", "HL_TT_SLIP_WINS", "HL_TT", "TEAM_FLOOR", "TEAM_FLOOR_2X", "KRK_TT"]
def f(x, nd=6): return "n/a" if x is None else (f"{x:.{nd}f}" if isinstance(x, float) else str(x))
def cell(st, ctl=True):
    if not st: return "not measured"
    c = st.get("controls") or {}
    s = f"n={st.get('n')} win={f(st.get('win_rate'),4)} net/trade={f(st.get('mean_net'))} total={f(st.get('total_return'),4)} maxDD={f(st.get('max_dd'),4)} Sharpe={f(st.get('sharpe'),3)} t_trade={f(st.get('t_trade'),2)} t_day={f(st.get('t_day'),2)} t_gate={f(st.get('t_gate'),2)}"
    if ctl: s += f" p_rand={f(c.get('p_random'),4)} p_shuf={f(c.get('p_shuffle'),4)}"
    return s
def main():
    tr = json.load(open(os.path.join(ROOT, "results-train.json")))
    hp = os.path.join(ROOT, "results-holdout.json"); ho = json.load(open(hp)) if os.path.exists(hp) else None
    hmap = {f"{r['coin']}:{r['variant']}": r for r in ho["records"]} if ho else {}
    verd = (ho or tr)["verdicts"]
    L = [f"# results-summary ({LABEL})", "", f"**{tr['label']}**", "", "Disclosures:", *[f"- {x}" for x in tr["notes"]], "",
         f"Train finished {tr['finished']} (wall {tr['total_seconds']:.1f} s). " + (f"Holdout finished {ho['finished']} (wall {ho['total_seconds']:.1f} s)." if ho else "Holdout: not measured (not run)."), ""]
    for coin in ("BTC-USD", "ETH-USD", "SOL-USD"):
        recs = [r for r in tr["records"] if r["coin"] == coin]
        V = lambda r: verd[f"{coin}:{r['variant']}"]
        cnt = lambda k: sum(1 for r in recs if V(r).get(k))
        und = sum(1 for r in recs if (r["rows"].get("HL_TT_SLIP") or {}).get("n", 0) < 100)
        L += [f"## {coin}", "", f"Buy-and-hold train: {json.dumps(tr['meta'][coin]['buy_hold'])}" + (f"; holdout: {json.dumps(ho['meta'][coin]['buy_hold'])}" if ho else ""),
              f"Costs per side: {json.dumps(tr['meta'][coin]['costs_per_side'])}", "",
              f"Variants {len(recs)}; underpowered (n<100 on gate row) {und}; train gates pass (n, net>0, t_gate>3, Holm<0.05) {cnt('train_pass')}; holdout confirm (t>3) {cnt('holdout_confirm')}; "
              f"RESEARCH-ONLY pass {cnt('edge_pass')}; cost-fragile {cnt('cost_fragile')}; bad-print sensitive {cnt('bad_print_sensitive')}; robust to 2x {cnt('robust_2x')}; "
              f"TEAM_FLOOR pass {cnt('team_floor_pass')}; Kraken floor pass {cnt('kraken_floor_pass')}; TRADABLE-CANDIDATE {cnt('tradable_candidate')}.", "",
              "By signal family (train, gate row HL_TT_SLIP): positive-net variants / total; best t_gate", "", "| family | variants | net>0 | best t_gate (variant) | train_pass | research pass |", "|---|---|---|---|---|---|"]
        for fam, sigs in (("a MOM", ("a1", "a2")), ("b MR", ("b1", "b2")), ("c PULSE", ("c1", "c2")), ("r1 Kalman", ("r1",))):
            rs = [r for r in recs if r["signal"] in sigs]
            pos = sum(1 for r in rs if ((r["rows"].get("HL_TT_SLIP") or {}).get("mean_net") or 0) > 0)
            best = max(rs, key=lambda r: (r["rows"].get("HL_TT_SLIP") or {}).get("t_gate") if (r["rows"].get("HL_TT_SLIP") or {}).get("t_gate") is not None else -1e9)
            L.append(f"| {fam} | {len(rs)} | {pos} | {f((best['rows'].get('HL_TT_SLIP') or {}).get('t_gate'),2)} ({best['variant']}) | {sum(1 for r in rs if V(r).get('train_pass'))} | {sum(1 for r in rs if V(r).get('edge_pass'))} |")
        L.append("")
        top = sorted(recs, key=lambda r: -((r["rows"].get("HL_TT_SLIP") or {}).get("t_gate") if (r["rows"].get("HL_TT_SLIP") or {}).get("t_gate") is not None else -1e9))[:5]
        L.append(f"### {coin}: top 5 variants by train t_gate on HL_TT_SLIP")
        for r in top:
            v = V(r); L += ["", f"**{r['variant']}** {v.get('compliance','')} | tier: {v['tier']} | Holm p (m=126) {f(r.get('holm_p'),4)}, per-coin Holm (m=42) {f(r.get('holm_p_coin_m42'),4)} | zero-volume fill/exit share {f(r.get('zero_volume_fill_or_exit_share'),4)} | exit shares {json.dumps(r.get('exit_reason_share'))}"]
            for row in ROWS:
                L.append(f"- train {row}: {cell(r['rows'].get(row))}")
            p = r["rows"].get("HL_TT_SLIP") or {}
            L.append(f"- train risk (gate row): worst trade {f(p.get('worst_trade'),4)}, p1 trade {f(p.get('p1_trade'),4)}, loss days>=2% {p.get('loss_days_ge_2pct')}, by side {json.dumps(p.get('by_side'))}")
            fu = r["rows"].get("HL_TT_SLIP_FUND") or {}
            L.append(f"- train funding row: {cell(fu, False)} covered share {f(fu.get('funding_covered_share'),4)}")
            h = hmap.get(f"{coin}:{r['variant']}")
            if h:
                for row in ROWS: L.append(f"- holdout {row}: {cell(h['rows'].get(row), False)}")
                hp_ = h["rows"].get("HL_TT_SLIP") or {}; hf = h["rows"].get("HL_TT_SLIP_FUND") or {}
                L.append(f"- holdout risk: worst {f(hp_.get('worst_trade'),4)}, p1 {f(hp_.get('p1_trade'),4)}, loss days>=2% {hp_.get('loss_days_ge_2pct')}, by side {json.dumps(hp_.get('by_side'))}; funding row covered share {f(hf.get('funding_covered_share'),4)}")
            L.append(f"- verdict gates: {json.dumps({k: v.get(k) for k in ('train_pass','holdout_confirm','range_gate','winsorised_gate','robust_2x','edge_pass','cost_fragile','bad_print_sensitive','team_floor_pass','tradable_candidate')})}")
        L.append("")
        pas = [r for r in recs if V(r).get("edge_pass") or V(r).get("train_pass")]
        L.append(f"### {coin}: variants with train gates passed or research pass: {', '.join(r['variant'] + ' -> ' + V(r)['tier'] for r in pas) or 'none'}")
        L.append("")
    open(os.path.join(ROOT, "results-summary.md"), "w").write("\n".join(L) + "\n"); print("wrote results-summary.md")
if __name__ == "__main__": main()
