"""Append one row to backtests/LEDGER.md from <folder>/results.json -> runs[-1]['ledger'] (written by each test script)."""
import json, sys, os
folder = os.path.abspath(sys.argv[1]); led = os.path.join(os.path.dirname(folder), "LEDGER.md")
r = json.load(open(os.path.join(folder, sys.argv[2] if len(sys.argv) > 2 else "results.json")))["runs"]
rows = r[-1].get("ledger", [])
hdr = "# Backtest ledger (one row per test run; appended by each test's run.sh)\n\n| date | test name | folder | data range | trade/sample count | key metric(s) | t-stat | pass/fail vs bar |\n|---|---|---|---|---|---|---|---|\n"
if not os.path.exists(led): open(led, "w").write(hdr)
with open(led, "a") as f:
    for x in rows:
        f.write("| " + " | ".join(str(x.get(k, "not measured")) for k in ("date", "test", "folder", "data_range", "n", "metrics", "t_stat", "verdict")) + " |\n")
print("ledger rows appended:", len(rows))
