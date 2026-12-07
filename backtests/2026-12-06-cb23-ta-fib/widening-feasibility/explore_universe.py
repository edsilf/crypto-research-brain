# descriptive: bar counts and start dates only. No price outcome is computed.
import sys, hashlib, datetime
import numpy as np, pandas as pd
SNAP="<brain-root>/backtests/round2-2026-12/data-snapshot-10y"
m=pd.read_csv(SNAP+"/MANIFEST-10y.tsv",sep="\t")
WIN0=1483228800
rows=[]
for tf,step in (("1d",86400),("1h",3600)):
    for _,r in m[m.tf==tf].iterrows():
        d=pd.read_parquet(f"{SNAP}/{r.file}").sort_values("ts").drop_duplicates("ts")
        ts=d.ts.values.astype(np.int64); brk=np.where(np.diff(ts)!=step)[0]
        s0=int(brk[-1]+1) if (len(brk) and tf=="1d") else 0
        ts2=ts[s0:]; ph=d.placeholder.values[s0:].astype(bool)
        f=lambda x: datetime.datetime.fromtimestamp(int(x),datetime.UTC).strftime("%Y-%m-%d %H:%M")
        rows.append((tf,r.coin,len(ts2),f(ts2[0]),f(ts2[-1]),int(len(brk)),int(ph.sum()),int((ts2>=WIN0).sum())))
for r in sorted(rows): print(*r,sep="\t")
