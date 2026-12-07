"""S1 signal parity on the TEN-YEAR snapshot (signals only): runs the locked parity_s1.py with round2_v4 applied, then renames its output to parity-s1-results-10y-snapshot.txt."""
import runpy, os
from pathlib import Path
import round2_v4  # noqa: F401
BASE = Path(__file__).resolve().parent.parent; out = BASE / "parity-s1-results.txt"
assert not out.exists(), "parity-s1-results.txt exists; refusing to overwrite"
runpy.run_path(str(Path(__file__).resolve().parent / "parity_s1.py"), run_name="__main__")
out.rename(BASE / "parity-s1-results-10y-snapshot.txt")
