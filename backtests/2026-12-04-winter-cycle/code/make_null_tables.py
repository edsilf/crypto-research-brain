"""Builds null_tables.json from SYNTHETIC Gaussian random walks only (no real data): g_W[k] = E[ tapered power P_k / sample increment variance ]
for the PREREG window lengths, with the identical detrend + taper as wc_spectral.window_spectra. Also reports the empirical null exceedance
rate of the frozen threshold TAU per bin and per window (any strong peak). Seed 26261222 + W, S = 20000 walks per W."""
import json, sys, numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import wc_spectral as WS
WINDOWS = (91, 128, 183, 200, 274, 365); S = 20000
out = dict(note="synthetic Gaussian random walks only; S=20000 per W; seed 26261222+W", S=S, g={}, null_rates={})
for W in WINDOWS:
    rng = np.random.default_rng(26261222 + W); K = (W - 1) // 2
    Y = np.cumsum(rng.normal(0, 1, (S, W)), axis=1)
    D = WS._detrend_matrix(W); w = WS.hann(W, sym=False)
    Pt = np.abs(np.fft.rfft((Y @ D) * w, axis=1)[:, 1:K + 1]) ** 2; s2 = np.diff(Y, axis=1).var(axis=1, ddof=1)
    g = (Pt / s2[:, None]).mean(axis=0); out["g"][str(W)] = g.tolist()
    # second, independent set of walks for the exceedance rates
    rng2 = np.random.default_rng(36261222 + W); Y2 = np.cumsum(rng2.normal(0, 1, (S, W)), axis=1)
    Pt2 = np.abs(np.fft.rfft((Y2 @ D) * w, axis=1)[:, 1:K + 1]) ** 2; s22 = np.diff(Y2, axis=1).var(axis=1, ddof=1); e = Pt2 / (s22[:, None] * g[None, :])
    spd = dict(W=W, K=K, valid=np.ones(S, bool), Pt=Pt2, e=e, X=np.fft.rfft(Y2 @ D, axis=1)[:, 1:K + 1])
    kept = WS.peaks(spd, True); ns = (kept > 0).sum(axis=1)
    out["null_rates"][str(W)] = dict(bin_exceed_k_ge_2=float((e[:, 1:] >= WS.TAU).mean()), any_strong=float((ns >= 1).mean()), two_plus_strong=float((ns >= 2).mean()),
                                     phi_pair=float(WS.phi_pair(kept, 1.6180339887).mean()))
    print(W, out["null_rates"][str(W)], flush=True)
Path(__file__).resolve().parent.joinpath("null_tables.json").write_text(json.dumps(out))
