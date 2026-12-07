import json,time,urllib.request,statistics as st,datetime
SIZES=[100,250,500,1000,5000,10000]
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-fees-study'}),timeout=20))
def walk(asks,usd):
    rem=usd;qty=0
    for p,q in asks:
        v=p*q
        if v>=rem: qty+=rem/p;rem=0;break
        qty+=q;rem-=v
    return None if rem>0 else usd/qty
rows=[]
for pair,name in [('XBTUSD','BTC'),('ETHUSD','ETH')]:
    pass
out=[]
for i in range(12):
    for pair,name in [('XBTUSD','BTC'),('ETHUSD','ETH')]:
        d=get(f'https://api.kraken.com/0/public/Depth?pair={pair}&count=500')['result']; d=list(d.values())[0]
        asks=[(float(a[0]),float(a[1])) for a in d['asks']];bids=[(float(b[0]),float(b[1])) for b in d['bids']]
        mid=(asks[0][0]+bids[0][0])/2
        r={'t':datetime.datetime.now().strftime('%F %T'),'venue':'kraken','asset':name,'mid':mid,'touch_bps':(asks[0][0]-bids[0][0])/mid*1e4}
        for s in SIZES:
            a=walk(asks,s); r[s]=None if a is None else (a/mid-1)*1e4
        out.append(r)
    for pair,name in [('BTC-USD','BTC'),('ETH-USD','ETH')]:
        d=get(f'https://api.exchange.coinbase.com/products/{pair}/book?level=2')
        asks=[(float(a[0]),float(a[1])) for a in d['asks']];bids=[(float(b[0]),float(b[1])) for b in d['bids']]
        mid=(asks[0][0]+bids[0][0])/2
        r={'t':datetime.datetime.now().strftime('%F %T'),'venue':'coinbase','asset':name,'mid':mid,'touch_bps':(asks[0][0]-bids[0][0])/mid*1e4}
        for s in SIZES:
            a=walk(asks,s); r[s]=None if a is None else (a/mid-1)*1e4
        out.append(r)
    time.sleep(8)
json.dump(out,open('book_snapshots.json','w'),indent=1)
for v in ['kraken','coinbase']:
  for a in ['BTC','ETH']:
    rs=[r for r in out if r['venue']==v and r['asset']==a]
    print(v,a,len(rs),'mid~',round(rs[0]['mid'],2),'touch bps med/max',round(st.median(r['touch_bps'] for r in rs),3),round(max(r['touch_bps'] for r in rs),3),
      {s:(round(st.median([r[s] for r in rs if r[s] is not None]),3),round(max(r[s] for r in rs if r[s] is not None),3)) for s in SIZES if any(r[s] is not None for r in rs)})
