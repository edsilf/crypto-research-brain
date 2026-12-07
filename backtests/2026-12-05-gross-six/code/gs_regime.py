"""GROSS-SIX market-conditions split (PREREG section 8; the Owner’s standing rule 2026-12-05 12:54 MST; findings/market-regimes/REGIME-RULE.md sha eb9264e7...).
DESCRIPTIVE ONLY: no gate, no p-value, never changes anything. The labelling mirrors the team implementation findings/market-regimes/code/build_trades.py:
daily closes with placeholder bars dropped, calendar-day forward fill, R = close(D-1) / close(D-91) - 1; Rising R > +15%, Falling R < -15%, else Sideways;
R missing -> Unlabeled. Each trade takes its own coin's label on its entry day (UTC). View 2 = calendar eras by entry date (UTC).
Price source: the round-2 snapshot 1d files (the hashed, truncated copy of raw/history10y named in the rule file)."""
import numpy as np, pandas as pd
import gs_common as GC
UP, DN = 0.15, -0.15; BUS_LIKE_RT = 0.001; MIN_N = 30
REGIMES = ("Rising", "Sideways", "Falling", "Unlabeled")
ERAS = [("2017 bull", "2017-01-01"), ("2018 bear", "2017-12-18"), ("2019-20 chop", "2018-12-16"), ("2020-21 bull", "2020-10-01"),
        ("2022 bear", "2021-11-11"), ("2023-24 recovery", "2022-11-22"), ("2025-26", "2025-01-01")]
_LAB = {}
SNAP = None     # self-test only: a synthetic 1d folder; None -> the round-2 snapshot

def labels_for(coin, snap=None):
    k = (coin, str(snap or SNAP))
    if k not in _LAB:
        p = (snap or SNAP or GC.SNAP) / "1d" / f"{coin}.parquet"
        if not p.exists(): _LAB[k] = None; return None
        d = pd.read_parquet(p); d = d[~d.placeholder.astype(bool)] if "placeholder" in d else d
        s = pd.Series(d.c.values, index=pd.to_datetime(d.ts, unit="s")).sort_index(); s = s[~s.index.duplicated()].asfreq("D").ffill()
        R = s.shift(1) / s.shift(91) - 1
        lab = pd.Series(np.where(R > UP, "Rising", np.where(R < DN, "Falling", "Sideways")), index=s.index); lab[R.isna()] = "Unlabeled"
        _LAB[k] = lab
    return _LAB[k]

def label(coin, t, snap=None):
    if t is None or t != t: return "Unlabeled"
    lab = labels_for(coin, snap)
    if lab is None: return "Unlabeled"
    day = pd.Timestamp(int(t), unit="s").normalize()
    return str(lab.get(day, "Unlabeled"))

def era(t):
    if t is None or t != t: return "unknown"
    day = pd.Timestamp(int(t), unit="s").normalize(); cuts = pd.to_datetime([e[1] for e in ERAS])
    i = int(np.searchsorted(cuts, day, side="right")) - 1
    return ERAS[i][0] if i >= 0 else "pre-2017"

def annotate(d, taker, meas, snap=None):
    """adds regime, era and the cost views (on the trade's own size): bus_ret = gross - BUS_TT RT, maker_ret = gross - KRK_MAKER RT, bus_like = gross - 0.10%."""
    if not len(d): return d.assign(regime=[], era=[], bus_ret=[], maker_ret=[], bus_like_ret=[])
    d = d.copy()
    d["regime"] = [label(c, t, snap) for c, t in zip(d.coin, d.entry_t)]; d["era"] = [era(t) for t in d.entry_t]
    d["bus_ret"] = [g - GC.bus_rt(c, taker, meas) if taker is not None else np.nan for g, c in zip(d.gross_ret, d.coin)]
    d["maker_ret"] = [g - (0.008 + meas.get(c, 0.0)) for g, c in zip(d.gross_ret, d.coin)]
    d["bus_like_ret"] = d.gross_ret - BUS_LIKE_RT
    return d

def split(d, key="regime", buckets=REGIMES, compound=True):
    x0 = d[d.scored.astype(bool)] if len(d) else d; out = dict(total_n=int(len(x0)), cells={})
    for r in buckets:
        x = x0[x0[key] == r] if len(x0) else x0; n = int(len(x)); cell = dict(n=n, judge=("too few to judge" if n < MIN_N else "ok"))
        if n:
            cell.update(mean_gross=float(x.gross_ret.mean()), mean_net_krk=float(x.net_ret.mean()), mean_bus_tt=float(x.bus_ret.mean()),
                        mean_maker=float(x.maker_ret.mean()), mean_bus_like=float(x.bus_like_ret.mean()), win_rate_net=float((x.net_usd > 0).mean()))
            if compound and x.eq_entry.notna().all():
                cell.update(total_net_compounded=float(np.prod(1 + x.net_ret_on_eq.values) - 1), total_gross_compounded=float(np.prod(1 + x.gross_ret_on_eq.values) - 1))
        out["cells"][r] = cell
    out["buckets_sum_to_total"] = sum(c["n"] for c in out["cells"].values()) == out["total_n"]
    return out

def chart(tables, path, title):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from pathlib import Path
    names = list(tables); regs = REGIMES[:3]
    fig, axes = plt.subplots(1, 3, figsize=(17, 0.42 * len(names) + 2.2), squeeze=False)
    for ax, r in zip(axes[0], regs):
        y = np.arange(len(names))
        g = [tables[n]["cells"][r].get("mean_gross", np.nan) * 100 for n in names]; ne = [tables[n]["cells"][r].get("mean_net_krk", np.nan) * 100 for n in names]
        bu = [tables[n]["cells"][r].get("mean_bus_tt", np.nan) * 100 for n in names]
        ax.barh(y - 0.27, g, 0.27, label="before fees (gross)", color="#7fa7d9"); ax.barh(y, bu, 0.27, label="after Binance.US taker (BUS_TT)", color="#9fd99f")
        ax.barh(y + 0.27, ne, 0.27, label="after Kraken taker", color="#d97f7f")
        for i, n in enumerate(names):
            k = tables[n]["cells"][r]["n"]; ax.text(0, i, f" n={k}" + (" (too few)" if k < MIN_N else ""), va="center", fontsize=7)
        ax.axvline(0, color="k", lw=0.6); ax.set_yticks(y); ax.set_yticklabels(names if r == "Rising" else [""] * len(names), fontsize=8)
        ax.set_title(r, fontsize=10); ax.set_xlabel("mean return per trade / buy (% of its own size)", fontsize=8); ax.invert_yaxis()
    axes[0][0].legend(fontsize=7, loc="lower left"); fig.suptitle(title, fontsize=10); fig.tight_layout()
    Path(path).parent.mkdir(parents=True, exist_ok=True); fig.savefig(path, dpi=110); plt.close(fig); return str(path)

def era_chart(tables, path, title):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    from pathlib import Path
    names = list(tables); eras = [e[0] for e in ERAS]
    fig, axes = plt.subplots(1, 2, figsize=(18, 0.42 * len(names) + 2.4))
    for ax, key, ttl in ((axes[0], "mean_gross", "before fees"), (axes[1], "mean_net_krk", "after Kraken taker")):
        M = np.array([[tables[n]["cells"][e].get(key, np.nan) * 100 if tables[n]["cells"][e]["n"] >= MIN_N else np.nan for e in eras] for n in names])
        im = ax.imshow(M, cmap="RdYlGn", vmin=-3, vmax=3, aspect="auto")
        for i in range(len(names)):
            for j in range(len(eras)):
                k = tables[names[i]]["cells"][eras[j]]["n"]; v = M[i, j]
                ax.text(j, i, (f"{v:+.2f}\nn={k}" if v == v else (f"n={k}" if k else "")), ha="center", va="center", fontsize=6)
        ax.set_xticks(range(len(eras))); ax.set_xticklabels(eras, fontsize=7, rotation=20); ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontsize=7)
        ax.set_title(f"{ttl}: mean % per trade (cells with n < {MIN_N} blank)", fontsize=9)
    fig.colorbar(im, ax=axes, shrink=0.6); fig.suptitle(title, fontsize=10)
    Path(path).parent.mkdir(parents=True, exist_ok=True); fig.savefig(path, dpi=110); plt.close(fig); return str(path)
