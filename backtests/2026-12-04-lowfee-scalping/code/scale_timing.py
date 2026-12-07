#!/usr/bin/env python3
"""Synthetic scale timing (no real data): engine core time on a 5.2M-bar synthetic series (same size as BTC/ETH ten-year), no controls."""
import os, sys, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E, selftest as S
t = time.time(); g = S.make_synth(5_220_000, seed=77, edge=0); t_gen = time.time() - t
a, sp, n = S.split(g)
t = time.time(); sp_ = E.build_signals(g); t_sig = time.time() - t
t = time.time(); recs = E.run_slice(g, a, sp, S.COSTS, controls=False, sig_pack=sp_); t_tr = time.time() - t
t = time.time(); recs2 = E.run_slice(g, sp, n, S.COSTS, controls=False, sig_pack=sp_); t_ho = time.time() - t
out = {"bars": n, "gen_s": t_gen, "signals_s": t_sig, "train_no_controls_s": t_tr, "holdout_no_controls_s": t_ho, "trades_train_total_42_variants": sum(r["n_trades"] for r in recs),
       "max_trades_one_variant": max(r["n_trades"] for r in recs)}
json.dump(out, open(os.path.join(S.ROOT, "scale-timing-synthetic.json"), "w"), indent=1); print(out)
