"""Redraw overlay (and lookback equity) charts with B&H daily lines from saved CSVs."""
from __future__ import annotations
import sys
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import pandas as pd
import matplotlib.pyplot as plt
DEN = ZoneInfo("America/Denver")
ROOT = Path(__file__).resolve().parents[1]
BH_OUT = ROOT / "benchmarks" / "outputs"

def parse_ts(s):
    s = str(s).replace(" MST", "").replace(" MDT", "")
    return datetime.strptime(s, "%Y-%m-%d %H:%M").replace(tzinfo=DEN)

def load_csv(path):
    d = pd.read_csv(path)
    x = [parse_ts(s) for s in d["day_end_mst"]]
    y = d["equity_usd"].astype(float).tolist()
    return x, y

def deco_split(ax, split="2025-06-12 15:00", end=None, shade_from=None, label_split="70/30 split"):
    sp = parse_ts(split)
    ax.axvline(sp, color="k", ls=":", label=label_split)
    ax.axhline(1000, color="grey", lw=0.5)
    ax.set_ylabel("USD")
    if shade_from:
        ax.axvspan(parse_ts(shade_from), sp if False else (parse_ts(end) if end else sp), color="grey", alpha=0.15)

def add_bh(ax, window, lw=1.4):
    colors = {"BTC": "#c47b00", "ETH": "#4a6fa5", "SOL": "#7a4ea3", "basket": "#222222"}
    for a in ("BTC", "ETH", "SOL", "basket"):
        p = BH_OUT / f"{window}_{a}_pf_daily.csv"
        if not p.exists():
            continue
        ax.plot(*load_csv(p), color=colors[a], lw=lw, ls="--", label=f"B&H {a}")

# ---- five-year overlay (continuous + B&H; 2026 B&H on right) ----
FY = ROOT / "five-year"
CH = FY / "charts"; CH.mkdir(exist_ok=True)
fig, axs = plt.subplots(1, 2, figsize=(17, 6))
for name in ("S1_combined", "S2_J1K1_stop2ATR", "V1_S1_short_only", "V2_S1_min_move_3x",
             "V3_S1_wide_slow", "V4_S1_fee_cap_0.1pct", "V5_S2_biweekly", "V6_S1_short_only_min_move_3x"):
    p = FY / "outputs" / f"{name}_pf_daily.csv"
    if p.exists():
        axs[0].plot(*load_csv(p), lw=1.0, label=name)
add_bh(axs[0], "five_year")
axs[0].set_title("pf taker, continuous from $1,000 on 2022-01-01 (B&H dashed)")
split = "2025-06-12 15:00"
axs[0].axvline(parse_ts(split), color="k", ls=":", label="70/30 split 2025-06-12 15:00 MDT")
axs[0].axvspan(parse_ts(split), parse_ts("2026-12-04 00:00"), color="orange", alpha=0.08, label="block B (contaminated holdout)")
axs[0].axhline(1000, color="grey", lw=0.5); axs[0].set_ylabel("USD")
axs[0].legend(fontsize=6)
# right: 2026 lump-sum B&H (strategy 2026-fresh daily series were not persisted)
add_bh(axs[1], "y2026")
axs[1].set_title("B&H pf taker, 2026-only fresh $1,000 (strategy 2026-fresh curves not in CSVs)")
axs[1].axhline(1000, color="grey", lw=0.5); axs[1].set_ylabel("USD")
axs[1].legend(fontsize=7)
fig.suptitle("Five-year overlay with lump-sum B&H — INTERIM through 2026-12-04 00:00 MST — NOT a gate pass")
fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / "overlay.png", dpi=110); plt.close(fig)
print("wrote", CH / "overlay.png")

# ---- fee-aware overlay ----
FA = ROOT / "fee-aware"
CH = FA / "charts"
fig, axs = plt.subplots(1, 2, figsize=(16, 6))
for name in ("V1_S1_short_only", "V2_S1_min_move_3x", "V3_S1_wide_slow", "V4_S1_fee_cap_0.1pct",
             "V5_S2_biweekly", "V6_S1_short_only_min_move_3x"):
    p = FA / "outputs" / f"{name}_pf_daily.csv"
    if p.exists():
        axs[0].plot(*load_csv(p), lw=1.0, label=name)
add_bh(axs[0], "dec2025_onward")
axs[0].set_title("pf taker, continuous from $1,000 on 2025-12-01 (B&H dashed)")
axs[0].axvspan(parse_ts("2025-12-01 00:00"), parse_ts("2026-01-01 00:00"), color="grey", alpha=0.2, label="Dec 2025")
axs[0].axvline(parse_ts(split), color="k", ls=":", label="70/30 split")
axs[0].axhline(1000, color="grey", lw=0.5); axs[0].set_ylabel("USD")
axs[0].legend(fontsize=6)
add_bh(axs[1], "y2026")
axs[1].set_title("B&H pf taker, 2026-only fresh $1,000")
axs[1].axhline(1000, color="grey", lw=0.5); axs[1].legend(fontsize=7)
fig.suptitle("Fee-aware overlay with lump-sum B&H — INTERIM through 2026-12-04 00:00 MST — NOT a gate pass")
fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / "overlay.png", dpi=110); plt.close(fig)
print("wrote", CH / "overlay.png")

# ---- lookback overlay + add B&H to s1/s2 equity ----
CH = ROOT / "charts"; CH.mkdir(exist_ok=True)
fig, ax = plt.subplots(figsize=(12, 6))
pairs = [
    (ROOT / "outputs" / "s1_combined_pf_daily.csv", "S1 combined, continuous from 2025-12-01"),
    (ROOT / "outputs" / "s1_combined_pf_rebased2026_daily.csv", "S1 combined, 2026 rebased $1,000"),
    (ROOT / "outputs" / "s2_long_stop2atr_pf_daily.csv", "S2 + stop, continuous from 2025-12-01"),
    (ROOT / "outputs" / "s2_long_stop2atr_pf_rebased2026_daily.csv", "S2 + stop, 2026 rebased $1,000"),
    (FA / "outputs" / "V5_S2_biweekly_pf_daily.csv", "V5, continuous from 2025-12-01"),
]
for p, lab in pairs:
    if p.exists():
        style = "--" if "rebased" in lab else "-"
        ax.plot(*load_csv(p), style, lw=1.1, label=lab)
add_bh(ax, "dec2025_onward")
ax.axvspan(parse_ts("2025-12-01 00:00"), parse_ts("2026-01-01 00:00"), color="grey", alpha=0.2, label="Dec 2025")
ax.axvline(parse_ts(split), color="k", ls=":", label="70/30 split")
ax.axhline(1000, color="grey", lw=0.5)
ax.set_title("Lookback overlay with lump-sum B&H (Dec 2025 onward) — INTERIM — NOT a gate pass")
ax.set_ylabel("USD"); ax.legend(fontsize=7)
fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / "overlay.png", dpi=110); plt.close(fig)
print("wrote", CH / "overlay.png")

# add B&H dashed lines onto existing s1/s2 style charts
for key, title, files in (
    ("s1", "S1 trend_momentum v1", [
        (ROOT / "outputs" / "s1_combined_pf_daily.csv", "combined — continuous"),
        (ROOT / "outputs" / "s1_long_only_pf_daily.csv", "long_only — continuous"),
        (ROOT / "outputs" / "s1_short_only_pf_daily.csv", "short_only — continuous"),
        (ROOT / "outputs" / "s1_combined_pf_rebased2026_daily.csv", "combined — 2026 rebased"),
    ]),
    ("s2", "S2 xs-momentum J1K1 (long)", [
        (ROOT / "outputs" / "s2_long_stop2atr_pf_daily.csv", "long_stop2atr — continuous"),
        (ROOT / "outputs" / "s2_long_nostop_equalweight_SENSITIVITY_pf_daily.csv", "nostop equal-weight SENSITIVITY — continuous"),
        (ROOT / "outputs" / "s2_long_stop2atr_pf_rebased2026_daily.csv", "long_stop2atr — 2026 rebased"),
    ]),
):
    fig, ax = plt.subplots(figsize=(12, 6))
    for p, lab in files:
        if p.exists():
            style = "--" if "rebased" in lab else "-"
            ax.plot(*load_csv(p), style, label=lab)
    add_bh(ax, "dec2025_onward")
    ax.axvspan(parse_ts("2025-12-01 00:00"), parse_ts("2026-01-01 00:00"), color="grey", alpha=0.2, label="Dec 2025 (pre-headline)")
    ax.axvline(parse_ts(split), color="k", ls=":", label="70/30 split")
    ax.axhline(1000, color="grey", lw=0.5)
    ax.set_title(f"{title}: account $ with lump-sum B&H (dashed colour)\nINTERIM through 2026-12-04 00:00 MST — NOT a gate pass")
    ax.set_ylabel("USD"); ax.legend(fontsize=7)
    fig.autofmt_xdate(); fig.tight_layout(); fig.savefig(CH / f"{key}_equity.png", dpi=110); plt.close(fig)
    print("wrote", CH / f"{key}_equity.png")
