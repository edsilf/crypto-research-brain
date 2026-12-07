#!/usr/bin/env python3
"""Forward-only whale paper snapshot (prereg: backtests/preregs/whale-forward-paper-prereg-20261204.md).
One run = one dated JSON + one appended CSV row (+ FAILURES note on any source problem). No trading, no keys, no sign-in.
Sources (all keyless): Kraken public Ticker (price; Coinbase public ticker fallback), DefiLlama api.llama.fi (CEX balances),
Hyperliquid public info API + leaderboard JSON (signals 2 and 3), @whale_alert posts read via the x MCP and handed in as a file (signal 4).
usage: whale_snapshot.py --out-dir DIR [--x-posts-file merged.json] [--real] [--skip SRC,...]
 --out-dir under /tmp : dry run.  --out-dir = <brain-root>/forward/whales needs --real (only after Lead Brain's approval).
"""
import argparse, csv, hashlib, json, math, os, re, sys, time, urllib.request
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(HERE, 'whale_config_frozen.json')
REAL_DIR = '<brain-root>/forward/whales'
UA = 'crypto-researcher-forward-paper/1.0 (read-only research)'
FAILS = []; STATUS = {}
# PAUSED 2026-12-04:
#   S2 BLOCKED: frozen selection (scripts/whales/frozen/signal2_wallets_20261204.json) found 0 qualifying wallets (need >=5).
#   S3 stays PAUSED until a later amendment after Overseer 3's review window, and only if O3 does not object
#   (Lead Brain 2026-12-04 21:53 MST; amendment-20261204-2153). Signals 1 and 4 and the price stamp run normally.
PAUSED = {'s2', 's3'}
PAUSED_REASON_S2 = 'PAUSED 2026-12-04: BLOCKED — fewer than 5 wallets qualified on the frozen selection'
PAUSED_REASON_S3 = 'PAUSED 2026-12-04: pending Overseer 3 review window (HL ruling filed; un-pause only by later amendment if O3 does not object)'
PAUSED_REASON = PAUSED_REASON_S3  # default; per-signal reasons used below

def now_utc(): return datetime.now(timezone.utc)
def http(url, data=None, timeout=60, tries=3):
    last = None
    for a in range(tries):
        try:
            h = {'User-Agent': UA}
            if data is not None: h['Content-Type'] = 'application/json'; data = data if isinstance(data, bytes) else json.dumps(data).encode()
            return urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h), timeout=timeout).read()
        except Exception as e:
            last = e; time.sleep(3 * (a + 1))
    raise last
def hl(body): return json.loads(http('https://api.hyperliquid.xyz/info', data=body, timeout=60))
def fail(src, msg): FAILS.append({'source': src, 'error': str(msg)[:300]}); STATUS[src] = 'failed'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

# ---------- price ----------
def get_prices():
    try:
        j = json.loads(http('https://api.kraken.com/0/public/Ticker?pair=XBTUSD,ETHUSD', timeout=30))
        if j.get('error'): raise RuntimeError(j['error'])
        r = j['result']; k = {'BTC': 'XXBTZUSD', 'ETH': 'XETHZUSD'}
        out = {c: {'price': float(r[k[c]]['c'][0]), 'bid': float(r[k[c]]['b'][0]), 'ask': float(r[k[c]]['a'][0])} for c in k}
        STATUS['kraken_ticker'] = 'worked'; return {'source': 'kraken_public_ticker', 'fetched_utc': now_utc().isoformat(timespec='seconds'), **out}
    except Exception as e:
        fail('kraken_ticker', e)
    try:
        out = {}
        for c in ('BTC', 'ETH'):
            j = json.loads(http(f'https://api.exchange.coinbase.com/products/{c}-USD/ticker', timeout=30))
            out[c] = {'price': float(j['price']), 'bid': float(j['bid']), 'ask': float(j['ask'])}
        STATUS['coinbase_ticker_fallback'] = 'worked'; return {'source': 'coinbase_public_ticker_FALLBACK', 'fetched_utc': now_utc().isoformat(timespec='seconds'), **out}
    except Exception as e:
        fail('coinbase_ticker_fallback', e)
    return None

# ---------- signal 1: CEX BTC/ETH balance change (DefiLlama) ----------
def signal1(cfg, snap):
    c1 = cfg['signal1']; res = {}
    try:
        D = int(snap.timestamp()) // 86400 * 86400  # last completed UTC day boundary = 00:00Z today
        bal = {}
        for slug in c1['cex_slugs']:
            j = json.loads(http('https://api.llama.fi/protocol/' + slug, timeout=90))
            pts = {}
            for p in j['tokens']:
                pts[p['date']] = p['tokens']; last = p
            bal[slug] = {'daily': {d: t for d, t in pts.items() if d % 86400 == 0}, 'live_ts': last['date'], 'live': last['tokens']}
            time.sleep(1.0)
        for coin in ('BTC', 'ETH'):
            need = c1['required_' + coin.lower()]; thr = c1['thresholds'][coin]
            per = {}; missing = []
            for slug in need:
                d = bal[slug]['daily']
                a, b = d.get(D, {}).get(coin), d.get(D - 86400, {}).get(coin)
                if a is None or b is None: missing.append(slug); continue
                per[slug] = {'bal_prev_day': b, 'bal_day': a, 'delta': a - b, 'live_since_day_start': (bal[slug]['live'].get(coin) or 0) - a}
            if missing:
                res[coin] = {'state': 'not measured', 'reason': 'missing daily points for ' + ','.join(missing), 'covered_utc_day_end_ts': D}; continue
            delta = sum(v['delta'] for v in per.values())
            state = 'BULLISH_OUTFLOW' if delta <= thr['p10'] else ('BEARISH_INFLOW' if delta >= thr['p90'] else 'NONE')
            res[coin] = {'state': state, 'net_balance_change_units_last_completed_utc_day': delta, 'p10': thr['p10'], 'p90': thr['p90'], 'covered_utc_day': datetime.fromtimestamp(D - 86400, timezone.utc).strftime('%F'), 'live_partial_delta_descriptive': sum(v['live_since_day_start'] for v in per.values()), 'per_cex': per}
        STATUS['defillama_cex'] = 'worked'
    except Exception as e:
        fail('defillama_cex', e); res = {'BTC': {'state': 'not measured', 'reason': 'source failed'}, 'ETH': {'state': 'not measured', 'reason': 'source failed'}}
    return res

# ---------- leaderboard / signal 3 ----------
def leaderboard():
    rows = json.loads(http('https://stats-data.hyperliquid.xyz/Mainnet/leaderboard', timeout=240))['leaderboardRows']
    return rows
def wp(x, w): return dict(x['windowPerformances'])[w]
def signal3(cfg, rows):
    c3 = cfg['signal3']
    try:
        el = [x for x in rows if float(x['accountValue']) >= c3['min_account_value'] and float(wp(x, 'allTime')['vlm']) >= c3['min_alltime_volume']]
        el.sort(key=lambda x: -float(wp(x, 'allTime')['pnl'])); co = el[:c3['cohort_size']]
        tot = {c: {'net': 0.0, 'gross': 0.0, 'holders': 0, 'long': 0, 'short': 0} for c in ('BTC', 'ETH')}; wallets = []
        for x in co:
            s = hl({'type': 'clearinghouseState', 'user': x['ethAddress']}); pos = {}
            for ap in s['assetPositions']:
                p = ap['position']
                if p['coin'] in tot:
                    v = float(p['positionValue']); sg = 1 if float(p['szi']) > 0 else -1
                    t = tot[p['coin']]; t['net'] += sg * v; t['gross'] += v; t['holders'] += 1; t['long' if sg > 0 else 'short'] += 1; pos[p['coin']] = sg * v
            wallets.append({'addr': x['ethAddress'], 'accountValue': x['accountValue'], 'allTime_pnl': wp(x, 'allTime')['pnl'], 'signed_notional_usd': pos})
            time.sleep(0.15)
        out = {}
        for c, t in tot.items():
            if t['holders'] < c3['min_holders'] or t['gross'] < c3['min_gross_usd']:
                out[c] = {'state': 'NONE', 'note': 'below min holders/gross (valid measurement, signal off)', **t, 'tilt': (t['net'] / t['gross'] if t['gross'] else None)}; continue
            tilt = t['net'] / t['gross']
            out[c] = {'state': 'BULLISH_NET_LONG' if tilt >= c3['tilt_threshold'] else ('BEARISH_NET_SHORT' if tilt <= -c3['tilt_threshold'] else 'NONE'), 'tilt': tilt, **t}
        STATUS['hyperliquid_leaderboard_cohort'] = 'worked'
        return {'BTC': out['BTC'], 'ETH': out['ETH'], 'cohort': wallets}
    except Exception as e:
        fail('hyperliquid_leaderboard_cohort', e); return {'BTC': {'state': 'not measured'}, 'ETH': {'state': 'not measured'}, 'cohort': []}

# ---------- signal 2: frozen wallets, 24h net buying ----------
def signal2(cfg, snap):
    c2 = cfg['signal2']
    try:
        wl = json.load(open(os.path.join(HERE, c2['wallet_file'])))['wallets']
        if not wl: STATUS['hyperliquid_frozen_wallets'] = 'not measured'; return {c: {'state': 'not measured', 'reason': 'frozen wallet list is empty'} for c in ('BTC', 'ETH')}
        if sha(os.path.join(HERE, c2['wallet_file'])) != c2['wallet_file_sha256']: raise RuntimeError('frozen wallet file hash mismatch')
        t1 = int(snap.timestamp() * 1000); t0 = t1 - 86400000
        PERP = {'BTC': 'BTC', 'ETH': 'ETH'}; SPOT = {'@142': 'BTC', '@234': 'BTC', '@151': 'ETH', '@235': 'ETH'}
        net = {c: {} for c in ('BTC', 'ETH')}
        for a in wl:
            fills = []; st = t0
            while True:
                f = hl({'type': 'userFillsByTime', 'user': a, 'startTime': st, 'endTime': t1, 'aggregateByTime': False}); fills += f
                if len(f) < 2000: break
                st = max(int(z['time']) for z in f) + 1
            for z in fills:
                c = PERP.get(z['coin']) or SPOT.get(z['coin'])
                if not c: continue
                v = float(z['px']) * float(z['sz']); net[c][a] = net[c].get(a, 0.0) + (v if z['side'] == 'B' else -v)
            time.sleep(0.3)
        out = {}
        for c in ('BTC', 'ETH'):
            acc = [a for a, v in net[c].items() if v >= c2['min_wallet_net_buy_usd']]
            out[c] = {'state': 'BULLISH_ACCUMULATION' if len(acc) >= c2['min_wallets'] else 'NONE', 'n_wallets_accumulating': len(acc), 'k_required': c2['min_wallets'], 'n_frozen_wallets': len(wl), 'net_signed_usd_by_wallet': {a: round(v, 2) for a, v in net[c].items()}}
        STATUS['hyperliquid_frozen_wallets'] = 'worked'; return out
    except Exception as e:
        fail('hyperliquid_frozen_wallets', e); return {c: {'state': 'not measured', 'reason': 'source failed'} for c in ('BTC', 'ETH')}

# ---------- signal 4: Whale Alert posts (read via x MCP, passed as file) ----------
RX = re.compile(r'([\d,\.]+)\s+#?\$?([A-Za-z0-9]+)\s+\(([\d,\.]+)\s+USD\)\s+transferred from\s+(unknown wallet|#\S+(?: \S+)*?)\s+to\s+(unknown wallet|#\S+(?: \S+)*?)\s*(?:\n|$|https)')
def signal4(cfg, snap, path):
    c4 = cfg['signal4']
    if not path: STATUS['whale_alert_x'] = 'not measured'; return {c: {'state': 'not measured', 'reason': 'no --x-posts-file supplied'} for c in ('BTC', 'ETH')}
    try:
        d = json.load(open(path)); ws = snap - timedelta(hours=24)
        req = datetime.fromisoformat(d['requested_start_time'].replace('Z', '+00:00'))
        if not d.get('complete') or req > ws: raise RuntimeError('post file does not provably cover the 24h window (complete=%s requested_start=%s window_start=%s)' % (d.get('complete'), d['requested_start_time'], ws.isoformat()))
        newest = max((datetime.fromisoformat(p['created_at'].replace('Z', '+00:00')) for p in d['posts']), default=None)
        if newest is None or snap - newest > timedelta(hours=6): raise RuntimeError('newest post is older than 6h before snapshot (stale file)')
        EX = {x.lower() for x in c4['exchanges']}; parsed = []; ignored = 0; dormant = 0
        for p in d['posts']:
            ts = datetime.fromisoformat(p['created_at'].replace('Z', '+00:00'))
            if ts <= ws or ts > snap: continue
            if 'dormant address' in p['text']: dormant += 1; continue
            m = RX.search(p['text'])
            if not m or m.group(2) not in ('BTC', 'ETH'): ignored += 1; continue
            fr, to = m.group(4).lstrip('#').lower(), m.group(5).lstrip('#').lower()
            fe, te = fr in EX, to in EX
            kind = 'inflow' if (te and not fe) else ('outflow' if (fe and not te) else 'other')
            parsed.append({'id': p['id'], 'created_at': p['created_at'], 'coin': m.group(2), 'amount': float(m.group(1).replace(',', '')), 'usd': float(m.group(3).replace(',', '')), 'from': m.group(4), 'to': m.group(5), 'kind': kind})
        out = {}
        for c in ('BTC', 'ETH'):
            inf = sum(x['usd'] for x in parsed if x['coin'] == c and x['kind'] == 'inflow'); outf = sum(x['usd'] for x in parsed if x['coin'] == c and x['kind'] == 'outflow'); net = inf - outf; thr = c4['net_usd_threshold'][c]
            out[c] = {'state': 'BEARISH_NET_INFLOW' if net >= thr else ('BULLISH_NET_OUTFLOW' if net <= -thr else 'NONE'), 'inflow_usd': inf, 'outflow_usd': outf, 'net_usd': net, 'threshold_usd': thr, 'n_inflow': sum(1 for x in parsed if x['coin'] == c and x['kind'] == 'inflow'), 'n_outflow': sum(1 for x in parsed if x['coin'] == c and x['kind'] == 'outflow')}
        out['parsed_posts'] = parsed; out['n_posts_in_window'] = sum(1 for p in d['posts'] if ws < datetime.fromisoformat(p['created_at'].replace('Z', '+00:00')) <= snap); out['n_ignored_unparsed_or_other_coin'] = ignored; out['n_dormant_alerts_descriptive_only'] = dormant
        STATUS['whale_alert_x'] = 'worked'; return out
    except Exception as e:
        fail('whale_alert_x', e); return {c: {'state': 'not measured', 'reason': 'post file problem'} for c in ('BTC', 'ETH')}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out-dir', required=True); ap.add_argument('--x-posts-file'); ap.add_argument('--real', action='store_true'); ap.add_argument('--skip', default='')
    a = ap.parse_args(); out_dir = os.path.abspath(a.out_dir); skip = set(filter(None, a.skip.split(','))) | PAUSED
    if os.path.realpath(out_dir) == REAL_DIR and not a.real: sys.exit('refusing: real directory needs --real (waits on Lead Brain approval)')
    if os.path.realpath(out_dir) != REAL_DIR and a.real: sys.exit('--real only valid with the real directory')
    if not a.real and not out_dir.startswith('/tmp/'): sys.exit('dry run output must be under /tmp')
    os.makedirs(out_dir, exist_ok=True)
    cfg = json.load(open(CONFIG)); snap = now_utc(); mst = snap.astimezone(ZoneInfo('America/Denver'))
    prices = get_prices()
    sig = {}
    sig['signal1_cex_netflow'] = {c: {'state': 'not measured', 'reason': 'skipped'} for c in ('BTC', 'ETH')} if 's1' in skip else signal1(cfg, snap)
    rows = None
    if 's2' not in skip or 's3' not in skip:  # never true while PAUSED: no Hyperliquid request is made
        try: rows = leaderboard(); STATUS['hyperliquid_leaderboard_json'] = 'worked'
        except Exception as e: fail('hyperliquid_leaderboard_json', e)
    sig['signal2_frozen_wallets'] = ({c: {'state': 'PAUSED', 'reason': PAUSED_REASON_S2} for c in ('BTC', 'ETH')} if 's2' in PAUSED else {c: {'state': 'not measured', 'reason': 'skipped'} for c in ('BTC', 'ETH')}) if 's2' in skip else signal2(cfg, snap)
    sig['signal3_hl_top_traders'] = ({'BTC': {'state': 'PAUSED', 'reason': PAUSED_REASON_S3}, 'ETH': {'state': 'PAUSED', 'reason': PAUSED_REASON_S3}, 'cohort': []} if 's3' in PAUSED else {'BTC': {'state': 'not measured', 'reason': 'skipped or leaderboard failed'}, 'ETH': {'state': 'not measured', 'reason': 'skipped or leaderboard failed'}, 'cohort': []}) if ('s3' in skip or rows is None) else signal3(cfg, rows)
    sig['signal4_whale_alert'] = signal4(cfg, snap, a.x_posts_file)
    stamp = snap.strftime('%Y%m%dT%H%M%SZ')
    rec = {'snapshot_utc': snap.isoformat(timespec='seconds'), 'snapshot_mst': mst.strftime('%Y-%m-%d %H:%M:%S %Z'), 'price': prices if prices else 'not measured', 'signals': sig,
           'source_status': STATUS, 'failures': FAILS, 'config_file_sha256': sha(CONFIG), 'script_sha256': sha(os.path.abspath(__file__)), 'prereg': 'backtests/preregs/whale-forward-paper-prereg-20261204.md', 'mode': 'REAL' if a.real else 'DRY_RUN'}
    jp = os.path.join(out_dir, f'whale_snapshot_{stamp}.json'); json.dump(rec, open(jp, 'w'), indent=1, default=str)
    st = lambda s, c: sig[s][c]['state']
    row = {'snapshot_utc': rec['snapshot_utc'], 'snapshot_mst': rec['snapshot_mst'], 'btc_price': prices['BTC']['price'] if prices else 'not measured', 'eth_price': prices['ETH']['price'] if prices else 'not measured', 'price_source': prices['source'] if prices else 'not measured',
           's1_btc_state': st('signal1_cex_netflow', 'BTC'), 's1_btc_delta': sig['signal1_cex_netflow']['BTC'].get('net_balance_change_units_last_completed_utc_day', 'not measured'), 's1_eth_state': st('signal1_cex_netflow', 'ETH'), 's1_eth_delta': sig['signal1_cex_netflow']['ETH'].get('net_balance_change_units_last_completed_utc_day', 'not measured'),
           's2_btc_state': st('signal2_frozen_wallets', 'BTC'), 's2_btc_n': sig['signal2_frozen_wallets']['BTC'].get('n_wallets_accumulating', 'not measured'), 's2_eth_state': st('signal2_frozen_wallets', 'ETH'), 's2_eth_n': sig['signal2_frozen_wallets']['ETH'].get('n_wallets_accumulating', 'not measured'),
           's3_btc_state': st('signal3_hl_top_traders', 'BTC'), 's3_btc_tilt': sig['signal3_hl_top_traders']['BTC'].get('tilt', 'not measured'), 's3_eth_state': st('signal3_hl_top_traders', 'ETH'), 's3_eth_tilt': sig['signal3_hl_top_traders']['ETH'].get('tilt', 'not measured'),
           's4_btc_state': st('signal4_whale_alert', 'BTC'), 's4_btc_net_usd': sig['signal4_whale_alert']['BTC'].get('net_usd', 'not measured'), 's4_eth_state': st('signal4_whale_alert', 'ETH'), 's4_eth_net_usd': sig['signal4_whale_alert']['ETH'].get('net_usd', 'not measured'),
           'n_failures': len(FAILS), 'json_file': os.path.basename(jp)}
    cp = os.path.join(out_dir, 'whale_snapshots.csv'); new = not os.path.exists(cp)
    with open(cp, 'a', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(row)); 
        if new: w.writeheader()
        w.writerow(row)
    if FAILS:
        with open(os.path.join(out_dir, 'FAILURES.md'), 'a') as fh:
            fh.write(f"\n## {rec['snapshot_utc']} ({rec['snapshot_mst']}) FAILURES\n" + ''.join(f"- {f['source']}: {f['error']} -> logged as 'not measured'\n" for f in FAILS))
    print(json.dumps({'json': jp, 'csv': cp, 'status': STATUS, 'failures': FAILS, 'states': {k: {c: v[c]['state'] for c in ('BTC', 'ETH')} for k, v in sig.items()}}, indent=1))
if __name__ == '__main__': main()
