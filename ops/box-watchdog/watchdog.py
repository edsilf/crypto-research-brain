#!/usr/bin/env python3
"""Box-health watchdog. See README.md. Invoked by watchdog.sh (flock-guarded)."""
import json, os, shutil, subprocess, sys, time, datetime as dt
from zoneinfo import ZoneInfo
import importlib.util as _il
_inc_py = os.environ.get("INCIDENT_LOG_PY", "<brain-root>/ops/incident_log.py")
_spec = _il.spec_from_file_location("incident_log", _inc_py)
_inc = _il.module_from_spec(_spec); _spec.loader.exec_module(_inc)
iso_mst = _inc.iso
append_incident = _inc.append_incident

D = os.environ.get("WATCHDOG_DIR", "<brain-root>/ops/box-watchdog")
ALERTS = os.environ.get("WATCHDOG_ALERTS", "<brain-root>/ALERTS.md")
STATE = os.path.join(D, "state", "state.json")
LOG = os.path.join(D, "heartbeat.log")
LOG_MAX = 512 * 1024            # rotate heartbeat.log at 512 KB, keep one .1
GAP_S = 300                     # heartbeat gap that counts as a box outage
DAILY_PULL_DEADLINE = "06:45"   # daily pull .complete expected by this MST time
TZ = ZoneInfo("America/Denver")
TAG = "[Technician box-watchdog]"

def mst(ts): return dt.datetime.fromtimestamp(ts, TZ).strftime("%Y-%m-%d %H:%M:%S %Z")

def alert(msg):
    line = f"- {mst(time.time())} {TAG} {msg}\n"
    with open(ALERTS, "a") as f: f.write(line)
    log("ALERT " + msg)

def record(start, end, typ, affected, cause, fix="", notes="", alert_msg=None, duration_s=None):
    """Write ALERTS.md (if alert_msg) and one append-only INCIDENTS.csv row (deduped). Never raises."""
    if alert_msg:
        alert(alert_msg)
    try:
        append_incident(start, end, typ, "box-watchdog", affected, cause, fix, notes, duration_s)
    except Exception as e:
        log(f"incident_log error {e!r}")

def log(msg):
    try:
        if os.path.exists(LOG) and os.path.getsize(LOG) > LOG_MAX:
            os.replace(LOG, LOG + ".1")
    except OSError: pass
    with open(LOG, "a") as f: f.write(f"{mst(time.time())} {msg}\n")

def load():
    try: return json.load(open(STATE))
    except Exception: return {}

def save(s):
    tmp = STATE + ".tmp"; json.dump(s, open(tmp, "w"), indent=1); os.replace(tmp, STATE)

def uptime():
    return float(open("/proc/uptime").read().split()[0])

def snapshot():
    la = open("/proc/loadavg").read().split()[:3]
    mi = {}
    for l in open("/proc/meminfo"):
        k, v = l.split(":", 1); mi[k] = int(v.split()[0])
    def du(p):
        try: u = shutil.disk_usage(p); return f"{u.used*100//u.total}%"
        except Exception: return "?"
    nproc = sum(1 for p in os.listdir("/proc") if p.isdigit())
    return (f"load={'/'.join(la)} memavail={mi.get('MemAvailable',0)//1024}MB/{mi.get('MemTotal',0)//1024}MB "
            f"swap_used={(mi.get('SwapTotal',0)-mi.get('SwapFree',0))//1024}MB/{mi.get('SwapTotal',0)//1024}MB "
            f"disk_root={du('/')} disk_ws={du('<workspace>')} procs={nproc} uptime={uptime():.0f}s")

def alive(spec):
    if spec == "-": return True, "n/a"
    kind, arg = spec.split(":", 1)
    if kind == "pid":
        try: pid = int(open(arg).read().strip())
        except Exception: return False, f"pidfile {arg} unreadable"
        if os.path.exists(f"/proc/{pid}"): return True, f"pid {pid}"
        return False, f"pid {pid} from {os.path.basename(arg)} not running"
    if kind == "pgrep":
        r = subprocess.run(["pgrep", "-f", arg], capture_output=True, text=True)
        pids = r.stdout.split()
        return (bool(pids), f"pgrep {arg}: {len(pids)} proc(s)")
    return True, "unknown spec"

def check_targets(s, now):
    st = s.setdefault("targets", {})
    today = dt.datetime.fromtimestamp(now, TZ).strftime("%Y-%m-%d")
    for line in open(os.path.join(D, "targets.tsv")):
        if not line.strip() or line.startswith("#"): continue
        name, spec, f, max_age, until = (line.rstrip("\n").split("\t") + ["-"] * 5)[:5]
        if until != "-" and today > until: continue
        ok_proc, pinfo = alive(spec)
        try: age = now - os.path.getmtime(f)
        except OSError: age = None
        fresh = age is not None and age <= int(max_age)
        healthy = ok_proc and fresh
        prev = st.get(name, {}).get("healthy", True)
        if not healthy and prev:
            why = []
            if not ok_proc: why.append(f"process DOWN ({pinfo})")
            if not fresh: why.append(f"output stale: {os.path.basename(f)} age {('missing' if age is None else f'{age:.0f}s')} > {max_age}s")
            typ = "target_down" if not ok_proc else "target_stale"
            start = (now - age) if age is not None else now
            record(start, now, typ,
                   affected=f"{name}; {spec}; {f}",
                   cause="; ".join(why),
                   fix="alert only; watchdog does not restart processes",
                   notes="First transition to unhealthy. A later RECOVERED line goes to heartbeat.log only.",
                   alert_msg=f"{name} unhealthy: {'; '.join(why)}")
        elif healthy and not prev:
            log(f"RECOVERED {name} ({pinfo}, age {age:.0f}s)")
        st[name] = {"healthy": healthy, "age_s": None if age is None else round(age), "proc": pinfo}

def check_daily_pull(s, now):
    t = dt.datetime.fromtimestamp(now, TZ)
    day = t.strftime("%Y-%m-%d")
    # catch-up (added 2026-12-04): from 06:10 MST, if today's marker is missing, run the idempotent, rate-limited catch-up
    if t.strftime("%H:%M") >= "06:10" and not os.path.exists(f"<brain-root>/raw/research/daily/{day}/.complete"):
        try:
            r = subprocess.run([os.path.join(D, "catchup-daily-pull.sh")], capture_output=True, text=True, timeout=20)
            if "started catch-up" in r.stdout: log("CATCHUP " + r.stdout.strip())
        except Exception as e:
            log(f"catchup error {e!r}")
    if t.strftime("%H:%M") < DAILY_PULL_DEADLINE or s.get("daily_pull_alerted") == day: return
    marker = f"<brain-root>/raw/research/daily/{day}/.complete"
    if not os.path.exists(marker):
        s["daily_pull_alerted"] = day
        rec_s = dt.datetime.strptime(f"{day} 06:00", "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
        record(rec_s, now, "missed_daily_pull",
               affected=f"scripts/daily-pulls/run-daily-pull.sh; {marker}",
               cause=f"{marker} absent after {DAILY_PULL_DEADLINE} MST (06:00 cron job may have been skipped by a box pause)",
               fix="catchup-daily-pull.sh (idempotent) is triggered from 06:10; this alert fires at 06:45 if still missing",
               notes=f"Watchdog first noticed at {mst(now)}.",
               alert_msg=f"daily pull missing: {marker} absent after {DAILY_PULL_DEADLINE} MST (06:00 cron job may have been skipped by a box pause)")

FLEET_LOG = os.environ.get("WATCHDOG_FLEET_LOG", "<brain-root>/backtests/paper-fleet/logs/fleet_loop.log")
FLEET_DUR = os.environ.get("WATCHDOG_FLEET_DUR", "<brain-root>/backtests/paper-fleet/state/run_durations.log")

def _fleet_runs():
    """[(start_epoch, end_epoch|None, start_str)] parsed from fleet_loop.log '=== <date> <time> MST start|exit N' lines."""
    runs = []
    try: lines = open(FLEET_LOG, errors="replace").read().splitlines()[-4000:]
    except OSError: return runs
    for l in lines:
        if not l.startswith("=== 20"): continue
        parts = l[4:].split()
        if len(parts) < 4: continue
        try: e = dt.datetime.strptime(parts[0] + " " + parts[1], "%Y-%m-%d %H:%M:%S").replace(tzinfo=TZ).timestamp()
        except ValueError: continue
        if parts[3] == "start": runs.append([e, None, parts[0] + " " + parts[1]])
        elif parts[3] == "exit" and runs and runs[-1][1] is None: runs[-1][1] = e
    return runs

def check_fleet_runs(s, now):
    """ALERT-ONLY: flag a paper-fleet run whose WALL time is >900 s, or >10x the median of earlier runs (and >300 s).
    Covers the case where fleet_loop.sh has not been restarted with its own in-loop check yet (it skips runs it logged itself)."""
    runs = _fleet_runs()
    seen = set(s.setdefault("fleet_seen", []))
    if "fleet_init" not in s:                       # first run: do not re-alert history (2026-12-04 00:16 run is already disclosed)
        s["fleet_init"] = True
        s["fleet_seen"] = [r[2] for r in runs if r[1] is not None]
        return
    own = []
    try: own = [float(l.split()[0]) for l in open(FLEET_DUR) if l.strip()]
    except OSError: pass
    comp = []                                       # durations of earlier completed runs, in order
    for i, (st, en, key) in enumerate(runs):
        if en is None:                              # still running (or loop died mid-run)
            dur = now - st
            tag = "still running"
            if dur > 900 and ("run:" + key) not in seen:
                seen.add("run:" + key)
                record(st, now, "slow_fleet_run",
                       affected="backtests/paper-fleet/fleet_loop.sh; run_fleet.py; logs/fleet_loop.log",
                       cause=f"run started {key} MST has been {tag} for {dur:.0f}s wall (>900s); likely box/VM pause or stall",
                       fix="alert only; nothing was killed or altered",
                       notes="Still running at detection time; end is the detection clock.",
                       alert_msg=f"paper fleet run started {key} MST has been {tag} for {dur:.0f}s wall (>900s); likely box/VM pause or stall. Alert-only; nothing was killed.")
            continue
        if key in seen or ("run:" + key) in seen:
            seen.add(key); comp.append(en - st); continue
        seen.add(key)
        if any(abs(st - o) <= 5 for o in own): comp.append(en - st); continue   # fleet_loop.sh's own check already covered this run
        dur = en - st
        prior = sorted(comp[-20:])
        med = prior[len(prior) // 2] if len(prior) >= 3 else 0
        comp.append(dur)
        if dur > 900 or (med and dur > 10 * med and dur > 300):
            record(st, en, "slow_fleet_run",
                   affected="backtests/paper-fleet/fleet_loop.sh; run_fleet.py; logs/fleet_loop.log",
                   cause=f"run started {key} MST took {dur:.0f}s wall (median {med:.0f}s; alert at >900s or >10x median); likely box/VM pause or stall",
                   fix="alert only; nothing was killed or altered",
                   notes="Logged from fleet_loop.log by the watchdog (covers the running loop until it is restarted onto the in-loop check).",
                   alert_msg=f"paper fleet run started {key} MST took {dur:.0f}s wall (median {med:.0f}s; alert at >900s or >10x median); likely box/VM pause or stall. Alert-only.")
    s["fleet_seen"] = sorted(seen)[-200:]

VENUE_STALE_S = 180   # per-venue silence (logger monotonic clock) that counts as a dead feed

def check_venues(s, now):
    """Technician 2026-12-04 11:2x MST: alert-only. A venue whose websocket delivered nothing for >VENUE_STALE_S while the
    pulse logger itself is alive (status.json fresh) = silent/half-open stream (binanceus 09:16-11:15, okxus 10:20-11:15 today)."""
    sp = "<workspace>/backup-pulse-logger/status.json"
    try:
        j = json.load(open(sp)); age = now - os.path.getmtime(sp)
        sil = j.get("venue_silence_s")
    except Exception:
        return
    if not sil or age > 90: return
    vs = s.setdefault("venue_stale", {})
    for v, sec in sil.items():
        if sec > VENUE_STALE_S and v not in vs:
            vs[v] = now - sec
            alert(f"{v} quote/trade feed silent for {sec:.0f}s while pulse logger is running (stream likely dead/half-open); rows from this venue are absent, not unchanged")
        elif sec <= VENUE_STALE_S and v in vs:
            st0 = vs.pop(v)
            record(st0, now, "venue_stale", affected=f"{v} feed in backup-pulse-logger; <brain-root>/raw/quotes/{v}",
                   cause=f"{v} websocket silent (venue_silence_s > {VENUE_STALE_S}) while logger process alive",
                   fix="logger reconnect logic (ping/pong watchdog) or ctl.sh restart; watchdog is alert-only",
                   notes="start = detection time minus silence (approx, wall); end = first watchdog run that saw the feed live again")
            log(f"RECOVERED venue feed {v}")

def main():
    now = time.time(); up = uptime()
    s = load()
    hb, hb_up = s.get("last_heartbeat"), s.get("last_uptime")
    if hb:
        gap = now - hb
        if gap > GAP_S:
            mono = (up - hb_up) if hb_up is not None and up >= hb_up else None
            if mono is None:
                kind = "uptime went backwards: box rebooted or was replaced"
            elif gap - mono > 120:
                kind = f"monotonic clock advanced only {mono:.0f}s, so the VM was paused/suspended by the host (processes frozen), not just busy"
            else:
                kind = f"monotonic clock advanced {mono:.0f}s, so the box was running but cron/watchdog did not run (cron down or box overloaded) [2026-12-04: in every such case all loggers were silent at the same time, so treat as a host pause whose clock caught up on resume; see INCIDENT-2026-12-04.md]"
            typ = ("vm_pause" if "paused/suspended" in kind else
                   "box_reboot" if "rebooted" in kind else "watchdog_gap")
            record(hb, now, typ,
                   affected="all box processes; loggers; fleet; cron",
                   cause=kind,
                   fix="watchdog reports on resume; catchup-daily-pull; pulse clock_check drops stale quotes",
                   notes="BOX GAP also written to ALERTS.md. Deduped per start/end/type/detected_by.",
                   alert_msg=f"BOX GAP {gap:.0f}s ({gap/3600:.2f} h): no heartbeat from {mst(hb)} to {mst(now)}; {kind}. Loggers/fleet likely have a hole in this window.")
    if "--simulate-only" in sys.argv: return
    check_targets(s, now)
    check_daily_pull(s, now)
    check_fleet_runs(s, now)
    check_venues(s, now)
    s["last_heartbeat"], s["last_uptime"] = now, up
    save(s)
    log("HB " + snapshot())
    # SA-02c 2026-12-06: hours since last write, also a one-line status file (does not change alerts or process checks)
    try:
        import importlib.util as _il
        _fp = "<brain-root>/ops/cr9/freshness.py"
        _spec = _il.spec_from_file_location("cr9_freshness", _fp)
        _fr = _il.module_from_spec(_spec); _spec.loader.exec_module(_fr)
        _line = _fr.one_line(now=now)
        log("COLLECTORS " + _line)
        _out = os.path.join(D, "collector-freshness.txt")
        open(_out + ".tmp", "w").write(_line + "\n"); os.replace(_out + ".tmp", _out)
    except Exception as _e:
        log(f"COLLECTORS hours-since-write unavailable: {_e}")

if __name__ == "__main__":
    main()
