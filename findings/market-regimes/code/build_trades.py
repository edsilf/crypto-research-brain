#!/usr/bin/env python3
"""Read-only: collect per-trade rows from finished backtests into one table, label regimes.
Never writes under backtests/. Output: findings/market-regimes/tables/trades_labeled.parquet"""
import os, glob, json, re
import pandas as pd, numpy as np
BR = "<brain-root>"; BT = BR + "/backtests"; OUT = BR + "/findings/market-regimes/tables"
BUS_RT = 0.0010
rows = []
def add(df, set_, family, strategy, block, coin, ts, gross, net, f, cost=None):
    d = pd.DataFrame(dict(set=set_, family=family, strategy=strategy, block=block, coin=coin,
                          ts=pd.to_datetime(ts, utc=True), gross=gross, net=net, f=f))
    d["cost"] = (d.gross - d.net) if cost is None else cost
    rows.append(d)

# four-mood (JSON trade lists, Kraken main row)
FMn = {"FM-FULL":"Four-mood full switcher","FM-CALM":"Four-mood calm leg","FM-RANGE":"Four-mood range leg",
       "FM-NERV":"Four-mood nervous leg","RF-HOLD":"Four-mood range-filter hold","S1pRF":"S1 + range filter","S2pRF":"S2 + range filter"}
for blk in ["train","holdout"]:
    for fp in glob.glob(f"{BT}/2026-12-04-four-mood/results-{blk}/*.json"):
        mem, univ = os.path.basename(fp)[:-5].split("__")
        if univ not in ("BASKET","U27"): continue
        T = json.load(open(fp)).get("trades_KRK_PF", [])
        if not T: continue
        t = pd.DataFrame(T); t = t[t.E.notna() & t.coin.notna()]
        if not len(t): continue  # RF-HOLD logs carry net only (no coin/prices): left out
        s = np.where(t.side.eq("short"), -1, 1)
        g = s*(t.X/t.E - 1)                       # gross return on position
        net = t.net/t.notional
        eq = t.equity_after - t.net
        add(pd.DataFrame(), "four-mood","Four-mood (regime switching)", FMn[mem], blk, t.coin, pd.to_datetime(t.entry_ts, unit="s", utc=True), g.values, net.values, (t.notional/eq).values)
# phi / winter-cycle / pulse csv logs
def csvset(pattern, set_, family, namefn):
    for fp in sorted(glob.glob(pattern)):
        if os.path.getsize(fp) < 20: continue
        t = pd.read_csv(fp)
        if not len(t): continue
        if "scored" in t: t = t[t.scored.astype(str).str.lower().eq("true")]
        if not len(t): continue
        name, blk = namefn(fp)
        add(None, set_, family, name, blk, t.coin, pd.to_datetime(t.fill_t, unit="s", utc=True),
            (t.gross/t.notional).values, (t.net/t.notional).values, (t.notional/t.eq_entry).values)
csvset(f"{BT}/2026-12-04-phi-designs/results/*/trades-*.csv","phi-designs","Golden-ratio (phi) designs",
       lambda fp:(fp.split("/")[-2], re.search(r"trades-(\w+)\.csv",fp).group(1)))
csvset(f"{BT}/2026-12-04-winter-cycle/results/WC-*/trades-*.csv","winter-cycle","D. Winter cycle rules (interim)",
       lambda fp:(fp.split("/")[-2], re.search(r"trades-(\w+)\.csv",fp).group(1)))
csvset(f"{BT}/2026-12-04-pulse-set/results/*-trades.csv","pulse-set","Pulse / volume ideas",
       lambda fp:("PULSE-"+re.search(r"(train|holdout)-(\w+-\w+)-trades",fp).group(2), re.search(r"(train|holdout)-",fp).group(1)))
# ten-year lookback S1/S2/V1-V6 (Kraken pf book)
LBn = {"S1_combined":"S1 trend+momentum","S2_J1K1_stop2ATR":"S2 weekly momentum","V1_S1_short_only":"V1 S1 short-only",
       "V2_S1_min_move_3x":"V2 S1 skip small targets","V3_S1_wide_slow":"V3 S1 wide/slow","V4_S1_fee_cap_0.1pct":"V4 S1 fee cap",
       "V5_S2_biweekly":"V5 S2 biweekly","V6_S1_short_only_min_move_3x":"V6 short-only + skip small"}
def mst(s): return pd.to_datetime(s.str.replace(" MST","-07:00").str.replace(" MDT","-06:00"), utc=True)
for k,n in LBn.items():
    t = pd.read_csv(f"{BT}/lookback-2026/ten-year/outputs/{k}_pf_trades.csv")
    add(None,"lookback-10y","S1/S2 lookback (ten-year)", n, "ten-year", t.sym, mst(t.entry_mst),
        (t.gross_usd/t.notional).values, (t.net_usd/t.notional).values, (t.notional/t.eq_entry).values)
# Dec 3 screens (unsized, 1 unit per trade)
B07 = {"15m-reversal":"15-min reversal","coinbase-premium":"Coinbase premium","fear-greed":"Fear & Greed extreme fear",
       "hash-ribbons":"Hash ribbons","liquidation-proxy":"Liquidation proxy","mstr-8k":"MSTR purchase filing",
       "sol-dex-volume":"SOL DEX volume","stablecoin-supply":"Stablecoin supply growth"}
for k,n in B07.items():
    t = pd.read_csv(f"{BT}/2026-12-03-b07-{k}/exports/trades_all_variants.csv")
    add(None,"dec3-screens","Dec 3 screens", n, t.segment.values, t.asset, t.entry_time, t.gross_bps.values/1e4, t.net_bps_PF.values/1e4, 1.0)
for v in ["J1K1","J2K2"]:
    t = pd.read_csv(f"{BT}/2026-12-03-b07-xs-momentum/exports/weeks_{v}.csv"); t = t[t.valid.astype(str).eq("True")].dropna(subset=["strat_g"])
    add(None,"dec3-screens","Dec 3 screens","Cross-section momentum (weekly)", t.segment.values, "BTC", t.week, t.strat_g.values, t.strat_n.values, 1.0)
# ETH/BTC rotation weekly file has no clean gross/cost split (excess vs benchmark only): left out

T = pd.concat(rows, ignore_index=True)
T["coin"] = T.coin.astype(str).str.replace("-USD","").str.upper()
T["day"] = T.ts.dt.tz_convert("UTC").dt.normalize().dt.tz_localize(None)
T["bus"] = T.gross - np.where(T.cost > 0, BUS_RT, 0.0)
# labels
reg = {}
for fp in glob.glob(BR + "/raw/history10y/1d/*.parquet"):
    p = pd.read_parquet(fp); p = p[~p.placeholder.astype(bool)]
    s = pd.Series(p.c.values, index=pd.to_datetime(p.ts, unit="s")).sort_index()
    s = s.asfreq("D").ffill()
    R = s.shift(1)/s.shift(91) - 1
    lab = pd.Series(np.where(R > .15, "Rising", np.where(R < -.15, "Falling", "Sideways")), index=s.index)
    lab[R.isna()] = "Unlabeled"
    reg[os.path.basename(fp)[:-8]] = pd.DataFrame(dict(label=lab, r90=R, close=s, ret=s.pct_change()))
pd.to_pickle(reg, OUT + "/regimes.pkl")
def lab(row_coin, days):
    r = reg.get(row_coin)
    if r is None: return pd.Series("Unlabeled", index=days.index)
    return days.map(r.label).fillna("Unlabeled")
T["regime"] = "Unlabeled"
for cn, idx in T.groupby("coin").groups.items():
    T.loc[idx, "regime"] = lab(cn, T.loc[idx, "day"]).values
ERAS = [("2017 bull","2017-01-01"),("2018 bear","2017-12-18"),("2019-20 chop","2018-12-16"),("2020-21 bull","2020-10-01"),
        ("2022 bear","2021-11-11"),("2023-24 recovery","2022-11-22"),("2025-26","2025-01-01")]
cuts = pd.to_datetime([e[1] for e in ERAS])
T["era"] = [ERAS[i][0] if i >= 0 else "pre-2017" for i in np.searchsorted(cuts, T.day.values, side="right") - 1]
T.to_parquet(OUT + "/trades_labeled.parquet")
print(T.groupby(["family","strategy"]).size().to_string()); print(T.regime.value_counts()); print(T.era.value_counts())
