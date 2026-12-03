# Data formats

Every artifact is plain files: YAML for configs, JSONL for per-item records, PNG/NPY for images and
depth, PLY for geometry, COLMAP binary for SfM. Poses follow [interfaces.md §1](interfaces.md#1-conventions-one-place-used-everywhere).

Data root: `$KINETIX_DATA` (set in `.env`, default `~/kinetix-data`), **outside the repo**. Only
small test fixtures live in the repo (`tests/fixtures/`, git-lfs).

```
$KINETIX_DATA/
  scenes/<scene>/          one object in one room          (§1)
  pools/<scene>/<pool>/    pre-rendered candidate views    (§2)
  data/<run_id>/           one session                     (§3)
  bench/<matrix>/          one benchmark                   (§4)
```

## 1. Scene — `scenes/<scene>/`

```
scene.yaml
scene.usd          room (referenced by URL) + object + lights, the bisg world (bisg mounts $KINETIX_DATA/scenes at /scenes: SCENES_DIR)
bisg.yaml          bisg locator: extends bisg's docker/sim/sim.yaml with this world, spawn and lighting (`./bisg all headless -c <it>`)
object.usd         the object alone + textures/ (provenance: source asset, licence)
gt_mesh.ply        object surface in map frame, metres (the placed object.usd triangles)
gt_observable.ply  GT points visible from at least one feasible pose (raycast), used for completeness
```

A scene folder is built, never edited: `uv run python sim/build_scene.py sim/scenes/<name>.yaml` (the recipe in git: room USD,
object source + licence, placement, spawn, world_to_map, lights). `scene.yaml` then also carries `source.room`, `gt_observable` and
`sim.bisg` (the locator file). A scene in a bisg world preset says which in `sim.world` (`Warehouse`, `Simple Room`); bisg publishes
the loaded one on `/sim/scenario`, and the MRGCS Kinetix tab flies only that scene. First scene: `office_buddha` (Smithsonian Cosmic Buddha scan, CC0, in the Isaac Office lobby).

```yaml
# scene.yaml
name: chair_01
source: {asset: "SimReady/.../chair.usd", dataset: simready | objaverse_pp | gso | omniobject3d, licence: "...", redistributable: true, scale: 1.0}
roi:       {center: [0.0, 0.0, 0.45], size: [0.6, 0.6, 0.9], yaw_deg: 0}
workspace: {center: [0.0, 0.0, 1.5],  size: [6.0, 6.0, 2.6], yaw_deg: 0}   # room minus margin
no_fly: []                     # extra boxes (furniture, lamps)
standoff_m: [0.8, 2.0]         # camera distance to the ROI surface
altitude_m: [0.4, 2.2]
gt_mesh: gt_mesh.ply
```

**Room scenes** (`kind: room`, [D11](decisions.md#d11--room-scenes-the-whole-room-is-the-reconstruction-target-2026-10-17-accepted)): the whole room is the target. `roi` is the room's inner box (walls, floor, ceiling =
the surface), `no_fly` boxes are obstacles that block flight, occlude and are surface too, `workspace` is where the camera may be,
`standoff_m` is unused. Example `kinetix/scenes/warehouse_room.yaml`:

```yaml
name: warehouse_room
kind: room
roi:       {center: [1.916, 2.9, 4.616], size: [19.34, 29.8, 9.0], yaw_deg: 0}  # inner walls / floor / ceiling, map
workspace: {center: [2.276, 2.9, 3.016], size: [15.6, 26.8, 4.0], yaw_deg: 0}   # inner box minus margins and racks
no_fly:    [{center: [-6.944, 4.35, 1.616], size: [1.18, 16.3, 3.0], yaw_deg: 0}]  # racks (+ cart, fuse box)
altitude_m: auto                # camera height band from the room box (or a fixed [low, high] in map z)
```

`altitude_m: auto` (room scenes only): the band is 1.1 m over the room box's floor to 1.0 m under its ceiling (room.yaml
`explore.fit.altitude_above_floor_m`, `ceiling_margin_m` + 0.4; `kinetix/config.py` `altitude_band`, the same rule as a room fitted by
exploration), and the workspace's z is set to it.

## 2. View pool — `pools/<scene>/<pool>/`

Built: `kinetix pool make --scene <scene dir>` writes `pools/<scene>/rings/` (2026-11-01): the planner's ring-stack candidates
(object.yaml `planner.rings`, ids = candidate `pool_id`, e.g. `r1.20_z1.35_a180`), rendered by `render_server.sh batch` (left, right,
GT depth; no `zed/`, no test split yet). The pool rig (`--rig pool`) serves a candidate by its id; a changed `planner.rings` needs a
new pool. `tammes:128` is not built.

```
pool.yaml
views.jsonl        one view per line
images/<id>.png    left RGB, 8-bit
right/<id>.png     right RGB, 8-bit (stereo modes)
depth/<id>.npy     float32 metres, GT (eval / oracle / gt depth source only)
stereo/<id>.npy    float32 metres, learned-stereo depth cache (written on first use, keyed by model in pool.yaml)
zed/<id>.npy       float32 metres, real ZED SDK depth of the view (`--zed-depth`, D10); NaN = no depth
zed_conf/<id>.npy  float32 0–100 SDK confidence (higher = less confident; > depth_confidence already NaN in zed/)
```

```yaml
# pool.yaml
scene: chair_01
generator: {tool: render_server, git: <sha>, layout: rings, rings: {radii: [..], heights: [..], n_az: 24}}   # or "tammes:128" (planned)
camera: {width: 1280, height: 720, fx: 529.8, fy: 529.8, cx: 640, cy: 360, mount_pitch_deg: 0, baseline_m: 0.063}
stereo_cache: {model: foundation_stereo, version: "<tag>"}   # absent until first computed
renderer: {isaac: 6.0.0, mode: RaytracedLighting, settle_frames: 3}
zed_depth: {sdk: 5.4.1, depth_mode: NEURAL_PLUS, settle_s: 0.6, bisg: <sha>}   # absent when rendered without --zed-depth
n_views: 240
splits: {candidate: 216, test: 24}
```

```json
{"id": "r2_037", "split": "candidate", "reachable": true, "pose": {"p": [1.2, 0.3, 0.9], "q": [..]}, "image": "images/r2_037.png", "right": "right/r2_037.png", "depth": "depth/r2_037.npy"}
```

`reachable: false` marks views a drone cannot take (below the floor, inside walls or no-fly boxes, outside
the 4-DoF mount constraint). They are kept so the pool stays comparable to sphere-based benchmarks, but they are never
selectable. `test` views are never selectable either. They are held out for novel-view metrics (PSNR/SSIM) on 3DGS outputs.

## 3. Run — `data/<run_id>/`

`run_id = <yymmdd-HHMMSS>_<scene>_<method>[-explore-opt|-explore-trad]` (rig and seed are in `run.yaml`; runs before 2026-10-30
have the old `<YYYYmmdd-HHMMSS>_<scene>_<method>[-explore-optimized|...]_<rig>_s<seed>`).

```
run.yaml           resolved config + provenance (written at start, summary appended at close)
frames.jsonl       one line per captured frame (with `--explore`: the exploration views first, idx 900000+, `pool_id` `explore_<n>`)
steps.jsonl        one line per planning step
frames/<idx>.png   captured left images (T0: hard links into the pool)
frames/<idx>_R.png right images (stereo_rig* modes only)
depth/<idx>.npy    depth used for planning (+ <idx>_conf.npy), when plan_depth ≠ none; or, with `rig.save_depth` (room scenes), the ZED
                   depth_registered of every captured frame (float32 m, NaN = no return), `frames.jsonl` `depth` + `depth_source: zed`
sfm/online/        final online model (COLMAP binary, acquisition's online SfM)
rosbag/            MCAP recording of the flight (T2/T3, `rig.bag`; topics in interfaces.md §4). Large; never in git (`data/sync.sh`)
log.txt            human log
```

Acquisition writes `data/<run_id>/`; reconstruction reads it and adds one subdir per method, never touching the flight's files:

```
data/<run_id>/sfm/          offline SfM over all frames (`kinetix sfm`: database.db, pairs.txt, sparse/<k>/, points.ply in map, metrics.json)
                            + eval.json (`kinetix eval`: the sparse model scored against GT, the metrics.json keys below)
data/<run_id>/sfm_n<N>/     eval.json of the first N frames only (bench budget curves; mapped from sfm/database.db, model not kept)
data/<run_id>/dense/        fused.ply (COLMAP patch-match + fusion of sfm/'s model, reconstruction/densify.py) + eval.json on it
data/<run_id>/dense_n<N>/   the same for the first N frames (mvs/fused.ply + eval.json; depth maps and model not kept)
data/<run_id>/<method>/     dense.ply | mesh.ply | gs/ (per densifier) + metrics.json (`kinetix eval`)
```

```yaml
# run.yaml (excerpt)
kinetix: {git: <sha>, dirty: false, version: 0.1.0}
env: {host: ict-em018kc6, gpu: "RTX 6000 Ada", torch: 2.11.0, pycolmap: 4.2.1, isaac: 6.0.0}
scene: chair_01
scene_path: /opt/kinetix-data/scenes/chair_01   # the scene file the run flew (kinetix sfm / eval read GT from it)
rig: {name: pool, pool: rings_4x60}
method: kinetix_combo
sensing: {preset: mono, plan_depth: mono, recon_input: left, depth_model: da_v2_base}
uses_gt: false            # true if the scorer OR the depth source reads GT
seed: 0
config: { ... the full resolved config ... }
summary: {frames: 24, registered: 24, travel_m: 31.2, wall_s: 210.4, sim_s: null, stop_reason: gain_plateau, warnings: 0,
          map_shift: [0.122, 0.003, -0.208]}   # mavros rig: measured - scene world_to_map; scene GT (gt_mesh, roi) + map_shift = this run's map
# warnings: WARN lines in log.txt (run-dir check problems + Python/numpy warnings). A crash closes the run with
# stop_reason: error and error: "<Type>: <message>" (traceback in log.txt). No summary at all = the process was killed.
```

```json
// frames.jsonl
{"idx": 5, "t": 102.4, "image": "frames/000005.png", "right_image": null, "depth": "depth/000005.npy", "depth_source": "mono",
 "K": {...}, "target": {...}, "pose": {...}, "gt_pose": {...}, "travel_m": 1.8, "pool_id": "r2_037"}
// steps.jsonl
{"step": 3, "n_cands": 216, "n_feasible": 180, "chosen": "r2_037", "gain": 0.41, "top5": [["r2_037",0.41],["r3_002",0.39]],
 "t_sample_s": 0.01, "t_score_s": 0.8, "t_recon_s": 3.2, "error": null}
```

```json
// metrics.json
{"n_images": 24, "registered_frac": 1.0, "travel_m": 31.2, "flight_s": null,
 "accuracy_mm": 4.1, "completeness_mm": 6.3, "chamfer_mm": 5.2,
 "fscore": {"tau_0.5pct": 0.71, "tau_1pct": 0.88}, "completeness_ratio": {"tau_1pct": 0.91},
 "ate_cm": 0.8, "nvs": {"psnr": 27.1, "ssim": 0.91},
 "eval": {"densify": "gsplat", "align": "sim3_gt_centres", "gt": "gt_observable.ply"}}
```

Readers must ignore unknown keys. Writers add keys and never repurpose them. A breaking change bumps
`format: N` in `run.yaml` and `pool.yaml`.

## 4. Benchmark — `bench/<matrix>/`

```
matrix.yaml        scenes × methods × budgets × seeds (copy of the input, config/bench/<name>.yaml)
runs/<run_id>/     the bench's sessions (run directories, §3)
cells/<cell>.json  the rows of one scene × method × seed cell (a rerun skips finished cells; <cell>.err = a failed one's traceback)
                   (matrix `runs_from: <bench>`: the sessions are that bench's runs/ — paired, e.g. dense vs sparse scoring of the same images;
                   matrix `densify: {backend: colmap_mvs, ...}`: rows score dense points, `eval.densify` says which)
validate.json      V3 proxy validity (`python -m bench.validate <dir>`, methodology.md §4): Spearman rho of GT coverage vs measured
runs.txt           run ids belonging to this benchmark
results.csv        one row per cell and budget: scene, label, method, rig, seed, budget, n_images, run id + the eval.json scalars
report.md          tables + efficiency curves (figures/*.png)
```

## 5. Export

- COLMAP: `sfm/*` is already COLMAP binary, and `frames/` is the image folder.
- nerfstudio / gsplat: `kinetix export <run> --format nerfstudio` writes `transforms.json` (OpenGL
  camera convention: the conversion lives in `kinetix.geometry`).
