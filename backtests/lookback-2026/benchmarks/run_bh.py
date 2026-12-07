"""Run B&H books for all planned windows. Writes bh_results.json and daily CSVs."""
import os, sys, json
from pathlib import Path
from datetime import datetime
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
os.environ["LB_RUN_START"] = "2022-01-01"
os.environ["LB_DATA"] = str(ROOT / "five-year" / "data")
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(HERE))
import lookback as L
import bh
OUT = HERE / "outputs"; OUT.mkdir(exist_ok=True)
END = L.latest_end(); RS5 = L.den(2022, 1, 1); YS = L.den(2026, 1, 1); DEC = L.den(2025, 12, 1)
WINDOWS = {
    "five_year": (RS5, END),
    "y2026": (YS, END),
    "dec2025_onward": (DEC, END),
    "y2022": (L.den(2022, 1, 1), L.den(2023, 1, 1)),
    "y2023": (L.den(2023, 1, 1), L.den(2024, 1, 1)),
    "y2024": (L.den(2024, 1, 1), L.den(2025, 1, 1)),
    "y2025": (L.den(2025, 1, 1), L.den(2026, 1, 1)),
}
ROWS = ("pf", "maker", "gross")
BOOKS = ["BTC", "ETH", "SOL", "basket"]

def strip_daily(d):
    return {k: v for k, v in d.items() if k != "daily"}

R = dict(
    plan=dict(file="benchmarks/PLAN-2026-12-04-1230-BH-FEE-V4.md",
              sha256="39696b4a73420258784c84e67bd80436212b26b32ca2ff02ac2c6a8606cc4d52"),
    headline="BUY-AND-HOLD BENCHMARKS — descriptive, not a gate pass",
    run_at=datetime.now().astimezone().isoformat(timespec="seconds"),
    cost=dict(
        main="pf = Kraken Pro base-tier taker both legs 0.80%/side = 1.60% RT + measured spread (COST-RULE 2326). This IS official taker both legs (sensitivity b).",
        maker_sensitivity="(a) Kraken Pro base-tier maker both legs 0.40%/side = 0.80% RT + the same measured spread (maker fills not demonstrated).",
        taker_equals_pf="(b) official taker both legs equals the MAIN pass/fail row by construction.",
        official_source=dict(url="https://www.kraken.com/pro/fees", fetched="2026-12-04 12:25:53 MST",
            sha256="5efa6d1d377df3018863322addc42438ea1d85987fdc3af1327cae47d3c11bf3",
            quote='Spot fees, Tier 1: "0.40% maker, 0.80% taker"',
            note="the Owner’s actual fee tier is unknown and is not assumed. Pass/fail stays on the registered 2326 rule."),
    ),
    window_end=L.iso(END),
    books={},
)
for wname, (a, b) in WINDOWS.items():
    W = {}
    for book in BOOKS:
        B = {}
        for row in ROWS:
            res = bh.book_basket(a, b, row) if book == "basket" else bh.book_one(book, a, b, row)
            if res is None:
                B[row] = "not measured"; continue
            if row == "pf":
                path = OUT / f"{wname}_{book}_pf_daily.csv"
                with open(path, "w") as f:
                    f.write("day_end_mst,equity_usd\n")
                    f.write(f"{L.iso(a)},1000.000000\n")
                    for t, e in res["daily"]:
                        f.write(f"{L.iso(t)},{e:.6f}\n")
            B[row] = strip_daily(res)
        W[book] = B
    R["books"][wname] = dict(start=L.iso(a), end_exclusive=L.iso(b), series=W)
    print(wname, "ok", flush=True)
first = {}
for sym in bh.ASSETS:
    d = bh.bars(sym); b0 = bh.first_open(d, RS5)
    first[sym] = dict(first_bar_open_mst=L.iso(int(b0.ts)), open=float(b0.o),
                      first_hourly_in_file_mst=L.iso(int(d.ts.min())))
R["first_bars_five_year"] = first
(HERE / "bh_results.json").write_text(json.dumps(R, indent=1, default=str))
print("wrote bh_results.json")
