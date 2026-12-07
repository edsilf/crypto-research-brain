"""Daily incremental update for ALL windows including B&H and DCA (PAPER/BACKTEST ONLY; public Coinbase candles only; options NOT MEASURED).
 1. fetch_data.py (2025-12-01 window data, appends only new closed candles)  2. five-year/fetch5.py (appends only new candles)
 3. run.py + make_report.py (lookback)  4. fee-aware/run_fa.py + make_report_fa.py  5. five-year/run5.py + make_report5.py
 6. benchmarks/run_bh.py  7. dca/run_dca.py + dca/make_report_dca.py (DCA tables and charts label lump-sum B&H as C3 (lump-sum B&H))  8. append B&H/fee/V4 sections and redraw overlays with B&H lines
Also runs the ten-year steps (raw/history10y fetch + Kraken cross-check, ten-year/ view, run10, DCA ten-year). Each step has a timeout. Stops extending at 2027-01-01 00:00 MST (cap in lookback.py). Errors, stale data or fetch errors -> ALERTS.md.
Usage: <brain-root>/backtests/.venv/bin/python update.py   Log: UPDATE-LOG.jsonl"""
import subprocess, sys, json, time
from pathlib import Path
from datetime import datetime
HERE = Path(__file__).resolve().parent; PY = sys.executable; ALERTS = "<brain-root>/ALERTS.md"
sys.path.insert(0, str(HERE)); import lookback as L
def sh(rel, tmo=1500):
    try:
        r = subprocess.run([PY, str(HERE / rel)], cwd=(HERE / rel).parent, capture_output=True, text=True, timeout=tmo)
        return r.returncode, (r.stdout + r.stderr)[-600:]
    except subprocess.TimeoutExpired: return 124, f"timeout after {tmo}s"
def fetch_errors(p):
    try: s = json.loads(Path(p).read_text())["series"]
    except Exception as e: return [f"cannot read {p}: {e}"]
    return [f"{k}: {v}" for k, v in s.items() if (v.get("err") if "err" in v else (v.get("daily_err") or v.get("hourly_err")))] if s else []
before = L.latest_end(); steps = {}; notes = []
if before >= L.CAP: notes.append("window complete (cap reached); fetch skipped")
else:
    steps["fetch_2025_12"] = sh("fetch_data.py"); steps["fetch_five_year"] = sh("five-year/fetch5.py", 2400)
    steps["fetch_ten_year"] = sh("../../raw/history10y/fetch10.py", 2400)          # shared ten-year set (Coinbase, paced)
    steps["crosscheck_ten_year"] = sh("../../raw/history10y/crosscheck10.py", 900)  # Kraken archive + public OHLC mismatch stats
    fe = fetch_errors(HERE / "data/fetch_summary.json") + fetch_errors(HERE / "five-year/data/fetch_summary.json")
    notes += fe[:5]
import importlib; importlib.reload(L)
after = L.latest_end(); today0 = int(datetime.now(L.DEN).replace(hour=0, minute=0, second=0, microsecond=0).timestamp())
expected = min(today0, L.CAP)
if after < expected: notes.append(f"data stale: latest complete day end {L.iso(after)} < expected {L.iso(expected)}")
for k, rel, tmo in (("lookback", "run.py", 1800), ("lookback_report", "make_report.py", 1800),
                    ("fee_aware", "fee-aware/run_fa.py", 1800), ("fee_aware_report", "fee-aware/make_report_fa.py", 1800),
                    ("five_year", "five-year/run5.py", 1800), ("five_year_report", "five-year/make_report5.py", 1800),
                    ("bh", "benchmarks/run_bh.py", 600),
                    ("dca", "dca/run_dca.py", 2400), ("dca_report", "dca/make_report_dca.py", 600),
                    ("bh_sections", "benchmarks/append_benchmark_sections.py", 120),
                    ("bh_charts", "benchmarks/add_bh_to_charts.py", 180),
                    # ten-year standing window (the Owner, 2026-12-04 13:23 MST; Amendments ten-year 1331/1332)
                    ("ten_year_view", "ten-year/build_view.py", 600),
                    ("ten_year", "ten-year/run10.py", 1800), ("ten_year_report", "ten-year/make_report10.py", 300),
                    ("dca_ten_year", "ten-year/dca/run_dca10.py", 2400), ("dca_ten_year_report", "ten-year/dca/make_report_dca10.py", 600)):
    steps[k] = sh(rel, tmo)
rcs = {k: v[0] for k, v in steps.items()}
line = dict(at=datetime.now().astimezone().isoformat(timespec="seconds"), end_before=L.iso(before), end_after=L.iso(after), rcs=rcs, notes=notes, final=after >= L.CAP)
with open(HERE / "UPDATE-LOG.jsonl", "a") as f: f.write(json.dumps(line) + "\n")
bad = {k: v for k, v in steps.items() if v[0] != 0}
if bad or notes:
    with open(ALERTS, "a") as f:
        f.write(f"\n- {line['at']} [Crypto Backtester] lookback update.py issue: failed steps {({k: v[0] for k, v in bad.items()})}; notes {notes}. See backtests/lookback-2026/UPDATE-LOG.jsonl\n")
    for k, v in bad.items(): print(k, v[1])
print(json.dumps(line)); sys.exit(1 if bad else 0)
