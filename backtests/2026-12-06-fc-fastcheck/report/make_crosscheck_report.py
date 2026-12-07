"""CROSS-CHECK, NOT OFFICIAL. Formats results/FC/results-train.json (this folder) into results-crosscheck-train.md using the locked report
layer's own table()/extras()/status() functions (copy: report/make_report_locked_copy.py, unmodified). Computes nothing new.
Run: python3 -B report/make_crosscheck_report.py"""
import sys, json
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; SET = HERE.parent; sys.path.insert(0, str(HERE))
import make_report_locked_copy as M
assert M.SET == SET
d = json.loads((SET / "results" / "FC" / "results-train.json").read_text()); m = d["meta"]
out = ["CROSS-CHECK, NOT OFFICIAL", "",
 "# FUNDING-CARRY TRAIN-BLOCK CROSS-CHECK (fast-check copy) BACKTEST ONLY",
 "",
 "**CROSS-CHECK, NOT OFFICIAL; descriptive only; differs from locked code d0a2d135 only by the mtm_daily running-sum fix; no gate verdicts count.** "
 "The 'status' column is the locked report layer's label printed for comparability only; it is not a verdict. The official FC result is the one in 2026-12-05-shorts-futures-set/results/FC/. "
 "Train block only (Block A, first 70%); the holdout was not run and this copy's driver refuses it.", "",
 f"Run finished {m['finished']}; block epoch {m['block']}; cross-check CODE-HASHES {m['code_hashes_sha'][:8]} (locked: d0a2d135); data manifest {m['data_manifest_sha'][:8]}; prereg {m['prereg_sha'][:8]}; n_trials {m['n_trials_cum']}; B_CTRL 1000; seed base 26261205.", ""]
out += [f"- {h}" for h in M.HEAD["FC"]] + [""]
out += ["## Block A (train) CROSS-CHECK, NOT OFFICIAL", ""] + M.table("FC", d) + M.extras("FC", d)
p = SET / "results" / "FC" / "regime-split-train.md"
out += ["", "## Market conditions, Block A (train): Rising / Sideways / Falling (FC-3, descriptive) CROSS-CHECK, NOT OFFICIAL", "", p.read_text() if p.exists() else "not measured (regime split file missing)"]
(SET / "results-crosscheck-train.md").write_text("\n".join(out) + "\n"); print("wrote", SET / "results-crosscheck-train.md")
