"""Environment + module wiring. Call init() BEFORE importing sa_lookback / round-2 copies. Real runs: init() with defaults (LOCKED round-2
ten-year Coinbase snapshot, read in place). Self-test: init(data_dir=<synthetic dir>, spread=<csv>, end_excl=<ts>)."""
import os, sys
from pathlib import Path
import sf_params as P
HERE = Path(__file__).resolve().parent
_done = False
def init(data_dir=None, spread=None, end_excl=None):
    global _done
    if _done: return
    sys.dont_write_bytecode = True
    d = str(data_dir or P.R2_SNAP); s = str(spread or P.SPREAD_CSV)
    os.environ["SA_DATA"] = d; os.environ["SA_SPREAD"] = s; os.environ["ROUND2_SNAP"] = d
    os.environ["ROUND2_END_EXCL"] = str(end_excl or P.END_EXCL)
    for sub in ("r2", "fm"):
        p = str(HERE / sub)
        if p not in sys.path: sys.path.append(p)
    if str(HERE) not in sys.path: sys.path.insert(0, str(HERE))
    sys.path.insert(0, "<brain-root>/ops")
    import round2_v4  # noqa: F401  (Amendment 4 overrides; must precede the other round-2 modules)
    _done = True
