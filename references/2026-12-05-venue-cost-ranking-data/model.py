#!/usr/bin/env python3
"""Venue cost model for 2026-12-05-venue-cost-ranking.md.
Cost per month = subscription (monthly) + sum over buys of [fee(b) + spread*b] where b = budget/n.
Fee tiers use the MONTHLY budget as steady-state volume. One-time rows use a new account's lowest tier.
Status per component: M measured, P published by venue, C third-party claim, NM not measured -> LB (lower bound).
No spread is invented: NM spread contributes 0 and the row is flagged LB (shown with >=).
Written 2026-12-05 by the Crypto Researcher. Research only.
"""
import csv, json, sys, os
OUT = os.path.dirname(os.path.abspath(__file__))
BUDGETS = [50, 100, 250, 500, 1000, 2500, 5000, 10000]
ONE_TIME = [25, 100, 500, 1000, 5000, 10000]
BTC_PRICE = 44858.0   # CoinGecko snapshot used in head-to-head (00:07 MST Dec 5)

# spread in percent (one side) by coin: (pct, status). NM => (0.0,'NM')
NM = (0.0, 'NM')
def bk(btc, eth):  # order-book costs
    return {'BTC': (btc, 'M'), 'ETH': (eth, 'M'), 'SOL': NM}
def allc(p, s, coins=('BTC', 'ETH', 'SOL')):
    return {c: (p, s) for c in coins}

def coinbase_simple_fee(b):  # third-party claimed flat/pct schedule, bank-funded
    if b <= 10: return 0.99
    if b <= 25: return 1.49
    if b <= 50: return 1.99
    if b <= 200: return 2.99
    return 0.0149 * b
def public_manual_fee(b):    # Public/zerohash official ladder (Sep 1, 2026)
    for hi, f in ((10, .49), (25, .69), (50, 1.19), (100, 1.69), (250, 3.29), (500, 6.29)):
        if b <= hi: return f
    return 0.0125 * b
def paypal_pct(b):           # band edges inferred from the head-to-head grid (2.20/2.00/1.80/1.50)
    return 2.2 if b < 100 else 2.0 if b < 500 else 1.8 if b < 5000 else 1.5
def cash_market_pct(b):
    return 2.0 if b < 500 else 1.5 if b < 1000 else 0.9 if b < 2000 else 0.0
def cash_market_spread(b):
    return 0.75 if b < 2000 else 0.0

PLANS = []
def plan(id, venue, name, kind, coins, fee, sub=0.0, sub_label='', modes=('one', 'm1', 'w4'), fee_status='P',
         fee_known=True, notes='', sub_basis=''):
    """fee(b, B, mode) -> USD fee for ONE buy of size b when monthly budget is B (mode: 'one','m1','w4').
    coins: {coin:(spread_pct,status)}. kind: 'order-book'|'app'|'recurring'|'sub'."""
    PLANS.append(dict(id=id, venue=venue, name=name, kind=kind, coins=coins, fee=fee, sub=sub, sub_label=sub_label,
                      modes=modes, fee_status=fee_status, fee_known=fee_known, notes=notes, sub_basis=sub_basis))

# ---- order books ----
def pct(p): return lambda b, B, m: b * p / 100.0
plan('BUS-T', 'Binance.US', 'Advanced taker (0.02%)', 'order-book', {'BTC': (0.047, 'M'), 'ETH': (0.058, 'M')}, pct(0.02))
plan('BUS-M', 'Binance.US', 'Advanced maker (0%, limit order)', 'order-book', {'BTC': (0.0, 'P'), 'ETH': (0.0, 'P')}, pct(0.0),
     notes='resting limit order, fill not guaranteed; no spread crossed')
def kr_taker(b, B, m):
    t = 0.80 if (m == 'one' or B < 2500) else 0.60 if B < 10000 else 0.38
    return b * t / 100
def kr_maker(b, B, m):
    t = 0.40 if (m == 'one' or B < 2500) else 0.30 if B < 10000 else 0.22
    return b * t / 100
plan('KRP-T', 'Kraken', 'Pro taker (tiered by 30-day volume)', 'order-book', bk(0.0207, 0.0197), kr_taker)
plan('KRP-M', 'Kraken', 'Pro maker (limit order)', 'order-book', {'BTC': (0.0, 'P'), 'ETH': (0.0, 'P'), 'SOL': (0.0, 'P')}, kr_maker,
     notes='resting limit order, fill not guaranteed')
def cb_taker(b, B, m): return b * (0.75 if (m != 'one' and B >= 10000) else 0.90) / 100
def cb_maker(b, B, m): return b * (0.35 if (m != 'one' and B >= 10000) else 0.50) / 100
plan('CBA-T', 'Coinbase', 'Advanced taker (Intro 0.90%, 0.75% from $10k/mo)', 'order-book', bk(0.0102, 0.0114), cb_taker)
plan('CBA-M', 'Coinbase', 'Advanced maker (limit order)', 'order-book', {'BTC': (0.0, 'P'), 'ETH': (0.0, 'P'), 'SOL': (0.0, 'P')}, cb_maker,
     notes='resting limit order, fill not guaranteed')
def gem_taker(b, B, m): return b * (0.80 if (m != 'one' and B >= 10000) else 1.20) / 100
plan('GEM-T', 'Gemini', 'ActiveTrader taker (1.20%, 0.80% from $10k/mo)', 'order-book', {'BTC': (0.094, 'M'), 'ETH': (0.040, 'M')}, gem_taker)
plan('BST-T', 'Bitstamp USA', 'spot taker (0.40%)', 'order-book', {'BTC': (0.024, 'M'), 'ETH': (0.011, 'M')}, pct(0.40))
plan('OKX-T', 'OKX US', 'spot taker (0.35%)', 'order-book', {'BTC': NM, 'ETH': NM, 'SOL': NM}, pct(0.35))
def cdc_ex(b, B, m): return b * (0.40 if (m != 'one' and B >= 10000) else 0.50) / 100
plan('CDX-T', 'Crypto.com', 'Exchange taker (0.50%, 0.40% from $10k/mo)', 'order-book', {'BTC': NM, 'ETH': NM, 'SOL': NM}, cdc_ex,
     notes='US Exchange; order-book spread NOT MEASURED (API terms 13.2 not used)')
plan('SCH', 'Schwab Crypto', 'buy (0.75%, zero spread published)', 'order-book', {'BTC': (0.0, 'P'), 'ETH': (0.0, 'P'), 'SOL': (0.0, 'P')}, pct(0.75))

# ---- apps / brokers ----
plan('RH-MM', 'Robinhood', 'app, market-maker routing (spread only)', 'app', allc(0.96, 'P'), pct(0.0),
     notes='0.96% is Robinhood\'s published example buy spread (Jun 15, 2026), not a measurement')
def rh_ex(b, B, m): return b * (0.75 if (m != 'one' and 10000 <= B < 50000) else 0.95) / 100
plan('RH-EX', 'Robinhood', 'app, exchange routing standard fee (0.95%, 0.75% from $10k/mo)', 'app', {'BTC': NM, 'ETH': NM, 'SOL': NM}, rh_ex,
     notes='partner exchanges Bitstamp USA / EDX; book cost NOT MEASURED here')
plan('CSH-AB', 'Cash App', 'Auto Buy (Auto Invest, 0% fee, spread-free)', 'recurring', {'BTC': (0.0, 'P')}, pct(0.0), modes=('m1', 'w4'))
plan('CSH-MB', 'Cash App', 'market buy (2.0/1.5/0.9/0% by order size + spread up to 0.75%)', 'app', None,
     lambda b, B, m: b * cash_market_pct(b) / 100, notes='spread = published maximum 0.75% under $2,000; 0% at $2,000+')
PLANS[-1]['coins'] = {'BTC': (0.75, 'P')}
PLANS[-1]['spread_fn'] = cash_market_spread
plan('STR-R', 'Strike', 'recurring buy (0% after first purchase; spread target 0.21%)', 'recurring', {'BTC': (0.21, 'P')}, pct(0.0), modes=('m1', 'w4'),
     notes='first purchase is charged 0.89%; spread figure is a published target, not measured')
plan('STR-I', 'Strike', 'instant buy (0.89%, 0.79% from $5k/mo; spread target 0.21%)', 'app', {'BTC': (0.21, 'P')},
     lambda b, B, m: b * (0.79 if (m != 'one' and B >= 5000) or (m == 'one' and b >= 5000) else 0.89) / 100)
plan('RIV-R', 'River', 'recurring buy (0% after first week)', 'recurring', {'BTC': NM}, pct(0.0), modes=('m1', 'w4'),
     notes='spread NOT MEASURED; first order charged 1%')
plan('RIV-I', 'River', 'one-time buy (1.00%)', 'app', {'BTC': NM}, pct(1.0))
plan('SWN', 'Swan', 'buy (1.00%; first $250 of a new client free)', 'recurring', {'BTC': NM}, pct(1.0),
     notes='spread NOT MEASURED; daily/weekly/monthly recurring exists')
plan('ETO', 'eToro (US)', 'crypto buy (1.00% per position)', 'app', {'BTC': NM, 'ETH': NM, 'SOL': NM}, pct(1.0),
     notes='coin list beyond BTC not verified; spread NOT MEASURED')
plan('WBL', 'Webull', 'crypto buy (1.00% spread, no fee)', 'app', allc(1.0, 'P'), pct(0.0))
plan('FID', 'Fidelity Crypto', 'buy (1.00% fee)', 'app', {'BTC': NM, 'ETH': NM, 'SOL': NM}, pct(1.0), notes='spread NOT MEASURED')
plan('PUB-M', 'Public', 'manual order (flat ladder to $500, 1.25% above)', 'app', {'BTC': NM, 'ETH': NM}, lambda b, B, m: public_manual_fee(b),
     notes='spread NOT MEASURED')
plan('PUB-R', 'Public', 'recurring investment plan (1.25%)', 'recurring', {'BTC': NM, 'ETH': NM}, pct(1.25), modes=('m1', 'w4'), notes='spread NOT MEASURED')
def sofi_pct(B, m): return 1.90 if (m == 'one' or B < 1000) else 1.50 if B < 5000 else 1.25 if B < 10000 else 0.90
plan('SOFI', 'SoFi', 'buy / recurring (1.90 / 1.50 / 1.25 / 0.90% by monthly volume + spread up to 0.10%)', 'app', allc(0.10, 'P'),
     lambda b, B, m: b * sofi_pct(B, m) / 100)
plan('PP', 'PayPal', 'buy / recurring (fee ladder 2.20-1.50%)', 'app', {'BTC': NM, 'ETH': NM, 'SOL': NM}, lambda b, B, m: b * paypal_pct(b) / 100,
     notes='quote also includes an unpublished conversion spread (NOT MEASURED)')
plan('VNM', 'Venmo', 'buy (fee ladder 2.20-1.50%)', 'app', {'BTC': NM, 'ETH': NM, 'SOL': NM}, lambda b, B, m: b * paypal_pct(b) / 100, modes=('one',),
     notes='same ladder as PayPal; recurring not verified')
plan('UPH', 'Uphold', 'buy (all-in 2.05% low end of 2.05-2.20%, plus $0.99 under $500)', 'app', {'BTC': (2.05, 'P'), 'ETH': (2.05, 'P')},
     lambda b, B, m: 0.99 if b < 500 else 0.0)
plan('KR-APP', 'Kraken', 'app Instant Buy / Recurring (1% + measured spread 1.47%)', 'app', allc(1.47, 'C'), pct(1.0),
     notes='1.47% is one third-party measurement (NYU Stern, $100-$400 BTC orders) applied to all coins')
plan('CB-S', 'Coinbase', 'simple buy / recurring (claimed fees + 0.50% claimed spread)', 'app', allc(0.50, 'C'), lambda b, B, m: coinbase_simple_fee(b),
     fee_status='C', notes='fee ladder and spread are third-party claims; Coinbase publishes no percentage')
plan('GEM-S', 'Gemini', 'Standard Instant / Recurring (~1% convenience fee claim, spread unpublished)', 'app', {'BTC': NM, 'ETH': NM},
     pct(1.0), fee_status='C', notes='~1% is a claim (10-K quote)')
plan('CDC-APP', 'Crypto.com', 'app buy (US fee NOT PUBLISHED; spread NOT MEASURED)', 'app', {'BTC': NM, 'ETH': NM, 'SOL': NM}, pct(0.0), fee_known=False,
     fee_status='NM', notes='US terms: admin fee shown in trade preview, no percentage; spread unpublished. Lower bound is 0')


# ---- more limit (maker) orders ----
plan('GEM-M', 'Gemini', 'ActiveTrader maker (0.60%, 0.40% from $10k/mo; limit order)', 'order-book', {'BTC': (0.0, 'P'), 'ETH': (0.0, 'P')},
     lambda b, B, m: b * (0.40 if (m != 'one' and B >= 10000) else 0.60) / 100, notes='resting limit order, fill not guaranteed')
plan('BST-M', 'Bitstamp USA', 'spot maker (0.30%; limit order)', 'order-book', {'BTC': (0.0, 'P'), 'ETH': (0.0, 'P')}, pct(0.30),
     notes='resting limit order, fill not guaranteed')
plan('OKX-M', 'OKX US', 'spot maker (0.20%; limit order)', 'order-book', {'BTC': (0.0, 'P'), 'ETH': (0.0, 'P'), 'SOL': (0.0, 'P')}, pct(0.20),
     notes='resting limit order, fill not guaranteed')
plan('CDX-M', 'Crypto.com', 'Exchange maker (0.25%, 0.20% from $10k/mo; limit order)', 'order-book', {'BTC': (0.0, 'P'), 'ETH': (0.0, 'P'), 'SOL': (0.0, 'P')},
     lambda b, B, m: b * (0.20 if (m != 'one' and B >= 10000) else 0.25) / 100, notes='resting limit order, fill not guaranteed')
plan('RH-EXM', 'Robinhood', 'app, exchange routing reduced fee (0.50%, 0.35% from $10k/mo; limit order)', 'order-book', {'BTC': (0.0, 'P'), 'ETH': (0.0, 'P'), 'SOL': (0.0, 'P')},
     lambda b, B, m: b * (0.35 if (m != 'one' and 10000 <= B < 50000) else 0.50) / 100, notes='resting limit order on Bitstamp, fill not guaranteed')

# ---- subscriptions ----
def kr_plus(b, B, m):  # 0% up to $10k/mo, excess 1%
    return 0.0
plan('KR+', 'Kraken', 'Kraken+ monthly ($4.99): app fee waived up to $10k/mo, spread stays', 'sub', allc(1.47, 'C'),
     lambda b, B, m: 0.01 * max(0.0, B - 10000) / (B / b),   # excess portion per buy
     sub=4.99, modes=('m1', 'w4', 'one'), notes='1% fee only on volume above $10,000')
plan('KR+A', 'Kraken', 'Kraken+ annual ($49.99/yr = $4.17/mo)', 'sub', allc(1.47, 'C'),
     lambda b, B, m: 0.01 * max(0.0, B - 10000) / (B / b), sub=49.99 / 12, modes=('m1', 'w4'))
def cbone_fee(limit):
    def f(b, B, m):
        vol = B if m != 'one' else b
        excess = max(0.0, vol - limit)
        # excess volume charged at the claimed simple-buy fee; spread-free of subscription
        n = B / b
        if limit is None: return 0.0
        return (coinbase_simple_fee(b) * (excess / vol) if vol > 0 else 0.0)
    return f
plan('CB1-B', 'Coinbase', 'Coinbase One Basic ($4.99): zero fee up to $500/mo, spread stays', 'sub', allc(0.50, 'C'), cbone_fee(500), sub=4.99, fee_status='C',
     notes='volume above $500 charged at claimed simple-buy fee; spread 0.50% claimed')
plan('CB1-BA', 'Coinbase', 'Coinbase One Basic annual ($49.99/yr)', 'sub', allc(0.50, 'C'), cbone_fee(500), sub=49.99 / 12, fee_status='C', modes=('m1', 'w4'))
plan('CB1-P', 'Coinbase', 'Coinbase One Preferred ($29.99): zero fee up to $10,000/mo', 'sub', allc(0.50, 'C'), cbone_fee(10000), sub=29.99, fee_status='C')
plan('CB1-PR', 'Coinbase', 'Coinbase One Premium ($299.99): zero fee, unlimited', 'sub', allc(0.50, 'C'), cbone_fee(1e12), sub=299.99, fee_status='C')
def cbp_adv(b, B, m):  # Advanced taker with Preferred 25% rebate up to $100/mo (rebate shared across buys)
    t = 0.75 if (m != 'one' and B >= 10000) else 0.90
    fee = b * t / 100
    n = B / b
    rebate_total = min(100.0, 0.25 * (B * t / 100))
    return fee - rebate_total / n
plan('CB1-PA', 'Coinbase', 'Coinbase One Preferred ($29.99) + Advanced taker (25% rebate, max $100/mo)', 'sub', bk(0.0102, 0.0114), cbp_adv, sub=29.99)
plan('CDC-L+', 'Crypto.com', 'Level Up Plus ($4.99): zero trading fees to $20k/mo; spread NOT MEASURED', 'sub', {'BTC': NM, 'ETH': NM, 'SOL': NM}, pct(0.0), sub=4.99,
     fee_known=True, notes='page footnote: "Other transaction fees and spread may still apply"')
plan('CDC-LP', 'Crypto.com', 'Level Up Pro ($29.99): zero trading fees to $50k/mo; spread NOT MEASURED', 'sub', {'BTC': NM, 'ETH': NM, 'SOL': NM}, pct(0.0), sub=29.99)
plan('CDC-LPA', 'Crypto.com', 'Level Up Pro annual ($299.90/yr = $24.99/mo)', 'sub', {'BTC': NM, 'ETH': NM, 'SOL': NM}, pct(0.0), sub=299.90 / 12, modes=('m1', 'w4'))
def sofi_plus(b, B, m):
    # 1% crypto match as rewards points (1 pt = 1 cent), on net eligible buys funded from SoFi Bank, before withdrawals
    return b * sofi_pct(B, m) / 100 - b * 0.01
plan('SOFI+', 'SoFi', 'SoFi Plus ($10): 1% crypto match in points on SoFi Bank-funded buys (before withdrawals)', 'sub', allc(0.10, 'P'), sofi_plus, sub=10.0,
     notes='match is on net buys: buys minus cash/crypto withdrawn that month; lifetime cap $250,000')
def eto_p(b, B, m):
    t = 0.95 if (m == 'one' or B <= 10000) else 0.90
    return b * t / 100
plan('ETO-P', 'eToro', 'Club subscription $4.99 (Platinum): 0.95% instead of 1.00% (international fee page)', 'sub', {'BTC': NM, 'ETH': NM, 'SOL': NM}, eto_p, sub=4.99,
     notes='US page shows flat 1%; whether the subscription and Platinum rates apply to US accounts is unconfirmed')
plan('RHG', 'Robinhood', 'Robinhood Gold ($5): no crypto fee change found; market-maker routing', 'sub', allc(0.96, 'P'), pct(0.0), sub=5.0, modes=('m1', 'w4', 'one'))

LIMIT_IDS = {'BUS-M','KRP-M','CBA-M','GEM-M','BST-M','OKX-M','CDX-M','RH-EXM'}
for _p in PLANS:
    _p['order'] = 'limit' if _p['id'] in LIMIT_IDS else 'market'

def cost(p, coin, mode, B):
    """-> (total_usd, basis) for plan p, coin, mode in {'one','m1','w4'} and budget B."""
    spct, sstat = p['coins'][coin]
    n = 1 if mode in ('one', 'm1') else 4
    b = B / n
    fee = p['fee'](b, B, mode) * n
    sfn = p.get('spread_fn')
    sp_pct = sfn(b) if sfn else spct
    total = fee + b * sp_pct / 100.0 * n + p['sub']
    lb = (sstat == 'NM') or (not p['fee_known'])
    basis = 'LB' if lb else ('C' if (sstat == 'C' or p['fee_status'] == 'C') else ('M' if sstat == 'M' else 'P'))
    return total, basis

def run():
    rows = []
    for p in PLANS:
        for coin, sp in (p['coins'] or {}).items():
            spct, sstat = sp
            for mode in p['modes']:
                budgets = ONE_TIME if mode == 'one' else BUDGETS
                for B in budgets:
                    n = 1 if mode in ('one', 'm1') else 4
                    b = B / n
                    fee = p['fee'](b, B, mode) * n
                    sfn = p.get('spread_fn')
                    sp_pct = sfn(b) if sfn else spct
                    spread = b * sp_pct / 100.0 * n
                    sub = p['sub']
                    total = fee + spread + sub
                    lb = (sstat == 'NM') or (not p['fee_known'])
                    basis = 'LB' if lb else ('C' if (sstat == 'C' or p['fee_status'] == 'C') else ('M' if sstat == 'M' else 'P'))
                    rows.append(dict(plan_id=p['id'], venue=p['venue'], plan=p['name'], kind=p['kind'], coin=coin,
                                     mode={'one': 'one-time', 'm1': 'monthly-1-buy', 'w4': 'weekly-4-buys'}[mode],
                                     budget_usd=B, buys=n, fee_usd=round(fee, 4), spread_usd=round(spread, 4), sub_usd=round(sub, 4),
                                     total_usd=round(total, 4), total_pct=round(total / B * 100, 4), basis=basis,
                                     spread_status=sstat, fee_status=p['fee_status'], notes=p['notes']))
    return rows

if __name__ == '__main__':
    rows = run()
    with open(os.path.join(OUT, 'cost_grid.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print(len(rows), 'rows;', len(PLANS), 'plans')
