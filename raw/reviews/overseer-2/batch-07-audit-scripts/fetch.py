import requests, time, datetime as dt, pandas as pd, io, zipfile
def cb(prod, start="2015-01-01"):
    s=dt.datetime.fromisoformat(start); end=dt.datetime(2026,12,4); rows=[]
    while s<end:
        e=min(s+dt.timedelta(days=299),end)
        r=requests.get(f"https://api.exchange.coinbase.com/products/{prod}/candles",params=dict(granularity=86400,start=s.isoformat()+"Z",end=e.isoformat()+"Z"),timeout=30)
        if r.status_code==200: rows+=r.json()
        else: print(prod,r.status_code,r.text[:100])
        s=e; time.sleep(0.15)
    df=pd.DataFrame(rows,columns="t low high open close vol".split()).drop_duplicates("t").sort_values("t")
    df["date"]=pd.to_datetime(df.t,unit="s"); return df.set_index("date")
for p in ["BTC-USD","ETH-USD","SOL-USD"]:
    d=cb(p); d.to_csv(f"cb_{p}.csv"); print(p,d.index[0],d.index[-1],len(d))
# binance daily BTCUSDT
fr=[]
for y in range(2017,2027):
    for m in range(1,13):
        if (y,m)>(2026,11): break
        u=f"https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1d/BTCUSDT-1d-{y}-{m:02d}.zip"
        r=requests.get(u,timeout=30)
        if r.status_code!=200: continue
        z=zipfile.ZipFile(io.BytesIO(r.content)); df=pd.read_csv(z.open(z.namelist()[0]),header=None); fr.append(df)
b=pd.concat(fr); b=b.iloc[:,:6]; b.columns="t open high low close vol".split()
t=b.t.astype("int64"); 
unit=t.apply(lambda x:"us" if x>1e15 else "ms")
b["date"]=[pd.to_datetime(x,unit=u) for x,u in zip(t,unit)]
b=b.set_index("date").sort_index(); b.to_csv("bn_BTCUSDT.csv"); print(b.index[0],b.index[-1],len(b))
