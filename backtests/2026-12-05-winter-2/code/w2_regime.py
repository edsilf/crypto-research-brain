"""WINTER-2 market-conditions split (AMENDMENT 1, the Owner’s standing rule 2026-12-05 12:54 MST; rule file findings/market-regimes/REGIME-RULE.md
sha eb9264e7...7d225, View 1 and its cost views). DESCRIPTIVE ONLY: hindsight-free labels but no gate, no p-value, never changes a verdict.
- Label for coin C on UTC day D: R = close(D-1) / close(D-91) - 1 from Coinbase daily closes (the locked round-2 snapshot, which is the hashed copy
  of raw/history10y), placeholder bars (volume 0) dropped. Rising R > +15%; Sideways -15% <= R <= +15%; Falling R < -15%; else Unlabeled.
- A trade (or DCA buy) gets its own coin's label on its entry day.
- Cost views per trade on its own size: gross; net (Kraken pass/fail row, as charged); "Binance.US-like" = gross - 0.10% round trip.
- Per regime: n, per-trade mean gross / net / BUS-like, win rate (net > 0), regime total (trades compounded on equity at entry, as if only those
  trades happened; overlaps ignored; trading variants only), cells with n < 30 marked "too few to judge"."""
import numpy as np, pandas as pd
DAY = 86400; UP, DN = 0.15, -0.15; BUS_LIKE_RT = 0.001; MIN_N = 30
REGIMES = ("Rising", "Sideways", "Falling", "Unlabeled")

def closes(mkt, coin):
    cc = mkt.__dict__.setdefault("_w2regime", {})
    if coin not in cc:
        d = mkt.native(coin, "1d"); c = d.c.where(d.v > 0); cc[coin] = c
    return cc[coin]

def label(mkt, coin, t_entry):
    c = closes(mkt, coin); D = (int(t_entry) // DAY) * DAY; a, b = D - DAY, D - 91 * DAY
    if a not in c.index or b not in c.index: return "Unlabeled"
    ca, cb = c[a], c[b]
    if not (np.isfinite(ca) and np.isfinite(cb)) or cb <= 0: return "Unlabeled"
    R = ca / cb - 1
    return "Rising" if R > UP else ("Falling" if R < DN else "Sideways")

def per_trade_trading(mkt, name, block, trades):
    """per-trade rows from the engine trades (pass/fail row): entry/exit time, coin, variant, gross and net return on own size, return on equity."""
    if not len(trades): return pd.DataFrame(columns=["variant", "block", "coin", "entry_utc", "exit_utc", "entry_t", "exit_t", "gross_ret", "net_ret", "bus_like_ret", "net_ret_on_eq", "gross_ret_on_eq", "scored", "regime"])
    d = trades.copy()
    out = pd.DataFrame(dict(variant=name, block=block, coin=d.coin.values, entry_t=d.fill_t.values.astype(np.int64), exit_t=d.exit_t.values.astype(np.int64),
                            gross_ret=(d.gross / d.notional).values, net_ret=(d.net / d.notional).values, net_ret_on_eq=d.ret_on_eq.values,
                            gross_ret_on_eq=(d.gross / d.eq_entry).values, scored=d.scored.values))
    out["bus_like_ret"] = out.gross_ret - BUS_LIKE_RT
    out["entry_utc"] = pd.to_datetime(out.entry_t, unit="s", utc=True).astype(str); out["exit_utc"] = pd.to_datetime(out.exit_t, unit="s", utc=True).astype(str)
    out["regime"] = [label(mkt, c, t) for c, t in zip(out.coin, out.entry_t)]
    return out

def per_trade_dca(mkt, name, block, pairs, cost, t_end):
    """per-buy rows of a DCA variant: entry = the X fill, exit = the block-end liquidation (close of the last 1h bar closing <= block end);
    gross = P_end / P_X - 1; net = gross after half the pass/fail RT on each side; paired g kept."""
    cols = ["variant", "block", "coin", "entry_utc", "exit_utc", "entry_t", "exit_t", "gross_ret", "net_ret", "bus_like_ret", "g_vs_M1", "scored", "regime"]
    if not len(pairs): return pd.DataFrame(columns=cols)
    rows = []
    for c, t, p, g in zip(pairs.coin, pairs.t_x, pairs.p_x, pairs.g):
        a = mkt.a[c]; i = int(np.searchsorted(a["ts"], t_end - 3600, side="right")) - 1; pe = float(a["c"][i]); te = int(a["ts"][i]) + 3600
        rt = cost.rt(c, "pf"); gr = pe / p - 1; nr = (1 - 0.5 * rt) ** 2 * pe / p - 1
        rows.append(dict(variant=name, block=block, coin=c, entry_t=int(t), exit_t=te, gross_ret=gr, net_ret=nr, bus_like_ret=gr - BUS_LIKE_RT, g_vs_M1=float(g), scored=True))
    out = pd.DataFrame(rows); out["entry_utc"] = pd.to_datetime(out.entry_t, unit="s", utc=True).astype(str); out["exit_utc"] = pd.to_datetime(out.exit_t, unit="s", utc=True).astype(str)
    out["regime"] = [label(mkt, c, t) for c, t in zip(out.coin, out.entry_t)]
    return out[cols]

def split(pt, compound=True):
    """regime table for one variant (rows of one or more blocks). Buckets always sum to the total (checked)."""
    d = pt[pt.scored.astype(bool)] if len(pt) else pt; out = dict(total_n=int(len(d)), cells={})
    for r in REGIMES:
        x = d[d.regime == r] if len(d) else d; n = int(len(x))
        cell = dict(n=n, judge=("too few to judge" if n < MIN_N else "ok"))
        if n:
            cell.update(mean_gross=float(x.gross_ret.mean()), mean_net=float(x.net_ret.mean()), mean_bus_like=float(x.bus_like_ret.mean()), win_rate_net=float((x.net_ret > 0).mean()))
            if compound and "net_ret_on_eq" in x:
                cell.update(total_net_compounded=float(np.prod(1 + x.net_ret_on_eq.values) - 1), total_gross_compounded=float(np.prod(1 + x.gross_ret_on_eq.values) - 1))
        out["cells"][r] = cell
    out["buckets_sum_to_total"] = sum(c["n"] for c in out["cells"].values()) == out["total_n"]
    return out

def chart(tables, path, title, groups=None):
    """one chart: rows = variant groups (DCA buys held to block end; trading), columns = Rising / Sideways / Falling; bars = mean per-trade return
    before fees (gross) and after Kraken fees (net); n beside each bar."""
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from pathlib import Path as _P
    groups = groups or {"all": list(tables)}; regs = REGIMES[:3]
    fig, axes = plt.subplots(len(groups), 3, figsize=(16, 3.2 * len(groups) + 1.2), squeeze=False)
    for gi, (gname, names) in enumerate(groups.items()):
        for ax, r in zip(axes[gi], regs):
            y = np.arange(len(names)); g = [tables[n]["cells"][r].get("mean_gross", np.nan) * 100 for n in names]; ne = [tables[n]["cells"][r].get("mean_net", np.nan) * 100 for n in names]
            ax.barh(y - 0.2, g, 0.4, label="before fees (gross)", color="#7fa7d9"); ax.barh(y + 0.2, ne, 0.4, label="after Kraken fees (net)", color="#d97f7f")
            for i, n in enumerate(names):
                k = tables[n]["cells"][r]["n"]; ax.text(0, i, f" n={k}" + (" (too few)" if k < MIN_N else ""), va="center", fontsize=7)
            ax.axvline(0, color="k", lw=0.6); ax.set_yticks(y); ax.set_yticklabels(names if r == "Rising" else [""] * len(names), fontsize=8)
            ax.set_title(f"{r} | {gname}", fontsize=9); ax.set_xlabel("mean return per trade / buy (%)", fontsize=8)
    axes[0][0].legend(fontsize=8, loc="lower left"); fig.suptitle(title, fontsize=10); fig.tight_layout()
    _P(path).parent.mkdir(parents=True, exist_ok=True); fig.savefig(path, dpi=110); plt.close(fig); return str(path)
