"""WINTER-CYCLE common setup. IMPORT THIS FIRST in every winter-cycle module.
- Points the round-2 loaders at the LOCKED round-2 ten-year snapshot (round2-2026-12/data-snapshot-10y, MANIFEST-10y sha 4fdab7a7...), read-only.
- Imports phi_common.py, a byte-identical COPY of 2026-12-04-phi-designs/code/phi_common.py (sha cc450c95..., copied 2026-12-04 22:26 MST),
  which verifies the 9 locked round-2 modules and applies round-2 Amendment 4 (window, SPLIT 2024-01-01 17:00 UTC, W placebo band).
- Cost model: the locked round-2 CostModel (Kraken-primary pass/fail) plus two SENSITIVITY rows for Binance.US (bus, bus2x) whose fee is read at run time
  from BINANCEUS-FEES.md (never hard-coded). Nothing here computes a return."""
import os, sys, re, hashlib
from pathlib import Path
sys.dont_write_bytecode = True
CODE = Path(__file__).resolve().parent; BASE = CODE.parent; BT = BASE.parent; BRAIN = BT.parent
SNAP = BT / "round2-2026-12" / "data-snapshot-10y"
MANIFEST_SHA = "4fdab7a784e4bfe1c3642546b41b73e2e34bc814704cea34d7a71e1afe1ee4fb"
SPREAD_CSV = SNAP / "aux" / "kraken_touch_spread_2026-12-03.csv"
os.environ.setdefault("PHI_SNAP", str(SNAP))
if str(CODE) not in sys.path: sys.path.insert(0, str(CODE))
import phi_common as P            # noqa: E402  (verifies locked round-2 files; must precede round-2 modules)
import numpy as np                # noqa: E402
C, E, ST, R4, PL = P.C, P.E, P.ST, P.R4, P.R4.PL
PHI = P.PHI; BAND = P.BAND
SEED0 = 26261222                  # PREREG sec 11: rng(SEED0 + 100000*block + 1000*variant + control)
def rng_for(block_i, var_i, ctrl_i): return np.random.default_rng(SEED0 + 100000 * block_i + 1000 * var_i + ctrl_i)
placebo_q = P.placebo_q           # U[1.30, 2.00] excluding [1.52378, 1.71812]

# ---------------- Binance.US sensitivity rows (decisions.md 2026-12-04 22:26 MST) ----------------
BUS_FILES = (BRAIN / "lookback-2026" / "terms" / "BINANCEUS-FEES.md", BT / "_shared" / "fees" / "BINANCEUS-FEES.md")
def bus_fee_file():
    ex = [p for p in BUS_FILES if p.exists()]
    return ex[0] if len(ex) == 1 else (None if not ex else "AMBIGUOUS")
def parse_bus_taker(text):
    """Returns (fraction, matched_line) or (None, reason). Preferred: a line 'BUS_BASE_TAKER_PCT: <x>%'. Fallback: the FIRST line containing
    'base' and 'taker' and one percentage; if that line holds 0 or >1 percentages -> None (not measured). Never a remembered value."""
    for ln in text.splitlines():
        m = re.match(r"\s*[-*]?\s*`?BUS_BASE_TAKER_PCT`?\s*[:=]\s*([0-9]*\.?[0-9]+)\s*%", ln)
        if m: return float(m.group(1)) / 100.0, ln.strip()
    for ln in text.splitlines():
        u = ln.lower()
        if "base" in u and "taker" in u:
            pc = re.findall(r"([0-9]*\.?[0-9]+)\s*%", ln)
            if len(pc) == 1: return float(pc[0]) / 100.0, ln.strip()
            return None, f"ambiguous base-taker line ({len(pc)} percentages): {ln.strip()[:120]}"
    return None, "no base-taker line"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

class WCCost(E.CostModel):
    """Locked round-2 rows (gross, pf, pf2x, maker, ref070, ref140) unchanged + bus = 2 x BUS base taker + measured Kraken spread proxy RT, bus2x = 2 x bus.
    bus_taker None -> bus rows are NOT MEASURED (the pipeline skips them)."""
    def __init__(self, meas_rt=None, bus_taker=None): super().__init__(meas_rt); self.bus = bus_taker
    @classmethod
    def build(cls, bus_taker=None):
        base = E.CostModel.from_csv(SPREAD_CSV); return cls(base.meas, bus_taker)
    def rt(self, coin, row):
        if row in ("bus", "bus2x"):
            if self.bus is None: raise ValueError("BUS row not measured")
            b = 2 * self.bus + self.meas.get(coin, 0.0); return b * (2 if row == "bus2x" else 1)
        return super().rt(coin, row)
