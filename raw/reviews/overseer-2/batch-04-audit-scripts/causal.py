import numpy as np, sys
sys.path.insert(0,'.')
import phi_test as P
rng=np.random.default_rng(1)
bad=0; checked=0
for tf,Xs in P.GRID.items():
  for pair in P.PAIRS:
    d=P.load(pair,tf); h,l=d.high.values,d.low.values
    for X in Xs:
      full=P.zigzag(h,l,X)
      for _ in range(25):
        t0=int(rng.integers(50,len(h)))
        pre=P.zigzag(h[:t0],l[:t0],X)
        f=[p for p in full if p[3]<t0]
        # last pivot in prefix may be pending merge; compare all
        checked+=1
        if f!=pre: bad+=1; print("MISMATCH",tf,pair,X,t0,len(f),len(pre))
print("checked",checked,"mismatch",bad)
# zero-duration legs and leg stats
for tf,X in [("1d",0.2),("1h",0.03)]:
  for pair in P.PAIRS:
    d=P.load(pair,tf); piv=P.zigzag(d.high.values,d.low.values,X)
    dur=[b[0]-a[0] for a,b in zip(piv[:-1],piv[1:])]
    lag=[p[3]-p[0] for p in piv]
    sz=[abs(b[1]/a[1]-1) for a,b in zip(piv[:-1],piv[1:])]
    print(tf,pair,X,"pivots",len(piv),"min dur",min(dur),"median confirm lag",np.median(lag),"median leg size %",round(100*np.median(sz),2))
