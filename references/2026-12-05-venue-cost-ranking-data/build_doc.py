#!/usr/bin/env python3
"""Builds ../2026-12-05-venue-cost-ranking.md from model.py / analysis.py (research only)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analysis as A, model as M
B8 = [50, 100, 250, 500, 1000, 2500, 5000, 10000]
B9 = [25, 50, 100, 250, 500, 1000, 2500, 5000, 10000]
T = {}
T['btc_m1'] = A.rank_table('BTC', 'm1', B8, 500)
T['btc_w4'] = A.rank_table('BTC', 'w4', B8, 500)
T['btc_one'] = A.rank_table('BTC', 'one', B9, 100)
T['btc_one_big'] = A.rank_table('BTC', 'one', [2500, 5000, 10000], 10000, limit=10)
T['btc_lim'] = A.rank_table('BTC', 'm1', B8, 500, order='limit')
T['eth_m1'] = A.rank_table('ETH', 'm1', B8, 500)
T['sol_m1'] = A.rank_table('SOL', 'm1', B8, 500)
top_ids = ['CSH-AB', 'BUS-T', 'STR-R', 'BST-T', 'SCH', 'KRP-T', 'CBA-T', 'RH-MM', 'WBL', 'GEM-T', 'SOFI', 'CB-S', 'UPH', 'KR-APP', 'KR+', 'KR+A', 'CB1-B', 'CB1-P', 'SOFI+', 'RHG']
T['usd_m1'] = A.usd_table('BTC', 'm1', B8, top_ids)
T['usd_w4'] = A.usd_table('BTC', 'w4', B8, top_ids)
body = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'doc_template.md')).read()
for k, v in T.items():
    body = body.replace('{{' + k + '}}', v)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '2026-12-05-venue-cost-ranking.md')
open(out, 'w').write(body)
print('wrote', os.path.abspath(out), len(body))
