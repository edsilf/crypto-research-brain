#!/usr/bin/env python3
"""Builds report/ADDENDUM-C-LABELS.md from results.json (no price read, no new computation; every number is copied from results.json).
Holds the Overseer 3 report-layer labels C1-C4, C7-C9, because the locked final_gs.py does not print them."""
import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
B = Path(__file__).resolve().parents[1]; R = json.load(open(B / "results.json")); W = []; w = W.append
BOOKS = [b for s in ("S1", "S2", "V3", "WC-PHI-FULL", "PHI-NEST", "FM-CALM") for b in (s, s + "-SP")]
ROWS = ("KRK_TAKER", "BUS_TT", "KRK_MAKER", "GROSS")
def pc(x, d=2): return "not measured" if x is None or x != x else f"{x * 100:.{d}f}%"
def nu(x, d=2): return "not measured" if x is None or x != x else f"{x:.{d}f}"
def bk(b, r, bl): return R["books"].get(f"{b}|{r}|{bl}", {})
C1 = "DESCRIPTIVE COMPARISON. No gate, no verdict. Not a pass, not a CANDIDATE, not a reason to paper-trade."
C3 = ("KRK_TAKER is the only basis; BUS_TT is SENSITIVITY ONLY (0.07% to 0.10% RT, below the 0.70% CEX floor; LOWER BOUND for the 8 unmeasured coins); "
      "KRK_MAKER is SENSITIVITY ONLY and assumes every order fills; GROSS is before fees; none of them can rescue or promote a book.")
C4 = ("S1, S2, V3: CONTAMINATED (picked after 2025-26 was seen). WC-PHI-FULL, PHI-NEST, FM-CALM: Block B VIEWED; Block A MIXED. All six SELECTED ON THE WHOLE WINDOW. "
      "INFO-ONLY HOLDOUT: Block B can fail a book but can never promote one. Twins (-SP): new rules applied to books whose outcomes were already seen. Survivorship (2026 coin list). "
      "Spread proxy (one 2026-12-03 snapshot). SOL not measured before its start (2021-06-18). Coinbase prices with Kraken costs.")
C7 = "strategy-minus-control is not exposure-matched"
C7B = "BASKET control rows in Block A and the full window: late start 2021-06-18; months before it count the control as 0 P&L; not period-matched; read BTC or basket_btceth for a period-matched view"
C8 = "uncorrected, descriptive: 120 comparisons per cost row per block; not a test result"
RISK = {"S2": "R:R-NON-COMPLIANT SCREEN (fixed equal-weight sizing, no 0.5% risk sizing, no profit target; 2 ATR stop overlay)",
        "WC-PHI-FULL": "R:R-NON-COMPLIANT SCREEN (no profit target; 5% stop)", "FM-CALM": "R:R NOT ENFORCED AT ENTRY (trailing exit, no target)",
        "S1": "includes simulated SHORT legs, not a manual Binance.US spot buy", "V3": "includes simulated SHORT legs, not a manual Binance.US spot buy",
        "PHI-NEST": "gross R:R exactly 1.5; net R:R lower"}
w("# GROSS-SIX: report-layer addendum (Overseer 3 conditions C1-C4, C7-C9)\n")
w(f"**{C1}**\n"); w("Backtest only: no paper, no live, no funds, no Binance.US order, no posting. The word \"confirmed\" is not used. A book that beats a control is described as \"beat in a viewed window\", never as an edge.\n")
w(f"**C4 header:** {C4}\n"); w(f"**C3:** {C3}\n"); w(f"**C7:** {C7}. {C7B}.\n"); w(f"**C8 (every p and CI):** {C8}.\n")
w(f"**C5:** DSR N used = {R['n_cum']['n_cum']}; true cumulative count 359 per the 13:36 NOTE row, PREREG floor 352; run at 371 as the stricter side. DSR is descriptive.\n")
w("**C9 run notes:** run_gs.BLOCKS_OVERRIDE is empty and gs_regime.SNAP is None in the real run (assigned only in selftest_gs.py; run_gs.main never sets them). "
  f"Code sha at run time equals the locked CODE-HASHES (driver verify_code; CODE-HASHES sha {R['code_hashes']}). PREREG sha {R['prereg']}. Review prefix {R['review']}.\n")
w("**C3 Kraken RT per coin:** BTC 1.656828%, ETH 1.625796%, SOL 1.629840% (full table in results.md). BUS_TT BTC 0.096828%, ETH 0.065796%, SOL 0.069840%.\n")
w("**C2 risk-rule labels:** " + "; ".join(f"{k}: {v}" for k, v in RISK.items()) + ". Twins carry the label of their original. Controls: ACCUMULATION / BUY-AND-HOLD BENCHMARK: no stop, no 0.5% sizing, no R:R; not a trade signal. "
  "None of the twelve books or the controls can go to paper without a new prereg and the full path (30 days paper, small size, the Owner’s approval).\n")
w("**Control names:** BEST-WEEKLY = W-Sun and BEST-BIWEEKLY = B-Sun (WEEKLY-DOW Block A picks, hand-off sha " + str(R["weekly_dow"].get("sha256")) + "). They were selected on Block A only, so Block B rows are out-of-selection.\n")
w("## 1. Kraken taker row (the only basis): all 12 books, Blocks A (train), B (holdout), full\n")
w("Edge bar (information only, 1x Kraken taker row only, the 3.20% 2x row was not run): bar met / bar not met. Any n under 100 reads INSUFFICIENT SAMPLE (no verdict).\n")
w("| book | block | trades | win rate | total return | max DD | Sharpe | t (net/eq) | sign-flip p (uncorrected) | DSR (N=371) | note |\n|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|")
for b in BOOKS:
    for bl in ("A", "B", "full"):
        s = bk(b, "KRK_TAKER", bl)
        if s.get("status") != "measured": w(f"| {b} | {bl} | not measured | | | | | | | | |"); continue
        d = (R["dsr"].get(bl, {}).get("per", {}) or {}).get(b, {}); n = s["trades"]
        note = "INSUFFICIENT SAMPLE (no verdict)" if n < 100 else ""
        w(f"| {b} | {bl} | {n} | {pc(s['win_rate'], 1)} | {pc(s['total_return'])} | {pc(s['max_dd'])} | {nu(s['sharpe'])} | {nu(s['t'])} | {nu(s['signflip_p'], 4)} | {nu(d.get('dsr'), 4)} | {note} |")
w("\n## 2. Edge bar (information only; 1x Kraken taker; selected on the whole window; no path to CANDIDATE or paper)\n| book | bar | Block A n | A t | Block B n | B t | reading |\n|---|---|---:|---:|---:|---:|---|")
for b in BOOKS:
    e = R["edge_bar"][b]; small = (e.get("blockA_n") or 0) < 100 or (e.get("blockB_n") or 0) < 100
    rd = "bar not met" if e.get("met") is False else ("bar met" if e.get("met") else "not measured")
    if e.get("met") is False and small: rd += "; INSUFFICIENT SAMPLE (no verdict) where n under 100"
    w(f"| {b} | {e.get('met')} | {e.get('blockA_n')} | {nu(e.get('blockA_t'))} | {e.get('blockB_n')} | {nu(e.get('blockB_t'))} | {rd} |")
w("\n## 3. Cost rows: total return of each $1,000 book (KRK_TAKER basis; others sensitivity only)\n| book | block | KRK_TAKER | BUS_TT (sens.) | KRK_MAKER (sens.) | GROSS | trades KRK / BUS / MAKER / GROSS |\n|---|---|---:|---:|---:|---:|---|")
for b in BOOKS:
    for bl in ("A", "B", "full"):
        c = [bk(b, r, bl) for r in ROWS]
        w(f"| {b} | {bl} | " + " | ".join(pc(x.get("total_return")) for x in c) + " | " + " / ".join(str(x.get("trades", "nm")) for x in c) + " |")
w("\n## 4. Controls on the $1,000 basis (total return; buys filled / scheduled in the KRK row)\n| control | asset | block | KRK_TAKER | BUS_TT (sens.) | KRK_MAKER (sens.) | GROSS | max DD (KRK) | Sharpe (KRK) | buys | note |\n|---|---|---|---:|---:|---:|---:|---:|---:|---|---|")
for nm in ("C3", "M1", "M2", "BEST-WEEKLY", "BEST-BIWEEKLY"):
    for a in ("BTC", "ETH", "SOL", "basket", "basket_btceth"):
        for bl in ("A", "B", "full"):
            c = [R["controls"].get(f"{nm}|{a}|{r}|{bl}", {}) for r in ROWS]; k = c[0]
            if k.get("status") != "measured": w(f"| {nm} | {a} | {bl} | not measured | | | | | | | {k.get('why', '')} |"); continue
            note = ("late start 2021-06-18; not period-matched" if k.get("late_start") else "")
            w(f"| {nm} | {a} | {bl} | " + " | ".join(pc(x.get('total_return')) if x.get('status') == 'measured' else 'not measured' for x in c) + f" | {pc(k['max_dd'])} | {nu(k['sharpe'])} | {k.get('n_filled')}/{k.get('n_scheduled')} | {note} |")
for a, extra in (("BTC", ""), ("basket_btceth", ""), ("basket", C7B)):
    for bl in ("A", "B", "full"):
        w(f"\n## 5.{a}.{bl} Strategy minus control: end-equity difference in USD, KRK_TAKER row ({C7}; p {C8})\n" + (f"{extra}\n" if extra and bl != "B" else "") +
          "\n| book | C3 | M1 | M2 | W-Sun (BEST-WEEKLY) | B-Sun (BEST-BIWEEKLY) |\n|---|---:|---:|---:|---:|---:|")
        for b in BOOKS:
            cells = []
            for nm in ("C3", "M1", "M2", "BEST-WEEKLY", "BEST-BIWEEKLY"):
                v = R["comparisons"].get(f"{b}|{nm}|{a}|KRK_TAKER|{bl}", {})
                cells.append("not measured" if v.get("status") != "measured" else f"{v['delta_end_equity_usd']:+.2f} (p {v['paired_sign_p_two_sided']:.4f})")
            w(f"| {b} | " + " | ".join(cells) + " |")
w("\nOther cost rows of every comparison and the bootstrap CIs are in results.json (comparisons); each carries the C8 label.\n")
w("## 6. Market conditions (REGIME-RULE View 1: Rising R > +15%, Sideways within +-15%, Falling R < -15%; R = close(D-1)/close(D-91) - 1; trades of Blocks A and B pooled; per-trade file results/per-trade-KRK_TAKER-labeled.csv)\n")
w("Mean return per trade (or per buy for controls) in % of its own size. before fees = GROSS; after Kraken taker is the basis; BUS_TT, maker and the REGIME-RULE 0.10% 'Binance.US-like' view are gross minus that round trip on the same trades (sensitivity). n under 30 = too few to judge. Descriptive only, no gate.\n")
w("| book | mood | n | before fees | after Kraken taker | after BUS_TT | after Kraken maker | after 0.10% | win rate (Kraken) | note |\n|---|---|---:|---:|---:|---:|---:|---:|---:|---|")
for b, t in R["regimes"]["view1_pooled"].items():
    for r in ("Rising", "Sideways", "Falling"):
        c = t["cells"][r]
        if not c["n"]: w(f"| {b} | {r} | 0 | | | | | | | |"); continue
        w(f"| {b} | {r} | {c['n']} | {pc(c['mean_gross'], 3)} | {pc(c['mean_net_krk'], 3)} | {pc(c.get('mean_bus_tt'), 3)} | {pc(c['mean_maker'], 3)} | {pc(c['mean_bus_like'], 3)} | {pc(c['win_rate_net'], 1)} | {'too few to judge' if c['judge'] != 'ok' else ''} |")
    w(f"| {b} | buckets sum to total | {t['total_n']} | | | | | | | {t['buckets_sum_to_total']} |")
w("\nPer-block split (A and B separately) is in results.json regimes.view1_per_block; calendar eras (View 2) in regimes.view2_eras and the chart below.\n")
w("## 7. Files\n- results.md (locked-code report, unlabeled by C-conditions: read this addendum with it), results.json, results-train.json, results-holdout.json, results/<book>/trades-<row>-<block>.csv and equity-<row>-<block>.csv, results/controls/<control>/<asset>/, results/per-trade-KRK_TAKER-labeled.csv\n"
  "- charts: " + ", ".join(R["charts"]) + f", {R['regimes']['chart']}, {R['regimes']['era_chart']}\n")
(B / "report" / "ADDENDUM-C-LABELS.md").write_text("\n".join(W) + "\n"); print("written", len(W))
