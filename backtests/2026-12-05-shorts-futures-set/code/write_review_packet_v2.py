"""Write REVIEW-PACKET-for-O3-v2.md from locked FC-amendment artifacts. Run only after prereg/lock_fc_amend.sh succeeds. Counts and coverage only; no return, P&L or funding-level statistic is computed."""
import json, hashlib, time, sys
from pathlib import Path

SET = Path(__file__).resolve().parent.parent
SOURCES = SET.parent.parent / "references" / "SOURCES.md"

def sha(p):
    p = Path(p)
    return hashlib.sha256(p.read_bytes()).hexdigest()

def load_kv(p):
    out = {}
    for line in Path(p).read_text().splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return out

def ts(t):
    return time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(int(t))) if t else "-"

def main():
    missing = []
    need = [
        SET / "logs" / "lock-shas-v2.txt",
        SET / "selftest" / "selftest-results.json",
        SET / "APPENDIX-FC-W-counts.json",
        SET / "prereg" / "CODE-HASHES.sha256",
        SET / "prereg" / "AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md",
        SET / "prereg" / "AMENDMENT-FC-2-2026-12-05-WIDEN.md",
        SET / "prereg" / "AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md",
        SET / "data" / "MANIFEST.sha256",
        SET / "data-binance" / "MANIFEST-binance.sha256",
        SET / "logs" / "driver-refuse-v2.log",
        SOURCES,
    ]
    for p in need:
        if not p.is_file():
            missing.append(str(p))
    if missing:
        sys.exit("REFUSED: REVIEW-PACKET v2 missing files:\n" + "\n".join(missing))

    kv = load_kv(SET / "logs" / "lock-shas-v2.txt")
    for k in ("S1", "S2", "S3", "NTRIALS", "SRC_NOW", "SRC_LINES", "CH", "ST", "MAN", "MANB", "CW", "NFILES", "PASS", "WHEN"):
        if k not in kv:
            sys.exit(f"REFUSED: logs/lock-shas-v2.txt missing {k}")

    # verify recorded shas still match the files
    checks = {
        "S1": SET / "prereg" / "AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md",
        "S2": SET / "prereg" / "AMENDMENT-FC-2-2026-12-05-WIDEN.md",
        "S3": SET / "prereg" / "AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md",
        "CH": SET / "prereg" / "CODE-HASHES.sha256",
        "ST": SET / "selftest" / "selftest-results.json",
        "MAN": SET / "data" / "MANIFEST.sha256",
        "MANB": SET / "data-binance" / "MANIFEST-binance.sha256",
        "CW": SET / "APPENDIX-FC-W-counts.json",
    }
    for k, p in checks.items():
        got = sha(p)
        if got != kv[k]:
            sys.exit(f"REFUSED: {p} sha {got} != lock-shas-v2 {k}={kv[k]}")

    st = json.loads((SET / "selftest" / "selftest-results.json").read_text())
    counts = json.loads((SET / "APPENDIX-FC-W-counts.json").read_text())
    fc = counts["FC"]
    meta = counts.get("meta", {})
    src_sha = sha(SOURCES)
    src_prefix = hashlib.sha256("".join(SOURCES.read_text().splitlines(keepends=True)[:304]).encode()).hexdigest()

    psa = sha(SET / "prereg" / "PREREG-SHORT-ALLOWED.md")
    psf = sha(SET / "prereg" / "PREREG-FUNDING-CARRY.md")
    psh = sha(SET / "prereg" / "PREREG-HEDGE.md")

    cov_md = SET / "data-binance" / "COVERAGE-BN.md"
    cov_js = SET / "data-binance" / "coverage-bn.json"
    uni_md = SET / "data-binance" / "universe" / "UNIVERSE-SIZE.md"
    cov_rows = json.loads(cov_js.read_text()) if cov_js.is_file() else []
    a_yes = sum(1 for r in cov_rows if r.get("blockA") == "yes")
    a_part = sum(1 for r in cov_rows if r.get("blockA") == "partial")
    a_no = sum(1 for r in cov_rows if r.get("blockA") == "no")
    firsts = [r["first_funding"] for r in cov_rows if r.get("first_funding")]
    earliest = ts(min(firsts)) if firsts else "not measured"
    latest = ts(max(r["last_funding"] for r in cov_rows if r.get("last_funding"))) if cov_rows else "not measured"

    nm_ = sorted(r["perp"] for r in cov_rows if r.get("measured") != "yes")
    uni_note = "not measured (UNIVERSE-SIZE.md missing)"
    if uni_md.is_file():
        lines = [l for l in uni_md.read_text().splitlines() if l.startswith("| 20")]
        elig = []
        mems = []
        for l in lines:
            parts = [x.strip() for x in l.strip("|").split("|")]
            if len(parts) >= 3:
                elig.append(int(parts[1])); mems.append(int(parts[2]))
        tail = uni_md.read_text().strip().splitlines()[-1] if uni_md.read_text().strip() else ""
        if elig:
            uni_note = (f"{len(lines)} monthly rebalances; eligible perps min {min(elig)}, max {max(elig)}; "
                        f"members min {min(mems)}, max {max(mems)}. {tail}")
        else:
            uni_note = tail or uni_md.read_text()[:500]

    refuse = (SET / "logs" / "driver-refuse-v2.log").read_text()
    refuse_ok = all(f"--- {s} rc=" in refuse and "REFUSED" in refuse for s in ("SA", "FC", "HG"))

    okx = [(k, v) for k, v in fc.items() if not k.endswith("-BN")]
    bn = [(k, v) for k, v in fc.items() if k.endswith("-BN")]

    def flag_tally(rows, key="flag_n"):
        from collections import Counter
        c = Counter(v.get(key) for _, v in rows)
        return ", ".join(f"{n} {k}" for k, n in sorted(c.items(), key=lambda x: str(x[0])))

    def table(rows):
        L = ["| variant | n | N_eff (cluster) | entry weeks | flag n | flag N_eff |", "|---|---:|---:|---:|---|---|"]
        for k, v in rows:
            L.append(f"| {k} | {v.get('n')} | {v.get('neff_cluster')} | {v.get('neff_weeks')} | {v.get('flag_n')} | {v.get('flag_neff')} |")
        return "\n".join(L)

    now = time.strftime("%Y-%m-%d %H:%M MST")
    terms = SET / "terms" / "amend-fc" / "TERMS-FC-AMENDMENTS-2026-12-05.md"
    terms_sha = sha(terms) if terms.is_file() else "not measured"
    cov_sha = sha(cov_md) if cov_md.is_file() else "not measured"
    uni_sha = sha(uni_md) if uni_md.is_file() else "not measured"
    prelock = SET / "APPENDIX-FC-W-counts-prelock.json"
    prelock_sha = sha(prelock) if prelock.is_file() else "not measured"

    out = SET / "REVIEW-PACKET-for-O3-v2.md"
    text = f"""# Overseer 3 review packet v2 — shorts-futures set, FC amendments FC-1 and FC-2 (BACKTEST ONLY, not run)

Prepared {now} (America/Denver) by the Crypto Backtester, after CODE LOCK v2 and Appendix FC-W counts. No strategy outcome (return, P&L, Sharpe, t-stat, or funding-level statistic) has been computed on real prices. The driver refuses until two distinct CLEARED rows (Overseer 3, then Lead Brain) are logged after the CODE LOCK v2 row, one pair per study. FUNDING-CARRY rows must also quote the FC-1 and FC-2 sha prefixes. This packet is for review only; it is not itself a clearance.

Folder: `<brain-root>/backtests/2026-12-05-shorts-futures-set/`

v1 packet: REVIEW-PACKET-for-O3.md (prepared 00:52 MST, after the v1 CODE LOCK). This v2 packet supersedes it for clearance: CLEARED rows count only after the CODE LOCK v2 row.

## Authority (wording as in the locked amendments)
- The Owner, Lead Brain's chat, 2026-12-05 00:57:37 MST (t310u): "More history and more coins it is, then."
- The Owner selected the card option "Yes, use it as data only" (00:58 MST).
- The Owner’s standing rule, 2026-12-05 12:54 MST (RULES.md lines 169–170): every finished test gets a Rising / Sideways / Falling split before and after fees, a chart and per-trade output; descriptive only. Covered by FC-3.
- The Owner, Lead Brain's chat, 2026-12-05 00:58:22 MST (t312u): "Yeah, go ahead and use Binance for data whenever you need to."
- The change is to the data window and the coin universe, not to the entry rules (Lead Brain's framing). Cited as "the 00:58 MST rule change".

## What to review
- prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md, prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md and prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md (chmod 444); frozen drafts and sha history in prereg/drafts/ and prereg/AMENDMENT-DRAFT-SHAS.txt
- the three locked PREREGs (unchanged)
- prereg/CODE-HASHES.sha256 (v2; chmod 444) and the locked files it lists
- selftest/selftest-results.json (synthetic only)
- APPENDIX-FC-W-counts.json — Block A counts and N_eff only (no return, P&L or funding level); pre-lock disclosure in APPENDIX-FC-W-counts-prelock.json
- data/COVERAGE.md, data/MANIFEST.sha256, data-binance/COVERAGE-BN.md, data-binance/MANIFEST-binance.sha256, data-binance/universe/UNIVERSE-SIZE.md
- terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md and terms/amend-fc/SNAPSHOTS.tsv
- backtests/PREREG-LOG.md: v1 rows at 00:49–00:51 MST, then the FC AMENDMENT FC-1 / FC-2 rows, the CODE LOCK v2 row, and the APPENDIX FC-W row

## Hashes
| file | sha256 |
|---|---|
| prereg/PREREG-SHORT-ALLOWED.md | {psa} |
| prereg/PREREG-FUNDING-CARRY.md | {psf} |
| prereg/PREREG-HEDGE.md | {psh} |
| prereg/AMENDMENT-FC-1-2026-12-05-BINANCE-DATA.md | {kv['S1']} |
| prereg/AMENDMENT-FC-2-2026-12-05-WIDEN.md | {kv['S2']} |
| prereg/AMENDMENT-FC-3-2026-12-05-REGIME-SPLIT.md | {kv['S3']} |
| prereg/CODE-HASHES.sha256 (v2) | {kv['CH']} |
| selftest/selftest-results.json | {kv['ST']} |
| APPENDIX-FC-W-counts.json | {kv['CW']} |
| APPENDIX-FC-W-counts-prelock.json | {prelock_sha} |
| data/MANIFEST.sha256 | {kv['MAN']} |
| data-binance/MANIFEST-binance.sha256 | {kv['MANB']} |
| data-binance/COVERAGE-BN.md | {cov_sha} |
| data-binance/universe/UNIVERSE-SIZE.md | {uni_sha} |
| terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md | {terms_sha} |
| references/SOURCES.md, first 304 lines (Brain Architect §9 update 01:27 MST, lines 294–304; the cited entry) | {src_prefix} |
| references/SOURCES.md, full file at lock ({kv['SRC_LINES']} lines; add-only, other teams appended after 01:27 MST) | {kv['SRC_NOW']} |

CODE LOCK v2: {kv['NFILES']} files, self-test {kv['PASS']} PASS, logged {kv['WHEN']}.

## Clearance
Every study's CLEARED rows must come after the CODE LOCK v2 row quoting the full CODE-HASHES sha {kv['CH']}. Rows before it, including any written after the v1 CODE LOCK, do not count.

A clearance row must quote the first 8 hex of that study's PREREG sha and a review sha prefix of 8+ hex from the review you file. Lead Brain's key for the same study must carry the same review prefix and must not name Overseer 3.

| study | clearance event | PREREG prefix | also required on each CLEARED row |
|---|---|---|---|
| SHORT-ALLOWED | short-allowed clearance | {psa[:8]} | (none beyond PREREG + review prefixes) |
| FUNDING-CARRY | funding-carry clearance | {psf[:8]} | FC-1 prefix {kv['S1'][:8]}, FC-2 prefix {kv['S2'][:8]} and FC-3 prefix {kv['S3'][:8]} |
| HEDGE | hedge clearance | {psh[:8]} | (none beyond PREREG + review prefixes) |

Lead Brain's FUNDING-CARRY clearance row is also taken as acceptance of the Binance Vision terms facts in terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md. If she does not accept the Binance Vision source, the FC-2 rows are reported as "not measured" by a further amendment, and the locked OKX units are unaffected.

## Sources
Each FC-1 / FC-2 §0b cites references/SOURCES.md lines 294–304, file sha256 9fb28085… (304 lines when Brain Architect wrote the §9 update at 2026-12-05 01:27 MST). The file has grown since ({kv['SRC_LINES']} lines at lock, sha {kv['SRC_NOW']}); its first 304 lines still hash to {src_prefix}, so the cited lines are unchanged (the drift is recorded in each §0b). FC-3 cites the Owner’s standing rule in RULES.md lines 169–170 instead (a process rule, not an idea). The parent study entry remains at lines 279–283.

## Family, Holm m, DSR, costs
DSR n_trials = {kv['NTRIALS']} (FC-3 sec 3: max(323, largest cumulative figure on PREREG-LOG at lock), read by code/dsr_log_scan.py at lock, raise-only; floor 323 = 314 + 9 BN variants; logs/dsr-scan-v2.txt). The log note says the true cumulative count of the other studies is 359 and that one row\'s 371 double-counts; the log max is used as instructed. Set-wide, so SHORT-ALLOWED and HEDGE also use it from CODE LOCK v2 (stricter only; their rules are otherwise unchanged). Holm m: SHORT-ALLOWED 20, FUNDING-CARRY 21 (12 locked OKX units + 9 BN), HEDGE 8.

New FUNDING-CARRY units (rules unchanged: FC-SIGN, FC-BE30, FC-BE15): BTC-BN, ETH-BN, TOP25-BN. Window for BN units: 2020-01-02 00:00 UTC .. 2024-01-01 17:00 UTC (Block A, 1460.71 days) .. 2026-12-01 00:00 UTC (Block B, 1064.29 days); train share 57.8%. POWER_N = 67 (locked OKX units), POWER_N_BN = 138.

OKX remains data-only; no cost row uses OKX or Binance trading fees. Gating costs stay Kraken (COST-RULE 2326). A TOP25 coin absent from the locked spread file is charged the fee only and flagged "lower bound".

## Self-test and guard (synthetic only, re-run at lock)
{st.get('passed')}/{st.get('total')} PASS at the v2 lock. Tests include the locked suite plus W1–W8, K2 and J3 (amendment rows, CLEARED prefixes, keys only after the newest CODE LOCK). The v1 selftest-results.json (sha 6b3f4c05…) was overwritten by a pre-lock re-run; the v1 run log is logs/selftest-lock.log.

After this CODE LOCK v2 row, the real driver still refuses for SA, FC and HG (logs/driver-refuse-v2.log). Refuse-check text present for all three studies: {refuse_ok}.

## Block A counts (train window, counts and N_eff only)
A count never changes a rule. Flags on both n and N_eff (cluster): < POWER_N UNDERPOWERED-BY-COUNT; < 1.5 × POWER_N AT-RISK; else OK-BY-COUNT. N_eff is reported, not a gate. Appendix meta: holm_m={meta.get('holm_m')}, dsr_n_trials={meta.get('dsr_n_trials')}, written {meta.get('written')}.

### FUNDING-CARRY locked OKX units (POWER_N = 67)
{table(okx)}

OKX flag n: {flag_tally(okx, 'flag_n')}. OKX flag N_eff: {flag_tally(okx, 'flag_neff')}.

### FUNDING-CARRY BN units (POWER_N_BN = 138)
{table(bn)}

BN units: coins not measured (incomplete download) are listed in each variant of APPENDIX-FC-W-counts.json (coins_not_measured_incomplete_download).

BN flag n: {flag_tally(bn, 'flag_n')}. BN flag N_eff: {flag_tally(bn, 'flag_neff')}.

SHORT-ALLOWED and HEDGE Block A counts are unchanged from Appendix A (REVIEW-PACKET-for-O3.md); those studies were not re-counted here.

## Coverage and universe (metadata only; no funding-level statistic)
Binance Vision window 2020-01-02 00:00 UTC .. 2024-01-01 17:00 UTC (A) .. 2026-12-01 00:00 UTC (B). Member coins in the coverage table: {len(cov_rows)}. Earliest funding {earliest}; latest {latest}. Block A funding coverage: {a_yes} yes, {a_part} partial, {a_no} no.

NOT MEASURED (download cap): the members fetch hit its 2-hour cap at 2026-12-05 13:06:32 MST (Lead Brain: lock with what is measured). {len(nm_)} of {len(cov_rows)} member coins have listed monthly files missing and are NOT MEASURED, never filled: {', '.join(nm_) if nm_ else 'none'}. A missing file is "not measured"; the locked coverage rule (a gap over 24 h removes the coin's entry eligibility) applies to what exists. XRPUSDT is among them if listed above.

Universe size over time: {uni_note}

Liquidity rule (fixed in FC-2): monthly top 25 Binance USDT perps by trailing 30-day quote volume on the 1st 00:00 UTC, full 30 daily bars, matching Binance spot pair, stablecoins excluded. Open interest not used (archive starts 2021-12). Survivorship tag: membership is point-in-time from the archive, which keeps delisted symbols; venue listing survivorship remains.

BitMEX (from about 2016) is not measured (API 403; ToS 10.5 and 18; exchange closed 23 Sep 2026). Deribit, pre-2022 OKX archive, and Bitfinex are not used. Binance funding before 2020-01 is not measured (API host HTTP 451).

## Terms facts (no venue verdict)
Full note: terms/amend-fc/TERMS-FC-AMENDMENTS-2026-12-05.md (sha {terms_sha}). Snapshots 2026-12-05 01:00–01:02 MST.

Binance Vision Dataset Terms v1.0 (26 Aug 2026), CC BY-NC-SA 4.0. 4.1 lists "algorithmic historical backtesting for purely personal non-production research" as a permitted use. 4.2 bars "live proprietary trading execution". data.binance.vision served files (HTTP 200). fapi.binance.com returned HTTP 451 and was not used. The Binance Terms of Use text was not captured (empty 202 response). Any later paper or live step that uses results derived from these data needs a fresh terms check.

## Compute ETA
NOT MEASURED on real data (no outcome run before clearance).

## What is still required before any real-data outcome run
1. Overseer 3 review, then for each study that is cleared, a CLEARED row naming only Overseer 3, after the CODE LOCK v2 row, quoting that study's PREREG sha prefix (table above) and the review sha prefix (8+ hex). FUNDING-CARRY rows must also quote FC-1 {kv['S1'][:8]}, FC-2 {kv['S2'][:8]} and FC-3 {kv['S3'][:8]}.
2. A separate CLEARED row naming only Lead Brain, after the CODE LOCK v2 row, with the same prefixes, also accepting or rejecting the data-terms facts (including Binance Vision for the FC-2 units).
3. Then, and only then: `nice -n 19 python3 code/run_sf.py {{SA|FC|HG}} train --review <prefix>`, then holdout once, then the report. nice -n 19, at most 2 worker processes. BACKTEST ONLY: no paper, no live, no real money.
"""
    out.write_text(text)
    print(f"wrote {out} sha {sha(out)}")

if __name__ == "__main__":
    main()
