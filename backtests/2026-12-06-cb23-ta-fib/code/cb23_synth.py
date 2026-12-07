"""CB-23 synthetic OHLCV for the event controls. Closes/opens come from the harness v2 generators (hx_synth GARCH(1,1) null; AR(1) planted drift); high, low and volume
are generated here from a seeded rng. Synthetic data only. ts starts at WIN0 (2017-01-01 UTC) so cb23_sets i0 = 0."""
import sys
sys.dont_write_bytecode = True
import numpy as np
sys.path.insert(0, "<brain-root>/backtests/_harness")
import hx_synth as S
from cb23_data import WIN0

def ohlcv_from_oc(o, c, seed, hl_scale=0.6):
    """h = max(o,c) * exp(|N(0, hl_scale*sigma_t)|), l = min(o,c) * exp(-|N(0, hl_scale*sigma_t)|), sigma_t = rolling 20-bar std of log returns (floor 0.5%); volume lognormal, mildly tied to |return|."""
    rng = np.random.default_rng([int(seed), 99]); n = len(c); r = np.log(c / o)
    sig = np.array([max(np.std(r[max(0, i - 19):i + 1]) if i > 2 else 0.01, 0.005) for i in range(n)])
    h = np.maximum(o, c) * np.exp(np.abs(rng.normal(0, hl_scale * sig))); l = np.minimum(o, c) * np.exp(-np.abs(rng.normal(0, hl_scale * sig)))
    v = np.exp(rng.normal(10.0, 0.4, n) + 3.0 * np.abs(r))
    return h, l, v

def to_bars(o, c, seed):
    h, l, v = ohlcv_from_oc(o, c, seed); n = len(c)
    return dict(ts=WIN0 + 86400 * np.arange(n, dtype=np.int64), o=np.asarray(o, float), h=h, l=l, c=np.asarray(c, float), v=v, ph=np.zeros(n), coin="SYN")

def null_bars(seed, n):
    o, c = S.null_series(n, np.random.default_rng(int(seed))); return to_bars(o, c, seed)

def planted_bars(seed, n, s_mu):
    o, c = S.planted_series(n, np.random.default_rng(int(seed)), float(s_mu)); return to_bars(o, c, seed)
