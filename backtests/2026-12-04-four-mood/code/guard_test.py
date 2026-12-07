"""four-mood guard refusal tests (no price data read; the guard never reaches the run logic here). Builds temporary copies of PREREG-LOG.md
and SOURCES.md and calls run_fourmood.guard() directly. Writes ../guard-test-results.json."""
import sys, json, tempfile, shutil, hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import run_fourmood as RF
REAL = Path("<brain-root>/backtests/PREREG-LOG.md"); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
tmp = Path(tempfile.mkdtemp(prefix="fm_guard_")); REV = "a1b2c3d4"
base = REAL.read_text().splitlines()
base = [r for r in base if "four-mood CODE LOCK" not in r and "four-mood SOURCES AMENDMENT" not in r and not ("four-mood" in r and "CLEARED" in r.upper() and "NOT CLEARED" not in r.upper())]
# Amendment 4: hardened guard (fm_guardlib) + selftest re-check; the test lock row names the real selftest-results.json sha
ST_SHA = sha(ROOT / "selftest-results.json")
lock = f"| 2026-12-04 22:00 MST | four-mood CODE LOCK (test copy) | 2026-12-04-four-mood/prereg/CODE-HASHES.sha256 | {sha(ROOT / 'prereg/CODE-HASHES.sha256')} | test; selftest-results.json {ST_SHA} |"
lock_bad_st = lock.replace(ST_SHA, "0" * 64); lock_no_st = lock.replace(f"; selftest-results.json {ST_SHA}", "")
src_row = "| 2026-12-04 22:01 MST | four-mood SOURCES AMENDMENT (test copy) | x | 0 | test |"
o3 = f"| 2026-12-04 22:02 MST | four-mood clearance: OVERSEER 3 REVIEW (status CLEARED, BACKTEST RUN ONLY) | raw/reviews/x.md | {REV}ffff | review sha prefix {REV}ffff |"
sa = f"| 2026-12-04 22:03 MST | four-mood clearance: LEAD-BRAIN (CFO) SECOND KEY (status CLEARED, BACKTEST RUN ONLY) | raw/reviews/x.md | {REV}ffff | review sha prefix {REV}ffff |"
both = f"| 2026-12-04 22:02 MST | four-mood clearance: OVERSEER 3 and LEAD-BRAIN (status CLEARED) | raw/reviews/x.md | {REV}ffff | review {REV}ffff |"
amend_late = "| 2026-12-04 22:04 MST | four-mood AMENDMENT 9 (test copy, after the clearance rows) | x | 0 | test |"
o3_pref_sha_only = o3.replace(f"review sha prefix {REV}ffff", "no prefix here"); sa_pref_sha_only = sa.replace(f"review sha prefix {REV}ffff", "no prefix here")
o3_pref_path_only = o3_pref_sha_only.replace(f"| {REV}ffff |", "| 0 |").replace("raw/reviews/x.md", f"raw/reviews/{REV}.md")
sa_pref_path_only = sa_pref_sha_only.replace(f"| {REV}ffff |", "| 0 |").replace("raw/reviews/x.md", f"raw/reviews/{REV}.md")
o3_cleared_in_note_only = o3.replace("(status CLEARED, BACKTEST RUN ONLY)", "(status see note)").replace(f"review sha prefix {REV}ffff", f"status CLEARED, review {REV}ffff")
sa_cleared_in_note_only = sa.replace("(status CLEARED, BACKTEST RUN ONLY)", "(status see note)").replace(f"review sha prefix {REV}ffff", f"status CLEARED, review {REV}ffff")
o3_pref_in_desc = o3.replace("REVIEW (status", f"REVIEW {REV}ffff (status").replace(f"review sha prefix {REV}ffff", "test")
o3_before = o3.replace("22:02", "21:59")
src_ok = tmp / "SOURCES-ok.md"; src_ok.write_text("## four-mood regime switching\n- link: (test)\n"); src_none = tmp / "SOURCES-none.md"
cases = {
 "zero_cleared_rows": ([lock, src_row], src_ok, "train", False),
 "one_combined_row_naming_both_keys": ([lock, src_row, both], src_ok, "train", False),
 "combined_row_plus_overseer_row": ([lock, src_row, both, o3], src_ok, "train", False),
 "overseer3_only": ([lock, src_row, o3], src_ok, "train", False),
 "lead_brain_only": ([lock, src_row, sa], src_ok, "train", False),
 "clearance_rows_before_code_lock": ([o3_before, sa.replace("22:03", "21:59"), lock, src_row], src_ok, "train", False),
 "wrong_review_prefix": ([lock, src_row, o3.replace(REV, "99999999"), sa.replace(REV, "99999999")], src_ok, "train", False),
 "no_sources_entry": ([lock, src_row, o3, sa], src_none, "train", False),
 "no_sources_amendment_row": ([lock, o3, sa], src_ok, "train", False),
 "not_cleared_rows": ([lock, src_row, o3.replace("status CLEARED", "status NOT CLEARED"), sa], src_ok, "train", False),
 "holdout_before_train": ([lock, src_row, o3, sa], src_ok, "holdout", False),
 "uncleared_rows": ([lock, src_row, o3.replace("status CLEARED", "status UNCLEARED"), sa.replace("status CLEARED", "status UNCLEARED")], src_ok, "train", False),
 "uncleared_word_in_note_poisons_row": ([lock, src_row, o3.replace(f"review sha prefix {REV}ffff", f"review {REV}ffff; previously UNCLEARED"), sa], src_ok, "train", False),
 "clearance_after_lock_but_before_later_amendment": ([lock, src_row, o3, sa, amend_late], src_ok, "train", False),
 "clearance_after_later_amendment_opens": ([lock, src_row, amend_late, o3, sa], src_ok, "train", True),
 "review_prefix_only_in_sha_column": ([lock, src_row, o3_pref_sha_only, sa_pref_sha_only], src_ok, "train", False),
 "review_prefix_only_in_path_column": ([lock, src_row, o3_pref_path_only, sa_pref_path_only], src_ok, "train", False),
 "cleared_word_only_in_note": ([lock, src_row, o3_cleared_in_note_only, sa_cleared_in_note_only], src_ok, "train", False),
 "review_prefix_in_description_opens": ([lock, src_row, o3_pref_in_desc, sa], src_ok, "train", True),
 "selftest_sha_mismatch_vs_lock_row": ([lock_bad_st, src_row, o3, sa], src_ok, "train", False),
 "lock_row_without_selftest_sha": ([lock_no_st, src_row, o3, sa], src_ok, "train", False),
 "two_distinct_rows_after_lock_all_integrity_ok": ([lock, src_row, o3, sa], src_ok, "train", True),
}
res = {}
for name, (extra, src, mode, want_open) in cases.items():
    p = tmp / f"{name}.md"; p.write_text("\n".join(base + extra) + "\n")
    why = RF.guard(mode, REV, log_path=p, sources_path=src); opened = not why
    res[name] = dict(expected_open=want_open, opened=opened, pass_=opened == want_open, reasons=why); print(("PASS " if opened == want_open else "FAIL ") + name, why)
# tamper tests: a code file and a data file (on copies of the folder would be heavy; patch the sha functions' inputs instead)
p = tmp / "ok.md"; p.write_text("\n".join(base + [lock, src_row, o3, sa]) + "\n")
orig = RF.sha
def fake(target):
    t = str(target)
    if t.endswith("fm_engine.py") or t.endswith("1h/BTC.parquet"): return "0" * 64
    return orig(target)
RF.sha = fake; why = RF.guard("train", REV, log_path=p, sources_path=src_ok); RF.sha = orig
tam = any("fm_engine.py" in w for w in why) and any("1h/BTC.parquet" in w for w in why)
res["tampered_code_and_data_hash_refused"] = dict(expected_open=False, opened=not why, pass_=tam, reasons=why); print(("PASS " if tam else "FAIL ") + "tampered", why)
r = subprocess_out = None
import subprocess
cp = subprocess.run([sys.executable, str(HERE / "run_fourmood.py"), "train", "--review", REV], capture_output=True, text=True)
real = cp.returncode == 3 and "REFUSED" in cp.stdout
res["real_log_refuses_now"] = dict(expected_open=False, opened=cp.returncode != 3, pass_=real, reasons=cp.stdout.strip().splitlines()); print(("PASS " if real else "FAIL ") + "real log", cp.stdout)
out = dict(n=len(res), n_pass=sum(x["pass_"] for x in res.values()), cases=res)
(ROOT / "guard-test-results.json").write_text(json.dumps(out, indent=1)); print(f"{out['n_pass']}/{out['n']} guard tests pass"); shutil.rmtree(tmp)
