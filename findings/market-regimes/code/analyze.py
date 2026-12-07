#!/usr/bin/env python3
"""Regime tables + charts from tables/trades_labeled.parquet (read-only on backtests/)."""
import pandas as pd, numpy as np, glob, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
BR="<brain-root>"; D=BR+"/findings/market-regimes"; CH=D+"/charts"; TB=D+"/tables"
T=pd.read_parquet(TB+"/trades_labeled.parquet"); REG=pd.read_pickle(TB+"/regimes.pkl")
RG=["Rising","Sideways","Falling"]; ERAS=["2017 bull","2018 bear","2019-20 chop","2020-21 bull","2022 bear","2023-24 recovery","2025-26"]
COL={"Rising":"#2e7d32","Sideways":"#f9a825","Falling":"#c62828"}
MIN=30
def stats(g):
    gp=g.gross.sum() and (g.gross*g.f).sum()
    c=(g.cost*g.f).sum(); gs=(g.gross*g.f).sum()
    return pd.Series(dict(trades=len(g), gross_mean=g.gross.mean()*100, net_mean=g.net.mean()*100, bus_mean=g.bus.mean()*100,
        zero_fee_mean=g.gross.mean()*100, win_rate=(g.net>0).mean()*100, gross_win=(g.gross>0).mean()*100,
        total_gross=gs*100, total_net=(g.net*g.f).sum()*100, total_bus=(g.bus*g.f).sum()*100,
        fee_share=(c/gs*100) if gs>0 else np.nan, fees_total=c*100))
def table(key):
    t=T[T[key].isin(RG if key=="regime" else ERAS)]
    s=t.groupby(["family","strategy",key]).apply(stats).reset_index()
    s["note"]=np.where(s.trades<MIN,"too few to judge","")
    return s
SR=table("regime"); SE=table("era"); SA=T.groupby(["family","strategy"]).apply(stats).reset_index()
SR.round(3).to_csv(TB+"/by_regime.csv",index=False); SE.round(3).to_csv(TB+"/by_era.csv",index=False); SA.round(3).to_csv(TB+"/overall.csv",index=False)
# ---------------- buy-and-hold by regime (each coin's own daily return on days with each label)
bh=[]
for c,r in REG.items():
    r=r[(r.index>="2017-01-01")&r.ret.notna()]
    for lab in RG:
        x=r[r.label==lab].ret
        if len(x): bh.append(dict(coin=c,regime=lab,days=len(x),mean_daily=x.mean()*100,compounded=(np.prod(1+x)-1)*100,per_90d=((1+x.mean())**90-1)*100))
BH=pd.DataFrame(bh); BH.round(3).to_csv(TB+"/buyhold_by_regime.csv",index=False)
allc=BH.groupby("regime").apply(lambda g:pd.Series(dict(days=g.days.sum(),mean_daily=np.average(g.mean_daily,weights=g.days)))).reindex(RG)
allc["per_90d"]=((1+allc.mean_daily/100)**90-1)*100; allc.round(3).to_csv(TB+"/buyhold_allcoins_by_regime.csv")
# ---------------- DCA controls by regime (USD change on $1,000 program, ten-year files)
dca=[]
for sch in ["M1","M2","B1","C3"]:
    for c in ["BTC","ETH","SOL"]:
        fp=f"{BR}/backtests/lookback-2026/ten-year/dca/outputs/{sch}_{c}_ten_year_pf_daily.csv"
        if not os.path.exists(fp): continue
        e=pd.read_csv(fp); e["day"]=pd.to_datetime(e.day_end_mst.str[:10])
        e["chg"]=e.equity_usd.diff(); e["prev"]=e.equity_usd.shift()
        e["label"]=e.day.map(REG[c].label).fillna("Unlabeled")
        for lab in RG:
            x=e[e.label==lab]
            dca.append(dict(schedule=sch,coin=c,regime=lab,days=len(x),usd_change=x.chg.sum(),mean_daily_pct=(x.chg/x.prev).mean()*100))
DCA=pd.DataFrame(dca); DCA.round(3).to_csv(TB+"/dca_by_regime.csv",index=False)
# ======================= charts
plt.rcParams.update({"figure.dpi":110,"font.size":10})
def save(n): plt.tight_layout(); plt.savefig(CH+"/"+n,dpi=110); plt.close()
# (a) timeline
b=REG["BTC"]; b=b[b.index>="2017-01-01"]
fig,ax=plt.subplots(figsize=(14,5.5)); ax.plot(b.index,b.close,color="k",lw=1); ax.set_yscale("log")
lab=b.label.values; idx=b.index
start=0
for i in range(1,len(lab)+1):
    if i==len(lab) or lab[i]!=lab[start]:
        if lab[start] in COL: ax.axvspan(idx[start],idx[i-1]+pd.Timedelta(days=1),color=COL[lab[start]],alpha=.22,lw=0)
        start=i
for nm,d0 in [("2017 bull","2017-01-01"),("2018 bear","2017-12-18"),("2019-20 chop","2018-12-16"),("2020-21 bull","2020-10-01"),("2022 bear","2021-11-11"),("2023-24 recovery","2022-11-22"),("2025-26","2025-01-01")]:
    ax.axvline(pd.Timestamp(d0),color="#555",ls="--",lw=.8); ax.text(pd.Timestamp(d0)+pd.Timedelta(days=10),b.close.max()*.8,nm,fontsize=8,rotation=90,va="top")
share=b.label.value_counts(normalize=True)*100
ax.legend(handles=[Patch(color=COL[k],alpha=.4,label=f"{k} ({share.get(k,0):.0f}% of days)") for k in RG],loc="lower right")
ax.set_title("Bitcoin price with market mood shading (trailing 90-day change: up >15% / within ±15% / down >15%)")
ax.set_ylabel("BTC price, USD (log scale)"); save("01_regime_timeline_btc.png")
# (b) family bars
fams=list(SR.family.unique())
for k,fam in enumerate(fams,start=2):
    s=SR[SR.family==fam]; strs=sorted(s.strategy.unique())
    fig,axs=plt.subplots(1,3,figsize=(15,max(3,.45*len(strs)+1.5)),sharey=True)
    for ax,rg in zip(axs,RG):
        x=s[s.regime==rg].set_index("strategy").reindex(strs); y=np.arange(len(strs))
        ax.barh(y+.2,x.gross_mean,.4,color="#90caf9",label="before fees"); ax.barh(y-.2,x.net_mean,.4,color="#1565c0",label="after Kraken fees")
        for yi,(n,gm) in enumerate(zip(x.trades.fillna(0),x.gross_mean.fillna(0))):
            ax.text(0.98,yi,f"n={int(n)}"+(" (too few)" if n<MIN else ""),transform=ax.get_yaxis_transform(),ha="right",va="center",fontsize=7,color="#555")
        ax.axvline(0,color="k",lw=.8); ax.set_title(f"{rg} market",color=COL[rg],fontweight="bold"); ax.set_xlabel("average return per trade, %")
    axs[0].set_yticks(np.arange(len(strs))); axs[0].set_yticklabels(strs); axs[0].legend(loc="lower left",fontsize=8)
    fig.suptitle(f"{fam}: average result per trade, before vs after fees, by market mood")
    save(f"{k:02d}_bars_{fam.split()[0].lower().replace('/','-')}.png")
n=2+len(fams)
# (c) heatmaps
def heat(df,key,cols,val,title,fn):
    keep=SA[SA.trades>=MIN].strategy; df=df[df.strategy.isin(keep)]
    p=df.pivot_table(index="strategy",columns=key,values=val).reindex(columns=cols)
    nn=df.pivot_table(index="strategy",columns=key,values="trades").reindex(columns=cols)
    p=p.loc[p.mean(axis=1).sort_values(ascending=False).index]; nn=nn.reindex(p.index)
    fig,ax=plt.subplots(figsize=(2+1.3*len(cols),.32*len(p)+2))
    v=np.nanpercentile(np.abs(p.values),95); im=ax.imshow(np.clip(p.values,-v,v),cmap="RdYlGn",vmin=-v,vmax=v,aspect="auto")
    for i in range(p.shape[0]):
        for j in range(p.shape[1]):
            val_=p.values[i,j]; cnt=nn.values[i,j]
            if np.isnan(val_): continue
            ax.text(j,i,f"{val_:+.2f}"+("*" if cnt<MIN else ""),ha="center",va="center",fontsize=7,color="#333" if cnt>=MIN else "#888")
    ax.set_xticks(range(len(cols))); ax.set_xticklabels(cols,rotation=20); ax.set_yticks(range(len(p))); ax.set_yticklabels(p.index,fontsize=8)
    plt.colorbar(im,ax=ax,shrink=.5,label="avg % per trade"); ax.set_title(title+"\n(* = under 30 trades, too few to judge)")
    save(fn)
heat(SR,"regime",RG,"net_mean","Average % per trade AFTER Kraken fees, by market mood",f"{n:02d}_heatmap_net_by_mood.png"); n+=1
heat(SR,"regime",RG,"gross_mean","Average % per trade BEFORE fees, by market mood",f"{n:02d}_heatmap_gross_by_mood.png"); n+=1
heat(SE,"era",ERAS,"gross_mean","Average % per trade BEFORE fees, by calendar era",f"{n:02d}_heatmap_gross_by_era.png"); n+=1
# (d) fee drag
a=SA[SA.trades>=MIN].sort_values("gross_mean"); y=np.arange(len(a))
fig,ax=plt.subplots(figsize=(11,.3*len(a)+2))
ax.barh(y,a.gross_mean,color="#90caf9",label="before fees (= zero fees)"); ax.scatter(a.bus_mean,y,color="#ef6c00",zorder=3,s=18,label="with ~0.10% round trip (Binance.US-like)")
ax.scatter(a.net_mean,y,color="#b71c1c",zorder=3,s=18,marker="x",label="after Kraken fees (~1.6% round trip)")
ax.axvline(0,color="k",lw=.8); ax.set_yticks(y); ax.set_yticklabels([f"{s} (n={t:.0f})" for s,t in zip(a.strategy,a.trades)],fontsize=8)
ax.set_xlabel("average return per trade, %"); ax.set_xlim(max(-8,a.net_mean.min()-.5),min(8,a.gross_mean.max()+.5))
ax.set_title("Fee drag: the same trades before fees, at a low fee, and at Kraken's fee (all market moods together)"); ax.legend(loc="lower right",fontsize=8)
save(f"{n:02d}_fee_drag_all_strategies.png"); n+=1
# where the money went: sized account books only (Dec 3 screens are unsized, 1 unit per trade, left out here)
Sz=T[(T.f<1)&T.regime.isin(RG)]
f2=Sz.groupby(["family","regime"]).apply(lambda g:(g.gross*g.f).sum()*100).unstack().reindex(columns=RG)
f2["Fees paid"]=-Sz.groupby("family").apply(lambda g:(g.cost*g.f).sum()*100)
f2["After fees (total)"]=Sz.groupby("family").apply(lambda g:(g.net*g.f).sum()*100)
f2.round(1).to_csv(TB+"/where_money_went_by_family.csv")
fig,ax=plt.subplots(figsize=(13,5.5)); x=np.arange(len(f2)); w=.16
cols=[COL["Rising"],COL["Sideways"],COL["Falling"],"#9e9e9e","#1565c0"]
labs=["Market result in Rising stretches (before fees)","...in Sideways stretches (before fees)","...in Falling stretches (before fees)","Fees paid","After fees, all moods"]
for k,(c,col) in enumerate(zip(f2.columns,cols)):
    ax.bar(x+(k-2)*w,f2[c],w,color=col,label=labs[k])
ax.set_xticks(x); ax.set_xticklabels([t.replace(" (","\n(") for t in f2.index],fontsize=9); ax.axhline(0,color="k",lw=.8)
ax.set_ylabel("account %, trades added up (simple sum)"); ax.legend(fontsize=8,loc="lower left")
ax.set_title("Did the losses come from falling markets or from fees? Before fees, each mood was small or positive; fees were the big bar")
save(f"{n:02d}_fees_vs_market_by_family.png"); n+=1
# (e) equity curves: sized account books only, compounded, best few per mood vs BTC buy-and-hold on the same days
for rg in RG:
    s=SR[(SR.regime==rg)&(SR.trades>=MIN)&SR.strategy.isin(Sz.strategy.unique())].sort_values("gross_mean",ascending=False).head(4)
    fig,ax=plt.subplots(figsize=(12,5))
    for st in s.strategy:
        t=T[(T.strategy==st)&(T.regime==rg)].sort_values("ts")
        l,=ax.plot(t.ts,1000*np.cumprod(1+t.net*t.f),lw=1.5,label=f"{st}: after Kraken fees (n={len(t)})")
        ax.plot(t.ts,1000*np.cumprod(1+t.gross*t.f),lw=1,ls=":",color=l.get_color())
    bb=REG["BTC"]; bb=bb[(bb.index>="2017-01-01")&(bb.label==rg)].ret.fillna(0)
    ax.plot(bb.index.tz_localize("UTC"),1000*np.cumprod(1+bb),color="k",lw=1.6,label="BTC buy-and-hold, only on these days")
    ax.set_yscale("log"); ax.axhline(1000,color="#999",lw=.6)
    ax.set_title(f"{rg} stretches only: $1,000 in the strongest-before-fees strategies (solid = after fees, dotted = before fees)\nvs holding BTC on the same kind of days")
    ax.set_ylabel("account value, USD (log scale)"); ax.legend(fontsize=8,loc="upper left"); save(f"{n:02d}_equity_best_{rg.lower()}.png"); n+=1
# buy-and-hold and DCA by regime
bc=BH[BH.coin.isin(["BTC","ETH","SOL"])].pivot(index="coin",columns="regime",values="per_90d").reindex(columns=RG)
bc.loc["All 27 coins (avg)"]=allc.per_90d
fig,axs=plt.subplots(1,2,figsize=(14,4.8))
bc.plot.bar(ax=axs[0],color=[COL[r] for r in RG]); axs[0].set_ylabel("typical 90-day move while in that mood, %"); axs[0].set_title("Buy-and-hold: what the coin itself did, by mood"); axs[0].tick_params(axis="x",rotation=0); axs[0].axhline(0,color="k",lw=.6)
dd=DCA[DCA.coin.isin(["BTC","ETH"])].pivot_table(index=["schedule","coin"],columns="regime",values="usd_change").reindex(columns=RG)
dd.index=[f"{a} {b}" for a,b in dd.index]; dd.plot.bar(ax=axs[1],color=[COL[r] for r in RG]); axs[1].set_yscale("symlog",linthresh=100)
axs[1].set_title("Recurring buys / lump sum ($1,000 program): dollars gained or lost in each mood"); axs[1].set_ylabel("USD (symlog)"); axs[1].tick_params(axis="x",rotation=30); axs[1].axhline(0,color="k",lw=.6)
save(f"{n:02d}_buyhold_and_dca_by_mood.png"); n+=1
print("charts", len(glob.glob(CH+"/*.png")))
