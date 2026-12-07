import json,time,urllib.request,datetime
USDC='0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48'; ETH='0xEeeeeEeeeEeEeeEeEeEeeEEEeeeeEeeeeeeeEEeE'
WETH='0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2'; WBTC='0x2260FAC5E5542a773Aa44fBCfeDf7C193bc2C599'
UA={'User-Agent':'h2h-research/0.1','content-type':'application/json'}
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
def post(u,b):
    return json.load(urllib.request.urlopen(urllib.request.Request(u,data=json.dumps(b).encode(),headers=UA),timeout=30))
now=lambda: datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S MST')
out={'gas':{},'paraswap':[],'cow':[],'ref':{}}
g=post('https://ethereum-rpc.publicnode.com',{"jsonrpc":"2.0","id":1,"method":"eth_gasPrice","params":[]})
out['gas']={'time':now(),'eth_gasPrice_wei':int(g['result'],16),'gwei':int(g['result'],16)/1e9,'src':'ethereum-rpc.publicnode.com eth_gasPrice'}
cg=get('https://api.coingecko.com/api/v3/simple/price?ids=ethereum,bitcoin&vs_currencies=usd')
out['ref']={'time':now(),'coingecko':cg,'note':'Data by CoinGecko'}
for dest,dd,name in [(ETH,18,'ETH'),(WBTC,8,'WBTC')]:
  for usd in [100,1000,10000]:
    u=f'https://api.paraswap.io/prices?srcToken={USDC}&destToken={dest}&amount={usd*10**6}&srcDecimals=6&destDecimals={dd}&side=SELL&network=1&version=6.2&partner=h2h-research'
    try:
        r=get(u)['priceRoute']
        out['paraswap'].append({'time':now(),'pair':'USDC->'+name,'usd_in':usd,'dest_amount':int(r['destAmount'])/10**dd,'destUSD':float(r['destUSD']),'srcUSD':float(r['srcUSD']),'gasCostUSD':float(r.get('gasCostUSD',0)),'gasCost':r.get('gasCost'),'route':[s['exchange'] for x in r['bestRoute'] for sw in x['swaps'] for s in sw['swapExchanges']]})
    except Exception as e: out['paraswap'].append({'time':now(),'pair':'USDC->'+name,'usd_in':usd,'error':str(e)})
    time.sleep(1.2)
    b={"sellToken":USDC,"buyToken":WETH if name=='ETH' else WBTC,"from":"0x0000000000000000000000000000000000000000","receiver":"0x0000000000000000000000000000000000000000","kind":"sell","sellAmountBeforeFee":str(usd*10**6),"partiallyFillable":False,"signingScheme":"eip712","onchainOrder":False,"appData":"0x0000000000000000000000000000000000000000000000000000000000000000","priceQuality":"optimal"}
    try:
        r=post('https://api.cow.fi/mainnet/api/v1/quote',b)['quote']
        out['cow'].append({'time':now(),'pair':'USDC->'+name,'usd_in':usd,'buy_amount':int(r['buyAmount'])/10**dd,'fee_amount_usdc':int(r['feeAmount'])/1e6,'sell_after_fee':int(r['sellAmount'])/1e6})
    except Exception as e:
        msg=getattr(e,'read',lambda:b'')().decode()[:300]
        out['cow'].append({'time':now(),'pair':'USDC->'+name,'usd_in':usd,'error':str(e)+' '+msg})
    time.sleep(1.2)
json.dump(out,open('swap_quotes.json','w'),indent=1)
print(json.dumps(out,indent=1)[:6000])
