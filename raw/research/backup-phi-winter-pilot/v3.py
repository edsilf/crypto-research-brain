# v3 test per PREREG_v3_2026-12-03.md (sha256 f628dbc3...). Usage: python3 v3.py TRAIN | FINAL
import numpy as np, pandas as pd, json, sys, os, time
STAGE=sys.argv[1]; assert STAGE in ('TRAIN','FINAL')
DATA='../batch-04-phi-test/data/'; OUT='v3_out/'; os.makedirs(OUT,exist_ok=True)
ASSETS=['BTC-USD','ETH-USD','SOL-USD']; WS=[540,1080,1620,2160]; PMIN,PMAX=12,120
COST=0.154; STRESS=[0.30,0.70]; NBOOT=10000; NSHIFT=1000; NSURR=100

def load4h(a):
    d=pd.read_csv(DATA+f'{a}_1h.csv'); d['ts']=pd.to_datetime(d.time,unit='s',utc=True); d=d.set_index('ts').sort_index()
    g=d.resample('4h',origin='epoch')
    o=pd.DataFrame({'open':g.open.first(),'high':g.high.max(),'low':g.low.min(),'close':g.close.last(),'n':g.close.count()})
    return o[o.n==4].drop(columns='n')

def signals(close,W):
    lc=np.log(close).astype(np.float64); N=len(lc)
    t=np.arange(W,dtype=float); V=np.vstack([np.ones(W),t,t**2]).T; Q,_=np.linalg.qr(V)
    han=np.hanning(W); k=np.arange(W//2+1); per=np.where(k>0,W/np.maximum(k,1),np.inf)
    band=np.where((per>=PMIN)&(per<=PMAX))[0]; b0,b1=band[0],band[-1]
    S=np.full(N,np.nan); inter=np.zeros(N,bool); dirn=np.zeros(N); H=np.zeros(N,int)
    from numpy.lib.stride_tricks import sliding_window_view as swv
    X=swv(lc,W)  # row j = window ending at j+W-1
    for s in range(0,len(X),3000):
        x=X[s:s+3000]; r=x-(x@Q)@Q.T
        F=np.fft.rfft(r*han,axis=1); p=np.abs(F[:,band])**2
        F0=np.fft.rfft(r,axis=1)[:,band]
        o=np.argsort(-p,axis=1)[:,:3]; top=np.take_along_axis(p,o,1)
        idx=np.arange(s,s+len(x))+W-1
        S[idx]=top.sum(1)/p.sum(1)
        kstar=band[o[:,0]]; inter[idx]=(kstar!=b0)&(kstar!=b1)
        P=W/kstar; h=np.maximum(1,np.round(P/2)).astype(int); H[idx]=h
        kk=band[o]; a=2*np.abs(np.take_along_axis(F0,o,1))/W; ph=np.angle(np.take_along_axis(F0,o,1))
        n0=W-1; n1=W-1+h[:,None]
        f0=(a*np.cos(2*np.pi*kk*n0/W+ph)).sum(1); f1=(a*np.cos(2*np.pi*kk*n1/W+ph)).sum(1)
        dirn[idx]=np.sign(f1-f0)
    return S,inter,dirn,H

def atr14(df):
    pc=df.close.shift(1); tr=np.maximum(df.high-df.low,np.maximum(abs(df.high-pc),abs(df.low-pc)))
    return tr.rolling(14).mean().values

def per_bar_returns(df,H,cost):
    o=df.open.values; hi=df.high.values; lo=df.low.values; c=df.close.values; N=len(o); at=atr14(df)
    rA=np.full(N,np.nan); RB=np.full(N,np.nan); sd=np.full(N,np.nan)
    for t in range(N):
        h=H[t]
        if h<1 or t+1+h>N-1 or np.isnan(at[t]): continue
        e=o[t+1]; rA[t]=(o[t+1+h]/e-1)*100-cost
        dist=2*at[t]/c[t]; st=e*(1-dist); tg=e+1.5*(e-st); ex=o[t+1+h]
        for j in range(t+1,t+1+h):
            if j>t+1 and o[j]<=st: ex=o[j];break
            if j>t+1 and o[j]>=tg: ex=o[j];break
            if lo[j]<=st: ex=st;break
            if hi[j]>=tg: ex=tg;break
        RB[t]=(ex-e)/(e-st)-(cost/100)/dist; sd[t]=dist
    return rA,RB,sd

def trades_from(sig,H,lo,hi,N):
    out=[]; nxt=-1
    for t in np.where(sig)[0]:
        if t<lo or t>=hi or t<nxt: continue
        if t+1+H[t]>N-1: continue
        out.append(t); nxt=t+1+H[t]
    return np.array(out,int)

def baseline(vals,H,lo,hi,mask=None):
    # mean of per-bar values by H over bars in [lo,hi)
    v=pd.DataFrame({'v':vals[lo:hi],'H':H[lo:hi]})
    if mask is not None: v=v[mask[lo:hi]]
    return v.dropna().groupby('H').v.mean().to_dict()

def boot_p(x,blk,rng,n=NBOOT):
    ub=np.unique(blk); m=x.mean(); grp={b:x[blk==b] for b in ub}; cnt=0; means=[]
    for _ in range(n):
        pick=rng.choice(ub,len(ub)); s=np.concatenate([grp[b] for b in pick]); means.append(s.mean())
    means=np.array(means); return float(((means-m)>=m).mean()), np.percentile(means,[2.5,97.5]).tolist()

def tstat(x): return float(x.mean()/(x.std(ddof=1)/np.sqrt(len(x)))) if len(x)>2 else None

t0=time.time(); rng=np.random.default_rng(2026)
res={'stage':STAGE,'cost_base':COST}; store={}
for a in ASSETS:
    df=load4h(a); N=len(df); split=int(N*0.7); store[a]=dict(df=df,N=N,split=split)
    res.setdefault('data',{})[a]=dict(bars=N,start=str(df.index[0]),split=str(df.index[split]),end=str(df.index[-1]))
for W in WS:
    for a in ASSETS:
        st=store[a]; df=st['df']; N=st['N']; split=st['split']
        S,inter,dirn,H=signals(df.close.values,W)
        q=np.nanpercentile(S[:split],80); flag=inter&(S>=q)
        st[W]=dict(S=S,inter=inter,dirn=dirn,H=H,q=q,flag=flag)
        k=~np.isnan(S); edge=1-inter[k].mean()
        res.setdefault('diag',{}).setdefault(str(W),{})[a]=dict(q80=float(q),share_topbin_at_band_edge=float(edge),
            flag_share_train=float(flag[:split][k[:split]].mean()))
    print('signals W',W,round(time.time()-t0),'s',flush=True)

periods=['train'] if STAGE=='TRAIN' else ['train','hold']
for W in WS:
  for a in ASSETS:
    st=store[a]; s=st[W]; df=st['df']; N=st['N']; split=st['split']
    Hm=s['H'].copy()
    if STAGE=='TRAIN': Hm[split:]=0  # mask holdout returns
    for cst in [COST]+STRESS:
        rA,RB,sd=per_bar_returns(df,Hm,cst); s[('r',cst)]=(rA,RB,sd)
  for per in periods:
    for ver in ['A','B']:
      for cst in [COST]+STRESS:
        xs=[];blk=[];raws=[];ns={};bh=[];mom=[];Hs=[]
        for a in ASSETS:
            st=store[a]; s=st[W]; df=st['df']; N=st['N']; split=st['split']
            lo,hi=(W-1,split) if per=='train' else (split,N)
            rA,RB,sd=s[('r',cst)]; vals=rA if ver=='A' else RB
            sig=s['flag']&(s['dirn']>0)
            tr=trades_from(sig,s['H'],lo,hi,N); tr=tr[~np.isnan(vals[tr])]
            b=baseline(vals,s['H'],lo,hi)
            x=np.array([vals[t]-b[s['H'][t]] for t in tr]); xs.append(x); raws.append(vals[tr]); ns[a]=len(tr); Hs+=list(s['H'][tr])
            days=((df.index[tr+1]-pd.Timestamp('1970-01-01',tz='UTC')).total_seconds().values//86400//30).astype(int); blk.append(days)
            if ver=='A':
                c=df.close.values; trail=np.r_[np.full(50,np.nan),c[50:]/c[:-50]-1]
                mb=baseline(vals,s['H'],lo,hi,mask=trail>0); mom+= [mb.get(s['H'][t],np.nan) for t in tr]
                bh.append(float((df.open.values[hi-1]/df.open.values[lo]-1)*100))
            s[(per,ver,cst,'tr')]=tr; s[(per,ver,cst,'b')]=b
        x=np.concatenate(xs); raw=np.concatenate(raws); blk=np.concatenate(blk)
        key=f'W{W}_{per}_{ver}_cost{cst}'
        r=dict(n=int(len(x)),n_by_asset=ns,mean_net=float(raw.mean()) if len(x) else None,
               baseline_alwayslong_mean=float((raw-x).mean()) if len(x) else None,
               mean_excess=float(x.mean()) if len(x) else None,se_excess=float(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>2 else None,
               t_excess=tstat(x),hit=float((raw>0).mean()) if len(x) else None,H_median=float(np.median(Hs)) if Hs else None)
        if ver=='A' and len(x): r['momentum_baseline_mean']=float(np.nanmean(mom)); r['buyhold_by_asset_pct']=dict(zip(ASSETS,bh))
        if cst==COST and len(x)>2:
            r['p_boot'],r['boot_ci_mean_excess']=boot_p(x,blk,rng)
        res.setdefault('cells',{})[key]=r
  print('W',W,'done',round(time.time()-t0),'s',flush=True)
  json.dump(res,open(OUT+f'results_{STAGE}.json','w'),indent=1,default=float)

if STAGE=='FINAL':
    # Holm over 8 p_boot (holdout, base cost)
    keys=[f'W{W}_hold_{v}_cost{COST}' for W in WS for v in ['A','B']]
    ps=np.array([res['cells'][k].get('p_boot',1.0) for k in keys]); o=np.argsort(ps); m=len(ps); adj=np.empty(m); run=0
    for i,j in enumerate(o): run=max(run,(m-i)*ps[j]); adj[j]=min(1,run)
    for k,v in zip(keys,adj): res['cells'][k]['p_boot_holm']=float(v)
    # p_shift
    for W in WS:
      for ver in ['A','B']:
        k=f'W{W}_hold_{ver}_cost{COST}'; real=res['cells'][k]['mean_excess']; cnt=0; draws=[]
        for d in range(NSHIFT):
            xs=[]
            for a in ASSETS:
                st=store[a]; s=st[W]; N=st['N']; split=st['split']; rA,RB,sd=s[('r',COST)]; vals=rA if ver=='A' else RB
                b=s[('hold',ver,COST,'b')]; L=N-split; off=rng.integers(30,L-30)
                fl=s['flag'].copy(); fl[split:]=np.roll(s['flag'][split:],off)
                tr=trades_from(fl&(s['dirn']>0),s['H'],split,N,N); tr=tr[~np.isnan(vals[tr])]
                xs.append(np.array([vals[t]-b[s['H'][t]] for t in tr]))
            xx=np.concatenate(xs); draws.append(xx.mean() if len(xx) else np.nan)
        draws=np.array(draws); res['cells'][k]['p_shift']=float((1+np.nansum(draws>=real))/(1+np.isfinite(draws).sum())); res['cells'][k]['shift_mean']=float(np.nanmean(draws))
      print('shift W',W,round(time.time()-t0),'s',flush=True)
    json.dump(res,open(OUT+'results_FINAL.json','w'),indent=1,default=float)
    # surrogates, version A
    srng=np.random.default_rng(2026)
    surr={W:[] for W in WS}
    for i in range(NSURR):
        per_asset={}
        for a in ASSETS:
            st=store[a]; c=st['df'].close.values; N=st['N']; split=st['split']
            lr=np.diff(np.log(c)); F=np.fft.rfft(lr); ph=srng.uniform(0,2*np.pi,len(F)); ph[0]=0
            if len(lr)%2==0: ph[-1]=0
            ls=np.fft.irfft(np.abs(F)*np.exp(1j*(np.angle(F)*0+ph))*np.where(np.arange(len(F))==0,np.sign(F[0].real),1),n=len(lr))
            cs=c[0]*np.exp(np.r_[0,np.cumsum(ls)]); per_asset[a]=(cs,N,split)
        for W in WS:
            xs=[]
            for a in ASSETS:
                cs,N,split=per_asset[a]
                S,inter,dirn,H=signals(cs,W); q=np.nanpercentile(S[:split],80); fl=inter&(S>=q)
                rA=np.full(N,np.nan); ok=(np.arange(N)+H<N)&(H>0); idx=np.where(ok)[0]; rA[idx]=(cs[idx+H[idx]]/cs[idx]-1)*100-COST
                b=pd.DataFrame({'v':rA[split:],'H':H[split:]}).dropna().groupby('H').v.mean().to_dict()
                tr=trades_from(fl&(dirn>0),H,split,N,N); tr=tr[~np.isnan(rA[tr])]
                xs.append(np.array([rA[t]-b[H[t]] for t in tr]))
            xx=np.concatenate(xs); surr[W].append(float(xx.mean()) if len(xx) else np.nan)
        if i%10==9:
            print('surr',i+1,round(time.time()-t0),'s',flush=True); json.dump(surr,open(OUT+'surrogates_partial.json','w'))
    for W in WS:
        k=f'W{W}_hold_A_cost{COST}'; real=res['cells'][k]['mean_excess']; d=np.array(surr[W])
        res['cells'][k]['p_surr']=float((1+np.nansum(d>=real))/(1+np.isfinite(d).sum())); res['cells'][k]['surr_mean']=float(np.nanmean(d))
    # pass/fail
    for W in WS:
      for ver in ['A','B']:
        c=res['cells'][f'W{W}_hold_{ver}_cost{COST}']; s30=res['cells'][f'W{W}_hold_{ver}_cost0.3']
        ok=c['n']>=100 and c['p_boot_holm']<0.05 and c['p_shift']<0.05 and (ver=='B' or c['p_surr']<0.05) and c['mean_excess']>0 and s30['mean_excess']>0
        c['PASS']=bool(ok); c['pipeline_grade']=bool(ok and ver=='B' and (c['t_excess'] or 0)>3)
    json.dump(res,open(OUT+'results_FINAL.json','w'),indent=1,default=float)
print('total',round(time.time()-t0),'s')
