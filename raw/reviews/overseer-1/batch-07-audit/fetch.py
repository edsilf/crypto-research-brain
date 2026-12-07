import requests, time, json, datetime as dt
def cb(prod, start, end):
    out={}
    s=start
    while s<end:
        e=min(s+dt.timedelta(days=299), end)
        r=requests.get(f'https://api.exchange.coinbase.com/products/{prod}/candles',params={'granularity':86400,'start':s.isoformat(),'end':e.isoformat()},timeout=30)
        if r.status_code!=200: print('cb err',r.status_code,r.text[:100]); time.sleep(2); continue
        for t,lo,hi,op,cl,vol in r.json(): out[t]=(op,hi,lo,cl,vol)
        s=e; time.sleep(0.5)
    return out
def bn(sym):
    out={}; st=1500000000000
    while True:
        r=requests.get('https://data-api.binance.vision/api/v3/klines',params={'symbol':sym,'interval':'1d','startTime':st,'limit':1000},timeout=30).json()
        if not r: break
        for k in r: out[k[0]//1000]=(float(k[1]),float(k[2]),float(k[3]),float(k[4]),float(k[5]))
        st=r[-1][0]+1
        if len(r)<1000: break
        time.sleep(0.3)
    return out
start=dt.datetime(2015,1,1,tzinfo=dt.timezone.utc)
end=dt.datetime(2026,12,4,tzinfo=dt.timezone.utc)
c=cb('BTC-USD',start,end)
print('cb',len(c),min(c),max(c), dt.datetime.fromtimestamp(min(c),dt.timezone.utc))
json.dump({str(k):v for k,v in c.items()},open('cb_btcusd_1d.json','w'))
b=bn('BTCUSDT')
print('bn',len(b),dt.datetime.fromtimestamp(min(b),dt.timezone.utc))
json.dump({str(k):v for k,v in b.items()},open('bn_btcusdt_1d.json','w'))
