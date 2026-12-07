import numpy as np, sys, json
sys.path.insert(0,'.')
import phi_test as P
res=json.load(open("results.json"))
for tf in ["1h","1d"]:
 X=res[tf]["X_chosen"]; legs,pivs=P.prep(tf,X)
 for per in ["train","hold"]:
  rat=[]
  for pv in pivs:
    Pp=pv["piv"]
    for a,b,c in zip(Pp[:-2],Pp[1:-1],Pp[2:]):
      if (c[3]>=pv["cut"])==(per=="hold"):
        d1=b[0]-a[0]; d2=c[0]-b[0]
        if d1>=3 and d2>=3: rat.append(d2/d1)
  rat=np.array(rat)
  def hit(ms): return np.mean(np.any(np.abs(rat[:,None]/np.array(ms)[None,:]-1)<=0.075,axis=1))
  rng=np.random.default_rng(7)
  for name,ms in [("0.618+1.618 only",[0.618,1.618]),("1.0 only",[1.0]),("all3",[0.618,1.0,1.618])]:
    obs=hit(ms); k=len(ms)
    null=np.array([hit(rng.choice(rat,k)) for _ in range(2000)])
    print(tf,per,name,"obs %.3f dens-null mean %.3f p %.3f n %d exact-1.0 share %.3f"%(obs,null.mean(),(1+(null>=obs).sum())/2001,len(rat),np.mean(rat==1.0)))
