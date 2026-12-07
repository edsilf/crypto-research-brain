#!/usr/bin/env python3
"""CR-9 minute-coverage watch (Lead Technician 2026-12-06). Read-only on data; run from watchdog.sh every 2 min.
Series: L1 = raw/quotes/binanceus/<UTC>.csv.gz, depth10 = raw/quotes/binanceus/depth10/<UTC>.csv.gz; pairs BTCUSD/ETHUSD/SOLUSD.
UTC day qualifies for a pair when >=1368 of 1440 minutes (95%) hold >=1 row. Window: day 1 = 2026-12-05 .. day 30 = 2027-01-03.
Writes: ops/cr9/COVERAGE.md (regenerated), ops/cr9/state/cov_state.json, appends to ALERTS.md (deduped via state):
  - OUTAGE: current run of >=3 missing minutes (any of the 3 pairs missing together) in L1 or depth10 (once per run start)
  - BUDGET50 / BUDGET100: today's missing minutes (worst pair) > 36 / > 72 (day can no longer reach 95%) once per day+series
"""
import gzip, csv, json, os, sys, time, datetime as dt, fcntl
C = '<brain-root>'; D = f'{C}/ops/cr9'; R = f'{C}/raw/quotes/binanceus'
PAIRS = ['BTCUSD', 'ETHUSD', 'SOLUSD']; NEED = 1368
SER = {'L1': (R, 3), 'depth10': (R + '/depth10', 2)}
MST = dt.timezone(dt.timedelta(hours=-7))
os.makedirs(f'{D}/state', exist_ok=True)
lk = open(f'{D}/state/cov.lock', 'w')
try: fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError: sys.exit(0)
ST_P = f'{D}/state/cov_state.json'
try: ST = json.load(open(ST_P))
except Exception: ST = {}
ST.setdefault('alerted', {}); ST.setdefault('done', {})

def minutes(day, series):
    base, pc = SER[series]; p = f'{base}/{day}.csv.gz'; seen = {x: set() for x in PAIRS}
    if not os.path.exists(p): return seen
    try:
        with gzip.open(p, 'rt', errors='replace') as f:
            rd = csv.reader(f); next(rd, None)
            for r in rd:
                if len(r) <= pc or r[pc] not in seen: continue
                try: seen[r[pc]].add(int(dt.datetime.strptime(r[0][:16], '%Y-%m-%dT%H:%M').replace(tzinfo=dt.timezone.utc).timestamp() // 60))
                except Exception: pass
    except EOFError: pass          # partially written final gzip member
    except Exception as e: print('read error', p, e, file=sys.stderr)
    return seen

def runs(present, s, e):
    out = []; g = None
    for m in range(s, e):
        if m not in present:
            if g is None: g = m
        elif g is not None: out.append((g, m - g)); g = None
    if g is not None: out.append((g, e - g))
    return out

def fmt(m): return dt.datetime.fromtimestamp(m * 60, MST).strftime('%m-%d %H:%M')
def alert(key, text):
    if key in ST['alerted']: return
    ST['alerted'][key] = int(time.time())
    with open(f'{C}/ALERTS.md', 'a') as f:
        f.write(f"- {dt.datetime.now(MST).strftime('%Y-%m-%d %H:%M:%S')} MST [Lead Technician cr9-coverage] {text}\n")

now = int(time.time() // 60)
today = dt.datetime.now(dt.timezone.utc).date()
d0 = dt.date(2026, 12, 5); days = []
d = d0
while d <= today: days.append(d); d += dt.timedelta(days=1)
table = []
for day in days:
    ds = day.isoformat(); s = int(dt.datetime(day.year, day.month, day.day, tzinfo=dt.timezone.utc).timestamp() // 60)
    e = s + 1440; live = day == today; end = min(e, now - 1)       # exclude current (partial) minute and 1 min flush lag
    for sr in SER:
        key = f'{ds}:{sr}'
        if not live and key in ST['done']:
            table.append((ds, sr, ST['done'][key])); continue
        seen = minutes(ds, sr)
        allm = set.intersection(*seen.values())
        res = {'pairs': {p: len([m for m in seen[p] if s <= m < e]) for p in PAIRS}}
        res['min_pair'] = min(res['pairs'].values())
        res['elapsed'] = max(0, end - s)
        res['missing_so_far'] = max(0, res['elapsed'] - min(len([m for m in seen[p] if s <= m < end]) for p in PAIRS))
        res['qualifies'] = res['min_pair'] >= NEED if not live else None
        rr = runs(allm, s, end) if end > s else []
        res['gaps'] = len(rr); res['longest'] = max([l for _, l in rr], default=0)
        res['projected_max_pct'] = round(100 * (1440 - res['missing_so_far']) / 1440, 2)
        if not live: ST['done'][key] = res
        table.append((ds, sr, res))
        if live and rr:
            a, l = rr[-1]
            if a + l >= end and l >= 3:          # run still open at "now"
                alert(f'out:{sr}:{a}', f'OUTAGE {sr} (binanceus BTC/ETH/SOL) no rows since {fmt(a)} MST, {l} min and counting. Pulse logger status: <workspace>/backup-pulse-logger/status.json; ensure-collector runs every 2 min.')
        if live:
            if res['missing_so_far'] > 72: alert(f'b100:{ds}:{sr}', f'{sr} UTC day {ds}: {res["missing_so_far"]} min missing so far (>72): this day can no longer reach 95% (1368/1440) and will not qualify for CR-9.')
            elif res['missing_so_far'] > 36: alert(f'b50:{ds}:{sr}', f'{sr} UTC day {ds}: {res["missing_so_far"]} of 72 allowable missing minutes already used (95% rule).')
# write COVERAGE.md
q = {}
for ds, sr, r in table:
    if r['qualifies']: q[sr] = q.get(sr, 0) + 1
L = ['# CR-9 minute coverage (generated; do not hand-edit)', '',
     f"Updated {dt.datetime.now(MST).strftime('%Y-%m-%d %H:%M:%S')} MST by ops/cr9/coverage_watch.py (cron, every 2 min). UTC days; day qualifies for a pair at >=1368/1440 minutes with >=1 row.",
     'Sources: raw/quotes/binanceus/<UTC>.csv.gz (L1) and raw/quotes/binanceus/depth10/<UTC>.csv.gz. Window day 1 = 2026-12-05, day 30 = 2027-01-03.', '',
     '| UTC day | series | BTC min | ETH min | SOL min | worst % | gaps (all 3 pairs) | longest gap min | qualifies |', '|---|---|---|---|---|---|---|---|---|']
for ds, sr, r in table:
    p = r['pairs']; L.append(f"| {ds} | {sr} | {p['BTCUSD']} | {p['ETHUSD']} | {p['SOLUSD']} | {100*r['min_pair']/1440:.2f} | {r['gaps']} | {r['longest']} | {'yes' if r['qualifies'] else ('(day in progress, max reachable %.2f%%)' % r['projected_max_pct']) if r['qualifies'] is None else 'no'} |")
L += ['', f"Qualifying days so far: L1 {q.get('L1',0)}, depth10 {q.get('depth10',0)}."]
# SA-02c 2026-12-06: hours since last write (continuous collectors should stay under 1 h)
try:
    import importlib.util as _il
    _spec = _il.spec_from_file_location('cr9_freshness', f'{D}/freshness.py')
    _fr = _il.module_from_spec(_spec); _spec.loader.exec_module(_fr)
    L += ['', _fr.table_md().rstrip()]
except Exception as _e:
    L += ['', f'Hours since last write: (unavailable: {_e})']
tmp = f'{D}/COVERAGE.md.tmp'; open(tmp, 'w').write('\n'.join(L) + '\n'); os.replace(tmp, f'{D}/COVERAGE.md')
json.dump(ST, open(ST_P + '.tmp', 'w')); os.replace(ST_P + '.tmp', ST_P)
