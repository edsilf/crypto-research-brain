"""Parse MELT (git-disl/MELT, CC BY-NC 4.0) pre-migration pump.fun transactions into one row per token.
Inputs (downloaded by fetch_melt.sh):  data/pre_migration_tx/<mint>.jsonl, bundle/{first_sig_signer.jsonl,bundle2sig_filtered.pkl,exchange_account.txt}
Output: token_table.parquet (one row per mint). No outcomes are used here; outcomes come from label.csv.
Features are defined in test_plan.md of each test (pre-registered before analysis)."""
import json, os, sys, pickle, glob, math
import numpy as np, pandas as pd
from multiprocessing import Pool
from collections import defaultdict

TX_DIR = BUNDLE_DIR = None
ACCOUNT2SIGNER = {}; SIG2BUNDLE = {}

def init(tx_dir, bundle_dir):
    global TX_DIR, BUNDLE_DIR, ACCOUNT2SIGNER, SIG2BUNDLE
    TX_DIR, BUNDLE_DIR = tx_dir, bundle_dir
    ex = set(l.strip() for l in open(os.path.join(bundle_dir, "exchange_account.txt")))
    for line in open(os.path.join(bundle_dir, "first_sig_signer.jsonl")):
        d = json.loads(line)
        if d.get("account") and d.get("signer") and d["signer"] not in ex:
            ACCOUNT2SIGNER[d["account"]] = d["signer"]
    b2s = pickle.load(open(os.path.join(bundle_dir, "bundle2sig_filtered.pkl"), "rb"))
    for b, sigs in b2s.items():
        for s in sigs: SIG2BUNDLE[s] = b

class UF:
    def __init__(s): s.p = {}
    def f(s, x):
        s.p.setdefault(x, x)
        while s.p[x] != x:
            s.p[x] = s.p[s.p[x]]; x = s.p[x]
        return x
    def u(s, a, b): s.p[s.f(a)] = s.f(b)

def ewma_ratio(ts, t0, t1, hl_bins=6):
    nb = int((t1 - t0) // 10) + 1
    c = np.zeros(nb)
    for t in ts:
        if t0 <= t <= t1: c[min(int((t - t0) // 10), nb - 1)] += 1
    a = 1 - 0.5 ** (1 / hl_bins); e = 0.0; mx = 0.0
    for x in c:
        e = a * x + (1 - a) * e; mx = max(mx, e)
    return (e / mx) if mx > 0 else float("nan")

def fade_feats(ts, mig):
    out = {}
    for W in (300, 900):
        w = [t for t in ts if mig - W <= t <= mig]
        out[f"n_{W}"] = len(w)
        if len(w) >= 21:
            gaps = np.diff(w); y = np.log1p(gaps); x = (np.array(w[1:]) - (mig - W)) / 60.0
            xc = x - x.mean(); out[f"slope_{W}"] = float((xc * (y - y.mean())).sum() / (xc ** 2).sum()) if (xc ** 2).sum() > 0 else float("nan")
        else:
            out[f"slope_{W}"] = float("nan")
        out[f"ewma_ratio_{W}"] = ewma_ratio(w, mig - W, mig) if len(w) else float("nan")
    return out

def parse_one(mint):
    try:
        rows = [json.loads(l) for l in open(os.path.join(TX_DIR, mint + ".jsonl"))]
    except Exception:
        return None
    if not rows: return None
    rows.sort(key=lambda r: (r["timestamp"], r.get("block_slot", 0), r.get("block_index", 0)))
    if "mint" not in rows[0]["type"]: return None
    mint_ts = rows[0]["timestamp"]; mig_ts = rows[-1]["timestamp"]
    dev = None
    if rows[0]["type"] == "mint&swap" and rows[0]["trader_map"]:
        dev = next(iter(rows[0]["trader_map"]))
    elif len(rows) > 1 and rows[0]["type"] == "mint" and rows[1]["type"] == "swap" and rows[1]["trader_map"]:
        dev = next(iter(rows[1]["trader_map"]))
    hold = defaultdict(float); uf_all = UF(); uf_co = UF(); uf_sg = UF(); uf_jt = UF()
    sg_first = {}; jt_first = {}
    swap_ts = []; n_wash = 0; buys = 0; sells = 0
    first_buyers = []; seen = set(); first_buy_amt = {}
    for r in rows:
        if r["type"] == "zero": n_wash += 1; continue
        tm = r["trader_map"]; isswap = "swap" in r["type"]
        if isswap: swap_ts.append(r["timestamp"])
        if isswap and len(tm) > 1:
            ks = list(tm); 
            for k in ks[1:]: uf_co.u(ks[0], k); uf_all.u(ks[0], k)
        b = SIG2BUNDLE.get(r["signature"]) if (isswap and tm) else None
        for acct, v in tm.items():
            hold[acct] += v
            if isswap:
                if v > 0:
                    buys += 1
                    if acct not in seen and len(first_buyers) < 10: first_buyers.append(acct); seen.add(acct); first_buy_amt[acct] = v
                elif v < 0: sells += 1
            sg = ACCOUNT2SIGNER.get(acct)
            if sg is not None:
                if sg in sg_first: uf_sg.u(sg_first[sg], acct); uf_all.u(sg_first[sg], acct)
                else: sg_first[sg] = acct
            if b is not None:
                if b in jt_first: uf_jt.u(jt_first[b], acct); uf_all.u(jt_first[b], acct)
                else: jt_first[b] = acct
    if not hold: return None
    tot = sum(hold.values()) or 1e-6
    amts = np.array(sorted(hold.values(), reverse=True))
    def share(uf):
        groups = defaultdict(float); members = defaultdict(int)
        for a in hold:
            if a in uf.p:
                r_ = uf.f(a); groups[r_] += hold[a]; members[r_] += 1
        big = {k: v for k, v in groups.items() if members[k] > 1}
        return (sum(max(v, 0) for v in big.values()) / tot, (max(big.values()) / tot) if big else 0.0, len(big))
    sh_all, mx_all, nc_all = share(uf_all); sh_co, _, _ = share(uf_co); sh_sg, _, _ = share(uf_sg); sh_jt, _, _ = share(uf_jt)
    d = dict(mint=mint, mint_ts=mint_ts, mig_ts=mig_ts, n_tx=len(rows), n_wash=n_wash, n_buy=buys, n_sell=sells,
             time_span=mig_ts - mint_ts, dev=dev, dev_signer=ACCOUNT2SIGNER.get(dev) if dev else None,
             dev_hold_pct=(hold.get(dev, 0.0) / tot) if dev else float("nan"),
             n_holders=int((amts >= 1).sum()), top10_raw_pct=float(amts[:10].sum() / tot),
             early10_initial_pct=float(sum(first_buy_amt.values()) / tot),
             bundled_all=sh_all, bundled_max_cluster=mx_all, n_clusters=nc_all,
             bundled_copurchase=sh_co, bundled_signer=sh_sg, bundled_jito=sh_jt)
    d.update(fade_feats(swap_ts, mig_ts))
    return d

def main(tx_dir, bundle_dir, out, workers=8):
    init(tx_dir, bundle_dir)
    mints = sorted(os.path.basename(p)[:-6] for p in glob.glob(os.path.join(tx_dir, "*.jsonl")))
    with Pool(workers) as p:
        res = [r for r in p.imap_unordered(parse_one, mints, chunksize=50) if r]
    df = pd.DataFrame(res); df.to_parquet(out); print("tokens parsed", len(df), "of", len(mints))
if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 8)
