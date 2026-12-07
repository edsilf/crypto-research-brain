import json
M_LIST=[100,250,500,1000,5000,10000]
S={'low':0.005,'central':0.015,'high':0.020}   # Kraken app spread per buy (one side)
CB_SPREAD=0.005  # claim
def kr_pro(M,side,steady=True):
    # tier by steady-state 30d volume
    if steady:
        if M>=10000: mk,tk=0.0022,0.0038
        elif M>=2500: mk,tk=0.0030,0.0060
        else: mk,tk=0.0040,0.0080
    else: mk,tk=0.0040,0.0080
    return M*(mk if side=='maker' else tk)
def book_cost(level): # one-side book execution cost fraction, BTC
    return {'low':0.02e-4,'central':2.1e-4,'high':8.1e-4}[level]
def cb_fee_simple(M,N,pct=0.0149):
    per=M/N
    if per<=10: f=0.99
    elif per<=25: f=1.49
    elif per<=50: f=1.99
    elif per<=200: f=2.99
    else: f=per*pct
    return f*N
def cb_adv(M,side):
    if M>=10000: mk,tk=0.0035,0.0075
    else: mk,tk=0.0050,0.0090
    return M*(mk if side=='maker' else tk)
rows={}
def add(name,M,cost): rows.setdefault(name,{})[M]=cost
for M in M_LIST:
    N=4.33
    for lv,s in S.items():
        add(f'Kraken app 1%+spread [{lv}]',M,M*0.01+M*s)
        add(f'Kraken+ monthly $4.99 + spread [{lv}]',M,4.99+M*s)
        add(f'Kraken+ annual $49.99 + spread [{lv}]',M,49.99/12+M*s)
    add('Kraken Pro taker T1 (0.80%) + book [central]',M,M*0.008+M*book_cost('central'))
    add('Kraken Pro maker T1 (0.40%), book 0',M,M*0.004)
    add('Kraken Pro taker steady tier + book [central]',M,kr_pro(M,'taker')+M*book_cost('central'))
    add('Kraken Pro maker steady tier, book 0',M,kr_pro(M,'maker'))
    add('Binance.US Adv taker 0.02% (book NOT MEASURED)',M,M*0.0002)
    add('Binance.US Adv maker 0% (book NOT MEASURED)',M,0.0)
    add('Coinbase simple buy, bank-funded, claim fees + 0.50% spread',M,cb_fee_simple(M,N)+M*CB_SPREAD)
    add('Coinbase simple buy, high (>$200 fee 2.99%, claim)',M,cb_fee_simple(M,N,0.0299)+M*CB_SPREAD)
    free=min(M,500); 
    add('Coinbase One Basic $4.99 + simple buy',M,4.99+max(0,M-500)*0.0149+M*CB_SPREAD)
    add('Coinbase One Preferred $29.99 + spread',M,29.99+M*CB_SPREAD)
    add('Coinbase Adv Intro taker + book~0',M,cb_adv(M,'taker'))
    add('Coinbase Adv Intro maker, book 0',M,cb_adv(M,'maker'))
json.dump(rows,open('model_out.json','w'),indent=1)
import itertools
for n,r in rows.items():
    print(f'{n:70s}',' | '.join(f'${r[M]:8.2f} {r[M]/M*100:5.2f}%' for M in M_LIST))
# sensitivity N
print('\nCoinbase simple (bank, claim) N sensitivity')
for N in [1,4.33,30.4]:
    print(N,' | '.join(f'{(cb_fee_simple(M,N)+M*CB_SPREAD)/M*100:5.2f}%' for M in M_LIST))
print('Kraken app worst-case flat $2 per buy (<$200) central spread')
for N in [1,4.33,30.4]:
    print(N,' | '.join(f'{((2*N if M/N<200 else M*0.01)+M*0.015)/M*100:5.2f}%' for M in M_LIST))
print('K+ above 10k: M=15000 central', 4.99+0.05*0+ (15000-10000)*0.01+15000*0.015, (4.99+(5000*0.01)+15000*0.015)/15000*100)
