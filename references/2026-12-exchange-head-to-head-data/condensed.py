import csv
rows=list(csv.DictReader(open('table1_cex_grid.csv')))
S=['25','100','500','1000','5000','10000']
order=[]
for r in rows:
  if r['coin']!='BTC': continue
  k=(r['venue'],r['product'])
  if k not in order: order.append(k)
def cell(v,p,m,x):
  r=next((r for r in rows if r['venue']==v and r['product']==p and r['mode']==m and r['size_usd']==x and r['coin']=='BTC'),None)
  if not r: return '–'
  if not r['all_in_usd']: return 'n/m'
  s=f"{float(r['all_in_pct']):.2f}%"
  if 'lower bound' in r['flags']: s='≥'+s
  return s
abbr={'OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES':'official: names jurisdiction / all states','OFFICIAL-EXCLUSION-LIST-OMITS-jurisdiction':'official exclusion list omits jurisdiction','CATALOG-REUSED (fees study)':'catalog (reused)','NO-OFFICIAL-STATE-LIST; ACCOUNT-STATUS-PER-OWNER':'no official list; venue status per owner','TERMS-ANY-US-RESIDENT; NO-STATE-LIST':'terms: any US resident; no state list','MIXED-OFFICIAL-SIGNALS':'mixed official signals','CONFIRMED-OFFICIAL':'yes (official)','CONFIRMED-OFFICIAL-EXCLUSION':'yes (official excl. list)','AVAILABLE':'yes (catalog)','AVAILABLE-PRACTICE':'yes (the Owner has account; no official list)','PROBABLE-TERMS-ONLY':'probable (terms: any US resident)','PROBABLE':'probable'}
lines=['| Venue / product | jurisdiction | '+' | '.join('$'+f"{int(x):,}" for x in S)+' |','|'+'---|'*(len(S)+2)]
for v,p in order:
  mt=next(r['jurisdiction_status'] for r in rows if r['venue']==v)
  cells=[]
  for x in S:
    a=cell(v,p,'one-time',x); b=cell(v,p,'recurring',x)
    cells.append(f"{a} / {b}")
  lines.append(f"| {v}: {p} | {abbr.get(mt,mt)} | "+' | '.join(cells)+' |')
open('condensed_btc_table.md','w').write('\n'.join(lines)+'\n')
print('\n'.join(lines))
