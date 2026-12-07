"""AMENDMENT FC-3 sec 3: DSR cumulative trial count at lock = max(323, largest cumulative figure written on PREREG-LOG as 'N_CUM <n>', 'n_trials <n>'
or 'DSR N <n>'). Raise-only. CLI: python3 code/dsr_log_scan.py [--apply]  (--apply rewrites the N_TRIALS_CUM line of code/sf_params.py; run by
prereg/lock_fc_amend.sh before the self-test and CODE LOCK v2). Prints 'N=<value> source_row=<first 160 chars>'."""
import re, sys
from pathlib import Path
FLOOR = 323
RX = re.compile(r"(?:N_CUM|n_trials|DSR N)\s*=?\s*(\d{3,4})\b")
def scan(text, floor=FLOOR):
    best, row = floor, None
    for line in text.splitlines():
        if not line.startswith("|"): continue
        for m in RX.finditer(line):
            v = int(m.group(1))
            if v > best: best, row = v, line
    return best, row
if __name__ == "__main__":
    SET = Path(__file__).resolve().parent.parent
    n, row = scan((SET.parent / "PREREG-LOG.md").read_text())
    print(f"N={n} source_row={(row or 'floor (no larger figure on the log)')[:160]}")
    if "--apply" in sys.argv:
        p = SET / "code" / "sf_params.py"; s = p.read_text()
        s2, k = re.subn(r"^N_TRIALS_CUM = \d+", f"N_TRIALS_CUM = {n}", s, count=1, flags=re.M); assert k == 1
        if "FC-3 lock-time" not in s2: s2 = re.sub(r"^(N_TRIALS_CUM = \d+)(\s*#)", r"\1\2 FC-3 lock-time log max (floor 323); previously:", s2, count=1, flags=re.M)
        p.write_text(s2); import importlib.util
        spec = importlib.util.spec_from_file_location("sfp_check", p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        assert m.N_TRIALS_CUM == n, "sf_params N_TRIALS_CUM not applied"; print("applied")
