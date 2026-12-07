"""Fills page_template.tsx from data.json and writes page.canvas.tsx.
Run build_data.py first. The Page is then written to the existing canvas with WriteCanvas."""
import csv
import json
import re
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent
d = json.loads((HERE / "data.json").read_text())
pf = d["paper_fleet"]


def js(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(", ", ": "))


def fmt_date(s):
    raw = str(s)[:10]
    try:
        return datetime.strptime(raw, "%Y-%m-%d").strftime("%b %-d, %Y")
    except ValueError:
        return str(s)


def downsample(labels, values, n=80):
    if not values:
        return [], []
    if len(values) <= n:
        idxs = list(range(len(values)))
    else:
        idxs = sorted({round(i * (len(values) - 1) / (n - 1)) for i in range(n)})
        idxs[0] = 0
        idxs[-1] = len(values) - 1
    labs = [labels[i] if i < len(labels) else "" for i in idxs]
    vals = [round(float(values[i]), 2) for i in idxs]
    k = len(labs)
    keep = {0, k - 1}
    if k > 2:
        keep |= {round(j * (k - 1) / 5) for j in range(1, 5)}
    sparse = [fmt_date(l) if i in keep and l else "" for i, l in enumerate(labs)]
    return sparse, vals


CHART_META = {
    "hour-of-day-directional": ("Hour-of-day", "21:00 UTC hour rule", "Buy-and-hold BTC", "usd",
        "Holdout on Coinbase BTC-USD, Jan 1 to Dec 3, 2026. Growth of a $1,000 bankroll under the 0.70% round-trip floor. Headline rule is A_utc21."),
    "funding-windows": ("Funding extremes", "Funding bottom-decile long", "Buy-and-hold BTC", "usd",
        "Holdout, Jan 1 to Dec 3, 2026. Growth of a $1,000 bankroll under the 0.70% round-trip floor."),
    "fomc-fade": ("FOMC fade", "Fixed 5-minute fade", "Buy-and-hold BTC", "usd",
        "Holdout of the fixed 5-minute-reaction fade under the 0.70% round-trip floor, grown from a $1,000 bankroll."),
    "quiet-vol-breakout": ("Quiet-vol", "Quiet-vol 4h breakout", "Buy-and-hold BTC", "usd",
        "BTC holdout, Jul 18, 2024 to Dec 3, 2026 (L=20). Growth of a $1,000 bankroll under the 0.70% round-trip floor."),
    "round-numbers": ("Round numbers", "Round-number rule", "Buy-and-hold", "index",
        "Holdout path, Nov 8, 2022 to Sep 30, 2026, starting at 100, under the 0.70% round-trip floor."),
    "phi-levels": ("Phi levels", "Phi / Fibonacci rule", "Buy-and-hold", "index",
        "Holdout path, Nov 8, 2022 to Sep 30, 2026, starting at 100, under the test's stated costs."),
}
recs = {r["method_id"]: r for r in d["backtests"]}
charts = []
for mid in CHART_META:
    rec = recs.get(mid)
    if not rec:
        continue
    eq, bl = rec.get("equity_curve") or {}, rec.get("baseline_curve") or {}
    ev, el = eq.get("values") or [], eq.get("labels") or []
    bv, blabs = bl.get("values") or [], bl.get("labels") or el
    if len(ev) < 2:
        continue
    has_base = False
    if bv and blabs:
        sm = {str(el[i])[:10]: ev[i] for i in range(min(len(el), len(ev)))}
        bm = {str(blabs[i])[:10]: bv[i] for i in range(min(len(blabs), len(bv)))}
        common = [str(x)[:10] for x in el if str(x)[:10] in bm]
        if len(common) >= 2:
            ev, bv, el = [sm[x] for x in common], [bm[x] for x in common], common
            has_base = True
    labs, vals = downsample(el, ev)
    base_vals = downsample(el, bv)[1] if has_base else []
    if has_base and len(base_vals) != len(vals):
        base_vals, has_base = [], False
    allv = vals + base_vals
    pad = (max(allv) - min(allv)) * 0.05 or 1
    opt, line, sec, kind, cap = CHART_META[mid]
    charts.append({"id": mid, "option": opt, "labels": labs, "values": vals, "baseline": base_vals,
                   "ceiling": round(max(allv) + pad, 2), "floor": round(min(allv) - pad, 2),
                   "kind": kind, "lineLabel": line, "secLabel": sec, "caption": cap, "hasBaseline": has_base})

stage_map = {"researched": "Researched", "backtesting": "Backtesting", "backtested": "Backtested",
             "paper": "Paper", "forward-logging": "Logging"}
methods = [{
    "id": m["id"], "name": m["name"],
    "category": "Experimental" if m["category"] == "experimental" else "Standard",
    "use": m["use"], "stage": stage_map.get(m["stage"], m["stage"].title()),
    "o1": m["verdicts"]["overseer_1"], "o2": m["verdicts"]["overseer_2"], "o3": m["verdicts"]["overseer_3"],
    "measured": m["measured"], "family": m["family"],
} for m in d["methods"]]

keys = ["method", "method_id", "kind", "holdout_pass", "precision", "recall", "rugs_caught", "total_rugs",
        "good_tokens_wrongly_flagged", "total_good_tokens", "t_stat", "trade_count", "return", "baseline"]
order = list(CHART_META) + ["rug-dev-graveyard", "launch-bundle"]
bts = [recs[m] for m in order if m in recs]
backtests = [{k: r.get(k) for k in keys} for r in bts]

short = lambda s: re.sub(r"(\w{3} \d+), 2026, (\d+:\d+ [AP]M) \(Mountain Time\)", r"\1, \2 MST", s or "")
rank = {"Open trades": 0, "Paper": 1, "Blocked": 2}
rows = sorted(pf["status_rows"], key=lambda r: (rank.get(r["status"], 9), 0 if r["segment"] == "CEX" else 1, r["display_name"]))
fleet = [{"name": r["display_name"], "segment": r["segment"], "status": r["status"], "open": int(r["open_trades"] or 0),
          "closed": int(r["closed"] or 0), "equity": r.get("equity"), "ret": r.get("return")} for r in rows]
names = {r["method"]: r["display_name"] for r in pf["status_rows"]}
closed = [{"label": f"{names.get(t['method'], t['method'])}, {t['coin']} {t['side']}", "size": t["notional"],
           "gross": t["gross"], "net": t["net"], "net2x": t["net_2x"],
           "exit": ("Hit its stop, " if "stop" in (t["reason"] or "") else (t["reason"] or "") + ", ") + short(t["exit_jurisdiction"])}
          for t in pf["closed_trades"]]
opens = [{"label": f"{names.get(t['method'], t['method'])}, {t['coin']} {t['side']}", "size": t["notional"],
          "gross": t.get("gross"), "net": t.get("net_new_rule"), "opened": short(t["timestamp_jurisdiction"])}
         for t in pf["open_trades"]]

# measured spreads and DEX all-in from the fleet's own files
fleet_dir = ROOT / "backtests" / "paper-fleet"
spread = {}
dex_allin = []
with (fleet_dir / "trades.csv").open(newline="") as fh:
    for r in csv.DictReader(fh):
        if r["segment"] == "cex" and r.get("spread_bps"):
            spread.setdefault(r["coin"], float(r["spread_bps"]))
        if r["segment"] == "dex" and r.get("allin_leg_bps"):
            dex_allin.append(float(r["allin_leg_bps"]))
rs_dir = fleet_dir / "rescore"
for f in sorted(rs_dir.glob("*.csv")):
    with f.open(newline="") as fh:
        for r in csv.DictReader(fh):
            if r["book"] == "strategy" and r["coin"] not in spread and r.get("kraken_touch_spread_bps_now"):
                spread[r["coin"]] = float(r["kraken_touch_spread_bps"] if "kraken_touch_spread_bps" in r else r["kraken_touch_spread_bps_now"])
spread_txt = ", ".join(f"{c} {v:.1f} bps" for c, v in spread.items()) + " in the fleet's own fills (1 bp = 0.01%)."
btc_rt = None
with (fleet_dir / "trades.csv").open(newline="") as fh:
    for r in csv.DictReader(fh):
        if r["coin"] == "BTC" and r.get("cost_passfail_rt_bps"):
            btc_rt = float(r["cost_passfail_rt_bps"])
if btc_rt:
    spread_txt += f" That made a BTC round trip cost {btc_rt/100:.2f}%."
cr = d["cost_rules"]
dc = cr.get("dex_components") or {}
if dex_allin:
    lo, hi = min(dex_allin), max(dex_allin)
    rng = f"about {lo:.1f} bps" if round(lo,1)==round(hi,1) else f"{lo:.1f} to {hi:.1f} bps"
    dex_txt = (
        "Per side, the larger of the measured all-in cost and 2%. The 2% floor binds"
        + (f"; measured all-in was {rng} on the first fills" if dex_allin else "")
        + "."
    )
else:
    dex_txt = "Per side, the larger of the measured all-in cost and 2%. The 2% floor binds."
source_txt = f"backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md (sha256 {cr['kraken_sha_short']}…), filed Dec 3, 2026, 11:24 PM MST and applied by the fleet at 11:40 PM MST."

n_open, n_closed = len(pf["open_trades"]), len(pf["closed_trades"])
dex_blocked = [r for r in pf["status_rows"] if r["segment"] == "DEX" and r["status"] == "Blocked"]
stubs = [r["display_name"] for r in dex_blocked if r.get("stub")]
other_dex = [r["display_name"] for r in dex_blocked if not r.get("stub")]
open_word = "trade is" if n_open == 1 else "trades are"
closed_word = "has" if n_closed == 1 else "have"
bits = [f"{n_open} {open_word} open and {n_closed} {closed_word} closed."]
if dex_blocked:
    bits.append(f"All {len(dex_blocked)} DEX methods are blocked.")
    if stubs:
        bits.append(f"{', '.join(stubs)} is still a stub.")
    if other_dex:
        bits.append("The others have no allowed DEX price source after GeckoTerminal and DexScreener were dropped.")
bits.append("The fleet runs hourly, 12 minutes past the hour. Each equity curve has only two points so far, so charts will appear after more runs.")
bits += [x["text"] for x in d.get("data_disclosures") or []]
fleet_text = " ".join(bits)
fleet_stamp = f"Last run {short(pf['last_run_jurisdiction'])}. Built {d.get('as_of_full', '')}."

b07 = []
nice = {"stablecoin-supply": "Stablecoin supply growth", "coinbase-premium": "Coinbase premium",
        "xs-momentum": "Cross-sectional momentum", "fear-greed": "Fear & Greed extreme fear",
        "15m-reversal": "15-minute reversal", "mstr-8k": "MSTR Monday purchase filing",
        "ethbtc-rotation": "ETH/BTC rotation", "liquidation-proxy": "Liquidation proxy (SOL)",
        "hash-ribbons": "Hash ribbons", "sol-dex-volume": "SOL DEX volume"}
for r in d["batch07"]:
    nm = nice.get(r["label"], r["label"]) + (f" {r['variant']}" if r.get("variant") else "")
    gross = r["gross"].replace(" /wk excess", " a week") if "/wk" in r["gross"] else r["gross"]
    b07.append({"name": nm, "n": r["n"], "gross": gross, "net_kraken": r["net_kraken"],
                "net_kraken_t": r["net_kraken_t"], "net70": r["net70"], "net70_t": r["net70_t"]})

prer = [{"id": p["id"], "name": p["name"], "o1": p["o1"], "o2": p["o2"], "o3": p["o3"], "note": p["note"]} for p in d["preregs"]]
nxt = [t["text"] for t in d["next_tests"]]

money = d.get("money") or {}

def money_caption(r):
    bits = [r.get("chart_note") or ""]
    if r.get("small_sample"):
        bits.append("Small sample.")
    if r.get("source") == "paper" and r.get("open_trades"):
        bits.append(f"{int(r['open_trades'])} open trade(s); official mark, not a close.")
    ch = r.get("chart") or {}
    path_last = (ch.get("values") or [None])[-1]
    if r.get("end_usd") is not None and path_last is not None and abs(path_last - r["end_usd"]) > 1:
        bits.append(f"Official reported ending is ${r['end_usd']:,.2f}; the dotted trade path ends at ${path_last:,.2f}.")
    if ch.get("values") and abs(ch["values"][0] - 1000) > 5:
        bits.append("The official unit is $1,000 at equity 1.0; the first plotted point is already away from $1,000.")
    return " ".join(b for b in bits if b).strip()

money_charts = []
for r in money.get("rows") or []:
    ch = r.get("chart")
    if not ch or not ch.get("values"):
        continue
    money_charts.append({
        "id": r["id"],
        "name": r["name"] + (" (small sample)" if r.get("small_sample") else ""),
        "source": r["source"],
        "family": r.get("family") or "",
        "labels": ch.get("labels") or [],
        "values": ch.get("values") or [],
        "baseline": ch.get("baseline") or [],
        "hasBaseline": bool(ch.get("has_baseline")),
        "ceiling": ch.get("ceiling"),
        "floor": ch.get("floor"),
        "caption": money_caption(r),
        "trades": r.get("trades"),
        "smallSample": bool(r.get("small_sample")),
    })

def short_bar_label(label: str) -> str:
    return (label
            .replace(" (small sample)", " *")
            .replace("Cross-sectional momentum ", "XS mom. ")
            .replace("15-minute reversal after taker flow", "15m reversal")
            .replace("Hour-of-day directional entry", "Hour-of-day")
            .replace("FOMC / CPI / NFP fade", "FOMC fade")
            .replace("Quiet-vol 4h breakout", "Quiet-vol")
            .replace("Round-number levels", "Round numbers")
            .replace("Phi / Fibonacci levels", "Phi levels")
            .replace("Fear & Greed extreme fear", "Fear & Greed")
            .replace("Stablecoin supply growth", "Stablecoin supply")
            .replace("MSTR Monday purchase filing", "MSTR filing")
            .replace("Liquidation proxy (SOL)", "Liq. proxy")
            .replace("Lengthening gaps = fading", "Lengthening gaps")
            .replace("Funding-rate windows", "Funding windows"))

money_rows = []
for r in money.get("rows") or []:
    money_rows.append({
        "id": r["id"],
        "name": r["name"],
        "source": r["source"],
        "endUsd": None if r.get("end_usd") is None else round(r["end_usd"], 2),
        "grossUsd": None if r.get("gross_end_usd") is None else round(r["gross_end_usd"], 2),
        "bhUsd": None if r.get("bh_usd") is None else round(r["bh_usd"], 2),
        "kt1Usd": None if r.get("kraken_t1_end_usd") is None else round(r["kraken_t1_end_usd"], 2),
        "trades": r.get("trades"),
        "openTrades": int(r.get("open_trades") or 0),
        "window": r.get("window") or "—",
        "cost": "Kraken-primary" if "Kraken-primary" in (r.get("cost_label") or "") else (r.get("cost_label") or "—"),
        "smallSample": bool(r.get("small_sample")),
        "note": r.get("note") or "",
    })

money_bars_bt = [{"label": short_bar_label(b["label"]), "value": b["value"], "display": b.get("display") or f"${b['value']:,.0f}"} for b in (money.get("bars_backtest") or [])]
money_bars_paper = [{"label": short_bar_label(b["label"]), "value": b["value"], "display": b.get("display") or f"${b['value']:,.0f}"} for b in (money.get("bars_paper") or [])]
money_gross = money.get("gross_vs_net") or []
money_none = [{"name": r["name"], "reason": r["reason"]} for r in (money.get("no_result") or [])]
asof = pf.get("last_run_jurisdiction") or d.get("as_of_display") or "Dec 4, 2026 (Mountain Time)"

tpl = (HERE / "page_template.tsx").read_text()
fill = {
    "__METHODS__": js(methods), "__VERDICT_SERIES__": js({"labels": d["verdict_counts"]["labels"], "series": d["verdict_counts"]["series"]}),
    "__CHARTS__": js(charts), "__BACKTESTS__": js(backtests), "__FLEET__": js(fleet), "__CLOSED__": js(closed),
    "__OPEN__": js(opens), "__B07__": js(b07), "__PREREGS__": js(prer), "__NEXT__": js(nxt),
    "__MONEY_CHARTS__": js(money_charts), "__MONEY_ROWS__": js(money_rows),
    "__MONEY_BARS_BT__": js(money_bars_bt), "__MONEY_BARS_PAPER__": js(money_bars_paper),
    "__MONEY_GROSS__": js(money_gross), "__MONEY_NONE__": js(money_none),
}
for k, v in fill.items():
    tpl = tpl.replace(k, v)
for k, v in {"__SPREAD__": spread_txt, "__DEX__": dex_txt, "__SOURCE__": source_txt, "__FLEETSTAMP__": fleet_stamp,
             "__FLEETTEXT__": fleet_text, "__LOGGER__": d["notes"]["quote_logger"]["text"],
             "__ASOF__": asof}.items():
    tpl = tpl.replace(k, v.replace('"', "'"))
(HERE / "page.canvas.tsx").write_text(tpl)
print("wrote page.canvas.tsx", len(tpl), "bytes;", len(methods), "methods;", len(charts), "charts;", len(opens), "open;", len(closed), "closed;", len(money_charts), "money charts")
print(spread_txt); print(dex_txt); print(fleet_text)
