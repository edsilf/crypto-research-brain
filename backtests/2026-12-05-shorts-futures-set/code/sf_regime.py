"""Market-conditions split for the shorts-futures set (AMENDMENT FC-3; the Owner’s standing rule 2026-12-05 12:54 MST, rule file
findings/market-regimes/REGIME-RULE.md, View 1 and its cost views). DESCRIPTIVE ONLY: it runs AFTER the results json is written, reads the
per-trade records, never changes a verdict, gate, label or power flag, and is not a p-value.
Label for coin C on UTC day D: R = close(D-1) / close(D-91) - 1. Rising R > +15%; Sideways -15% <= R <= +15%; Falling R < -15%; else Unlabeled
(first 91 days of a coin's history, missing or placeholder (volume 0) bars). A trade takes its own coin's label on its entry day.
Price source: Coinbase daily closes of the locked round-2 snapshot (the REGIME-RULE source) when the coin is in it; otherwise (most TOP25-BN
coins) the daily close of the coin's own Binance spot leg (last 1h bar of the UTC day, data-binance/spot-1h), stated in the output.
Cost views per trade: gross (no costs); net (the locked Kraken PF row, as charged); Binance.US-like = gross - 0.10% round trip (REGIME-RULE)."""
import json, traceback
from pathlib import Path
import numpy as np, pandas as pd
DAY = 86400; UP, DN = 0.15, -0.15; BUS_LIKE_RT = 0.001; MIN_N = 30
REGIMES = ("Rising", "Sideways", "Falling", "Unlabeled")
COLS = ["variant", "block", "coin", "side", "entry_t", "exit_t", "entry_utc", "exit_utc", "gross_ret", "net_ret", "bus_like_ret", "net_bus_row", "scored", "regime", "label_source"]

class Labeler:
    """series: optional {coin: pd.Series(day ts -> close)} (self-test); cb_dir: round-2 snapshot root (1d/<COIN>.parquet); bn_root: data-binance/."""
    def __init__(self, cb_dir=None, bn_root=None, spot_of=None, series=None):
        self.cb = Path(cb_dir) if cb_dir else None; self.bn = Path(bn_root) if bn_root else None; self.series = series or {}; self.spot_of = spot_of; self._c = {}
    def _spot_map(self):
        if self.spot_of is None:
            self.spot_of = {}
            f = self.bn / "universe" / "MEMBERS.txt" if self.bn else None
            if f is not None and f.exists():
                for l in f.read_text().splitlines():
                    if l.strip() and not l.startswith("#"): a, b = l.split("\t"); self.spot_of[a] = b
        return self.spot_of
    def closes(self, coin):
        if coin in self._c: return self._c[coin]
        out = (pd.Series(dtype=float), "none")
        if coin in self.series: out = (self.series[coin], "injected")
        else:
            base = coin
            if coin.endswith("USDT"):
                sp = self._spot_map().get(coin); base = (sp or coin)[:-4]
            f = (self.cb / "1d" / f"{base}.parquet") if self.cb else None
            if f is not None and f.exists():
                d = pd.read_parquet(f); d = d.set_index("ts"); out = (d["c"].where(d["v"] > 0), "coinbase-snapshot")
            elif coin.endswith("USDT") and self.bn is not None:
                sp = self._spot_map().get(coin)
                if sp:
                    import fc_wide as W
                    k = W.load_klines(self.bn / "spot-1h" / sp)
                    if len(k):
                        last = k[k.ts % DAY == 23 * 3600]; out = (pd.Series(last.c.values, index=(last.ts.values // DAY) * DAY), "binance-spot-1h")
        self._c[coin] = out; return out
    def label(self, coin, t_entry):
        c, src = self.closes(coin); D = (int(t_entry) // DAY) * DAY; a, b = D - DAY, D - 91 * DAY
        if a not in c.index or b not in c.index: return "Unlabeled", src
        ca, cb = c[a], c[b]
        if not (np.isfinite(ca) and np.isfinite(cb)) or cb <= 0: return "Unlabeled", src
        R = ca / cb - 1
        return ("Rising" if R > UP else ("Falling" if R < DN else "Sideways")), src

def per_trade(study, variant, block, trades):
    """engine trade records -> per-trade frame (no label yet). FC: gross = t['gross'] / 2 (return on the two legs' capital, as net_PF);
    SA: ret = net on equity at entry (PRIMARY run), ret_gross from the GROSS run when the same entry exists; HG: gross = (net + cost) / notional."""
    rows = []
    for t in trades:
        if study == "FC":
            g = t["gross"] / 2.0; n = t.get("net_PF"); b = t.get("net_BUS")
            rows.append(dict(coin=t["coin"], side=-1, entry_t=int(t["entry_ts"]), exit_t=int(t["exit_ts"]), gross_ret=g, net_ret=n, net_bus_row=b, scored=True))
        elif study == "SA":
            rows.append(dict(coin=t["coin"], side=int(t["side"]), entry_t=int(t["entry_ts"]), exit_t=int(t["exit_ts"]), gross_ret=t.get("ret_gross"), net_ret=t["ret"], net_bus_row=t.get("ret_bus_tt"), scored=bool(t.get("scored", True))))
        else:
            rows.append(dict(coin=t["coin"], side=-1, entry_t=int(t["entry_ts"]), exit_t=int(t["exit_ts"]), gross_ret=(t["net"] + t["cost"]) / t["notional"], net_ret=t["ret"], net_bus_row=None, scored=True))
    d = pd.DataFrame(rows, columns=["coin", "side", "entry_t", "exit_t", "gross_ret", "net_ret", "net_bus_row", "scored"])
    d.insert(0, "block", block); d.insert(0, "variant", variant)
    for c in ("gross_ret", "net_ret", "net_bus_row"): d[c] = pd.to_numeric(d[c], errors="coerce")
    d["bus_like_ret"] = d.gross_ret - BUS_LIKE_RT
    d["entry_utc"] = pd.to_datetime(d.entry_t, unit="s", utc=True).astype(str); d["exit_utc"] = pd.to_datetime(d.exit_t, unit="s", utc=True).astype(str)
    return d

def add_labels(d, lab):
    r = [lab.label(c, t) for c, t in zip(d.coin, d.entry_t)]
    d = d.copy(); d["regime"] = [x[0] for x in r]; d["label_source"] = [x[1] for x in r]; return d[COLS]

def split(pt):
    """regime table of one variant. Buckets always sum to the total (checked). Regime total = that regime's net (gross) returns compounded as if
    only those trades happened; overlaps and multi-coin books are ignored, so it is a rough guide (per-trade means are the cleaner comparison)."""
    d = pt[pt.scored.astype(bool)] if len(pt) else pt; out = dict(total_n=int(len(d)), cells={})
    for r in REGIMES:
        x = d[d.regime == r] if len(d) else d; n = int(len(x)); cell = dict(n=n, judge=("too few to judge" if n < MIN_N else "ok"))
        xn = x.dropna(subset=["net_ret"]) if n else x
        if len(xn):
            cell.update(n_costed=int(len(xn)), mean_net=float(xn.net_ret.mean()), win_rate_net=float((xn.net_ret > 0).mean()), total_net_compounded=float(np.prod(1 + xn.net_ret.values) - 1))
        xg = x.dropna(subset=["gross_ret"]) if n else x
        if len(xg): cell.update(n_gross=int(len(xg)), mean_gross=float(xg.gross_ret.mean()), mean_bus_like=float(xg.bus_like_ret.mean()), total_gross_compounded=float(np.prod(1 + xg.gross_ret.values) - 1))
        out["cells"][r] = cell
    out["buckets_sum_to_total"] = sum(c["n"] for c in out["cells"].values()) == out["total_n"]
    return out

def chart(tables, path, title):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    names = list(tables); regs = REGIMES[:3]
    fig, axes = plt.subplots(1, 3, figsize=(16, 0.38 * len(names) + 2.2), squeeze=False)
    y = np.arange(len(names))
    for ax, r in zip(axes[0], regs):
        g = [tables[n]["cells"][r].get("mean_gross", np.nan) * 100 for n in names]; ne = [tables[n]["cells"][r].get("mean_net", np.nan) * 100 for n in names]
        ax.barh(y - 0.2, g, 0.4, label="before fees (gross)", color="#7fa7d9"); ax.barh(y + 0.2, ne, 0.4, label="after Kraken fees (net)", color="#d97f7f")
        for i, n in enumerate(names):
            k = tables[n]["cells"][r]["n"]; ax.text(0, i, f" n={k}" + (" (too few)" if k < MIN_N else ""), va="center", fontsize=6)
        ax.axvline(0, color="k", lw=0.6); ax.set_yticks(y); ax.set_yticklabels(names if r == "Rising" else [""] * len(names), fontsize=7)
        ax.set_title(r, fontsize=9); ax.set_xlabel("mean return per trade (%)", fontsize=8)
    axes[0][0].legend(fontsize=7, loc="lower left"); fig.suptitle(title, fontsize=10); fig.tight_layout()
    Path(path).parent.mkdir(parents=True, exist_ok=True); fig.savefig(path, dpi=110); plt.close(fig); return str(path)

def md_block(study, stage, tables, sources):
    f = lambda v: "-" if v is None or v != v else f"{v * 100:.3f}%"
    L = [f"## Market conditions ({study}, {stage}; descriptive only, never a gate)", "",
         "Rule: findings/market-regimes/REGIME-RULE.md View 1 (trailing 90-day mood of the coin itself). Per-trade means; 'n < 30' cells are marked too few to judge. "
         f"Label price sources used: {', '.join(f'{k} {v} trades' for k, v in sorted(sources.items()))}.", "",
         "| variant | regime | n | mean gross | mean net (Kraken) | mean Binance.US-like | win rate net | judge |", "|---|---|---:|---:|---:|---:|---:|---|"]
    for v, t in tables.items():
        for r in REGIMES:
            c = t["cells"][r]; L.append(f"| {v} | {r} | {c['n']} | {f(c.get('mean_gross'))} | {f(c.get('mean_net'))} | {f(c.get('mean_bus_like'))} | {f(c.get('win_rate_net'))} | {c['judge']} |")
        L.append(f"| {v} | check | {t['total_n']} | buckets sum to total: {t['buckets_sum_to_total']} | | | | |")
    return "\n".join(L) + "\n"

def run_split(study, stage, out_dir, frames, lab, chart_path):
    """frames {variant: per_trade frame}. Writes per-trade CSVs (with labels), regime-split-<stage>.json / .md and one chart. Returns the tables.
    Any failure is written to regime-split-<stage>.ERROR.txt by the caller; this function never touches results."""
    out_dir = Path(out_dir); out_dir.mkdir(parents=True, exist_ok=True); tables = {}; src = {}
    for v, d in frames.items():
        d = add_labels(d, lab); d.to_csv(out_dir / f"per-trade-{stage}-{v.replace('|', '_')}.csv", index=False); tables[v] = split(d)
        for s, k in d.label_source.value_counts().items(): src[s] = src.get(s, 0) + int(k)
    assert all(t["buckets_sum_to_total"] for t in tables.values()), "regime buckets do not sum to the total"
    (out_dir / f"regime-split-{stage}.json").write_text(json.dumps(dict(study=study, stage=stage, label_sources=src, tables=tables), indent=1))
    (out_dir / f"regime-split-{stage}.md").write_text(md_block(study, stage, tables, src))
    chart(tables, chart_path, f"shorts-futures {study} {stage}: mean return per trade by market condition, before and after fees (descriptive)")
    return tables
