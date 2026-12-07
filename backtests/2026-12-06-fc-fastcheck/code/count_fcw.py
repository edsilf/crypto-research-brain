"""APPENDIX FC-W: Block A COUNTS ONLY for all 21 FUNDING-CARRY variants (12 locked OKX units + 9 FC-2 Binance-data units): rule runs, N_eff
(cluster, 7-day link), distinct entry weeks, power flags on n and N_eff (POWER_N 67 locked units, 138 BN units). No return, P&L, funding
level or control. Usage: code/count_fcw.py --prelock (needs the frozen drafts, writes APPENDIX-FC-W-counts-prelock.json) or with no flag
(needs both 'shorts-futures FC AMENDMENT' rows quoting the current amendment shas; writes APPENDIX-FC-W-counts.json)."""
import sys, json, hashlib, time
from pathlib import Path
CODE = Path(__file__).resolve().parent; SET = CODE.parent; LOG = SET.parent / "PREREG-LOG.md"
sys.path.insert(0, str(CODE)); sys.dont_write_bytecode = True
import sf_params as P
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
AM = {"FC-1": "AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md", "FC-2": "AMENDMENT-FC-2-2026-12-05-WIDEN.md", "FC-3": "AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md"}

def counts(okx=None, bn=None):
    import fc_pipeline as FP_, fc_engine as FC, fc_wide as W
    pairs, meas = okx if okx is not None else FP_.load_pairs()
    pw, mw, U = bn if bn is not None else W.load_pairs_w()
    out = {}
    a, b = P.FW_START, P.SPLIT; days = FC.decision_days(a, b)
    for v in FP_.FAMILY:
        rule, u = v.split("|"); mm = {c: FC.rule_mask(pairs[c], days, rule, sum(FC.rt_legs("PF", meas[c]))) for c in FP_.coins_of(u)}
        d = W.neff_from_masks(mm, days); d.update(power_n=P.POWER_N, flag_n=W.flag(d["n"], P.POWER_N), flag_neff=W.flag(d["neff_cluster"], P.POWER_N), block=[a, b], data="OKX (locked)")
        out[v] = d
    a, b = W.FW_START_BN, P.SPLIT; days = FC.decision_days(a, b)
    for v in W.FAMILY_W:
        mm = W.base_masks(v, pw, mw, a, b, U)
        d = W.neff_from_masks(mm, days); d.update(power_n=W.POWER_N_BN, flag_n=W.flag(d["n"], W.POWER_N_BN), flag_neff=W.flag(d["neff_cluster"], W.POWER_N_BN), block=[a, b],
                                                 data="Binance Vision (FC-1)", coins_with_runs=sum(1 for m in mm.values() if (m == 1).any()))
        out[v] = d
    return out

def main(prelock):
    if prelock:
        txt = (SET / "prereg" / "AMENDMENT-DRAFT-SHAS.txt").read_text()
        for f in AM.values():
            if sha(SET / "prereg" / "drafts" / f) not in txt: sys.exit(f"REFUSED: frozen draft {f} missing or changed")
    else:
        text = LOG.read_text()
        for k, f in AM.items():
            h = sha(SET / "prereg" / f)
            if not any(r.startswith("|") and f"SHORTS-FUTURES FC AMENDMENT {k}" in r.upper() and h in r for r in text.splitlines()):
                sys.exit(f"REFUSED: no PREREG-LOG row for FC AMENDMENT {k} quoting {h}")
    import sf_env; sf_env.init()
    out = counts()
    cj = SET / "data-binance" / "coverage-bn.json"       # data completeness (metadata): coins with listed files missing are 'not measured'
    inc = sorted(r["perp"] for r in json.loads(cj.read_text()) if r.get("measured") != "yes") if cj.exists() else None
    for v, d in out.items():
        if v.endswith("-BN"): d["coins_not_measured_incomplete_download"] = inc if inc is not None else "coverage-bn.json absent: completeness not measured"
    meta = dict(written=time.strftime("%Y-%m-%d %H:%M %Z"), block="A (train) only", counts_only=True, prelock=prelock,
                rule="flag on n and on N_eff: < POWER_N UNDERPOWERED-BY-COUNT; < 1.5 x POWER_N AT-RISK; else OK-BY-COUNT", holm_m=P.M["FC"], dsr_n_trials=P.N_TRIALS_CUM)
    fn = SET / ("APPENDIX-FC-W-counts-prelock.json" if prelock else "APPENDIX-FC-W-counts.json")
    fn.write_text(json.dumps(dict(meta=meta, FC=out), indent=1)); print(json.dumps(out, indent=1))
if __name__ == "__main__":
    main("--prelock" in sys.argv)
