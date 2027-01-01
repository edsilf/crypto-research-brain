#!/usr/bin/env python3
"""G8 logging helper: writes decisions.md entries with the real clock time and matching CORRECTIONS-INDEX rows.

Approved Dec 16, 2026 (gatekeeping audit rec. 8, RULES.md G8); built 2026-12-29 under the Owner's 10:09 PM MT approval.

Why: several corrections (for example CORRECTIONS-INDEX rows 122 and 188) came from header times typed by hand
that were blank, estimated, or different from the real write time.

What it does:
  append-decision  appends one decisions.md entry whose header time is the box clock at the moment of writing.
  append-correction  appends the decisions.md entry AND the matching CORRECTIONS-INDEX row, numbered with the
                   next free row number, pointing back to that entry. Both are written under the lock convention:
                   decisions.md.lock, then .decisions.lock, then decisions/CORRECTIONS-INDEX.md.lock.
  Both are append-only (never edit earlier text), take a *.bak-<stamp> backup of each file before appending
  (outside the brain by default: <workspace>/crypto-log-helper-backups/), and refuse text containing a line that
  starts with "## " inside the body, which would forge a second header.
  --dry-run prints what would be written and writes nothing.

Examples:
  python3 -B ops/logging-helper/log_helper.py append-decision --who "Lead Brain" --title "Short title" --body-file note.md
  python3 -B ops/logging-helper/log_helper.py append-correction --who "Lead Technician" --title "Fix X" \
      --body-file note.md --wrong "what went wrong" --fix "the fix" --approved "who approved"
"""
import argparse
import datetime as _dt
import fcntl
import os
import re
import shutil
import sys
from pathlib import Path

BRAIN = Path(__file__).resolve().parents[2]
DEFAULT_BACKUP_DIR = Path(__file__).resolve().parents[3] / "crypto-log-helper-backups"
ROW_RE = re.compile(r"^\|\s*(\d+)\s*\|")


def clock_now() -> _dt.datetime:
    return _dt.datetime.now().astimezone()


def stamp_header(now: _dt.datetime) -> str:
    return now.strftime("%Y-%m-%d %H:%M:%S ") + (now.tzname() or "")


def stamp_row(now: _dt.datetime) -> str:
    return now.strftime("%Y-%m-%d %H:%M:%S ") + (now.tzname() or "")


def read_body(args) -> str:
    if args.body_file:
        text = Path(args.body_file).read_text(encoding="utf-8")
    else:
        text = args.body or ""
    text = text.strip("\n")
    for line in text.splitlines():
        if line.startswith("## "):
            raise SystemExit("refused: body contains a line starting with '## ', which would look like a new header")
    return text


def one_line(s: str, field: str) -> str:
    s = (s or "").strip()
    if not s:
        raise SystemExit(f"refused: --{field} is empty")
    if "\n" in s or "\r" in s:
        raise SystemExit(f"refused: --{field} must be one line")
    return s.replace("|", "\\|")


def build_decision_entry(now, who, title, body) -> str:
    head = f"## {stamp_header(now)} - {who} - {title}"
    return "\n" + head + "\n" + (body + "\n" if body else "")


def next_row_number(index_text: str) -> int:
    nums = [int(m.group(1)) for m in (ROW_RE.match(l) for l in index_text.splitlines()) if m]
    return (max(nums) + 1) if nums else 1


def build_correction_row(n, now, wrong, fix, who, approved, entry_ref) -> str:
    return f"| {n} | {stamp_row(now)} | {wrong} | {fix} | {who} | {approved} | {entry_ref} |\n"


class Locks:
    """Take lock files in the given order with flock; release in reverse order."""

    def __init__(self, paths):
        self.paths = [Path(p) for p in paths]
        self.fds = []

    def __enter__(self):
        for p in self.paths:
            fd = os.open(str(p), os.O_RDWR | os.O_CREAT, 0o644)
            fcntl.flock(fd, fcntl.LOCK_EX)
            self.fds.append(fd)
        return self

    def __exit__(self, *exc):
        for fd in reversed(self.fds):
            fcntl.flock(fd, fcntl.LOCK_UN)
            os.close(fd)
        self.fds = []


def backup(path: Path, backup_dir: Path, stamp: str) -> Path:
    backup_dir.mkdir(parents=True, exist_ok=True)
    dst = backup_dir / f"{path.name}.bak-{stamp}-loghelper"
    i = 1
    while dst.exists():
        dst = backup_dir / f"{path.name}.bak-{stamp}-loghelper-{i}"
        i += 1
    shutil.copy2(path, dst)
    return dst


def append_text(path: Path, text: str) -> None:
    with open(path, "rb") as f:
        f.seek(0, os.SEEK_END)
        size = f.tell()
        last = b""
        if size:
            f.seek(size - 1)
            last = f.read(1)
    prefix = "" if (size == 0 or last == b"\n") else "\n"
    with open(path, "a", encoding="utf-8") as f:
        f.write(prefix + text)
        f.flush()
        os.fsync(f.fileno())


def paths_from(args):
    brain = Path(args.brain)
    return {
        "decisions": brain / "decisions.md",
        "dec_lock1": brain / "decisions.md.lock",
        "dec_lock2": brain / ".decisions.lock",
        "index": brain / "decisions" / "CORRECTIONS-INDEX.md",
        "index_lock": brain / "decisions" / "CORRECTIONS-INDEX.md.lock",
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["append-decision", "append-correction"])
    ap.add_argument("--who", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--body")
    ap.add_argument("--body-file")
    ap.add_argument("--wrong")
    ap.add_argument("--fix")
    ap.add_argument("--approved")
    ap.add_argument("--brain", default=str(BRAIN), help="brain root (tests point this at a temp copy)")
    ap.add_argument("--backup-dir", default=str(DEFAULT_BACKUP_DIR))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)

    who = one_line(args.who, "who")
    title = one_line(args.title, "title")
    body = read_body(args)
    p = paths_from(args)
    now = clock_now()
    entry = build_decision_entry(now, who, title, body)
    stamp = now.strftime("%Y%m%d-%H%M%S")

    if args.command == "append-decision":
        if args.dry_run:
            print("DRY RUN, nothing written. decisions.md would get:" + entry)
            return 0
        with Locks([p["dec_lock1"], p["dec_lock2"]]):
            b = backup(p["decisions"], Path(args.backup_dir), stamp)
            append_text(p["decisions"], entry)
        print(f"appended decisions.md entry: {entry.splitlines()[1]}  (backup {b})")
        return 0

    wrong = one_line(args.wrong, "wrong")
    fix = one_line(args.fix, "fix")
    approved = one_line(args.approved, "approved")
    with Locks([p["dec_lock1"], p["dec_lock2"], p["index_lock"]]):
        n = next_row_number(p["index"].read_text(encoding="utf-8"))
        ref = f"decisions.md {stamp_header(now)} - {who} - {title}"
        row = build_correction_row(n, now, wrong, fix, who, approved, ref)
        if args.dry_run:
            print("DRY RUN, nothing written. decisions.md would get:" + entry)
            print("CORRECTIONS-INDEX.md would get: " + row.rstrip("\n"))
            return 0
        b1 = backup(p["decisions"], Path(args.backup_dir), stamp)
        b2 = backup(p["index"], Path(args.backup_dir), stamp)
        append_text(p["decisions"], entry)
        append_text(p["index"], row)
    print(f"appended decisions.md entry: {entry.splitlines()[1]}  (backup {b1})")
    print(f"appended CORRECTIONS-INDEX row {n}  (backup {b2})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
