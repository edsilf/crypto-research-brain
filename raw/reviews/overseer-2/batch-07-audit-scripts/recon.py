import pandas as pd, numpy as np, json
cb=pd.read_csv("cb_BTC-USD.csv",index_col=0,parse_dates=True).close
# stablecoin
d=json.load(open("sc.json"))
s=pd.Series({pd.to_datetime(int(x["date"]),unit="s"):x["totalCirculatingUSD"]["peggedUSD"] for x in d}).sort_index()
g=s.pct_change(7); q=g.rolling(365).apply(lambda x:(x[:-1]<x[-1]).mean(),raw=True); on=q>=2/3; med=g.rolling(365).median()
# signal at date t (value dated t 00:00 UTC) -> enter at close of t+1 day? conservative: enter next 00:00 UTC after signal = open of t+1 ~ close of t. use close of t (candle t covers day t; t+1 00:00 ~ close(t)). add 1 extra day lag for publication: enter close(t+1)
def run(lag):
    pos=False;tr=[];idx=g.index
    for i in range(365,len(g)-20):
        if not pos:
            if on.iloc[i]: pos=True;d0=i;
        else:
            if g.iloc[i]<med.iloc[i] or i-d0>=14:
                pos=False
                e=idx[d0]+pd.Timedelta(days=lag); x=idx[i]+pd.Timedelta(days=lag)
                if e in cb.index and x in cb.index: tr.append((idx[d0],cb[x]/cb[e]-1))
    return pd.Series(dict(tr))
for lag in (0,1):
    t=run(lag); 
    print("stable lag",lag,"n",len(t),"mean %.4f sd %.4f t %.2f"%(t.mean(),t.std(),t.mean()/(t.std()/np.sqrt(len(t)))))
    cut=pd.Timestamp("2024-06-01")
    for nm,x in (("pre",t[t.index<cut]),("post",t[t.index>=cut])):
        print("   ",nm,"n",len(x),"mean %.4f t %.2f"%(x.mean(),x.mean()/(x.std()/np.sqrt(len(x)))))
    # unconditional 14d hold mean over same period
r14=(cb.shift(-14)/cb-1).dropna(); print("uncond 14d mean %.4f"%r14["2018-12":].mean())
# F&G
rows=[l.strip().split(",") for l in open("fng.csv") if l[:1].isdigit() and l[2]=="-"]
v=pd.Series({pd.to_datetime(r[0],format="%d-%m-%Y"):int(r[1]) for r in rows}).sort_index()
b=v<=24
ev=[v.index[i] for i in range(7,len(v)) if b.iloc[i] and (~b.iloc[i-7:i]).all()]
for h in (7,30,90):
    r=[]
    last=None
    for e in ev:
        if last is not None and (e-last).days<h: continue
        last=e
        en=e+pd.Timedelta(days=1); ex=en+pd.Timedelta(days=h)
        if en in cb.index and ex in cb.index: r.append(cb[ex]/cb[en]-1)
    r=pd.Series(r); un=(cb.shift(-h)/cb.shift(0)-1).dropna()["2018-02":]
    print("F&G h",h,"n",len(r),"mean %.3f med %.3f sd %.3f t %.2f | uncond mean %.3f"%(r.mean(),r.median(),r.std(),r.mean()/(r.std()/np.sqrt(len(r))),un.mean()))
