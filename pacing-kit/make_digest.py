#!/usr/bin/env python3
"""One-screen digest of a study result. READ-ONLY on inputs; prints to stdout (or --out FILE).
Usage: make_digest.py RESULTS.json [--out DIGEST.md] [--top 5]
Shows: before and after fees, the 5 cheapest venues, an out-of-sample / walk-forward line. Numbers rounded.
Understands (a) "books" results: {"books": {key: {book,row,block,trades,gross_usd,net_usd,total_return,...}}}
and (b) a generic digest-input: {"title":..,"before_fees":x,"after_fees":y,"venues":{name:round_trip_cost},
"out_of_sample":{"label":..,"value":..}}. Missing parts print 'n/a' (never guessed)."""
import json, sys, argparse
def r(x, n=2):
    return "n/a" if x is None else (f"{x:,.{n}f}" if isinstance(x, (int, float)) else str(x))
def pct(x): return "n/a" if x is None else f"{x*100:.1f}%"
def main():
    a = argparse.ArgumentParser(); a.add_argument("f"); a.add_argument("--out"); a.add_argument("--top", type=int, default=5)
    a = a.parse_args(); d = json.load(open(a.f)); L = []
    L.append(f"# DIGEST: {d.get('title', a.f.split('/')[-2] if '/' in a.f else a.f)}  (script-made, rounded)")
    venues = d.get("venues"); fees = None
    if isinstance(d.get("rt_table"), dict):  # per-coin round-trip cost by venue row
        acc = {}
        for coin, v in d["rt_table"].items():
            for k, c in v.items(): acc.setdefault(k, []).append(c)
        venues = {k: sum(v)/len(v) for k, v in acc.items()}
    if "books" in d:
        by = {}
        for v in d["books"].values():
            by.setdefault((v.get("book"), v.get("row")), {})[v.get("block")] = v
        L.append("\n## Before vs after fees (net_usd / gross_usd in USD, all blocks summed)")
        L.append("| book | venue/row | trades | before fees | after fees |\n|---|---|---|---|---|")
        for (b, row), blk in sorted(by.items(), key=lambda kv: str(kv[0])):
            tr = sum(x.get("trades", 0) for x in blk.values())
            g = sum(x.get("gross_usd", 0) or 0 for x in blk.values()); n = sum(x.get("net_usd", 0) or 0 for x in blk.values())
            L.append(f"| {b} | {row} | {tr} | {r(g,0)} | {r(n,0)} |")
        oos = [(k, v) for k, v in by.items() if len(v) > 1]
        L.append("\n## Out-of-sample / walk-forward")
        L.append("Blocks present per book/row: " + ", ".join(sorted({x for _, v in oos for x in v})) if oos else "n/a (single block)")
        for (b, row), blk in oos[:a.top]:
            L.append(f"- {b} {row}: " + "; ".join(f"block {k}: net {r(v.get('net_usd'),0)}" for k, v in sorted(blk.items())))
    else:
        L.append(f"\n## Before vs after fees\n- before fees: {r(d.get('before_fees'))}\n- after fees: {r(d.get('after_fees'))}")
        o = d.get("out_of_sample") or d.get("walk_forward")
        L.append("\n## Out-of-sample / walk-forward\n" + (f"- {o.get('label','OOS')}: {r(o.get('value'))}" if isinstance(o, dict) else "n/a"))
    L.append(f"\n## {a.top} cheapest venues (average round-trip cost, lowest first)")
    if venues:
        for k, c in sorted(venues.items(), key=lambda kv: kv[1])[:a.top]: L.append(f"- {k}: {pct(c)}")
    else: L.append("n/a (no venue costs in the result)")
    out = "\n".join(L) + "\n"
    (open(a.out, "w").write(out) if a.out else print(out))
main()
