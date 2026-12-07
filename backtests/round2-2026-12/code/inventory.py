"""Round-2 inventory: coin/bar counts only (no returns, no outcome statistic). Writes INVENTORY.tsv + prints summary."""
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent.parent / "data-snapshot"
TS0 = 1640995200; TR_END = 1751328000; END = 1796342400
out = []
for f in sorted((ROOT / "1h").glob("*.parquet")):
    c = f.stem
    h = pd.read_parquet(f); d = pd.read_parquet(ROOT / "1d" / f.name)
    ts = h.ts.values
    # 4h bars: aligned 00/04/..; complete only if all 4 hourly bars present
    b4 = (ts // 14400) * 14400
    cnt = pd.Series(b4).value_counts()
    full4 = np.sort(cnt[cnt == 4].index.values)
    # weekly: Monday 00:00 UTC; complete only if all 7 daily bars present. epoch day 0 = Thursday -> Monday offset
    dts = d.ts.values; wk = ((dts // 86400 + 3) // 7) * 7 * 86400 - 3 * 86400   # Monday 00:00 UTC of the week
    wc = pd.Series(wk).value_counts(); fullw = np.sort(wc[wc == 7].index.values)
    exp_h = (END - ts[0]) // 3600; exp_d = (END - dts[0]) // 86400
    out.append(dict(coin=c, first_1h_utc=pd.to_datetime(ts[0], unit="s").strftime("%Y-%m-%d %H:%M"), first_1d_utc=pd.to_datetime(dts[0], unit="s").strftime("%Y-%m-%d"),
                    rows_1h=len(h), expected_1h_slots=int(exp_h), missing_1h=int(exp_h - len(h)), rows_1d=len(d), expected_1d=int(exp_d), missing_1d=int(exp_d - len(d)),
                    bars_4h_complete=len(full4), bars_4h_train=int(((full4 >= TS0) & (full4 + 14400 <= TR_END)).sum()), bars_4h_holdout=int(((full4 >= TR_END)).sum()),
                    bars_1w_complete=len(fullw), bars_1w_train=int(((fullw >= TS0) & (fullw + 604800 <= TR_END)).sum()), bars_1w_holdout=int((fullw >= TR_END).sum()) ))
df = pd.DataFrame(out); df.to_csv(ROOT.parent / "INVENTORY.tsv", sep="\t", index=False)
pd.set_option("display.width", 250); print(df.to_string(index=False)); print(len(df), "coins")
