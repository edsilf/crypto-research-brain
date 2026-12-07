#!/usr/bin/env python3
"""B07 item 6: 15-minute reversal after taker-aggressive candles (known-negative cost control). Arms T (Kraken trades) and U (Coinbase 15m)."""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch")); import b07lib as L, b07engine as E
HERE = os.path.dirname(os.path.abspath(__file__))
WIN0 = pd.Timestamp("2026-11-02", tz="UTC")
variants = []; tinfo = {}
for asset, kp in (("BTC", "XBTUSD"), ("ETH", "ETHUSD"), ("SOL", "SOLUSD")):
    # Arm U: Coinbase 15m candles, trigger = bar return < 0 (volume > 0); long next bar open -> close (= following open)
    px = L.load_cb(f"{asset}-USD", 900, fill=True); T = px.index; n = len(T)
    trig = ((px.close < px.open) & (px.volume > 0)).values; e = np.r_[False, trig[:-1]]
    variants.append(dict(name=f"U_{asset}", asset=asset, times=T, opn=px.open.values, trades=E.machine(e, np.zeros(n, bool), 1, n), elig=list(range(1, n - 1)), cond=(e, np.zeros(n, bool)), max_hold=1))
    # Arm T: Kraken trades -> 15m bars with taker-buy share
    tr = pd.read_csv(os.path.join(L.DATA, f"kraken_trades_{kp}.csv")); tr["t"] = pd.to_datetime(tr.time, unit="s", utc=True)
    last_full = tr.t.max().floor("15min")            # drop the last (possibly partial) bar
    tr = tr[(tr.t >= WIN0) & (tr.t < last_full)]
    g = tr.groupby(tr.t.dt.floor("15min")); b = pd.DataFrame(dict(open=g.price.first(), close=g.price.last(), vol=g.volume.sum(), buy=tr[tr.side == "b"].groupby(tr.t.dt.floor("15min")).volume.sum()))
    idx = pd.date_range(WIN0, last_full - pd.Timedelta(minutes=15), freq="15min", tz="UTC"); b = b.reindex(idx)
    b["close"] = b.close.ffill(); miss = b.open.isna(); b.loc[miss, "open"] = b.close.shift(1)[miss]; b.loc[miss, "close"] = b.loc[miss, "open"]
    b["vol"] = b.vol.fillna(0); b["buy"] = b.buy.fillna(0); b = b.dropna(subset=["open"])
    share = b.buy / b.vol.replace(0, np.nan); med = share.rolling(96, min_periods=96).median().shift(1)
    trigT = ((b.close < b.open) & (share < med) & (b.vol > 0)).values; okT = med.notna().values
    # next-bar open = this bar's close; exit at next bar close = open of the bar after
    o = np.r_[b.open.values, b.close.values[-1]]; TT = b.index.append(pd.DatetimeIndex([b.index[-1] + pd.Timedelta(minutes=15)])); n2 = len(o)
    e2 = np.r_[False, trigT]; e2 = e2[:n2]; ok2 = np.r_[False, okT][:n2]
    tinfo[asset] = dict(kraken_pair=kp, window_start=str(WIN0), window_end_exclusive=str(last_full), bars=int(len(b)), trades_rows=int(len(tr)))
    variants.append(dict(name=f"T_{asset}", asset=asset, times=TT, opn=o, trades=E.machine(e2, np.zeros(n2, bool), 1, n2), elig=list(np.where(ok2)[0][:-1]), cond=(e2, np.zeros(n2, bool)), max_hold=1))
notes = ("Arm U = Coinbase 15m (2023-01-01..2026-12-03), trigger red bar; Arm T = Kraken trades 15m bars, trigger red bar AND taker-buy share < prior-96-bar median. Long next bar, 1 bar hold. "
         f"Arm T windows (plan allowed shortening if the fetch could not finish): {json.dumps(tinfo)}. Maker-limit variant not measured (needs book replay). "
         "PREDICTION (spec): net <= 0 at the cost.")
r = E.evaluate(HERE, "B07 item 6: 15-minute reversal after down/taker-sell candles (long next bar)", variants, notes, wf_unit="auto")
if r:
    pred = {}
    for k, x in r["rows"].items():
        h = x["holdout"]; pred[k] = dict(n=h["n"], gross_bps=h["mean_gross_bps"], net_PF_bps=h["mean_net_bps"], net_S_BA4_bps=h["rows"]["S_BA4"]["net_bps"], net_S_BA14_bps=h["rows"]["S_BA14"]["net_bps"],
                                         confirmed_net_le_0_at_PF=None if h["mean_net_bps"] is None else bool(h["mean_net_bps"] <= 0), confirmed_net_le_0_at_S_BA4=None if h["rows"]["S_BA4"]["net_bps"] is None else bool(h["rows"]["S_BA4"]["net_bps"] <= 0))
    j = json.load(open(os.path.join(HERE, "results.json"))); j["prediction_net_le_0"] = pred; j["arm_T_windows"] = tinfo; L.write_json(HERE, j)
    open(os.path.join(HERE, "results.md"), "a").write("\n## Prediction check (holdout): net <= 0?\n" + "\n".join(f"- {k}: {json.dumps(v)}" for k, v in pred.items()) + "\n")
    print(r["primary"], r["trade_count"], r["mean_net_bps"], r["t_stat"], r["verdict"]); print(json.dumps(pred))
