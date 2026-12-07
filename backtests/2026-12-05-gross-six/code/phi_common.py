"""PHI-DESIGNS common setup. IMPORT THIS FIRST in every phi module.
- Verifies the sha256 of every LOCKED round-2 module that is reused (no locked file is edited; the round-2 folder is only read).
- Points the round-2 loaders at THIS folder's snapshot copy (data-snapshot/, identical to round2 data-snapshot-10y, MANIFEST-10y sha 4fdab7a7...).
- Imports round2_v4 first (Amendment 4: window 2017-01-01 07:00 UTC .. END_EXCL 2026-12-04 07:00 UTC, SPLIT 2024-01-01 17:00 UTC,
  W placebo band [phi*0.97/1.03, phi*1.03/0.97] = [1.52378, 1.71812], F zigzag per contiguous segment).
No bytecode is written into the round-2 folder."""
import os, sys, hashlib
from pathlib import Path
sys.dont_write_bytecode = True
BASE = Path(__file__).resolve().parent.parent
R2 = BASE.parent / "round2-2026-12" / "code"
LOCKED = {   # round-2 code-hashes.txt (8010891c...), code-hashes-v4.txt (144ab5e1...), signals.py (round-2 Appendix A)
    "common_v2.py": "9c84afd90f7d3d0604039911f1010c357426b541cf6464b1e8d3c9b2dc60bf7c",
    "engine.py": "e87ba33f27ba5962aefe21dfacda653c4e293cca27b06892aadb166e2f03914e",
    "variants.py": "929ae98065ba43b9aa399bdcc0f0db590ec40953d42a4c358e887f4e9be66825",
    "stats.py": "8b8c6efe1fa9a31b7a2c6d30df517733043e1eedbfe293e74af0aa0a1bb41031",
    "controls.py": "55b024dda508c91eb4c26699d9269bf3050e3567c7eb58db414780b79aac252e",
    "pipeline.py": "3810597e9766392d48e9b5f3095ec352a30716749836e571b5af874af3297215",
    "synthetic.py": "db83675e2241981c3e66634fc62dcb72b989bcde86a4008b789aec5ce773a02c",
    "signals.py": "0fce18b7e27b3b75e76f442daa95b710ebdf91e9029a74077cebbd400c631dba",
    "round2_v4.py": "2f538c7c24e76220f4ad2cc2d845b096641241ec7cc67fa7329666666566baa0",
}
for f, h in LOCKED.items():
    got = hashlib.sha256((R2 / f).read_bytes()).hexdigest()
    if got != h: raise SystemExit(f"LOCKED round-2 module changed: {f} {got} != {h}")
os.environ["ROUND2_SNAP"] = os.environ.get("PHI_SNAP", str(BASE / "data-snapshot"))
os.environ.setdefault("ROUND2_END_EXCL", "1796367600")
if str(R2) not in sys.path: sys.path.insert(0, str(R2))
import round2_v4 as R4           # noqa: E402  (must precede the other round-2 modules)
import common_v2 as C, engine as E, stats as ST, signals as S, variants as V, controls as K   # noqa: E402
assert C.SPLIT == 1704128400 and C.WINDOW_START == 1483254000 and C.END_EXCL <= C.CAP_END
PHI = 1.6180339887
BAND = (PHI * 0.97 / 1.03, PHI * 1.03 / 0.97)      # W placebo exclusion band (Amendment 4 sec 6.2) = [1.52378, 1.71812]
SEED0 = 26261204                                   # PREREG sec 9: rng(SEED0 + 100000*block + 1000*variant + control)
def rng_for(block_i, var_i, ctrl_i):
    import numpy as np
    return np.random.default_rng(SEED0 + 100000 * block_i + 1000 * var_i + ctrl_i)
def placebo_q(rng):
    """non-phi ratio base: U[1.30, 2.00] excluding BAND (identical rule to round2_v4.phi_placebo_rho)."""
    while True:
        q = rng.uniform(1.30, 2.00)
        if not (BAND[0] <= q <= BAND[1]): return q
FIB_GRID = [round(0.45 + 0.0025 * i, 4) for i in range(121)]
FIB_GRID = [r for r in FIB_GRID if not (0.598 <= r <= 0.638)]       # round-2 file F placebo grid
