"""Appends the before-fees / after-fees / venue section to each WHAT-IF-1-5-10.md (run after make_tables.py and venue_tables.py)."""
import json, sys
B = "<brain-root>/backtests"; HERE = f"{B}/2026-12-06-what-if-1-5-10"
V = json.load(open(f"{HERE}/outputs/venue_values.json")); S = V["studies"]; VEN = V["venues"]; WIN = V["windows"]
PATH = {"dca": "lookback-2026/ten-year/dca", "ten": "lookback-2026/ten-year", "weekly": "2026-12-05-weekly-dow", "w2": "2026-12-05-winter-2", "r2": "round2-2026-12",
        "wc": "2026-12-04-winter-cycle", "phi": "2026-12-04-phi-designs", "pulse": "2026-12-04-pulse-set", "fm": "2026-12-04-four-mood"}
MARK = "## Before fees, after fees and venues"
NED = {"M-0011", "M-0013", "M-0015", "M-0018"}
def usd(x):
    if x is None: return "n/a"
    return f"${x:,.2f}" if x >= 0 else f"-${abs(x):,.2f}*"
def cell(r, key, i=None):
    parts = []
    for w in WIN:
        d = r["windows"].get(w)
        if d is None: parts.append("n/a"); continue
        parts.append(usd(d[key] if i is None else d["venues"][i]))
    return " / ".join(parts)
# (Dec 6, 2026 5:26 PM, the Owner via Lead Brain) Binance.US is a full ranked jurisdiction row, labelled "status per owner". Kraken stays the pass/fail venue. Never used for selection or as a gate.
BINANCE = [i for i, v in enumerate(VEN) if v[0].startswith("Binance")]
assert len(BINANCE) == 1
bi = BINANCE[0]
def vstatus(v):
    st = v[6] if len(v) > 6 and v[6] else ""
    return f"{v[0]} ({st})" if st else v[0]
mt = [i for i, v in enumerate(VEN) if str(v[5]).startswith("yes")]
nmt = [i for i, v in enumerate(VEN) if not str(v[5]).startswith("yes")]
mt.sort(key=lambda i: VEN[i][1]); nmt.sort(key=lambda i: VEN[i][1])
order = mt + nmt   # ranked jurisdiction-usable (incl. Binance.US) by fee, then unconfirmed
fee_tbl = ["| Rank among jurisdiction-usable venues | Venue | Taker fee used | Maker fee (not used) | Tier | Fee source and date | the Owner’s jurisdiction |",
           "|---|---|---:|---:|---|---|---|"]
for k, i in enumerate(mt, 1):
    v = VEN[i]; fee_tbl.append(f"| {k} | {vstatus(v)} | {v[1]*100:.3f}% | {v[2]*100:.3f}% | {v[3]} | {v[4]} | {v[5]} |")
for i in nmt:
    v = VEN[i]; fee_tbl.append(f"| not ranked: the Owner’s jurisdiction not confirmed | {vstatus(v)} | {v[1]*100:.3f}% | {v[2]*100:.3f}% | {v[3]} | {v[4]} | {v[5]} |")
INTRO = f"""{MARK}
Added 2026-12-06 under the Owner’s fee-reporting rule (RULES.md, 2026-12-06 16:16 MST): each result is shown before fees and after fees, with the cheapest venues the Owner can use from the Owner’s jurisdiction ranked by fee, each with its net result.

**Which cost the strategy / "rule" / "After fees" column uses.** The main tables above, and the "After fees (Kraken-primary)" column below, use the team's Kraken-primary pass/fail row: round trip = max(1.60% + measured Kraken spread for the coin, 0.70%), half charged on each fill (`backtests/COST-RULE-2026-12-03-2326-KRAKEN-PRIMARY-AMENDMENT.md`). That is Kraken Pro's 0.80% taker fee plus the measured spread, not a fee-only column and not the standing 10 bps + slippage rule.

**Method.** One trade log per row, taken from the Kraken-primary run (`outputs/per-buy-*.csv`, `outputs/trades-*.csv` in `backtests/2026-12-06-what-if-1-5-10/`; quantities, entries and exits do not change). Only the fee charged on each fill changes: value = team-rule value + the sum over fills of (team fee on that fill - venue fee × the fill's notional), with open positions handled as each table above defines its end value. **Before fees** = no fee and no spread. **Venue columns** = the venue's published taker fee at its lowest tier, on every fill (fills are all treated as market orders; maker rates are listed but not used), with no spread added, so a venue column shows the fee alone. Recomputation and monotonicity checks (net must fall or stay as the fee rises; the team rule rebuilt from the logs equals the engine values) are in `outputs/venue_validation.log`. Coin availability at each venue (for example SOL) was not checked venue by venue. Robinhood, Cash App, Strike and the Kraken app price by spread or markup, or cover Bitcoin only, so they are not in this fee ranking.

**Ranking.** Venues the Owner can use from the Owner’s jurisdiction (confirmed on an official list as of the team's 2026-12-04 catalog) are ranked first, by rising taker fee. (Dec 6, 2026 5:26 PM, the Owner via Lead Brain) **Binance.US Advanced is a full ranked jurisdiction row**, labelled "status per owner" (venue status per owner). Kraken Pro stays the pass/fail venue (the "After fees (Kraken-primary)" column). The Binance.US column is never used for selection or quoted as a gate. Three further venues are cheaper than most of that list but **the Owner’s jurisdiction is not confirmed** for them, so they are listed and flagged, not ranked. Fee pages and checksums: `references/2026-12-06-what-if-fee-pages/` (`FETCH-LOG.md`, `SHA256SUMS.txt`); fee rows that could not be read today say so in the Fee source column.

"""
def col_label(i):
    v = VEN[i]
    fee = f"{v[0]} ({v[1]*100:.3f}%)"
    if i == bi: return fee + " (status per owner)"
    if i in nmt: return fee + " [jurisdiction not confirmed]"
    return fee
def build(st):
    rows = list(S[st]) + [r for r in S["bh"]]
    hdr = ["Strategy / asset", "Before fees", "After fees (Kraken-primary: 0.80% + measured spread)"] + [col_label(i) for i in order]
    t = ["Values are what a starting $1,000 would be worth, **1 year / 2.5 years / 5 years / 10 years** (windows and exact dates as in the tables above; 2.5-year start is 2024-06-06 00:00 MDT; SOL and basket 10-year start 2021-06-17). The \"After fees (Kraken-primary)\" column is the same value as the \"rule\" column in the tables above.", "",
         "| " + " | ".join(hdr) + " |", "|" + "---|" * len(hdr)]
    for r in rows:
        lab = r["label"].replace(" | ", ", ")
        if any(m in lab or m in r.get("method","") for m in NED):
            lab = lab + " [NOT EXECUTABLE BY the Owner]"
        t.append("| " + " | ".join([lab, cell(r, "before"), cell(r, "team")] + [cell(r, "venues", i) for i in order]) + " |")
    t += ["", "Binance.US is a full ranked jurisdiction row, labelled \"status per owner\" (Dec 6, 2026 5:26 PM, the Owner via Lead Brain). Kraken stays the pass/fail venue. The Binance.US column is never used for selection or quoted as a gate.",
          "", "\\* A value below $0 means the fixed trade log's fees exceed the whole $1,000 book at that venue's rate; a live book would have stopped trading earlier and the later fills would not exist. The figure is the arithmetic result on the fixed log, not a simulation of that stop (not measured)."]
    return "\n".join(t)
for st, pth in PATH.items():
    f = f"{B}/{pth}/WHAT-IF-1-5-10.md"; txt = open(f).read()
    if MARK in txt: txt = txt[:txt.index(MARK)].rstrip() + "\n\n"
    else: txt = txt.rstrip() + "\n\n"
    sec = INTRO + "\n".join(fee_tbl) + "\n\n" + build(st) + "\n"
    open(f, "w").write(txt + sec); print("venue section ->", f, len(S[st]), "rows")
