import pandas as pd, numpy as np, json
f=pd.read_csv("fng.csv",skiprows=1) if False else None
rows=[l.strip().split(",") for l in open("fng.csv") if l[0:2].isdigit() or l[:1].isdigit()]
rows=[r for r in rows if len(r)>=3 and "-" in r[0] and r[0].count("-")==2 and r[0][2]=="-"]
df=pd.DataFrame([(pd.to_datetime(r[0],format="%d-%m-%Y"),int(r[1])) for r in rows],columns=["date","v"]).drop_duplicates("date").set_index("date").sort_index()
print(len(df),df.index[0],df.index[-1], "gaps:",(df.index.to_series().diff().dt.days>1).sum())
v=df.v
below=v<=24
# fresh entry: first day <=24 after >=7 consecutive days >24
ev=[]
for i in range(7,len(v)):
    if below.iloc[i] and (~below.iloc[i-7:i]).all(): ev.append(v.index[i])
print("fresh extreme-fear entries (<=24 after 7d >24):",len(ev))
for h in (7,30,90):
    n=0;last=None
    for d in ev:
        if last is None or (d-last).days>=h: n+=1; last=d
    print("non-overlap h=%d:"%h,n)
print("days <=24:",below.sum(),"of",len(v))
# episodes count (runs)
runs=(below&~below.shift(1,fill_value=False)).sum(); print("episodes of <=24:",runs)
print("by year:",pd.Series(1,index=ev).groupby(lambda d:d.year).sum().to_dict())
# strict: events with 30d lookback
ev30=[v.index[i] for i in range(30,len(v)) if below.iloc[i] and (~below.iloc[i-30:i]).all()]
print("after 30d >24:",len(ev30))
# 7-day cluster dedupe
