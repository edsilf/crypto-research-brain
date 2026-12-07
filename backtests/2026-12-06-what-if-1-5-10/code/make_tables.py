"""Render outputs/*.json into WHAT-IF-1-5-10.md files next to each study's results, the master results.md, and outputs/www_lines.json
(one plain sentence per method for WHAT-WORKS-WHEN.md). Reads only; invents nothing: every dollar figure is copied from outputs/*.json."""
import json, os, sys
sys.dont_write_bytecode = True
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BT = os.path.dirname(BASE); O = f"{BASE}/outputs"
J = lambda n: json.load(open(f"{O}/{n}.json"))
DCA, ACT, R2, W2S, WCT, W2T, PUL, FMD, CAL = (J("dca_family"), J("active"), J("r2"), None, J("wc_trading"), J("w2_trading"), J("pulse_trading"), J("fourmood"), J("calendar_extras"))
END = DCA["end"]; WS = ("1y", "2.5y", "5y", "10y"); WN = {"1y": "1 year", "2.5y": "2.5 years", "5y": "5 years", "10y": "10 years"}; WH = {"1y": "1 yr", "2.5y": "2.5 yr", "5y": "5 yr", "10y": "10 yr"}
START = {"1y": "2025-12-06 00:00 MST", "2.5y": "2024-06-06 00:00 MDT", "5y": "2021-12-06 00:00 MST", "10y": "2016-12-06 00:00 MST"}
SOLSTART = "2021-06-17 00:00 MDT"
def usd(v): return "not measured" if v is None else f"${v:,.2f}"
def bh(a, w): x = DCA["bh"][a][w]; return None if x is None else x["end_value"]
ASSET_NAME = {"BTC": "Bitcoin", "ETH": "Ethereum", "SOL": "Solana", "basket": "3-coin basket (BTC+ETH+SOL, equal thirds)", "basket_btceth": "Bitcoin+Ethereum (equal halves)"}
def bh_start(a, w): x = DCA["bh"][a][w]; return x["window"][0] if x else "not measured"
COST = ("Cost rule: the team's Kraken-primary pass/fail row (`backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md`): round trip = max(1.60% + measured Kraken spread for that coin, 0.70%), "
        "half charged on each fill (so a buy costs half and the final sale at the latest close costs the other half). This is the cost row each of these studies used as primary; it is not the 10 bps + slippage rule in the Backtester's standing instructions.")
NED = {"M-0011", "M-0013", "M-0015", "M-0018"}  # shorting rules: NOT EXECUTABLE BY the Owner (Binance.US spot has no shorts or perps)
def ned(mid, text):
    return text if mid not in NED else f"{text} [NOT EXECUTABLE BY the Owner]"
def header(title, methods, extra=""):
    return f"""# {title}

**What-if table ({'/'.join((m + ' [NOT EXECUTABLE BY the Owner]' if m in NED else m) for m in methods)}): what a starting $1,000 would be worth if started 1, 2.5, 5 and 10 years before Dec 6, 2026, after fees, next to plain buy-and-hold.**
Written 2026-12-06 by the Crypto Backtester under the Owner’s standing rule of 2026-12-06 15:50 MST, with the 2.5-year window added 2026-12-06 (the Owner via Lead Brain) (RULES.md, "What if I had started" view). Descriptive table, not a new test: no PREREG-LOG key rows, no p-values, no edge claim. The locked rules were re-simulated unchanged (see `backtests/2026-12-06-what-if-1-5-10/code/` and `results.md` there for the exact modules and the validation against the locked results). Locked results files and preregs are not edited.

## Exact dates (true trailing windows, not calendar years)
All four windows end at the same instant: **{END}** (close of the latest closed Coinbase 1-hour bar when the data was frozen; BTC, ETH and SOL end on the same bar).

| Window | Start (America/Denver) | End |
|---|---|---|
| 1 year | {START['1y']} | {END} |
| 2.5 years | {START['2.5y']} | {END} |
| 5 years | {START['5y']} | {END} |
| 10 years | {START['10y']} for Bitcoin and Ethereum; **{SOLSTART} for Solana and the 3-coin basket** (first full Denver day after Coinbase's first SOL-USD hourly bar; earlier SOL history is not in the data, so their "10 years" column starts then and is about 5.47 years) | {END} |

{COST}

The **"rule" columns** in every table below use that Kraken-primary cost row (not the 10 bps + slippage rule, and not a venue fee-only figure).

Start value: **$1,000** in every cell. "Value" = what the book is worth if sold at the latest close, after all fees. Buy-and-hold = the whole $1,000 bought at the open of the first 1-hour bar at or after the window start and sold at the latest close (one Kraken round trip), same dates.
{extra}
"""
def bh_table(assets):
    cols = " | ".join(WN[w] for w in WS)
    L = [f"| Buy-and-hold (same dates) | Buy at (bar open) | {cols} |", "|---|---|" + "---:|" * len(WS)]
    for a in assets:
        buys = "; ".join(f"{w} {bh_start(a,w)}" for w in WS)
        L.append("| " + " | ".join([ASSET_NAME[a], buys] + [usd(bh(a,w)) for w in WS]) + " |")
    return "\n".join(L)
def side_table(rows, first="Rule", extra_col=None):
    """rows: (label, asset, {w: value}, extra_text) -> rule value beside buy-and-hold of `asset`"""
    mid = " | ".join(f"{WH[w]}: rule (Kraken-primary) | {WH[w]}: buy-and-hold" for w in WS)
    h = f"| {first} | Asset | {mid} |" + (f" {extra_col} |" if extra_col else "")
    L = [h, "|---|---|" + "---:|" * (2*len(WS)) + ("---|" if extra_col else "")]
    for lab, a, v, ex in rows:
        cells = []
        for w in WS:
            cells.append(usd(v.get(w)) if w in v else "not measured")
            cells.append(usd(bh(a, w)))
        L.append("| " + " | ".join([lab, ASSET_NAME[a].split(' (')[0]] + cells) + " |" + (f" {ex} |" if extra_col else ""))
    return "\n".join(L)
def ev(x): return None if x is None else x["end_value"]
WWW = {}   # method id -> list of sentences
def www(mid, s): WWW.setdefault(mid, []).append(s)
def trip(vals, a=None):
    return "/".join(usd(vals.get(w)) if vals.get(w) is not None else "not measured" for w in WS)
def vs(a): return f"B&H {a}: {trip({w: bh(a, w) for w in WS})}"
OUT = {}   # path -> text

# ================= 1. DCA family (M-0001..M-0008) =================
NAMEMAP = [("M1", "M-0001", "M1: monthly on the 1st, 01:00 Denver"), ("M2", "M-0002", "M2: 1st and 15th, 01:00 Denver"), ("B1", "M-0004", "B1: every other Friday, 01:00 Denver"),
           ("B1u", "M-0005", "B1u: every other Friday, 08:00 UTC"), ("B2", "M-0006", "B2: two buys every two weeks (Mon 00:00 UTC + Fri 01:00 Denver)"), ("C0", "M-0007", "C0: every other Wednesday, 13:00 UTC")]
t = header("What if I had started: recurring-buy family (M-0001 to M-0008)", ["M-0001", "M-0002", "M-0003", "M-0004", "M-0005", "M-0006", "M-0007", "M-0008"],
  extra="\n**Recurring buys:** the $1,000 is the whole budget for the window. It is split into equal slices over every scheduled buy in the window (the locked M-0008 convention; `backtests/lookback-2026/dca/engine.py`), undeployed cash earns 0, and everything is sold at the latest close. Rule rows start buying on their first scheduled date on or after the window start (monthly rules: Jan 1, 2017 for the 10-year window, because the Dec 1, 2016 slot is before the window start). For the two- and three-coin books the filled-buys count adds up each coin's fills.\nOpen-position exit fees at the valuation close: there are no open trading positions; everything bought is sold at the latest close and the exit half of the Kraken-primary round trip is charged.\n")
t += "## Buy-and-hold (M-0003 lump-sum, the C3 control)\n\n" + bh_table(["BTC", "ETH", "basket_btceth", "SOL", "basket"]) + "\n\n"
for a in ("BTC", "ETH", "basket_btceth", "SOL", "basket"):
    rows = []
    for k, mid, lab in NAMEMAP:
        v = {w: ev(DCA["named"][k][a][w]) for w in WS}; nb = {w: (DCA["named"][k][a][w] or {}).get("n_filled") for w in WS}
        rows.append((lab, a, v, f"buys 1y/2.5y/5y/10y: {nb['1y']}/{nb['2.5y']}/{nb['5y']}/{nb['10y']}"))
        if a in ("BTC", "ETH", "basket_btceth", "SOL", "basket"): pass
    t += f"## {ASSET_NAME[a]}\n\n" + side_table(rows, extra_col="Filled buys") + "\n\n"
for k, mid, lab in NAMEMAP:
    for a in ("BTC", "ETH", "basket_btceth"):
        www(mid, f"What-if $1,000 ({a}, 1y/2.5y/5y/10y): rule {trip({w: ev(DCA['named'][k][a][w]) for w in WS})}; {vs(a)}")
for a in ("BTC", "ETH", "basket_btceth"):
    www("M-0003", f"What-if $1,000 ({a}, 1y/2.5y/5y/10y): buy-and-hold {trip({w: bh(a, w) for w in WS})}")
t += "## M-0008 day-and-hour grid (the 30 picks the locked run chose on Block A)\n\nEach pick is the timing slot the locked run selected on Block A (2017-01-01 to 2024-01-01 17:00 UTC) for that cadence (biweekly or monthly), buys per interval K (1, 2 or 3) and asset (`ten-year/dca/results.json` `grid_selection`). The picks were chosen with data that overlaps the 5- and 10-year windows, so these cells are in-sample for those windows.\n\n"
for a in ("BTC", "ETH", "basket_btceth", "SOL", "basket"):
    rows = []
    for S in ("biweekly", "monthly"):
        for K in (1, 2, 3):
            g = DCA["grid"][f"{S}_K{K}_{a}"]; rows.append((f"{S} K={K} ({g['timing']})", a, {w: ev(g["windows"][w]) for w in WS}, ""))
    t += f"### {ASSET_NAME[a]}\n\n" + side_table(rows) + "\n\n"
    for S in ("biweekly", "monthly"):
        pass
for a in ("BTC", "ETH", "basket_btceth"):
    vals = [DCA["grid"][f"{S}_K{K}_{a}"]["windows"] for S in ("biweekly", "monthly") for K in (1, 2, 3)]
    rng = lambda w: (min(ev(x[w]) for x in vals), max(ev(x[w]) for x in vals))
    www("M-0008", f"What-if $1,000 ({a}, 6 locked grid picks, lowest to highest): 1y {usd(rng('1y')[0])} to {usd(rng('1y')[1])}; 2.5y {usd(rng('2.5y')[0])} to {usd(rng('2.5y')[1])}; 5y {usd(rng('5y')[0])} to {usd(rng('5y')[1])}; 10y {usd(rng('10y')[0])} to {usd(rng('10y')[1])}; {vs(a)}")
OUT[f"{BT}/lookback-2026/ten-year/dca/WHAT-IF-1-5-10.md"] = t

# ================= 2. S1 / S2 family (M-0011..M-0018) =================
S = ACT["strategies"]; ACTMAP = [("S1_combined", "M-0011", "S1 trend-and-momentum, long+short"), ("S2_J1K1_stop2ATR", "M-0012", "S2 weekly cross-section momentum"), ("V1_S1_short_only", "M-0013", "V1 S1 short-only"),
  ("V2_S1_min_move_3x", "M-0014", "V2 S1 skip small targets"), ("V3_S1_wide_slow", "M-0015", "V3 S1 wider target, longer hold"), ("V4_S1_fee_cap_0.1pct", "M-0016", "V4 S1 fee cap"),
  ("V5_S2_biweekly", "M-0017", "V5 S2 every other Sunday"), ("V6_S1_short_only_min_move_3x", "M-0018", "V6 short-only + skip small targets")]
def multi_table(rows, baselines=("BTC", "ETH", "basket_btceth")):
    """rows: (label, {w: value}, {w: trades}) ; buy-and-hold shown beside as BTC; full BTC/ETH/BTC+ETH table below."""
    mid = " | ".join(f"{WH[w]}: rule (Kraken-primary) | {WH[w]}: BTC buy-and-hold" for w in WS)
    L = [f"| Rule | {mid} | Trades " + "/".join(WS) + " |", "|---|" + "---:|" * (2*len(WS)) + "---|"]
    for lab, v, n in rows:
        cells = []
        for w in WS:
            cells += [usd(v.get(w)), usd(bh('BTC', w))]
        L.append("| " + " | ".join([lab] + cells + ["/".join(str(n.get(w)) for w in WS)]) + " |")
    return "\n".join(L)
t = header("What if I had started: S1 and S2 trading rules (M-0011 to M-0018; M-0011, M-0013, M-0015, M-0018: NOT EXECUTABLE BY the Owner)", ["M-0011", "M-0012", "M-0013", "M-0014", "M-0015", "M-0016", "M-0017", "M-0018"],
  extra="\n**Active rules:** each cell is a fresh $1,000 book run with the locked rules and options from `ten-year/run10.py` (STRATS), 27-coin universe (survivorship: the 2026 coin list, eligibility point-in-time), 0.5% equity risk per trade, max 5 open, daily loss stop 2%. Value = last daily mark minus the exit-side fee still owed on positions open at the end. Open-position exit fees at the valuation close: this book's end value deducts the exit-side fee still owed on positions that are open at the end. S2 books need 365 daily bars and 10 eligible coins before they can rank: their first entry is 2021-12-11 17:00 MST (for S2) so the 5-year and 10-year columns are the same book. Trade counts exclude trades overlapping the team's data-gap windows (locked rule), as in the locked results.\nM-0011, M-0013, M-0015 and M-0018 are labeled **NOT EXECUTABLE BY the Owner** (they can go short; Binance.US spot has no shorts or perps).\n")
t += "## Buy-and-hold (same dates)\n\n" + bh_table(["BTC", "ETH", "basket_btceth"]) + "\n\n## Rules\n\n"
rows = []
for k, mid, lab in ACTMAP:
    v = {w: S[k]["windows"][w]["end_value"] for w in WS}; n = {w: S[k]["windows"][w]["trades"] for w in WS}; rows.append((ned(mid, f"{lab} ({mid})"), v, n))
    www(mid, ned(mid, f"What-if $1,000 (1y/2.5y/5y/10y): rule {trip(v)}; {vs('BTC')}; {vs('ETH')}"))
t += multi_table(rows) + "\n\nFirst entry per window: " + "; ".join(f"{lab}: " + " / ".join(str(S[k]['windows'][w]['first_entry_mst']) for w in WS) for k, mid, lab in ACTMAP) + ".\n"
OUT[f"{BT}/lookback-2026/ten-year/WHAT-IF-1-5-10.md"] = t

# ================= 3. WEEKLY-DOW (M-0123) =================
dn = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
t = header("What if I had started: weekly recurring buy by weekday (M-0123 WEEKLY-DOW)", ["M-0123"],
  extra="\n**Recurring buys:** same convention as the recurring-buy family: $1,000 split evenly over the scheduled buys, 01:00 Denver on the weekday, weekly (W) = every 7 days, biweekly (B) = every 14 days from the first occurrence on or after the window start. Rules are the locked `wd_common.buys_weekly / buys_biweekly`, run through the M-0008 engine (the weekly-dow self-test records parity with it). Open-position exit fees at the valuation close: there are no open trading positions; everything bought is sold at the latest close and the exit half of the Kraken-primary round trip is charged.\n")
t += "## Buy-and-hold\n\n" + bh_table(["BTC", "ETH", "SOL"]) + "\n\n"
for a in ("BTC", "ETH", "SOL"):
    rows = []
    for d in dn:
        x = CAL["weekly"][d][a]; rows.append((f"W-{d} (weekly)", a, {w: ev(x[w]) for w in WS}, f"buys 1y/2.5y/5y/10y: " + "/".join(str((x[w] or {}).get('n_filled')) for w in WS)))
    for d in dn:
        x = CAL["biweekly"][d][a]; rows.append((f"B-{d} (every 14 days)", a, {w: ev(x[w]) for w in WS}, f"buys 1y/2.5y/5y/10y: " + "/".join(str((x[w] or {}).get('n_filled')) for w in WS)))
    t += f"## {ASSET_NAME[a]}\n\n" + side_table(rows, extra_col="Filled buys") + "\n\n"
for a in ("BTC", "ETH"):
    lo = {w: min(ev(CAL["weekly"][d][a][w]) for d in dn) for w in WS}; hi = {w: max(ev(CAL["weekly"][d][a][w]) for d in dn) for w in WS}
    www("M-0123", f"What-if $1,000 ({a}, 7 weekly weekday rules, lowest to highest): 1y {usd(lo['1y'])} to {usd(hi['1y'])}; 2.5y {usd(lo['2.5y'])} to {usd(hi['2.5y'])}; 5y {usd(lo['5y'])} to {usd(hi['5y'])}; 10y {usd(lo['10y'])} to {usd(hi['10y'])}; {vs(a)}")
OUT[f"{BT}/2026-12-05-weekly-dow/WHAT-IF-1-5-10.md"] = t

# ================= 4. WINTER-2 (M-0009, M-0010, M-0027, M-0028, M-0029) =================
t = header("What if I had started: WINTER-2 (M-0009, M-0010, M-0027, M-0028, M-0029)", ["M-0009", "M-0010", "M-0027", "M-0028", "M-0029"],
  extra="\n**DCA variants (M-0009 cycle-phase DCA, M-0010 Fibonacci-gap DCA):** $1,000 per coin split evenly over the variant's buys in the window; schedules from the locked winter-2 modules (`w2_signals.phase_turn/phase_day`, `w2_dca.eligible_cm/fill/fib_instants`): a coin-month is eligible only if the coin's first daily bar is at least 200 days before the month start, buys fill at the open of the scheduled UTC bar (or the first volume>0 bar within 6 hours). Fibonacci-gap buys are on the fixed grid 2017-01-01 00:00 UTC + j x gap days, so the 10-year window's first buy is Jan 1, 2017. Schedules were checked against the locked `pairs-train.csv` files (see `results.md` of the what-if folder).\n\n**Trading variants (M-0027, M-0028, M-0029):** fresh $1,000 book, locked winter-2 signals and the locked round-2 engine, 27-coin universe (survivorship: 2026 coin list), 'pf' cost row. Value is the book's equity marked at the latest close (positions still open at the end are marked; their exit-side fee is not deducted; open counts are shown).\n For the DCA variants (M-0009, M-0010), open-position exit fees at the valuation close: there are no open trading positions; everything bought is sold at the latest close and the exit half of the Kraken-primary round trip is charged.")
t += "## Buy-and-hold\n\n" + bh_table(["BTC", "ETH", "SOL"]) + "\n\n"
for a in ("BTC", "ETH", "SOL"):
    rows = [("W2-A-DCA-PHASE (M-0009)", a, {w: ev(CAL["phase"][a][w]) for w in WS}, "buys " + "/".join(str((CAL["phase"][a][w] or {}).get("n_filled")) for w in WS))]
    for g in ("13", "21", "34", "55"):
        x = CAL["fib"][g][a]; rows.append((f"W2-B-FIBGAP-{g} (M-0010)", a, {w: ev(x[w]) for w in WS}, "buys " + "/".join(str((x[w] or {}).get("n_filled")) for w in WS)))
    rows.append(("M1 monthly on the 1st (control)", a, {w: ev(DCA["named"]["M1"][a][w]) for w in WS}, "buys " + "/".join(str((DCA["named"]["M1"][a][w] or {}).get("n_filled")) for w in WS)))
    t += f"## {ASSET_NAME[a]}\n\n" + side_table(rows, extra_col="Filled buys 1y/2.5y/5y/10y") + "\n\n"
    if a in ("BTC", "ETH"):
        www("M-0009", f"What-if $1,000 ({a}, 1y/2.5y/5y/10y): rule {trip({w: ev(CAL['phase'][a][w]) for w in WS})}; {vs(a)}")
        for g in ("13", "21", "34", "55"):
            www("M-0010", f"What-if $1,000 ({a}, gap {g} days, 1y/2.5y/5y/10y): rule {trip({w: ev(CAL['fib'][g][a][w]) for w in WS})}; {vs(a)}")
t += "## Trading variants (fresh $1,000 book, 27-coin universe)\n\n"
rows = []; opn = []
for n, v in W2T["variants"].items():
    vals = {w: v["windows"][w]["final_equity"] for w in WS}; tr = {w: v["windows"][w]["trades"] for w in WS}; rows.append((f"{n} ({v['method']})", vals, tr))
    if any(v["windows"][w]["open_at_end"] for w in WS): opn.append(f"{n}: " + "/".join(str(v["windows"][w]["open_at_end"]) for w in WS))
    www(v["method"], f"What-if $1,000 ({n}, 1y/2.5y/5y/10y): rule {trip(vals)}; {vs('BTC')}; {vs('ETH')}")
t += multi_table(rows) + "\n\nBuy-and-hold ETH and BTC+ETH are in the table at the top of the methods' sibling files and in `backtests/2026-12-06-what-if-1-5-10/results.md`. Positions still open at the end (1y/2.5y/5y/10y): " + ("; ".join(opn) if opn else "none") + ". Open-position exit fees at the valuation close: this book's end value does not deduct the exit-side fee on positions still open; those values are slightly high. Open counts are listed below.\n"
OUT[f"{BT}/2026-12-05-winter-2/WHAT-IF-1-5-10.md"] = t

# ================= engine-based tables (round-2, winter-cycle, phi-designs, pulse-set) =================
def eng_table(res, names=None, meth=None):
    rows = []; opn = []
    for n, v in res["variants"].items():
        if names and n not in names: continue
        vals = {w: v["windows"][w]["final_equity"] for w in WS}; tr = {w: v["windows"][w]["trades"] for w in WS}; rows.append((f"{n} ({v['method']})", vals, tr))
        if any(v["windows"][w]["open_at_end"] for w in WS): opn.append(f"{n}: " + "/".join(str(v["windows"][w]["open_at_end"]) for w in WS))
        www(v["method"], f"What-if $1,000 ({n}, 1y/2.5y/5y/10y): rule {trip(vals)}; {vs('BTC')}; {vs('ETH')}")
    return multi_table(rows), opn
ENGEXTRA = "\n**Active rules (round-2 engine):** fresh $1,000 book per window with the locked signals and the locked round-2 engine (`round2-2026-12/code/engine.py run_book`, Amendment-4 overrides), 27-coin universe (survivorship: 2026 coin list, eligibility point-in-time), 0.5% equity risk per trade, max 5 open, daily loss stop 2%, 'pf' cost row. Value is the book's equity marked at the latest close; positions still open at the end are marked and their exit-side fee is not deducted (open counts are listed under the table).\n"
t = header("What if I had started: round-2 variants (M-0019, M-0020, M-0021, M-0035, M-0036, M-0037, M-0040, M-0041)", ["M-0019", "M-0020", "M-0021", "M-0035", "M-0036", "M-0037", "M-0040", "M-0041"], ENGEXTRA)
tb, opn = eng_table(R2); t += "## Buy-and-hold (same dates)\n\n" + bh_table(["BTC", "ETH", "basket_btceth"]) + "\n\n## Rules\n\n" + tb + "\n\nPositions still open at the end (1y/2.5y/5y/10y): " + ("; ".join(opn) if opn else "none") + ". Open-position exit fees at the valuation close: this book's end value does not deduct the exit-side fee on positions still open; those values are slightly high. Open counts are listed below.\n\nVariant map: W = Winter phi (M-0019 4h, M-0020 1d, M-0021 1w); F = 61.8% retracement bounce (M-0035 4h, M-0036 1d, M-0037 1w); P = volume-and-range burst (M-0040 4h, M-0041 1d).\n"
OUT[f"{BT}/round2-2026-12/WHAT-IF-1-5-10.md"] = t
t = header("What if I had started: WINTER-CYCLE (M-0026) and its phi twins", ["M-0026", "M-0022", "M-0023", "M-0024", "M-0025"], ENGEXTRA)
tb, opn = eng_table(WCT); t += "## Buy-and-hold (same dates)\n\n" + bh_table(["BTC", "ETH", "basket_btceth"]) + "\n\n## Rules\n\n" + tb + "\n\nPositions still open at the end (1y/2.5y/5y/10y): " + ("; ".join(opn) if opn else "none") + ". Open-position exit fees at the valuation close: this book's end value does not deduct the exit-side fee on positions still open; those values are slightly high. Open counts are listed below.\n\nMap: WC-* = Winter cycle rules (M-0026). CX-* are the phi-designs variants run through the winter-cycle code copy (`phi_signals.py` is byte-identical in both folders, sha d3219df6): CX-PHI-TIME = M-0022, CX-PHI-SWING = M-0023, CX-PHI-CONF = M-0024, CX-PHI-NEST = M-0025.\n"
OUT[f"{BT}/2026-12-04-winter-cycle/WHAT-IF-1-5-10.md"] = t
cx = {k: v for k, v in WCT["variants"].items() if k.startswith("CX-")}
t = header("What if I had started: phi-designs (M-0022, M-0023, M-0024, M-0025)", ["M-0022", "M-0023", "M-0024", "M-0025"], ENGEXTRA + "\nThese are the CX-* twins of the phi-designs variants, run with the winter-cycle code copy whose `phi_signals.py` and `phi_common.py` are byte-identical to `2026-12-04-phi-designs/code/` (same sha). The table is the same numbers as the CX rows in the winter-cycle file.\n")
rows = []; opn = []
for n, v in cx.items():
    vals = {w: v["windows"][w]["final_equity"] for w in WS}; tr = {w: v["windows"][w]["trades"] for w in WS}; rows.append((f"{n.replace('CX-', '')} ({v['method']})", vals, tr))
    if any(v["windows"][w]["open_at_end"] for w in WS): opn.append(f"{n}: " + "/".join(str(v["windows"][w]["open_at_end"]) for w in WS))
t += "## Buy-and-hold (same dates)\n\n" + bh_table(["BTC", "ETH", "basket_btceth"]) + "\n\n## Rules\n\n" + multi_table(rows) + "\n\nPositions still open at the end (1y/2.5y/5y/10y): " + ("; ".join(opn) if opn else "none") + ". Open-position exit fees at the valuation close: this book's end value does not deduct the exit-side fee on positions still open; those values are slightly high. Open counts are listed below.\n"
OUT[f"{BT}/2026-12-04-phi-designs/WHAT-IF-1-5-10.md"] = t
t = header("What if I had started: pulse set (M-0043, M-0044, M-0045)", ["M-0043", "M-0044", "M-0045"], ENGEXTRA + "\nVS = volume spike while price holds (M-0043), QL = quiet then loud (M-0044), DV = volume divergence (M-0045). TK-4h and TK-1d (taker imbalance, BTC/ETH/SOL only) are **not measured**: they use sampled Coinbase taker data fetched only for the locked run's bars (`data/taker/`), and that sample was not extended to Dec 6, 2026 in this pass.\n")
tb, opn = eng_table(PUL); t += "## Buy-and-hold (same dates)\n\n" + bh_table(["BTC", "ETH", "basket_btceth"]) + "\n\n## Rules\n\n" + tb + "\n\nPositions still open at the end (1y/2.5y/5y/10y): " + ("; ".join(opn) if opn else "none") + ". Open-position exit fees at the valuation close: this book's end value does not deduct the exit-side fee on positions still open; those values are slightly high. Open counts are listed below.\n"
OUT[f"{BT}/2026-12-04-pulse-set/WHAT-IF-1-5-10.md"] = t

# ================= four-mood (M-0082) =================
t = header("What if I had started: four-mood regime switching (M-0082)", ["M-0082"],
  extra="\n**Active rules:** FM-FULL, FM-CALM, FM-RANGE, FM-NERV on one coin or on the 3-coin basket, fresh $1,000 book per window, locked four-mood CODE LOCK v3 modules (`fm_engine`, `fm_params.BASE`, `fm_regime`, `fm_pipeline.run_fm`), cost row KRK_PF (the study's primary row). Value = last daily mark (positions still open at the end are marked; open counts listed under the table). Buy-and-hold is the same asset or basket.\n")
t += "## Buy-and-hold\n\n" + bh_table(["BTC", "ETH", "SOL", "basket"]) + "\n\n## Members\n\n"
UA = {"BTC": "BTC", "ETH": "ETH", "SOL": "SOL", "BASKET": "basket"}; opn = []
for u in ("BTC", "ETH", "SOL", "BASKET"):
    rows = []
    for vname in ("FM-FULL", "FM-CALM", "FM-RANGE", "FM-NERV"):
        m = FMD["members"][f"{vname}|{u}"]; vals = {w: m[w]["final_equity"] for w in WS}
        rows.append((vname, UA[u], vals, "trades " + "/".join(str(m[w]["trades"]) for w in WS)))
        if any(m[w]["open_at_end"] for w in WS): opn.append(f"{vname}|{u}: " + "/".join(str(m[w]["open_at_end"]) for w in WS))
        if u in ("BTC", "ETH", "BASKET"): www("M-0082", f"What-if $1,000 ({vname} on {u}, 1y/2.5y/5y/10y): rule {trip(vals)}; {vs(UA[u])}")
    t += f"### {u if u != 'BASKET' else '3-coin basket'}\n\n" + side_table(rows, first="Member", extra_col="Trades 1y/2.5y/5y/10y") + "\n\n"
t += "Positions still open at the end (1y/2.5y/5y/10y): " + ("; ".join(opn) if opn else "none") + ". Open-position exit fees at the valuation close: this book's end value does not deduct the exit-side fee on positions still open; those values are slightly high. Open counts are listed below.\n"
OUT[f"{BT}/2026-12-04-four-mood/WHAT-IF-1-5-10.md"] = t

# ---------------- write ----------------
for p, txt in OUT.items():
    with open(p, "w") as f: f.write(txt)
    print("wrote", p, len(txt))
json.dump(WWW, open(f"{O}/www_lines.json", "w"), indent=1)
print("www lines for", len(WWW), "methods")
