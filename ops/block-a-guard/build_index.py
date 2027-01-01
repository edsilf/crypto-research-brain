import sys,json,hashlib
sys.dont_write_bytecode=True
from block_a_loader import *
index={}
views=BASE/'backtests/2026-12-27-corrected-prices-retest-earlier-block-a/views'
for kind in ['original','corrected']:
 for interval in ['1d','1h']:
  for p in sorted((views/kind/'history10y'/interval).glob('*.parquet')):
   h=hashlib.sha256(p.read_bytes()).hexdigest()
   df=read_checked(p,h)
   index[f'{kind}/{interval}/{p.stem}']={'path':str(p.relative_to(BASE)),'sha256':h,'rows':len(df)}
(ROOT/'approved-files.json').write_text(json.dumps(index,indent=2)+'\n')
print('approved files',len(index))
