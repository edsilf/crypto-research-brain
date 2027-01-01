"""Synthetic tests for the Block A guarded loader (template copy).

Uses only made-up bars written to a temporary folder. It never opens market data.
The live brain's test also checks its approved data files; those files are not part of the template.
"""
import sys, tempfile, hashlib, json
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pandas as pd
from block_a_loader import CUTOFF, BlockABoundaryError, read_checked, load_block_a, validate_frame, BASE

def rejected(fn):
    try:
        fn()
    except BlockABoundaryError:
        return
    raise AssertionError("Expected rejection")

def frame(ts):
    return pd.DataFrame({"ts": pd.Series(ts, dtype="int64"), "o": 1.0, "h": 1.0, "l": 1.0, "c": 1.0, "v": 1.0})

assert BASE == HERE.parents[1], BASE  # brain root resolved relative to this file

with tempfile.TemporaryDirectory() as td:
    p = Path(td) / "test.parquet"
    for times, ok in [([CUTOFF - 86400], True), ([CUTOFF], False), ([CUTOFF - 86400, CUTOFF + 86400], False), ([], True)]:
        frame(times).to_parquet(p, index=False)
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        if ok:
            assert len(read_checked(p, h)) == len(times)
        else:
            rejected(lambda: read_checked(p, h))
    rejected(lambda: read_checked(p, "0" * 64))
    rejected(lambda: validate_frame(frame([CUTOFF - 3600, CUTOFF])))
    assert len(validate_frame(frame([CUTOFF - 7200, CUTOFF - 3600]))) == 2

rejected(lambda: load_block_a("../BTC"))
rejected(lambda: load_block_a("BTC", "4h"))
rejected(lambda: load_block_a("NOTAPPROVED"))

index = json.loads((HERE / "approved-files.json").read_text())
assert isinstance(index, dict)
print("PASS: synthetic Block A boundary tests (%d approved files listed in this template copy)." % len(index))
