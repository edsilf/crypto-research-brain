"""APPENDIX A counts ONLY for the throwaway-funding veto: flag counts and coverage on the already-fetched trace sample. Reads trace.jsonl and token mint times only. Does NOT read label.csv or any outcome/label/return column."""
import json, sys, os, hashlib, pandas as pd, numpy as np
B = os.path.abspath(os.path.join(os.path.dirname(__file__), "..")); TR = os.path.join(B, "2026-12-03-throwaway-funding-chain-veto", "data", "trace.jsonl")
tok = pd.read_parquet(os.path.join(B, "_shared", "token_table.parquet"), columns=["mint", "dev", "mint_ts"])
d0 = tok[tok.dev.notna()].sample(frac=1, random_state=20261203); first = {}
for dev, mt in zip(d0.dev, d0.mint_ts):
    if dev not in first: first[dev] = float(mt)
n = n_ok = n_hi = n_nosol = n_f1 = n_f2 = n_three = n_any = n_rpc = 0; jurisdiction_list = []
for l in open(TR):
    r = json.loads(l); h = r["hops"]; n += 1; mt = first[r["dev"]]; h0 = h[0] if h else {}
    st = h0.get("status")
    if st == "high_activity_not_traced": n_hi += 1
    elif st == "rpc_error": n_rpc += 1
    ok0 = st == "ok" and h0.get("funding")
    if ok0: n_ok += 1; jurisdiction_list.append(mt)
    elif st == "no_sol_increasing_tx": n_nosol += 1
    f1 = bool(ok0 and 0 <= mt - h0["funding"]["block_time"] <= 600); f2 = False
    if len(h) >= 3 and all(x.get("status") == "ok" and x.get("complete") and x.get("sigs_seen", 99) <= 15 for x in h[:3]):
        n_three += 1; fs = [x["first_seen"] for x in h[:3]]; f2 = bool(max(fs) - min(fs) <= 600)
    n_f1 += f1; n_f2 += f2; n_any += (f1 or f2)
cut = int(0.7 * len(jurisdiction_list)); ms = sorted(jurisdiction_list)
out = dict(traced_devs=n, measured_first_funding=n_ok, high_activity_not_traced=n_hi, no_sol_increasing_tx=n_nosol, rpc_error=n_rpc, three_wallets_traced_ok=n_three, F1_flagged=n_f1, F2_flagged=n_f2, F1_or_F2_flagged=n_any,
           power_note=("F1 or F2 flags < 100: INSUFFICIENT SAMPLE (pass bar needs >= 100 flagged)" if n_any < 100 else "F1 or F2 flags >= 100"), trace_sha256=hashlib.sha256(open(TR, "rb").read()).hexdigest(), labels_read=False)
json.dump(out, open(os.path.join(os.path.dirname(__file__), "APPENDIX-A-counts.json"), "w"), indent=1); print(json.dumps(out, indent=1))
