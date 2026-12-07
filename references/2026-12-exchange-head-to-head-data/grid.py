# Head-to-head grid, t295u. All inputs are copied from the catalog/fees study/this task's reads (see input_sources.csv).
# Nothing here is a guess: unknown => None => flagged. Percent values are fractions.
import csv, json
SIZES=[25,100,500,1000,5000,10000]
BTCUSD=44858; ETHUSD=1403.08   # CoinGecko 2026-12-05 00:07:24 MST ("Data by CoinGecko"); used only for withdrawal-floor $ conversion
BTC_FLOOR_USD=round(0.00001010*0.141*BTCUSD,4)   # publicnode estimatesmartfee(2) 1.010 sat/vB x 141 vB (1-in 2-out P2WPKH) - network cost floor, NOT a venue fee
ETH_FLOOR_USD=round(0.387196642e-9*21000*ETHUSD,4) # publicnode eth_gasPrice x 21000 gas (plain ETH transfer)
def tier(x,table):  # table: list of (threshold, value) ascending; value of highest threshold <= x
    v=table[0][1]
    for t,val in table:
        if x>=t: v=val
    return v
def cash_mkt(x):
    return tier(x,[(0,0.02),(500,0.015),(1000,0.009),(2000,0.0)])
def cb_simple_fee(x):
    if x<=10: return 0.99/x
    if x<=25: return 1.49/x
    if x<=50: return 1.99/x
    if x<=200: return 2.99/x
    return 0.0149
def paypal(x):
    if x<75: return 0.022
    if x<=200: return 0.02
    if x<=1000: return 0.018
    return 0.015
def public_fee(x):
    for lim,f in [(10,.49),(25,.69),(50,1.19),(100,1.69),(250,3.29),(500,6.29)]:
        if x<=lim: return f/x
    return 0.0125
def sofi(vol): return tier(vol,[(0,0.019),(1000,0.015),(5000,0.0125),(10000,0.009)])
def strike(vol): return tier(vol,[(0,0.0089),(5000,0.0079),(50000,0.0069)])
def kr_taker(vol): return tier(vol,[(0,0.008),(2500,0.006),(10000,0.0038)])
def cb_adv_taker(vol): return tier(vol,[(0,0.009),(10000,0.0075)])
def gem_taker(vol): return tier(vol,[(0,0.012),(10000,0.008),(25000,0.005)])
def bst_taker(vol): return 0.004 if vol<=10000 else 0.003
# book execution cost one side (half spread + $10k slippage), measured medians
KR_BOOK={'BTC':0.000207,'ETH':0.000197}   # spread_log.csv 171 samples (Dec 3 22:10 - Dec 4 23:13 MST): 2.37/2+0.88 ; 2.64/2+0.65 bps
CB_BOOK={'BTC':0.000102,'ETH':0.000114}   # 0.0/2+1.02 ; 1.0/2+0.64 bps
BST_BOOK={'BTC':0.00024,'ETH':0.00011}    # catalog book walk max (global book) 2.4 / 1.1 bps
GEM_BOOK={'BTC':0.00094,'ETH':0.00040}    # catalog median buy-walk 9.4 / 4.0 bps
BUS_BOOK={'BTC':0.00047,'ETH':0.00058}    # catalog max buy-walk 4.7 / 5.8 bps (BACKGROUND ONLY)
POP={}
for r in csv.DictReader(open('../2026-12-exchange-catalog-data/venues.csv')): POP[r['venue']]=r['popularity_signal']
def pop(key): return next((v for k,v in POP.items() if k.startswith(key)),'none gathered') or 'none gathered'

# jurisdiction status after t295u checks (see jurisdiction_attempts_log.csv)
jurisdiction={
 'Kraken':('CATALOG-REUSED (fees study)','catalog/fees study (reused); venue status per owner'),
 'Coinbase':('NO-OFFICIAL-STATE-LIST; ACCOUNT-STATUS-PER-OWNER','no official state list; UA Oct 21 2026 = any US resident; venue status per owner'),
 'Gemini':('OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','official the Owner’s jurisdiction page (catalog)'),
 'Binance.US':('OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','official supported-states list (catalog) - BACKGROUND ONLY'),
 'Bitstamp':('OFFICIAL-EXCLUSION-LIST-OMITS-jurisdiction','FAQ: United States (excluding Hawaii & Nevada)'),
 'Robinhood':('OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','all US states (catalog)'),
 'Cash App':('TERMS-ANY-US-RESIDENT; NO-STATE-LIST','ToS Dec 1 2026: any US resident; no state list published'),
 'PayPal':('TERMS-ANY-US-RESIDENT; NO-STATE-LIST','Crypto T&C May 19 2026: US residents; no state exclusion found'),
 'Venmo':('OFFICIAL-EXCLUSION-LIST-OMITS-jurisdiction','Venmo help: not available in Hawaii'),
 'Uphold':('OFFICIAL-EXCLUSION-LIST-OMITS-jurisdiction','help Nov 30 2026: NY no service, LA no new accounts'),
 'River':('OFFICIAL-EXCLUSION-LIST-OMITS-jurisdiction','help Apr 12 2026: every state except NV, NY'),
 'Strike':('OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','all 50 states (catalog)'),
 'Swan':('OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','all US residents (catalog)'),
 'eToro':('OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','official state list (catalog)'),
 'OKX US':('OFFICIAL-EXCLUSION-LIST-OMITS-jurisdiction','licences page Sep 15 2026: excludes NY + 4 territories only'),
 'Fidelity':('OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','official jurisdiction section (catalog)'),
 'Webull':('MIXED-OFFICIAL-SIGNALS','help: Coinbase executes for US customers outside NY/Guam/NMI; Webull Pay licence page has no jurisdiction row; ABA says 47 states'),
 'Public':('OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','zerohash permitted jurisdictions list names the Owner’s jurisdiction'),
 'SoFi':('OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','eligibility: 50 states + DC'),
 'Schwab':('OFFICIAL-EXCLUSION-LIST-OMITS-jurisdiction','FAQ + Oct 2026 disclosure: excludes NY, LA, territories'),
 'Crypto.com':('OFFICIAL-NAMES-jurisdiction-OR-ALL-STATES','official help Sep 15 2025 (catalog)'),
}
COINS={'Kraken':'BTC ETH SOL','Coinbase':'BTC ETH SOL','Gemini':'BTC ETH (SOL not verified)','Binance.US':'BTC ETH (SOL not verified)','Bitstamp':'BTC ETH (SOL not verified)','Robinhood':'BTC ETH SOL','Cash App':'BTC only','PayPal':'PYUSD BTC ETH LTC BCH SOL LINK','Venmo':'BTC ETH LTC BCH SOL LINK PYUSD (same as PayPal)','Uphold':'BTC listed (full list not re-verified)','River':'BTC only','Strike':'BTC only','Swan':'BTC only','eToro':'BTC listed (full list not re-verified)','OKX US':'BTC ETH SOL','Fidelity':'BTC ETH SOL','Webull':'BTC ETH SOL','Public':'BTC ETH (SOL not verified)','SoFi':'BTC ETH SOL','Schwab':'BTC ETH SOL AVAX LINK','Crypto.com':'BTC listed (full list not re-verified)'}
SUPP=lambda v,c: (c in COINS[v]) and not (c=='SOL' and 'SOL not verified' in COINS[v])

# route definitions: fee(x,mode,coin)->(fee_frac or None, fixed_usd), spread(x,mode,coin)->(frac or None,label), etc.
R=[]
def route(venue,product,fee,spread,ach,card,rec_support,rec_note,wd,sens=None,note='',modes=('one-time','recurring')):
    R.append(dict(venue=venue,product=product,fee=fee,spread=spread,ach=ach,card=card,rec_support=rec_support,rec_note=rec_note,wd=wd,sens=sens,note=note,modes=modes))
NOTREAD='not read'
route('Kraken','Pro (taker, T1 one-time; steady tier recurring)',lambda x,m,c:(kr_taker(x if m=='recurring' else 0),0),
      lambda x,m,c:(KR_BOOK.get(c),'measured (spread_log median)') if c in KR_BOOK else (None,'NOT MEASURED'),NOTREAD,NOTREAD,'no (manual order each month; API automation not explored)','maker 0.40% possible if limit fills','network-based (not read)',note='team CEX basis')
route('Kraken','app Instant Buy / Recurring',lambda x,m,c:(0.01,0),lambda x,m,c:(0.0147,'measured third-party (NYU Stern, $100-$400 BTC trades only)') ,NOTREAD,NOTREAD,'yes','1% fee','network-based (not read)',note='"small instant trades ... up to $2 instead of 1%" ambiguous; 1% used')
route('Kraken','Kraken+ ($4.99/mo) recurring',lambda x,m,c:(0.0,4.99) if x<=10000 else (None,0),lambda x,m,c:(0.0147,'measured third-party (NYU Stern, $100-$400 only)'),NOTREAD,NOTREAD,'yes','0% fee to $10k/mo; $4.99 amortized on the one monthly buy','network-based (not read)',modes=('recurring',))
route('Coinbase','Advanced (taker, Intro one-time; steady tier recurring)',lambda x,m,c:(cb_adv_taker(x if m=='recurring' else 0),0),
      lambda x,m,c:(CB_BOOK.get(c),'measured (spread_log median)') if c in CB_BOOK else (None,'NOT MEASURED'),NOTREAD,NOTREAD,'no (manual)','','network-based (not read)')
route('Coinbase','simple buy / recurring (claims)',lambda x,m,c:(cb_simple_fee(x),0),lambda x,m,c:(0.005,'claim ~0.50% (third-party)'),NOTREAD,'~3.99% (claim)','yes','same fees (claim)','network-based (not read)',
      sens=lambda x:(0.035 if x<=400 else None,'measured all-in 3.5-4.2% on $100-$400 (NYU Stern) - low end shown'),note='fees are claims; >$200 rate conflicts (1.49% vs 2.99%)')
route('Coinbase','Coinbase One Basic ($4.99/mo) recurring',lambda x,m,c:(0.0,4.99) if x<=500 else (None,0),lambda x,m,c:(0.005,'claim ~0.50%'),NOTREAD,NOTREAD,'yes','zero fee on first $500/mo; excess rule not read','network-based (not read)',modes=('recurring',))
route('Gemini','ActiveTrader (taker)',lambda x,m,c:(gem_taker(x if m=='recurring' else 0),0),lambda x,m,c:(GEM_BOOK.get(c),'measured (catalog buy-walk median)') if c in GEM_BOOK else (None,'NOT MEASURED'),NOTREAD,'debit 3.49% (claim)','no (ActiveTrader manual)','','not read')
route('Gemini','Standard Instant / Recurring',lambda x,m,c:(0.01,0),lambda x,m,c:(None,'NOT MEASURED'),NOTREAD,'debit 3.49% (claim)','yes','spread, % not published','not read',note='~1% convenience fee is a claim (10-K quote)')
route('Binance.US','Advanced (taker) - BACKGROUND ONLY',lambda x,m,c:(0.0002,0),lambda x,m,c:(BUS_BOOK.get(c),'measured (catalog, background only)') if c in BUS_BOOK else (None,'NOT MEASURED'),NOTREAD,NOTREAD,'no (Auto-Buy is a separate spread product)','','not read',note='decisions 14-16: never a cost source or verdict decider')
route('Bitstamp','Bitstamp USA (taker)',lambda x,m,c:(bst_taker(x if m=='recurring' else 0),0),lambda x,m,c:(BST_BOOK.get(c),'measured (catalog, global book max)') if c in BST_BOOK else (None,'NOT MEASURED'),'free (official)','4% Instant Purchase (official)','not verified','','variable network+processing (official, $ not read)')
route('Robinhood','app (spread only)',lambda x,m,c:(0.0,0),lambda x,m,c:(0.0096,'published example 0.96% (Jun 15 2026)'),NOTREAD,NOTREAD,'yes','0 commission; spread; may skip','not read',note='published example, actual spread varies')
route('Cash App','market buy',lambda x,m,c:(cash_mkt(x),0),lambda x,m,c:((0.0 if x>=2000 else 0.0075),'published 0-0.75%; 0 over $2k (max used)'),NOTREAD,NOTREAD,'n/a (see Auto Buy)','','standard BTC withdrawal free (official)',modes=('one-time',))
route('Cash App','Auto Buy',lambda x,m,c:(0.0,0),lambda x,m,c:(0.0,'published 0% spread'),NOTREAD,NOTREAD,'yes','0% fee, 0% spread (official)','standard BTC withdrawal free (official)',modes=('recurring',))
route('PayPal','buy / recurring',lambda x,m,c:(paypal(x),0),lambda x,m,c:(None,'NOT MEASURED'),NOTREAD,NOTREAD,'yes','fee table','network fee (displayed, $ not read)',sens=lambda x:(0.01,'~1% spread (claim)'))
route('Venmo','buy',lambda x,m,c:(paypal(x),0),lambda x,m,c:(None,'NOT MEASURED'),NOTREAD,NOTREAD,'unknown','','network fee ($ not read)',sens=lambda x:(0.01,'~1% spread (claim)'),modes=('one-time',))
route('Uphold','buy (claims)',lambda x,m,c:(0.0,0.99 if x<500 else 0),lambda x,m,c:(0.0205,'claim 2.05-2.20% (low end)'),'free (claim)',NOTREAD,'not verified','','not read',modes=('one-time',))
route('River','buy / recurring',lambda x,m,c:((0.0 if m=='recurring' else 0.01),0),lambda x,m,c:(None,'NOT MEASURED (not published separately)'),NOTREAD,NOTREAD,'yes','0% after first week','not read (instant cash withdraw 1%)')
route('Strike','buy / recurring',lambda x,m,c:((0.0 if m=='recurring' else strike(x)),0),lambda x,m,c:(0.0021,'published target 0.21%'),'direct deposit free to $20k/mo',NOTREAD,'yes','0% after first week + spread','not read',note='one-time tier assumed to count the order itself')
route('Swan','buy / recurring',lambda x,m,c:(0.01,0),lambda x,m,c:(None,'NOT MEASURED'),NOTREAD,NOTREAD,'yes','1%','BTC withdrawals free (official)')
route('eToro','buy',lambda x,m,c:(0.01,0),lambda x,m,c:(None,'NOT MEASURED'),NOTREAD,NOTREAD,'not confirmed','','not read',modes=('one-time',))
route('OKX US','spot (taker)',lambda x,m,c:(0.0035,0),lambda x,m,c:(None,'NOT MEASURED'),NOTREAD,NOTREAD,'not verified','','not read')
route('Fidelity','buy',lambda x,m,c:(0.01,0),lambda x,m,c:(None,'NOT MEASURED (not stated)'),NOTREAD,NOTREAD,'not verified','','not read',modes=('one-time',))
route('Webull','buy (spread)',lambda x,m,c:(0.0,0),lambda x,m,c:(0.01,'published 1% spread (official FAQ)'),NOTREAD,NOTREAD,'not verified','','not read',modes=('one-time',))
route('Public','buy / recurring',lambda x,m,c:((public_fee(x) if m=='one-time' else 0.0125),0),lambda x,m,c:(None,'NOT MEASURED'),NOTREAD,NOTREAD,'yes','1.25% of order','not read',note='flat amounts are max fees; thresholds per third-party restatements')
route('SoFi','buy / recurring',lambda x,m,c:(sofi(x if m=='recurring' else 0),0),lambda x,m,c:(0.001,'published max 0.10%'),'ACH (Finder; fee not read)',NOTREAD,'yes','tier by past-month volume','not read')
route('Schwab','Schwab Crypto',lambda x,m,c:(0.0075,0),lambda x,m,c:(0.0,'published zero spread'),'brokerage transfer (fee not read)','n/a','not verified','','not read',modes=('one-time',))
route('Crypto.com','app',lambda x,m,c:(None,0),lambda x,m,c:(None,'NOT MEASURED'),'free (official)','1.49% (official)','not verified','','not read',modes=('one-time',))

rows=[]
for r in R:
  for mode in r['modes']:
    for coin in ['BTC','ETH','SOL']:
      if not SUPP(r['venue'],coin): continue
      for x in SIZES:
        f,fixed=r['fee'](x,mode,coin)
        sp,splab=r['spread'](x,mode,coin)
        flags=[]
        if f is None: fee_usd=None; flags.append('fee NOT MEASURED/not applicable')
        else: fee_usd=round(f*x+fixed,4)
        if sp is None: flags.append('fee-only lower bound (spread NOT MEASURED)')
        if r['ach'].startswith('not read') or 'not read' in r['ach']: flags.append('ACH deposit fee not read ($0 used)')
        allin=None if fee_usd is None else round(fee_usd+(sp or 0)*x,4)
        wd_known = 0.0 if 'free' in r['wd'] else None
        floor = BTC_FLOOR_USD if coin=='BTC' else ETH_FLOOR_USD if coin=='ETH' else None
        wd_amort = None if allin is None else (round(allin+wd_known,4) if wd_known is not None else (round(allin+floor,4) if floor is not None else None))
        wd_lab = 'venue fee $0 (official)' if wd_known is not None else (f'network floor ${floor} added (venue fee not read; lower bound)' if floor is not None and allin is not None else 'NOT MEASURED')
        s=r['sens'](x) if r['sens'] else (None,'')
        sens_allin = None if (s[0] is None or fee_usd is None) else (round(x*s[0],4) if 'all-in' in s[1] else round(fee_usd+s[0]*x,4))
        rows.append({'venue':r['venue'],'product':r['product'],'mode':mode,'coin':coin,'size_usd':x,
          'trading_fee_usd':fee_usd,'trading_fee_pct':None if fee_usd is None else round(fee_usd/x*100,4),
          'spread_pct':None if sp is None else round(sp*100,4),'spread_source':splab,
          'deposit_ach':r['ach'],'deposit_card':r['card'],'recurring_support':r['rec_support'],'recurring_fee_note':r['rec_note'],
          'withdrawal_to_self_custody':r['wd'],
          'all_in_usd':allin,'all_in_pct':None if allin is None else round(allin/x*100,4),
          'all_in_incl_1_withdrawal_per_month_usd':wd_amort,'withdrawal_variant_note':wd_lab,
          'sensitivity_all_in_usd':sens_allin,'sensitivity_basis':s[1] if sens_allin is not None else '',
          'flags':'; '.join(flags),'coins_supported':COINS[r['venue']],'jurisdiction_status':jurisdiction[r['venue']][0],'jurisdiction_basis':jurisdiction[r['venue']][1],
          'popularity':pop(r['venue'].split()[0]),'note':r['note']})
cols=list(rows[0].keys())
with open('table1_cex_grid.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=cols); w.writeheader(); w.writerows(rows)
json.dump({'BTC_FLOOR_USD':BTC_FLOOR_USD,'ETH_FLOOR_USD':ETH_FLOOR_USD,'rows':len(rows)},open('grid_meta.json','w'),indent=1)
print(len(rows),BTC_FLOOR_USD,ETH_FLOOR_USD)
