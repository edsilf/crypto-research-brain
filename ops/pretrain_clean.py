#!/usr/bin/env python3
"""Pre-train cleanup (repeat-mistake fix R-PYC, Lead Technician 2026-12-06).
Removes __pycache__ directories under backtests/<study>/code/ (only there) so no stale .pyc exists before train/holdout.
Refuses a study that already has results-holdout.json or results.md (finished studies are left alone).
Optional --include-harness also removes __pycache__ dirs and *.pyc under backtests/_harness (off by default).
Usage: python3 ops/pretrain_clean.py <study-folder-name> [--dry-run] [--include-harness]
       python3 ops/pretrain_clean.py --include-harness [--dry-run]     (harness only)
       python3 ops/pretrain_clean.py --selftest
"""
import os, sys, shutil, subprocess, tempfile
BR = os.environ.get("BRAIN_ROOT", "<brain-root>")

def _rm_pycache_dirs(root, dry):
    n = 0
    for r, ds, fs in os.walk(root):
        if "__pycache__" in ds:
            p = os.path.join(r, "__pycache__"); n += 1
            print(("would remove " if dry else "removing ") + p)
            if not dry: shutil.rmtree(p)
            ds.remove("__pycache__")
    return n

def _rm_loose_pyc(root, dry):
    n = 0
    for r, ds, fs in os.walk(root):
        ds[:] = [d for d in ds if d != "__pycache__"]
        for f in fs:
            if f.endswith(".pyc"):
                p = os.path.join(r, f); n += 1
                print(("would remove " if dry else "removing ") + p)
                if not dry: os.remove(p)
    return n

def clean_study(name, dry):
    u = os.path.join(BR, "backtests", name)
    code = os.path.join(u, "code")
    if not os.path.isdir(code): sys.exit(f"no code/ in {u}")
    for r, ds, fs in os.walk(u):
        if any(f in ("results-holdout.json", "results.md") for f in fs) and "code" not in r.split(os.sep)[-1:]:
            sys.exit(f"REFUSED: {u} already has final results ({r}); finished studies are not touched")
    n = _rm_pycache_dirs(code, dry)
    print(f"{n} __pycache__ dir(s) {'found' if dry else 'removed'} under {code}")

def clean_harness(dry):
    h = os.path.join(BR, "backtests", "_harness")
    if not os.path.isdir(h):
        print(f"no backtests/_harness under {BR}")
        return
    n = _rm_pycache_dirs(h, dry) + _rm_loose_pyc(h, dry)
    print(f"{n} __pycache__ dir(s) or .pyc file(s) {'found' if dry else 'removed'} under {h}")

def selftest():
    here = os.path.abspath(__file__)
    res = []
    def case(name, ok, detail=""):
        res.append((name, "PASS" if ok else "FAIL", detail))
    t = tempfile.mkdtemp(prefix="pretrain-clean-")
    env = dict(os.environ)
    env["BRAIN_ROOT"] = t
    def run(*args):
        p = subprocess.run([sys.executable, here, *args], env=env, capture_output=True, text=True)
        return p.returncode, (p.stdout + p.stderr)
    def touch(*parts, text="x"):
        p = os.path.join(t, *parts)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(text)
        return p
    try:
        touch("backtests/pre/code/__pycache__/a.pyc")
        rc, out = run("pre", "--dry-run")
        case("dry-run lists and leaves cache",
             rc == 0 and "would remove" in out and os.path.exists(os.path.join(t, "backtests/pre/code/__pycache__")),
             out.strip())
        rc, out = run("pre")
        case("real run removes study code cache",
             rc == 0 and "removing" in out and not os.path.exists(os.path.join(t, "backtests/pre/code/__pycache__")),
             out.strip())
        touch("backtests/fin/code/__pycache__/a.pyc")
        touch("backtests/fin/results.md", text="done")
        rc, out = run("fin")
        case("finished study REFUSED",
             rc != 0 and "REFUSED" in out and os.path.exists(os.path.join(t, "backtests/fin/code/__pycache__")),
             out.strip())
        touch("backtests/_harness/__pycache__/hx.pyc")
        touch("backtests/pre/code/__pycache__/a.pyc")
        rc, out = run("pre")
        case("default leaves harness, still cleans study",
             rc == 0 and os.path.exists(os.path.join(t, "backtests/_harness/__pycache__/hx.pyc"))
             and not os.path.exists(os.path.join(t, "backtests/pre/code/__pycache__")),
             out.strip())
        touch("backtests/pre/code/__pycache__/a.pyc")
        rc, out = run("pre", "--include-harness")
        case("include-harness with study cleans both",
             rc == 0 and not os.path.exists(os.path.join(t, "backtests/_harness/__pycache__"))
             and not os.path.exists(os.path.join(t, "backtests/pre/code/__pycache__")),
             out.strip())
        touch("backtests/_harness/__pycache__/hx.pyc")
        touch("backtests/_harness/tests/loose.pyc")
        rc, out = run("--include-harness")
        case("include-harness alone removes cache and loose pyc",
             rc == 0 and not os.path.exists(os.path.join(t, "backtests/_harness/__pycache__"))
             and not os.path.exists(os.path.join(t, "backtests/_harness/tests/loose.pyc")),
             out.strip())
        touch("backtests/_harness/__pycache__/hx.pyc")
        rc, out = run("--include-harness", "--dry-run")
        case("include-harness dry-run leaves harness",
             rc == 0 and "would remove" in out and os.path.exists(os.path.join(t, "backtests/_harness/__pycache__/hx.pyc")),
             out.strip())
    finally:
        shutil.rmtree(t, ignore_errors=True)
    return res

def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    dry = "--dry-run" in sys.argv
    include = "--include-harness" in sys.argv
    if "--selftest" in sys.argv:
        r = selftest()
        for n, v, d in r: print(f"{v}  {n}   [{d}]")
        sys.exit(0 if all(v == "PASS" for _, v, _ in r) else 1)
    if len(a) == 1:
        clean_study(a[0], dry)
        if include:
            clean_harness(dry)
    elif len(a) == 0 and include:
        clean_harness(dry)
    else:
        sys.exit(__doc__)

if __name__ == "__main__": main()
