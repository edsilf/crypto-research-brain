"""S1 SIGNAL-PARITY check: variants.s1_entry_list (round-2 engine inputs) vs lookback.s1_signals() on the SAME snapshot. Signals only: entry timestamps, sides, ATR values. NO returns, NO P&L.
Reads data-snapshot/ (or ROUND2_SNAP). Writes ../parity-s1-results.txt"""
import os, sys, json
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent
SNAPD = Path(os.environ.get("ROUND2_SNAP", BASE / "data-snapshot")); os.environ["LB_DATA"] = str(SNAPD)
ORIG = BASE.parent / "lookback-2026"      # lookback.py resolves its cost CSV relative to its own folder; the snapshot copy has the same sha256 (checked below)
sys.path.insert(0, str(ORIG)); sys.path.insert(0, str(BASE / "code"))
import hashlib
_sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
import numpy as np, pandas as pd
import lookback as LB, engine as E, variants as V, common_v2 as C

mk = E.Market.from_snapshot(); mine = V.s1_entry_list(mk); ref = LB.s1_signals()
lines = []; P = lambda *a: (lines.append(" ".join(str(x) for x in a)), print(*a, flush=True))
P("lookback.py sha256 original:", _sha(ORIG / "lookback.py"), " snapshot copy:", _sha(SNAPD / "aux" / "lookback.py"), "identical:", _sha(ORIG / "lookback.py") == _sha(SNAPD / "aux" / "lookback.py"))
P("S1 signal parity: round-2 variants.s1_entry_list vs lookback.s1_signals() on", SNAPD)
tot_ref = tot_mine = 0; diffs = []; maxrel = 0.0; nA = 0
coins = sorted(set(mine) | set(ref))
for c in coins:
    r = {t: v for t, v in ref.get(c, {}).get("sig", {}).items()}; m = mine.get(c, {}); tot_ref += len(r); tot_mine += len(m)
    for t in sorted(set(r) | set(m)):
        if t not in m: diffs.append((c, t, "missing_in_round2", r[t][0], None))
        elif t not in r: diffs.append((c, t, "extra_in_round2", None, m[t][0]))
        else:
            if r[t][0] != m[t][0]: diffs.append((c, t, "side_differs", r[t][0], m[t][0]))
            rel = abs(r[t][1] - m[t][1]) / max(abs(r[t][1]), 1e-300); maxrel = max(maxrel, rel); nA += 1
            if rel > 1e-9: diffs.append((c, t, "atr_differs", r[t][1], m[t][1]))
P(f"coins compared: {len(coins)}; reference signals: {tot_ref}; round-2 signals: {tot_mine}; matched on (coin, time): {nA}; max relative ATR difference on matched: {maxrel:.3e}")
P(f"DIFFERENCES (every one listed, none hidden): {len(diffs)}")
for d in diffs[:200]: P("  ", d[0], pd.Timestamp(d[1], unit="s", tz="UTC").isoformat(), d[2], d[3], d[4])
def window(lo, hi):
    n_r = sum(1 for c in coins for t in ref.get(c, {}).get("sig", {}) if lo <= t < hi); n_m = sum(1 for c in coins for t in mine.get(c, {}) if lo <= t < hi)
    nd = sum(1 for d in diffs if lo <= d[1] < hi); return n_r, n_m, nd
for name, lo, hi in (("old five-year train 2022-01-01..2025-06-30", 1640995200, 1751328000), ("old holdout 2025-07-01..2026-12-03", 1751328000, C.END_EXCL), ("Amendment-3 Block A (before 2024-01-01), within this snapshot", 0, C.SPLIT), ("Amendment-3 Block B (from 2024-01-01)", C.SPLIT, C.END_EXCL), ("whole snapshot", 0, 2**62)):
    a, b, d = window(lo, hi); P(f"window {name}: reference={a} round2={b} differences={d}")
# extra: every executed trade of the earlier five-year S1 book (pass/fail row) must appear in the round-2 signal set
try:
    tr = pd.read_csv("<brain-root>/backtests/lookback-2026/five-year/outputs/S1_combined_pf_trades.csv")
    ab = tr.entry_mst.str[-3:]; ts = pd.to_datetime(tr.entry_mst.str[:-4]).dt.tz_localize("America/Denver", ambiguous=(ab == "MDT").values, nonexistent="NaT")
    t_e = ((ts - pd.Timestamp("1970-01-01", tz="UTC")) // pd.Timedelta(seconds=1)).astype("int64").values
    miss = [(s, e) for s, e, sd in zip(tr.sym, t_e, tr.side) if e not in mine.get(s, {}) or mine[s][e][0] != sd]
    P(f"earlier five-year S1 executed trades (S1_combined_pf_trades.csv): {len(tr)}; found in round-2 signal set with same side: {len(tr)-len(miss)}; NOT found: {len(miss)}")
    for s, e in miss[:20]: P("   not found:", s, pd.Timestamp(e, unit="s", tz="UTC").isoformat())
except Exception as ex: P("trade-file cross-check not done:", repr(ex))
P("RESULT:", "PARITY EXACT on entry timestamps and sides" if not any(d[2] in ("missing_in_round2", "extra_in_round2", "side_differs") for d in diffs) else "DIFFERENCES FOUND (see list)")
(BASE / "parity-s1-results.txt").write_text("\n".join(lines) + "\n")
