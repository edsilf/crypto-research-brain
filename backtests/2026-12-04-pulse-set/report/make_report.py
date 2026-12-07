"""Pulse-set report layer (formatting + report-layer DSR only; NO new signal, cost, control or gate is computed here).
Reads results-train.json, results-holdout.json, results-slices.json, results/<block>-<VAR>-daily.csv written by the locked run_pulse.py.
Applies Overseer 3 conditions C1, C2, C3, C5, C7 (review b1734c62 / addendum 1f9c413a). DSR at N=314 calls the locked round-2 stats.dsr with the saved var_sharpe_across_8.
Usage: python make_report.py  -> ../results.md"""
import sys, json, hashlib
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; BASE = HERE.parent
sys.path.insert(0, str(BASE.parent / "round2-2026-12" / "code")); sys.path.insert(0, str(BASE / "code"))
import stats as ST
N_BIND = 330                      # highest cumulative DSR n_trials: four-mood RUN COMPLETE row (PREREG-LOG 11:51 MST, cumulative 330; floor 314 from shorts-futures/phi/winter-cycle)
VARS = ["VS-4h", "VS-1d", "QL-4h", "QL-1d", "DV-4h", "DV-1d", "TK-4h", "TK-1d"]
KR = {"BTC": 0.01657, "ETH": 0.01626, "SOL": 0.01630}   # O3's recomputed figures; the file prints the code's own values from the cost CSV too

def load(b):
    p = BASE / f"results-{b}.json"
    return json.load(open(p)) if p.exists() else None

def daily(b, n):
    f = BASE / "results" / f"{b}-{n}-daily.csv"
    if not f.exists(): return None
    s = pd.read_csv(f, index_col=0).iloc[:, 0]; return s

def dsr_at(b, fam, n_trials):
    ser = {n: daily(b, n) for n in VARS}; ser = {n: s for n, s in ser.items() if s is not None}
    if not ser: return {}
    idx = sorted(set().union(*[set(s.index) for s in ser.values()]))
    out = {}
    for n in VARS:
        if n not in ser: out[n] = None; continue
        x = ser[n].reindex(idx).fillna(0.0).values
        out[n] = ST.dsr(x, n_trials, fam["var_sharpe_across_8"]).get("dsr")
    return out

def f(x, k=6):
    if x is None: return "not measured"
    if isinstance(x, (int, np.integer)): return str(x)
    return f"{x:.{k}g}"

def pct(x, k=4):
    return "not measured" if x is None else f"{x:.{k}g}%"

def block_section(b, R, flags):
    fam = R["family"]; V = R["variants"]; d314 = dsr_at(b, fam, N_BIND); d314b = dsr_at(b, fam, 314)
    L = []
    L.append(f"## {b.upper()} block ({'tuning window; SCREEN' if b == 'train' else 'ONE-SHOT holdout; INFORMATION-ONLY / SCREEN; Block B fully seen'})\n")
    if b == "holdout": L.append("Holdout universe adds 5 coins absent from train (BONK, PEPE, POL, TRUMP, WIF: 143 raw VS-4h holdout signals), so train and holdout are not the same coin set (C1e).\n")
    L.append("### Main table (Kraken primary PASS/FAIL cost, taker-taker; book = round-2 engine, 0.5% risk, 2% daily stop, max 5 open)\n")
    L.append("| variant | scored trades | win rate | total return (book) | max drawdown | Sharpe (daily, ann. sqrt365) | cluster t (clusters) | mean net/trade | C1 vol-matched p | C2 random-entry p | C3 shuffled-timing p | Holm8 | DSR n=8 | DSR n=219 | DSR n=314 | DSR n=330 (binding) | status |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for n in VARS:
        r = V[n]; pf = r["rows"]["pf"]; bk = r.get("book_pf") or {}; cp = r.get("ctrl_ps") or {}
        nm = str(r.get("status", "")).startswith("NOT MEASURED")
        if nm: L.append(f"| {n} | not measured | not measured | not measured | not measured | not measured | not measured | not measured | p=1 (slot kept) | p=1 | p=1 | {f(r.get('holm8'))} | not measured | not measured | not measured | not measured | NOT MEASURED (taker data absent: no complete MANIFEST.tsv logged before train; C4) |"); continue
        cnt = pf["n"]
        if cnt < 100: st = f"INSUFFICIENT SAMPLE (n={cnt}), not evidence for or against; count flag {flags.get(n)}. Other columns shown, not interpreted (C2)"
        else:
            g = dict(r["gates"]); g.pop("passed", None); g["G6_dsr330>=0.95 (binding)"] = (d314.get(n) is not None and d314[n] >= 0.95)
            bad = [k for k, v in g.items() if not v and k != "G6_dsr219>=0.95"]
            st = "all gates pass at binding count (SCREEN: candidate only)" if not bad else "gates not met: " + ", ".join(bad)
            if r["gates"].get("G6_dsr219>=0.95") and not g["G6_dsr330>=0.95 (binding)"]: st += " [G6 passes at 219, FAILS at 330]"
        L.append(f"| {n} | {cnt} | {f(pf.get('win'))} | {pct(bk.get('net_pct'))} | {pct(bk.get('max_drawdown_pct'))} | {f(bk.get('sharpe_ann_sqrt365'))} | {f(pf.get('t'))} ({pf.get('n_clusters')}) | {f(pf.get('mean'))} | {f(cp.get('C1'))} | {f(cp.get('C2'))} | {f(cp.get('C3'))} | {f(r.get('holm8'))} | {f(r.get('dsr8'))} | {f(r.get('dsr219'))} | {f(d314b.get(n))} | {f(d314.get(n))} | {st} |")
    L.append(f"\nFamily: Holm m={fam['holm_m']}; set PBO (CSCV S=16) = {f(fam['pbo'].get('pbo'))}; var of Sharpe across 8 = {f(fam['var_sharpe_across_8'])}; DSR n_trials coded {fam['n_trials']}; report-layer DSR at 314 and {N_BIND} uses the same var_sharpe and the locked stats.dsr. Not-measured series: {fam['not_measured_series']}.\n")
    L.append("### Cost rows (per-trade mean net on equity, cluster t, n). Kraken PASS/FAIL is the only verdict row; bus_tt / bus_tt_2x are SENSITIVITY ONLY (Coinbase prices with a Binance.US fee and Kraken spread proxy) and never feed a verdict (C5)\n")
    L.append("| variant | gross | PASS/FAIL (pf) | pf2x | maker (sens.) | bus_tt (SENS.) | bus_tt_2x (SENS.) | ref 0.70% | ref 1.40% |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for n in VARS:
        r = V[n]
        if str(r.get("status", "")).startswith("NOT MEASURED"): L.append(f"| {n} | not measured | | | | | | | |"); continue
        c = lambda k: (lambda x: f"{f(x.get('mean'))} (t {f(x.get('t'))}, n {x.get('n')})")(r["rows"].get(k, {"n": 0}))
        L.append(f"| {n} | {c('gross')} | {c('pf')} | {c('pf2x')} | {c('maker')} | {c('bus_tt')} | {c('bus_tt_2x')} | {c('ref070')} | {c('ref140')} |")
    L.append("\n### Secondaries, bootstrap, skips (C7)\n")
    L.append("| variant | BTC/ETH/SOL only (n, mean, t) | ex-lowerbound8 (n, mean, t) | bootstrap 95% CI of mean | raw signals in block | skips (cap / min notional / R:R / other) | open at end |")
    L.append("|---|---|---|---|---|---|---|")
    for n in VARS:
        r = V[n]
        if str(r.get("status", "")).startswith("NOT MEASURED"): L.append(f"| {n} | not measured | not measured | not measured | not measured | not measured | not measured |"); continue
        s2 = lambda k: (lambda x: f"{x.get('n')}, {f(x.get('mean'))}, {f(x.get('t'))}")(r.get(k, {}))
        bs = r.get("bootstrap") or {}
        L.append(f"| {n} | {s2('BTC_ETH_SOL')} | {s2('ex_lowerbound8')} | {bs.get('ci95')} | {r.get('raw_signals_in_block')} | {json.dumps(r.get('skips'))} | {(r.get('book_pf') or {}).get('open_at_end')} |")
    L.append("\n### Verdict lines (as built by the locked code)\n")
    for n in VARS: L.append(f"- {V[n]['verdict_line']}")
    L.append("")
    return L

def main():
    tr, ho = load("train"), load("holdout")
    ap = json.load(open(BASE / "APPENDIX-A-signal-counts.json")); flags = {n: ap[n].get("flag") for n in VARS if n in ap}
    sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    L = ["# Pulse set results (PULSE-VOLSPIKE, PULSE-QUIETLOUD, PULSE-DIVERGE, PULSE-TAKER; 4h and 1d)\n"]
    L.append("**BACKTEST ONLY. No paper, no live, no orders, no funds. SCREEN / information-only: nothing here is confirmed.**\n")
    L.append("## Labels (C1) that apply to every line below\n")
    L += ["- (a) Path contamination: the builder viewed round-2 P-4h/P-1d Block A and Block B outcomes before writing these rules (PREREG D3).",
          "- (b) SURVIVORSHIP: 2026 27-coin list; eligibility point-in-time, membership not (inflates results). Block A mixed: 2022-23 seen, pre-2022 not verified.",
          "- (c) INTERIM to 2027-01-01 (END_EXCL 2026-12-04 07:00 UTC). Split 2024-01-01 17:00 UTC; the split moved from 2024-01-01 00:00 UTC to 17:00 UTC at 14:16 MST on 2026-12-04 after ten-year lookback outcomes existed (D4).",
          "- (d) BACKTEST ONLY, no path to paper or live without the Owner’s own approval.",
          "- (e) Holdout universe adds 5 coins absent from train.",
          "- (f) TK lines: TKS1000 = sampled taker imbalance of the last 1,000 trades before the bar close, BTC/ETH/SOL only; 84 pilot feature rows were viewed before the prereg (D8). In this run TK is NOT MEASURED (below).",
          "- (g) DV lines: candle-volume proxy (total candle volume of the new-low bar).\n"]
    L.append("## Provenance\n")
    L += [f"- PREREG.md sha {sha(BASE/'PREREG.md')}; CODE-HASHES (CODE LOCK v2) sha {sha(BASE/'prereg'/'CODE-HASHES.sha256')}; clearance rows: Overseer 3 11:41 MST (CLEARED-WITH-CONDITIONS, review sha 1f9c413a12c7f754), Lead Brain 11:44 MST (superseding the 11:42 row, which quoted an 8-hex PREREG prefix and was refused by the guard).",
          "- Driver: run_pulse.py train, then holdout once, through the guard; guard passed with no bypass. Python: backtests/.venv (numpy 2.5.5, pandas 3.0.6, pyarrow 26.0.1, scipy 1.18.1).",
          "- Data: round-2 ten-year Coinbase snapshot (round2-2026-12/data-snapshot-10y, MANIFEST-10y.tsv verified at run time).",
          f"- Tests: ten-year window; train = first 70% by split; holdout run once. Costs: Kraken taker 2 x 0.80% + measured spread, floor 0.70% RT; 2x gate = 2 x PASS/FAIL. Edge bar: 100+ trades, cluster t > 3 (train and holdout), Holm m=8, three controls p <= 0.05, DSR >= 0.95, set PBO < 0.5.\n"]
    L.append("## C4: taker data (TK-4h, TK-1d)\n")
    L.append("TK is **NOT MEASURED** in this run (p = 1, Holm slot kept, m stays 8). No complete data/taker/MANIFEST.tsv was hashed in PREREG-LOG before the train launch (the Coinbase taker fetch was still running), and none was written for this run. A later TK-only run needs a new amendment and new clearance rows. 24 of 27 coins have no taker data by design (D6).\n")
    L.append("## C3: DSR count\n")
    L.append(f"The coded DSR gate G6 uses n_trials 219 (locked code). The binding count is the team cumulative n_trials on the launch date: **{N_BIND}** (four-mood RUN COMPLETE row, PREREG-LOG 11:51 MST, cumulative 330; the earlier floor was 314 from shorts-futures, phi-designs, winter-cycle and four-mood notes). DSR is also shown at 314 for reference. The report layer recomputes DSR at {N_BIND} with the locked stats.dsr and the same var_sharpe across the 8 variants. A pass at 219 that fails at {N_BIND} is a G6 FAIL. If another set reports first, the binding count can only be raised, not lowered.\n")
    L.append("## C5: costs\n")
    try:
        import pulse_engine as P
        cm = P.PulseCost.from_csv(BASE.parent / "round2-2026-12" / "data-snapshot-10y" / "aux" / "kraken_touch_spread_2026-12-03.csv")
        L.append("Kraken PASS/FAIL round-trip cost per coin (from the cost CSV via the locked code): " + ", ".join(f"{c} {cm.rt(c,'pf')*100:.4f}%" for c in ("BTC", "ETH", "SOL")) + f". O3 recomputed BTC 1.657%, ETH 1.626%, SOL 1.630%. Binance.US rows: " + ", ".join(f"{c} bus_tt {cm.rt(c,'bus_tt')*100:.6g}%" for c in ("BTC", "ETH", "SOL")) + ". Coins without a Kraken measurement use a labelled lower bound on the Kraken row. The 1.64% in the self-test notes is the synthetic figure, not a Kraken measurement.\n")
    except Exception as e:
        L.append(f"Per-coin Kraken figures: not measured by this script ({e}); O3's recomputed values: BTC 1.657%, ETH 1.626%, SOL 1.630%.\n")
    L.append("`results-slices.json` is built by the locked driver with CostModel (not PulseCost), so its slice books use the Kraken pf row only and omit bus_tt; the bus_tt / bus_tt_2x rows exist only in the train and holdout cost-row tables above. Slices and baselines are descriptive, not verdict rows.\n")
    L.append("## C7: R:R and skips\n")
    L.append("Every entry has stop 2 ATR and target 3 ATR, so R:R is exactly 1.5, at the 1.5 minimum with no margin. Skip counts (cap, min notional, R:R, other) per variant and block are in the 'Secondaries, bootstrap, skips' tables, so any trade lost to the floor is visible.\n")
    L.append("## C2: insufficient-sample rule\n")
    L.append("Any variant with fewer than 100 scored trades in a block is labelled INSUFFICIENT SAMPLE (n=...), not evidence for or against, with its Appendix A count flag. It is never worded FAIL or no edge. Holm m stays 8. No parameter, window or coin change follows.\n")
    L.append("Appendix A count flags (train / holdout raw signals): " + "; ".join(f"{n}: {ap[n].get('train_raw')}/{ap[n].get('holdout_raw')} {ap[n].get('flag')}" for n in VARS if n in ap) + ".\n")
    if tr: L += block_section("train", tr, flags)
    else: L.append("## TRAIN: not measured (no results-train.json)\n")
    if ho: L += block_section("holdout", ho, flags)
    else: L.append("## HOLDOUT: not measured (not run yet)\n")
    sl = BASE / "results-slices.json"
    if sl.exists():
        S = json.load(open(sl)); L.append("## Descriptive slices (Kraken pf row only; no bus_tt; not verdict rows)\n")
        L.append("| variant | slice | n | win rate | total return | max drawdown | Sharpe ann |"); L.append("|---|---|---|---|---|---|---|")
        for n in VARS:
            if S.get(n) == "NOT MEASURED" or n not in S: L.append(f"| {n} | all | not measured | | | | |"); continue
            for k, v in S[n].items(): L.append(f"| {n} | {k} | {v['n']} | {f(v.get('win_rate'))} | {pct(v.get('net_pct'))} | {pct(v.get('max_drawdown_pct'))} | {f(v.get('sharpe_ann_sqrt365'))} |")
        L.append("\n### Buy-and-hold baselines (lump sum, one PASS/FAIL round trip charged)\n"); L.append("| slice | BTC | ETH | SOL | equal-weight basket |"); L.append("|---|---|---|---|---|")
        for k, v in S["baselines"].items(): L.append(f"| {k} | {f(v.get('BTC'))} | {f(v.get('ETH'))} | {f(v.get('SOL'))} | {f(v.get('basket_eq_weight'))} (coins: {len(v.get('basket_coins', []))}) |")
        L.append("")
    L.append("## Files\n\nresults-train.json, results-holdout.json, results-slices.json, results/*-trades|fills|daily.csv, run-logs/, report/make_report.py (this file's generator). Rerun: `cd code && ../../.venv/bin/python run_pulse.py train` is blocked once results exist; to regenerate this report: `../../.venv/bin/python report/make_report.py`.\n")
    (BASE / "results.md").write_text("\n".join(L))
    print("wrote", BASE / "results.md")
if __name__ == "__main__": main()
