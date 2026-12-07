"""Trace funding chains for a random sample of MELT dev wallets via Solana public RPC (no key). Resumable cache: data/trace.jsonl. Stops at time cap.
usage: python fetch_trace.py [target_devs=400] [time_cap_s=1800]"""
import requests, time, json, sys, os, random, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "data", "trace.jsonl")
TARGET = int(sys.argv[1]) if len(sys.argv) > 1 else 400; CAP = int(sys.argv[2]) if len(sys.argv) > 2 else 1800
RPC = "https://api.mainnet-beta.solana.com"; T0 = time.time(); NCALL = 0; N429 = 0
def rpc(m, p):
    global NCALL, N429
    for i in range(8):
        time.sleep(0.55); NCALL += 1
        try:
            r = requests.post(RPC, json={"jsonrpc": "2.0", "id": 1, "method": m, "params": p}, timeout=40).json()
        except Exception: time.sleep(3); continue
        if "error" in r and r["error"].get("code") == 429: N429 += 1; time.sleep(3 + 3 * i); continue
        if "error" in r: return None
        return r["result"]
    return None
def oldest(addr, maxpages=3):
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
    rec = dict(dev=addr, hops=[])
    cur = addr
    for h in range(3):
        sigs, complete = oldest(cur)
        if sigs is None: rec["hops"].append(dict(address=cur, status="rpc_error")); break
        hop = dict(address=cur, sigs_seen=len(sigs), complete=complete, first_seen=sigs[-1]["blockTime"] if sigs else None)
        if not complete: hop["status"] = "high_activity_not_traced"; rec["hops"].append(hop); break
        if not sigs: hop["status"] = "no_history"; rec["hops"].append(hop); break
        f = first_funding(cur, sigs); hop["funding"] = f; hop["status"] = "ok" if f else "no_sol_increasing_tx"; rec["hops"].append(hop)
        if not f or not f["sender_guess"]: break
        cur = f["sender_guess"]
    return rec
tt = pd.read_parquet(os.path.join(HERE, "..", "_shared", "token_table.parquet"))
d = tt[tt.dev.notna()].sample(frac=1, random_state=20261203)
devs = []; seen = set()
for dev, mt in zip(d.dev, d.mint_ts):
    if dev not in seen: seen.add(dev); devs.append((dev, float(mt)))
devs = devs[:TARGET]
done = set()
if os.path.exists(OUT):
    for l in open(OUT): done.add(json.loads(l)["dev"])
print("target", len(devs), "already", len(done), flush=True)
with open(OUT, "a") as f:
    for dev, mt in devs:
        if dev in done: continue
        if time.time() - T0 > CAP: print("time cap reached"); break
        try: rec = trace(dev)
        except Exception as e: rec = dict(dev=dev, hops=[dict(status="exception:" + repr(e)[:80])])
        f.write(json.dumps(rec) + "\n"); f.flush()
print("done calls", NCALL, "429s", N429, "elapsed", round(time.time() - T0))
