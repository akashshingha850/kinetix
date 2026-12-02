"""V2 (methodology.md §4): repeat one cell's SfM mapping + dense scoring k times. `python bench/v2_repeat.py [k] [--front]`.
Works on a copy of the stored run (evaluate_prefix deletes its output folder); reuses the stored features/matches (database.db),
or with --front re-runs SIFT + matching (`run_sfm`, as bench/matrix.py calls it) every repeat (results in v2_repeat/front/)."""
import json, shutil, sys
from pathlib import Path

import yaml

from bench.matrix import scene_path
from kinetix.config import kinetix_data
from reconstruction.evaluate import evaluate_prefix
from reconstruction.sfm import run_sfm

SRC = kinetix_data() / "bench/baselines/runs/261101-031020_office_buddha_volumetric_ig"
N = 40
DENSIFY = yaml.safe_load((Path(__file__).parent.parent / "config/bench/dense.yaml").read_text())["densify"]   # the settings the bench used
FRONT = "--front" in sys.argv
args = [a for a in sys.argv[1:] if a != "--front"]
out = kinetix_data() / "bench/v2_repeat" / ("front" if FRONT else "")
run = out / SRC.name
if not run.exists():
    shutil.copytree(SRC, run, ignore=shutil.ignore_patterns("depth", "dense*", "sfm_n*"))
rows = []
for i in range(int(args[0]) if args else 5):
    if FRONT:
        run_sfm(run, scene_path("office_buddha"), pairing="covis", pose_source="sfm")   # new database.db from the images
    else:
        shutil.copy(SRC / "sfm" / "database.db", run / "sfm" / "database.db")      # a fresh db each repeat
    r = evaluate_prefix(run, N, scene_path("office_buddha"), densify=DENSIFY)
    shutil.copy(run / f"dense_n{N}" / "eval.json", out / f"eval_{i}.json")
    rows.append(r); print(i, json.dumps({"F@1%": r["fscore"]["tau_1pct"], **{k: r[k] for k in ("registered_frac", "n_points", "ate_cm")}}), flush=True)
f = [r["fscore"]["tau_1pct"] for r in rows]
print("F range", max(f) - min(f))
assert max(f) - min(f) <= 0.01, "V2 fails: F range over the repeats exceeds 0.01"
