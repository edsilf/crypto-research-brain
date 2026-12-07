#!/usr/bin/env python3
"""Batch 07: Holm over the primary holdout one-sided p-values (m=11; item 3 has 2 co-primaries). Sets G5, final verdict, ledger rows, summary."""
import os, json, sys, datetime as dt, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import b07lib as L
BT = L.BT
ITEMS = [(1, "stablecoin-supply"), (2, "coinbase-premium"), (3, "xs-momentum"), (4, "fear-greed"), (6, "15m-reversal"), (9, "mstr-8k"), (10, "ethbtc-rotation"), (11, "liquidation-proxy"), (12, "hash-ribbons"), (13, "sol-dex-volume")]
R = {}; keys = []; ps = []
for i, f in ITEMS:
    fo = os.path.join(BT, f"2026-12-03-b07-{f}"); r = json.load(open(os.path.join(fo, "results.json"))); R[i] = (fo, r)
    if i == 3:
        for k, p in r["coprimary_p_one"].items(): keys.append((i, k)); ps.append(p)
    else: keys.append((i, r["primary"])); ps.append(r["p_one_sided"])
adj = L.holm(ps); H = {k: dict(p_one=p, holm_p=a) for k, p, a in zip(keys, ps, adj)}
now = dt.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z"); summary = []
for i, (fo, r) in R.items():
    mine = {k[1]: v for k, v in H.items() if k[0] == i}
    def upd(g, name):
        g["G5_batch_holm"] = bool(mine[name]["holm_p"] < 0.05)
    if i == 3:
        for nm in r["gates"]: upd(r["gates"][nm], nm)
        vb = {nm: ("FAIL" if any(v is False for v in g.values()) else ("BLOCKED" if any(v is None for v in g.values()) else "PASS")) for nm, g in r["gates"].items()}
        r["verdict_by_coprimary"] = vb; r["verdict"] = "PASS" if "PASS" in vb.values() else ("FAIL" if all(v == "FAIL" for v in vb.values()) else "BLOCKED")
    else:
        upd(r["gates"], r["primary"]); g = r["gates"]
        v = "FAIL" if any(x is False for x in g.values()) else ("BLOCKED" if any(x is None for x in g.values()) else "PASS")
        if v == "PASS" and r.get("blocked_reasons"): v = "BLOCKED"
        r["verdict"] = v
    r["blocked_reasons"] = [] if r["verdict"] == "FAIL" else r.get("blocked_reasons", [])
    r["status"] = "rejected-for-money" if r["verdict"] == "FAIL" else r["status"]; r["holdout_pass"] = r["verdict"] == "PASS"
    r["batch_holm"] = dict(m=len(ps), family="batch 07 primaries (item 3: 2 co-primaries)", this_item={k: v for k, v in mine.items()}, all={f"item{k[0]}:{k[1]}": v for k, v in H.items()})
    r["verdict_note"] = "final after batch Holm (G5). " + ("Insufficient sample (unproven): holdout n < 100." if (r.get("trade_count") or 0) < 100 else "")
    r["runs"][-1]["verdict"] = r["verdict"]
    r["cost_amendment"] = "Batch Amendment 1 (Kraken PF) " + L.AMEND
    if os.path.exists(os.path.join(fo, "results_PF70_superseded.json")):
        r["holdout_view_disclosure"] = "Holdout first evaluated at PF 70 (results_PF70_superseded.json, run_PF70_superseded.log); re-run once after batch Amendment 1 to re-cost at the Kraken PF. Primary chosen by fit gross t (cost-independent), so nothing was re-selected. Second view disclosed."
    if i == 6: r["arm_T_note"] = "Kraken trade fetch stopped at 23:24 MST to finish the batch; Arm T windows shortened per plan (BTC 2026-11-02..11-06 00:30 UTC, 386 bars; ETH ..11-14 12:00, 1200 bars; SOL ..11-18 19:30, 1614 bars); see arm_T_windows."
    nt = r.get("trade_count"); net = r.get("mean_net_bps"); t = r.get("t_stat")
    led = dict(date=now, test=f"B07 item {i}: {r['method'].split(': ',1)[1][:90]}", folder=os.path.basename(fo), data_range=f"fit {r['fit_window']['start'][:10]}..{r['fit_window']['end'][:10]}; holdout {r['test_window']['start'][:10]}..{r['test_window']['end'][:10]}",
               n=f"holdout {nt}", metrics=f"primary {r['primary']}; net {net:.2f} bps/{'wk excess' if i in (3, 10) else 'trade'} at PF 70; holdout random/placebo p {json.dumps(r.get('random_entry', {}).get('holdout_p') if i not in (3,) else {k: v['holdout']['rand_p'] for k, v in r['rows'].items()})}; Holm p {json.dumps({k: round(v['holm_p'], 4) for k, v in mine.items()})}; DSR {r.get('dsr')}; PBO {r.get('pbo')}",
               t_stat=f"{t:.2f}" if t is not None else "not measured", verdict=r["verdict"] + (" (insufficient sample)" if (nt or 0) < 100 else ""))
    r["runs"][-1]["ledger"] = [led]
    L.write_json(fo, r)
    with open(os.path.join(fo, "results.md"), "a") as fh:
        fh.write(f"\n## Final (batch Holm, {now})\nHolm over {len(ps)} batch primaries: {json.dumps(mine)}. Gates: {json.dumps(r['gates'])}. **Final verdict: {r['verdict']}**. {r['verdict_note']}\n")
    subprocess.run([sys.executable, os.path.join(BT, "_shared", "ledger_append.py"), fo], check=True)
    summary.append((i, os.path.basename(fo), r["primary"], nt, net, t, r["verdict"], mine))
json.dump(dict(computed_at=now, holm=[dict(item=k[0], primary=k[1], **v) for k, v in H.items()]), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch_holm.json"), "w"), indent=1)
for s in summary: print(s)
