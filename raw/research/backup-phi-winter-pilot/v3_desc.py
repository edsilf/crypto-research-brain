# DESCRIPTIVE ONLY, not a test. Re-derives the v3 holdout trades (results_FINAL.json stores no per-trade lists)
# using the exact function definitions from v3.py (lines before the main block are exec'd unchanged),
# then reports: worst trade, max loss, 0.5%-risk position size for version B (PREREG_v3 "size is reported"),
# and the long-short version of A (PREREG_v3 "reported baseline ... descriptive"). No p-values, no Holm family.
# Checks first that the re-derived long-only cells reproduce results_FINAL.json n/mean_net/mean_excess exactly.
import sys, json, numpy as np, pandas as pd, csv, os
src=open('v3.py').read(); head=src.split('t0=time.time(); rng=')[0]
sys.argv=['v3.py','FINAL']; exec(head)
OUTD='v3_desc_out/'; os.makedirs(OUTD,exist_ok=True)
FIN=json.load(open('v3_out/results_FINAL.json'))
PER_ASSET={'BTC-USD':0.14,'ETH-USD':0.14,'SOL-USD':0.18}
COSTS=[COST,'per_asset',0.70,1.40]; RISK=0.005
store={}
for a in ASSETS:
    df=load4h(a); N=len(df); store[a]=dict(df=df,N=N,split=int(N*0.7))
def cst_of(c,a): return PER_ASSET[a] if c=='per_asset' else c
res={'label':'DESCRIPTIVE ONLY - not a test; no p-values; holdout already used by the single FINAL run','prereg':'PREREG_v3_2026-12-03.md sha256 f628dbc3...','risk_per_trade':RISK,'costs':[str(c) for c in COSTS],'repro_check':{},'cells':{}}
rows=[]
for W in WS:
    for a in ASSETS:
        st=store[a]; df=st['df']; S,inter,dirn,H=signals(df.close.values,W)
        q=np.nanpercentile(S[:st['split']],80); st[W]=dict(flag=inter&(S>=q),dirn=dirn,H=H)
        for c in COSTS:
            st[W][c]=per_bar_returns(df,H,cst_of(c,a))
    for c in COSTS:
        cell={}
        # ---- long-only A and B (as frozen), trade lists
        for ver in ['A','B']:
            xs=[];raws=[];sizes=[];ents=[];exits=[];assets=[]
            for a in ASSETS:
                st=store[a]; s=st[W]; df=st['df']; N=st['N']; lo,hi=st['split'],N
                rA,RB,sd=s[c]; vals=rA if ver=='A' else RB
                tr=trades_from(s['flag']&(s['dirn']>0),s['H'],lo,hi,N); tr=tr[~np.isnan(vals[tr])]
                b=baseline(vals,s['H'],lo,hi)
                xs+= [vals[t]-b[s['H'][t]] for t in tr]; raws+=list(vals[tr]); sizes+=list(RISK/sd[tr]*100)
                ents+=[df.index[t+1] for t in tr]; exits+=[df.index[t+1+s['H'][t]] for t in tr]; assets+=[a]*len(tr)
                for t in tr:
                    rows.append(dict(W=W,cost=str(c),version=ver,side='long',asset=a,signal_bar=str(df.index[t]),entry=str(df.index[t+1]),
                        time_exit=str(df.index[t+1+s['H'][t]]),H=int(s['H'][t]),net=float(vals[t]),stop_dist_pct=float(sd[t]*100),
                        size_pct_equity_at_0p5risk=float(RISK/sd[t]*100) if ver=='B' else '',
                        pnl_pct_equity_at_0p5risk=float(vals[t]*RISK*100) if ver=='B' else ''))
            raw=np.array(raws); x=np.array(xs); o=np.argsort(np.array(exits,dtype='datetime64[ns]'),kind='stable')
            d=dict(n=len(raw),mean_net=float(raw.mean()),mean_excess=float(x.mean()),worst_trade=float(raw.min()),
                   worst_trade_asset=assets[int(raw.argmin())],worst_trade_entry=str(ents[int(raw.argmin())]),best_trade=float(raw.max()),
                   share_losing=float((raw<=0).mean()))
            # max losing streak (by exit time) and peak-to-trough of the non-compounded cumulative sum, by exit time
            seq=raw[o]; cum=np.cumsum(seq); dd=float((np.maximum.accumulate(np.r_[0,cum])-np.r_[0,cum]).max())
            streak=m=0
            for v in seq: m=m+1 if v<=0 else 0; streak=max(streak,m)
            d['max_losing_streak']=int(streak)
            if ver=='A':
                d['max_drawdown_sum_of_trade_pct_full_notional']=dd
            else:
                sz=np.array(sizes); d['max_drawdown_pct_equity_at_0p5risk']=dd*RISK*100
                d['worst_trade_pct_equity_at_0p5risk']=float(raw.min()*RISK*100)
                d['size_pct_equity']=dict(min=float(sz.min()),median=float(np.median(sz)),max=float(sz.max()),share_over_100pct=float((sz>100).mean()))
                d['stop_dist_pct']=dict(min=float((RISK*100/sz*100).min()),median=float(np.median(RISK*100/sz*100)),max=float((RISK*100/sz*100).max()))
                d['net_pct_equity_sum_at_0p5risk']=float(raw.sum()*RISK*100)
            cell[ver]=d
            if c==COST:
                f=FIN['cells'][f'W{W}_hold_{ver}_cost{COST}']
                res['repro_check'][f'W{W}_{ver}']=dict(n_match=f['n']==d['n'],mean_net_match=abs(f['mean_net']-d['mean_net'])<1e-12,mean_excess_match=abs(f['mean_excess']-d['mean_excess'])<1e-12)
        # ---- long-short A (descriptive): same flag, trade in forecast direction, one non-overlap chain
        raws=[];xs=[];side=[];exs=[]
        for a in ASSETS:
            st=store[a]; s=st[W]; df=st['df']; N=st['N']; lo,hi=st['split'],N; cc=cst_of(c,a)
            o_=df.open.values; rS=np.full(N,np.nan)
            for t in range(N):
                h=s['H'][t]
                if h>=1 and t+1+h<=N-1: rS[t]=-(o_[t+1+h]/o_[t+1]-1)*100-cc
            rA=s[c][0]; bL=baseline(rA,s['H'],lo,hi); bS=baseline(rS,s['H'],lo,hi)
            tr=trades_from(s['flag']&(s['dirn']!=0),s['H'],lo,hi,N)
            for t in tr:
                lg=s['dirn'][t]>0; v=rA[t] if lg else rS[t]
                if np.isnan(v): continue
                raws.append(v); xs.append(v-(bL if lg else bS)[s['H'][t]]); side.append('long' if lg else 'short'); exs.append(df.index[t+1+s['H'][t]])
                rows.append(dict(W=W,cost=str(c),version='A_longshort',side=side[-1],asset=a,signal_bar=str(df.index[t]),entry=str(df.index[t+1]),
                    time_exit=str(df.index[t+1+s['H'][t]]),H=int(s['H'][t]),net=float(v),stop_dist_pct='',size_pct_equity_at_0p5risk='',pnl_pct_equity_at_0p5risk=''))
        raw=np.array(raws); x=np.array(xs); sd_=np.array(side); o=np.argsort(np.array(exs,dtype='datetime64[ns]'),kind='stable'); cum=np.cumsum(raw[o])
        cell['A_longshort']=dict(n=len(raw),n_long=int((sd_=='long').sum()),n_short=int((sd_=='short').sum()),mean_net=float(raw.mean()),
            mean_net_long=float(raw[sd_=='long'].mean()),mean_net_short=float(raw[sd_=='short'].mean()) if (sd_=='short').any() else None,
            mean_excess_direction_matched=float(x.mean()),t_excess_descriptive=float(x.mean()/(x.std(ddof=1)/np.sqrt(len(x)))),
            hit=float((raw>0).mean()),worst_trade=float(raw.min()),worst_short=float(raw[sd_=='short'].min()) if (sd_=='short').any() else None,
            max_drawdown_sum_of_trade_pct_full_notional=float((np.maximum.accumulate(np.r_[0,cum])-np.r_[0,cum]).max()))
        res['cells'][f'W{W}_hold_cost{c}']=cell
    print('W',W,'done',flush=True)
res['repro_all_match']=all(all(v.values()) for v in res['repro_check'].values())
json.dump(res,open(OUTD+'results_DESC.json','w'),indent=1,default=float)
with open(OUTD+'trades_DESC.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print('repro_all_match',res['repro_all_match'])
