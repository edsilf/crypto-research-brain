#!/usr/bin/env python3
import os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import model as M
import analysis as A
P = {p['id']: p for p in M.PLANS}
CH = '<brain-root>/findings/fees-venues-subscriptions/charts'
os.makedirs(CH, exist_ok=True)
BUD = M.BUDGETS

def series(pid, coin='BTC', mode='m1', xs=BUD):
    p = P[pid]
    return [M.cost(p, coin, mode, float(B))[0] for B in xs]

# ---- chart (a): monthly $ cost by budget, top options, subs dashed ----
top_plain = ['BUS-T', 'CSH-AB', 'STR-R', 'BST-T', 'SCH', 'KRP-T', 'CBA-T', 'RH-MM', 'WBL', 'SOFI']
subs = [('KR+', 'Kraken+ ($4.99)'), ('CB1-B', 'Coinbase One Basic ($4.99)'), ('SOFI+', 'SoFi Plus ($10)'), ('CB1-P', 'Coinbase One Preferred ($29.99)')]
fig, ax = plt.subplots(figsize=(12, 7.5))
cm = plt.get_cmap('tab10')
for i, pid in enumerate(top_plain):
    p = P[pid]
    lab = f"{p['venue']}: {p['name'].split(' (')[0]}"
    ax.plot(BUD, series(pid), marker='o', ms=4, lw=2, color=cm(i), label=lab)
cm2 = plt.get_cmap('Dark2')
for j, (pid, lab) in enumerate(subs):
    ax.plot(BUD, series(pid), marker='s', ms=4, lw=2, ls='--', color=cm2(j), label=lab + ' [subscription]')
ax.set_xscale('log'); ax.set_yscale('symlog', linthresh=1.0)
ax.set_xticks(BUD); ax.set_xticklabels([f"${b:,}" for b in BUD])
ax.set_yticks([0, 0.5, 1, 2, 5, 10, 25, 50, 100, 250]); ax.set_yticklabels(['$0', '$0.50', '$1', '$2', '$5', '$10', '$25', '$50', '$100', '$250'])
ax.set_xlabel('Monthly Bitcoin budget (one buy a month)'); ax.set_ylabel('Total cost per month in dollars (fee + spread + subscription)')
ax.set_title('Bitcoin: monthly cost in dollars by budget. Top options (solid) and subscription plans (dashed)\nSpreads: measured or published where marked in the report; Dec 5, 2026', fontsize=12)
ax.grid(True, which='both', alpha=0.3); ax.legend(fontsize=8, loc='upper left', ncol=2)
fig.text(0.01, 0.005, 'Venues whose spread is NOT MEASURED (River, Swan, OKX US, Crypto.com, eToro, Public, PayPal, Fidelity) are not drawn; see ranked table for their fee-only lower bounds. Kraken Pro/Coinbase Advanced are market (taker) orders.', fontsize=7)
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig(f'{CH}/a_monthly_cost_by_budget.png', dpi=140); plt.close(fig)

# ---- chart (b): ranked bars at $500/month, BTC ----
SHORT = {'BUS-T':'Binance.US Advanced taker','CSH-AB':'Cash App Auto Buy','STR-R':'Strike recurring buy','RIV-R':'River recurring buy',
 'OKX-T':'OKX US spot taker','BST-T':'Bitstamp USA taker','CDX-T':'Crypto.com Exchange taker','SCH':'Schwab Crypto','KRP-T':'Kraken Pro taker',
 'CBA-T':'Coinbase Advanced taker','RH-EX':'Robinhood exchange routing','RH-MM':'Robinhood app (market-maker routing)','CDC-APP':'Crypto.com app',
 'CDC-L+':'Crypto.com Level Up Plus $4.99','CDC-LP':'Crypto.com Level Up Pro $29.99','CDC-LPA':'Crypto.com Level Up Pro annual','ETO':'eToro (US) buy',
 'FID':'Fidelity Crypto buy','GEM-S':'Gemini Standard Instant/Recurring','RIV-I':'River one-time buy','SWN':'Swan buy','WBL':'Webull buy',
 'STR-I':'Strike instant buy','PUB-R':'Public recurring plan','PUB-M':'Public manual order','GEM-T':'Gemini ActiveTrader taker',
 'CB1-BA':'Coinbase One Basic annual','CB1-B':'Coinbase One Basic $4.99','PP':'PayPal buy','ETO-P':'eToro Club subscription $4.99','RHG':'Robinhood Gold $5',
 'CB-S':'Coinbase simple buy','SOFI':'SoFi buy / recurring','UPH':'Uphold buy','CSH-MB':'Cash App market buy','KR+A':'Kraken+ annual',
 'KR+':'Kraken+ monthly $4.99','KR-APP':'Kraken app Instant Buy / Recurring','SOFI+':'SoFi Plus $10','CB1-P':'Coinbase One Preferred $29.99',
 'CB1-PA':'Coinbase One Preferred + Advanced','CB1-PR':'Coinbase One Premium $299.99','VNM':'Venmo buy'}
rows = A.grid('BTC', 'm1', [500], order='market')
rows.sort(key=lambda r: (r['vals'][500] / 500, r['p']['id']))
labs, vals, cols, hatches = [], [], [], []
colmap = {'M': '#2a9d8f', 'P': '#2a9d8f', 'C': '#e9c46a', 'LB': '#b0b0b0'}
CAP = 8.0
for r in rows:
    p = r['p']; tot, bs = M.cost(p, 'BTC', 'm1', 500)
    labs.append(f"{p['venue']}: {SHORT.get(p['id'], p['name'][:40])}" + (' (≥ lower bound)' if bs == 'LB' else '') if p['venue'] not in SHORT.get(p['id'], '') else SHORT.get(p['id'], p['name'][:40]) + (' (≥ lower bound)' if bs == 'LB' else ''))
    vals.append(tot / 500 * 100); cols.append(colmap[bs]); hatches.append('//' if p['sub'] > 0 else '')
fig, ax = plt.subplots(figsize=(11, 0.30 * len(rows) + 2.6))
y = np.arange(len(rows))[::-1]
plot_vals = [min(v, CAP) for v in vals]
bars = ax.barh(y, plot_vals, color=cols, edgecolor='black', linewidth=0.4)
for b, h in zip(bars, hatches): b.set_hatch(h)
for yy, v, r in zip(y, vals, rows):
    tot = r['vals'][500]
    ax.text(min(v, CAP) + 0.05, yy, f"{v:.2f}% (${tot:,.2f})" + ('  [bar cut at 8%]' if v > CAP else ''), va='center', fontsize=7)
ax.set_yticks(y); ax.set_yticklabels(labs, fontsize=7.5)
ax.set_xlabel('Cost of a $500 Bitcoin buy, % (fee + spread + subscription charged against that one monthly buy)')
ax.set_title('Bitcoin, $500 a month, one buy: cheapest to most expensive\n(market and built-in recurring orders)\n'
             'Teal = measured or published; yellow = third-party claim;\ngrey = fee-only lower bound (spread NOT MEASURED); hatched = subscription plan', fontsize=9)
ax.grid(axis='x', alpha=0.3); ax.set_xlim(0, CAP * 1.25)
fig.tight_layout(); fig.subplots_adjust(left=0.30); fig.savefig(f'{CH}/b_ranked_bars_500_per_month.png', dpi=140); plt.close(fig)

# ---- chart (c): subscription break-even: monthly saving vs same venue w/o subscription ----
xs = np.unique(np.concatenate([np.geomspace(25, 40000, 400)]))
pairs = [('KR+', 'KR-APP', 'Kraken+ monthly $4.99 vs Kraken app'), ('KR+A', 'KR-APP', 'Kraken+ annual $4.17/mo vs Kraken app'),
         ('CB1-B', 'CB-S', 'Coinbase One Basic $4.99 vs Coinbase simple buy'), ('CB1-P', 'CB-S', 'Coinbase One Preferred $29.99 vs Coinbase simple buy'),
         ('CB1-PR', 'CB-S', 'Coinbase One Premium $299.99 vs Coinbase simple buy'), ('CB1-PA', 'CBA-T', 'Coinbase One Preferred + Advanced vs Advanced taker'),
         ('SOFI+', 'SOFI', 'SoFi Plus $10 vs SoFi (1% match, buys funded from SoFi Bank, nothing withdrawn)'),
         ('ETO-P', 'ETO', 'eToro Club subscription $4.99 vs eToro 1% (international Platinum rate)'),
         ('RHG', 'RH-MM', 'Robinhood Gold $5 vs Robinhood (no crypto fee change found)')]
fig, ax = plt.subplots(figsize=(12, 7.5))
cmx = plt.get_cmap('tab10')
for i, (a, b, lab) in enumerate(pairs):
    sav = [M.cost(P[b], 'BTC', 'm1', float(x))[0] - M.cost(P[a], 'BTC', 'm1', float(x))[0] for x in xs]
    ax.plot(xs, sav, lw=2, color=cmx(i), label=lab)
ax.axhline(0, color='black', lw=1)
ax.set_xscale('log'); ax.set_yscale('symlog', linthresh=5)
ax.set_xticks([50, 100, 250, 500, 1000, 2500, 5000, 10000, 25000]); ax.set_xticklabels(['$50', '$100', '$250', '$500', '$1k', '$2.5k', '$5k', '$10k', '$25k'])
ax.set_xlabel('Monthly Bitcoin budget (one buy a month)'); ax.set_ylabel('Monthly dollars saved by the subscription (above 0 = subscription cheaper)')
ax.set_title('Subscription break-even: monthly savings vs the same venue without the subscription (Bitcoin)\nCrossing the zero line = break-even budget. Dec 5, 2026', fontsize=12)
ax.grid(True, which='both', alpha=0.3); ax.legend(fontsize=8, loc='lower right')
fig.text(0.01, 0.005, 'Crypto.com Level Up is not drawn: the US app fee without it is not published, so its saving cannot be computed. No subscription beat the cheapest no-subscription option at any budget up to $60,000/month.', fontsize=7)
fig.tight_layout(rect=(0, 0.02, 1, 1)); fig.savefig(f'{CH}/c_subscription_break_even.png', dpi=140); plt.close(fig)
print('charts written')
