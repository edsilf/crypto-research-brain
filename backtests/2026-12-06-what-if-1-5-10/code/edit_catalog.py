"""Append WHAT-IF file paths to results_path of the measured catalog entries (idempotent). Run under flock."""
import json, shutil, time, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import make_master_ids as M
P = "<brain-root>/ops/methods_entries.json"
shutil.copy(P, P + ".bak-" + time.strftime("%Y%m%d-%H%M"))
d = json.load(open(P)); n = 0
for e in d:
    for f, ids in M.FILES.items():
        if e["id"] in ids.split() and f not in e["results_path"]:
            e["results_path"] = e["results_path"].rstrip("; ") + "; " + f; n += 1
    if e["id"] == "M-0001" and M.MASTER not in e["results_path"]:
        e["results_path"] += "; " + M.MASTER
open(P, "w").write(json.dumps(d, indent=1)); print("edited", n)
