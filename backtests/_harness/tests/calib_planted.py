"""calibration of the planted drift on seeds 100001+ (NOT the final control seeds 1..200). Prints pass rate of the full four-gate chain for several s_mu."""
import sys, time; sys.path.insert(0, '<brain-root>/backtests/_harness')
import numpy as np, hx_core as H, hx_gates as G, hx_synth as S
from multiprocessing import Pool
import os; RHO = float(os.environ.get("RHO", "0.97"))
N = 2556; CS = H.c_side(H.rt_cost(4.248))
def trial(a):
    s_mu, seed, B2, B4 = a
    rng = np.random.default_rng(seed); o, c = S.planted_series(N, rng, s_mu, rho=RHO)
    r = G.four_gates(G.make_grid("EMA"), o, c, CS, B2=B2, B4=B4, seed=seed)
    return r.get("passed_all") is True, r["G1"]["passed"], r.get("G2", {}).get("passed")
if __name__ == "__main__":
    B2, B4, n = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    with Pool(3) as p:
        for s_mu in [float(x) for x in sys.argv[4:]]:
            t = time.time(); res = p.map(trial, [(s_mu, 100001 + i, B2, B4) for i in range(n)])
            print(s_mu, "all4", np.mean([x[0] for x in res]), "G1", np.mean([x[1] for x in res]), "G2|", np.mean([bool(x[2]) for x in res]), round(time.time() - t), "s", flush=True)
