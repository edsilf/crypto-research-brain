"""For the most-repeated buy sizes, measure the timing of those buys alone (does a same-size stream tick like a clock?)."""
import csv,datetime,statistics as st,glob,json,collections
def load(fn):
    R=list(csv.DictReader(open(fn)))
    for r in R: r['t']=datetime.datetime.fromisoformat(r['time'].replace('Z','+00:00')).timestamp(); r['q']=float(r['size'])
    R.sort(key=lambda r:r['t']); return R
targets={'BTC-USD':[0.00019392,0.00038784],'BONK-USD':[41000000.0],'WIF-USD':[687.12,15.2]}
out=[]
for fn in sorted(glob.glob('data/coinbase_*.csv')):
    R=load(fn); prod=R[0]['product']
    if prod not in targets: continue
    # taker events
    ev=[]
    for r in R:
        if ev and ev[-1]['t']==r['t'] and ev[-1]['side']==r['taker_side']: ev[-1]['q']+=r['q']
        else: ev.append(dict(t=r['t'],side=r['taker_side'],q=r['q']))
    for s in targets[prod]:
        ts=[e['t'] for e in ev if e['side']=='buy' and abs(e['q']-s)<1e-12]
        g=[b-a for a,b in zip(ts,ts[1:])]
        if len(g)<3: continue
        rg=collections.Counter(round(x) for x in g).most_common(3)
        out.append(dict(product=prod,size=s,n=len(ts),gap_median_s=round(st.median(g),3),gap_mean_s=round(st.mean(g),3),gap_CV=round(st.pstdev(g)/st.mean(g),3),
                        most_common_gaps_rounded_s=rg,first=datetime.datetime.utcfromtimestamp(ts[0]).isoformat()+'Z',last=datetime.datetime.utcfromtimestamp(ts[-1]).isoformat()+'Z'))
json.dump(out,open('same_size_rhythm.json','w'),indent=1)
for o in out: print(o)
