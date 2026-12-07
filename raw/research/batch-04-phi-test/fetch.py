# Fetch Coinbase Exchange public daily + hourly candles (no key). 300 candles/request.
import requests, time, pandas as pd, datetime as dt, sys
BASE="https://api.exchange.coinbase.com/products/{}/candles"
def fetch(pair, gran, start):
    rows=[]; t=start; end_all=dt.datetime.now(dt.timezone.utc)
    step=dt.timedelta(seconds=gran*300)
    while t<end_all:
        e=min(t+step,end_all)
        for k in range(5):
            r=requests.get(BASE.format(pair),params={"granularity":gran,"start":t.isoformat(),"end":e.isoformat()},headers={"User-Agent":"research"},timeout=30)
            if r.status_code==200: break
            time.sleep(1+k)
        if r.status_code==200: rows+=r.json()
        t=e; time.sleep(0.12)
    df=pd.DataFrame(rows,columns=["time","low","high","open","close","volume"]).drop_duplicates("time").sort_values("time")
    df["date"]=pd.to_datetime(df.time,unit="s",utc=True)
    return df
for pair,s in [("BTC-USD","2015-07-01"),("ETH-USD","2016-05-01"),("SOL-USD","2021-06-01")]:
    st=dt.datetime.fromisoformat(s).replace(tzinfo=dt.timezone.utc)
    d=fetch(pair,86400,st); d.to_csv(f"data/{pair}_1d.csv",index=False); print(pair,"1d",len(d),d.date.min(),d.date.max(),flush=True)
    st2=max(st,dt.datetime(2019,1,1,tzinfo=dt.timezone.utc))
    h=fetch(pair,3600,st2); h.to_csv(f"data/{pair}_1h.csv",index=False); print(pair,"1h",len(h),h.date.min(),h.date.max(),flush=True)
