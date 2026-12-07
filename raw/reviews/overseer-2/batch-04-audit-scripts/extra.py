import numpy as np, sys, json
sys.path.insert(0,'.')
import phi_test as P
res=json.load(open("results.json"))
print("win rates",res["1d"]["hold"]["test4"]["win_rate"],res["1h"]["hold"]["test4"]["win_rate"])
# holdout across all X
for tf in ["1d","1h"]:
  for X in P.GRID[tf]:
    legs,pivs=P.prep(tf,X); Tg,Bg,ex=P.bounce_table(legs)
    m=np.array([g["hold"] for g in legs]); mt=~m
    r1,_=P.test1(Tg,Bg,ex,m,draws=1000); r4,_=P.test4(legs,m,draws=1000); r3=P.test3(pivs,"hold",draws=1000)
    print(tf,"X",X,"HOLD T1 fib %.3f null %.3f p %.3f touches %d | T3 p %.3f n %d| T4 n %d gross %.2f net %.2f plac %.2f p %.3f"%(r1["fib_rate"],r1["null_mean"],r1["p"],r1["touches"],r3["p"],r3["n_ratios"],r4["n_trades"],r4["gross_mean"],r4["net_mean_base_0.70pct"],r4["placebo_gross_mean"],r4["p_vs_placebo"]))
    # leakage: train legs whose scan window extends past cut
    if X==res[tf]["X_chosen"]:
      # approximate: train leg (ci<cut) whose path array end index > cut
      n=0;tot=0
      for g in legs:
        if not g["hold"]:
          tot+=1
      print("   train legs",tot)
# density matched T3 null on holdout (final X)
for tf in ["1d","1h"]:
  X=res[tf]["X_chosen"]; legs,pivs=P.prep(tf,X)
  rat=[]
  for pv in pivs:
    Pp=pv["piv"]
    for a,b,c in zip(Pp[:-2],Pp[1:-1],Pp[2:]):
      if c[3]>=pv["cut"]:
        d1=b[0]-a[0]; d2=c[0]-b[0]
        if d1>=3 and d2>=3: rat.append(d2/d1)
  rat=np.array(rat)
  def hit(ms): return np.mean(np.any(np.abs(rat[:,None]/np.array(ms)[None,:]-1)<=0.075,axis=1))
  obs=hit([0.618,1.0,1.618]); rng=np.random.default_rng(7)
  null=np.array([hit(rng.choice(rat,3)) for _ in range(2000)])
  print(tf,"T3 density-matched holdout obs %.3f null mean %.3f p %.3f n %d"%(obs,null.mean(),(1+(null>=obs).sum())/2001,len(rat)))
