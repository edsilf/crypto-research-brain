"""Engine view of raw/history10y (Amendment 5): drop SUSPENSIONS = runs of >=24 consecutive flat zero-volume placeholder 1h bars,
or >=2 consecutive placeholder 1d bars. Shorter placeholder bars are kept as served (no-trade hours) with the placeholder flag.
Nothing is filled. Writes data/1h, data/1d (ts,o,h,l,c,v,placeholder) and data/suspensions.csv."""
from pathlib import Path
from datetime import datetime, timezone
import pandas as pd, numpy as np
HERE = Path(__file__).resolve().parent; SRC = Path("<brain-root>/raw/history10y"); OUT = HERE / "data"
MIN_RUN = {"1h": 24, "1d": 2}
def iso(t): return datetime.fromtimestamp(int(t), timezone.utc).strftime("%Y-%m-%d %H:%M")
rows = []
for tf in ("1h", "1d"):
    (OUT / tf).mkdir(parents=True, exist_ok=True)
    for p in sorted((SRC / tf).glob("*.parquet")):
        d = pd.read_parquet(p).sort_values("ts").reset_index(drop=True)
        m = d.placeholder.values; drop = np.zeros(len(d), bool); i = 0
        while i < len(d):
            if m[i]:
                j = i
                while j < len(d) and m[j]: j += 1
                if j - i >= MIN_RUN[tf]:
                    drop[i:j] = True; rows.append(dict(coin=p.stem, tf=tf, from_utc=iso(d.ts[i]), to_utc=iso(d.ts[j - 1]), bars=j - i))
                i = j
            else: i += 1
        d[~drop].reset_index(drop=True).to_parquet(OUT / tf / p.name, index=False)
pd.DataFrame(rows, columns=["coin", "tf", "from_utc", "to_utc", "bars"]).to_csv(OUT / "suspensions.csv", index=False)
print("view built;", len(rows), "suspension runs removed")
