# descriptive: bar counts only
import numpy as np, pandas as pd, datetime
SNAP="<brain-root>/backtests/round2-2026-12/data-snapshot-10y"
m=pd.read_csv(SNAP+"/MANIFEST-10y.tsv",sep="\t"); WIN0=1483228800
allts=[]
for _,r in m[m.tf=="1d"].iterrows():
    d=pd.read_parquet(f"{SNAP}/{r.file}").sort_values("ts").drop_duplicates("ts"); ts=d.ts.values.astype(np.int64)
    brk=np.where(np.diff(ts)!=86400)[0]; s0=int(brk[-1]+1) if len(brk) else 0; ts=ts[s0:]; allts.append(ts[ts>=WIN0])
a=np.sort(np.concatenate(allts)); n=len(a)
for cut in ("2022-01-01","2023-01-01","2024-01-01","2025-01-01"):
    c=int(datetime.datetime.fromisoformat(cut).replace(tzinfo=datetime.UTC).timestamp()); print(cut,(a<c).sum()/n)
q=a[int(0.7*n)]; print("pooled 70% quantile date",datetime.datetime.fromtimestamp(int(q),datetime.UTC),n)
