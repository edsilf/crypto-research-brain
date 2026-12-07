import numpy as np, pandas as pd, sys
exec(open('pilot.py').read().split("allR={}")[0])
# causality: prefix vs full
for a in ['BTC-USD','ETH-USD']:
    df=pd.read_csv(DATA+f'{a}_1d.csv').sort_values('time').reset_index(drop=True); lc=np.log(df.close.values)
    bad=0
    for t in np.random.default_rng(3).integers(250,len(lc)-60,40):
        full=lc[t-W+1:t+1]; pre=lc[:t+1][-W:]
        d1=spectrum(full); d2=spectrum(pre)
        h=int(np.clip(round(d1[3][d1[4][0]]/2),5,50))
        if forecast(d1[1],d1[2],d1[4],W,h)!=forecast(d2[1],d2[2],d2[4],W,h): bad+=1
    print(a,"prefix-vs-full forecast mismatches",bad)
allT=[];hd=[]
for a in ['BTC-USD','ETH-USD','SOL-USD']:
    R,q=run(a); df=pd.read_csv(DATA+f'{a}_1d.csv').sort_values('time').reset_index(drop=True); c=df.close.values
    R['asset']=a; R['mom']=[np.sign(c[t]/c[t-50]-1) for t in R.t]; R['flag']=R.S>=q
    T=trades(R,'flag'); T=T.merge(R[['t','mom','P']],on='t'); T['asset']=a; allT.append(T)
    hd.append(R[R.flag&~R.train][['H','P']].assign(asset=a))
T=pd.concat(allT); h=T[~T.train]; tr=T[T.train]
print("H==50 share holdout",(h.H==50).mean(),"train",(tr.H==50).mean(),"H==5 share",(T.H==5).mean())
print("dominant period P (days) holdout trades: median",h.P.median(),"min",h.P.min(),"max",h.P.max())
print("always-long gross mean holdout",h.raw.mean(),"n",len(h),"| trend-follow(50d mom) gross",(h.mom*h.raw).mean(),"| rule",h.gross.mean())
print("agree with 50d momentum share",(h.mom==h.dir).mean())
print("train always-long",tr.raw.mean(),"rule",tr.gross.mean())
# one-sided p net>0 via t
from scipy import stats
print(stats.ttest_1samp(h.gross-0.7,0,alternative='greater'))
# exits beyond data end / holdout distinct buy-hold
print("holdout date range",h.date.min(),h.date.max())
