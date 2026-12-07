"""Throwaway-funding veto v2: LABEL-BLIND data pull. Traces dev wallets (dev, hop-1 funder, hop-2 funder) via Solana public RPC (api.mainnet-beta.solana.com; no key, no Helius) and stores every signature's block time.
Reads ONLY the MELT token table columns mint/dev/mint_ts. Never opens label.csv or any outcome column. Stop rule (PREREG section 3, time cap per the dated addendum): first of 1,000 devs, time cap, or 150 devs flagged F1 or F2 (flag counts only).
Resumable: data/trace_v2.jsonl. usage: python fetch_trace_v2.py [max_devs=1000] [cap_s=9000] [flag_stop=150]"""
import requests, time, json, sys, os, hashlib, datetime as dt, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..")); B = os.path.abspath(os.path.join(ROOT, ".."))
OUT = os.path.join(ROOT, "data", "trace_v2.jsonl"); MAN = os.path.join(ROOT, "data", "EXTENSION-MANIFEST.json")
MAXD = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 9000; FSTOP = int(sys.argv[3]) if len(sys.argv) > 3 else 150
RPC = "https://api.mainnet-beta.solana.com"; T0 = time.time(); NCALL = 0; N429 = 0
def rpc(m, p):
    global NCALL, N429
    for i in range(8):
        time.sleep(0.55); NCALL += 1
        try: r = requests.post(RPC, json={"jsonrpc": "2.0", "id": 1, "method": m, "params": p}, timeout=40).json()
        except Exception: time.sleep(3); continue
        if "error" in r and r["error"].get("code") == 429: N429 += 1; time.sleep(3 + 3 * i); continue
        if "error" in r: return None
        return r["result"]
    return None
def sigs_of(addr, maxpages=3):
    before = None; allsigs = []
    for _ in range(maxpages):
        p = {"limit": 1000}
        if before: p["before"] = before
        r = rpc("getSignaturesForAddress", [addr, p])
        if r is None: return None, False
        allsigs += r
        if len(r) < 1000: return allsigs, True
        before = r[-1]["signature"]
    return allsigs, False
def first_funding(addr, sigs):
    for s in sigs[::-1][:2]:
        tx = rpc("getTransaction", [s["signature"], {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 0}])
        if not tx or tx.get("meta") is None: continue
        keys = [k["pubkey"] if isinstance(k, dict) else k for k in tx["transaction"]["message"]["accountKeys"]]
        if addr not in keys: continue
        i = keys.index(addr); pre = tx["meta"]["preBalances"]; post = tx["meta"]["postBalances"]
        if post[i] > pre[i]:
            d = [(pre[j] - post[j], keys[j]) for j in range(len(keys)) if j != i]; d.sort(reverse=True)
            return dict(sig=s["signature"], block_time=s["blockTime"], lamports=post[i] - pre[i], sender_guess=d[0][1] if d and d[0][0] > 0 else None)
    return None
def trace(addr):
    rec = dict(dev=addr, hops=[]); cur = addr
    for h in range(3):
        sigs, complete = sigs_of(cur)
        if sigs is None: rec["hops"].append(dict(address=cur, status="rpc_error")); break
        hop = dict(address=cur, sigs_seen=len(sigs), complete=complete, first_seen=sigs[-1]["blockTime"] if sigs else None, sig_times=[s["blockTime"] for s in sigs])
        if not complete: hop["status"] = "high_activity_not_traced"; rec["hops"].append(hop); break
        if not sigs: hop["status"] = "no_history"; rec["hops"].append(hop); break
        f = first_funding(cur, sigs); hop["funding"] = f; hop["status"] = "ok" if f else "no_sol_increasing_tx"; rec["hops"].append(hop)
        if not f or not f["sender_guess"]: break
        cur = f["sender_guess"]
    return rec
def flags(rec, mt):
    h = rec["hops"]; h0 = h[0] if h else {}; ok0 = h0.get("status") == "ok" and h0.get("funding")
    f1 = bool(ok0 and 0 <= mt - h0["funding"]["block_time"] <= 600); f2 = False
    if len(h) >= 3 and all(x.get("status") == "ok" and x.get("complete") for x in h[:3]):
        if all(sum(1 for t in x["sig_times"] if t <= mt) <= 15 for x in h[:3]):
            fs = [x["first_seen"] for x in h[:3]]; f2 = bool(max(fs) - min(fs) <= 600)
    return f1, f2
tok = pd.read_parquet(os.path.join(B, "_shared", "token_table.parquet"), columns=["mint", "dev", "mint_ts"])   # label-blind: no label file is opened
d0 = tok[tok.dev.notna()].sample(frac=1, random_state=20261203); devs = []; seen = set()
for dev, mt in zip(d0.dev, d0.mint_ts):
    if dev not in seen: seen.add(dev); devs.append((dev, float(mt)))
devs = devs[:MAXD]; mtof = dict(devs); done = {}
if os.path.exists(OUT):
    for l in open(OUT):
        try: r = json.loads(l); done[r["dev"]] = r
        except Exception: pass
def counts():
    n = len(done); f1 = f2 = anyf = 0
    for dv, r in done.items():
        a, b = flags(r, mtof[dv]); f1 += a; f2 += b; anyf += (a or b)
    return n, f1, f2, anyf
start_iso = dt.datetime.now().astimezone().isoformat(); stop = None; print("target", len(devs), "already", len(done), flush=True)
with open(OUT, "a") as f:
    for dev, mt in devs:
        if dev in done: continue
        n, f1, f2, anyf = counts()
        if anyf >= FSTOP: stop = f"flag_stop {anyf} >= {FSTOP}"; break
        if time.time() - T0 > CAP: stop = f"time_cap {CAP}s"; break
        try: rec = trace(dev)
        except Exception as e: rec = dict(dev=dev, hops=[dict(status="exception:" + repr(e)[:80])])
        done[dev] = rec; f.write(json.dumps(rec) + "\n"); f.flush()
        if len(done) % 25 == 0: print(len(done), counts(), round(time.time() - T0), flush=True)
if stop is None: stop = f"max_devs {len(devs)} reached" if len(done) >= len(devs) else "ended"
n, f1, f2, anyf = counts(); nm = sum(1 for r in done.values() if r["hops"] and r["hops"][0].get("status") == "ok" and r["hops"][0].get("funding")); hi = sum(1 for r in done.values() if r["hops"] and r["hops"][0].get("status") == "high_activity_not_traced")
man = dict(kind="label-blind extension pull (data only, no label file opened)", started=start_iso, ended=dt.datetime.now().astimezone().isoformat(), stop_reason=stop, devs_traced=n, first_funding_measured=nm, high_activity_not_traced=hi, F1_flagged=f1, F2_at_launch_flagged=f2, F1_or_F2_flagged=anyf,
           rpc_calls_this_session=NCALL, rpc_429_this_session=N429, trace_file="data/trace_v2.jsonl", trace_sha256=hashlib.sha256(open(OUT, "rb").read()).hexdigest(), fetch_code_sha256=hashlib.sha256(open(__file__, "rb").read()).hexdigest(),
           rpc="https://api.mainnet-beta.solana.com (public, no key)", labels_read=False)
json.dump(man, open(MAN, "w"), indent=1); print(json.dumps(man, indent=1))
