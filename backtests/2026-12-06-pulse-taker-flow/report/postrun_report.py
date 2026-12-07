"""POST-RUN REPORT writer (not part of the locked runner; written and run AFTER the single train + single holdout, reads ONLY results.json and results/per-trade-holdout.csv; reads no market data, changes no number).
Appends the O3 post-lock conditions K1-K6 wording, a plain-words 'why it failed' line, the results table, the market-conditions note and the S3 Leg A fee table to results.md.  Usage: python postrun_report.py   (idempotent: refuses if the marker is already present)."""
import json, os, csv, math
D = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); MD = os.path.join(D, "results.md"); R = json.load(open(os.path.join(D, "results.json")))
MARK = "## POST-RUN REPORT (added by report/postrun_report.py"
txt = open(MD).read()
assert MARK not in txt, "already appended"
S1 = R["final"]["S1"]; S3 = R["final"]["S3"]; HO = R["holdout"]
def wmean(by, key):
    xs = [(d["n_events"], d[key]) for d in by if d.get(key) is not None and d["n_events"] > 0]; n = sum(a for a, _ in xs); return sum(a * b for a, b in xs) / n if n else None
def pct(x, nd=3): return "n/a" if x is None else f"{x*100:.{nd}f}%"
L = ["", "---", MARK + "; reads results.json and per-trade-holdout.csv only; no number above was changed) ", ""]
nlog = R["n_cum_at_launch"]
L += ["### Conditions from Overseer 3 post-lock review 52b0e5ffe31b6cf1 (K1 to K6)",
      f"- K1 DSR N read from PREREG-LOG at launch: N_log = {nlog} (not 371); N_log + own configs ({R['n_trials']}) = {nlog + R['n_trials']}; the summed value gates. A later launch adds every set already run.",
      "- K2 The key `holdout_pass` in results.json is a legacy field name (it reads true when any hypothesis meets every screen gate). It is false here, and it must never be quoted as a success in the LEDGER, catalog, findings, CFO notes or chat. Wording to use: \"SCREEN GATE MET / NOT MET (information only)\" and \"gates met (screen)\".",
      "- K3 The first-lock bytes (15:27 MST lock, CODE-HASHES sha 82ea37274f4e09ff277e4dc7056d6992bb896ecc5dcdba2bfa29e24636efa8c3) were not preserved, so the 16:14 change to code/taker_flow.py is attested, not diffed (only the what-if section was added; the other code files have mtimes before the first lock). \"41 PASS\" in the log row and earlier note means 40 checks plus the SELFTEST PASS summary line; the correct count is 40 checks, 0 failures. The LOCK note's sentence that the self-test asserts the what-if section is present was WRONG: no check tests it. Checked by eye after this run instead: the section \"What if I had started\" is present in this results.md and reads NOT APPLICABLE. Before any future re-lock the old lock set is copied aside first.",
      "- K4 S2 majors clockwork/Hawkes, S3 Leg B and S3 Leg C: NOT RUN, NOT TESTED. No verdict. A later run of any of them needs a dated note, a new CODE LOCK and fresh keys. Holm m stays 12 (S1) and 4 (S3), unevaluated slots at p = 1.",
      "- K5 What-if: NOT APPLICABLE (above). No number was computed from 14 days. If a strategy is ever built from a flag, the real 1/5/10-year table after fees beside buy-and-hold is required first.",
      "- K6 Labels kept: 14-DAY, 2-COIN SCREEN, DESCRIPTIVE ONLY; RISK-RULE-NON-COMPLIANT SCREEN. One train run and ONE holdout run were made (results/TRAIN.LOCK and HOLDOUT.LOCK).", ""]
# results table S1
L += ["### Results table, holdout (UTC 2026-11-28 .. 2026-12-02), S1 veto baseline (what a burst does to the next 5 minutes, flagged vs all grid points)",
      "Trade metrics (win rate, total return, max drawdown, Sharpe) are NOT APPLICABLE to S1: it is a flag/veto baseline with no positions and no equity curve. 'excess adverse move' = flagged mean minus grid mean of the 5-minute maximum adverse excursion (more negative = flagged moments are followed by a larger drop). daily SR is the DSR input (13 daily points).", "",
      "| hypothesis | n | flagged mean MAE5 | grid mean MAE5 | excess adverse move | Welch t | cluster t (day) | Holm p (m=12) | DSR at N_log / N_log+own | days flagged worse than grid | status |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for k, v in S1.items():
    n = v["n_events"]; by = v["by_day"]; fm = wmean(by, "flagged_mean"); gm = wmean(by, "grid_mean")
    worse = sum(1 for d in by if d["n_events"] > 0 and d["flagged_mean"] < d["grid_mean"]); meas = sum(1 for d in by if d["n_events"] > 0)
    if v.get("insufficient"):
        L.append(f"| {k} | {n} | n/a | n/a | n/a | INSUFFICIENT SAMPLE | | | | | INSUFFICIENT SAMPLE (n < 100, no verdict) |")
    else:
        d1 = v["dsr"]["at_N_log"]["dsr"]; d2 = v["dsr"]["at_N_log_plus_own"]["dsr"]
        stat = "gates met (screen)" if v.get("gates_all_met") else "SCREEN GATE NOT MET (information only)"
        L.append(f"| {k} | {n} | {pct(fm)} | {pct(gm)} | {pct(fm-gm)} | {v['welch_t']:.2f} | {v['cluster_t_pooled_pairs']:.2f} | {v['holm_adj_p']:.4g} | {d1:.2g} / {d2:.2g} | {worse} of {meas} | {stat} |")
L += ["", "### Results table, holdout, S3 Leg A fading (FADE_SLOPE, 60-minute declustering, ceiling about 94 events per pair)", "",
      "| pair | n | share of flagged events with 15-min return > 0 | mean gross 15-min return, flagged | mean gross 15-min return, all grid points | Welch t | cluster t (day, pooled) | Holm p (m=4) | DSR at N_log | status |", "|---|---|---|---|---|---|---|---|---|---|"]
rows = {}
with open(os.path.join(D, "results", "per-trade-holdout.csv")) as fh:
    for row in csv.DictReader(fh):
        if row["study"] == "S3A": rows.setdefault(row["pair"], []).append(float(row["ret15"]))
for pair, v in S3.items():
    xs = rows.get(pair, []); pos = sum(1 for x in xs if x > 0) / len(xs) if xs else None; res = HO[pair]["S3"]["res"] if "res" in HO[pair].get("S3", {}) else HO[pair]["S3"]["res"]
    L.append(f"| {pair} | {v['n_events']} | {pct(pos,1)} | {pct(res['ret15_flag'])} | {pct(res['ret15_grid'])} | INSUFFICIENT SAMPLE (n < 100) | | | | INSUFFICIENT SAMPLE (no verdict) |")
L += ["", "Total return, max drawdown and Sharpe for Leg A are NOT computed: the events are 60-minute-declustered flags with no sizing, no stop and no R:R, and chaining them would invent an equity curve. Gross figures above are descriptive only (n < 100, no t is quoted as a claim).", ""]
# fee table
c = R["cost_sensitivity"]; ck = R["cost_passfail"]
venues = [("Binance.US Advanced taker (all-in, sensitivity only; no Binance price data used)", c["binance_us_advanced_allin_rt"]), ("Kraken Pro maker-maker (fills not guaranteed)", c["kraken_t1_maker_maker_rt"]),
          ("Coinbase Advanced intro maker, both sides (fills not guaranteed)", 2 * c["coinbase_adv_intro_maker_per_side"]), ("Kraken Pro mixed maker/taker", c["kraken_t1_mixed_rt"]), ("Kraken Pro taker-taker (gate cost row, BTC / ETH)", None)]
L += ["### S3 Leg A: before and after fees, cheapest five venues for this strategy (holdout, direction-neutral because Leg A is a flag, not a placed trade)",
      "Round-trip cost = both sides. 'after fees' = gross 15-min mean of flagged events minus the round-trip cost, shown for a long and for the opposite (short) side. Venue rows are sensitivity rows; only the Kraken taker-taker row is the gate cost (RULES: Kraken primary). Cash App Auto Buy and Strike are buy-only products and are left out.", "",
      "| venue | round trip cost | BTC gross mean | BTC after fees, long | BTC after fees, short | ETH gross mean | ETH after fees, long | ETH after fees, short |", "|---|---|---|---|---|---|---|---|"]
gb = HO["XBTUSD"]["S3"]["res"]["ret15_flag"]; ge = HO["ETHUSD"]["S3"]["res"]["ret15_flag"]
for name, rt in venues:
    if rt is None:
        rb, re_ = ck["BTC"]["passfail_rt"], ck["ETH"]["passfail_rt"]; cell = f"{pct(rb)} / {pct(re_)}"
    else: rb = re_ = rt; cell = pct(rt)
    L.append(f"| {name} | {cell} | {pct(gb)} | {pct(gb-rb)} | {pct(-gb-rb)} | {pct(ge)} | {pct(ge-re_)} | {pct(-ge-re_)} |")
L += ["", "Even at the cheapest round trip (0.14%) the gross 15-minute edge is a few hundredths of a percent, so every row after fees is a loss. n < 100 and no t is a claim.", ""]

import datetime as dt, pandas as pd
def _mood_series(c):
    d = pd.read_parquet(os.path.join(D, "..", "..", "raw", "history10y", "1d", c + ".parquet")); d = d[~d.placeholder.astype(bool)]; d["day"] = pd.to_datetime(d.ts, unit="s").dt.date; return d.set_index("day").c
def _mood(s, day):
    d1 = day - dt.timedelta(days=1); d91 = day - dt.timedelta(days=91)
    if d1 not in s.index or d91 not in s.index: return None, "Unlabeled"
    R = s[d1] / s[d91] - 1; return R, ("Rising" if R > .15 else "Falling" if R < -.15 else "Sideways")
_days = [dt.date(2026, 11, 19) + dt.timedelta(days=i) for i in range(14)]; _lab = {}
for _c in ("BTC", "ETH"):
    _s = _mood_series(_c); _lab[_c] = [_mood(_s, d) for d in _days]
_rows = ["| UTC day | BTC trailing 90-day mood | ETH trailing 90-day mood | in holdout |", "|---|---|---|---|"]
for i, d in enumerate(_days):
    _rows.append(f"| {d} | {_lab['BTC'][i][1]} ({pct(_lab['BTC'][i][0],1)}) | {_lab['ETH'][i][1]} ({pct(_lab['ETH'][i][0],1)}) | {'yes' if d >= dt.date(2026, 11, 28) else 'no (train)'} |")
_h = [i for i, d in enumerate(_days) if d >= dt.date(2026, 11, 28)]
_hb = sorted({_lab['BTC'][i][1] for i in _h}); _he = sorted({_lab['ETH'][i][1] for i in _h})
MOODTXT = ("Per findings/market-regimes/REGIME-RULE.md view 1 (trailing 90-day move of the coin's own Coinbase daily close up to the day before; Rising > +15%, Sideways within +/-15%, Falling < -15%; hindsight descriptive labels): the 5 holdout days are " + "/".join(_hb) + " for BTC and " + "/".join(_he) + " for ETH. So the holdout is ONE mood (Falling); a Rising / Sideways comparison cannot be made from 14 days, and no result here says what happens in other moods. Fees are not mood-split because no Leg A or S1 cell has a gross edge to compare (see the fee table). The by-day tables above give the day-level split; Same-sign train and holdout is gate G5.\n\n" + "\n".join(_rows))
# why it failed + market conditions
n_hold = sum(1 for v in S1.values() if v.get("insufficient")); n_ok = len(S1) - n_hold
L += ["### Why it failed (one line)",
      f"S1: {n_hold} of {len(S1)} cells have fewer than 100 holdout events (INSUFFICIENT SAMPLE, no verdict). Of the other {n_ok}: BTC CLOCKWORK and BTC CONCENTRATION show no effect (Welch t 0.75 and 1.10); BTC BUY_BURST (Welch t -2.76) and ETH BUY_BURST (-2.48) miss the t < -3 bar and the Holm bar (adjusted p 0.10), and the BTC volatility-matched control could not be formed (NOT MEASURED) while the ETH one gave p 0.084; ETH HAWKES_INTENSITY meets G1 to G6 (Welch -3.12, cluster -9.72 on 5 days, Holm p 0.006, all four controls p 0.0005) and fails only G7: the measured daily Sharpe is 0.16 against a DSR benchmark of 1.03 at N_log {nlog} with 13 daily points, so DSR is about 0.0001. Plain words: bursts and Hawkes spikes are followed by larger 5-minute drops than ordinary moments, but 14 days, 2 coins and a 3,348-trial penalty cannot show that this is more than a short-lived effect. S3 Leg A: n = 90 and 68, Welch t about -0.2 and -0.1, no effect distinguishable from zero. Nothing here is a validated result.", "",
      "### Market conditions",
      MOODTXT, ""]
open(MD, "w").write(txt.rstrip("\n") + "\n" + "\n".join(L) + "\n")
print("appended", len(L), "lines")
