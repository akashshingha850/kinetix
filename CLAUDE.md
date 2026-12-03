# kinetix: instructions for Claude Code

Adaptive NBV photogrammetry for indoor objects and whole rooms ([D11](docs/decisions.md#d11--room-scenes-the-whole-room-is-the-reconstruction-target-2026-10-17-accepted)/D12) with a monocular drone. Read `docs/README.md` (map) and `docs/architecture.md` first,
then `docs/acquisition/todo.md` (checklist) for what is open. When work is finished, tick it there and add the dated numbers to `docs/acquisition/log.md`.
Layout (no `src/`): `kinetix/` shared library, `acquisition/` (todo `docs/acquisition/todo.md`, log `docs/acquisition/log.md`, branch `acquisition`), `reconstruction/`
(todo `docs/reconstruction/todo.md`, branch `reconstruction`), flights in `data/<run>/`, outputs beside them in `data/<run>/<method>/`
(`docs/development.md`, Working together). The areas meet only at the run directory ([data-format.md §3](docs/data-format.md#3-run--datarun_id)) and `kinetix/`. Shared paths (`kinetix/`,
data-format/interfaces/publication-plan, deps) change by a separate PR. Tests live in each package's `tests/`.

- Build phase by phase (`docs/roadmap.md`, Phases 0–6). Do not start a later phase or widen scope unless asked.
- Paper claims are C1–C5 in `docs/paper/publication-plan.md` ([D08](docs/decisions.md#d08--position-kinetix-as-a-measurement-paper-strengthen-baselines-and-protocol-compatibility-2026-10-08-accepted)). Never call the image saving a novelty, and every "first" must survive a novelty sweep.
- APIs, ROS topics and frames are defined in `docs/interfaces.md`. Change it there first, then the code.
- Docs: each topic has one home doc; others link to it. A new doc gets a row in the `docs/README.md` map in the same commit, a new
  label goes in `docs/glossary.md`, and a decision is a new `Dxx` entry in `docs/decisions.md` (a decision changes only by a new entry that supersedes it). Logs are
  appended, never rewritten.
- The sim/flight platform is `~/bisg_isaac` ([D01](docs/decisions.md#d01--reuse-bisg_isaac-as-the-platform-through-its-interface-contract-only-2026-10-08-accepted)): use only its interface contract, never copy its code.
  A change bisg needs is made in bisg under its own CLAUDE.md rules.
- Sensing modes ([D07](docs/decisions.md#d07--sensing-mode-is-an-experiment-axis-monocular-method-stereo-comparison-2026-10-08-accepted)): `mono` is the method (left image + `camera_info` + vehicle pose). Stereo presets are
  comparisons through the same loop. Topics come from the per-mode whitelist ([interfaces.md §4](docs/interfaces.md#4-ros-2-interface-t2t3-acquisitionrigmavrospy)). Never ZED point cloud/mapping/odom.
- Dependency rule ([architecture.md §4](docs/architecture.md#4-module-map), `kinetix/tests/test_boundaries.py`): neither area imports the other, `kinetix/` imports neither
  (only `cli.py` dispatches), and `acquisition/planner/` + `mapping/` never import `rclpy` or rig adapters.
- Poses: `T_map_cam`, ENU map, OpenCV optical camera. Convert to COLMAP/OpenGL only in `kinetix.geometry`.
- Python env is `uv` (`uv run ...`). No host ROS. ROS code runs in the `kinetix` Docker image (Phase 4).
- Large data lives in `$KINETIX_DATA` (outside the repo). Only `tests/fixtures/` is in git (git-lfs).
- Before a sim run on workstation B, check `nvidia-smi` and stop `lc-chat` (vLLM) if it holds VRAM.
- Tests: `uv run pytest` (unit + t0). `-m t1` / `-m t2` need the sim (`docs/development.md`, Testing).
- Rooms (`kind: room` scenes): method `tour` + `kinetix sfm` (known-pose triangulation) is the capture path; each flight records an
  MCAP rosbag to `data/<run>/rosbag/` (git-ignored, GBs; large run files sync to the GitHub release via `data/sync.sh`). Room numbers in the docs are from the bisg Warehouse at its default lighting.
