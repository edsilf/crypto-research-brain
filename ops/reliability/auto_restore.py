#!/usr/bin/env python3
"""Generic 5-minute box auto-restore script (v1.1 template).

Checks a persistent heartbeat file, alerts once if stale (>10 min), verifies and
restores a saved crontab (backed by SHA-256), starts stopped services without
creating duplicates, and refreshes the heartbeat. Serialized via flock (exit 75
if another restore is already running).

Never kills, signals, or restarts active heavy backtest jobs.

Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
"""
import argparse
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


def now_utc_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def append_line(path: Path, line: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(line.rstrip("\n") + "\n")


def check_heartbeat(state_dir: Path, alerts_file: Path, stale_seconds: int, dry_run: bool) -> bool:
    """Return True if heartbeat is fresh, False if missing or stale. Alerts once per stale state."""
    hb = state_dir / "heartbeat"
    alert_marker = state_dir / "heartbeat.stale_alerted"
    if not hb.exists():
        is_stale = True
        detail = "missing"
        hb_key = "missing"
    else:
        age = time.time() - hb.stat().st_mtime
        is_stale = age > stale_seconds
        detail = f"age={int(age)}s > {stale_seconds}s"
        hb_key = f"{int(hb.stat().st_mtime)}"

    if not is_stale:
        if alert_marker.exists() and not dry_run:
            alert_marker.unlink(missing_ok=True)
        return True

    already = alert_marker.read_text(encoding="utf-8").strip() if alert_marker.exists() else ""
    if already != hb_key and not dry_run:
        msg = f"{now_utc_iso()} BOX HEARTBEAT STALE ({detail})"
        append_line(alerts_file, msg)
        append_line(state_dir / "auto-restore.log", msg)
        alert_marker.write_text(hb_key + "\n", encoding="utf-8")
    return False


def verify_saved_crontab(saved_path: Path, sha_path: Path) -> None:
    if not saved_path.exists():
        raise FileNotFoundError(f"Saved crontab missing: {saved_path}")
    if sha_path.exists():
        expected = sha_path.read_text(encoding="utf-8").strip().split()[0]
        actual = sha256_file(saved_path)
        if actual != expected:
            raise ValueError(f"Saved crontab checksum mismatch: expected {expected}, got {actual}")


def restore_crontab(state_dir: Path, crontab_file: Path | None, dry_run: bool) -> str:
    """Compare live crontab to saved copy; preserve diff and restore if needed.

    If crontab_file is provided (for testing), reads/writes that file instead of calling crontab.
    """
    saved_path = state_dir / "crontab.saved"
    sha_path = state_dir / "crontab.saved.sha256"
    verify_saved_crontab(saved_path, sha_path)
    saved_text = saved_path.read_text(encoding="utf-8")

    if crontab_file is not None:
        current_text = crontab_file.read_text(encoding="utf-8") if crontab_file.exists() else ""
    else:
        r = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
        current_text = r.stdout if r.returncode == 0 else ""

    if current_text == saved_text:
        return "crontab_ok"

    if dry_run:
        return "crontab_would_restore"

    if current_text.strip():
        replaced_dir = state_dir / "crontab-replaced"
        replaced_dir.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        (replaced_dir / f"crontab.{stamp}.bak").write_text(current_text, encoding="utf-8")

    if crontab_file is not None:
        crontab_file.parent.mkdir(parents=True, exist_ok=True)
        crontab_file.write_text(saved_text, encoding="utf-8")
    else:
        subprocess.run(["crontab", str(saved_path)], check=True)

    append_line(state_dir / "auto-restore.log", f"{now_utc_iso()} RESTORED crontab from {saved_path}")
    return "crontab_restored"


def service_is_running(svc: dict) -> bool:
    pidfile = svc.get("pidfile")
    if pidfile:
        p = Path(pidfile)
        if p.exists():
            try:
                pid = int(p.read_text(encoding="utf-8").strip())
                os.kill(pid, 0)
                return True
            except (ValueError, ProcessLookupError, PermissionError):
                pass
    pattern = svc.get("match")
    if pattern:
        r = subprocess.run(["pgrep", "-f", pattern], capture_output=True)
        return r.returncode == 0
    return False


def restore_services(state_dir: Path, dry_run: bool) -> list[str]:
    cfg_path = state_dir / "services.json"
    if not cfg_path.exists():
        return []
    services = json.loads(cfg_path.read_text(encoding="utf-8"))
    actions = []
    for svc in services:
        name = svc["name"]
        if not svc.get("enabled", True):
            actions.append(f"{name}:disabled")
            continue
        if service_is_running(svc):
            actions.append(f"{name}:running")
            continue
        if dry_run:
            actions.append(f"{name}:would_start")
            continue
        cmd = svc["start_cmd"]
        subprocess.Popen(
            cmd,
            shell=isinstance(cmd, str),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            close_fds=True,
            start_new_session=True,
        )
        append_line(state_dir / "auto-restore.log", f"{now_utc_iso()} STARTED service {name}")
        actions.append(f"{name}:started")
    return actions


def main() -> int:
    ap = argparse.ArgumentParser(description="Generic 5-minute box health auto-restore")
    ap.add_argument("--state-dir", default=os.environ.get("BRAIN_HEALTH_DIR", "./box-health"))
    ap.add_argument("--alerts-file", default=os.environ.get("BRAIN_ALERTS_FILE", "./ALERTS.md"))
    ap.add_argument("--stale-seconds", type=int, default=600)
    ap.add_argument("--crontab-file", default=None, help="File path simulating live crontab (for tests)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check-heartbeat", action="store_true")
    args = ap.parse_args()

    state_dir = Path(args.state_dir).resolve()
    state_dir.mkdir(parents=True, exist_ok=True)
    alerts_file = Path(args.alerts_file).resolve()
    crontab_file = Path(args.crontab_file).resolve() if args.crontab_file else None

    if args.check_heartbeat:
        fresh = check_heartbeat(state_dir, alerts_file, args.stale_seconds, dry_run=args.dry_run)
        print("fresh" if fresh else "stale")
        return 0 if fresh else 1

    lock_path = state_dir / "auto-restore.lock"
    lock_fh = lock_path.open("w", encoding="utf-8")
    try:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("auto-restore already running", file=sys.stderr)
        return 75

    try:
        hb_fresh = check_heartbeat(state_dir, alerts_file, args.stale_seconds, dry_run=args.dry_run)
        cron_status = restore_crontab(state_dir, crontab_file, dry_run=args.dry_run)
        svc_status = restore_services(state_dir, dry_run=args.dry_run)
        if not args.dry_run:
            hb = state_dir / "heartbeat"
            hb.write_text(now_utc_iso() + "\n", encoding="utf-8")
            (state_dir / "heartbeat.stale_alerted").unlink(missing_ok=True)
        print(json.dumps({
            "heartbeat_was_fresh": hb_fresh,
            "crontab": cron_status,
            "services": svc_status,
            "dry_run": args.dry_run,
        }))
        return 0
    finally:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_UN)
        lock_fh.close()


if __name__ == "__main__":
    raise SystemExit(main())
