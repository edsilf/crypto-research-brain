#!/usr/bin/env python3
"""Signal 2 wallet selection (one-time, pre-start data only).
Authorized by Lead Brain 2026-12-04 21:53 MST (amendment whale-forward-paper-prereg-amendment-20261204-2153.md).
Cutoff tightened to 2026-12-05 00:00:00 UTC (no fills or candles after that instant).
Rule (frozen prereg whale-forward-paper-prereg-20261204.md):
 pool  = top POOL_N leaderboard rows by allTime pnl with accountValue>=250k, allTime pnl>=250k, 5M<=allTime vlm<=500M
 data  = userFillsByTime from WINDOW_START to CUTOFF; need earliest retrievable fill <= CUTOFF-90d (long record)
 event = (asset, UTC hour) with >=1 BUY open (perp 'Open Long', or spot 'Buy') on BTC/ETH (perp BTC/ETH, spot UBTC @142/@234, UETH @151/@235)
 near-low event: volume-weighted avg buy price <= 1.01 * min(hourly lows of previous 72 hourly bars)  (HL perp 1h candles)
 baseline p0 = share of hourly bars (per asset, window) whose close <= 1.01*prior-72h-low
 keep wallet if n_events>=30, hit_rate >= 2*mean(p0 of its events), one-sided binomial p < 0.05/POOL_N
 frozen list = up to 10 wallets with smallest p. If fewer than 5 qualify, status is BLOCKED.
No forward outcomes are used. Intermediate work is under --work-dir (default /tmp/wf/s2work).
The frozen JSON is written only at the end, when every pool wallet has been scored.
"""
import argparse, json, math, sys, time, urllib.request, csv, os, hashlib
INFO = 'https://api.hyperliquid.xyz/info'
LB = 'https://stats-data.hyperliquid.xyz/Mainnet/leaderboard'
UA = 'crypto-researcher-forward-paper/1.0 (read-only research)'
CUTOFF_MS = 1796428800000  # 2026-12-05 00:00:00 UTC (tightened; prereg had 04:00 UTC)
WINDOW_START_MS = CUTOFF_MS - 180 * 86400000
POOL_N = 60
PERP = {'BTC': 'BTC', 'ETH': 'ETH'}
SPOT = {'@142': 'BTC', '@234': 'BTC', '@151': 'ETH', '@235': 'ETH'}
_w = []

def budget(wt):
    now = time.time()
    while _w and now - _w[0][0] > 60: _w.pop(0)
    while sum(x[1] for x in _w) + wt > 800:
        time.sleep(2); now = time.time()
        while _w and now - _w[0][0] > 60: _w.pop(0)
    _w.append((time.time(), wt))

def post(body, wt=20):
    budget(wt)
    last = None
    for a in range(5):
        try:
            r = urllib.request.Request(INFO, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'User-Agent': UA})
            raw = urllib.request.urlopen(r, timeout=90).read()
            return json.loads(raw)
        except Exception as e:
            last = e
            time.sleep(12 * (a + 1))
    raise last

def binom_sf(k, n, p):
    if n <= 0: return 1.0
    if p <= 0: return 0.0 if k > 0 else 1.0
    if p >= 1: return 1.0
    lp, lq = math.log(p), math.log1p(-p); s = 0.0
    # For large n, sum only from k; cap overflow
    for i in range(k, n + 1):
        try:
            s += math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq)
        except OverflowError:
            s += 0.0
        if s >= 1: return 1.0
    return min(1.0, s)

def fetch_fills(addr, cache_dir):
    path = os.path.join(cache_dir, 'fills_%s.json' % addr)
    if os.path.exists(path):
        return json.load(open(path))
    fills = []; st = WINDOW_START_MS
    while True:
        f = post({'type': 'userFillsByTime', 'user': addr, 'startTime': st, 'endTime': CUTOFF_MS, 'aggregateByTime': False}, wt=20 + 100)
        # charge leftover after we know length: already budgeted conservatively
        fills += f
        if len(f) < 2000: break
        st = max(int(z['time']) for z in f) + 1
        if st > CUTOFF_MS: break
        # hard stop if paging runs away
        if len(fills) >= 40000: break
    # keep only fields we need (and drop any fill after cutoff, if any)
    slim = []
    for z in fills:
        t = int(z['time'])
        if t >= CUTOFF_MS: continue
        slim.append({'coin': z['coin'], 'dir': z.get('dir'), 'side': z['side'], 'px': z['px'], 'sz': z['sz'], 'time': t})
    json.dump(slim, open(path, 'w'))
    return slim

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--work-dir', default='/tmp/wf/s2work')
    ap.add_argument('--out-json', default='')
    ap.add_argument('--out-csv', default='')
    a = ap.parse_args()
    work = a.work_dir; os.makedirs(work, exist_ok=True)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_json = a.out_json or os.path.join(script_dir, 'frozen', 'signal2_wallets_20261204.json')
    out_csv = a.out_csv or os.path.join(script_dir, 'frozen', 'signal2_selection_table_20261204.csv')

    lb_path = os.path.join(work, 'leaderboard.json')
    if not os.path.exists(lb_path):
        t0 = time.time()
        req = urllib.request.Request(LB, headers={'User-Agent': UA})
        raw = urllib.request.urlopen(req, timeout=180).read()
        open(lb_path, 'wb').write(raw)
        meta = {'fetched_utc': time.strftime('%F %T', time.gmtime()), 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
        json.dump(meta, open(os.path.join(work, 'leaderboard.meta.json'), 'w'))
        print('leaderboard fetched', meta, flush=True)
    else:
        print('leaderboard cache hit', flush=True)
    rows = json.loads(open(lb_path).read())['leaderboardRows']
    wp = lambda x, w: dict(x['windowPerformances'])[w]
    pool = [x for x in rows if float(x['accountValue']) >= 250e3 and float(wp(x, 'allTime')['pnl']) >= 250e3 and 5e6 <= float(wp(x, 'allTime')['vlm']) <= 500e6]
    pool.sort(key=lambda x: -float(wp(x, 'allTime')['pnl']))
    n_before = len(pool); pool = pool[:POOL_N]
    print('leaderboard rows', len(rows), 'eligible', n_before, 'pool', len(pool), flush=True)
    json.dump([x['ethAddress'] for x in pool], open(os.path.join(work, 'pool_addresses.json'), 'w'))

    candle_path = os.path.join(work, 'candles.json')
    if os.path.exists(candle_path):
        blob = json.load(open(candle_path)); lows, closes, p0 = blob['lows'], blob['closes'], blob['p0']
        lows = {c: {int(k): v for k, v in d.items()} for c, d in lows.items()}
        closes = {c: {int(k): v for k, v in d.items()} for c, d in closes.items()}
        print('candles cache hit', p0, flush=True)
    else:
        lows, closes, p0 = {}, {}, {}
        for coin in ('BTC', 'ETH'):
            c = post({'type': 'candleSnapshot', 'req': {'coin': coin, 'interval': '1h', 'startTime': WINDOW_START_MS - 80 * 3600000, 'endTime': CUTOFF_MS}}, wt=20)
            # drop any bar that starts at or after cutoff
            lows[coin] = {int(x['t']): float(x['l']) for x in c if int(x['t']) < CUTOFF_MS}
            closes[coin] = {int(x['t']): float(x['c']) for x in c if int(x['t']) < CUTOFF_MS}
        def ref_low_tmp(coin, h):
            v = [lows[coin].get(h - k * 3600000) for k in range(1, 73)]
            v = [x for x in v if x is not None]
            return min(v) if len(v) >= 60 else None
        for coin in ('BTC', 'ETH'):
            hits = tot = 0
            for h, cl in closes[coin].items():
                if h < WINDOW_START_MS or h >= CUTOFF_MS: continue
                rl = ref_low_tmp(coin, h)
                if rl is None: continue
                tot += 1; hits += cl <= 1.01 * rl
            p0[coin] = hits / tot if tot else None
            print('base rate', coin, hits, tot, None if p0[coin] is None else round(p0[coin], 4), flush=True)
        json.dump({'lows': lows, 'closes': closes, 'p0': p0}, open(candle_path, 'w'))

    def ref_low(coin, h):
        v = [lows[coin].get(h - k * 3600000) for k in range(1, 73)]
        v = [x for x in v if x is not None]
        return min(v) if len(v) >= 60 else None

    progress_path = os.path.join(work, 'progress.jsonl')
    done = {}
    if os.path.exists(progress_path):
        for line in open(progress_path):
            if line.strip():
                r = json.loads(line); done[r['addr']] = r
        print('resuming, already scored', len(done), flush=True)

    res = []
    for i, x in enumerate(pool):
        a = x['ethAddress']
        if a in done:
            res.append(done[a]); print(i, a[:12], 'cached', done[a].get('n_events'), done[a].get('k_near_low'), flush=True); continue
        try:
            fills = fetch_fills(a, work)
            earliest = min((int(z['time']) for z in fills), default=None)
            ev = {}
            for z in fills:
                c = PERP.get(z['coin']) if z['coin'] in PERP else SPOT.get(z['coin'])
                if not c or z['side'] != 'B': continue
                if z['coin'] in PERP and z.get('dir') != 'Open Long': continue
                if z['coin'] in SPOT and z.get('dir') != 'Buy': continue
                t = int(z['time']); h = t - t % 3600000
                if h >= CUTOFF_MS or h < WINDOW_START_MS: continue
                e = ev.setdefault((c, h), [0.0, 0.0]); e[0] += float(z['px']) * float(z['sz']); e[1] += float(z['sz'])
            n = k = 0; exp = 0.0
            for (c, h), (nv, sz) in ev.items():
                rl = ref_low(c, h)
                if rl is None or sz <= 0: continue
                n += 1; exp += p0[c]; k += (nv / sz) <= 1.01 * rl
            long_rec = earliest is not None and earliest <= CUTOFF_MS - 90 * 86400000
            pbar = (exp / n) if n else None
            pv = binom_sf(k, n, pbar) if n else None
            rec = dict(addr=a, status='ok', n_fills=len(fills),
                       earliest_fill_utc=(time.strftime('%F %T', time.gmtime(earliest / 1000)) if earliest else None),
                       long_record=long_rec, n_events=n, k_near_low=k,
                       hit_rate=(k / n if n else None), base_rate=pbar, p_value=pv,
                       allTime_pnl=wp(x, 'allTime')['pnl'], accountValue=x['accountValue'],
                       allTime_vlm=wp(x, 'allTime')['vlm'])
        except Exception as e:
            rec = dict(addr=a, status='fetch_error:' + str(e)[:80])
        res.append(rec)
        with open(progress_path, 'a') as fh: fh.write(json.dumps(rec) + '\n')
        print(i, a[:12], rec.get('n_fills'), rec.get('n_events'), rec.get('k_near_low'), rec.get('p_value'), rec.get('long_record'), rec.get('status'), flush=True)

    alpha = 0.05 / POOL_N
    keep = [r for r in res if r.get('status') == 'ok' and r['long_record'] and r['n_events'] >= 30 and r['base_rate'] is not None and r['hit_rate'] >= 2 * r['base_rate'] and r['p_value'] is not None and r['p_value'] < alpha]
    keep.sort(key=lambda r: (r['p_value'], r['addr'])); keep = keep[:10]
    status = 'QUALIFIED' if len(keep) >= 5 else 'BLOCKED'
    lb_meta = json.load(open(os.path.join(work, 'leaderboard.meta.json'))) if os.path.exists(os.path.join(work, 'leaderboard.meta.json')) else {}
    out = dict(
        selected_at_utc=time.strftime('%F %T', time.gmtime()),
        cutoff_utc='2026-12-05 00:00:00',
        window_start_utc=time.strftime('%F %T', time.gmtime(WINDOW_START_MS / 1000)),
        cutoff_note='tightened from prereg 2026-12-05 04:00:00 UTC to 00:00:00 UTC by Lead Brain 2026-12-04 21:53 MST; no fills or candles after 00:00 UTC',
        leaderboard_fetched_utc=lb_meta.get('fetched_utc'),
        leaderboard_sha256=lb_meta.get('sha256'),
        leaderboard_disclosure='no free historical leaderboard at 00:00 UTC; pool ranking uses the live leaderboard at fetch time (after 00:00 UTC)',
        pool_n=len(pool), eligible_before_pool_cut=n_before, alpha_bonferroni=alpha,
        base_rates=p0, status=status, n_qualified=len(keep),
        wallets=[r['addr'] for r in keep], detail=keep)
    # write to work first, then copy to frozen out path
    tmp_out = os.path.join(work, 'signal2_wallets_20261204.json')
    json.dump(out, open(tmp_out, 'w'), indent=1)
    cols = ['addr', 'status', 'n_fills', 'earliest_fill_utc', 'long_record', 'n_events', 'k_near_low', 'hit_rate', 'base_rate', 'p_value', 'allTime_pnl', 'accountValue', 'allTime_vlm']
    tmp_csv = os.path.join(work, 'signal2_selection_table_20261204.csv')
    with open(tmp_csv, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore'); w.writeheader(); [w.writerow(r) for r in res]
    os.makedirs(os.path.dirname(os.path.abspath(out_json)), exist_ok=True)
    # only write the frozen destination at the end
    open(out_json, 'w').write(open(tmp_out).read())
    open(out_csv, 'w').write(open(tmp_csv).read())
    print('STATUS', status, 'n_qualified', len(keep), 'out', out_json, flush=True)
    for r in keep:
        print('KEEP', r['addr'], 'n', r['n_events'], 'k', r['k_near_low'], 'p', r['p_value'], flush=True)

if __name__ == '__main__':
    main()
