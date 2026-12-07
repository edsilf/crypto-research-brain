"""Pre-registration (team rule 2026-12-03): before any code runs for a method, its preregistration file is written,
made read-only, sha256-hashed and logged in backtests/PREREG-LOG.md. It is never edited afterwards. A change must be a
dated amendment file (also hashed + logged; only accepted before the method's first trade) or a new method version.
Every run re-hashes the file and blocks the method if it no longer matches the logged hash."""
import hashlib, json, os, re, fcntl, datetime as dt, inspect
from zoneinfo import ZoneInfo
from . import config

def shared_rules(method):
    s = {"risk": {"bankroll_usd": config.BANKROLL, "risk_per_trade": config.RISK_PER_TRADE, "max_open": config.MAX_OPEN,
                  "max_exposure_x_equity": config.MAX_EXPOSURE, "daily_loss_stop": config.DAILY_LOSS_STOP,
                  "min_reward_risk": config.MIN_RR, "min_notional_usd": config.MIN_NOTIONAL,
                  "sizing": "size = 0.5% x marked equity (primary fee row; gross for DEX) / |reference price - stop|, cut to fit the 1x exposure cap",
                  "stops": "every trade has a stop; closed bars after entry are scanned stop-first; a bar opening beyond a level fills at its open; the run price is also checked each run",
                  "no_entry_days_america_denver": "2026-12-09 is a no-entry day for all paper methods (whole calendar day, America/Denver) until the FOMC release time is verified from an official Federal Reserve source and logged (COST-RULE-2026-12-04-0809-FOMC-DEC9-NO-ENTRY.md, sha256 8896b5595ded872ead1ce46714195913d8b3f15e7b8101673a7ad667077a8f85; Lead Brain written approvals item 12). Open positions keep their stops and targets; exits stay managed."},
         "segment": method.segment,
         "costs": {"binding_rule_file": "backtests/COST-RULE-2026-12-03-2220.md",
                   "binding_rule_sha256": "924edd281658997dfa71ba6cddf911a2bc60c8eca1f45a55177cc95d19c64b6b",
                   "model": config.COST_MODEL_CEX if method.segment == "cex" else config.COST_MODEL_DEX,
                   "profiles": __import__("fleet.profiles", fromlist=["labels"]).labels(method.segment),
                   "fills": (
                       "gross at the reference (CEX market: live book mid; stop/target fills: the level; DEX: DexScreener mid); "
                       "each profile charges its own round-trip cost, half booked at entry (entry leg measured twice) and trued up at exit with both measured legs"
                       if method.segment == "cex" else
                       "gross at the reference (CEX market: live Kraken book mid; stop/target fills: the level; DEX: Jupiter executable quote at api.jup.ag/swap/v1/quote, Metis). "
                       "DEX new entries are blocked (no allowed OHLC/trade source after GeckoTerminal was dropped and DexScreener was never allowlisted). "
                       "Open DEX positions are marked and exited on the Jupiter quote. MEV is BLOCKED; the 2% per-side floor binds."
                   ),
                   "book_depth": config.BOOK_DEPTH_NOTE,
                   "stop_fill_note": "stop/target fills found in a bar scan are costed with the book snapshot taken at the processing run (logged book_ts)",
                   "excluded": "instant-buy / Kraken+ / simple-app routes as pass/fail; Coinbase Exchange table; fees.md line 467 ignored per the cost rule"},
         "controls": {"baseline": "equal-weight buy-and-hold of the method's universe from its first run (costs per the segment model on entry); for DEX, re-formed only when the memecoin rotation changes",
                      "random_control": "for every strategy entry, one entry on a uniformly random coin of the same universe (seed = sha256(trade_id)), same side, same stop and target distance in %, same max holding time, same 0.5% risk sizing on its own $1,000 book"},
         "no_lookahead": "decisions use closed 1h bars (open + 3600 <= decision time) and prices/books/trades observed at decision time only",
         "verdict_bar": {"pass": "closed trades >= 100 AND t_stat > 3 (pass/fail cost) AND pass/fail net return > baseline AND > random control AND net return at 2x cost > 0, > baseline and > random control AND DSR >= 0.95 AND >= 30 days of paper",
                         "fail": "closed trades >= 100 and any pass condition false", "pending": "otherwise",
                         "BLOCKED": "a required results field is missing or not measurable (e.g. DEX net costs, stubs)",
                         "approval": "paper results are never self-approved; Overseers and the Owner decide"},
         "cex_universe": {"majors": config.MAJORS, "alts": config.ALTS, "pricing": "Coinbase Exchange public candles/book; Kraken public fallback; never Binance price data"}}
    am = [dict(id=a["id"], path=a["path"], sha256=a["sha256"]) for a in config.AMENDMENTS if a["segment"] == method.segment]
    if am: s["costs"]["applied_amendments"] = am      # key only present when an amendment applies (keeps unaffected specs' hashes stable)
    if method.segment == "dex":
        s["memecoin_universe"] = config.MEME_RULE
    return s

def spec_of(method):
    spec = {"method": method.name, "version": method.version, "category": method.category, "stub": method.stub,
            "description": method.description, "rules": method.RULES, "shared": shared_rules(method),
            "extra_books": method.extra_books}
    for f in getattr(method, "hash_files", []):
        spec.setdefault("data_file_sha256", {})[os.path.basename(f)] = hashlib.sha256(open(f, "rb").read()).hexdigest()
    return spec

def spec_hash(spec):
    return hashlib.sha256(json.dumps(spec, sort_keys=True, default=str).encode()).hexdigest()

def file_sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def path_of(method):
    fn = f"{method.name}.md" if method.version == "v1" else f"{method.name}.{method.version}.md"
    return os.path.join(config.PREREG_DIR, fn)

def _stamp(now):
    utc = dt.datetime.fromtimestamp(now, dt.timezone.utc)
    return utc.strftime("%Y-%m-%dT%H:%M:%SZ"), utc.astimezone(ZoneInfo("America/Denver")).strftime("%Y-%m-%d %H:%M %Z")

def log_prereg(now, method_ver, path, sha, note):
    """Append one row in the team's existing PREREG-LOG.md format:
    | logged (America/Denver) | test | path (relative to the brain root) | sha256 | note |"""
    new = not os.path.exists(config.PREREG_LOG)
    brain = os.path.dirname(os.path.dirname(config.PREREG_LOG))
    with open(config.PREREG_LOG, "a") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        if new:
            f.write("# PREREG-LOG (immutable pre-registrations; changes only via dated amendment files)\n\n"
                    "| logged (America/Denver) | test | path | sha256 | note |\n|---|---|---|---|---|\n")
        u, d = _stamp(now)
        f.write(f"| {d} | paper-fleet {method_ver} | {os.path.relpath(path, brain)} | {sha} | {note}; logged {u} UTC; written, chmod 444 and hashed BEFORE any code ran for this method; paper only |\n")
        fcntl.flock(f, fcntl.LOCK_UN)

def write_amendment(method, slug, text, new_spec_hash, now):
    """Dated amendment (immutable, hashed, logged). Accepted by ensure() only before the method's first trade."""
    os.makedirs(config.AMEND_DIR, exist_ok=True)
    u, d = _stamp(now)
    p = os.path.join(config.AMEND_DIR, f"{u[:10]}-{method.name}-{method.version}-{slug}.md")
    body = f"# Amendment {u[:10]}: {method.name} {method.version} — {slug}\n\n- Written {u} UTC ({d})\n- new_rules_sha256: `{new_spec_hash}`\n\n{text}\n"
    with open(p, "x") as f: f.write(body)
    os.chmod(p, 0o444)
    sha = file_sha(p); log_prereg(now, f"{method.name}/{method.version} AMENDMENT", p, sha, slug)
    return p, sha

def _accepted_amendment_hashes(method, mstate):
    out = []
    for a in mstate.get("amendments", []):
        if os.path.exists(a["path"]) and file_sha(a["path"]) == a["sha"]:
            m = re.search(r"new_rules_sha256: `([0-9a-f]{64})`", open(a["path"]).read())
            if m: out.append(m.group(1))
    return out

def _amendments_ok(method, spec):
    """every amendment that applies to this method's segment must exist, match its sha256, be logged in the team PREREG-LOG
    and be referenced by the method's current rules (spec.shared.costs.applied_amendments)."""
    applied = {a["id"]: a for a in spec["shared"]["costs"].get("applied_amendments", [])}
    out, log_txt = [], (open(config.TEAM_PREREG_LOG).read() if os.path.exists(config.TEAM_PREREG_LOG) else "")
    for a in config.AMENDMENTS:
        if a["segment"] != method.segment: continue
        fp = os.path.join(config.BRAIN_ROOT, a["path"])
        if a["id"] not in applied: return None, f"amendment {a['id']} not referenced by the method's rules"
        if not os.path.exists(fp): return None, f"amendment file missing: {a['path']}"
        if file_sha(fp) != a["sha256"]: return None, f"amendment file {a['path']} sha256 mismatch"
        if a["sha256"] not in log_txt: return None, f"amendment sha256 {a['sha256'][:12]} not found in PREREG-LOG.md"
        out.append(a)
    return out, ""

def ensure(method, mstate, now):
    spec = spec_of(method); h = spec_hash(spec); p = path_of(method)
    if os.path.exists(p):
        if not mstate.get("prereg_file_sha256"):
            return False, f"BLOCKED: {p} exists but is not in fleet state/PREREG-LOG; refusing to adopt an unlogged file"
        if file_sha(p) != mstate["prereg_file_sha256"]:
            return False, f"BLOCKED: preregistration file {os.path.basename(p)} was modified (sha mismatch vs PREREG-LOG)"
        if h == mstate["rules_sha256"] or h in _accepted_amendment_hashes(method, mstate):
            return True, "registered"
        pins = [a for a in mstate.get("amendments", []) if a.get("fleet_amendment")]
        if pins and h == pins[-1]["new_rules_sha256"]:
            ok, why = _amendments_ok(method, spec)
            return (True, "registered") if ok is not None else (False, f"BLOCKED: {why}")
        # a logged, hash-verified cost amendment that this method's rules now reference: pin the amended rules hash
        ok, why = _amendments_ok(method, spec)
        have = {a["id"] for a in mstate.get("amendments", []) if a.get("fleet_amendment")}
        new = [a for a in (ok or []) if a["id"] not in have]
        if ok and new:
            for a in new:
                mstate.setdefault("amendments", []).append(dict(fleet_amendment=True, id=a["id"], path=os.path.join(config.BRAIN_ROOT, a["path"]),
                     sha=a["sha256"], new_rules_sha256=h, accepted_ts=now, accepted_iso=_stamp(now)[0], prior_rules_sha256=mstate["rules_sha256"]))
            return True, f"cost amendment accepted: {', '.join(a['id'] for a in new)} (amended rules hash pinned {h[:12]}; original registration {mstate['rules_sha256'][:12]} kept)"
        return False, (f"BLOCKED: {method.name} {method.version} code rules hash {h[:12]} != registered {mstate['rules_sha256'][:12]}"
                       + (f" ({why})" if why else "") + "; write a dated amendment or register a new version")
    code = inspect.getsource(inspect.getmodule(method.__class__))
    u, d = _stamp(now)
    txt = [f"# Pre-registration: {method.name} {method.version} ({method.category}, segment {method.segment}{', STUB' if method.stub else ''})", "",
           f"- Registered: {u} UTC ({d}), before any code ran for this method.",
           f"- Rules SHA-256: `{h}` (sha256 of the canonical JSON below, sort_keys=True)",
           f"- Module source SHA-256 (informational): `{hashlib.sha256(code.encode()).hexdigest()}`",
           "- PAPER ONLY. No real orders; public market-data endpoints only; no Binance price data.",
           "- IMMUTABLE: this file is read-only and its file hash is in backtests/PREREG-LOG.md. Changes go in a dated amendment (preregistration/amendments/) or a new method version.",
           "", "## Description", method.description, "", "## Exact rules (canonical spec)", "```json",
           json.dumps(spec, indent=2, sort_keys=True, default=str), "```", ""]
    with open(p, "x") as f: f.write("\n".join(txt))
    os.chmod(p, 0o444)
    fsha = file_sha(p)
    log_prereg(now, f"{method.name}/{method.version}", p, fsha, f"rules_sha256 {h[:16]}…; {method.category}; segment {method.segment}" + ("; STUB" if method.stub else ""))
    mstate.update(rules_sha256=h, prereg_file_sha256=fsha, registered_ts=now, registered_iso=u)
    return True, "newly registered"
