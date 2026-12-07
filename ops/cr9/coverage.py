#!/usr/bin/env python3
"""CR-9 minute coverage (read-only). L1 = raw/quotes/binanceus/<UTC>.csv.gz ; depth10 = .../depth10/<UTC>.csv.gz
Usage: coverage.py [YYYY-MM-DD ...]  (UTC dates).  Counts minutes with >=1 row per pair (BTCUSD ETHUSD SOLUSD) and
minutes where ALL 3 pairs present. Lists gaps (consecutive empty minutes) per series. Prereg rule: day qualifies if >=1368/1440."""
import gzip, sys, csv, datetime as dt, os, json
R='<brain-root>/raw/quotes/binanceus'
PAIRS=['BTCUSD','ETHUSD','SOLUSD']
def load(path,pc=3):
    seen={p:set() for p in PAIRS}; first=last=None
    if not os.path.exists(path): return seen,None,None
    with gzip.open(path,'rt',errors='replace') as f:
        rd=csv.reader(f); next(rd,None)
        for r in rd:
            if len(r)<4: continue
            ts,pair=r[0],r[pc]
            if pair not in seen: continue
            try: t=dt.datetime.strptime(ts[:16],'%Y-%m-%dT%H:%M').replace(tzinfo=dt.timezone.utc)
            except: continue
            seen[pair].add(int(t.timestamp()//60))
    return seen,None,None
def gaps(mins,start,end):
    out=[];g=None
    for m in range(start,end):
        if m not in mins:
            if g is None:g=m
        else:
            if g is not None: out.append((g,m-g));g=None
    if g is not None: out.append((g,end-g))
    return out
def fmt(m): return dt.datetime.fromtimestamp(m*60,dt.timezone.utc).astimezone(dt.timezone(dt.timedelta(hours=-7))).strftime('%m-%d %H:%M')
def main():
    days=sys.argv[1:] or ['2026-12-05','2026-12-06','2026-12-07']
    now=int(dt.datetime.now(dt.timezone.utc).timestamp()//60)
    for d in days:
        s=int(dt.datetime.strptime(d,'%Y-%m-%d').replace(tzinfo=dt.timezone.utc).timestamp()//60); e=s+1440
        end=min(e,now)
        for kind,sub in (('L1',''),('depth10','depth10')):
            seen,_,_=load(f'{R}/{sub}/{d}.csv.gz' if sub else f'{R}/{d}.csv.gz', 2 if sub else 3)
            allm=set.intersection(*[seen[p] for p in PAIRS])
            print(f'== {d} UTC {kind}: minutes elapsed {end-s}/1440')
            for p in PAIRS+['ALL3']:
                ms=allm if p=='ALL3' else seen[p]
                n=len([m for m in ms if s<=m<end]); 
                print(f'   {p}: {n}/1440 = {100*n/1440:.2f}%  (of elapsed {100*n/max(1,end-s):.2f}%)  qualifies(>=1368)={n>=1368}')
            g=gaps(allm,s,end)
            big=[x for x in g]
            print(f'   ALL3 gaps: {len(g)} gaps, {sum(x[1] for x in g)} min missing; top: '+'; '.join(f'{fmt(a)} MST +{l}m' for a,l in sorted(g,key=lambda x:-x[1])[:12]))
if __name__=='__main__': main()
