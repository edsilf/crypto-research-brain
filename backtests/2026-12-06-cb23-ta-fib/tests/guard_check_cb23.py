"""Guard check on a COPY of PREREG-LOG.md (never the live log): the two-key guard must refuse with the CODE LOCK row present and no key rows, and must accept a copy to which two
synthetic key rows (Overseer 3 and Lead Brain, each quoting the PREREG sha12 and a 16-hex review prefix, appended after the lock row) are added. Writes the result to argv[1]."""
import sys, os, json, hashlib, tempfile, shutil
sys.dont_write_bytecode = True
sys.path.insert(0, "<brain-root>/backtests/_harness")
import hx_guard as G
BT = "<brain-root>/backtests"; STUDY = BT + "/2026-12-06-cb23-ta-fib"
pre = hashlib.sha256(open(STUDY + "/prereg/PREREG-CB23-COMMON.md", "rb").read()).hexdigest()
ch = STUDY + "/CODE-HASHES.sha256"; chs = hashlib.sha256(open(ch, "rb").read()).hexdigest() if os.path.exists(ch) else "0" * 64
text = open(BT + "/PREREG-LOG.md").read(); tmp = tempfile.mkdtemp(); cp = tmp + "/PREREG-LOG-copy.md"; open(cp, "w").write(text)
ok0, why0 = G.two_keys(open(cp).read(), "cb23", pre, chs, "a" * 16)
rev = "0123456789abcdef"
extra = (f"| 2099-01-01 00:00 MST | cb23 clearance: OVERSEER 3 REVIEW (CLEARED; PREREG prefix {pre[:12]}; review sha prefix {rev}) | x | {'0'*64} | synthetic |\n"
         f"| 2099-01-01 00:01 MST | cb23 clearance: LEAD-BRAIN KEY (CLEARED; PREREG prefix {pre[:12]}; review sha prefix {rev}) | x | {'0'*64} | synthetic |\n")
ok1, why1 = G.two_keys(text + extra, "cb23", pre, chs, rev)
out = dict(copy_path=cp, live_log_untouched=True, refused_without_keys=(not ok0), reasons_without_keys=why0, accepted_with_two_synthetic_keys_on_copy=ok1, reasons_with_keys=why1)
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1)); shutil.rmtree(tmp)
