"""WINTER-2: builds null_tables_w2.json from SYNTHETIC Gaussian random walks only (no real data), for the FractalWave-length windows of idea 3
(W = 40, 50, 60, 70, 80, 90 days). Identical method to the winter-cycle make_null_tables.py (sha 94e2d44d...): g_W[k] = E[tapered P_k / increment
variance], S = 20000 walks per W, seed 26261222 + W; null exceedance rates from a second independent set (seed 36261222 + W). Also records, per W,
the null rate of a STRONG dominant cycle with period in [9, 19] days (idea 3 rule) and of that plus a phi pair."""
import json, sys, numpy as np
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import wc_spectral as WS
WINDOWS = (40, 50, 60, 70, 80, 90); S = 20000
out = dict(note="synthetic Gaussian random walks only; S=20000 per W; seed 26261222+W (g) and 36261222+W (rates)", S=S, g={}, null_rates={})
for W in WINDOWS:
    rng = np.random.default_rng(26261222 + W); K = (W - 1) // 2
    Y = np.cumsum(rng.normal(0, 1, (S, W)), axis=1)
    D = WS._detrend_matrix(W); w = WS.hann(W, sym=False)
    Pt = np.abs(np.fft.rfft((Y @ D) * w, axis=1)[:, 1:K + 1]) ** 2; s2 = np.diff(Y, axis=1).var(axis=1, ddof=1)
    g = (Pt / s2[:, None]).mean(axis=0); out["g"][str(W)] = g.tolist()
    rng2 = np.random.default_rng(36261222 + W); Y2 = np.cumsum(rng2.normal(0, 1, (S, W)), axis=1)
    Pt2 = np.abs(np.fft.rfft((Y2 @ D) * w, axis=1)[:, 1:K + 1]) ** 2; s22 = np.diff(Y2, axis=1).var(axis=1, ddof=1); e = Pt2 / (s22[:, None] * g[None, :])
    spd = dict(W=W, K=K, valid=np.ones(S, bool), Pt=Pt2, e=e, X=np.fft.rfft(Y2 @ D, axis=1)[:, 1:K + 1])
    kept = WS.peaks(spd, True); ns = (kept > 0).sum(axis=1); k0 = kept[:, 0]
    per = np.where(k0 > 0, W / np.where(k0 > 0, k0, 1), np.nan); inband = (k0 > 0) & (per >= 9) & (per <= 19)
    out["null_rates"][str(W)] = dict(bin_exceed_k_ge_2=float((e[:, 1:] >= WS.TAU).mean()), any_strong=float((ns >= 1).mean()),
                                     strong_dominant_9_19d=float(inband.mean()), strong_dominant_9_19d_and_phi_pair=float((inband & WS.phi_pair(kept, 1.6180339887)).mean()),
                                     bins_with_period_9_19d=[int(k) for k in range(2, K + 1) if 9 <= W / k <= 19])
    print(W, out["null_rates"][str(W)], flush=True)
Path(__file__).resolve().parent.joinpath("null_tables_w2.json").write_text(json.dumps(out))
