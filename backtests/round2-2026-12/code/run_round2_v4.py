"""Amendment 4 guarded real-data driver: imports round2_v4 first, then the locked run_round2 with the clearance list extended to Amendment 4. Refuses unless PREREG-LOG has CLEARED rows for master + Amendments 2, 3, 4 and the ten-year re-snapshot row."""
import sys
import round2_v4  # noqa: F401  (must be first)
import run_round2 as R
R.NEED["amend4"] = "b61b8e29536e47d9a8055c244edf290a11ddde5811368a58e49ad8642b8f1212"
if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("train", "holdout"): sys.exit("usage: run_round2_v4.py train|holdout")
    R.main(sys.argv[1])
