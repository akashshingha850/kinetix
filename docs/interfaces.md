# Interfaces

The contracts code is written against. Change this file first, then the code, then the tests that
pin it ([Testing](development.md#testing)). Architecture context: [architecture.md](architecture.md).

## 1. Conventions (one place, used everywhere)

- Units: SI (m, s, rad internally; degrees only in config/YAML).
- World frame: **`map`**, ENU (x east, y north, z up), the same `map` as the bisg contract (EKF2 origin).
  Scene files, pools, planner, run logs and evaluation all use it.
- Camera frame: **OpenCV optical** (x right, y down, z forward).
- A pose is `T_map_cam`: camera → map. Stored as `{"p": [x, y, z], "q": [qx, qy, qz, qw]}`.
- COLMAP stores world → camera (`cam_from_world`). The conversion happens **only** in
  `acquisition/mapping/` and `reconstruction/sfm.py` via `kinetix.geometry`, nowhere else.
- Drone vs camera: the rig converts a camera target into a body setpoint using the mount transform
  `T_base_cam` (read from TF on T2/T3; from config on T0/T1). The planner only ever reasons about
  camera poses.
- Time: float seconds. In sim this is sim time (`use_sim_time`).

## 2. Core types (`kinetix/types.py`)

```python
@dataclass(frozen=True)
class Pose:            # T_map_cam
    p: np.ndarray      # (3,)
    q: np.ndarray      # (4,) xyzw, unit

@dataclass(frozen=True)
class Intrinsics:
    width: int; height: int
    fx: float; fy: float; cx: float; cy: float
    dist: tuple[float, ...] = ()   # empty = rectified (the ZED rect image is)

@dataclass(frozen=True)
class Frame:
    idx: int                       # capture order, 0-based
    t: float
    image: Path                    # written by the rig into the run dir
    K: Intrinsics
    target: Pose                   # what the planner asked for
    pose: Pose                     # what the rig reports (pool pose / EKF2 ∘ mount)
    gt_pose: Pose | None           # sim only; never read by acquisition/ (except pose_source=gt)
    travel_m: float                # path length flown since the previous frame
    pool_id: str | None = None     # T0: id of the pool view
    right_image: Path | None = None  # only when the sensing mode needs it (stereo_rig*, stereo depth on T0/T1)
    depth: Path | None = None        # float32 m, left optical frame; set by the DepthSource, not the rig
    depth_source: str | None = None  # mono | stereo_learned | stereo_zed | gt

@dataclass(frozen=True)
class Candidate:
    pose: Pose
    pool_id: str | None = None

@dataclass(frozen=True)
class Box:  center: np.ndarray; size: np.ndarray; yaw: float = 0.0   # in map

@dataclass(frozen=True)
class Scene:
    name: str
    roi: Box; workspace: Box; no_fly: tuple[Box, ...]
    standoff: tuple[float, float]; altitude: tuple[float, float]
    gt_mesh: Path | None           # None on real scenes without a reference
```

## 3. Component protocols

Selected by name from config through a registry (`config.py`: `@register("scorer", "combo")`).

```python
class Rig(Protocol):
    caps: RigCaps                  # continuous: bool, has_gt: bool, pool: list[Candidate] | None,
                                   # mount_pitch_rad: float, speed_mps: float,
                                   # stereo: bool, baseline_m: float | None, sensor_depth: bool (ZED SDK topic)
    def start(self) -> None: ...
    def pose(self) -> Pose: ...
    def capture_at(self, target: Pose) -> Frame: ...      # move, settle, grab; raises RigError
    def move_to(self, target: Pose) -> None: ...          # move and reach it, no image (transit legs around the object); raises RigError
    def fly_path(self, path: list[Pose], step_m: float, step_yaw: float,
                 on_frame: Callable[[Frame], None]) -> None: ...  # rooms (D12): fly camera poses without stopping, keyframe
                                   # every step_m / step_yaw of camera motion; raises RigError (no_image, timeout, aborted)
    map_shift: np.ndarray          # optional (mavros): measured minus nominal world_to_map; the loop moves the scene by it
    def finish(self) -> None: ...

class Sampler(Protocol):
    def sample(self, scene: Scene, recon: "ReconState", caps: RigCaps) -> list[Candidate]: ...

class Constraint(Protocol):
    def feasible(self, cands: list[Candidate], current: Pose, scene: Scene) -> np.ndarray: ...  # bool mask

class Scorer(Protocol):
    uses_gt: bool                  # True → result is an oracle/upper bound, flagged in run.yaml
    def score(self, cands: list[Candidate], recon: "ReconState") -> np.ndarray: ...  # float, ≥ 0

class DepthSource(Protocol):     # selected by sensing.plan_depth (+ tier); architecture.md §2a
    name: str                      # mono | mono_metric_noanchor | mono_stereo_anchor | stereo_learned | stereo_zed | gt
    uses_gt: bool
    def depth(self, frame: Frame, recon: "ReconState") -> tuple[np.ndarray, np.ndarray]: ...
                                   # (H, W) metres, (H, W) confidence 0..1; NaN = no depth

class Stop(Protocol):
    def done(self, recon: "ReconState", budget: "Budget") -> bool: ...

class Densifier(Protocol):
    def densify(self, run_dir: Path, sfm_dir: Path, out_dir: Path) -> Path: ...  # returns mesh/cloud .ply
```

`ReconState` (concrete class, not a protocol):

```python
class ReconState:
    def add(self, frame: Frame) -> None
    @property registered -> list[int]                 # frame idx registered in the model
    @property points -> np.ndarray                     # (N, 3) in map (after Sim3 alignment)
    @property point_stats -> dict[str, np.ndarray]     # track_len, tri_angle_deg, reproj_err, observing frame idx
    def cam_pose(self, idx: int) -> Pose | None        # SfM pose in map
    def project(self, pose: Pose, K: Intrinsics) -> np.ndarray   # visibility of points from a candidate
    def snapshot(self, out_dir: Path) -> None          # COLMAP binary model
```

Errors: rigs raise `RigError(kind=...)` with kinds `unreachable | timeout | no_image | aborted`.
The loop logs the error into `steps.jsonl`, marks the candidate infeasible for the rest of the
session and continues. `aborted` (RC loss, operator) ends the session cleanly.

## 4. ROS 2 interface (T2/T3: `acquisition/rig/mavros.py`)

> Proposed replacement for §4 and §5: [acquisition/ros-pipeline.md](acquisition/ros-pipeline.md) ([D09](decisions.md#d09--ros-2-pipeline-ros-at-the-edges-one-goto-action--one-snapshot-service-2026-10-10-proposed)). Until it is accepted, this section is the contract.

A strict subset of the bisg vehicle interface contract (`bisg_isaac/docs/interface-contract.md`),
for drone `n` (default 1), namespace `/drone_<n>`:

| Direction | Name | Type | Use |
|---|---|---|---|
| sub | `mavros/state` | `mavros_msgs/State` | connected / armed / mode |
| sub | `mavros/local_position/pose` | `geometry_msgs/PoseStamped` | vehicle pose in `map` → `Frame.pose` (∘ mount) |
| sub | `zed/zed_node/left/color/rect/image` | `sensor_msgs/Image` | `Frame.image` (every mode) |
| sub | `zed/zed_node/left/color/rect/camera_info` | `sensor_msgs/CameraInfo` | `Frame.K` (never hard-code K) |
| sub (stereo_rig*) | `zed/zed_node/right/color/rect/image` + `right/.../camera_info` | `Image`, `CameraInfo` | `Frame.right_image`, baseline `-P[0,3]/P[0,0]` |
| sub (plan_depth=stereo) | `zed/zed_node/depth/depth_registered` | `Image` 32FC1 m | `stereo_zed` depth source |
| sub (`rig.save_depth`, room scenes) | `zed/zed_node/depth/depth_registered` | `Image` 32FC1 m | recorded only: `<run>/depth/<idx>.npy` + `Frame.depth_file` (`depth_source: zed`), matched to the left image by stamp; never a planner input |
| sub | `tf_static` | | `T_base_cam` (base_link → zed_left_camera_optical_frame) |
| sub (sim, eval only) | `state/pose` | `geometry_msgs/PoseStamped` | Pegasus ground truth → `Frame.gt_pose` |
| pub | `mavros/setpoint_position/local` | `geometry_msgs/PoseStamped` | 20 Hz while OFFBOARD |
| srv | `mavros/cmd/arming`, `mavros/set_mode` | | arm, OFFBOARD |

**Flight recording** (`rig.bag.enabled`, [D11](decisions.md#d11--room-scenes-the-whole-room-is-the-reconstruction-target-2026-10-17-accepted)): `MavrosRig.start()` launches `ros2 bag record -s mcap` into
`<run>/rosbag/` and stops it in `finish()`. It records `rig.bag.topics` (relative to the namespace unless absolute):
`zed/zed_node/left/color/rect/image/compressed` (JPEG, continuous), the left `camera_info`, `mavros/local_position/pose`,
`mavros/state`, `mavros/setpoint_position/local`, `state/pose` (sim GT), `/tf`, `/tf_static`, `/clock`. The recorder is a
separate process for later replay; nothing it records is a planner input, so it is outside the whitelist below.

**Moves** (`rig.cruise_mps`): the streamed setpoint advances along the straight segment to the target at most this fast (a
carrot), so a long room hop is flown at VIO-safe speed instead of PX4's cruise speed.

**Topic whitelist per sensing mode** ([D07](decisions.md#d07--sensing-mode-is-an-experiment-axis-monocular-method-stereo-comparison-2026-10-08-accepted), checked by a unit test): the rig subscribes to the
rows marked "every mode", plus the stereo rows only when `sensing.recon_input` / `sensing.plan_depth`
asks for them. So in `mono` the right image and depth are not subscribed at all. Never subscribed in any
mode: `point_cloud/*`, `disparity/*`, `mapping/*`, `zed_node/odom`. The `zed_mapping` baseline is a
separate script that records `mapping/fused_cloud`, not a `MavrosRig` mode.

Image pairing: in stereo modes left, right and depth must have the **same stamp** (the wrapper
publishes them from one grab). The rig waits for a matching triple after settle.

`capture_at` sequence: stream the setpoint → wait until the position error is below `tol_pos` (0.10 m),
yaw error below `tol_yaw` (3°) and speed below 0.05 m/s for `settle_s` (1.0 s) → take the **first image
stamped after settle** → pose = `local_position/pose` interpolated at the image stamp ∘ `T_base_cam`.
Timeout `move_timeout_s` (60 s sim time) → `RigError(timeout)`. QoS: sensor data for images,
matching MAVROS for state. `use_sim_time:=true` in sim.

The bisg contract names `bisg_vehicle/offboard_controller` as the setpoint producer, but that package
is not built yet. Until it is, `MavrosRig` streams setpoints itself. Only one setpoint producer may
run per drone. When bisg ships a `vehicle/cmd` goto, `MavrosRig` switches to it ([decisions.md](decisions.md) [D01](decisions.md#d01--reuse-bisg_isaac-as-the-platform-through-its-interface-contract-only-2026-10-08-accepted)).

## 5. T1 render server (`sim/render_server.py` ↔ `acquisition/rig/isaac_render.py`)

Built 2026-10-31 (batch + serve, no `--zed-depth` yet): `scripts/render_server.sh serve|batch <scene>` runs it in bisg's
`sim-headless` service (stop the flight sim first); `kinetix run --rig isaac` is the serve client. Settle = 10 rendered frames per
view (60 for a session's first: textures stream in, and at 4 the denoiser left the first frame grainy and dark). The lighting is
the scene's bisg locator, the map frame its `sim.world_to_map` (exact: no EKF2). ~0.15-0.3 s per view.

Runs inside `bisg/sim:6.0.0` with a Kinetix scene USD. No drone, no PX4: a free camera with the
ZED Mini intrinsics from `pool.yaml` / config.

- **batch mode** (`--views views.jsonl --out <pool_dir>`): renders left RGB, **right RGB** (left pose ∘
  `[baseline, 0, 0]` in the optical frame) and GT depth (+ optional instance mask) for every pose, then writes a pool ([data-format.md §2](data-format.md#2-view-pool--poolsscenepool)). This is
  the first deliverable (Phase 1).
  With `--zed-depth` ([D10](decisions.md#d10--pools-carry-real-zed-sdk-depth-rendered-through-the-twin-2026-10-10-proposed)) the camera is bisg's kinematic ZED_M twin streamed to the real `zed_wrapper`, as in bisg's
  `sim/tools/zed_pool_probe.py`. Per view it also stores the SDK `depth/depth_registered` + `confidence/confidence_map`, taking the
  first pair stamped ≥ **0.6 s** after the teleport (measured worst settle 0.54 s, 2 stale frames). It reads every Isaac annotator only after
  ≥ 3 rendered frames, because the ground truth itself lagged at frame 2. One wrapper per sim run (bisg B18), so a pool is one session.
- **serve mode** (Phase 4): request/response over ROS 2 under `/kinetix/render/`:
  - `goal` `geometry_msgs/PoseStamped` (frame `map`, `T_map_cam`, header.stamp = request id)
  - `image` `sensor_msgs/Image`, `camera_info`, `depth` (`32FC1`, m): reply stamped with the request id
  - Renders `settle_frames` (default 3) after the teleport before replying, so RTX accumulation and
    auto-exposure have settled.

## 6. CLI (`kinetix`, via `uv run kinetix ...`)

```
kinetix pool make  --scene S [--out DIR] [--views-only] [key=value ...]   # ring-stack views.jsonl → T1 batch render (built)
kinetix run   --scene S --method M --rig dry|pool|isaac|mavros [--pool DIR] --seed K [--strict] [key=value ...]  → data/<id>/ (built)
              [--config extra.yaml ...] [--explore] [--out DIR]      # extra config layers (repeatable); room: explore first; data root
kinetix check data/<id> [data/<id> ...]                                 → ok/FAIL per run, exit 1 on a problem (built, kinetix/checks.py)
kinetix sfm   data/<id> [--pose-source sfm|prior] [--pairing ...]      → data/<id>/sfm/ (built)
kinetix eval  data/<id> [--scene S]                                    → data/<id>/sfm/eval.json (built, sparse points)
kinetix bench --matrix config/bench/<name>.yaml [--jobs N] [--out DIR]  → $KINETIX_DATA/bench/<name>/report.md (built)
kinetix bench --report DIR [DIR ...] [--out DIR]                       → report.md over several benches (tier comparison)
kinetix run   ... --sensing mono|stereo_plan|...                       (planned, Phase 3)
kinetix depth-study --scene S --sources stereo_learned,mono,gt [--zed]  (planned)
kinetix eval  data/<id> --densify gsplat|colmap_mvs                    → data/<id>/<method>/metrics.json (planned)
```

Exit code 0 = success; non-zero on any failed step, so the CLI is scriptable from tests and bench. The environment check is
`uv run python scripts/check_env.py` (not a `kinetix` subcommand).
