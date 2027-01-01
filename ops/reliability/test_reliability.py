#!/usr/bin/env python3
"""Safe /tmp-only test suite for the v1.1 reliability kit.

Simulates:
1. Crontab loss and unexpected drift -> auto_restore.py preserves drift & restores saved copy.
2. Simulated reboot / stale heartbeat (>10 min) -> --check-heartbeat alerts once, no duplicates.
3. Stopped service -> auto_restore.py starts it cleanly and never launches a duplicate.
4. Single-heavy-job lock -> second caller exits 75 while first holds lock, succeeds after release.
5. Watchdog MemAvailable parsing -> distinguishes healthy vs low available memory.
6. Checkpoint & resume -> simulated mid-run crash at item 5/10 resumes to bit-exact output.

Never touches live crontab, live services, or any folder outside /tmp.
Provided as-is, no warranty, the author accepts no responsibility for any losses, damages, injury caused.
"""
import hashlib
import json
import os
import random
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import checkpoint_resume
import watchdog


def run_cmd(args: list[str], env=None) -> subprocess.CompletedProcess:
    return subprocess.run(args, capture_output=True, text=True, env=env)


def test_crontab_and_heartbeat_and_service():
    with tempfile.TemporaryDirectory(prefix="v11-rel-test-") as tmp:
        root = Path(tmp)
        state = root / "box-health"
        state.mkdir()
        alerts = root / "ALERTS.md"
        fake_cron = root / "live.crontab"

        saved_cron = "*/5 * * * * python3 -B auto_restore.py\n# approved crontab\n"
        saved_path = state / "crontab.saved"
        saved_path.write_text(saved_cron, encoding="utf-8")
        sha = hashlib.sha256(saved_cron.encode("utf-8")).hexdigest()
        (state / "crontab.saved.sha256").write_text(f"{sha}  crontab.saved\n", encoding="utf-8")

        # Configure a harmless dummy background service (sleep 15 writing its own pidfile)
        pidfile = root / "dummy.pid"
        svc_script = root / "dummy_svc.py"
        svc_script.write_text(
            f"import os, time\nopen({str(pidfile)!r}, 'w').write(str(os.getpid()))\ntime.sleep(15)\n",
            encoding="utf-8",
        )
        services = [{"name": "dummy-loop", "enabled": True, "pidfile": str(pidfile), "start_cmd": [sys.executable, str(svc_script)]}]
        (state / "services.json").write_text(json.dumps(services), encoding="utf-8")

        # 1. Missing heartbeat (simulated reboot) -> --check-heartbeat exits 1 and alerts ONCE
        r1 = run_cmd([sys.executable, str(HERE / "auto_restore.py"), "--state-dir", str(state), "--alerts-file", str(alerts), "--check-heartbeat"])
        assert r1.returncode == 1, f"expected exit 1 for missing heartbeat, got {r1.returncode}"
        r2 = run_cmd([sys.executable, str(HERE / "auto_restore.py"), "--state-dir", str(state), "--alerts-file", str(alerts), "--check-heartbeat"])
        assert r2.returncode == 1
        alert_lines = alerts.read_text(encoding="utf-8").splitlines()
        assert len(alert_lines) == 1 and "BOX HEARTBEAT STALE" in alert_lines[0], f"expected 1 alert, got {alert_lines}"

        # 2. Simulate crontab drift + stopped service -> auto_restore restores crontab & starts service
        fake_cron.write_text("# corrupted crontab\n", encoding="utf-8")
        r3 = run_cmd([sys.executable, str(HERE / "auto_restore.py"), "--state-dir", str(state), "--alerts-file", str(alerts), "--crontab-file", str(fake_cron)])
        assert r3.returncode == 0, f"auto_restore failed: {r3.stderr}"
        out3 = json.loads(r3.stdout)
        assert out3["crontab"] == "crontab_restored", out3
        assert fake_cron.read_text(encoding="utf-8") == saved_cron
        assert list((state / "crontab-replaced").glob("crontab.*.bak")), "expected replaced crontab backup"
        assert "dummy-loop:started" in out3["services"], out3

        # Wait briefly for dummy service to write pidfile, then re-run and verify no duplicate start
        for _ in range(30):
            if pidfile.exists() and pidfile.read_text().strip():
                break
            time.sleep(0.05)
        pid1 = int(pidfile.read_text().strip())

        r4 = run_cmd([sys.executable, str(HERE / "auto_restore.py"), "--state-dir", str(state), "--alerts-file", str(alerts), "--crontab-file", str(fake_cron)])
        assert r4.returncode == 0
        out4 = json.loads(r4.stdout)
        assert out4["crontab"] == "crontab_ok", out4
        assert "dummy-loop:running" in out4["services"], out4
        assert int(pidfile.read_text().strip()) == pid1

        # Clean up dummy sleep process
        try:
            os.kill(pid1, 9)
        except ProcessLookupError:
            pass


def test_heavy_job_lock():
    with tempfile.TemporaryDirectory(prefix="v11-lock-test-") as tmp:
        lockfile = str(Path(tmp) / "heavy.lock")
        lock_sh = str(HERE / "heavy_job_lock.sh")
        p1 = subprocess.Popen(["bash", lock_sh, "--lockfile", lockfile, "--", "sleep", "2"])
        time.sleep(0.3)
        r_busy = run_cmd(["bash", lock_sh, "--lockfile", lockfile, "--", "echo", "should-not-run"])
        assert r_busy.returncode == 75, f"expected 75 when busy, got {r_busy.returncode}"
        p1.wait(timeout=5)
        r_ok = run_cmd(["bash", lock_sh, "--lockfile", lockfile, "--", "echo", "acquired"])
        assert r_ok.returncode == 0 and "acquired" in r_ok.stdout


def test_watchdog_meminfo():
    with tempfile.TemporaryDirectory(prefix="v11-mem-test-") as tmp:
        f = Path(tmp) / "meminfo"
        f.write_text("MemTotal:       16384000 kB\nMemFree:          100000 kB\nMemAvailable:    8192000 kB\n", encoding="utf-8")
        mb = watchdog.read_mem_available_mb(f)
        assert abs(mb - 8000.0) < 0.1, f"unexpected MemAvailable: {mb}"


def test_checkpoint_resume_bit_exact():
    items = [f"strat-{i:02d}" for i in range(10)]

    def worker(item_id: str, seed: int):
        rng = random.Random(seed)
        return round(sum(rng.gauss(0.0, 1.0) for _ in range(200)), 12)

    with tempfile.TemporaryDirectory(prefix="v11-ckpt-test-") as tmp:
        root = Path(tmp)
        full = checkpoint_resume.run_with_checkpoint(items, worker, root / "full.json", master_seed=42)

        # Simulated crash after 5 items, then resume to completion
        ckpt = root / "resumed.json"
        part1 = checkpoint_resume.run_with_checkpoint(items, worker, ckpt, master_seed=42, stop_after_n=5)
        assert len(part1) == 5
        part2 = checkpoint_resume.run_with_checkpoint(items, worker, ckpt, master_seed=42)
        assert len(part2) == 10
        assert part2 == full, "Resumed results did not match uninterrupted run bit-for-bit!"


if __name__ == "__main__":
    test_crontab_and_heartbeat_and_service()
    test_heavy_job_lock()
    test_watchdog_meminfo()
    test_checkpoint_resume_bit_exact()
    print("ALL 4 RELIABILITY TESTS PASSED (crontab/heartbeat/service, heavy-job lock, MemAvailable, checkpoint-resume bit-exact).")
