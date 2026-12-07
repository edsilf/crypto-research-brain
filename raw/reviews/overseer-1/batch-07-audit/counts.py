import json, datetime as dt, numpy as np, pandas as pd
D=lambda t: dt.datetime.fromtimestamp(int(t),dt.timezone.utc).date()
# F&G
f=json.load(open('fng.json'))['data']
fng=pd.Series({D(x['timestamp']):int(x['value']) for x in f}).sort_index()
print('FNG',fng.index.min(),fng.index.max(),len(fng), 'missing days', (pd.date_range(fng.index.min(),fng.index.max()).size-len(fng)))
def fng_events(th=24,prior=7):
    ev=[]
    v=fng.values; idx=list(fng.index)
    for i in range(prior,len(v)):
        if v[i]<=th and all(x>th for x in v[i-prior:i]): ev.append(idx[i])
    return ev
for th in (24,20,15):
    ev=fng_events(th)
    # non-overlapping with 30d hold
    no=[];last=None
    for e in ev:
        if last is None or (e-last).days>=30: no.append(e); last=e
    print('FNG th',th,'events',len(ev),'non-overlap30d',len(no),'first',ev[0] if ev else None)
ev=fng_events(24)
print('events by year',pd.Series([e.year for e in ev]).value_counts().sort_index().to_dict())
# days <=24
print('days<=24',(fng<=24).sum(),'of',len(fng))
# stablecoins
s=json.load(open('stable_all.json'))
st=pd.Series({D(x['date']):x['totalCirculatingUSD']['peggedUSD'] for x in s}).sort_index()
print('STABLE',st.index.min(),st.index.max(),len(st))
ch=st.pct_change()
print('daily jumps >3%:',(ch.abs()>0.03).sum(),'>5%:',(ch.abs()>0.05).sum(), 'largest',ch.abs().nlargest(5).round(3).to_dict())
S=st.pct_change(7)
thr=S.rolling(365).quantile(2/3); med=S.rolling(365).median()
pos=False;ent=[];hold=0
for d in S.index:
    if np.isnan(thr[d]): continue
    if not pos:
        if S[d]>=thr[d]: pos=True;ent.append(d);hold=0
    else:
        hold+=1
        if S[d]<med[d] or hold>=14: pos=False
print('STABLE entries',len(ent),'first',ent[0],'by year',pd.Series([e.year for e in ent]).value_counts().sort_index().to_dict())
# Coinbase premium
cb={D(k):v[3] for k,v in json.load(open('cb_btcusd_1d.json')).items()}
bn={D(k):v[3] for k,v in json.load(open('bn_btcusdt_1d.json')).items()}
cbs=pd.Series(cb).sort_index(); bns=pd.Series(bn).sort_index()
j=pd.concat([cbs,bns],axis=1,keys=['cb','bn']).dropna()
print('PREMIUM overlap',j.index.min(),j.index.max(),len(j))
P=(j.cb/j.bn-1)*100
print('median',round(P.median(),4),'within0.1',round((P.abs()<=0.1).mean()*100,1),'pos share',round((P>0).mean()*100,1))
for y in (2024,2025,2026):
    print(y,'pos share',round((P[[d.year==y for d in P.index]]>0).mean()*100,1))
P14=P.rolling(14).mean()
ma200=cbs.rolling(200).mean().reindex(P.index)
px=cbs.reindex(P.index)
A=((P14>0)&(px>ma200)).fillna(False)
ents=A&(~A.shift(1,fill_value=False))
print('RuleA days long',int(A.sum()),'entries',int(ents.sum()),'by year',pd.Series([d.year for d in A.index[ents]]).value_counts().sort_index().to_dict())
# holdout 30% of period
cut=P.index[int(len(P)*0.7)]
print('70/30 cut',cut,'RuleA entries in holdout',int(ents[[d>=cut for d in ents.index]].sum()),'days long in holdout',int(A[[d>=cut for d in A.index]].sum()),'of',len([d for d in P.index if d>=cut]))
# Rule B: daily P below -2sigma of prior 365d, BTC<200d, dedupe 7d
def ruleB(series):
    mu=series.rolling(365).mean().shift(1); sd=series.rolling(365).std().shift(1)
    c=(series<mu-2*sd)&(px<ma200)
    ev=[];last=None
    for d in c.index[c.fillna(False)]:
        if last is None or (d-last).days>7: ev.append(d)
        last=d
    return ev
for nm,ser in (('daily P',P),('14d mean P',P14)):
    e=ruleB(ser); print('RuleB',nm,'events',len(e),'in holdout',sum(1 for d in e if d>=cut))
