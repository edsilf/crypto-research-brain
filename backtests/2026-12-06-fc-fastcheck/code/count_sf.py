"""APPENDIX A: Block A SIGNAL COUNTS ONLY (no return, no exit, no P&L, no stop outcome) + power flags against POWER_N = 67.
REFUSES unless PREREG-LOG has the three 'shorts-futures PREREG' rows quoting the current PREREG shas. Writes APPENDIX-A-counts.json."""
import sys, json, hashlib, time
from pathlib import Path
CODE = Path(__file__).resolve().parent; SET = CODE.parent; LOG = SET.parent / "PREREG-LOG.md"
sys.path.insert(0, str(CODE)); sys.dont_write_bytecode = True
import numpy as np
import sf_params as P
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
NAMES = {"SHORT-ALLOWED": "PREREG-SHORT-ALLOWED.md", "FUNDING-CARRY": "PREREG-FUNDING-CARRY.md", "HEDGE": "PREREG-HEDGE.md"}
def flag(n): return "UNDERPOWERED-BY-COUNT" if n < P.POWER_N else ("AT-RISK" if n < 1.5 * P.POWER_N else "OK-BY-COUNT")
def check_log():
    text = LOG.read_text()
    for k, f in NAMES.items():
        h = sha(SET / "prereg" / f)
        if not any(r.startswith("|") and "SHORTS-FUTURES PREREG" in r.upper() and k in r.upper() and h in r for r in text.splitlines()):
            sys.exit(f"REFUSED: no PREREG-LOG row for {k} quoting {h}")
def counts():
    import sa_pipeline as SP, sf_carry as CY, fc_pipeline as FP_, fc_engine as FC, hg_pipeline as HP, hg_engine as HG
    a, b = P.FW_START, P.SPLIT; out = {"SA": {}, "FC": {}, "HG": {}}
    ctx = SP.Ctx(); ok = CY.short_ok_from(ctx.fund("okx"))
    s1 = SP.L.s1_signals(); n_long = n_short = 0
    for sym, x in s1.items():
        for t, (side, _) in x["sig"].items():
            if a <= t < b:
                if side == "long": n_long += 1
                elif ok(sym, t): n_short += 1
    for v in ("SA-S1", "SA-V2", "SA-V3", "SA-V4"): out["SA"][v] = dict(long_signals=n_long, short_signals_okx_covered=n_short, note="raw S1 signals before book limits and V filters")
    for v in ("SA-V1", "SA-V6"): out["SA"][v] = dict(short_signals_okx_covered=n_short, note="raw S1 short signals before book limits and V filters")
    s2 = SP.L.s2_data(); R = SP.L.S2_ANCHOR; nl = ns = 0
    while R - 7 * P.D >= a: R -= 7 * P.D
    while R < b:
        if R >= a:
            pk, _ = SP.L.s2_picks(s2, R); sp = SP.L.s2_short_picks(s2, R)
            nl += len(pk or []); ns += len([x for x in (sp or []) if ok(x[0], R)])
        R += 7 * P.D
    out["SA"]["SA-S2-LS"] = dict(long_picks=nl, short_picks_okx_covered=ns, note="weekly picks (J1K1); V5 biweekly takes about half")
    out["SA"]["SA-V5-LS"] = dict(long_picks_weekly=nl, short_picks_weekly=ns, note="biweekly rebalance uses every second rank date")
    import engine as E0
    mkt = E0.Market.from_snapshot()
    for v in SP.FAMILY:
        if v.split("-")[1] in SP.R2_SIG and not v.startswith("SA-FM"):
            k, tf = v.split("-")[1], v.split("-")[2]; sg = SP.R2_SIG[k](mkt, tf)
            out["SA"][v] = dict(long_signals=sum(1 for s in sg if s.side > 0 and a <= s.t_sig < b), short_signals_okx_covered=sum(1 for s in sg if s.side < 0 and a <= s.t_sig < b and ok(s.coin, s.t_sig)))
    for u in ("BTC", "ETH", "SOL", "BASKET"):
        coins = SP.fm_coins(SP.FP.UNITS[u]); nl = ns = 0
        for c in coins:
            g0, g1 = int((a - c.G[0]) // P.H), int((b - c.G[0]) // P.H); it = c.intent_base[max(0, g0):g1]
            nl += int((np.diff(np.r_[0, (it > 0).astype(int)]) == 1).sum()); ns += int((np.diff(np.r_[0, (it < 0).astype(int)]) == 1).sum())
        out["SA"][f"SA-FM-FULL|{u}"] = dict(long_intent_runs=nl, short_intent_runs=ns, note="runs of intent bars; FREE FALL opens nothing")
    for v, d in out["SA"].items():
        n = d.get("short_signals_okx_covered", d.get("short_picks_okx_covered", d.get("short_intent_runs", d.get("short_picks_weekly", 0))))
        d["short_flag"] = flag(n)
    pairs, meas = FP_.load_pairs(); days = FC.decision_days(a, b)
    for v in FP_.FAMILY:
        rule, u = v.split("|"); n = 0
        for c in FP_.coins_of(u):
            m = FC.rule_mask(pairs[c], days, rule, sum(FC.rt_legs("PF", meas[c]))); n += len(FP_.runs_of(m))
        out["FC"][v] = dict(entries=n, flag=flag(n))
    hc, meas = HP.load()
    for v in HP.FAMILY:
        s, u = v[3:].split("|"); G = hc["BTC"].G; ga, gb = HP.idx(G, a), HP.idx(G, b); n = 0
        for c in HP.UNITS[u]: n += len(HG.segments(HG.hedge_mask(hc[c], HG.SETS[s], ga, gb)))
        out["HG"][v] = dict(hedge_segments=n, flag=flag(n))
    return out
def main():
    check_log()
    import sf_env; sf_env.init()
    out = counts()
    meta = dict(written=time.strftime("%Y-%m-%d %H:%M %Z"), block="A", POWER_N=P.POWER_N, rule="count < 67 UNDERPOWERED-BY-COUNT; 67-100 AT-RISK; >= 101 OK-BY-COUNT", counts_only=True)
    (SET / "APPENDIX-A-counts.json").write_text(json.dumps(dict(meta=meta, **out), indent=1))
    print(json.dumps(out, indent=1))
if __name__ == "__main__":
    main()
