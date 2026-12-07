"""Fetch recent public trades (no API keys) from Coinbase Exchange and Kraken.
Coinbase: GET https://api.exchange.coinbase.com/products/{pid}/trades?limit=1000&after=<cursor>
  NOTE: Coinbase 'side' = MAKER side. Taker (aggressor) buy => side == 'sell'.
Kraken:   GET https://api.kraken.com/0/public/Trades?pair=XBTUSD&since=<ns>
  Kraken field 4 ('b'/'s') = taker side.
Usage: python3 fetch_trades.py coinbase BTC-USD 30   (pages)
       python3 fetch_trades.py kraken XBTUSD 10      (pages, walks forward from since)
"""
import sys, json, time, urllib.request, csv, datetime
UA={'User-Agent':'backup-pulse-research/0.1'}
def get(url):
    req=urllib.request.Request(url,headers=UA)
    with urllib.request.urlopen(req,timeout=30) as r:
        return r.headers, json.loads(r.read())
def coinbase(pid,pages):
    rows=[];after=None
    for p in range(pages):
        url=f'https://api.exchange.coinbase.com/products/{pid}/trades?limit=1000'+(f'&after={after}' if after else '')
        for attempt in range(5):
            try: h,d=get(url);break
            except Exception as e: print('retry',e,file=sys.stderr);time.sleep(2*(attempt+1))
        else: break
        if not d: break
        for t in d:
            rows.append(dict(venue='coinbase',product=pid,trade_id=t['trade_id'],time=t['time'],price=t['price'],size=t['size'],
                             taker_side='buy' if t['side']=='sell' else 'sell'))
        after=h.get('cb-after');time.sleep(0.35)
        if not after: break
    rows.sort(key=lambda r:r['trade_id']);return rows
def kraken(pair,pages,since=None):
    rows=[]
    if since is None: since=int((time.time()-3600)*1e9)
    for p in range(pages):
        for attempt in range(6):
            try:
                h,d=get(f'https://api.kraken.com/0/public/Trades?pair={pair}&since={since}')
                if d.get('error'): raise Exception(d['error'])
                break
            except Exception as e: print('retry',e,file=sys.stderr);time.sleep(5*(attempt+1))
        else: break
        res=d['result'];key=[k for k in res if k!='last'][0]
        for t in res[key]:
            ts=datetime.datetime.fromtimestamp(float(t[2]),datetime.timezone.utc).isoformat().replace('+00:00','Z')
            rows.append(dict(venue='kraken',product=pair,trade_id=t[6] if len(t)>6 else '',time=ts,price=t[0],size=t[1],
                             taker_side='buy' if t[3]=='b' else 'sell'))
        new=int(res['last'])
        if new==since or len(res[key])<1000: break
        since=new;time.sleep(3)
    return rows
if __name__=='__main__':
    venue,prod,pages=sys.argv[1],sys.argv[2],int(sys.argv[3])
    rows=coinbase(prod,pages) if venue=='coinbase' else kraken(prod,pages)
    fn=f'data/{venue}_{prod}_{datetime.datetime.utcnow().strftime("%Y%m%dT%H%MZ")}.csv'
    import os; os.makedirs('data',exist_ok=True)
    with open(fn,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0].keys()));w.writeheader();w.writerows(rows)
    print(fn,len(rows),rows[0]['time'],rows[-1]['time'])
