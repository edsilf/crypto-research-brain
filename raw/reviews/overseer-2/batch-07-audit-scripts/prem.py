import pandas as pd, numpy as np
cb=pd.read_csv("cb_BTC-USD.csv",index_col=0,parse_dates=True).close
bn=pd.read_csv("bn_BTCUSDT.csv",index_col=0,parse_dates=True).close
bn.index=bn.index.normalize()
df=pd.concat([cb,bn],axis=1,keys=["cb","bn"]).dropna()
df["p"]=(df.cb/df.bn-1)*100
print(df.index[0],df.index[-1],len(df))
print("pos share all:",(df.p>0).mean().round(3)," median",df.p.median().round(4)," within .1:",(df.p.abs()<.1).mean().round(3))
for y in range(2018,2027):
    x=df.p[str(y)]; print(y,"pos share",(x>0).mean().round(3),"n",len(x))
p14=df.p.rolling(14).mean()
ma200=df.cb.rolling(200).mean()
A=(p14>0)&(df.cb>ma200)
sw=(A&~A.shift(1,fill_value=False)).sum()
print("Rule A: days on",A.sum(),"entries(episodes)",sw)
print("A entries by year:",A[A&~A.shift(1,fill_value=False)].groupby(lambda d:d.year).size().to_dict())
print("A on-share 2026:",A["2026"].mean().round(3), " last 30d on:",A[-30:].sum())
# variant B using 2-sigma on daily p vs trailing 365d mean/std (CryptoQuant def); rule says on 14d mean - test both
for name,s in [("daily",df.p),("14dmean",p14)]:
    mu=s.rolling(365).mean().shift(1); sd=s.rolling(365).std().shift(1)
    z=(s-mu)/sd
    B=(z<-2)&(df.cb<ma200)
    # dedupe within 7 days
    ev=[];last=None
    for d in B[B].index:
        if last is None or (d-last).days>7: ev.append(d);last=d
    print("B",name,"raw days",B.sum(),"7d-dedupe events",len(ev), "by year",pd.Series(1,index=ev).groupby(lambda d:d.year).sum().to_dict())
    # forward 30d CB return after those events
    r30=df.cb.shift(-30)/df.cb-1
    rr=r30.reindex(ev).dropna()
    print("   fwd30 mean %.3f median %.3f n %d win %.2f"%(rr.mean(),rr.median(),len(rr),(rr>0).mean()))
    up=(z>2); ev2=[];last=None
    for d in up[up].index:
        if last is None or (d-last).days>7: ev2.append(d);last=d
    rr2=r30.reindex(ev2).dropna(); print("   >+2sd events",len(ev2),"fwd30 mean %.3f median %.3f"%(rr2.mean(),rr2.median()))
print("all days fwd30 median", (df.cb.shift(-30)/df.cb-1).median().round(4))
