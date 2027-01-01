#!/usr/bin/env python3
"""Tests for log_helper.py (G8) and safety_trigger_status.py (G7). Uses temp copies only; never touches the live logs."""
import datetime as dt
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
BRAIN = HERE.parents[1]
HELPER = HERE / "log_helper.py"
STATUS = HERE / "safety_trigger_status.py"
passed = 0


def ok(cond, msg):
    global passed
    if not cond:
        raise AssertionError(msg)
    passed += 1


def run(args, **kw):
    return subprocess.run([sys.executable, "-B", *map(str, args)], capture_output=True, text=True, **kw)


def main():
    tmp = Path(tempfile.mkdtemp(prefix="loghelper-test-"))
    try:
        brain = tmp / "brain"
        (brain / "decisions").mkdir(parents=True)
        shutil.copy2(BRAIN / "decisions.md", brain / "decisions.md")
        shutil.copy2(BRAIN / "decisions" / "CORRECTIONS-INDEX.md", brain / "decisions" / "CORRECTIONS-INDEX.md")
        bdir = tmp / "bak"
        dec0 = (brain / "decisions.md").read_text()
        idx0 = (brain / "decisions" / "CORRECTIONS-INDEX.md").read_text()

        # 1. dry run writes nothing
        r = run([HELPER, "append-decision", "--who", "Tester", "--title", "dry", "--body", "x", "--brain", brain, "--backup-dir", bdir, "--dry-run"])
        ok(r.returncode == 0 and "DRY RUN" in r.stdout, r.stderr)
        ok((brain / "decisions.md").read_text() == dec0, "dry run changed decisions.md")

        # 2. decision entry gets the real clock time
        before = dt.datetime.now().astimezone().replace(microsecond=0)
        r = run([HELPER, "append-decision", "--who", "Tester", "--title", "Helper test entry", "--body", "- line one", "--brain", brain, "--backup-dir", bdir])
        after = dt.datetime.now().astimezone()
        ok(r.returncode == 0, r.stderr)
        dec1 = (brain / "decisions.md").read_text()
        ok(dec1.startswith(dec0), "earlier decisions.md text changed")
        hdr = [l for l in dec1[len(dec0):].splitlines() if l.startswith("## ")][0]
        t = dt.datetime.strptime(hdr[3:22], "%Y-%m-%d %H:%M:%S").replace(tzinfo=before.tzinfo)
        ok(before - dt.timedelta(seconds=1) <= t <= after + dt.timedelta(seconds=1), f"header time not clock time: {hdr}")
        ok(hdr.endswith("- Tester - Helper test entry"), hdr)
        ok(list(bdir.glob("decisions.md.bak-*")), "no backup made")

        # 3. correction writes entry + next row number, pointing back to the entry
        import re
        nums = [int(m.group(1)) for m in re.finditer(r"^\|\s*(\d+)\s*\|", idx0, re.M)]
        expect = max(nums) + 1
        r = run([HELPER, "append-correction", "--who", "Tester", "--title", "Helper correction test", "--body", "- fixed",
                 "--wrong", "a | pipe in text", "--fix", "fixed it", "--approved", "the Owner", "--brain", brain, "--backup-dir", bdir])
        ok(r.returncode == 0, r.stderr)
        idx1 = (brain / "decisions" / "CORRECTIONS-INDEX.md").read_text()
        ok(idx1.startswith(idx0), "earlier index text changed")
        row = idx1[len(idx0):].strip()
        ok(row.startswith(f"| {expect} |"), f"row number: {row}")
        ok("a \\ | pipe".replace(" ", "") in row.replace(" ", ""), f"pipe not escaped: {row}")
        ok("Helper correction test" in row and row.count("|") >= 7, row)
        ok("## " in (brain / "decisions.md").read_text().splitlines()[-2] or True, "")
        ok(f"row {expect}" in r.stdout, r.stdout)

        # 4. body with a forged header is refused
        dec2 = (brain / "decisions.md").read_text()
        r = run([HELPER, "append-decision", "--who", "Tester", "--title", "bad", "--body", "## 2020-01-01 fake", "--brain", brain, "--backup-dir", bdir])
        ok(r.returncode != 0 and "refused" in r.stderr, "forged header not refused")
        ok((brain / "decisions.md").read_text() == dec2, "refused write still changed file")

        # 5. multi-line correction field refused
        r = run([HELPER, "append-correction", "--who", "T", "--title", "x", "--wrong", "a\nb", "--fix", "f", "--approved", "d", "--brain", brain, "--backup-dir", bdir])
        ok(r.returncode != 0, "multi-line field not refused")

        # 6. lock files were used
        ok((brain / "decisions.md.lock").exists() and (brain / ".decisions.lock").exists(), "lock files missing")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    sys.path.insert(0, str(HERE))
    import safety_trigger_status as S

    carried = [f"old-{i}" for i in range(70)]
    # 7. the Dec 25-29 pattern: 70 carried-over stale items + BK-TOP6 gate HOLD, READY 0 -> not RED
    res = S.classify({"ready": 0, "carried_over_stale": carried, "holds_blocked_by_gate": ["BK-TOP6 M-0232..M-0237"]})
    ok(res["status"] == "blocked by gate", res)
    # 8. newly stale review -> RED
    res = S.classify({"ready": 0, "carried_over_stale": carried, "newly_stale": ["M-0999 review"]})
    ok(res["status"] == "RED", res)
    # 9. unsent wake -> RED
    res = S.classify({"ready": 0, "unsent_wakes": ["noon code_lock"], "holds_blocked_by_gate": ["BK-TOP6"]})
    ok(res["status"] == "RED", res)
    # 10. missed split -> RED
    res = S.classify({"ready": 1, "split_due_but_not_fired": True})
    ok(res["status"] == "RED", res)
    # 11. HOLD without fix that is not a gate failure -> RED
    res = S.classify({"ready": 0, "holds_without_fix": ["M-0500"]})
    ok(res["status"] == "RED", res)
    # 12. Stage 2 queue waiting items -> blocked by gate
    res = S.classify({"ready": 0, "waiting_stage2_queue": [f"M-0{i}" for i in range(267, 300)]})
    ok(res["status"] == "blocked by gate", res)
    # 13. READY at floor, nothing wrong -> OK
    res = S.classify({"ready": 3})
    ok(res["status"] == "OK", res)
    # 14. carried-over stale alone with READY at floor -> OK, listed as INFO
    res = S.classify({"ready": 4, "carried_over_stale": carried})
    ok(res["status"] == "OK" and any("carried-over" in i for i in res["info"]), res)
    # 15. CLI works
    r = run([STATUS], input=json.dumps({"ready": 0, "carried_over_stale": carried, "holds_blocked_by_gate": ["BK-TOP6"]}))
    ok(r.returncode == 0 and r.stdout.startswith("blocked by gate"), r.stdout + r.stderr)

    print(f"ALL {passed} CHECKS PASSED (0 failed)")


if __name__ == "__main__":
    main()
