"""Tests for the generic integrity templates. Works on a temporary copy only."""
import shutil, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent

def run(args, cwd):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True)

with tempfile.TemporaryDirectory() as td:
    brain = Path(td) / "brain"
    shutil.copytree(HERE.parent, brain, ignore=shutil.ignore_patterns("__pycache__", "state.json", "LOG.md", "witness"))
    py = [sys.executable, "-B", "integrity/tamper_check.py"]
    r = run(py, brain); assert r.stdout.startswith("CLEAN: baseline created"), r.stdout + r.stderr
    r = run(py, brain); assert r.stdout.startswith("CLEAN"), r.stdout
    with open(brain / "RULES.md", "a") as f:
        f.write("\n- appended test line\n")
    r = run(py, brain); assert r.stdout.startswith("INFO"), r.stdout
    txt = (brain / "RULES.md").read_text()
    (brain / "RULES.md").write_text(txt.replace("# ", "# edited ", 1))
    r = run(py, brain); assert r.stdout.startswith("FLAG") and r.returncode == 1, r.stdout
    r = run(py + ["--accept", "approved by test"], brain); assert r.stdout.startswith("CLEAN"), r.stdout
    r = run(py, brain); assert r.stdout.startswith("CLEAN"), r.stdout
    r = run(["bash", "integrity/tamper_check_witness.sh", "--repin", "approved by test"], brain); assert r.returncode == 0, r.stderr
    r = run(["bash", "integrity/tamper_check_witness.sh"], brain); assert r.stdout.startswith("CLEAN"), r.stdout + r.stderr
    with open(brain / "integrity" / "tamper_check.py", "a") as f:
        f.write("\n# changed\n")
    r = run(["bash", "integrity/tamper_check_witness.sh"], brain); assert r.stdout.startswith("FLAG"), r.stdout
    r = run(["bash", "integrity/backup.sh", str(Path(td) / "bk")], brain); assert r.returncode == 0, r.stderr
    outs = list((Path(td) / "bk").glob("*.tar.gz")); assert len(outs) == 1, outs
    listing = subprocess.run(["tar", "-tzf", str(outs[0])], capture_output=True, text=True).stdout
    assert "brain/RULES.md" in listing and ".bak" not in listing
print("PASS: integrity template tests (baseline, INFO append, FLAG edit, accept, witness pin, backup).")
