#!/usr/bin/env python3
"""B07 item 9: Strategy (MSTR) Monday BTC-purchase 8-Ks. Plan + Amendment 1. Data: SEC EDGAR + Coinbase BTC-USD 1h."""
import sys, os, json, re, html, numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-03-b07-_batch")); import b07lib as L, b07engine as E
from scipy import stats as sst
HERE = os.path.dirname(os.path.abspath(__file__))
idx = json.load(open(os.path.join(L.DATA, "edgar_8k_index.json")))
pat = re.compile(r'(acquired|purchased)[^.]{0,200}?bitcoin|bitcoin[^.]{0,200}?(acquired|purchased)', re.I)
amt = re.compile(r'approximately\s+[0-9][0-9,]*\s+bitcoins?', re.I)
tab = re.compile(r'BTC (?:Acquired|Purchased)[^$]{0,400}?Average Purchase Price(?: \(\d\))? ([0-9][0-9,]*) \$')
ev = {}
for x in idx:
    t = open(os.path.join(L.DATA, "edgar_8k", x["acc"] + ".htm"), errors="ignore").read(); t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    a = bool(pat.search(t)) and bool(amt.search(t)); m = tab.search(t[t.find("BTC Update"):]) if "BTC Update" in t else None
    b = bool(m and int(m.group(1).replace(",", "")) > 0)
    d = pd.Timestamp(x["filingDate"])
    if (a or b) and d.weekday() == 0:
        acc = pd.Timestamp(x["accepted"].replace("Z", "")).tz_localize("UTC")
        ev[d] = min(ev.get(d, acc), acc)
px = L.load_cb("BTC-USD", 3600, fill=True); T = px.index; n = len(T); o = px.open.values
pos = pd.Series(np.arange(n), index=T)
def slot(day, after=None):
    t9 = pd.Timestamp(day.date()).tz_localize("America/New_York") + pd.Timedelta(hours=9); t9 = t9.tz_convert("UTC")
    t = max(t9, after) if after is not None else t9; t = t.ceil("h"); return int(pos.get(t, -1)) if t in pos.index else -1
first = min(ev); mondays = pd.date_range(first, T[-1].tz_localize(None).normalize(), freq="W-MON")
ev_idx = {d: slot(d, a) for d, a in ev.items()}; ctl_idx = {d: slot(d) for d in mondays if d not in ev}
allmon = sorted(set(i for i in list(ev_idx.values()) + list(ctl_idx.values()) if i >= 0))
evs = sorted(i for i in ev_idx.values() if i >= 0)
rows = []; es = {}
for h in (1, 24, 72):
    e_ = np.array([o[i + h] / o[i] - 1 for i in evs if i + h < n]); c_ = np.array([o[i + h] / o[i] - 1 for i in ctl_idx.values() if 0 <= i and i + h < n])
    w = sst.ttest_ind(e_, c_, equal_var=False, alternative="greater")
    es[f"{h}h"] = dict(n_event=len(e_), n_control=len(c_), event_mean_bps=float(e_.mean() * 1e4), control_mean_bps=float(c_.mean() * 1e4), diff_bps=float((e_.mean() - c_.mean()) * 1e4), welch_t=float(w.statistic), p_one=float(w.pvalue))
hp = L.holm([es[k]["p_one"] for k in es]); [es[k].__setitem__("holm_p", p) for k, p in zip(es, hp)]
variants = []
for h in (1, 24, 72):
    enter = np.zeros(n, bool); enter[[i for i in evs if i + h < n]] = True
    variants.append(dict(name=f"event_{h}h", asset="BTC", times=T, opn=o, trades=E.machine(enter, np.zeros(n, bool), h, n), elig=allmon, cond=(enter, np.zeros(n, bool)), max_hold=h))
pd.DataFrame([dict(monday=str(d.date()), accepted_utc=str(ev[d]), entry_bar=str(T[ev_idx[d]]) if ev_idx[d] >= 0 else "no bar") for d in sorted(ev)]).to_csv(os.path.join(HERE, "exports_event_list.csv"), index=False)
notes = (f"Purchase-8-K Mondays: {len(ev)} (first {first.date()}), control Mondays {len(ctl_idx)}. Entry first hourly open >= max(Mon 09:00 ET, EDGAR acceptance). "
         f"Event study (Welch, one-sided, Holm over 3 windows): {json.dumps(es)}. Trading rule primary fixed at 24h by plan.")
r = E.evaluate(HERE, "B07 item 9: Strategy (MSTR) Monday BTC-purchase 8-K, long BTC (event study + rule)", variants, notes, fixed_primary="event_24h", event_stat=es)
if r: print(len(ev), es, r["trade_count"], r["mean_net_bps"], r["t_stat"], r["verdict"])
