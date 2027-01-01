#!/usr/bin/env python3
"""Generic tamper check for a research brain. Stdlib only. Status levels: CLEAN, INFO, FLAG.

Paths are relative to this file: the brain root is the parent of the integrity/ folder.
Usage:
  python3 integrity/tamper_check.py
  python3 integrity/tamper_check.py --accept "approved by <owner> <date>: <why>"
"""
import argparse, datetime, hashlib, json, os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STATE = HERE / "state.json"
LOG = HERE / "LOG.md"

ADD_ONLY = ["RULES.md", "ROLES.md", "HOME.md", "EXPORT-README.md", "decisions.md", "parameters.md",
            "coherence/COHERENCE-LOG.md"]
CODE_DIRS = ["ops", "pacing-kit", "integrity", "scripts"]
CODE_EXT = {".py", ".sh"}
SKIP_DIRS = {"__pycache__", ".git", "backups", "state", "witness"}


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def stamp():
    return datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")


def snapshot():
    add_only = {}
    for rel in ADD_ONLY:
        p = ROOT / rel
        if p.is_file():
            b = p.read_bytes()
            add_only[rel] = {"size": len(b), "sha256": sha_bytes(b)}
    code, locked = {}, {}
    for d in CODE_DIRS:
        base = ROOT / d
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [x for x in dirnames if x not in SKIP_DIRS]
            for f in filenames:
                p = Path(dirpath) / f
                if p.suffix not in CODE_EXT or p.is_symlink():
                    continue
                rel = p.relative_to(ROOT).as_posix()
                code[rel] = sha_bytes(p.read_bytes())
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [x for x in dirnames if x not in SKIP_DIRS and not x.startswith(".")]
        for f in filenames:
            p = Path(dirpath) / f
            if p.is_symlink() or not p.is_file():
                continue
            if not (p.stat().st_mode & 0o222):
                locked[p.relative_to(ROOT).as_posix()] = sha_bytes(p.read_bytes())
    count = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [x for x in dirnames if x not in SKIP_DIRS and not x.startswith(".")]
        count += sum(1 for f in filenames if (Path(dirpath) / f) not in (STATE, LOG, HERE / "LOG.md.lock"))
    return {"add_only": add_only, "code": code, "locked": locked, "file_count": count}


def compare(old, new):
    flags, info = [], []
    for rel, o in old["add_only"].items():
        n = new["add_only"].get(rel)
        if n is None:
            flags.append("add-only file missing: " + rel)
            continue
        prefix = sha_bytes((ROOT / rel).read_bytes()[: o["size"]])
        if n["size"] < o["size"] or prefix != o["sha256"]:
            flags.append("add-only file edited or shrunk: " + rel)
        elif n["size"] > o["size"]:
            info.append("add-only file appended: " + rel)
    for rel in new["add_only"]:
        if rel not in old["add_only"]:
            info.append("add-only file now present: " + rel)
    for rel, h in old["code"].items():
        if rel not in new["code"]:
            flags.append("watched code file deleted: " + rel)
        elif new["code"][rel] != h:
            flags.append("watched code file changed: " + rel)
    for rel in new["code"]:
        if rel not in old["code"]:
            info.append("new code file: " + rel)
    for rel, h in old["locked"].items():
        if rel not in new["locked"]:
            flags.append("locked file deleted or made writable: " + rel)
        elif new["locked"][rel] != h:
            flags.append("locked file changed: " + rel)
    if new["file_count"] > old["file_count"]:
        info.append("file count rose from %d to %d" % (old["file_count"], new["file_count"]))
    elif new["file_count"] < old["file_count"]:
        drop = old["file_count"] - new["file_count"]
        msg = "file count fell from %d to %d" % (old["file_count"], new["file_count"])
        (flags if drop > max(2, 0.02 * old["file_count"]) else info).append(msg)
    return flags, info


def log(line):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write("- %s %s\n" % (stamp(), line))


def main():
    ap = argparse.ArgumentParser(description="Generic tamper check (CLEAN / INFO / FLAG).")
    ap.add_argument("--accept", metavar="NOTE", help="re-baseline after the owner approved the change; NOTE records who and why")
    a = ap.parse_args()
    new = snapshot()
    if a.accept is not None:
        if not a.accept.strip():
            print("refused: --accept needs a note saying who approved the change and why")
            return 2
        STATE.write_text(json.dumps(new, indent=1, sort_keys=True) + "\n")
        log("ACCEPT baseline reset: " + a.accept.strip())
        print("CLEAN: baseline reset after approval")
        return 0
    if not STATE.exists():
        STATE.write_text(json.dumps(new, indent=1, sort_keys=True) + "\n")
        log("CLEAN baseline created")
        print("CLEAN: baseline created")
        return 0
    old = json.loads(STATE.read_text())
    flags, info = compare(old, new)
    status = "FLAG" if flags else ("INFO" if info else "CLEAN")
    log("%s flags=%d info=%d" % (status, len(flags), len(info)))
    print("%s: %d flag(s), %d info" % (status, len(flags), len(info)))
    for x in flags:
        print("  FLAG " + x)
    for x in info:
        print("  INFO " + x)
    return 1 if flags else 0


if __name__ == "__main__":
    sys.exit(main())
