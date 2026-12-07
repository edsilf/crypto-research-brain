#!/usr/bin/env python3
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as M
OUT = os.path.dirname(os.path.abspath(__file__))
P = {p['id']: p for p in M.PLANS}
MODE = {'m1': 'monthly (1 buy)', 'w4': 'weekly (4 buys)', 'one': 'one-time'}

def grid(coin, mode, budgets, order=None, kinds=None):
    rows = []
    for p in M.PLANS:
        if coin not in p['coins'] or mode not in p['modes']: continue
        if order and p['order'] != order: continue
        r = {'p': p, 'vals': {}}
        for B in budgets:
            r['vals'][B], r['basis'] = M.cost(p, coin, mode, B)
        rows.append(r)
    return rows

def fmt_usd(x):
    return f"${x:,.2f}"
def fmt_pct(x, lb=False):
    s = f"{x:.2f}%" if x >= 0.0095 or x == 0 else f"{x:.3f}%"
    return ('≥' + s) if lb else s

def rank_table(coin, mode, budgets, sortB, order='market', show_usd=False, limit=None):
    rows = grid(coin, mode, budgets, order)
    rows.sort(key=lambda r: (r['vals'][sortB] / sortB, r['p']['id']))
    out = []
    hdr = '| Rank | Venue | Plan | Basis | ' + ' | '.join(('$%s' % f"{B:,}") for B in budgets) + ' |'
    out.append(hdr)
    out.append('|---:|---|---|---|' + '---:|' * len(budgets))
    k = 0
    for r in rows:
        p = r['p']
        _, basis = M.cost(p, coin, mode, sortB)
        lb = basis == 'LB'
        if not lb: k += 1
        cells = []
        for B in budgets:
            tot, bs = M.cost(p, coin, mode, B)
            pc = tot / B * 100
            cells.append(f"{fmt_pct(pc, bs=='LB')}" + (f" ({fmt_usd(tot)})" if show_usd else ''))
        sub = ' **[subscription]**' if p['sub'] > 0 else ''
        out.append(f"| {'—' if lb else k} | {p['venue']} | {p['name']}{sub} | {basis} | " + ' | '.join(cells) + ' |')
        if limit and len(out) - 2 >= limit: break
    return '\n'.join(out)

def usd_table(coin, mode, budgets, ids):
    out = ['| Plan | Basis | ' + ' | '.join('$%s' % f"{B:,}" for B in budgets) + ' |', '|---|---|' + '---:|' * len(budgets)]
    for i in ids:
        p = P[i]
        if coin not in p['coins'] or mode not in p['modes']: continue
        cells = []
        for B in budgets:
            tot, bs = M.cost(p, coin, mode, B)
            cells.append(('≥' if bs == 'LB' else '') + fmt_usd(tot))
        _, bs = M.cost(p, coin, mode, budgets[0])
        out.append(f"| {p['venue']}: {p['name']} | {bs} | " + ' | '.join(cells) + ' |')
    return '\n'.join(out)

# ---------- break-evens ----------
XS = np.unique(np.concatenate([np.arange(10, 1000, 5), np.arange(1000, 60000, 25)]))
def crossing(a_id, b_id, coin, mode):
    """lowest budget at/after which plan A (with sub) costs less than plan B and stays less through the scan range, plus info."""
    a, b = P[a_id], P[b_id]
    diff = []
    for B in XS:
        ca, _ = M.cost(a, coin, mode, float(B))
        cb, _ = M.cost(b, coin, mode, float(B))
        diff.append(ca - cb)
    diff = np.array(diff)
    below = diff < -1e-9
    if not below.any(): return None, diff
    # first budget from which it stays below until end
    idx = None
    for i in range(len(XS)):
        if below[i:].all(): idx = i; break
    if idx is None:  # intermittent: report first below
        idx = int(np.argmax(below))
        return ('intermittent from $%d' % XS[idx]), diff
    return float(XS[idx]), diff

PAIRS = [
    ('KR+', 'KR-APP', 'Kraken+ monthly ($4.99) vs Kraken app, no subscription'),
    ('KR+A', 'KR-APP', 'Kraken+ annual ($4.17/mo) vs Kraken app, no subscription'),
    ('CB1-B', 'CB-S', 'Coinbase One Basic ($4.99) vs Coinbase simple buy, no subscription'),
    ('CB1-BA', 'CB-S', 'Coinbase One Basic annual ($4.17/mo) vs Coinbase simple buy'),
    ('CB1-P', 'CB-S', 'Coinbase One Preferred ($29.99) vs Coinbase simple buy'),
    ('CB1-P', 'CB1-B', 'Coinbase One Preferred vs Coinbase One Basic'),
    ('CB1-PR', 'CB-S', 'Coinbase One Premium ($299.99) vs Coinbase simple buy'),
    ('CB1-PR', 'CB1-P', 'Coinbase One Premium vs Coinbase One Preferred'),
    ('CB1-PA', 'CBA-T', 'Coinbase One Preferred + Advanced (25% rebate) vs Advanced taker, no subscription'),
    ('SOFI+', 'SOFI', 'SoFi Plus ($10, 1% match intact) vs SoFi, no subscription'),
    ('ETO-P', 'ETO', 'eToro Club subscription ($4.99, international Platinum rate) vs eToro 1%'),
    ('RHG', 'RH-MM', 'Robinhood Gold ($5) vs Robinhood, no subscription'),
]
def cheapest_nosub(coin, mode, B, order='market', exclude_lb=True):
    best = None
    for p in M.PLANS:
        if p['sub'] > 0 or coin not in p['coins'] or mode not in p['modes'] or p['order'] != order: continue
        c, bs = M.cost(p, coin, mode, B)
        if exclude_lb and bs == 'LB': continue
        if best is None or c < best[0]: best = (c, p['id'])
    return best
def vs_cheapest(sub_id, coin, mode):
    p = P[sub_id]
    wins = []
    for B in XS:
        c, bs = M.cost(p, coin, mode, float(B))
        ch = cheapest_nosub(coin, mode, float(B))
        if ch and c < ch[0] - 1e-9: wins.append(float(B))
    return (min(wins), max(wins)) if wins else None

def build_breakevens():
    res = []
    for a, b, label in PAIRS:
        row = {'a': a, 'b': b, 'label': label}
        for mode in ('m1', 'w4'):
            x, _ = crossing(a, b, 'BTC', mode)
            row[mode] = x
        res.append(row)
    sub_ids = [p['id'] for p in M.PLANS if p['sub'] > 0]
    vc = {}
    for i in sub_ids:
        vc[i] = {m: (vs_cheapest(i, 'BTC', m) if 'BTC' in P[i]['coins'] and m in P[i]['modes'] else None) for m in ('m1', 'w4')}
    return res, vc

if __name__ == '__main__':
    be, vc = build_breakevens()
    json.dump({'pairs': be, 'vs_cheapest_nosub_BTC': vc, 'scan': 'budgets $10..$60,000/month'}, open(os.path.join(OUT, 'breakevens.json'), 'w'), indent=1)
    for r in be: print(r)
    print(vc)
