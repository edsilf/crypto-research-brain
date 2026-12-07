#!/usr/bin/env python3
"""Report-layer only. Read saved per-trade outputs from finished backtests
and split them by the View-1 market-conditions rule in
findings/market-regimes/REGIME-RULE.md.

Does not re-run any strategy or holdout. Does not write into locked code/
or change any verdict. Descriptive only, not gated.

Outputs (per set):
  backtests/<set>/report/trades-<set>.csv
  backtests/<set>/report/regime-stats-<set>.csv
  backtests/<set>/results-regimes.md
  findings/market-regimes/charts/<set>-regimes.png
"""
from __future__ import annotations

import csv
import glob
import hashlib
import json
import os
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BR = Path("<brain-root>")
BT = BR / "backtests"
FIND = BR / "findings" / "market-regimes"
DAILY = BR / "raw" / "history10y" / "1d"
CHARTS = FIND / "charts"
RULE = FIND / "REGIME-RULE.md"

REGIMES = ["Rising", "Sideways", "Falling"]
COL = {"Rising": "#2e8b57", "Sideways": "#c9a227", "Falling": "#c0392b"}

SETS = [
    "2026-12-04-four-mood",
    "2026-12-04-phi-designs",
    "2026-12-04-pulse-set",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_regimes() -> dict[str, pd.Series]:
    """View 1 exactly as REGIME-RULE.md / existing build_trades.py."""
    out: dict[str, pd.Series] = {}
    for fp in sorted(DAILY.glob("*.parquet")):
        p = pd.read_parquet(fp)
        p = p[~p.placeholder.astype(bool)]
        s = pd.Series(p.c.values, index=pd.to_datetime(p.ts, unit="s")).sort_index()
        s = s.asfreq("D").ffill()
        R = s.shift(1) / s.shift(91) - 1
        lab = pd.Series(
            np.where(R > 0.15, "Rising", np.where(R < -0.15, "Falling", "Sideways")),
            index=s.index,
        )
        lab[R.isna()] = "Unlabeled"
        out[fp.stem] = lab
    return out


def label_trades(df: pd.DataFrame, regimes: dict[str, pd.Series]) -> pd.DataFrame:
    df = df.copy()
    df["coin"] = df["coin"].astype(str).str.replace("-USD", "", regex=False).str.upper()
    df["entry_ts"] = pd.to_datetime(df["entry_ts"], utc=True)
    df["exit_ts"] = pd.to_datetime(df["exit_ts"], utc=True, errors="coerce")
    df["day"] = df["entry_ts"].dt.tz_convert("UTC").dt.normalize().dt.tz_localize(None)
    labels = []
    for coin, day in zip(df["coin"], df["day"]):
        lab = regimes.get(coin)
        if lab is None:
            labels.append("Unlabeled")
            continue
        val = lab.get(day, "Unlabeled")
        if pd.isna(val):
            val = "Unlabeled"
        labels.append(val)
    df["regime"] = labels
    return df


def collect_four_mood() -> tuple[pd.DataFrame, list[str]]:
    notes: list[str] = []
    rows = []
    missing_rf = []
    for blk in ("train", "holdout"):
        folder = BT / "2026-12-04-four-mood" / f"results-{blk}"
        for fp in sorted(folder.glob("*.json")):
            mem, univ = fp.stem.split("__")
            member = {"S1pRF": "S1+RF", "S2pRF": "S2+RF"}.get(mem, mem)
            variant = f"{member}|{univ}"
            payload = json.loads(fp.read_text())
            trades = payload.get("trades_KRK_PF") or []
            if not trades:
                notes.append(f"{variant} {blk}: no trades_KRK_PF list")
                continue
            t = pd.DataFrame(trades)
            usable = t[t["E"].notna() & t["coin"].notna() & t["X"].notna() & t["entry_ts"].notna() & t["exit_ts"].notna()]
            if mem.startswith("RF-HOLD") or member == "RF-HOLD":
                missing_rf.append(
                    f"{variant} {blk}: {len(t)} logged rows, {len(usable)} with coin, entry/exit time and prices"
                )
                continue
            if usable.empty:
                notes.append(f"{variant} {blk}: trades present but none with coin, entry/exit time and prices")
                continue
            side = np.where(usable["side"].astype(str).eq("short"), -1.0, 1.0)
            gross = side * (usable["X"].astype(float) / usable["E"].astype(float) - 1.0)
            net = usable["net"].astype(float) / usable["notional"].astype(float)
            eq = usable["equity_after"].astype(float) - usable["net"].astype(float)
            rows.append(
                pd.DataFrame(
                    {
                        "variant": variant,
                        "block": blk,
                        "coin": usable["coin"].values,
                        "entry_ts": pd.to_datetime(usable["entry_ts"], unit="s", utc=True),
                        "exit_ts": pd.to_datetime(usable["exit_ts"], unit="s", utc=True),
                        "gross_ret": gross.values,
                        "net_ret": net.values,
                        "notional": usable["notional"].astype(float).values,
                        "equity_at_entry": eq.values,
                        "side": usable["side"].astype(str).values,
                    }
                )
            )
    if missing_rf:
        notes.append(
            "RF-HOLD (all universes, train and holdout) is not measured: "
            "saved trades_KRK_PF rows have no coin, no entry/exit prices and no exit time, "
            "so a coin-level regime label and a gross return on position size cannot be formed. "
            + " | ".join(missing_rf)
        )
    notes.append(
        "Four-mood 'source as written, not team limits' is not measured: "
        "the JSON report.source_as_written object has summary rows only, not a per-trade list "
        "with entry/exit time, coin, and gross and net return."
    )
    df = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
    return df, notes


def collect_csv_set(paths, variant_block_fn, set_notes: list[str]) -> pd.DataFrame:
    rows = []
    for fp in sorted(paths):
        fp = Path(fp)
        if fp.stat().st_size < 20:
            continue
        t = pd.read_csv(fp)
        if t.empty:
            continue
        if "scored" in t.columns:
            t = t[t["scored"].astype(str).str.lower().eq("true")]
        if t.empty:
            continue
        variant, blk = variant_block_fn(fp)
        need = ["coin", "fill_t", "exit_t", "gross", "net", "notional", "eq_entry"]
        missing = [c for c in need if c not in t.columns]
        if missing:
            set_notes.append(f"{fp}: missing columns {missing}")
            continue
        t = t.dropna(subset=["coin", "fill_t", "exit_t", "gross", "net", "notional"])
        if t.empty:
            continue
        rows.append(
            pd.DataFrame(
                {
                    "variant": variant,
                    "block": blk,
                    "coin": t["coin"].values,
                    "entry_ts": pd.to_datetime(t["fill_t"], unit="s", utc=True),
                    "exit_ts": pd.to_datetime(t["exit_t"], unit="s", utc=True),
                    "gross_ret": (t["gross"].astype(float) / t["notional"].astype(float)).values,
                    "net_ret": (t["net"].astype(float) / t["notional"].astype(float)).values,
                    "notional": t["notional"].astype(float).values,
                    "equity_at_entry": t["eq_entry"].astype(float).values,
                    "side": t["side"].astype(str).values if "side" in t.columns else "",
                }
            )
        )
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()


def collect_phi() -> tuple[pd.DataFrame, list[str]]:
    notes: list[str] = []
    paths = glob.glob(str(BT / "2026-12-04-phi-designs" / "results" / "*" / "trades-*.csv"))

    def namefn(fp: Path):
        variant = fp.parent.name
        m = re.search(r"trades-(train|holdout)\.csv$", fp.name)
        if not m:
            raise ValueError(fp)
        return variant, m.group(1)

    df = collect_csv_set(paths, namefn, notes)
    return df, notes


def collect_pulse() -> tuple[pd.DataFrame, list[str]]:
    notes: list[str] = [
        "PULSE-TAKER (TK-4h, TK-1d) is not measured: no taker trade files were written in this run "
        "(no data/taker/MANIFEST.tsv; TK was already marked NOT MEASURED in results.md)."
    ]
    paths = glob.glob(str(BT / "2026-12-04-pulse-set" / "results" / "*-trades.csv"))

    def namefn(fp: Path):
        m = re.search(r"(train|holdout)-([A-Za-z0-9-]+)-trades\.csv$", fp.name)
        if not m:
            raise ValueError(fp)
        return m.group(2), m.group(1)

    df = collect_csv_set(paths, namefn, notes)
    return df, notes


def account_returns(df: pd.DataFrame, which: str) -> pd.Series:
    pos = df[f"{which}_ret"].astype(float)
    eq = df["equity_at_entry"].astype(float)
    notional = df["notional"].astype(float)
    f = notional / eq
    return pos * f


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    recs = []
    for (variant, block, regime), g in df.groupby(["variant", "block", "regime"], sort=False):
        n = int(len(g))
        gross = g["gross_ret"].astype(float)
        net = g["net_ret"].astype(float)
        wins_g = int((gross > 0).sum())
        wins_n = int((net > 0).sum())
        acct_g = account_returns(g, "gross")
        acct_n = account_returns(g, "net")
        ok_g = acct_g[np.isfinite(acct_g) & (g["equity_at_entry"].astype(float) > 0)]
        ok_n = acct_n[np.isfinite(acct_n) & (g["equity_at_entry"].astype(float) > 0)]
        total_g = float(np.prod(1.0 + ok_g) - 1.0) if len(ok_g) else float("nan")
        total_n = float(np.prod(1.0 + ok_n) - 1.0) if len(ok_n) else float("nan")
        recs.append(
            {
                "variant": variant,
                "block": block,
                "regime": regime,
                "n": n,
                "wins_gross": wins_g,
                "wins_net": wins_n,
                "win_rate_gross": wins_g / n if n else float("nan"),
                "win_rate_net": wins_n / n if n else float("nan"),
                "mean_gross": float(gross.mean()) if n else float("nan"),
                "mean_net": float(net.mean()) if n else float("nan"),
                "total_gross": total_g,
                "total_net": total_n,
                "n_compounded_gross": int(len(ok_g)),
                "n_compounded_net": int(len(ok_n)),
                "too_few": n < 30,
            }
        )
    out = pd.DataFrame.from_records(recs)
    # stable sort
    out["block"] = pd.Categorical(out["block"], ["train", "holdout"], ordered=True)
    out["regime"] = pd.Categorical(out["regime"], REGIMES + ["Unlabeled"], ordered=True)
    return out.sort_values(["variant", "block", "regime"]).reset_index(drop=True)


def fmt_px(x: float) -> str:
    """Percent with 4 decimal places; 'not measured' if missing. Not used for verdicts."""
    if x is None or not np.isfinite(x):
        return "not measured"
    return f"{100.0 * x:.4f}%"


def fmt_wr(wins: int, n: int, rate: float) -> str:
    if n == 0 or not np.isfinite(rate):
        return "not measured"
    return f"{wins}/{n} ({rate:.6f})"


def write_trades_csv(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    cols = [
        "variant",
        "block",
        "coin",
        "entry_time_utc",
        "exit_time_utc",
        "gross_ret",
        "net_ret",
        "regime",
        "notional",
        "equity_at_entry",
        "side",
    ]
    out = pd.DataFrame(
        {
            "variant": df["variant"],
            "block": df["block"],
            "coin": df["coin"],
            "entry_time_utc": df["entry_ts"].dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "exit_time_utc": df["exit_ts"].dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "gross_ret": df["gross_ret"],
            "net_ret": df["net_ret"],
            "regime": df["regime"],
            "notional": df["notional"],
            "equity_at_entry": df["equity_at_entry"],
            "side": df["side"],
        }
    )
    out.to_csv(path, index=False, float_format="%.17g")


def make_chart(stats: pd.DataFrame, title: str, path: Path, variants: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    blocks = [b for b in ("train", "holdout") if b in set(stats["block"].astype(str))]
    nvar = max(len(variants), 1)
    fig, axes = plt.subplots(len(blocks), 1, figsize=(14, 4.8 * len(blocks)), sharex=False)
    if len(blocks) == 1:
        axes = [axes]
    width = 0.11
    for ax, blk in zip(axes, blocks):
        sub = stats[(stats["block"] == blk) & (stats["regime"].isin(REGIMES))]
        x = np.arange(nvar)
        for i, rg in enumerate(REGIMES):
            means_g, means_n, ns = [], [], []
            for v in variants:
                r = sub[(sub["variant"] == v) & (sub["regime"] == rg)]
                if r.empty:
                    means_g.append(np.nan)
                    means_n.append(np.nan)
                    ns.append(0)
                else:
                    means_g.append(100.0 * float(r["mean_gross"].iloc[0]))
                    means_n.append(100.0 * float(r["mean_net"].iloc[0]))
                    ns.append(int(r["n"].iloc[0]))
            offset = (i - 1) * (2 * width + 0.02)
            bars_g = ax.bar(
                x + offset - width / 2,
                means_g,
                width,
                color=COL[rg],
                alpha=0.35,
                edgecolor=COL[rg],
                hatch="///",
                label=f"{rg} gross" if ax is axes[0] else None,
            )
            bars_n = ax.bar(
                x + offset + width / 2,
                means_n,
                width,
                color=COL[rg],
                alpha=0.9,
                edgecolor="black",
                linewidth=0.4,
                label=f"{rg} net (Kraken)" if ax is axes[0] else None,
            )
            for bar, n in zip(bars_n, ns):
                if n == 0:
                    continue
                mark = f"n={n}" + (" *" if n < 30 else "")
                y = bar.get_height()
                va = "bottom" if (np.isfinite(y) and y >= 0) else "top"
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    y,
                    mark,
                    ha="center",
                    va=va,
                    fontsize=6,
                    rotation=90,
                )
        ax.axhline(0, color="black", lw=0.6)
        ax.set_ylabel("mean return per trade, %")
        blk_name = "Train (Block A)" if blk == "train" else "Holdout (Block B)"
        ax.set_title(blk_name)
        ax.set_xticks(x)
        ax.set_xticklabels(variants, rotation=25, ha="right")
        ax.grid(axis="y", alpha=0.3)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=6, fontsize=8, frameon=False)
    fig.suptitle(
        title + "\nMarket conditions split, descriptive only, not gated; no verdict change\n"
        "Hatched = before fees (gross). Solid = after Kraken primary costs (net). * = fewer than 30 trades, too few to judge.",
        fontsize=11,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.84))
    fig.savefig(path, dpi=140)
    plt.close(fig)


def table_md(stats: pd.DataFrame, variants: list[str], block: str) -> str:
    sub = stats[(stats["block"] == block) & (stats["variant"].isin(variants)) & (stats["regime"].isin(REGIMES))]
    lines = [
        "| variant | regime | n | win rate gross | win rate net | mean gross | mean net | total gross | total net | note |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for v in variants:
        for rg in REGIMES:
            r = sub[(sub["variant"] == v) & (sub["regime"] == rg)]
            if r.empty:
                lines.append(f"| {v} | {rg} | 0 | not measured | not measured | not measured | not measured | not measured | not measured | no trades in this cell |")
                continue
            row = r.iloc[0]
            note = "too few to judge" if bool(row["too_few"]) else ""
            lines.append(
                "| {v} | {rg} | {n} | {wg} | {wn} | {mg} | {mn} | {tg} | {tn} | {note} |".format(
                    v=v,
                    rg=rg,
                    n=int(row["n"]),
                    wg=fmt_wr(int(row["wins_gross"]), int(row["n"]), float(row["win_rate_gross"])),
                    wn=fmt_wr(int(row["wins_net"]), int(row["n"]), float(row["win_rate_net"])),
                    mg=fmt_px(float(row["mean_gross"])),
                    mn=fmt_px(float(row["mean_net"])),
                    tg=fmt_px(float(row["total_gross"])),
                    tn=fmt_px(float(row["total_net"])),
                    note=note,
                )
            )
    return "\n".join(lines)


def unlabeled_md(stats: pd.DataFrame, variants: list[str] | None = None) -> str:
    sub = stats[stats["regime"] == "Unlabeled"]
    if variants is not None:
        sub = sub[sub["variant"].isin(variants)]
    if sub.empty:
        return "No unlabeled trades (every trade had a 90-day label on its coin and entry day)."
    lines = [
        "Unlabeled trades (first 91 days of a coin's history, or a coin/day with no daily close) are left out of the regime tables and counted here only.",
        "",
        "| variant | block | n | mean gross | mean net |",
        "|---|---|---:|---:|---:|",
    ]
    for _, row in sub.iterrows():
        lines.append(
            f"| {row['variant']} | {row['block']} | {int(row['n'])} | {fmt_px(float(row['mean_gross']))} | {fmt_px(float(row['mean_net']))} |"
        )
    return "\n".join(lines)


def write_results_md(
    path: Path,
    set_name: str,
    written_at: str,
    n_trades: int,
    notes: list[str],
    stats: pd.DataFrame,
    topline: list[str],
    other: list[str],
    chart_rel: str,
    trades_rel: str,
    stats_rel: str,
    rule_sha: str,
    extra: str,
) -> None:
    blocks_present = [b for b in ("train", "holdout") if b in set(stats["block"].astype(str))]
    parts = [
        f"# Market conditions split, descriptive only, not gated; no verdict change",
        "",
        f"Set: `{set_name}`. Written {written_at}. Report-layer only: this file reads saved per-trade outputs. "
        "No strategy was re-run and the holdout was not re-run. Verdicts in `results.md` are unchanged.",
        "",
        "Rule: `findings/market-regimes/REGIME-RULE.md` (View 1: trailing 90-day mood of the coin itself). "
        f"Rule file sha256 `{rule_sha}`.",
        "",
        "- Price source: `raw/history10y/1d/<COIN>.parquet` (Coinbase daily closes; placeholder bars dropped).",
        "- For coin C on UTC day D: R = close(D-1) / close(D-91) - 1 (closes up to the day before D).",
        "- Rising: R > +15%. Sideways: -15% <= R <= +15%. Falling: R < -15%.",
        "- A trade gets the label of its own coin on its entry day (UTC date of the entry timestamp).",
        "- Gross = return on the trade's own position size, before costs. Net = after the Kraken primary cost the backtest itself charged.",
        "- Per-trade mean = average of those position-size returns. Regime total = those trades compounded on account equity (trade P&L / equity at entry), as if only those trades happened. Overlaps are ignored, so totals are a rough guide; means are the cleaner comparison.",
        "- Win rate gross = share of trades with gross return > 0. Win rate net = share with net return > 0 (after Kraken costs).",
        "- Cells with fewer than 30 trades are marked \"too few to judge\". Numbers in those cells are still the measured values, not estimates.",
        "- Percentages in the tables are shown to 4 decimal places; full-precision values are in the stats CSV. Counts are exact integers.",
        "",
        f"Measured trades in the per-trade CSV: {n_trades}.",
        "",
    ]
    if notes:
        parts.append("## Not measured")
        parts.append("")
        for n in notes:
            parts.append(f"- {n}")
        parts.append("")
    parts.append("## Main table (top-line variants)")
    parts.append("")
    for blk in blocks_present:
        heading = "Train (Block A)" if blk == "train" else "Holdout (Block B, information-only)"
        parts.append(f"### {heading}")
        parts.append("")
        parts.append(table_md(stats, topline, blk))
        parts.append("")
    if other:
        parts.append("## Other variants in this set (same method, not top-line)")
        parts.append("")
        for blk in blocks_present:
            heading = "Train (Block A)" if blk == "train" else "Holdout (Block B, information-only)"
            parts.append(f"### {heading}")
            parts.append("")
            parts.append(table_md(stats, other, blk))
            parts.append("")
    parts.append("## Unlabeled trades")
    parts.append("")
    parts.append(unlabeled_md(stats))
    parts.append("")
    parts.append("## Chart")
    parts.append("")
    parts.append(f"`{chart_rel}`")
    parts.append("")
    parts.append("## Files")
    parts.append("")
    parts.append(f"- Per-trade CSV: `{trades_rel}`")
    parts.append(f"- Full-precision stats: `{stats_rel}`")
    parts.append("- Script: `findings/market-regimes/code/report_set_regimes.py` (report layer, outside the code locks; reads saved outputs only)")
    if extra:
        parts.append("")
        parts.append(extra)
    parts.append("")
    path.write_text("\n".join(parts))


def main() -> None:
    written_at = os.environ.get("WRITTEN_AT") or pd.Timestamp.now(tz="America/Denver").strftime(
        "%Y-%m-%d %-I:%M %p %Z"
    )
    rule_sha = sha256_file(RULE)
    regimes = load_regimes()
    collectors = {
        "2026-12-04-four-mood": collect_four_mood,
        "2026-12-04-phi-designs": collect_phi,
        "2026-12-04-pulse-set": collect_pulse,
    }
    four_mood_topline = [
        "FM-FULL|BASKET",
        "FM-CALM|BASKET",
        "FM-RANGE|BASKET",
        "FM-NERV|BASKET",
        "S1+RF|BASKET",
        "S2+RF|U27",
    ]
    summaries = []
    for set_name in SETS:
        trades, notes = collectors[set_name]()
        if trades is None or trades.empty:
            summaries.append((set_name, 0, notes, None, None, None, None))
            continue
        trades = label_trades(trades, regimes)
        set_dir = BT / set_name
        trades_path = set_dir / "report" / f"trades-{set_name}.csv"
        stats_path = set_dir / "report" / f"regime-stats-{set_name}.csv"
        md_path = set_dir / "results-regimes.md"
        chart_path = CHARTS / f"{set_name}-regimes.png"
        write_trades_csv(trades, trades_path)
        stats = summarize(trades)
        stats.to_csv(stats_path, index=False, float_format="%.17g")
        variants_all = list(dict.fromkeys(trades["variant"].tolist()))
        if set_name == "2026-12-04-four-mood":
            topline = [v for v in four_mood_topline if v in variants_all]
            other = [v for v in variants_all if v not in topline]
        else:
            # published order where known
            if set_name == "2026-12-04-phi-designs":
                prefer = [
                    "PHI-TIME-4h",
                    "PHI-TIME-1d",
                    "PHI-SWING-4h-ST",
                    "PHI-SWING-4h-S",
                    "PHI-SWING-4h-T",
                    "PHI-CONF-4h",
                    "PHI-NEST-4h",
                ]
            elif set_name == "2026-12-04-pulse-set":
                prefer = ["VS-4h", "VS-1d", "QL-4h", "QL-1d", "DV-4h", "DV-1d"]
            else:
                prefer = []
            topline = [v for v in prefer if v in variants_all] + [v for v in variants_all if v not in prefer]
            other = []
        title = {
            "2026-12-04-four-mood": "Four-mood (2026-12-04) — top-line books",
            "2026-12-04-phi-designs": "Phi-designs (2026-12-04)",
            "2026-12-04-pulse-set": "Pulse set (2026-12-04) — measured variants",
        }[set_name]
        make_chart(stats, title, chart_path, topline)
        write_results_md(
            md_path,
            set_name,
            written_at,
            int(len(trades)),
            notes,
            stats,
            topline,
            other,
            f"findings/market-regimes/charts/{chart_path.name}",
            f"backtests/{set_name}/report/{trades_path.name}",
            f"backtests/{set_name}/report/{stats_path.name}",
            rule_sha,
            extra="",
        )
        summaries.append(
            (set_name, int(len(trades)), notes, trades_path, stats_path, md_path, chart_path)
        )
        print(f"DONE {set_name}: trades={len(trades)} unlabeled={(trades.regime=='Unlabeled').sum()} variants={variants_all}")
        print("  notes:")
        for n in notes:
            print("   -", n)
    manifest = FIND / "tables" / "set-regimes-manifest.txt"
    lines = [f"written_at={written_at}", f"rule_sha={rule_sha}"]
    for item in summaries:
        set_name, n, notes, trades_path, stats_path, md_path, chart_path = item
        lines.append(f"set={set_name} n={n}")
        for p in (trades_path, stats_path, md_path, chart_path):
            if p is not None and p.exists():
                lines.append(f"  {p} sha256={sha256_file(p)}")
        for nte in notes:
            lines.append(f"  note: {nte}")
    manifest.write_text("\n".join(lines) + "\n")
    print("manifest", manifest)


if __name__ == "__main__":
    main()
