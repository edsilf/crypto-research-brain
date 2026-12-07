"""Overseer-1 positive control: plant a Fibonacci-level reflection effect in synthetic hourly data,
then run the Researcher's own T1/T4 code (imported unchanged from phi_test.py)."""
import sys, numpy as np, pandas as pd
import phi_test as P
FIB=[0.382,0.5,0.618,0.786]
def synth(n,q,seed,sig=0.0045,X=0.03,wick=0.0005,mode='bounce',mu=0.004):
    r=np.random.default_rng(seed); z=r.standard_normal(n)*sig
    px=100.0; O=np.empty(n);H=np.empty(n);L=np.empty(n);C=np.empty(n)
    trend=0; hi=lo=px; hii=loi=0; lasthigh=None; lastlow=None; leg=None; run=None
    for t in range(n):
        o=px; zz=z[t]+(mu*run[0] if run else 0.0); c=o*np.exp(zz); lw=min(o,c)*(1-wick); hw=max(o,c)*(1+wick)
        if leg is not None and q>0:
            A,B,d,crossed=leg
            for k,lv in enumerate(FIB):
                if crossed[k]: continue
                Lv=B-lv*(B-A)
                if (d>0 and lw<=Lv) or (d<0 and hw>=Lv):
                    crossed[k]=True
                    if mode=='run':
                        if k==2 and r.random()<q: run=(1 if d>0 else -1,B,B-0.806*(B-A))
                        break
                    if r.random()<q:     # level holds: bar is reflected back toward B
                        if d>0: c=Lv*1.002; lw=Lv*(1-wick); hw=max(hw,c)
                        else:   c=Lv*0.998; hw=Lv*(1+wick); lw=min(lw,c)
                    break
        O[t],H[t],L[t],C[t]=o,hw,lw,c; px=c
        if run:
            dr,Bt,St=run
            if (dr>0 and (hw>=Bt or lw<=St)) or (dr<0 and (lw<=Bt or hw>=St)): run=None
        if t==0: hi=hw; lo=lw; continue
        if trend>=0:
            if hw>hi: hi=hw; hii=t
            if lw<=hi*(1-X) and hii<t:
                leg=(lastlow,hi,+1,[False]*4) if lastlow is not None else None
                lasthigh=hi; trend=-1; lo=lw; loi=t; continue
        if trend<=0:
            if lw<lo: lo=lw; loi=t
            if hw>=lo*(1+X) and loi<t:
                leg=(lasthigh,lo,-1,[False]*4) if lasthigh is not None else None
                lastlow=lo; trend=1; hi=hw; hii=t; continue
    return pd.DataFrame(dict(time=np.arange(n)*3600,open=O,high=H,low=L,close=C))

def run(q,seed,mode='bounce'):
    data={p:synth(60000,q,seed+i,mode=mode) for i,p in enumerate(P.PAIRS)}
    P.load=lambda pair,tf: data[pair].copy()
    legs,pivs=P.prep("1h",0.03); Tg,Bg,ex=P.bounce_table(legs)
    mask=np.array([g["hold"] for g in legs])
    r1,_=P.test1(Tg,Bg,ex,mask,draws=1000); r4,_=P.test4(legs,mask,draws=500)
    return dict(q=q,legs_hold=int(mask.sum()),T1_fib=round(r1["fib_rate"],4),T1_null=round(r1["null_mean"],4),T1_p95=round(r1["null_p95"],4),T1_p=round(r1["p"],4),
                T4_n=r4["n_trades"],T4_gross=round(r4["gross_mean"],3),T4_placebo=round(r4["placebo_gross_mean"],3),T4_p95=round(r4["placebo_p95"],3),T4_p=round(r4["p_vs_placebo"],4),
                T4_net_base=round(r4["net_mean_base_0.70pct"],3))
if __name__=="__main__":
    for q in [0.05,0.1,0.2]:
        print('RUNMODE',run(q,int(1000*q)+99,'run'),flush=True)
