import csv,json
rows=list(csv.DictReader(open('table1_cex_grid.csv')))
CONF={'OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','OFFICIAL-EXCLUSION-LIST-OMITS-jurisdiction','CATALOG-REUSED (fees study)'}
out={}
for coin in ['BTC','ETH','SOL']:
 for mode in ['one-time','recurring']:
  for x in ['25','100','500','1000','5000','10000']:
    c=[r for r in rows if r['coin']==coin and r['mode']==mode and r['size_usd']==x and r['all_in_usd'] and 'BACKGROUND' not in r['product']]
    full=[r for r in c if 'lower bound' not in r['flags'] and (mode=='one-time' or r['recurring_support'].startswith('yes'))]
    manual=sorted([r for r in c if 'lower bound' not in r['flags'] and mode=='recurring' and not r['recurring_support'].startswith('yes')],key=lambda r: float(r['all_in_usd']))
    lb=[r for r in c if 'lower bound' in r['flags']]
    key=lambda r: float(r['all_in_usd'])
    full.sort(key=key); lb.sort(key=key)
    ow=full[0] if full else None
    mw=next((r for r in full if r['jurisdiction_status'] in CONF),None)
    under=[f"{r['venue']} {r['product']} {float(r['all_in_pct']):.2f}% (lower bound)" for r in lb if ow and key(r)<key(ow)]
    out[f'{coin}|{mode}|{x}']={'overall':(ow['venue']+' '+ow['product'],ow['all_in_usd'],ow['all_in_pct'],ow['jurisdiction_status']) if ow else None,
      'jurisdiction_official_evidence':(mw['venue']+' '+mw['product'],mw['all_in_usd'],mw['all_in_pct'],mw['jurisdiction_status']) if mw else None,
      'top5':[(r['venue']+' '+r['product'],r['all_in_pct'],r['jurisdiction_status']) for r in full[:5]],
      'lower_bounds_below_lowest':under,'cheapest_manual_monthly':(manual[0]['venue']+' '+manual[0]['product'],manual[0]['all_in_pct'],manual[0]['jurisdiction_status']) if manual else None}
json.dump(out,open('lowest_cost.json','w'),indent=1)
for k,v in out.items():
  if k.startswith('BTC') or k.endswith('|1000'): print(k,'\n  OVERALL',v['overall'],'\n  jurisdiction',v['jurisdiction_official_evidence'],'\n  LB<',v['lower_bounds_below_lowest'][:4])
