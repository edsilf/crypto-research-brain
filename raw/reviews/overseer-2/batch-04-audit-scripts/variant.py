"""Batch 04 phi/Fibonacci crypto test. Pre-registered design: ../2026-12-03-phi-crypto-test.md section 1.
Run: python phi_test.py  (uses data/*.csv from fetch.py)"""
import numpy as np, pandas as pd, json, math, os
CLIP=int(os.environ.get("CLIP","1")); SB=int(os.environ.get("SB","1"))
from scipy import stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
rng=np.random.default_rng(20261203)
PAIRS=["BTC-USD","ETH-USD","SOL-USD"]
GRID={"1d":[0.10,0.15,0.20,0.25,0.30],"1h":[0.03,0.05,0.08]}
FIB=[0.382,0.5,0.618,0.786]; NONFIB=[0.33,0.45,0.55,0.70]
K=0.075; MAXSCAN=400; NDRAW=2000; TRAIN=0.70
COSTS={"zero":0.0,"base_0.70pct":0.70,"high_1.30pct":1.30}
RG=np.round(np.arange(0.30,0.9001,0.0025),4)  # level grid for placebo lookups

def load(pair,tf):
    d=pd.read_csv(f"data/{pair}_{tf}.csv").sort_values("time").reset_index(drop=True)
    d=d[(d.high>0)&(d.low>0)].reset_index(drop=True)
    # DEVIATION 1 (see write-up s.4): clip bad/flash-crash wicks. A wick more than 50% beyond the candle body
    # (low < 0.5*min(open,close) or high > 1.5*max(open,close)) is set to the body edge.
    bl=d[["open","close"]].min(axis=1); bh=d[["open","close"]].max(axis=1)
    badl=d.low<0.5*bl; badh=d.high>1.5*bh
    
    if CLIP: d.loc[badl,"low"]=bl[badl]; d.loc[badh,"high"]=bh[badh]
    d.attrs["clipped"]=int(badl.sum()+badh.sum())
    return d

def zigzag(h,l,X):
    """causal zigzag. returns list of pivots (idx_extreme, price, type(+1 top/-1 bottom), confirm_idx)"""
    piv=[]; n=len(h); trend=0; hi=h[0]; hii=0; lo=l[0]; loi=0
    for t in range(1,n):
        if trend>=0:
            if h[t]>hi: hi=h[t]; hii=t
            # DEVIATION 2: a reversal cannot be confirmed on the same bar that set the extreme (intrabar order unknown)
            if l[t]<=hi*(1-X) and (hii<t or not SB):
                piv.append((hii,hi,+1,t)); trend=-1; lo=l[t]; loi=t; continue
        if trend<=0:
            if l[t]<lo: lo=l[t]; loi=t
            if h[t]>=lo*(1+X) and (loi<t or not SB):
                piv.append((loi,lo,-1,t)); trend=1; hi=h[t]; hii=t; continue
    # clean: ensure alternation
    out=[]
    for p in piv:
        if out and out[-1][2]==p[2]:
            if (p[2]==1 and p[1]>out[-1][1]) or (p[2]==-1 and p[1]<out[-1][1]): out[-1]=p
        else: out.append(p)
    return out

def legs_from(piv):
    L=[]
    for a,b in zip(piv[:-1],piv[1:]):
        L.append(dict(ai=a[0],A=a[1],bi=b[0],B=b[1],dirn=b[2],ci=b[3]))  # dirn +1: up leg (A low -> B high)
    return L

def norm_paths(h,l,c,leg):
    """normalized retracement depth arrays from bar bi.. ; depth 0 at B, 1 at A."""
    D=leg["B"]-leg["A"]  # signed
    s=leg["bi"]; e=min(len(h),leg["ci"]+1+MAXSCAN+3*max(1,leg["bi"]-leg["ai"]))
    if D>0: deep=(leg["B"]-l[s:e])/D; shal=(leg["B"]-h[s:e])/D
    else:   deep=(leg["B"]-h[s:e])/D; shal=(leg["B"]-l[s:e])/D
    cl=(leg["B"]-c[s:e])/D
    return deep,shal,cl,leg["ci"]-s

def bounce_outcome(deep,shal,off,r):
    """returns (touched, bounced) for level r. off = index of confirm bar within arrays."""
    if deep[:off+1].max()>=r: return (0,0)  # already crossed by confirmation -> ineligible
    end=min(len(deep),off+1+MAXSCAN)
    dw=deep[off+1:end]; sw=shal[off+1:end]
    if len(dw)==0: return (0,0)
    newext=np.where(sw<0)[0]; tou=np.where(dw>=r)[0]
    if len(tou)==0: return (0,0)
    t0=tou[0]
    if len(newext) and newext[0]<t0: return (0,0)
    if newext.size and newext[0]==t0: return (0,0)
    d2=deep[off+1+t0+1:]; s2=shal[off+1+t0+1:]
    if len(d2)==0: return (0,0)
    up=np.where(s2<=r-K)[0]; dn=np.where(d2>=r+K)[0]
    fu=up[0] if len(up) else 10**9; fd=dn[0] if len(dn) else 10**9
    if fu==10**9 and fd==10**9: return (0,0)
    return (1, 1 if fu<fd else 0)

def trade_outcome(deep,shal,cl,off,r,rs,dur,B,A):
    """limit entry at r, stop at rs, target depth 0 (B), time stop 3*dur bars after entry. returns gross % or None"""
    if deep[:off+1].max()>=r: return None
    end=min(len(deep),off+1+MAXSCAN)
    dw=deep[off+1:end]; sw=shal[off+1:end]
    tou=np.where(dw>=r)[0]; newext=np.where(sw<0)[0]
    if len(tou)==0: return None
    t0=tou[0]
    if len(newext) and newext[0]<=t0: return None
    ei=off+1+t0
    D=B-A; L=B-r*D; up=D>0
    # same-bar stop check on entry bar
    if deep[ei]>=rs: exit_p=B-rs*D
    else:
        T=3*max(1,dur); d2=deep[ei+1:ei+1+T]; s2=shal[ei+1:ei+1+T]; c2=cl[ei+1:ei+1+T]
        if len(d2)==0: return None
        st=np.where(d2>=rs)[0]; tg=np.where(s2<=0)[0]
        fs=st[0] if len(st) else 10**9; ft=tg[0] if len(tg) else 10**9
        if fs==10**9 and ft==10**9:
            if len(d2)<T: return None  # data ended
            exit_p=B-c2[-1]*D
        elif fs<=ft: exit_p=B-rs*D
        else: exit_p=B
    return 100*((exit_p/L-1) if up else (L-exit_p)/L)

def prep(tf,X):
    """per asset: legs with paths, split flag"""
    out=[]
    for p in PAIRS:
        d=load(p,tf); h,l,c=d.high.values,d.low.values,d.close.values
        piv=zigzag(h,l,X); legs=legs_from(piv); cut=int(len(d)*TRAIN)
        for g in legs:
            deep,shal,cl,off=norm_paths(h,l,c,g)
            out.append(dict(pair=p,hold=g["ci"]>=cut,deep=deep,shal=shal,cl=cl,off=off,dur=g["bi"]-g["ai"],A=g["A"],B=g["B"],ci=g["ci"]))
        out_p=dict(pair=p,piv=piv,cut=cut,n=len(d))
        out.append(("PIV",out_p))
    legs=[o for o in out if isinstance(o,dict)]; pivs=[o[1] for o in out if isinstance(o,tuple)]
    return legs,pivs

def bounce_table(legs):
    """matrix legs x grid -> touched, bounced; plus exact fib & nonfib"""
    Tg=np.zeros((len(legs),len(RG)),int); Bg=np.zeros_like(Tg)
    ex={r:np.zeros((len(legs),2),int) for r in FIB+NONFIB}
    for i,g in enumerate(legs):
        for j,r in enumerate(RG): Tg[i,j],Bg[i,j]=bounce_outcome(g["deep"],g["shal"],g["off"],r)
        for r in ex: ex[r][i]=bounce_outcome(g["deep"],g["shal"],g["off"],r)
    return Tg,Bg,ex

def test1(Tg,Bg,ex,mask,draws=NDRAW):
    tf=sum(ex[r][mask,0].sum() for r in FIB); bf=sum(ex[r][mask,1].sum() for r in FIB)
    tn=sum(ex[r][mask,0].sum() for r in NONFIB); bn=sum(ex[r][mask,1].sum() for r in NONFIB)
    rate=bf/tf if tf else np.nan
    Tm=Tg[mask].sum(0); Bm=Bg[mask].sum(0)
    lo,hi=np.searchsorted(RG,0.33),np.searchsorted(RG,0.83)
    null=[]
    for _ in range(draws):
        js=rng.integers(lo,hi+1,4); t=Tm[js].sum(); null.append(Bm[js].sum()/t if t else np.nan)
    null=np.array(null); null=null[~np.isnan(null)]
    p=(1+(null>=rate).sum())/(1+len(null))
    per={r:(int(ex[r][mask,0].sum()),int(ex[r][mask,1].sum())) for r in FIB+NONFIB}
    return dict(touches=int(tf),bounces=int(bf),fib_rate=rate,nonfib_rate=(bn/tn if tn else np.nan),nonfib_touches=int(tn),
                null_mean=float(null.mean()),null_p95=float(np.percentile(null,95)),p=float(p),per_level=per),null

def test2(pivs,which):
    depths=[]
    for pv in pivs:
        P=pv["piv"]
        for a,b,c in zip(P[:-2],P[1:-1],P[2:]):
            hold=c[3]>=pv["cut"]
            if (which=="hold")!=hold: continue
            depths.append(abs(c[1]-b[1])/abs(b[1]-a[1]))
    depths=np.array(depths); mid=0; side=0; per={}
    for f in FIB:
        m=((depths>=f-0.02)&(depths<=f+0.02)).sum(); s=(((depths>=f-0.06)&(depths<f-0.02))|((depths>f+0.02)&(depths<=f+0.06))).sum()
        mid+=m; side+=s; per[f]=(int(m),int(s))
    n=mid+side; p=stats.binomtest(mid,n,1/3,alternative="greater").pvalue if n else np.nan
    return dict(n_retracements=len(depths),mid=int(mid),side=int(side),share=(mid/n if n else np.nan),expected=1/3,p=float(p),per_level=per),depths

def test3(pivs,which,draws=NDRAW):
    rat=[]
    for pv in pivs:
        P=pv["piv"]
        for a,b,c in zip(P[:-2],P[1:-1],P[2:]):
            hold=c[3]>=pv["cut"]
            if (which=="hold")!=hold: continue
            d1=b[0]-a[0]; d2=c[0]-b[0]
            if d1>=3 and d2>=3: rat.append(d2/d1)
    rat=np.array(rat)
    def hit(ms): return np.mean(np.any(np.abs(rat[:,None]/np.array(ms)[None,:]-1)<=0.075,axis=1))
    obs=hit([0.618,1.0,1.618])
    null=np.array([hit(np.exp(rng.uniform(np.log(0.4),np.log(2.6),3))) for _ in range(draws)])
    p=(1+(null>=obs).sum())/(1+draws)
    return dict(n_ratios=len(rat),hit_rate=float(obs),null_mean=float(null.mean()),null_p95=float(np.percentile(null,95)),p=float(p))

def test4(legs,mask,draws=NDRAW):
    idx=np.where(mask)[0]
    def run(r,rs):
        out=[]
        for i in idx:
            g=legs[i]; v=trade_outcome(g["deep"],g["shal"],g["cl"],g["off"],r,rs,g["dur"],g["B"],g["A"])
            out.append(v)
        return out
    fib=run(0.618,0.806); fibv=np.array([v for v in fib if v is not None])
    res=dict(n_trades=len(fibv),gross_mean=float(fibv.mean()) if len(fibv) else np.nan,
             win_rate=float((fibv>0).mean()) if len(fibv) else np.nan)
    for nm,cst in COSTS.items():
        net=fibv-cst; res[f"net_mean_{nm}"]=float(net.mean()) if len(net) else np.nan
        res[f"t_p_vs0_{nm}"]=float(stats.ttest_1samp(net,0,alternative="greater").pvalue) if len(net)>2 else np.nan
    for r,rs in [(0.55,0.738),(0.70,0.888)]:
        v=np.array([x for x in run(r,rs) if x is not None]); res[f"nonfib_{r}_n"]=len(v); res[f"nonfib_{r}_gross_mean"]=float(v.mean()) if len(v) else np.nan
    # placebo grid precompute
    rg=RG[(RG>=0.45)&(RG<=0.75)]
    M=np.full((len(idx),len(rg)),np.nan)
    for j,r in enumerate(rg):
        for k,v in enumerate(run(r,r+0.188)):
            if v is not None: M[k,j]=v
    null=[]
    for _ in range(draws):
        js=rng.integers(0,len(rg),len(idx)); vals=M[np.arange(len(idx)),js]; vals=vals[~np.isnan(vals)]
        null.append(vals.mean() if len(vals) else np.nan)
    null=np.array(null); null=null[~np.isnan(null)]
    res["placebo_gross_mean"]=float(null.mean()); res["placebo_p95"]=float(np.percentile(null,95))
    res["p_vs_placebo"]=float((1+(null>=res["gross_mean"]).sum())/(1+len(null)))  # costs identical per trade -> same p net
    res["profile"]={float(r):float(np.nanmean(M[:,j])) for j,r in enumerate(rg)}
    return res,null

def holm(ps):
    ks=sorted(ps,key=lambda k:ps[k]); m=len(ks); adj={}; run=0
    for i,k in enumerate(ks):
        run=max(run,min(1,(m-i)*ps[k])); adj[k]=run
    return adj

if __name__=="__main__":
    R={}; holdp={}; trainsign={}
    for tf in ["1d","1h"]:
        # ---- choose X on TRAIN only
        sel={}
        cache={}
        for X in GRID[tf]:
            legs,pivs=prep(tf,X); Tg,Bg,ex=bounce_table(legs)
            mask=np.array([not g["hold"] for g in legs])
            r1,_=test1(Tg,Bg,ex,mask,draws=500)
            sel[X]=r1["fib_rate"]-r1["null_mean"]; cache[X]=(legs,pivs,Tg,Bg,ex)
            print(tf,"X",X,"train legs",int(mask.sum()),"fib-null",round(sel[X],4),flush=True)
        X=max(sel,key=sel.get); legs,pivs,Tg,Bg,ex=cache[X]
        R[tf]=dict(X_chosen=X,train_selection=sel)
        for per in ["train","hold"]:
            mask=np.array([g["hold"]==(per=="hold") for g in legs])
            r1,n1=test1(Tg,Bg,ex,mask); r2,dep=test2(pivs,per); r3=test3(pivs,per); r4,n4=test4(legs,mask)
            # per-asset secondary
            pa={}
            for p in PAIRS:
                m=mask&np.array([g["pair"]==p for g in legs])
                a1,_=test1(Tg,Bg,ex,m,draws=1000); a4,_=test4(legs,m,draws=500)
                pa[p]=dict(t1_fib_rate=a1["fib_rate"],t1_touches=a1["touches"],t1_null_mean=a1["null_mean"],t1_p=a1["p"],
                           t4_n=a4["n_trades"],t4_gross=a4["gross_mean"],t4_net_base=a4["net_mean_base_0.70pct"],t4_placebo=a4["placebo_gross_mean"],t4_p=a4["p_vs_placebo"])
            r4p={k:v for k,v in r4.items() if k!="profile"}
            R[tf][per]=dict(test1=r1,test2=r2,test3=r3,test4=r4p,per_asset=pa,t4_profile=r4["profile"])
            if per=="hold":
                holdp.update({f"{tf}_T1":r1["p"],f"{tf}_T2":r2["p"],f"{tf}_T3":r3["p"],f"{tf}_T4":r4["p_vs_placebo"]})
                # charts
                fig,ax=plt.subplots(1,3,figsize=(16,4.2))
                ax[0].hist(n1,bins=40,color="#999"); ax[0].axvline(r1["fib_rate"],color="goldenrod",lw=3,label=f"Fib {r1['fib_rate']:.3f}")
                ax[0].axvline(r1["nonfib_rate"],color="steelblue",ls="--",label=f"0.33/.45/.55/.70 {r1['nonfib_rate']:.3f}")
                ax[0].set_title(f"{tf} HOLDOUT T1 bounce rate vs 2000 random level sets (p={r1['p']:.3f})",fontsize=9); ax[0].legend(fontsize=8)
                ax[1].hist(dep[(dep>0.15)&(dep<1.0)],bins=np.arange(0.15,1.0,0.01),color="#999")
                for f in FIB: ax[1].axvline(f,color="goldenrod")
                ax[1].set_title(f"{tf} HOLDOUT retracement depths (n={len(dep)}), gold=Fib",fontsize=9)
                prof=r4["profile"]; ax[2].plot(list(prof.keys()),list(prof.values()),color="#555",label="gross mean/trade by entry level")
                ax[2].axvline(0.618,color="goldenrod"); ax[2].axhline(COSTS["base_0.70pct"],color="red",ls=":",label="base cost 0.70%")
                ax[2].set_title(f"{tf} HOLDOUT T4 rule: Fib 0.618 gross {r4['gross_mean']:.2f}% (n={r4['n_trades']}) p={r4['p_vs_placebo']:.3f}",fontsize=9); ax[2].legend(fontsize=8)
                plt.tight_layout(); plt.savefig(f"chart_holdout_{tf}.png",dpi=110); plt.close()
            else:
                trainsign.update({f"{tf}_T1":r1["fib_rate"]-r1["null_mean"],f"{tf}_T4":r4["gross_mean"]-r4["placebo_gross_mean"]})
    R["holm_adjusted_holdout"]=holm(holdp); R["raw_holdout_p"]=holdp; R["train_sign"]=trainsign
    json.dump(R,open("results.json","w"),indent=1,default=lambda o: o.item() if hasattr(o,"item") else str(o))
    rows=[]
    for tf in ["1d","1h"]:
        for per in ["train","hold"]:
            x=R[tf][per]
            rows.append(dict(tf=tf,period=per,X=R[tf]["X_chosen"],
              t1_touches=x["test1"]["touches"],t1_fib_rate=x["test1"]["fib_rate"],t1_nonfib_fixed_rate=x["test1"]["nonfib_rate"],t1_null_mean=x["test1"]["null_mean"],t1_p=x["test1"]["p"],
              t2_n=x["test2"]["n_retracements"],t2_share_at_fib=x["test2"]["share"],t2_p=x["test2"]["p"],
              t3_n=x["test3"]["n_ratios"],t3_hit=x["test3"]["hit_rate"],t3_null=x["test3"]["null_mean"],t3_p=x["test3"]["p"],
              t4_n=x["test4"]["n_trades"],t4_gross=x["test4"]["gross_mean"],t4_net_base=x["test4"]["net_mean_base_0.70pct"],t4_net_high=x["test4"]["net_mean_high_1.30pct"],
              t4_placebo_gross=x["test4"]["placebo_gross_mean"],t4_p_vs_placebo=x["test4"]["p_vs_placebo"],t4_p_net_base_gt0=x["test4"]["t_p_vs0_base_0.70pct"],
              t4_nonfib055=x["test4"]["nonfib_0.55_gross_mean"],t4_nonfib070=x["test4"]["nonfib_0.7_gross_mean"]))
    pd.DataFrame(rows).to_csv("results_summary.csv",index=False)
    pa=[]
    for tf in ["1d","1h"]:
        for per in ["train","hold"]:
            for p,v in R[tf][per]["per_asset"].items(): pa.append(dict(tf=tf,period=per,pair=p,**v))
    pd.DataFrame(pa).to_csv("results_per_asset.csv",index=False)
    print(pd.DataFrame(rows).T.to_string()); print("HOLM",R["holm_adjusted_holdout"]); print("TRAIN SIGN",trainsign)
