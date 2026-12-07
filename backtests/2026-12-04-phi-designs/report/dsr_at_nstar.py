"""PHI-DESIGNS report-only DSR at N* (Overseer 3 condition 1, 2026-12-05).

Reads only the saved equity_daily_returns CSVs and the set's var_sr from
results-{block}.json, then calls the locked round-2 stats.dsr (sha
8b8c6efe1fa9a31b7a2c6d30df517733043e1eedbfe293e74af0aa0a1bb41031).

Does not read prices, does not change locked code, does not recompute
var_sr, and does not alter G6 in locked code (209 remains the floor).

Usage (after a block's results exist):
  python3 report/dsr_at_nstar.py --block train --nstar 314
  python3 report/dsr_at_nstar.py --block holdout --nstar 314
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
R2_STATS = BASE.parent / "round2-2026-12" / "code" / "stats.py"
STATS_SHA = "8b8c6efe1fa9a31b7a2c6d30df517733043e1eedbfe293e74af0aa0a1bb41031"
FLOOR_N = 209
VARIANTS = (
    "PHI-TIME-4h",
    "PHI-TIME-1d",
    "PHI-SWING-4h-ST",
    "PHI-SWING-4h-S",
    "PHI-SWING-4h-T",
    "PHI-CONF-4h",
    "PHI-NEST-4h",
)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def load_locked_dsr():
    got = sha256(R2_STATS)
    if got != STATS_SHA:
        sys.exit(f"REFUSED: locked stats.py sha mismatch: {got} != {STATS_SHA}")
    sys.path.insert(0, str(R2_STATS.parent))
    import stats as ST  # noqa: E402

    return ST.dsr


def load_series(path: Path) -> np.ndarray:
    df = pd.read_csv(path)
    if df.shape[1] == 1:
        return df.iloc[:, 0].to_numpy(dtype=float)
    # Series.to_csv writes index + one value column
    return df.iloc[:, -1].to_numpy(dtype=float)


def main() -> None:
    ap = argparse.ArgumentParser(description="Report-only DSR at N* for phi-designs")
    ap.add_argument("--block", required=True, choices=("train", "holdout"))
    ap.add_argument("--nstar", required=True, type=int, help="highest cumulative n_trials on the report date (no de-duplication)")
    ap.add_argument("--base", type=Path, default=BASE)
    args = ap.parse_args()
    if args.nstar < FLOOR_N:
        sys.exit(f"REFUSED: N*={args.nstar} is below the coded floor {FLOOR_N}")

    dsr_fn = load_locked_dsr()
    tag = "A" if args.block == "train" else "B"
    js = args.base / f"results-{args.block}.json"
    if not js.exists():
        sys.exit(f"REFUSED: {js} not found (run the block first)")
    payload = json.loads(js.read_text())
    var_sr = payload["set"]["var_sr"]
    coded_n = payload["set"].get("n_trials_cum", FLOOR_N)

    out = {
        "block": args.block,
        "block_tag": tag,
        "var_sr_source": str(js.relative_to(args.base)) if js.is_relative_to(args.base) else str(js),
        "var_sr": var_sr,
        "n_trials_floor": FLOOR_N,
        "n_trials_coded_in_results": coded_n,
        "n_trials_nstar": args.nstar,
        "stats_py_sha": STATS_SHA,
        "per": {},
    }
    for name in VARIANTS:
        csv = args.base / "results" / name / f"equity_daily_returns-{args.block}.csv"
        if not csv.exists():
            out["per"][name] = {"dsr_floor": None, "dsr_nstar": None, "note": "not measured (equity CSV missing)"}
            continue
        r = load_series(csv)
        floor = dsr_fn(r, FLOOR_N, var_sr)
        nstar = dsr_fn(r, args.nstar, var_sr)
        rec = {
            "T": int(floor.get("T", nstar.get("T", len(r)))),
            "sr": floor.get("sr"),
            "dsr_floor": floor.get("dsr"),
            "sr0_floor": floor.get("sr0"),
            "dsr_nstar": nstar.get("dsr"),
            "sr0_nstar": nstar.get("sr0"),
            "csv": str(csv.relative_to(args.base)) if csv.is_relative_to(args.base) else str(csv),
        }
        out["per"][name] = rec

    dest = args.base / "report" / f"dsr-at-nstar-{args.block}.json"
    dest.write_text(json.dumps(out, indent=2, default=str) + "\n")
    print(json.dumps(out, indent=2, default=str))
    print(f"wrote {dest}", file=sys.stderr)


if __name__ == "__main__":
    main()
