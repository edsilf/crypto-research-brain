"""GROSS-SIX common setup (PREREG.md sections 2, 3, 7). Constants, paths, cost-row maps, sha checks of every file reused IN PLACE, data-manifest
checks, and the Binance.US fee read. Computes no return. Import this first; it sets sys.dont_write_bytecode so no __pycache__ is written anywhere."""
import os, sys, re, json, hashlib
from pathlib import Path
sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent; BASE = CODE.parent; BT = BASE.parent; BRAIN = BT.parent
JOB = "gross-six"
WIN0 = 1483254000            # 2017-01-01 00:00 MST
SPLIT = 1704128400           # 2024-01-01 17:00 UTC (team ten-year split)
END = 1796367600             # 2026-12-04 00:00 MST (exclusive)
BLOCKS = {"A": (WIN0, SPLIT), "B": (SPLIT, END), "full": (WIN0, END)}
H = 3600; D = 86400; BANK = 1000.0
ROWS = ("KRK_TAKER", "BUS_TT", "KRK_MAKER", "GROSS")
ROW_LB = {"KRK_TAKER": "pf", "BUS_TT": "bus_tt", "KRK_MAKER": "maker", "GROSS": "gross"}
ROW_R2 = {"KRK_TAKER": "pf", "BUS_TT": "bus", "KRK_MAKER": "maker", "GROSS": "gross"}
ROW_FM = {"KRK_TAKER": "KRK_PF", "BUS_TT": "BUS_TT", "KRK_MAKER": "KRK_MAKER", "GROSS": "GROSS"}
STRATS = ("S1", "S2", "V3", "WC-PHI-FULL", "PHI-NEST", "FM-CALM")
BOOKS = tuple(x for s in STRATS for x in (s, s + "-SP"))
SP_SPACING_H = {"S1": 96, "V3": 192, "PHI-NEST": 240, "FM-CALM": 336}   # WC-PHI-FULL: 2 x each kept signal's own hold; S2: every 2nd rank date
LABELS = {
    "S1": "CONTAMINATED (S1 family picked after 2025-26 was seen; REPORT.md + ten-year AMENDMENT 1332)",
    "V3": "CONTAMINATED (S1 family picked after 2025-26 was seen; REPORT.md + ten-year AMENDMENT 1332)",
    "S2": "CONTAMINATED (S1/S2/V1-V6 chosen after seeing 2025-12..2026-12; ten-year AMENDMENT 1332)",
    "WC-PHI-FULL": "Block B VIEWED (winter-cycle holdout ran 2026-12-05); Block A MIXED",
    "PHI-NEST": "Block B VIEWED (phi-designs holdout ran 2026-12-05); Block A MIXED",
    "FM-CALM": "Block B VIEWED (four-mood holdout ran 2026-12-05); Block A MIXED",
}
COMMON_TAGS = ["DESCRIPTIVE COMPARISON (no gate, no verdict)", "SELECTED ON THE WHOLE WINDOW (the six were picked as positive before fees in REPORT.md)",
               "SURVIVORSHIP: universe = 2026 coin list"]
def label(book):
    s = book[:-3] if book.endswith("-SP") else book
    return LABELS[s] + ("; -SP twin: new rule fixed in PREREG, applied to a strategy whose outcomes were already seen" if book.endswith("-SP") else "")

LB_DIR = BT / "lookback-2026"
SNAP = BT / "round2-2026-12" / "data-snapshot-10y"; SNAP_MANIFEST = "MANIFEST-10y.tsv"
SNAP_MANIFEST_SHA = "4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb"
FM_SNAP = BT / "2026-12-04-four-mood" / "data-snapshot"; FM_SNAP_MANIFEST = "MANIFEST.tsv"
FM_SNAP_MANIFEST_SHA = "914c5ad089f5fcd3782a4ca81af41faf59de6aca280d34a060f80527081c25ff"
BUS_FILE = BT / "_shared" / "fees" / "BINANCEUS-FEES.md"
INPLACE = {   # reused read-only where they are (PREREG sec 7); checked before import and at every run
    LB_DIR / "lookback.py": "355ae3fb7b4768316464be4804f3974a8d436e7ce3c7f728afbffa69d0661657",
    LB_DIR / "fetch_data.py": "7ac89c5f7e009dfb54007100be0724ea27f72b13ee058834726cc4c4d9f740be",
    LB_DIR / "dca" / "engine.py": "eb29f94657e1c7181a8d4ba06d7342c26b3f78550bf65bb430c2b7d1c8be7e9a",
    LB_DIR / "ten-year" / "bh10.py": "11513d90ffc534322de5539ca28c9463cbe291ff41247b368125e28356376d0a",
    BRAIN / "ops" / "gap_intervals.py": "c66648c72bdb092a22e67f8a0106df8fcde3fa6d2dab8487b5bb90c69d901bb6",
    BT / "paper-fleet" / "data" / "kraken_touch_spread_2026-12-03.csv": "fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581",
    SNAP / "aux" / "kraken_touch_spread_2026-12-03.csv": "fa3f74b749a4d01e44b0adea9dd03f230327e9ea3a39cb46b0601edbbe781581",
}
REF_SHAS = {   # cited documents (printed in results; not required to stay fixed except the PREREG)
    "references/SOURCES.md (lines 329-331)": "2e1187b23308649d924a2fedbb7f251e7b62950797f83a5620f535c7de6725aa",
    "findings/market-regimes/REPORT.md": "bc2b1c361fcb10619a676437fb93245ba3ed46b8731f079d7dd17e535a2b6f55",
    "findings/market-regimes/REGIME-RULE.md": "eb9264e764b4a49bb4c2fd2a43208a7598625fb62dc74ebb1bd137b6a61d7225",
    "backtests/_shared/fees/BINANCEUS-FEES.md": "f4f003b198eb0ccf10d672ba768fac4ddc99c47a225096c51408b7aaa60ff551",
}
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def verify_inplace(files=None):
    bad = [f"{p}: {sha(p) if Path(p).exists() else 'MISSING'} != {h}" for p, h in (files or INPLACE).items() if not Path(p).exists() or sha(p) != h]
    if bad: raise SystemExit("REFUSED: reused file changed: " + "; ".join(bad))
    return len(files or INPLACE)
def verify_manifest(snap, name, want):
    import pandas as pd
    snap = Path(snap)
    if sha(snap / name) != want: raise SystemExit(f"REFUSED: {snap / name} sha mismatch")
    man = pd.read_csv(snap / name, sep="\t")
    bad = [r.file for r in man.itertuples() if not (snap / r.file).exists() or sha(snap / r.file) != r.sha256]
    if bad: raise SystemExit(f"REFUSED: snapshot file mismatch {bad[:5]}")
    return len(man)

def bus_taker(path=None):
    """(fraction or None, info). None -> BUS_TT NOT MEASURED."""
    p = Path(path or BUS_FILE)
    if not p.exists(): return None, dict(status="not measured", why=f"{p} missing")
    if str(CODE) not in sys.path: sys.path.insert(0, str(CODE))
    import wc_common as W                      # the locked winter-cycle parser (PREREG sec 3), byte-identical copy
    f, ln = W.parse_bus_taker(p.read_text())
    return f, dict(file=str(p), sha256=sha(p), matched=ln, per_side=f, status=("measured" if f is not None else "not measured"))
def meas_rt_from_csv(path=None):
    import pandas as pd
    df = pd.read_csv(path or (SNAP / "aux" / "kraken_touch_spread_2026-12-03.csv")); out = {}
    for s, g in df.groupby("symbol"): out[s] = float(g.buy_cost_bps_usd300.max() + g.sell_cost_bps_usd300.max()) / 1e4
    return out
def bus_rt(coin, taker, meas):
    """BUS_TT round trip = 2 x base taker + measured Kraken spread proxy RT (fee only, LOWER BOUND, for unmeasured coins)"""
    return 2 * taker + meas.get(coin, 0.0)

def thin_sp2(items, key_coin, key_t, key_hold):
    """SP2 (PREREG sec 4): per coin keep an item only if t >= t_lastkept + 2 x hold_lastkept. Uses signal times only (no fills, no outcomes).
    items: iterable; key_*: functions. Returns the kept items in their original order."""
    items = list(items); order = sorted(range(len(items)), key=lambda i: (key_coin(items[i]), key_t(items[i]), i))
    last = {}; keep = set()
    for i in order:
        c, t = key_coin(items[i]), key_t(items[i])
        if c in last and t < last[c][0] + 2 * last[c][1]: continue
        keep.add(i); last[c] = (t, key_hold(items[i]))
    return [x for i, x in enumerate(items) if i in keep]

def seed_of(s): return int.from_bytes(hashlib.sha256(s.encode()).digest()[:8], "big")
def iso_utc(t):
    from datetime import datetime, timezone
    return datetime.fromtimestamp(int(t), timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
def to_daily(points, t0, t1, eq0=BANK):
    """equity at every America/Denver midnight in (t0, t1] plus t1, from (t, eq) points (t = time the equity is known); first point (t0, eq0)."""
    from datetime import datetime, timedelta
    from zoneinfo import ZoneInfo
    den = ZoneInfo("America/Denver"); pts = sorted((int(t), float(e)) for t, e in points)
    marks = []; d = datetime.fromtimestamp(t0, den).date()
    while True:
        d = d + timedelta(days=1); m = int(datetime(d.year, d.month, d.day, tzinfo=den).timestamp())
        if m >= t1: break
        if m > t0: marks.append(m)
    marks.append(t1); out = [(t0, eq0)]; j = 0; v = eq0
    for m in marks:
        while j < len(pts) and pts[j][0] <= m: v = pts[j][1]; j += 1
        out.append((m, v))
    return out
