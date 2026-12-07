"""Pulse measurement on public trade prints (read-only research; no trading).
Definitions (pre-set before looking at results):
- print: one row from the public trades feed.
- taker event ("rush order", after La Morgia et al. 2020): consecutive prints with the SAME timestamp and SAME taker side,
  treated as one aggressive order that swept several resting orders.
- gap: time between consecutive taker-BUY events (seconds).
- 10-s window rhythm label (mimics the 8no0x8 'Pulse Desk' 10-second window; thresholds are my own, fixed in advance):
    needs >=4 buy events in the window; CV = std(gaps)/mean(gaps) within the window
    'clockwork' CV < 0.25 ; 'ragged' CV >= 1.0 ; else 'middle'. Windows with 0 buy events = 'silent'.
- TFI (trade-flow imbalance, Silantyev 2019): sum(taker-buy size) - sum(taker-sell size) per 1-minute bar, scaled by bar volume.
- burst: 10-s window whose buy-event count > mean + 3*sd over the sample.
All numbers are from this single short sample; illustrative only, not an out-of-sample test.
"""
import csv, sys, glob, json, math, random, statistics as st, datetime, collections
def load(fn):
    rows=list(csv.DictReader(open(fn)))
    for r in rows:
        r['t']=datetime.datetime.fromisoformat(r['time'].replace('Z','+00:00')).timestamp()
        r['p']=float(r['price']); r['q']=float(r['size'])
    rows.sort(key=lambda r:(r['t'], str(r['trade_id'])))
    return rows
def cv(x):
    return st.pstdev(x)/st.mean(x) if len(x)>1 and st.mean(x)>0 else float('nan')
def analyze(fn):
    R=load(fn); out={'file':fn.split('/')[-1],'venue':R[0]['venue'],'product':R[0]['product']}
    t0,t1=R[0]['t'],R[-1]['t']; out['prints']=len(R); out['span_min']=round((t1-t0)/60,1)
    out['start_utc']=R[0]['time']; out['end_utc']=R[-1]['time']
    # timestamp resolution / batching
    same=sum(1 for a,b in zip(R,R[1:]) if a['t']==b['t'])
    out['share_prints_same_ts_as_prev']=round(same/(len(R)-1),4)
    # taker events
    ev=[]
    for r in R:
        if ev and ev[-1]['t']==r['t'] and ev[-1]['side']==r['taker_side']:
            ev[-1]['q']+=r['q']; ev[-1]['n']+=1; ev[-1]['p_last']=r['p']
        else: ev.append(dict(t=r['t'],side=r['taker_side'],q=r['q'],n=1,p_first=r['p'],p_last=r['p']))
    out['taker_events']=len(ev); out['prints_per_event_mean']=round(len(R)/len(ev),3)
    out['max_prints_in_one_event']=max(e['n'] for e in ev)
    buys=[e for e in ev if e['side']=='buy']; sells=[e for e in ev if e['side']=='sell']
    out['buy_events']=len(buys); out['sell_events']=len(sells)
    g=[b['t']-a['t'] for a,b in zip(buys,buys[1:])]
    gpos=[x for x in g if x>0]
    out['buy_gap_median_s']=round(st.median(g),4); out['buy_gap_mean_s']=round(st.mean(g),4); out['buy_gap_CV_all']=round(cv(g),3)
    out['buy_gap_share_under_10ms']=round(sum(1 for x in g if x<0.01)/len(g),4)
    # exact-repeat sizes among buy events
    sc=collections.Counter(round(b['q'],8) for b in buys); top=sc.most_common(3)
    med_px=st.median([r['p'] for r in R])
    out['median_price']=med_px
    out['buy_size_top3(size,count,share,approx_usd)']=[(s,c,round(c/len(buys),4),round(s*med_px,2)) for s,c in top]
    # 10-s windows
    W=collections.defaultdict(list)
    for b in buys: W[int(b['t']//10)].append(b['t'])
    allw=range(int(t0//10)+1,int(t1//10))  # full windows only
    labels=collections.Counter(); counts=[]
    for w in allw:
        ts=sorted(W.get(w,[])); counts.append(len(ts))
        if len(ts)==0: labels['silent']+=1; continue
        if len(ts)<4: labels['too_few(<4)']+=1; continue
        gg=[b-a for a,b in zip(ts,ts[1:])]
        c=cv(gg)
        if math.isnan(c): labels['too_few(<4)']+=1
        elif c<0.25: labels['clockwork']+=1
        elif c>=1.0: labels['ragged']+=1
        else: labels['middle']+=1
    out['windows_10s']=len(counts); out['window_labels']=dict(labels)
    out['buy_events_per_10s_mean']=round(st.mean(counts),3); out['buy_events_per_10s_sd']=round(st.pstdev(counts),3)
    out['fano_10s']=round(st.pvariance(counts)/st.mean(counts),2) if st.mean(counts)>0 else None
    # bursts and forward 60s mid proxy (last trade price)
    m,s=st.mean(counts),st.pstdev(counts); thr=m+3*s
    prices=[(r['t'],r['p']) for r in R]
    import bisect; pt=[x[0] for x in prices]
    def px(t):
        i=bisect.bisect_right(pt,t)-1; return prices[max(i,0)][1]
    bw=[w for w,c in zip(allw,counts) if c>thr]
    fwd=[]
    for w in bw:
        te=(w+1)*10
        if te+60<=t1: fwd.append(math.log(px(te+60)/px(te))*1e4)
    base=[]
    for w in allw:
        te=(w+1)*10
        if te+60<=t1: base.append(math.log(px(te+60)/px(te))*1e4)
    # de-duplicate: keep only the first window of each run of consecutive burst windows
    bw_set=set(bw); bw_first=[w for w in bw if (w-1) not in bw_set]
    fwd1=[]
    for w in bw_first:
        te=(w+1)*10
        if te+60<=t1: fwd1.append(math.log(px(te+60)/px(te))*1e4)
    out['burst_episodes(first window of each run)']=len(bw_first)
    out['burst_episode_fwd60s_bps_mean']=round(st.mean(fwd1),2) if fwd1 else None
    out['burst_episode_fwd60s_t(naive)']=round(st.mean(fwd1)/(st.pstdev(fwd1)/math.sqrt(len(fwd1))),2) if len(fwd1)>2 and st.pstdev(fwd1)>0 else None
    out['burst_threshold_buys_per_10s']=round(thr,2); out['burst_windows']=len(bw)
    out['burst_fwd60s_bps_mean']=round(st.mean(fwd),2) if fwd else None
    out['burst_fwd60s_n']=len(fwd); out['all_fwd60s_bps_mean']=round(st.mean(base),3); out['all_fwd60s_bps_sd']=round(st.pstdev(base),2)
    # 1-minute TFI
    B=collections.defaultdict(lambda:[0.0,0.0,None,None])
    for r in R:
        k=int(r['t']//60); b=B[k]
        if r['taker_side']=='buy': b[0]+=r['q']
        else: b[1]+=r['q']
        if b[2] is None: b[2]=r['p']
        b[3]=r['p']
    keys=sorted(B)[1:-1]
    tfi=[];ret=[]
    for k in keys:
        b=B[k]; v=b[0]+b[1]
        tfi.append((b[0]-b[1])/v if v>0 else 0.0)
        prev=B[k-1][3] if (k-1) in B else b[2]
        ret.append(math.log(b[3]/prev)*1e4)
    def corr(a,b):
        if len(a)<3: return float('nan')
        ma,mb=st.mean(a),st.mean(b); sa,sb=st.pstdev(a),st.pstdev(b)
        return sum((x-ma)*(y-mb) for x,y in zip(a,b))/len(a)/(sa*sb) if sa>0 and sb>0 else float('nan')
    out['minutes']=len(keys)
    out['corr_TFI_same_minute_return']=round(corr(tfi,ret),3)
    a,b=tfi[:-1],ret[1:]
    c_next=corr(a,b); out['corr_TFI_next_minute_return']=round(c_next,3)
    random.seed(7); perm=[]
    for _ in range(2000):
        bb=b[:]; random.shuffle(bb); perm.append(abs(corr(a,bb)))
    out['perm_p_next_minute(|corr|,2000 shuffles)']=round(sum(1 for x in perm if x>=abs(c_next))/len(perm),3)
    return out
if __name__=='__main__':
    res=[analyze(f) for f in sorted(glob.glob('data/*.csv'))]
    json.dump(res,open('results.json','w'),indent=1)
    for r in res: print(json.dumps(r))
