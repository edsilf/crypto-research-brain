"""Before-fees / after-fees / per-venue values for every what-if row (the Owner’s fee-reporting rule, 2026-12-06 16:16 MST).
SAME TRADE LOG for every venue: quantities, entry and exit prices come from the Kraken-primary run (per-buy / per-trade CSVs in outputs/), only the fee on each fill changes.
  value(f) = team-rule value + sum over fills (team fee - f * fill notional)   [open-position entry fees included; exit fee on open positions as each table defines it]
  before fees: f = 0 (no fee, no spread). Venue rows: fee only (published taker rate at the lowest tier, USD pairs, all fills treated as market/taker); the team rule also carries the measured Kraken spread, venue rows do not.
Usage: python3 -B code/venue_tables.py   -> outputs/venue_values.json, outputs/venue_validation.log"""
import sys, json, csv, collections
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import whatif_lib as W
import pandas as pd
L = W.L; O = f"{W.BASE}/outputs"; WIN = ("1y", "2.5y", "5y", "10y")
VENUES = [  # name, taker, maker, tier, fee source/date, the Owner’s jurisdiction, status
 ("Binance.US Advanced", 0.0002, 0.0, "all VIP levels below $500M; other pairs", "binance.us/fees, fetched 2026-12-06 16:27 MST", "yes (official list)", "status per owner"),
 ("Kraken Pro", 0.0080, 0.0040, "Tier 1 ($0+ spot)", "kraken.com/pro/fees, fetched 2026-12-06 16:27 MST", "yes (official list)", "pass/fail venue"),
 ("Coinbase Advanced", 0.0090, 0.0050, "Intro ($0+)", "coinbase.com/advanced-fees saved page of 2026-12-04 23:28 MST (not readable today)", "yes (from the team fees study; no jurisdiction list found)", ""),
 ("Fidelity Crypto", 0.0100, 0.0100, "single rate, 1% buy and sell", "team catalog entry 2026-12-04 (page returned HTTP 400 today)", "yes (official list)", ""),
 ("Gemini ActiveTrader", 0.0120, 0.0060, "lowest tier (>= $0)", "gemini.com ActiveTrader schedule, fetched 2026-12-06 16:27 MST", "yes (official list)", ""),
 ("OKX US", 0.0035, 0.0020, "Regular tier", "team catalog entry 2026-12-04 (page has no figures in HTML)", "NOT CONFIRMED", ""),
 ("Bitstamp USA", 0.0040, 0.0030, "base tier (schedule valid from 2026-12-01)", "team catalog entry 2026-12-04 (browser check today)", "NOT CONFIRMED", ""),
 ("Crypto.com Exchange", 0.0050, 0.0025, "base tier", "team ranking file 2026-12-05 (page has no figures in HTML)", "app confirmed; Exchange product NOT CONFIRMED", ""),
]
LOG = []
def log(*a):
    s = " ".join(str(x) for x in a); LOG.append(s); print(s)
def fvals(): return [0.0] + [v[1] for v in VENUES]     # index 0 = before fees
def fmt_all(fn):
    """fn(f) -> end value; returns [before, venue1..]"""
    return [fn(f) for f in fvals()]
last_c = {c: float(W.PX[c]["c"][-1]) for c in W.PX}
out = {}   # study -> list of rows dict(label, method, asset, vals={w: dict(before=, team=, venues=[...])})
def add(study, label, method, w, team, vals):
    r = next((x for x in out.setdefault(study, []) if x["label"] == label), None)
    if r is None: r = dict(label=label, method=method, windows={}); out[study].append(r)
    r["windows"][w] = dict(team=team, before=vals[0], venues=vals[1:])
# ---------- DCA family and calendar rules from per-buy CSVs ----------
def dca_rows(csvfile, jsonlookup, studymap, labelmap):
    df = pd.read_csv(csvfile); df = df[df.filled == 1]; mx = 0.0
    for (rule, asset, w), g in df.groupby(["rule", "asset", "window"]):
        team = jsonlookup(rule, asset, w)
        if team is None: continue
        per_coin = {c: (gg.units.sum(), gg.notional_usd.sum()) for c, gg in g.groupby("coin")}
        def val(f, tf=None):
            v = 1000.0 - sum(n * (1 + (f if tf is None else tf[c])) for c, (u, n) in per_coin.items()) + sum(u * last_c[c] * (1 - (f if tf is None else tf[c])) for c, (u, n) in per_coin.items())
            return v
        tf = {c: L.rt_frac(c, "pf") / 2 for c in per_coin}
        chk = val(None, tf); mx = max(mx, abs(chk - team))
        add(studymap(rule), labelmap(rule, asset), rule, w, team, [val(f) for f in fvals()])
    return mx
J = lambda n: json.load(open(f"{O}/{n}.json"))
D = J("dca_family"); C = J("calendar_extras")
def lk_dca(rule, asset, w):
    if rule.startswith("GRID:"): r = D["grid"][rule[5:]]["windows"][w]
    else: r = D["named"][rule][asset][w]
    return None if r is None else r["end_value"]
def lk_cal(rule, asset, w):
    k, nm = rule.split("-", 1) if rule[:2] in ("W-", "B-") else (None, None)
    if rule.startswith("W-"): r = C["weekly"][rule[2:]][asset][w]
    elif rule.startswith("B-"): r = C["biweekly"][rule[2:]][asset][w]
    elif rule == "W2-A-DCA-PHASE": r = C["phase"][asset][w]
    else: r = C["fib"][rule.split("-")[-1]][asset][w]
    return None if r is None else r["end_value"]
DS = "dca"; MID = dict(M1="M-0001", M2="M-0002", B1="M-0004", B1u="M-0005", B2="M-0006", C0="M-0007")
mx1 = dca_rows(f"{O}/per-buy-dca-family.csv", lk_dca, lambda r: DS, lambda r, a: (r.replace("GRID:", "M-0008 grid pick ") + " | " + a))
mx2 = dca_rows(f"{O}/per-buy-calendar-extras.csv", lk_cal, lambda r: "weekly" if r[:2] in ("W-", "B-") and not r.startswith("W2") else "w2", lambda r, a: r + " | " + a)
log(f"DCA team-rule re-computation vs engine end values: max abs diff ${mx1:.2e} (family), ${mx2:.2e} (calendar extras)")
# buy-and-hold
mxb = 0.0
for a in W.ASSETS:
    for w in WIN:
        r = D["bh"][a][w]
        if r is None: continue
        legs = r["legs"]; n = len(legs); sl = 1000.0 / n
        def bhv(f, tf=False):
            tot = 0.0
            for lg in legs:
                rt = L.rt_frac(lg["asset"], "pf"); N = sl / (1 + rt / 2); u = N / lg["start_px"]; ff = rt / 2 if tf else f
                tot += sl - N * (1 + ff) + u * lg["end_px"] * (1 - ff)
            return tot
        mxb = max(mxb, abs(bhv(0, True) - r["end_value"]))
        for st in ("dca", "ten", "weekly", "w2", "r2", "wc", "phi", "pulse", "fm"):
            pass
        add("bh", f"M-0003 buy-and-hold | {a}", "BH", w, r["end_value"], [bhv(f) for f in fvals()])
log(f"Buy-and-hold team-rule re-computation vs book end values: max abs diff ${mxb:.2e}")
# ---------- engine-trade books ----------
def reprice_r2(csvfile, jsonfile, key, studymap, methodmap, labelf):
    df = pd.read_csv(csvfile, low_memory=False); res = J(jsonfile)[key]; mx = 0.0
    for (v, w), g in df.groupby(["variant", "window"]):
        op = g[g.still_open_at_end == True]; cl = g[g.still_open_at_end != True]
        o = res[v]; o = o["windows"][w] if "windows" in o else o[w]; team = o["final_equity"]
        cost = cl.cost.sum(); exitn = (cl.qty * cl.exit).sum(); entn = cl.notional.sum()
        unreal = (op.side * op.qty * (op["last"] - op.entry)).sum() if len(op) else 0.0
        chk = 1000.0 + cl.net.sum() - (op.cost_entry.sum() if len(op) else 0) + unreal; mx = max(mx, abs(chk - team))
        ce = op.cost_entry.sum() if len(op) else 0.0; on = op.notional.sum() if len(op) else 0.0
        vals = [team + (cost + ce) - f * (entn + exitn + on) for f in fvals()]
        add(studymap(v), labelf(v), methodmap(v), w, team, vals)
    for v, o in res.items():           # variants with zero trades at all
        for w in WIN:
            if not len(df[(df.variant == v) & (df.window == w)]):
                ww = o["windows"][w] if "windows" in o else o[w]
                add(studymap(v), labelf(v), methodmap(v), w, ww["final_equity"], [ww["final_equity"]] * (1 + len(VENUES)))
    return mx
R2M = J("r2")["variants"]
m = reprice_r2(f"{O}/trades-r2.csv", "r2", "variants", lambda v: "r2", lambda v: R2M[v]["method"], lambda v: v + " | " + R2M[v]["method"]); log(f"round-2 (W/F/P) book identity (1000 + closed net - open entry fees + open unrealized vs final equity): max abs diff ${m:.2e}")
W2M = J("w2_trading")["variants"]
m = reprice_r2(f"{O}/trades-w2.csv", "w2_trading", "variants", lambda v: "w2", lambda v: W2M[v]["method"], lambda v: v + " | " + W2M[v]["method"]); log(f"winter-2 trading book identity: max abs diff ${m:.2e}")
WCM = J("wc_trading")["variants"]
m = reprice_r2(f"{O}/trades-wc.csv", "wc_trading", "variants", lambda v: "phi" if v.startswith("CX") else "wc", lambda v: WCM[v]["method"], lambda v: v + " | " + WCM[v]["method"]); log(f"winter-cycle / phi-designs book identity: max abs diff ${m:.2e}")
PUM = J("pulse_trading")["variants"]
m = reprice_r2(f"{O}/trades-pulse.csv", "pulse_trading", "variants", lambda v: "pulse", lambda v: PUM[v]["method"], lambda v: v + " | " + PUM[v]["method"]); log(f"pulse-set book identity: max abs diff ${m:.2e}")
# four-mood
df = pd.read_csv(f"{O}/trades-fourmood.csv", low_memory=False); FM = J("fourmood")["members"]; mx = 0.0
for (v, w), g in df.groupby(["variant", "window"]):
    team = FM[v][w]["final_equity"]; mx = max(mx, abs(1000 + g.net.sum() - team))
    add("fm", v.replace("|", " | "), "M-0082", w, team, [team + g.cost.sum() - f * (g.notional.sum() + (g.units * g.X).sum()) for f in fvals()])
for v, ws in FM.items():
    for w in WIN:
        if not len(df[(df.variant == v) & (df.window == w)]): add("fm", v.replace("|", " | "), "M-0082", w, ws[w]["final_equity"], [ws[w]["final_equity"]] * (1 + len(VENUES)))
log(f"four-mood book identity (1000 + sum net vs final equity): max abs diff ${mx:.2e}")
# active S1/S2
df = pd.read_csv(f"{O}/trades-active.csv", low_memory=False); A = J("active")["strategies"]; mx = 0.0; mxc = 0.0
for (v, w), g in df.groupby(["variant", "window"]):
    s = A[v]["windows"][w]; team = s["end_value"]; op = g[g.still_open_at_end == True]; cl = g[g.still_open_at_end != True]
    mxc = max(mxc, float((cl.cost_usd - cl.rt / 2 * (cl.notional + cl["size"] * cl.exit)).abs().max()) if len(cl) else 0)
    owed = s["exit_fee_owed_on_open_usd"]; assert len(op) <= 1
    exit_not_open = (owed / (op.rt.iloc[0] / 2)) if len(op) and owed else 0.0
    ce = op.ec.sum() if len(op) else 0.0; on = op.notional.sum() if len(op) else 0.0
    vals = [team + cl.cost_usd.sum() + ce + owed - f * (cl.notional.sum() + (cl["size"] * cl.exit).sum() + on + exit_not_open) for f in fvals()]
    add("ten", f"{v} | {A[v]['method']}", A[v]["method"], w, team, vals)
log(f"S1/S2 closed-trade cost identity (cost = rt/2 x (entry + exit notional)): max abs diff ${mxc:.2e}")
json.dump(dict(
    venues=VENUES, windows=WIN, studies=out,
    pass_fail_venue="Kraken Pro",
    binance_us_status="status per owner",
    binance_us_note="Full fee and net row, ranked among jurisdiction venues by fee (Dec 6, 2026 5:26 PM, the Owner via Lead Brain). Never used for selection or as a gate. Kraken stays the pass/fail venue.",
), open(f"{O}/venue_values.json", "w"), indent=1)

# Monotonicity: on the same trade log, a higher published taker fee must not produce a higher end value.
fails = []
for st, rows in out.items():
    for r in rows:
        for w, d in r["windows"].items():
            seq = [("before fees", 0.0, d["before"])] + [(VENUES[i][0], VENUES[i][1], d["venues"][i]) for i in sorted(range(len(VENUES)), key=lambda i: VENUES[i][1])]
            for (n1, f1, v1), (n2, f2, v2) in zip(seq, seq[1:]):
                if v1 + 1e-9 < v2:
                    fails.append(f"{st} | {r['label']} | {w}: {n1} ({f1*100:.3f}%) value {v1:.6f} < {n2} ({f2*100:.3f}%) value {v2:.6f}")
nwin = sum(len(r["windows"]) for rows in out.values() for r in rows)
if fails:
    log(f"MONOTONICITY FAIL: {len(fails)} of {nwin} method-window rows (net must fall or stay as the fee rises)")
    for x in fails: log("  " + x)
else:
    log(f"MONOTONICITY PASS: {nwin} method-window rows; before-fees and every venue pair, sorted by rising taker fee, have non-increasing end values.")
open(f"{O}/venue_validation.log", "w").write("\n".join(LOG) + "\n")
# Append the full identity + monotonicity log (trim any prior append first).
vp = f"{O}/validation.log"; prev = open(vp).read() if __import__("os").path.exists(vp) else ""
mark = "\n# venue identity and monotonicity"
if mark in prev: prev = prev[:prev.index(mark)].rstrip() + "\n"
open(vp, "w").write(prev + mark + " (all windows, including 2.5y), venue_tables.py\n" + "\n".join(LOG) + "\n")
mono = [x for x in LOG if x.startswith("MONOTONICITY")]
if fails:
    raise SystemExit(1)
