"""SA-03 / SA-05 block backfill (Crypto Backtester, 2026-12-06). DESCRIPTIVE, POST-HOC, read-only.
Reads only existing trade logs / daily equity files; never re-runs a locked study (no train, no holdout).
Regime labels: findings/market-regimes/tables/regimes.pkl, built by the team's REGIME-RULE.md view 1 (Dec 5 12:47 MST):
  R = close(D-1)/close(D-91)-1 on Coinbase daily closes; Rising R>+15%, Sideways -15..+15%, Falling R<-15%; first 91 days Unlabeled.
Venue fees: the same table the what-if backfill used (backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py VENUES), fee only, taker, both legs.
Writes outputs/blocks/<M-id>.<kind>.md and outputs/summary.json. Usage: nice -n 19 python3 -B code/backfill.py"""
import sys, json, os, glob
sys.dont_write_bytecode = True
import pandas as pd, numpy as np
BR = "<brain-root>"; BT = BR + "/backtests"; HERE = BT + "/2026-12-06-sa-blocks-backfill"; OUT = HERE + "/outputs/blocks"
os.makedirs(OUT, exist_ok=True)
REG = pd.read_pickle(BR + "/findings/market-regimes/tables/regimes.pkl")
RG = ["Rising", "Sideways", "Falling"]
jurisdiction = [("Binance.US Advanced", 0.0002, "status per owner; descriptive row, never a gate or used for selection"),
      ("Kraken Pro", 0.0080, "Tier 1; the pass/fail venue"), ("Coinbase Advanced", 0.0090, "Intro tier"),
      ("Fidelity Crypto", 0.0100, "single 1% rate"), ("Gemini ActiveTrader", 0.0120, "lowest tier")]
FLAG = [("OKX US", 0.0035), ("Bitstamp USA", 0.0040), ("Crypto.com Exchange", 0.0050)]
STAMP = "Supplied 2026-12-06 by the Crypto Backtester (study `backtests/2026-12-06-sa-blocks-backfill/`, code `code/backfill.py`)."
POST = "**DESCRIPTIVE, POST-HOC.** Computed after the fact from an existing trade log; no study was re-run, no gate or verdict changes, hindsight labels."
def lab(coin, days):
    r = REG.get(coin)
    if r is None: return pd.Series(["Unlabeled"] * len(days), index=days.index)
    return days.map(r["label"]).fillna("Unlabeled")
def pct(x, d=2): return "not measured" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x*100:+.{d}f}%"
summary = {}
PT = []
def keep(mid, d, by):
    x = d[[by, "gross", "net", "regime"]].rename(columns={by: "cell"}).copy(); x.insert(0, "method", mid)
    if "day" in d: x["entry_day_utc"] = pd.to_datetime(d["day"]).dt.strftime("%Y-%m-%d").values
    if "coin" in d: x["coin"] = d["coin"].values
    PT.append(x)
def write(mid, kind, text):
    open(f"{OUT}/{mid}.{kind}.md", "w").write(text.rstrip() + "\n"); summary.setdefault(mid, {})[kind] = "data"
def regime_table(df, by):
    """df: columns gross, net (fractions per trade), regime, plus grouping col 'by'"""
    L = [f"| {by} | regime | trades | before fees, mean per trade | after team cost, mean per trade | win rate after cost | note |", "|---|---|---:|---:|---:|---:|---|"]
    for k, g in df.groupby(by, sort=False):
        for rg in RG:
            x = g[g.regime == rg]; n = len(x)
            if n == 0: L.append(f"| {k} | {rg} | 0 | - | - | - | no trades |"); continue
            note = "too few to judge (under 30)" if n < 30 else ""
            L.append(f"| {k} | {rg} | {n} | {pct(x.gross.mean())} | {pct(x.net.mean())} | {(x.net > 0).mean()*100:.1f}% | {note} |")
        u = (g.regime == "Unlabeled").sum()
        if u: L.append(f"| {k} | Unlabeled | {u} | | | | first 91 days of a coin or after the label file ends (2026-12-03) |")
    return "\n".join(L)
def venue_table(df, by, rt_note):
    L = [f"| {by} | trades | before fees | team cost row ({rt_note}) | " + " | ".join(f"{v} ({f*100:.2f}%/fill)" for v, f, _ in jurisdiction) + " |",
         "|---|---:|---:|---:|" + "---:|" * len(MST)]
    for k, g in df.groupby(by, sort=False):
        L.append(f"| {k} | {len(g)} | {pct(g.gross.mean(), 3)} | {pct(g.net.mean(), 3)} | " + " | ".join(pct(g.gross.mean() - 2 * f, 3) for _, f, _ in jurisdiction) + " |")
    return "\n".join(L)
VHEAD = ("Venues ranked by published taker fee, jurisdiction-usable first (team what-if/fees.md list): 1 Binance.US Advanced 0.02% (status per owner; "
         "never a gate or used for selection), 2 Kraken Pro 0.80% (pass/fail venue), 3 Coinbase Advanced 0.90%, 4 Fidelity Crypto 1.00%, 5 Gemini ActiveTrader 1.20%. "
         "OKX US 0.35%, Bitstamp USA 0.40% and Crypto.com Exchange 0.50% are listed but NOT ranked: the Owner’s jurisdiction is not confirmed for them in that list. "
         "This grouping matches Lead Brain's one jurisdiction venue list (Dec 6, 2026 6:35 PM, `references/fees.md`): confirmed Kraken Pro, Coinbase Advanced, Gemini, Fidelity, Binance.US; not confirmed OKX US, Bitstamp, Crypto.com Exchange. That list supersedes the earlier CB-23 NOTE 5 grouping (OKX US in, Coinbase Advanced not confirmed).\n\n"
         "Same trade log for every venue; only the fee changes. Venue columns = before-fee mean minus 2 x taker fee (fee only; the team cost row also carries the measured spread, venue columns do not). "
         "Fee sources and dates: `backtests/2026-12-06-what-if-1-5-10/code/venue_tables.py` (Kraken, Gemini, Binance.US read 2026-12-06 16:27 MST; Coinbase saved page 2026-12-04; Fidelity team entry 2026-12-04).")

# ---------------- 1. DCA family: daily equity attribution (same method as findings/market-regimes/code/analyze.py) ----------------
DCAMAP = {"M-0001": "M1", "M-0002": "M2", "M-0003": "C3", "M-0004": "B1", "M-0005": "B1u", "M-0006": "B2", "M-0007": "C0"}
for mid, sch in DCAMAP.items():
    rows = []
    for c in ["BTC", "ETH", "SOL"]:
        fp = f"{BT}/lookback-2026/ten-year/dca/outputs/{sch}_{c}_ten_year_pf_daily.csv"
        if not os.path.exists(fp): continue
        e = pd.read_csv(fp); e["day"] = pd.to_datetime(e.day_end_mst.str[:10])
        e["chg"] = e.equity_usd.diff(); e["prev"] = e.equity_usd.shift(); e["label"] = lab(c, e["day"]).values
        for rg in RG + ["Unlabeled"]:
            x = e[e.label == rg]
            rows.append((c, rg, len(x), x.chg.sum(), (x.chg / x.prev).mean() * 100 if len(x) else float("nan")))
    T = ["| coin | regime | days | USD change on the $1,000 program (after Kraken cost) | mean daily change |", "|---|---|---:|---:|---:|"]
    T += [f"| {c} | {rg} | {d} | {'-' if d == 0 else ('-' if v < 0 else '') + f'${abs(v):,.2f}'} | {'-' if d == 0 else f'{m:+.3f}%'} |" for c, rg, d, v, m in rows]
    src = f"backtests/lookback-2026/ten-year/dca/outputs/{sch}_<COIN>_ten_year_pf_daily.csv"
    chk = ""
    if sch in ("M1", "M2", "B1", "C3"):
        chk = " The M1, M2, B1 and C3 rows were already in `findings/market-regimes/tables/dca_by_regime.csv` (Dec 5); this file repeats that computation."
    write(mid, "regimes", f"{STAMP}\n\n{POST}\n\nRule: REGIME-RULE view 1 (`findings/market-regimes/REGIME-RULE.md`). Method: each day's change in the ten-year {sch} program's account value is assigned the coin's label for that day (same method as `findings/market-regimes/code/analyze.py`, DCA section).{chk}\n\nSource: `{src}` (locked ten-year study output, 2017-01-01 to its end date; read only).\n\n"
          + "\n".join(T) + "\n\nBefore fees: not measured. Only the after-cost (Kraken-primary) daily equity files were kept for this schedule; the regime REPORT notes that fees barely move recurring-buy results. Basket rows: not measured (no single-coin label rule for the basket).\n")

# ---------------- 2. S1/S2 ten-year books and Dec 3 screens: per-trade logs ----------------
LB = {"M-0011": ("S1_combined", ""), "M-0012": ("S2_J1K1_stop2ATR", ""), "M-0013": ("V1_S1_short_only", " NOT EXECUTABLE BY the Owner (short side)."),
      "M-0014": ("V2_S1_min_move_3x", ""), "M-0015": ("V3_S1_wide_slow", " NOT EXECUTABLE BY the Owner (can go short)."), "M-0016": ("V4_S1_fee_cap_0.1pct", ""),
      "M-0017": ("V5_S2_biweekly", ""), "M-0018": ("V6_S1_short_only_min_move_3x", " NOT EXECUTABLE BY the Owner (short side).")}
LB["M-0011"] = ("S1_combined", " NOT EXECUTABLE BY the Owner (long and short).")
def mst(s): return pd.to_datetime(s.str.replace(" MST", "-07:00").str.replace(" MDT", "-06:00"), utc=True)
for mid, (k, ne) in LB.items():
    t = pd.read_csv(f"{BT}/lookback-2026/ten-year/outputs/{k}_pf_trades.csv")
    d = pd.DataFrame(dict(gross=(t.gross_usd / t.notional).values, net=(t.net_usd / t.notional).values, coin=t.sym.str.replace("-USD", "").str.upper().values,
                          day=mst(t.entry_mst).dt.tz_convert("UTC").dt.normalize().dt.tz_localize(None).values))
    d["regime"] = "Unlabeled"
    for c, idx in d.groupby("coin").groups.items(): d.loc[idx, "regime"] = lab(c, d.loc[idx, "day"]).values
    d["book"] = k; keep(mid, d, "book")
    write(mid, "regimes", f"{STAMP}\n\n{POST}{ne}\n\nRule: REGIME-RULE view 1; each trade gets its own coin's label on its entry day (UTC). Train and holdout pooled (ten-year file). Source: `backtests/lookback-2026/ten-year/outputs/{k}_pf_trades.csv` (locked, read only). "
          "The same per-trade figures were first published in `findings/market-regimes/tables/by_regime.csv` (Dec 5); win rate here is after the Kraken cost row.\n\n" + regime_table(d, "book") + "\n")
B07 = {"M-0093": "stablecoin-supply", "M-0094": "coinbase-premium", "M-0096": "fear-greed", "M-0097": "15m-reversal", "M-0098": "mstr-8k",
       "M-0100": "liquidation-proxy", "M-0101": "hash-ribbons", "M-0102": "sol-dex-volume"}
for mid, k in B07.items():
    fp = f"{BT}/2026-12-03-b07-{k}/exports/trades_all_variants.csv"; t = pd.read_csv(fp)
    d = pd.DataFrame(dict(variant=t.variant + " / " + t.segment, gross=t.gross_bps / 1e4, net=t.net_bps_PF / 1e4, coin=t.asset.str.replace("-USD", "").str.upper(),
                          day=pd.to_datetime(t.entry_time, utc=True).dt.normalize().dt.tz_localize(None)))
    d["regime"] = "Unlabeled"
    for c, idx in d.groupby("coin").groups.items(): d.loc[idx, "regime"] = lab(c, d.loc[idx, "day"]).values
    keep(mid, d, "variant")
    rt = f"study PF row, {t.pf_rt_bps.min():.1f} to {t.pf_rt_bps.max():.1f} bps round trip"
    hdr = f"{STAMP}\n\n{POST} Unsized screen (one unit per trade), so figures are per-trade means; there is no $1,000 account. Rows are variant / segment (fit = first 70%, holdout = last 30%), as kept in the study's export.\n\nSource: `{fp.replace(BR + '/', '')}` (read only)."
    write(mid, "regimes", hdr + " Rule: REGIME-RULE view 1, coin label on the entry day (UTC). The Dec 5 regime report pooled all variants into one row (`findings/market-regimes/tables/by_regime.csv`); this file splits them.\n\n" + regime_table(d, "variant") + "\n")
    write(mid, "venues", hdr + "\n\n" + VHEAD + "\n\n" + venue_table(d, "variant", rt) + "\n")
# xs-momentum (weekly portfolio rows; BTC label for the week, as in REGIME-RULE)
fr = []
for v in ["J1K1", "J2K2"]:
    t = pd.read_csv(f"{BT}/2026-12-03-b07-xs-momentum/exports/weeks_{v}.csv"); t = t[t.valid.astype(str).eq("True")].dropna(subset=["strat_g"])
    fr.append(pd.DataFrame(dict(variant=v + " / " + t.segment, gross=t.strat_g, net=t.strat_n, coin="BTC", day=pd.to_datetime(t.week, utc=True).dt.normalize().dt.tz_localize(None))))
d = pd.concat(fr, ignore_index=True); d["regime"] = lab("BTC", d["day"]).values
keep("M-0095", d, "variant")
hdr = f"{STAMP}\n\n{POST} Weekly long-only top-quintile book: each row is one week of the portfolio (not one trade). Source: `backtests/2026-12-03-b07-xs-momentum/exports/weeks_J1K1.csv` and `weeks_J2K2.csv` (read only)."
write("M-0095", "regimes", hdr + " Rule: REGIME-RULE view 1; weekly multi-coin books use BTC's label for the week.\n\n" + regime_table(d, "variant").replace("trades |", "weeks |").replace("mean per trade", "mean per week") + "\n")
d["cost"] = d.gross - d.net
L = ["| co-primary / segment | weeks | before fees, mean per week | team PF row (160 bps round trip per unit of turnover) | " + " | ".join(f"{v} ({f*100:.2f}%/fill)" for v, f, _ in jurisdiction) + " |", "|---|---:|---:|---:|" + "---:|" * len(MST)]
for k, g in d.groupby("variant", sort=False):
    L.append(f"| {k} | {len(g)} | {pct(g.gross.mean(), 3)} | {pct(g.net.mean(), 3)} | " + " | ".join(pct((g.gross - g.cost * (2 * f / 0.016)).mean(), 3) for _, f, _ in jurisdiction) + " |")
write("M-0095", "venues", hdr + "\n\n" + VHEAD + "\n\nWeekly cost here depends on turnover, so each venue's weekly cost is the week's PF cost scaled by (2 x venue taker) / 1.60% (the study's PF round trip; PF2x row = 320 bps in the study's results.md). This scaling is an assumption stated here, not a figure from the study.\n\n" + "\n".join(L) + "\n")

# ---------------- 3. Round-2 books: what-if 10-year re-simulation trade log ----------------
R2 = {"M-0019": "W-4h", "M-0020": "W-1d", "M-0021": "W-1w", "M-0035": "F-4h", "M-0036": "F-1d", "M-0037": "F-1w", "M-0040": "P-4h", "M-0041": "P-1d"}
t = pd.read_csv(f"{BT}/2026-12-06-what-if-1-5-10/outputs/trades-r2.csv", low_memory=False); t = t[t.window == "10y"]
nopen = t[t.still_open_at_end.astype(str).eq("True")].groupby("variant").size().to_dict()
t = t[~t.still_open_at_end.astype(str).eq("True")]
for mid, v in R2.items():
    g = t[t.variant == v]
    d = pd.DataFrame(dict(gross=(g.gross / g.notional).values, net=(g.net / g.notional).values, coin=g.coin.str.upper().values,
                          day=pd.to_datetime(g.fill_t, unit="s").dt.normalize().values))
    d["regime"] = "Unlabeled"
    for c, idx in d.groupby("coin").groups.items(): d.loc[idx, "regime"] = lab(c, d.loc[idx, "day"]).values
    d["rule"] = v; keep(mid, d, "rule")
    write(mid, "regimes", f"{STAMP}\n\n{POST}\n\nThe locked round-2 study kept summary JSON only (no per-trade rows; regime REPORT Dec 5). This split uses the per-trade log of the what-if backfill's re-simulation of the locked {v} rules, unchanged, over the 10-year trailing window "
          f"(2016-12-06 to 2026-12-06 16:00 MST; validated against the locked train counts, see `backtests/2026-12-06-what-if-1-5-10/results.md`). It is NOT the study's train/holdout. Source: `backtests/2026-12-06-what-if-1-5-10/outputs/trades-r2.csv`, window 10y, closed trades only "
          f"({nopen.get(v, 0)} still open at the end left out). Rule: REGIME-RULE view 1, coin label on the fill day (UTC). Costs: Kraken-primary rule row as charged by the engine.\n\n" + regime_table(d, "rule") + "\n")

# ---------------- 4. Backup phi-Winter pilot v1 (per-trade CSVs) ----------------
fr = []
for c in ["BTC", "ETH", "SOL"]:
    t = pd.read_csv(f"{BR}/raw/research/backup-phi-winter-pilot/trades_{c}-USD.csv")
    fr.append(pd.DataFrame(dict(coin=c, seg=np.where(t.train.astype(str).eq("True"), "train", "holdout"), gross=t.gross / 100, day=pd.to_datetime(t.date, utc=True).dt.normalize().dt.tz_localize(None))))
d = pd.concat(fr, ignore_index=True); d["net"] = d.gross - 0.007; d["regime"] = "Unlabeled"
for c, idx in d.groupby("coin").groups.items(): d.loc[idx, "regime"] = lab(c, d.loc[idx, "day"]).values
d["cell"] = d.coin + " / " + d.seg
keep("M-0120", d, "cell")
hdr = (f"{STAMP}\n\n{POST} Pilot v1 only (daily, 50-day hold, long or short by the phase flag); v2 and v3 kept no per-trade files that fit this view. Includes short trades: NOT EXECUTABLE BY the Owner on the short side. "
       "Source: `raw/research/backup-phi-winter-pilot/trades_<COIN>-USD.csv` (gross % per trade; read only). Team cost row = the pilot's own 0.70% round-trip base case (`results.json` net_0.7). All cells are far under 100 trades: INSUFFICIENT SAMPLE, descriptive only.")
write("M-0120", "regimes", hdr + " Rule: REGIME-RULE view 1, coin label on the entry day.\n\n" + regime_table(d, "cell") + "\n")
write("M-0120", "venues", hdr + "\n\n" + VHEAD + "\n\n" + venue_table(d, "cell", "0.70% round trip") + "\n")
# ---------------- 5. Quiet-vol breakout: venue rows from the study's per-segment summary (n, gross bps per trade) ----------------
fr = []
for c in ["BTC", "ETH"]:
    t = pd.read_csv(f"{BT}/2026-12-03-quiet-vol-breakout/exports/{c}_USD.csv")
    t = t[(t["mode"] == "long-only (primary)") & (t["row"] == "KT1")]
    for _, r in t.iterrows(): fr.append((f"{c} {r['group']} / {r['segment']}", int(r["n"]), r["gross bps"] / 1e4, r["net bps"] / 1e4))
L = ["| cell (long-only primary) | trades | before fees | team KT1 row (Kraken 160 bps + measured spread, 70 bps floor) | " + " | ".join(f"{v} ({f*100:.2f}%/fill)" for v, f, _ in jurisdiction) + " |", "|---|---:|---:|---:|" + "---:|" * len(MST)]
for k, n, g, ne in fr: L.append(f"| {k} | {n} | {pct(g, 3)} | {pct(ne, 3)} | " + " | ".join(pct(g - 2 * f, 3) for _, f, _ in jurisdiction) + " |")
write("M-0092", "venues", f"{STAMP}\n\n{POST} Built from the study's own per-segment summary rows (trade count and mean gross bps per trade), not from a per-trade file (none was kept); a mean minus a flat fee is exact for every trade that pays the fee. "
      "Source: `backtests/2026-12-03-quiet-vol-breakout/exports/BTC_USD.csv` and `ETH_USD.csv`, rows mode = long-only (primary), row = KT1 (read only). The long+short secondary rows are NOT EXECUTABLE BY the Owner and are left out.\n\n" + VHEAD + "\n\n" + "\n".join(L) + "\n")
# ---------------- 6. ETH/BTC rotation: after-fee weekly split (BTC label per week); before-fee not kept ----------------
t = pd.read_csv(f"{BT}/2026-12-03-b07-ethbtc-rotation/exports/weeks_all_variants.csv")
t["day"] = pd.to_datetime(t.week_start, utc=True).dt.normalize().dt.tz_localize(None); t["regime"] = lab("BTC", t["day"]).values
L = ["| variant / segment | regime | weeks | strategy after PF cost, mean per week | BTC benchmark, mean per week | excess after cost, mean per week | note |", "|---|---|---:|---:|---:|---:|---|"]
for (v, sg), g in t.groupby(["variant", "segment"], sort=False):
    for rg in RG:
        x = g[g.regime == rg]; n = len(x)
        if not n: L.append(f"| {v} / {sg} | {rg} | 0 | - | - | - | no weeks |"); continue
        L.append(f"| {v} / {sg} | {rg} | {n} | {pct(x.strat_net.mean(), 3)} | {pct(x.bench_net.mean(), 3)} | {pct(x.excess_net_PF.mean(), 3)} | {'too few to judge (under 30)' if n < 30 else ''} |")
write("M-0099", "regimes", f"{STAMP}\n\n{POST} Weekly rotation book: each row is one week. Source: `backtests/2026-12-03-b07-ethbtc-rotation/exports/weeks_all_variants.csv` (read only). Rule: REGIME-RULE view 1, BTC's label for the week (the rule's convention for weekly ETH/BTC books).\n\n"
      "Before fees: not measured. The export keeps the strategy's weekly return after the PF cost and the excess before and after cost, but not the strategy's own before-fee return (the Dec 5 regime report left this study out for that reason). After-cost figures only:\n\n" + "\n".join(L) + "\n")
write("M-0099", "venues", f"{STAMP}\n\nNot measured: the weekly export keeps the strategy return after the PF cost only, with no before-fee strategy return and no turnover column, so a fee-only venue row cannot be rebuilt from it without a new run. Source checked: `backtests/2026-12-03-b07-ethbtc-rotation/exports/weeks_all_variants.csv`.\n")
summary["M-0099"]["venues"] = "stated"
# ---------------- 7. Shorts-allowed set: quote the study's own regime-split files ----------------
sa = f"{BT}/2026-12-05-shorts-futures-set/results/SA"
tr = open(sa + "/regime-split-train.md").read().strip(); ho = open(sa + "/regime-split-holdout.md").read().strip()
write("M-0078", "regimes", f"{STAMP} Quoted as written from the study's own files (not recomputed): `backtests/2026-12-05-shorts-futures-set/results/SA/regime-split-train.md` and `regime-split-holdout.md`. "
      "Short trades: NOT EXECUTABLE BY the Owner. Descriptive only, never a gate.\n\n### Train\n\n" + tr.replace("## ", "#### ") + "\n\n### Holdout\n\n" + ho.replace("## ", "#### ") + "\n")
# ---------------- 8. Stated reasons (not measured / not applicable) ----------------
NOREG = {
 "M-0008": "Not measured: the ten-year DCA study kept daily account-value files only for the named schedules (M1, M2, B1, B1u, B2, C0, C3); the day-and-hour grid cells have no daily equity file and no per-buy file in the locked folder (`backtests/lookback-2026/ten-year/dca/outputs/`).",
 "M-0030": "Not measured: the Dec 3 pre-registered phi-levels test is written up in `raw/research/2026-12-03-phi-crypto-test.md` with summary statistics only; no per-trade export was kept (Dec 5 regime REPORT, 'no trade exports').",
 "M-0031": "NOT APPLICABLE because this is a review of published claims; it has no trading rule and no trades to label.",
 "M-0038": "Not measured: `backtests/2026-12-03-fib-kraken-alt-swings/` kept price data, results.md and results.json only, with no per-trade export (Dec 5 regime REPORT, 'no trade exports').",
 "M-0039": "Not measured: `backtests/2026-12-03-round-number-levels/` kept price data, results.md and results.json only, with no per-trade export (Dec 5 regime REPORT, 'no trade exports').",
 "M-0042": "Not measured: round 2 kept summary JSON and signal counts only (Dec 5 regime REPORT), and the what-if re-simulation did not include the P-veto comparison, so there is no per-trade log of the vetoed and kept S1 signals.",
 "M-0048": "Not measured: the ragged-gaps idea has a research write-up (`raw/research/2026-12-03-pulse-inter-trade-gaps.md`) and no per-trade export.",
 "M-0051": "Not measured: the unique-wallet test scores pump.fun tokens on a launch cohort (`backtests/2026-12-03-pulse-fresh-token-auc-unique-buyers/`, AUC on cohort features); the tokens have no Coinbase daily close for the REGIME-RULE label and the study kept no per-trade log.",
 "M-0055": "NOT APPLICABLE because this is a simulation of bot timing patterns, not trades on a price series.",
 "M-0065": "Not measured: smart-money copying exists as a research write-up (`raw/research/2026-12-03-whale-smart-money-copy-following.md`); there is no per-trade log on a Coinbase-labelled coin.",
 "M-0066": "Not measured: the rug-dev graveyard study is a classification of DEX token launches (`backtests/2026-12-03-rug-deployer-graveyard/data/label.csv`); the tokens have no Coinbase daily close for the REGIME-RULE label and no trades were kept.",
 "M-0074": "Not measured: the clean-creator study classifies DEX token creators; no per-trade export was kept and the tokens have no Coinbase daily close for the REGIME-RULE label.",
 "M-0075": "Not measured: the low-fee scalping study (126 variants, 1-minute bars) kept summary rows only, no per-trade rows (Dec 5 regime REPORT); `results-summary.md` shows the fee story per variant.",
 "M-0084": "Not measured: the time-of-day study kept hour-cell tables only (`backtests/2026-12-03-time-of-day/exports/`), with no per-trade dates to label (Dec 5 regime REPORT).",
 "M-0085": "Not measured: the CME weekend gap idea has a research write-up (`raw/research/2026-12-03-timing-time-of-day-sessions.md`) and no trade log.",
 "M-0086": "Not measured: the funding-rate windows study kept per-segment summary rows and an equity curve only, with no per-trade dates (Dec 5 regime REPORT).",
 "M-0089": "Not measured: the FOMC / CPI / NFP study kept window multiplier tables and an equity curve only, with no per-trade rows (Dec 5 regime REPORT).",
 "M-0090": "Not measured: the Upbit / Bithumb listing idea has a research write-up (`raw/research/2026-12-03-timing-korean-listings.md`) and no trade log.",
 "M-0092": "Not measured: the quiet-vol breakout study kept per-segment summary rows and a holdout-period equity curve only (`exports/equity_curve.csv` starts 2024-07-18), with no per-trade dates (Dec 5 regime REPORT).",
}
NOVEN = {
 "M-0030": "Not measured: no per-trade export was kept for the Dec 3 phi-levels test (summary statistics only), so the same trade log cannot be re-priced per venue.",
 "M-0031": "NOT APPLICABLE because this is a review of published claims with no trades.",
 "M-0038": "Not measured: no per-trade export in `backtests/2026-12-03-fib-kraken-alt-swings/` (results.md and results.json are summaries).",
 "M-0039": "Not measured: no per-trade export in `backtests/2026-12-03-round-number-levels/` (results.md and results.json are summaries).",
 "M-0048": "Not measured: research write-up only, no trade log.",
 "M-0051": "NOT APPLICABLE because it scores pump.fun DEX tokens that none of the five the Owner’s jurisdiction spot venues list; NOT EXECUTABLE BY the Owner on those venues.",
 "M-0055": "NOT APPLICABLE because it is a simulation of bot timing, with no fills to price.",
 "M-0065": "NOT APPLICABLE because it copies on-chain DEX wallets; the five the Owner’s jurisdiction spot venues do not list those tokens (NOT EXECUTABLE BY the Owner there). No trade log was kept either.",
 "M-0066": "NOT APPLICABLE because it classifies DEX token launches that the five the Owner’s jurisdiction spot venues do not list (NOT EXECUTABLE BY the Owner there); no fills were simulated.",
 "M-0074": "NOT APPLICABLE because it classifies DEX token creators that the five the Owner’s jurisdiction spot venues do not list (NOT EXECUTABLE BY the Owner there); no fills were simulated.",
 "M-0075": "Not measured as a five-venue table: the study kept summary rows only (no per-trade log). Its own cost rows (Hyperliquid taker/maker, team floor, Kraken taker 0.80% per side and 2x) are in `backtests/2026-12-04-lowfee-scalping/results-summary.md`; it is RESEARCH ONLY on Hyperliquid fees.",
 "M-0084": "Not measured: hour-cell tables only (`backtests/2026-12-03-time-of-day/exports/`), which already carry BUS and KT1 cost rows per cell; no per-trade log to re-price per venue.",
 "M-0085": "Not measured: research write-up only, no trade log.",
 "M-0086": "Not measured in this pass: the study's per-segment summary rows (n, gross bps) are split across numbered export files whose coin is not named in the file name; mapping them was not done here. No per-trade log was kept.",
 "M-0089": "Not measured: the study kept window multiplier tables and an equity curve, not per-trade gross returns.",
 "M-0078": "Not measured in this pass: per-trade files exist (`backtests/2026-12-05-shorts-futures-set/results/SA/per-trade-*.csv`, columns gross_ret and net_ret), but the gap between them (for example SA-P-1d holdout long: gross +0.023%, net -0.043% per trade) is far below the 1.60% Kraken round trip the study says it charged, so whether the columns are per position or per account was not confirmed; a fee-only venue row could be wrong by the position size, so none is shown. Short trades are NOT EXECUTABLE BY the Owner on the five the Owner’s jurisdiction spot venues.",
 "M-0090": "Not measured: research write-up only, no trade log.",
 "M-0146": "NOT APPLICABLE because the screen measures forward 5- and 15-minute returns after flagged taker-flow windows used as veto or skip flags; there is no round-trip trade log to re-price, and the result is INSUFFICIENT SAMPLE (no conclusion). Source: `backtests/2026-12-06-pulse-taker-flow/results.md`.",
 "M-0147": "NOT APPLICABLE because it is a classification screen on pump.fun DEX tokens (NOT EXECUTABLE BY the Owner; none of the five the Owner’s jurisdiction spot venues lists them), with no fills; result INSUFFICIENT SAMPLE (no verdict). Source: `backtests/2026-12-06-throwaway-funding-veto/results.md`.",
}
for mid, why in NOREG.items():
    if f"{mid}.regimes.md" in os.listdir(OUT): continue
    open(f"{OUT}/{mid}.regimes.md", "w").write(f"{STAMP}\n\n{why}\n"); summary.setdefault(mid, {})["regimes"] = "stated"
for mid, why in NOVEN.items():
    open(f"{OUT}/{mid}.venues.md", "w").write(f"{STAMP}\n\n{why}\n"); summary.setdefault(mid, {})["venues"] = "stated"
pd.concat(PT, ignore_index=True).to_csv(HERE + "/outputs/per-trade-labeled.csv", index=False, float_format="%.8g")
json.dump(summary, open(HERE + "/outputs/summary.json", "w"), indent=1)
print(json.dumps({k: list(v) for k, v in summary.items()}))
