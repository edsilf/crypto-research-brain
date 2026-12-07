import json,time,urllib.request,statistics as st,datetime
SIZES=[100,250,500,1000,5000,10000]
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-catalog-personal'}),timeout=20))
def walk(asks,usd):
    rem=usd;qty=0
    for p,q in asks:
        v=p*q
        if v>=rem: qty+=rem/p;rem=0;break
        qty+=q;rem-=v
    return None if rem>0 else usd/qty
def books(venue,asset):
    if venue=='gemini':
        d=get(f'https://api.gemini.com/v1/book/{asset.lower()}usd?limit_bids=100&limit_asks=100')
        return [(float(a['price']),float(a['amount'])) for a in d['asks']],[(float(a['price']),float(a['amount'])) for a in d['bids']]
    if venue=='bitstamp':
        d=get(f'https://www.bitstamp.net/api/v2/order_book/{asset.lower()}usd/')
        return [(float(a[0]),float(a[1])) for a in d['asks']],[(float(a[0]),float(a[1])) for a in d['bids']]
    if venue=='binanceus':
        d=get(f'https://api.binance.us/api/v3/depth?symbol={asset}USD&limit=500')
        return [(float(a[0]),float(a[1])) for a in d['asks']],[(float(a[0]),float(a[1])) for a in d['bids']]
out=[]
for i in range(10):
    for v in ['gemini','bitstamp','binanceus']:
        for a in ['BTC','ETH']:
            try:
                asks,bids=books(v,a)
                asks.sort(); bids.sort(reverse=True)
                mid=(asks[0][0]+bids[0][0])/2
                r={'t':datetime.datetime.now().strftime('%F %T'),'venue':v,'asset':a,'mid':mid,'touch_bps':(asks[0][0]-bids[0][0])/mid*1e4}
                for s in SIZES:
                    x=walk(asks,s); r[s]=None if x is None else (x/mid-1)*1e4
                out.append(r)
            except Exception as e:
                out.append({'t':datetime.datetime.now().strftime('%F %T'),'venue':v,'asset':a,'err':str(e)})
    time.sleep(6)
json.dump(out,open('book_snapshots_catalog.json','w'),indent=1)
for v in ['gemini','bitstamp','binanceus']:
  for a in ['BTC','ETH']:
    rs=[r for r in out if r['venue']==v and r['asset']==a and 'mid' in r]
    if not rs: print(v,a,'no data',[r for r in out if r['venue']==v and 'err' in r][:1]); continue
    print(v,a,len(rs),'mid~',round(rs[0]['mid'],2),'touch med/max',round(st.median(r['touch_bps'] for r in rs),3),round(max(r['touch_bps'] for r in rs),3),
      {s:(round(st.median([r[s] for r in rs if r[s] is not None]),3),round(max(r[s] for r in rs if r[s] is not None),3)) if any(r[s] is not None for r in rs) else None for s in SIZES})
