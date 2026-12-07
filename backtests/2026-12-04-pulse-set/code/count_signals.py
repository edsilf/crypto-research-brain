"""PULSE SET power flags from COUNTS ONLY (PREREG section 7): raw Block-A signals per variant after declustering and eligibility. No return, no P&L, no exit is computed.
To be run only AFTER the pulse-set CODE LOCK row (PREREG section 7). Output: ../APPENDIX-A-signal-counts.json / .tsv"""
import sys, json
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import pulse_engine as P
import run_pulse as RP
mkt = RP.load_market(P, (HERE.parent / "data" / "taker" / "MANIFEST.tsv").exists())
out = {}
for n in P.VARS:
    if not P.features(mkt, n): out[n] = dict(train_raw=None, holdout_raw=None, flag="NOT MEASURED (taker data absent)"); continue
    a = P.raw_counts(mkt, n, "train"); b = P.raw_counts(mkt, n, "holdout"); ta = sum(a.values())
    out[n] = dict(train_raw=ta, holdout_raw=sum(b.values()), per_coin_train=a, flag=("UNDERPOWERED-BY-COUNT" if ta < 240 else "AT-RISK" if ta < 480 else "ok"))
json.dump(out, open(HERE.parent / "APPENDIX-A-signal-counts.json", "w"), indent=1)
with open(HERE.parent / "APPENDIX-A-signal-counts.tsv", "w") as f:
    f.write("variant\ttrain_raw_signals\tholdout_raw_signals\tpower_flag\n")
    for n, r in out.items(): f.write(f"{n}\t{r['train_raw']}\t{r['holdout_raw']}\t{r['flag']}\n")
print(json.dumps({n: (r["train_raw"], r["holdout_raw"], r["flag"]) for n, r in out.items()}, indent=1))
