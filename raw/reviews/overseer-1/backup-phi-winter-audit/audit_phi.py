import numpy as np, pandas as pd
exec(open('phi_v2.py').read().split("out={}")[0])
allv=[]
for a in ['BTC-USD','ETH-USD','SOL-USD']:
    R,q=run(a)
    df=pd.read_csv(DATA+f'{a}_1d.csv').sort_values('time').reset_index(drop=True); lc=np.log(df.close.values)
    R['ratio2']=[peaks_ratio(lc[t-W+1:t+1]) for t in R.t]; R['asset']=a; allv.append(R)
V=pd.concat(allv).dropna(subset=['fut','ratio2']); V['hit']=(V.dir*V.fut)>0
targets=[x for x in np.linspace(1.30,2.00,50) if not (1.57<=x<=1.67)]
for per in ['train','hold']:
    v=V[V.train==(per=='train')]
    print(per,'days with ratio2 defined',len(v),'base hit',round(v.hit.mean(),3))
    m=abs(v.ratio2-PHI)/PHI<=0.03
    print(' phi n',m.sum(),'hit',round(v.hit[m].mean(),3),'by asset',v[m].groupby('asset').hit.agg(['count','mean']).round(3).to_dict())
    # effective independent blocks: 50-day blocks per asset
    blk=(v[m].t//50).astype(str)+v[m].asset
    print(' phi distinct 50d blocks',blk.nunique())
    rows=[]
    for x in targets:
        mm=abs(v.ratio2-x)/x<=0.03
        if mm.sum()>0: rows.append((round(x,3),int(mm.sum()),v.hit[mm].mean(), bool(x*1.03>PHI*0.97 and x*0.97<PHI*1.03)))
    P=pd.DataFrame(rows,columns=['t','n','hit','overlaps_phi_window'])
    print(' placebo n range',P.n.min(),P.n.max(),'overlapping-phi-window targets',int(P.overlaps_phi_window.sum()))
    h=v.hit[m].mean()
    near=P[(P.n>=0.7*m.sum())&(P.n<=1.3*m.sum())]
    print(' density-matched (n within 30%) placebos',len(near),'share>=phi',round((near.hit>=h).mean(),3) if len(near) else None,'mean',round(near.hit.mean(),3) if len(near) else None)
    nov=P[~P.overlaps_phi_window]; print(' non-overlapping placebos',len(nov),'share>=phi',round((nov.hit>=h).mean(),3))
    # SE of hit rate under independence vs blocks
    print(' SE hit if indep',round(np.sqrt(.25/m.sum()),3),'if ~blocks',round(np.sqrt(.25/blk.nunique()),3))
    print(' correlation n vs hit across placebos',round(np.corrcoef(P.n,P.hit)[0,1],2))
