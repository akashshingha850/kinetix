# Development

[← Main doc](README.md)

How to set up a machine, run the tests, debug a run, and work across the acquisition and reconstruction areas.

[Setup](#setup) · [Testing](#testing) · [Debug a run](#debug-a-run) · [Working together](#working-together)

## Setup

### Host (workstation B, `ict-em018kc6`, verified 2026-10-08)

| Item | Version |
|---|---|
| OS | Ubuntu 24.04.3, no host ROS (by design) |
| GPU | 2× RTX 6000 Ada 48 GB, driver 580.105.08 (CUDA 13.0 capable) |
| Python | 3.12.3 (system), venv managed by `uv` |
| Docker | 29.1.3 + NVIDIA Container Toolkit; images `bisg/sim:6.0.0`, `bisg/ros:jazzy` present |

### Python environment

```bash
cd ~/kinetix
uv sync --extra ml                 # creates .venv from uv.lock
uv run python scripts/check_env.py # every line must say ok
```

Pinned by `uv.lock` (resolved 2026-10-08): torch 2.11.0+cu128, torchvision 0.26.0, pycolmap 4.2.1
(CPU build), open3d 0.20.0, trimesh 5.1.1, opencv-python-headless 5.0.0, transformers 5.19.0, numpy 2.5.3.
Change a version with `uv add`/`uv lock --upgrade-package` and note the reason in the commit message.

Extras planned per phase (installed when the phase starts, not before):

| Phase | Addition | Why |
|---|---|---|
| Phase 2 | `gsplat` (CUDA build against torch cu128) | 3DGS densifier + NVS metrics |
| Phase 2 | `colmap/colmap` Docker image (CUDA) | dense MVS (`colmap_mvs` densifier) |
| Phase 2 | `lpips` | NVS metric |
| Phase 3 | FoundationStereo (NVlabs repo + weights, research licence) | `stereo_learned` depth source. SGBM (OpenCV, installed) is the fallback |
| Phase 4 | `docker/Dockerfile` → `kinetix:jazzy` image | `rclpy` for T1 serve / T2 / T3 |

### Machine settings (`.env`, git-ignored)

```bash
KINETIX_DATA=/home/akashshingha/kinetix-data   # scenes, pools, runs, bench (outside the repo)
BISG_DIR=/home/akashshingha/bisg_isaac
CUDA_VISIBLE_DEVICES=1                          # densify / training GPU; Isaac uses GPU 0
ROS_DOMAIN_ID=0                                 # must match the bisg stack
```

### Before a sim run (T1/T2)

1. `nvidia-smi`: the user's vLLM service `lc-chat` takes ~46 GB per GPU. Stop it with `systemctl --user stop lc-chat`.
2. In `~/bisg_isaac`: `./bisg check`, then `./bisg smoke` once after any bisg pull.
3. Only for T2: `SIM_SCENARIO=<kinetix scenario> ./bisg all headless`.

## Testing

Test levels follow the execution tiers ([architecture.md §3](architecture.md#3-execution-tiers)). A lower level never
needs the infrastructure of a higher one. pytest markers are declared in `pyproject.toml`.

| Level | Marker | Needs | Runtime | When |
|---|---|---|---|---|
| Unit | (none) | host venv | < 30 s total | every change |
| Component | `t0` | host venv + `tests/fixtures/` | < 2 min | every change |
| Render integration | `t1` | `bisg/sim:6.0.0`, GPU | ~5 min | changes to `sim/` or `acquisition/rig/isaac_render.py` |
| Flight integration | `t2` | bisg stack `./bisg all headless` | ~15 min | changes to `acquisition/rig/mavros.py`, before a hardware session |
| Hardware bench | `t3` | real drone, tether | manual checklist | before every flight day |
| Bench regression | — | pools on `$KINETIX_DATA` | ~10 min | before merging acquisition/ or reconstruction/ changes |

```bash
uv run pytest                                  # unit + t0 (default: excludes t1/t2/t3 via addopts, Phase 1)
uv run pytest -m t1                            # render integration
uv run pytest -m t2                            # flight integration (sim must be up)
uv run kinetix bench --matrix config/bench/smoke.yaml --check   # bench regression vs golden (planned, §4)
```

### 1. Unit tests (`kinetix/tests/`, `acquisition/tests/`, `reconstruction/tests/`, `sim/tests/`, `bench/tests/`): pure functions, no I/O beyond tmp dirs

| Module | What is pinned |
|---|---|
| `kinetix.geometry` | SE3 compose/inverse round-trip, quaternion normalisation, look-at, ENU ↔ optical ↔ COLMAP `cam_from_world` ↔ OpenGL (nerfstudio) round-trips, 4-DoF pose with a fixed mount pitch |
| `kinetix.config` | layering order, `key=value` override types, unknown key → error, registry lookup by name |
| `kinetix.runlog` | write → read round-trip, unknown keys ignored, `format` version check |
| `kinetix.align` | Sim3/Umeyama recovers a random transform from noisy correspondences (≤ 1e-6 noise-free) |
| `planner.sampler` | all samples within standoff/altitude, pitch = mount pitch, yaw points at the ROI |
| `planner.constraints` | boxes, standoff shell, segment-vs-box intersection on hand-made cases |
| `planner.select` | λ = 0 → argmax gain. Big λ → nearest. Ties broken by seed. |
| `planner.sampler` (Tammes) | 128 points, near-uniform minimum angular spacing. Reachability mask drops views below the floor or in no-fly boxes |
| `scorers.fvs` | picks the view farthest from all captured views. Deterministic |
| `bench.report` (N@q, Kendall) | N@q interpolation on a synthetic curve, and `None` when q·F_ref is never reached; N@q per seed; the headline q first. Kendall's τ = 1 for identical rankings and −1 for reversed. AUC: not built |
| `sim.build_scene` | a synthetic glTF cube: units, Y-up → Z-up, placement, map frame, USD text, observable GT |
| `planner.scorers.*` | on synthetic `ReconState` fakes: a view of only well-triangulated points scores below a view of a gap. Random scorer is seed-deterministic. |
| `reconstruction.metrics` | identical clouds → 0 / F = 1. Sphere offset by d → Chamfer d. Empty recon → completeness = 0, no crash. |
| architecture | import rule ([architecture.md §4](architecture.md#4-module-map), `kinetix/tests/test_boundaries.py`): neither area imports the other, `kinetix/` imports neither, planner + mapping import no `rclpy` / adapter (AST scan) |
| topic whitelist | for each sensing preset, `acquisition/rig/mavros.py`'s subscription list equals the whitelist ([interfaces.md §4](interfaces.md#4-ros-2-interface-t2t3-acquisitionrigmavrospy)). `mono` has no right/depth topic. No mode has point_cloud/mapping/odom |
| sensing config | preset → (plan_depth, recon_input) resolution. `uses_gt` is true when the depth source is `gt` |
| `recon.depth.mono` | scale fit recovers a known scale from synthetic depth + sparse points |

### 2. Component tests (`tests/component/`, `t0`): real libraries, fixture data

Fixture `tests/fixtures/pool_tiny/`: 24 views of one scene, 320×240, with GT depth and `gt_mesh.ply`
(decimated). Generated once by `kinetix pool make` (Phase 1) and committed with git-lfs. Regenerating it
is a deliberate act, recorded in the fixture's `pool.yaml`.

- `ReconState`: adding 8 orbit frames registers ≥ 7. Aligned camera centres are within 2 % of the ROI diagonal of the pool poses.
- Stereo-rig SfM on the same 8 frames (+ right images): metric scale within 1 % of GT **without** pose priors.
- `stereo_learned` with the SGBM backend on fixture pairs: median error vs GT depth < 3 % in the ROI (FoundationStereo variant marked `gpu`).
- Session loop with `PoolRig`, `orbit` and `random`, budget 8: the run dir passes the schema check, the run is deterministic per seed (same `chosen` sequence twice), and `stop_reason` is recorded.
- `kinetix eval` on that run with `densify=none` (sparse points only) writes a valid `metrics.json`.
- `depth_prior` (marker `gpu`): DA-V2 runs on one fixture image, and the scale fit to sparse points has a residual below a threshold.

### 3. Integration tests (`tests/integration/`)

**`t1` render.** Starts `render_server.py` in `bisg/sim:6.0.0` on the fixture scene (headless).
- Batch: 4 poses → 4 images + depth. Depth at the image centre matches a raycast on `gt_mesh.ply` within 1 cm.
- Serve: a request round-trip under 3 s warm, and the reply stamp equals the request id.

**`t2` flight.** Preconditions: `SIM_SCENARIO=<kinetix scene> ./bisg all headless` is up, and `./bisg smoke` passes.
- `MavrosRig.start()` arms, takes off and reaches the standby pose. `capture_at` on 3 poses: image
  received, pose error vs `state/pose` < 0.10 m / 3°, image stamp after settle, K equals `camera_info`.
- Same with `sensing=stereo_full`: left/right/depth share one stamp, and the baseline equals 63 mm ± 1 mm.
- `finish()` lands. The test always lands in a `finally`.
- Margins allow for 0.3–0.5× real time (bisg migration-errors M8). All timeouts are in sim time.

### 4. Bench regression

Planned, not built (2026-12-03): `smoke.yaml`, `tests/golden/` and the `--check` flag do not exist yet.

`config/bench/smoke.yaml`: 1 scene × {orbit, kinetix_combo} × budget 20 × 1 seed on T0.
`--check` compares with `tests/golden/smoke.json`: F-score must not drop by more than 0.02, and the
image count to reach the target must not rise. The golden file is updated only in a commit that
explains why.

### 5. Hardware bench checklist (T3, Phase 6)

Before any untethered flight; the results go into `data/<id>/log.txt` of a dry run:

1. bisg `./bisg zed check --no-gt` passes on the drone (camera stream, geometry).
2. `camera_info` resolution equals the config, and `K` is the unit's factory calibration (not the sim's).
3. Image latency: stamp vs receive < 100 ms. Pose/image time offset measured (LED or tap test).
4. Tethered hover: `capture_at` on 4 poses around an empty ROI, pose error < 0.10 m / 3°, settle < 3 s.
5. Workspace box measured in the real room and written into the real `scene.yaml`. No-fly boxes for
   furniture. Geofence in PX4 params at least 0.3 m inside the room.
6. Abort path: RC switch out of OFFBOARD during `capture_at` → `RigError(aborted)`, the session ends, the run dir is valid.
7. Battery: a session budget fits ≤ 60 % of the battery at the measured flight time per view.

## Debug a run

Each step has a gate: do not start the next until `kinetix check` says `ok` for this one.

| Debug aid | What it does | Where |
|---|---|---|
| `WARN` lines in `log.txt` | every frame and step is checked as it is written (finite poses, unit quaternions, the image/depth files exist, finite gains), and Python/numpy warnings land here too, not only on stderr; `summary.warnings` counts them | always on (kinetix/checks.py, runlog.py) |
| `stop_reason: error` | a crash still closes the run: traceback in `log.txt`, `summary.error` | always on |
| `--strict` | the first NaN (`np.seterr(invalid="raise")`), Python warning or check problem raises, so the traceback points at the line that made it. On `mavros` it ends the flight and the rig lands | `kinetix run ... --strict` |
| `kinetix check <runs>` | the same checks offline + stop reason, frame count, `uses_gt` vs the method table; notes the failed moves and the reached-vs-target and pose-vs-GT error | after every run, every tier |

1. **Same method, simplest rig first, strict.** `uv run kinetix run --scene <scene> --method <m> --rig dry --strict planner.budget=5`,
   then `kinetix check <run>`. If it fails here, the fault is in the planner, not in ROS, Isaac or PX4 ([architecture.md](architecture.md)
   §3a lists which rig each method can use).
2. **Read the run directory** ([data-format.md §3](data-format.md#3-run--datarun_id)), in this order: `grep -E "WARN|ERROR" log.txt`, then `log.txt` (one
   line per step: chosen view, gain, feasible count, pose error), `steps.jsonl` (`top5` candidates, `n_feasible`, `error` of a failed
   move), `frames.jsonl` (`pose` vs `gt_pose`), `run.yaml` (resolved config, `uses_gt`, git sha, `summary`).
3. **Then climb the tiers**: `pool` (T0, rendered views, `--strict`) → `isaac` (T1, `--strict`) → `mavros` on the sim (T2) → real (T3).
   On T2/T3 run without `--strict` (a warning should not land the drone) and gate on `kinetix check` afterwards. A result that changes
   between two tiers is caused by what the higher tier adds: continuous poses, then dynamics and the ZED twin, then the real sensors.
4. **Score it**: `uv run kinetix eval <run>` (SfM, then metrics against the GT). `uv run python -m acquisition.compare <runs>` puts
   runs side by side with the config keys that differ.

## Working together

Two areas, one contract. Acquisition decides **which images are taken** (explore, view and path planning, image count).
Reconstruction decides **what is made from them** (SfM, MVS, 3DGS, depth fusion, evaluation). They meet only at the run directory
([data-format.md §3](data-format.md#3-run--datarun_id)) and share the small `kinetix/` library. `kinetix/tests/test_boundaries.py` enforces it: neither area
imports the other, and `kinetix/` imports neither.

### Folder tree

```
kinetix/              shared library (types, geometry, config, runlog, align, coverage, cli) + scenes/ + tests/
acquisition/          planner/  mapping/  rig/  config/  tests/
reconstruction/       sfm.py (densify.py, ...)  tests/
data/<run>/           flights: acquisition writes, reconstruction reads (text in git, large files on the release)
  <method>/           outputs: reconstruction writes, one folder per method (sfm/ today; same split)
docs/                 shared docs at the top (architecture, methodology, interfaces, data-format, decisions, roadmap, glossary, development)
  acquisition/        architecture.md (loop, tour, explore, NBV), ros-pipeline.md, todo.md (checklist), log.md (dated results)
  reconstruction/     pipeline.md, todo.md
  paper/              publication-plan.md, benchmark.md, research/
docker/  scripts/
```

### Who owns what

| Area | Paths | Todo |
|---|---|---|
| Acquisition | `acquisition/` (planner, online mapping, rig, config, tests incl. `nbv_bench.py`), `data/`, `scripts/room_scan.sh` (fly part) | [acquisition/todo.md](acquisition/todo.md) |
| Reconstruction | `reconstruction/` (one module per method: `sfm.py`, `densify.py`, `gsplat.py`, `eval.py`, ..., tests in `reconstruction/tests/`), `data/<run>/<method>/` | [reconstruction/todo.md](reconstruction/todo.md) |
| Shared, change by PR with both areas reviewing | `kinetix/` (incl. `scenes/`), [data-format.md](data-format.md), [interfaces.md](interfaces.md), [paper/publication-plan.md](paper/publication-plan.md), `pyproject.toml` / `uv.lock`, `docker/` | — |

`kinetix/coverage.py` is shared because both sides use it (planner gain, `reconstruction/sfm.py`'s completeness proxy): a change must keep
`CoverageState.for_scene` and `box_surface` working, or say so in the PR.

### The contract: a run directory

- Acquisition **writes** `data/<run>/`: `run.yaml`, `frames.jsonl`, `frames/`, `depth/`, `steps.jsonl`, `explore/`, `rosbag/`.
- Reconstruction **reads** those and writes only to `data/<run>/<method>/` (`sfm/` today, with a `metrics.json`). It never changes
  the flight's own files.
- A new field in `frames.jsonl` or `run.yaml` goes into [data-format.md §3](data-format.md#3-run--datarun_id) first ([CLAUDE.md](../CLAUDE.md) rule), in a small PR to `main`.

### Shared data

A run's small text files (`run.yaml`, `frames.jsonl`, `steps.jsonl`, `log.txt`, `explore/`, `metrics.json`, ...) are in git. The
large ones (`frames/`, `depth/`, `rosbag/`, the SfM `database.db`, `sparse/`, `tri/`, `*.ply`: GBs per flight; the list is
`.gitignore`) go to this repo's own release `data` (the repo is private, so the release is too: the frames are NVIDIA renders, not
redistributable) as one zip per run (split in < 2 GiB parts). **git says which runs exist**; the
release only stores their large files. It syncs on git's own steps, once per clone `git config core.hooksPath .githooks`:

| you do | runs | effect |
|---|---|---|
| commit a run, `git push` | `.githooks/pre-push` | uploads the committed runs the release does not have (a failed upload stops the push; `--no-verify` skips) |
| `git pull`, `git switch` | `.githooks/post-merge`, `post-checkout` | downloads the runs in git whose large files are not here; a pull that deletes a run removes it here too |
| delete `data/<run>/`, commit, push | `.github/workflows/data-prune.yml` | deletes the run's release copy, unless another branch still has it (it is gone for good: keep a run with `drop`) |

Uploads cannot run in the Action: the large files exist only on the machine that flew the run. By hand, `data/sync.sh ...`:

| command | does |
|---|---|
| `status` | every run: in git, large files here (or `dropped`), on the release |
| `push RUN...` / `push --new` | upload (a named run is re-uploaded) / what the pre-push hook does |
| `pull RUN...` / `pull --all` | download + unzip in place / what the pull hooks do (skips dropped runs) |
| `drop RUN...` | free disk: delete the local large files only; git and the release keep it, `pull --all` skips it here (`data/.dropped`), `pull RUN` brings it back |
| `delete RUN...` | delete the run everywhere (local, `git rm`, release); commit it |
| `prune [RUN...]` | delete release copies of runs not in git (a branch the Action kept them for was deleted since) |

- **Frozen benchmark runs.** Reconstruction is compared on a fixed set of flights, so new acquisition work cannot shift its results.
  Start with `20261028-163032_warehouse_room_tour-explore-optimized_mavros_s0`. Add runs to the list here, never edit a listed run.
- Acquisition reports a new method on its own new flights, then hands the run IDs over for reconstruction.

| Frozen run | Method | Keyframes | Notes |
|---|---|---|---|
| `20261028-163032_warehouse_room_tour-explore-optimized_mavros_s0` | tour + explore (optimized) | 267 | Warehouse; explore view 900004 has 7 points (BA bug, [reconstruction/todo.md](reconstruction/todo.md)) |

### Branches

- `main` stays runnable: `uv run pytest` passes and `METHOD=tour scripts/room_scan.sh all` works.
- Long-lived branches `acquisition` and `reconstruction`, each branched from `main`.
- Merge into `main` by pull request, small and often (at least weekly). Rebase your branch on `main` before opening one.
- A change to a shared path goes in its own PR, never mixed into an area PR, so the other area can review it in isolation.
- Each area updates only its own todo file. Paper-level decisions go in [decisions.md](decisions.md) by PR.
