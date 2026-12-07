"""CB-5 report writer (REPORT-SPEC-CB5-2026-12-06.md): results.md, results.json, regime split chart. Reads the train/holdout outputs and the coin dict; never changes a verdict."""
import os, sys, json, csv, time, hashlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "_harness"))
import numpy as np
import hx_core as H, hx_gates as G, hx_pool as P
import cb5_labels as L, cb5_venues as V, cb5_whatif as WI, cb5_bh_fix as BH

FAMS = ["EMA", "DON", "TSMOM"]; FAMNAME = {"EMA": "EMA fast/slow cross (R1)", "DON": "Donchian close breakout (R2)", "TSMOM": "TSMOM vol-target (R5)"}
STUDY = os.path.dirname(HERE)
WHATIF_COINS = ["BTC", "ETH", "SOL", "LTC", "ETC", "BCH-2"]

def sha(p):
    with open(p, "rb") as f: return hashlib.sha256(f.read()).hexdigest()

def controls_summary(study=STUDY):
    d = os.path.join(study, "controls-v3"); out = dict(files={}, summary={}, harness_labels=[], validated=None)
    for k, tag in (("rule", "rule-B2000-n200"), ("sens", "sens-B2000-n200")):
        p = os.path.join(d, f"controls-v3-{tag}.json")
        if not os.path.exists(p):
            if k == "rule": sys.exit(f"REFUSED: {p} is missing; the harness validation must exist before any run")
            continue
        j = json.load(open(p)); out["files"][k] = (os.path.relpath(p, study), sha(p)); out["summary"][k] = {c: {a: b for a, b in v.items() if a != "per_trial"} for c, v in j["controls"].items()}
        out["summary"][k]["_meta"] = dict(cost=j["cost"], bars=j["bars"], labels=j["harness_labels"], validated=j["harness_validated"])
        if k == "rule": out["harness_labels"] = j["harness_labels"]; out["validated"] = j["harness_validated"]
    return out

# ------------------------------------------------------------------ formatting
def pc(x, d=2): return "not measured" if x is None or (isinstance(x, float) and x != x) else f"{100 * x:.{d}f}%"
def nf(x, d=3): return "not measured" if x is None or (isinstance(x, float) and x != x) else f"{x:.{d}f}"
def usd(x): return "n/a" if x is None else f"${x:,.2f}"
def table(hdr, rows): return "\n".join(["| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)] + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows])

def stats_row(label, s):
    return [label, s["n"], pc(s["win_rate"]), pc(s["total_return"]), pc(s["max_dd"]), nf(s["sharpe"]), nf(s["t_trade"]), nf(s["t_cluster"]), pc(s["mean_net"], 3)]
STH = ["row", "trades", "win rate", "total return", "max drawdown", "Sharpe (ann.)", "t (trade)", "t (14-day cluster)", "mean net per trade"]

def read_csv(p):
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []

def regime_tables(rows):
    """before and after fees by Rising / Sideways / Falling / Unlabeled; per-trade mean, win rate (after fees), compounded roe total"""
    out = []
    for lab in ("Rising", "Sideways", "Falling", "Unlabeled"):
        r = [x for x in rows if x["regime"] == lab]
        if not r: out.append((lab, 0, None, None, None, None, None)); continue
        nb = np.array([float(x["net_before_fee"]) for x in r]); na = np.array([float(x["net_1x"]) for x in r])
        rb = np.prod(1 + np.array([float(x["roe_at_entry"]) * (float(x["net_before_fee"]) / float(x["net_1x"])) if float(x["net_1x"]) != 0 else 0.0 for x in r])) - 1
        out.append((lab, len(r), float(nb.mean()), float(na.mean()), float((na > 0).mean()), float(np.prod(1 + np.array([float(x["roe_at_entry"]) for x in r])) - 1), float(rb)))
    return out

def make_chart(tabs, path):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 2, figsize=(13, 4.5), sharey=True)
    for ax, blk in zip(axs, ("A", "B")):
        labs = ["Rising", "Sideways", "Falling"]; w = 0.12; x = np.arange(len(labs))
        for i, fam in enumerate(FAMS):
            t = {r[0]: r for r in tabs.get((fam, blk), [])}
            bf = [100 * (t[l][2] or 0.0) if l in t and t[l][1] else 0.0 for l in labs]; af = [100 * (t[l][3] or 0.0) if l in t and t[l][1] else 0.0 for l in labs]
            ax.bar(x + (2 * i - 2.5) * w, bf, w, label=f"{fam} before fees"); ax.bar(x + (2 * i - 1.5) * w, af, w, label=f"{fam} after fees")
        ax.set_xticks(x); ax.set_xticklabels(labs); ax.axhline(0, color="k", lw=0.6); ax.set_title(f"CB-5 picks, Block {blk}: mean net per trade by mood (descriptive)"); ax.set_ylabel("% per trade")
    axs[0].legend(fontsize=6); fig.tight_layout(); fig.savefig(path, dpi=110); plt.close(fig)

# ------------------------------------------------------------------ the report
def write_report(coins, out, study, chs, chart_path=None, ctl=None):
    tr = json.load(open(os.path.join(out, "train.json"))); ho = json.load(open(os.path.join(out, "holdout.json"))) if os.path.exists(os.path.join(out, "holdout.json")) else None
    ctl = ctl or controls_summary(study); venues = V.load_venues(); ranked, unranked = V.rank_venues(venues); chart_path = chart_path or "<brain-root>/findings/market-regimes/charts/cb5_regime_split.png"
    lab = L.verdict_labels(block="B" if ho else "A", validated=bool(ctl["validated"]), power_marginal=(L.POWER_MARGINAL in ctl["harness_labels"]))
    T = [f"# CB-5 results: four-gate trend harness on EMA cross, Donchian and TSMOM (backtest only, {time.strftime('%Y-%m-%d %H:%M %Z')})", "",
         "Labels on every verdict line: " + "; ".join(lab) + ". Long/short configs: " + L.LS_NOT_EXEC + ". Long/flat configs have no per-trade stop, so nothing here goes to paper.", "",
         f"Study CODE-HASHES sha256 {chs}. DSR N at launch = {tr['n_launch']}. {L.GATE_CONST}. Every bar-permutation p below carries the note: \"{L.PERM_NOTE}\".", ""]
    # harness validation
    T += ["## 0. Harness validation (synthetic controls v3, B = 2,000, Holm m = 15 as the pass condition)", ""]
    for k in ("rule", "sens"):
        if k not in ctl["summary"]: T.append(f"- {k}: not run / not measured"); continue
        m = ctl["summary"][k]; T.append(f"- **{m['_meta']['cost']['label']}** (round trip {100 * m['_meta']['cost']['rt']:.6f}%): " + "; ".join(f"{c} adjusted {m[c]['adjusted_passes']}/{m[c]['trials']} ({pc(m[c]['adjusted_rate'])}, Wilson {pc(m[c]['wilson95_adjusted'][0])} to {pc(m[c]['wilson95_adjusted'][1])}), raw-threshold {m[c]['raw_passes']}/{m[c]['trials']}" for c in ("R3", "R3b", "R4")) + f"; labels: {m['_meta']['labels'] or 'none'}. File {ctl['files'][k][0]} sha256 {ctl['files'][k][1]}")
    T.append("")
    # train
    T += ["## 1. Train (Block A, 2017-01-01 to 2023-12-31 UTC): family picks", ""]
    gr = {fam: G.make_grid(fam) for fam in FAMS}; cfgs = {fam: gr[fam][tr["families"][fam]["pick"]["idx"]] for fam in FAMS}
    rows_by = {}
    for fam in FAMS:
        f = tr["families"][fam]; cfg = cfgs[fam]; ls = cfg["ls"]
        T += [f"### {FAMNAME[fam]}: pick {cfg['name']} {'(long/short: ' + L.LS_NOT_EXEC + ')' if ls else '(long/flat)'}", "",
              f"Plateau check: {'passed' if f['pick']['passed'] else 'not passed'} (plateau score {nf(f['pick']['plateau_score'])}, own score {nf(f['pick']['own_score'])}; reported, not a gate). Pooled P2 {L.p_text(f['perm']['p'])}; Holm over 3 families: {nf(f['holm_p_family'], 4)}. "
              f"DSR at launch N {tr['n_launch']}: {nf(f['dsr']['dsr'])}; at 371: {nf(f['dsr_alt']['371']['dsr'])}; at 74: {nf(f['dsr_alt']['74']['dsr'])}; at 1: {nf(f['dsr_alt']['1']['dsr'])}. PBO {nf(f['pbo'].get('pbo'))}. Circular-shift timing control p = {nf(f['circ']['p'], 4)} (preserves volatility clustering).", ""]
        s = V.block_stats(cfg, coins, "A"); sb = V.block_stats(cfg, V.with_cost(coins, zero=True), "A"); s2 = V.block_stats(cfg, coins, "A", 2.0)
        both = BH.buy_and_hold_both(coins, "A", 1.0); bhx, bhh = both["corrected"], both["harness"]
        T += [table(STH, [stats_row("pick, before fees", sb), stats_row("pick, after fees (Kraken-primary, pass/fail)", s), stats_row("pick, after fees x2", s2)]), "",
              f"Buy-and-hold baseline (equal-sleeve, same coins, Block A): total return {pc(bhx['total_return'])} with entry and exit cost; harness entry-only figure {pc(bhh['total_return'])}. {BH.CORRECTION_NOTE} Max drawdown {pc(bhx['max_dd'])}, Sharpe {nf(bhx['sharpe'])}.", "",
              "Team gates: " + ", ".join(f"{k} {'pass' if v else 'FAIL'}" for k, v in f["team_gates"].items() if k != "passed") + f". Per-coin chain requirement (>= 1 chain passes G1-G4 with Holm-adjusted G2 and G4): {'met' if f['chain_requirement_met'] else 'not met'}. **Status: {f['status']}.**", ""]
        rows_by[("A", fam)] = (cfg, s)
    # per-coin chains
    T += ["## 2. Per-coin four-gate chains (B2 = B4 = 2,000; Holm m = 15; adjusted p is the pass condition)", "", f"Note on every p: {L.PERM_NOTE}.", ""]
    hdr = ["family", "series", "G1", "G2 raw p", "G2 Holm p", "G3", "G4 raw p", "G4 Holm p", "G4 threshold", "chain pass"]
    rows = []
    for k, v in tr["coin_chains"].items():
        fam, name = k.split("|"); rows.append([fam, name, v["g1"], nf(v["p2_raw"], 5), nf(v["p2_adj"], 5), v["g3"], nf(v["p4_raw"], 5), nf(v["p4_adj"], 5), v["thr4"], "PASS" if v["passed_all_adjusted"] else "no"])
    T += [table(hdr, rows), ""]
    # holdout
    if ho:
        T += ["## 3. Holdout (Block B, 2024-01-01 UTC to the last bar), run once. " + L.BLOCK_B, ""]
        for fam in FAMS:
            h = ho["families"][fam]; cfg = cfgs[fam]
            sB = V.block_stats(cfg, coins, "B"); sBb = V.block_stats(cfg, V.with_cost(coins, zero=True), "B"); sB2 = V.block_stats(cfg, coins, "B", 2.0)
            T += [f"### {FAMNAME[fam]}: pick {h['pick']} ({h['status']})", "", table(STH, [stats_row("pick, before fees", sBb), stats_row("pick, after fees (Kraken-primary)", sB), stats_row("pick, after fees x2", sB2)]), "",
                  f"Baseline buy-and-hold Block B: {pc(h['bh_with_exit']['total_return'])} with entry and exit cost; harness entry-only {pc(h['bh_harness_entry_only']['total_return'])}. {BH.CORRECTION_NOTE} Circular-shift p = {nf(h['circ']['p'], 4)}. Gates T1-T3 and T7: " + ", ".join(f"{k} {'pass' if v else 'FAIL'}" for k, v in h["team_gates_T1_T3_T7"].items() if k != "passed") + f". {h.get('insufficient') or ''}", ""]
            rows_by[("B", fam)] = (cfg, sB)
    # venues
    T += ["## 4. Before fees, after fees and venues (same position paths; only the cost per side changes)", "",
          f"Binance.US Advanced is a full row labelled \"{L.BINANCE_US_STATUS}\" (the Owner, 2026-12-06 5:26 PM MST via Lead Brain), ranked by fee among jurisdiction-usable venues. Kraken stays the pass/fail venue. {L.VENUE_NOT_GATE}. Ranked jurisdiction-usable, rising taker fee: " + ", ".join(f"{i}. {v['name']} {100 * v['taker']:.3f}%" for i, v in enumerate(ranked, 1)) + ". Not ranked (the Owner’s jurisdiction not confirmed): " + ", ".join(f"{v['name']} {100 * v['taker']:.3f}%" for v in unranked) + ". Fee tiers, sources and dates: code/cb5_venue_fees.json.", ""]
    ftab = table(["venue", "taker fee", "maker (not used)", "tier", "source", "the Owner’s jurisdiction", "status"], [[v["name"], f"{100 * v['taker']:.3f}%", f"{100 * v['maker']:.3f}%", v["tier"], v["source"], v["jurisdiction"], v["status"]] for v in ranked + unranked]); T += [ftab, ""]
    for (blk, fam), (cfg, _) in rows_by.items():
        vr = V.venue_rows(cfg, coins, blk)
        T += [f"**{FAMNAME[fam]} {cfg['name']}, Block {blk}**", "", table(["row", "fee per side", "status"] + STH[1:], [[r["label"], "per coin" if r["fee"] is None else f"{100 * r['fee']:.3f}%", r["status"]] + stats_row("", r["stats"])[1:] for r in vr]), ""]
    # what-if
    T += ["## 5. What if I had started: $1,000 on 2025-12-06, 2024-06-06, 2021-12-06 and 2017-01-01 (10 years = registered window start, or the coin's first bar)", "",
          f"Windows end at the close of the last daily bar in the locked snapshot (bar opened {WI.ts_date(max(int(v['ts'][-1]) for v in coins.values()))} UTC). Position path = the frozen pick's own path from the continuous run; after fees = Kraken-primary per coin; buy-and-hold pays entry and exit. Windows include Block B (seen) bars. Descriptive only. Cells read {L.NOT_APPLICABLE} where a coin has no bar on or before the window start.", ""]
    wv = ranked + unranked
    def wi_table(title, grid_p, grid_b):
        hdr = ["window (start to end)", "subject", "before fees", "after fees", "after fees x2"] + [v["name"] for v in wv]; rows = []
        for w, _ in WI.WINDOWS:
            for subj, g in (("pick", grid_p), ("buy-and-hold (entry+exit)", grid_b)):
                c = g[w]; r0 = c["rule"]
                span = f"{w} ({r0.get('start')} to {r0.get('end')})" if r0["status"] == "ok" else f"{w} ({L.NOT_APPLICABLE})"
                cell = lambda x: usd(x["value"]) if x["status"] == "ok" else L.NOT_APPLICABLE
                rows.append([span, subj, cell(c["before"]), cell(c["rule"]), cell(c["rule2x"])] + [cell(c["venue:" + v["name"]]) for v in wv])
        return [f"**{title}**", "", table(hdr, rows), ""]
    for fam in FAMS:
        cfg = cfgs[fam]; gp = WI.whatif_grid(coins, cfg, wv); gb = WI.whatif_grid(coins, None, wv, entry_only_bh=True)
        T += wi_table(f"{FAMNAME[fam]} {cfg['name']}: pooled equal-sleeve", gp, gb)
        T.append("Buy-and-hold, harness entry-only figure (after fees, no exit cost): " + "; ".join(f"{w} {usd(gb[w]['rule_entry_only']['value']) if gb[w]['rule_entry_only']['status'] == 'ok' else L.NOT_APPLICABLE}" for w, _ in WI.WINDOWS) + ". " + BH.CORRECTION_NOTE); T.append("")
        for nm in WHATIF_COINS:
            if nm not in coins: continue
            T += wi_table(f"{FAMNAME[fam]} {cfg['name']}: {nm} alone", WI.whatif_grid(coins, cfg, wv, only=[nm]), WI.whatif_grid(coins, None, wv, only=[nm]))
    # per coin table
    T += ["## 6. Per-series table for each pick (after fees, Kraken-primary)", ""]
    for fam in FAMS:
        cfg = cfgs[fam]; rows = []
        for nm, v in coins.items():
            for blk in ("A", "B"):
                a0, a1 = P._span(v, blk)
                if a1 <= a0: rows.append([nm, blk, "not measured: no bars in this block"] + [""] * 8); continue
                s = V.block_stats(cfg, {nm: v}, blk); rows.append(stats_row(nm, s)[:1] + [blk] + stats_row(nm, s)[1:])
        T += [f"**{FAMNAME[fam]} {cfg['name']}**", "", table(["series", "block"] + STH[1:], rows), ""]
    # sides and regimes
    T += ["## 7. Long/short split (L/S picks) and Rising / Sideways / Falling split (REGIME-RULE View 1, descriptive)", ""]
    tabs = {}
    for fam in FAMS:
        for blk, nm in (("A", "train"), ("B", "holdout")):
            rows = read_csv(os.path.join(out, f"per-trade-{nm}-{fam}.csv"))
            if not rows: continue
            if cfgs[fam]["ls"]:
                sd = {s: [float(r["net_1x"]) for r in rows if r["side"] == s] for s in ("long", "short")}
                T.append(f"{FAMNAME[fam]} Block {blk} side split: " + "; ".join(f"{s} n {len(x)}, mean net {pc(float(np.mean(x)), 3) if x else 'not measured'}" for s, x in sd.items()) + ". Short side: paper shorts, no borrow or funding modelled; " + L.LS_NOT_EXEC + ".")
            tabs[(fam, blk)] = regime_tables(rows)
            T += [f"{FAMNAME[fam]} Block {blk} by mood:", "", table(["mood", "trades", "mean net before fees", "mean net after fees", "win rate (after)", "total after fees (compounded on sleeve equity)", "total before fees"],
                  [[r[0], r[1] if r[1] >= 30 or r[1] == 0 else f"{r[1]} (too few to judge)", pc(r[2], 3), pc(r[3], 3), pc(r[4]), pc(r[5]), pc(r[6])] for r in tabs[(fam, blk)]]), ""]
    try:
        make_chart(tabs, chart_path); T.append(f"Chart: {chart_path}")
    except Exception as e: T.append(f"Chart not written ({type(e).__name__}: {e})")
    T += ["", "## 8. Not measured and open", "- Short-side costs (spot venue); historical Kraken spreads (one 2026-12-03 snapshot used for all years); " + L.COST_SNAP + ".",
          "- " + L.FLAT_SLEEVES + ". " + L.SURVIVORSHIP + ". Venue availability per coin was not checked venue by venue.", f"- Files: {out}/train.json, holdout.json, per-trade-train-<family>.csv, per-trade-holdout-<family>.csv, equity-train-<family>.json."]
    open(os.path.join(out, "results.md"), "w").write("\n".join(T) + "\n"); jdump_summary(out, tr, ho, ctl)

def jdump_summary(out, tr, ho, ctl):
    s = dict(n_launch=tr["n_launch"], families={f: dict(status=tr["families"][f]["status"], train_gates_passed=tr["families"][f]["train_gates_passed"]) for f in FAMS}, harness_validated=ctl["validated"], harness_labels=ctl["harness_labels"], holdout_run=bool(ho))
    json.dump(s, open(os.path.join(out, "results.json"), "w"), indent=1)
