import numpy as np, pandas as pd, json
exec(open('pilot.py').read().split("allR={}")[0])
def peaks_ratio(x):
    d,F0,freqs,per,top,S,p=spectrum(x)
    idx=np.where((per>=PMIN)&(per<=PMAX))[0]
    lp=np.log(p+1e-30)
    loc=[k for k in idx if 0<k<len(p)-1 and p[k]>=p[k-1] and p[k]>=p[k+1]]
    loc=sorted(loc,key=lambda k:-p[k])
    if len(loc)<2: return np.nan
    k1=loc[0]; k2=next((k for k in loc[1:] if abs(k-k1)>1),None)
    if k2 is None: return np.nan
    def interp(k):
        a,b,c=lp[k-1],lp[k],lp[k+1]; den=a-2*b+c
        return k+(0.5*(a-c)/den if den!=0 else 0)
    f1,f2=interp(k1),interp(k2); r=f1/f2 if f1>f2 else f2/f1
    return r
out={}
allv=[]
for a in ['BTC-USD','ETH-USD','SOL-USD']:
    R,q=run(a)
    df=pd.read_csv(DATA+f'{a}_1d.csv').sort_values('time').reset_index(drop=True); lc=np.log(df.close.values)
    R['ratio2']=[peaks_ratio(lc[t-W+1:t+1]) for t in R.t]
    R['asset']=a; allv.append(R)
V=pd.concat(allv).dropna(subset=['fut','ratio2'])
V['hit']=(V.dir*V.fut)>0
def hr(target,per):
    v=V[V.train==(per=='train')]; m=abs(v.ratio2-target)/target<=0.03
    return v.hit[m].mean(), int(m.sum())
targets=[x for x in np.linspace(1.30,2.00,50) if not (1.57<=x<=1.67)]
for per in ['train','hold']:
    h,n=hr(PHI,per); pl=[hr(x,per) for x in targets]; plh=np.array([a for a,b in pl if b>0]); pn=[b for a,b in pl]
    out[per]=dict(phi_hit=float(h),phi_n_days=n,placebo_mean_hit=float(np.nanmean(plh)),placebo_median_n=float(np.median(pn)),
                  n_targets=len(plh),share_placebo_ge_phi=float((plh>=h).mean()),
                  base_hit_all_days=float(V[V.train==(per=='train')].hit.mean()))
    # share of days near phi vs placebo (is phi spacing over-represented?)
    v=V[V.train==(per=='train')]
    out[per]['frac_days_near_phi']=float((abs(v.ratio2-PHI)/PHI<=0.03).mean())
    out[per]['frac_days_near_placebo_mean']=float(np.mean([(abs(v.ratio2-x)/x<=0.03).mean() for x in targets]))
json.dump(out,open('results_phi_v2.json','w'),indent=1)
print(json.dumps(out,indent=1))
