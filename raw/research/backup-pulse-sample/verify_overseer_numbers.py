"""Revision check (2026-12-03): recompute numbers the Overseers raised, on the saved CSVs. Writes verify_overseer_numbers.json only."""
import csv,glob,json,datetime,collections,math,statistics as st,random
def load(fn):
    R=list(csv.DictReader(open(fn)))
    for r in R: r['t']=datetime.datetime.fromisoformat(r['time'].replace('Z','+00:00')).timestamp(); r['q']=float(r['size']); r['p']=float(r['price'])
    R.sort(key=lambda r:(r['t'],str(r['trade_id']))); return R
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); sa,sb=st.pstdev(a),st.pstdev(b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/len(a)/(sa*sb)
out={}
for fn in sorted(glob.glob('data/*.csv')):
    R=load(fn); k=R[0]['venue']+' '+R[0]['product']; o={}
    tsc=collections.Counter(r['time'] for r in R)
    o['share_prints_in_multiprint_timestamp']=round(sum(c for c in tsc.values() if c>1)/len(R),4)
    ids=[r['trade_id'] for r in R]; o['duplicate_trade_ids']=len(ids)-len(set(ids))
    ev=[]
    for r in R:
        if ev and ev[-1]['t']==r['t'] and ev[-1]['side']==r['taker_side']: ev[-1]['q']+=r['q']; ev[-1]['n']+=1
        else: ev.append(dict(t=r['t'],side=r['taker_side'],q=r['q'],n=1))
    bp=sum(1 for r in R if r['taker_side']=='buy'); be=sum(1 for e in ev if e['side']=='buy')
    o['all_prints_per_event']=round(len(R)/len(ev),3); o['buy_prints_per_buy_event']=round(bp/be,3)
    o['share_events_single_print']=round(sum(1 for e in ev if e['n']==1)/len(ev),4)
    # adjacent-minute TFI vs next-minute return
    B=collections.defaultdict(lambda:[0.0,0.0,None,None])
    for r in R:
        b=B[int(r['t']//60)]
        b[0 if r['taker_side']=='buy' else 1]+=r['q']
        if b[2] is None: b[2]=r['p']
        b[3]=r['p']
    keys=sorted(B)[1:-1]; tfi={};ret={}
    for m in keys:
        b=B[m]; v=b[0]+b[1]; tfi[m]=(b[0]-b[1])/v if v else 0
        prev=B[m-1][3] if (m-1) in B else b[2]; ret[m]=math.log(b[3]/prev)*1e4
    pairs=[(tfi[m],ret[m+1]) for m in keys if (m+1) in ret]
    o['adjacent_minute_pairs']=len(pairs); o['nonadjacent_lag_pairs_in_v1']=len(keys)-1-len(pairs)
    if len(pairs)>2: o['corr_TFI_next_adjacent_minute']=round(corr([a for a,_ in pairs],[b for _,b in pairs]),3)
    if R[0]['product']=='BTC-USD':
        for s in (0.00038784,0.00058176):
            e=[x for x in ev if x['side']=='buy' and abs(x['q']-s)<1e-12]
            o[f'buy_events_size_{s}']=len(e); o[f'of_which_multiprint_{s}']=dict(collections.Counter(x['n'] for x in e))
    out[k]=o
json.dump(out,open('verify_overseer_numbers.json','w'),indent=1)
print(json.dumps(out,indent=1))
