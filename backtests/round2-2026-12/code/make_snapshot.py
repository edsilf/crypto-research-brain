"""Round-2 data snapshot (WRITE-ONLY step: copies, truncates at the fixed holdout end, hashes. No returns, no outcomes).
Holdout end (inclusive of bars that CLOSE by): 2026-12-03 23:59:59 UTC = END_EXCL 2026-12-04 00:00:00 UTC.
Source: lookback-2026/five-year/data (Coinbase Exchange public USD candles). Output: data-snapshot/{1h,1d}/<COIN>.parquet + MANIFEST.tsv"""
import hashlib, json, sys
from pathlib import Path
import pandas as pd
SRC = Path("<brain-root>/backtests/lookback-2026/five-year/data")
OUT = Path(__file__).resolve().parent.parent / "data-snapshot"
END_EXCL = 1796342400            # 2026-12-04 00:00:00 UTC
TRAIN_START = 1640995200         # 2022-01-01 00:00:00 UTC
TRAIN_END_EXCL = 1751328000      # 2025-07-01 00:00:00 UTC
def sha(p):
    h = hashlib.sha256(); h.update(Path(p).read_bytes()); return h.hexdigest()
rows = []
for tf, bar in (("1h", 3600), ("1d", 86400)):
    for f in sorted((SRC / tf).glob("*.parquet")):
        coin = f.stem
        d = pd.read_parquet(f).sort_values("ts").drop_duplicates("ts").reset_index(drop=True)
        n_src = len(d)
        d2 = d[d.ts + bar <= END_EXCL].reset_index(drop=True)
        o = OUT / tf / f.name
        d2.to_parquet(o, index=False)
        rows.append(dict(tf=tf, coin=coin, src_path=str(f), src_sha256=sha(f), src_rows=n_src,
                         snap_path=str(o.relative_to(OUT.parent)), snap_sha256=sha(o), snap_rows=len(d2),
                         dropped_after_end=n_src - len(d2), first_ts=int(d2.ts.iloc[0]), last_ts=int(d2.ts.iloc[-1]),
                         rows_train=int(((d2.ts >= TRAIN_START) & (d2.ts + bar <= TRAIN_END_EXCL)).sum()),
                         rows_holdout=int((d2.ts >= TRAIN_END_EXCL).sum()), rows_prewarm=int((d2.ts < TRAIN_START).sum())))
m = pd.DataFrame(rows)
m.to_csv(OUT / "MANIFEST.tsv", sep="\t", index=False)
print(m.groupby("tf")[["snap_rows", "dropped_after_end", "rows_prewarm", "rows_train", "rows_holdout"]].sum())
