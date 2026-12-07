import json, datetime as dt, numpy as np, pandas as pd
D=lambda t: dt.datetime.fromtimestamp(int(t),dt.timezone.utc).date()
cb=pd.Series({D(k):v[3] for k,v in json.load(open('cb_btcusd_1d.json')).items()}).sort_index()
bn=pd.Series({D(k):v[3] for k,v in json.load(open('bn_btcusdt_1d.json')).items()}).sort_index()
j=pd.concat([cb,bn],axis=1,keys=['cb','bn']).dropna(); P=(j.cb/j.bn-1)*100
P2=P[[d>=dt.date(2020,1,1) for d in P.index]]
print('since 2020 n',len(P2),'median',round(P2.median(),4),'within 0.1',round((P2.abs()<=.1).mean()*100,1),'pos',round((P2>0).mean()*100,1))
print('2026 pos share',round((P2[[d.year==2026 for d in P2.index]]>0).mean()*100,1), 'neg days 2026',int((P2[[d.year==2026 for d in P2.index]]<0).sum()), 'of', int(sum(1 for d in P2.index if d.year==2026)))
# sd of forward returns (descriptive vol only)
c=cb[[d>=dt.date(2018,2,1) for d in cb.index]]
for h in (1,7,30):
    r=np.log(c).diff(h).dropna()
    print('BTC',h,'d log-ret sd',round(r.std()*100,2),'%  n',len(r))
# F&G events in holdout (last 30% of F&G period)
f=json.load(open('fng.json'))['data']; fng=pd.Series({D(x['timestamp']):int(x['value']) for x in f}).sort_index()
cut=fng.index[int(len(fng)*.7)]
v=fng.values; idx=list(fng.index); ev=[idx[i] for i in range(7,len(v)) if v[i]<=24 and all(x>24 for x in v[i-7:i])]
print('FNG 70/30 cut',cut,'events after cut',sum(1 for e in ev if e>=cut),'events before',sum(1 for e in ev if e<cut))
print('FNG events after 2024-01-01',[str(e) for e in ev if e>=dt.date(2024,1,1)])
# MDE: t=3 requires d=3/sqrt(n)
for n in (7,13,14,28,33,42,100): print('n',n,'t>3 needs effect size d >=',round(3/np.sqrt(n),3))
# stablecoin dedupe >=30d and post-2020
s=json.load(open('stable_all.json'))
st=pd.Series({D(x['date']):x['totalCirculatingUSD']['peggedUSD'] for x in s}).sort_index()
ch=st.pct_change(); post=ch[[d>=dt.date(2020,1,1) for d in ch.index]]
print('post-2020 daily jumps >3%',int((post.abs()>0.03).sum()),'>5%',int((post.abs()>0.05).sum()),'max',round(post.abs().max(),3), str(post.abs().idxmax()))
S=st.pct_change(7); thr=S.rolling(365).quantile(2/3); med=S.rolling(365).median()
pos=False;ent=[];hold=0
for d in S.index:
    if np.isnan(thr[d]): continue
    if not pos:
        if S[d]>=thr[d]: pos=True;ent.append(d);hold=0
    else:
        hold+=1
        if S[d]<med[d] or hold>=14: pos=False
ent2=[e for e in ent if e>=dt.date(2020,1,1)]
ded=[];last=None
for e in ent2:
    if last is None or (e-last).days>=30: ded.append(e);last=e
print('stable entries since 2020',len(ent2),'>=30d apart',len(ded),'in last 30% (since',st.index[int(len(st)*.7)],')',sum(1 for e in ent2 if e>=st.index[int(len(st)*.7)]))
