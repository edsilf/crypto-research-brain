"""Per-trade export (RULES.md per-trade-output rule). dump(path, out) pops '_trades' from each out[variant][window] result and writes one CSV."""
import csv, json, sys
def install(E):
    """Read-only capture of open-position details at the end of a locked round-2 style book (the locked engine only keeps coin/fill_t/entry).
    Replaces E.Result in THIS process with a subclass whose open_at_end.append also records notional, qty, side, entry cost and last mark from the engine's local `opens`."""
    class OpenList(list):
        def append(self, d):
            p = sys._getframe(1).f_locals["opens"][d["coin"]]
            super().append(dict(d, notional=p["notional"], qty=p["qty"], side=p["side"], cost_entry=p["cost_entry"], last=p.get("last", p["entry"]), tag=p["tag"]))
    class Res(E.Result):
        def __init__(s): super().__init__(); s.open_at_end = OpenList()
    E.Result = Res
def rows(tr, R):
    return tr.to_dict("records") + [dict(o, still_open_at_end=True) for o in R.open_at_end]
def dump(path, out):
    rows = []; cols = ["variant", "window"]
    for v, ws in out.items():
        for w, o in ws.items():
            for t in (o.pop("_trades", None) or []):
                t = {k: (json.dumps(x) if isinstance(x, (list, dict, tuple)) else x) for k, x in dict(t).items()}
                rows.append(dict(variant=v, window=w, **t)); [cols.append(k) for k in t if k not in cols]
    with open(path, "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); wr.writeheader(); wr.writerows(rows)
    print("wrote", path, len(rows), "trade rows")
