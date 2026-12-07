import numpy as np, pandas as pd, json
exec(open('pilot.py').read().split("allR={}")[0])
rng=np.random.default_rng(7)
# 1. causality test: signal at t from truncated data == signal from data with future perturbed
res={}
R_all={}
for a in ['BTC-USD','ETH-USD','SOL-USD']:
    df=pd.read_csv(DATA+f'{a}_1d.csv').sort_values('time').reset_index(drop=True)
    lc=np.log(df.close.values); N=len(lc)
    # perturb the future after t0
    bad=0
    for t0 in rng.integers(W,N-60,25):
        lc2=lc.copy(); lc2[t0+1:]+=rng.normal(0,1,N-t0-1)
        a1=spectrum(lc[t0-W+1:t0+1]); a2=spectrum(lc2[t0-W+1:t0+1])
        d1=forecast(a1[1],a1[2],a1[4],W,50); d2=forecast(a2[1],a2[2],a2[4],W,50)
        if d1!=d2 or abs(a1[5]-a2[5])>1e-12: bad+=1
    res[a+'_causality_mismatch_of_25']=bad
    R,q=run(a); R['asset']=a; R_all[a]=(R,q,df)
print(res)
# 2. H distribution and period distribution of trades
T=pd.concat([pd.read_csv(f'trades_{a}.csv') for a in R_all])
print('H counts',T.H.value_counts().to_dict())
for a,(R,q,df) in R_all.items():
    print(a,'q80',round(q,4),'dominant period dist (all days):',R.P.round().value_counts().head(4).to_dict(),'frac P==100:',round((R.P.round()==100).mean(),3), 'frac H==50',round((R.H==50).mean(),3), 'split date',df.date[int(len(df)*0.7)])
Th=T[~T.train]; Tt=T[T.train]
print('holdout trades',len(Th),'long',int((Th.dir>0).sum()),'short',int((Th.dir<0).sum()))
print('train trades',len(Tt),'long',int((Tt.dir>0).sum()),'short',int((Tt.dir<0).sum()))
g=Th.gross.values
print('holdout gross mean',g.mean(),'sd',g.std(ddof=1),'se',g.std(ddof=1)/np.sqrt(len(g)))
print('[email redacted]',g.mean()-0.7,'t gross',g.mean()/(g.std(ddof=1)/np.sqrt(len(g))))
print('gross by asset', Th.groupby('asset').gross.agg(['count','mean','std']).to_dict())
ex=Th[Th.asset!='ETH-USD'].gross
print('ex-ETH n',len(ex),'mean',ex.mean(),'[email redacted]',ex.mean()-0.7,'t net',(ex.mean()-0.7)/(ex.std(ddof=1)/np.sqrt(len(ex))))
print('sorted holdout gross',sorted(np.round(g,2)))
# drop top-1/top-2 trades
s=np.sort(g)[::-1]; print('mean without best 1',s[1:].mean(),'without best 2',s[2:].mean())
# long-only holdout
L=Th[Th.dir>0].gross; print('long-only holdout n',len(L),'mean',L.mean())
Sh=Th[Th.dir<0].gross; print('short-only holdout n',len(Sh),'mean',Sh.mean())
# 3. bootstrap CI
bs=[rng.choice(g,len(g)).mean() for _ in range(20000)]
print('bootstrap 95% CI gross mean holdout',np.percentile(bs,[2.5,97.5]))
# train+hold pooled all trades
ga=T.gross.values; print('all trades n',len(ga),'gross mean',ga.mean(),'t',ga.mean()/(ga.std(ddof=1)/np.sqrt(len(ga))))
# 4. power: sd of gross ~ trade sd; one-sided 5%, 80% power
for lab,x in [('holdout',g),('all',ga)]:
    sd=x.std(ddof=1); n=len(x)
    mde=(1.645+0.84)*sd/np.sqrt(n)
    print(lab,'n',n,'sd',sd,'MDE 80% power one-sided .05 (gross pp/trade)',mde)
sd=ga.std(ddof=1)
for target in [100]:
    print('MDE at n=100 sd',sd,(1.645+0.84)*sd/10, 't>3 requires mean >',3*sd/10)
print('n needed for +2.45%/trade (t>3) with sd',g.std(ddof=1),':',(3*g.std(ddof=1)/2.45)**2, ' for t>1.645 80%:',((1.645+.84)*g.std(ddof=1)/2.45)**2)
# 5. Alt placebo: random-date same-H trades with random direction on holdout; always-long baseline
for a,(R,q,df) in R_all.items():
    v=R.dropna(subset=['fut'])
    h=v[~v.train]; tr=v[v.train]
    print(a,'holdout always-long H-day mean ret (all days, overlapping, using each day H)',round(h.fut.mean(),2),'flagged',round(h[h.flag].fut.mean(),2),'unflagged',round(h[~h.flag].fut.mean(),2),' dir-adj flagged',round((h.dir*h.fut)[h.flag].mean(),2),'dir-adj unflagged',round((h.dir*h.fut)[~h.flag].mean(),2), 'dir-adj all',round((h.dir*h.fut).mean(),2))
    print(a,'train dir-adj all',round((tr.dir*tr.fut).mean(),2),'flagged',round((tr.dir*tr.fut)[tr.flag].mean(),2),'unflagged',round((tr.dir*tr.fut)[~tr.flag].mean(),2))
# 6. MAE of holdout trades (close-to-close) for stop discussion
mae=[]
for _,r in Th.iterrows():
    df=R_all[r.asset][2]; c=df.close.values; t=int(r.t); H=int(r.H)
    path=(c[t:t+H+1]/c[t]-1)*100*r.dir
    mae.append(path.min())
print('holdout MAE (worst close-to-close, direction adjusted)',np.round(sorted(mae),1))
# 7. placebo B: random-entry-time trades w/ forecast-direction rule on all unflagged days in holdout, non-overlapping, bootstrap mean distribution
