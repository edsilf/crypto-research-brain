import numpy as np, pandas as pd, json, sys
rng=np.random.default_rng(42)
DATA='../batch-04-phi-test/data/'
W=200; PMIN,PMAX=10,100; PHI=(1+5**.5)/2
COSTS=[0.0,0.70,1.30]

def spectrum(x):
    n=len(x); t=np.arange(n)
    b=np.polyfit(t,x,1); d=x-(b[0]*t+b[1])
    F=np.fft.rfft(d*np.hanning(n)); F0=np.fft.rfft(d)
    freqs=np.fft.rfftfreq(n)  # cycles per day
    with np.errstate(divide='ignore'): per=1/freqs
    band=(per>=PMIN)&(per<=PMAX)
    p=np.abs(F)**2
    idx=np.where(band)[0]
    order=idx[np.argsort(p[idx])[::-1]]
    top=order[:3]
    S=p[top].sum()/p[idx].sum()
    return d,F0,freqs,per,top,S,p

def forecast(F0,freqs,top,n,h):
    t=np.array([n-1,n-1+h])
    f=np.zeros(2)
    for k in top:
        a=2*np.abs(F0[k])/n; ph=np.angle(F0[k])
        f+=a*np.cos(2*np.pi*freqs[k]*t+ph)
    return np.sign(f[1]-f[0])

def run(asset):
    df=pd.read_csv(DATA+f'{asset}_1d.csv').sort_values('time').reset_index(drop=True)
    c=df.close.values; lc=np.log(c); N=len(c); split=int(N*0.7)
    rows=[]
    for t in range(W-1,N-1):
        d,F0,freqs,per,top,S,p=spectrum(lc[t-W+1:t+1])
        P=per[top[0]]; H=int(np.clip(round(P/2),5,50))
        dirn=forecast(F0,freqs,top,W,H)
        r2=per[top[0]]/per[top[1]]; r2=max(r2,1/r2)
        fut=(c[t+H]/c[t]-1)*100 if t+H<N else np.nan
        rows.append(dict(t=t,date=df.date[t],S=S,P=P,H=H,dir=dirn,ratio=r2,fut=fut,train=t<split))
    R=pd.DataFrame(rows)
    q=R.loc[R.train,'S'].quantile(0.8)
    R['flag']=R.S>=q
    return R,q

def trades(R,flagcol):
    out=[]; nxt=-1
    for _,r in R.iterrows():
        if r.t<nxt or not r[flagcol] or np.isnan(r.fut) or r.dir==0: continue
        out.append(dict(t=r.t,date=r.date,train=r.train,dir=r.dir,H=r.H,raw=r.fut,gross=r.dir*r.fut))
        nxt=r.t+r.H
    return pd.DataFrame(out)

def stats(T):
    if len(T)==0: return dict(n=0)
    g=T.gross.values; raw=T.raw.values
    res=dict(n=len(g),hit=float((g>0).mean()),gross_mean=float(g.mean()))
    for cst in COSTS: res[f'net_{cst}']=float(g.mean()-cst)
    res['t_net_0.70']=float((g.mean()-0.70)/(g.std(ddof=1)/np.sqrt(len(g)))) if len(g)>2 else None
    sims=np.array([(rng.choice([-1,1],len(raw))*raw).mean() for _ in range(2000)])
    res['placeboA_mean']=float(sims.mean()); res['placeboA_p']=float((sims>=g.mean()).mean())
    return res

allR={}; summary={}
for a in ['BTC-USD','ETH-USD','SOL-USD']:
    R,q=run(a); allR[a]=R
    R['phiflag']=(abs(R.ratio-PHI)/PHI<=0.03)
    T=trades(R,'flag'); T['asset']=a
    summary[a]=dict(q80=float(q),train=stats(T[T.train]),hold=stats(T[~T.train]))
    # descriptive overlapping hit rate
    v=R.dropna(subset=['fut'])
    for per_,m in [('train',v.train),('hold',~v.train)]:
        vv=v[m]
        summary[a][f'desc_{per_}']=dict(hit_flag=float(((vv.dir*vv.fut)>0)[vv.flag].mean()),n_flag=int(vv.flag.sum()),
                                        hit_unflag=float(((vv.dir*vv.fut)>0)[~vv.flag].mean()),n_unflag=int((~vv.flag).sum()))
    allR[a]['T']=None
    summary[a]['_trades']=T

# pooled
for per_ in ['train','hold']:
    T=pd.concat([summary[a]['_trades'] for a in ['BTC-USD','ETH-USD','SOL-USD']]); T=T[T.train==(per_=='train')]
    summary.setdefault('POOLED',{})[per_]=stats(T)
# phi variant: pooled holdout hit rate of forecast on flagged days (overlapping, descriptive) vs placebo targets
def hitrate_target(target,period):
    hs=[];ns=0
    for a in ['BTC-USD','ETH-USD','SOL-USD']:
        v=allR[a].dropna(subset=['fut']); v=v[v.train==(period=='train')]
        m=abs(v.ratio-target)/target<=0.03
        hs+=list(((v.dir*v.fut)>0)[m]); ns+=m.sum()
    return (np.mean(hs) if hs else np.nan), int(ns)
phi_res={}
for period in ['train','hold']:
    hp,np_=hitrate_target(PHI,period)
    targets=[x for x in np.linspace(1.30,2.00,50) if not (1.57<=x<=1.67)]
    pl=[hitrate_target(x,period) for x in targets]
    plh=np.array([h for h,n in pl if n>0])
    phi_res[period]=dict(phi_hit=float(hp),phi_n=np_,placebo_mean=float(np.nanmean(plh)),
                         placebo_n_targets=len(plh),p_share_placebo_ge_phi=float((plh>=hp).mean()))
summary['PHI_VARIANT']=phi_res
for a in ['BTC-USD','ETH-USD','SOL-USD']:
    summary[a]['_trades'].to_csv(f'trades_{a}.csv',index=False); del summary[a]['_trades']
json.dump(summary,open('results.json','w'),indent=1,default=float)
print(json.dumps(summary,indent=1,default=float))
