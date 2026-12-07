"""LABEL-BLIND Helius pass for the too-active dev wallets of the throwaway-funding-veto extension pull (Helius free plan, approved by the Owner 2026-12-06 15:07 MST via Lead Brain).
Takes the devs whose first hop has status high_activity_not_traced in data/trace_v2.jsonl (public RPC could not page them) and traces dev, hop-1 and hop-2 wallets through Helius standard JSON-RPC
(getSignaturesForAddress, getTransaction; read-only), storing every signature's block time (up to MAXPAGES x 1,000; a wallet with more is incomplete and stays unknown). Output: data/trace_v2_helius.jsonl.
Never opens a label file. The API key is read from [your key file] (HELIUS_API_KEY), never printed, logged or written; every error text is redacted. Throttle < 10 requests/s (0.16 s spacing); credits tracked in data/helius_credits.json (assumption: 1 credit per standard RPC call).
usage: python fetch_trace_helius.py [--finalize]   (--finalize writes the Helius wallet list and sha256 into data/EXTENSION-MANIFEST.json after the public pull has ended)"""
import requests, time, json, sys, os, hashlib, re, datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..")); DATA = os.path.join(ROOT, "data")
SRC = os.path.join(DATA, "trace_v2.jsonl"); OUT = os.path.join(DATA, "trace_v2_helius.jsonl"); CRED = os.path.join(DATA, "helius_credits.json"); MAN = os.path.join(DATA, "EXTENSION-MANIFEST.json")
MAXPAGES = 60; MAX_CALLS = 150000; SPACING = 0.16
KEY = None
for line in open("[your key file]"):
    m = re.match(r"\s*(?:export\s+)?HELIUS_API_KEY\s*=\s*['\"]?([^'\"\s]+)", line)
    if m: KEY = m.group(1)
assert KEY, "HELIUS_API_KEY not found"
URL = "https://mainnet.helius-rpc.com/?api-key=" + KEY; NCALL = 0; N429 = 0
def red(x): return str(x).replace(KEY, "<redacted>")
def rpc(m, p):
    global NCALL, N429
    for i in range(6):
        if NCALL >= MAX_CALLS: raise RuntimeError("call budget reached")
        time.sleep(SPACING); NCALL += 1
        try: r = requests.post(URL, json={"jsonrpc": "2.0", "id": 1, "method": m, "params": p}, timeout=60).json()
        except Exception as e: print("request error:", red(type(e).__name__), flush=True); time.sleep(3); continue
        if "error" in r and r["error"].get("code") in (429, -32429): N429 += 1; time.sleep(3 + 3 * i); continue
        if "error" in r: return None
        return r["result"]
    return None
def sigs_of(addr):
    before = None; allsigs = []
    for _ in range(MAXPAGES):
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
    rec = dict(dev=addr, via="helius", hops=[]); cur = addr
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
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def too_active():
    out = []
    for l in open(SRC):
        try: r = json.loads(l)
        except Exception: continue
        if r["hops"] and r["hops"][0].get("status") == "high_activity_not_traced": out.append(r["dev"])
    return out
if "--finalize" in sys.argv:
    m = json.load(open(MAN)); devs = [json.loads(l)["dev"] for l in open(OUT)] if os.path.exists(OUT) else []
    m["helius_trace_sha256"] = sha(OUT) if os.path.exists(OUT) else None; m["helius_traced_devs"] = len(devs); m["helius_wallets_traced_with_helius"] = devs; m["helius_fetch_code_sha256"] = sha(__file__)
    c = json.load(open(CRED)) if os.path.exists(CRED) else {}; m["helius_calls_total"] = c.get("calls_total"); m["helius_credit_assumption"] = "1 credit per standard RPC call (not verified against the Helius dashboard)"
    m["helius_note"] = "Helius used only to trace the too-active dev wallets (high_activity_not_traced on the public RPC pass); label-blind; key never stored"; json.dump(m, open(MAN, "w"), indent=1); print("finalized", len(devs)); sys.exit(0)
done = {}
if os.path.exists(OUT):
    for l in open(OUT):
        try: r = json.loads(l); done[r["dev"]] = r
        except Exception: pass
cred = json.load(open(CRED)) if os.path.exists(CRED) else dict(calls_total=0, runs=[])
todo = [d for d in too_active() if d not in done]; print("too-active devs:", len(todo) + len(done), "already traced via Helius:", len(done), "todo:", len(todo), flush=True); t0 = time.time()
try:
    with open(OUT, "a") as f:
        for d in todo:
            try: rec = trace(d)
            except RuntimeError as e: print("stop:", red(e)); break
            except Exception as e: rec = dict(dev=d, via="helius", hops=[dict(status="exception:" + red(repr(e))[:80])])
            done[d] = rec; f.write(json.dumps(rec) + "\n"); f.flush()
            if len(done) % 5 == 0: print(len(done), "calls", NCALL, round(time.time() - t0), flush=True)
finally:
    cred["calls_total"] = cred.get("calls_total", 0) + NCALL; cred["runs"].append(dict(at=dt.datetime.now().astimezone().isoformat(), calls=NCALL, http429=N429, devs_traced_after=len(done))); json.dump(cred, open(CRED, "w"), indent=1)
print("done; calls this run", NCALL, "429s", N429, "total credits assumed", cred["calls_total"])
