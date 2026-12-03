# Graph Report - kinetix  (2026-12-03)

## Corpus Check
- 136 files · ~152,416 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1300 nodes · 2937 edges · 105 communities (79 shown, 26 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 250 edges (avg confidence: 0.92)
- Token cost: 545,040 input · 0 output

## Community Hubs (Navigation)
- SfM and Bench Harness
- Novelty Search and N@q
- CLI and Run Checks
- Config and Session Loop
- NBV Bench and Explore
- Coverage Model
- Pools, Tiers and Boundaries
- Benchmark Reports and Q Sensitivity
- Room Tour Planner
- Room Fit
- Exploration Planner
- Explore Tests
- Metrics and Scene Build
- Occupancy Map
- Rig Adapters and Drift
- Geometry and Scorers
- MAVROS Rig
- Render Server
- NBV Loop
- Candidate Scorers
- Core Types and Validation
- Rig Path Flight
- Occlusion and Explore Tests
- Rig Liveness Tests
- Scene and Bench Configs
- Run Logging
- Depth Map Drift Registration
- Benchmark Matrix Runner
- Evaluation Protocol and Validation Benches
- Room Planner Tests
- Surface Coverage Routing
- Benchmark Paper and Publication Plan
- Reconstruction Metrics
- Scenes and Digital Twin Setup
- Docs Index, Roadmap and Architecture
- Glossary and Method Stages
- Run Comparison Reports
- Grid and Ring Samplers
- Proxy Validation (V3)
- Acquisition Log and Todo
- Environment Check
- Tour Bench
- Research Questions and Roadmap Decisions
- Literature Update December 2026
- Box Geometry Tests
- Depth and Snapshot Streams
- Project Docs Hub
- Tiers and Component Protocols
- Densify and Offline Pipeline
- Room Scan Script
- Room Config and Tour Method
- Box Constraints
- Isaac Render Rig
- Pool Rig
- Flight Gates and Exploration Safety
- Object Scene Baselines
- Rig Errors and Stuck Rig
- Reconstruction Method Contract
- ROS Rig Interfaces
- Monocular Depth Anchoring
- Paper Contributions and Tiers
- Registration Contribution
- Viewpoint Reach and Distance
- Unknown Room Exploration
- Room Decisions D11 to D13
- Baselines and View Pools
- Shared Acquisition Settings
- COLMAP MVS Densification
- Paper Split and Venues
- Benchmark and Sim2Real Notes
- Room and Object Scope
- Explore Pass Settings
- MAVROS Rig
- Dry Rig Motion
- Stop-and-Shoot and Hardware Bench
- Foundation Depth Notes
- Room Photogrammetry Review
- Kinetix README
- Data Prune Workflow
- Platform Reuse Decision
- SfM-Guided Depth References
- View Planning Novelty Notes
- Render Server Script
- ._depth_for()
- .move_to()
- Runtime Placement
- Export to COLMAP / nerfstudio
- Geometry Metrics (Chamfer, F-score@tau, 
- ZED Depth Study
- Post-checkout Hook
- Post-merge Hook
- Pre-push Hook
- Validation Architecture V0-V8
- Debug aids: kinetix check, run --strict,
- S7 real flight (G4, needs bisg Phase 5)
- YAML config layering stored verbatim per
- Shared data sync via GitHub release and 
- kinetix namespace

## God Nodes (most connected - your core abstractions)
1. `Pose` - 74 edges
2. `Intrinsics` - 65 edges
3. `CoverageState` - 60 edges
4. `load_scene()` - 49 edges
5. `MavrosRig` - 43 edges
6. `Scene` - 43 edges
7. `load_config()` - 41 edges
8. `Box` - 38 edges
9. `RunLog` - 36 edges
10. `Frame` - 35 edges

## Surprising Connections (you probably didn't know these)
- `Isaac rig (T1, render server)` --references--> `IsaacRenderRig`  [INFERRED]
  config/bench/tiers_t1.yaml → acquisition/rig/isaac_render.py
- `Indoor feasibility constraints (workspace, no-fly, standoff, straight segment)` --references--> `BoxConstraints`  [INFERRED]
  docs/acquisition/architecture.md → acquisition/planner/constraints.py
- `Fair comparison rules (same frames, no GT input, same alignment, report failures)` --semantically_similar_to--> `Offline reconstruction pipeline identical for every method`  [INFERRED] [semantically similar]
  reconstruction/README.md → docs/reconstruction/pipeline.md
- `OccupancyMap depthmap and roomfit` --references--> `OccupancyMap`  [EXTRACTED]
  docs/acquisition/architecture.md → acquisition/mapping/depthmap.py
- `Method surface_normal (explore_exploit baseline)` --references--> `run_surface()`  [INFERRED]
  docs/acquisition/architecture.md → acquisition/planner/surface.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Office object scan scenes** — sim_scenes_office_buddha, sim_scenes_office_world [EXTRACTED 1.00]
- **Room capture: explore, fit, tour, offline SfM** — docs_acquisition_architecture_explore_then_tour, docs_acquisition_architecture_occupancy_map, docs_acquisition_architecture_tour_method, docs_reconstruction_pipeline_sfm [EXTRACTED 1.00]
- **Benchmark matrices sharing evaluation.yaml and office_buddha** — config_bench_baselines, config_bench_dense, config_bench_oracle, config_bench_tiers_t1, config_bench_evaluation [EXTRACTED 1.00]
- **ROS 2 edge design: RosRig, goto action, snapshot service, lazy subscription** — docs_acquisition_ros_pipeline_ros_rig, docs_acquisition_ros_pipeline_goto_action, docs_acquisition_ros_pipeline_snapshot_service, docs_acquisition_ros_pipeline_lazy_snapshot [EXTRACTED 1.00]
- **Unknown room pipeline: depth map, room fit, frontier exploration, guards** — docs_decisions_live_depth_map, docs_decisions_room_fit, docs_decisions_frontier_exploration, docs_decisions_exploration_guards [EXTRACTED 1.00]
- **Flight gate validation levels** — docs_methodology_flight_gate, docs_methodology_v4, docs_methodology_v5, docs_methodology_v7, docs_methodology_v8 [EXTRACTED 1.00]
- **Acquisition/reconstruction boundary through the run directory** — docs_readme_two_areas, docs_architecture_dependency_rule, docs_data_format_run_directory, docs_development_area_ownership, docs_methodology_information_boundary [INFERRED 0.85]
- **Registration, Sensing, Method and Transfer Contributions** — docs_paper_research_questions_registration_contribution, docs_paper_research_questions_sensing_contribution, docs_paper_research_questions_method_contribution, docs_paper_research_questions_transfer_contribution [EXTRACTED 1.00]
- **N@q Evaluation Pipeline** — docs_paper_benchmark_view_pools, docs_paper_benchmark_dense_reference, docs_paper_benchmark_nq_metric, docs_paper_benchmark_geometry_metrics, docs_paper_benchmark_eval_valid_guard [EXTRACTED 1.00]
- **Prior Art Bracketing SfM-Anchored Depth** — docs_paper_research_related_work_dou_mde_photogrammetry, docs_paper_research_related_work_vfm_recon, docs_paper_research_related_work_murre, docs_paper_research_research_notes_kinetix_literature_update_december_2026_foundation_depth_and_sensing_vi_depth, docs_paper_research_related_work_area3d [INFERRED 0.85]

## Communities (105 total, 26 thin omitted)

### Community 0 - "SfM and Bench Harness"
Cohesion: 0.06
Nodes (60): anchor(), MonoDepth, ndarray, Monocular depth for planning (methodology.md M3, sensing.plan_depth `mono` /…, (H, W) float32 at the image's size: relative inverse depth (RELATIVE) or metres…, (s, t, inliers) with 1/z ≈ s·rel[v, u] + t over the anchors (pixel u, v; depth…, Anchored metric depth (m); NaN where s·rel + t gives no positive depth below…, to_depth() (+52 more)

### Community 1 - "Novelty Search and N@q"
Cohesion: 0.05
Nodes (60): eval_valid Sanity Guard, N@q Images-to-Quality Metric, ActMVS, Missing baselines: FVS, volumetric IG, FisherRF, learned planner, Depth Anything V2, FisherRF, Four-tier realism protocol (replay, render, SITL, real flight), FrontierNet (+52 more)

### Community 2 - "CLI and Run Checks"
Cohesion: 0.06
Nodes (45): Method, Every capture method in one table (methodology.md §2): which loop runs it and…, uses_gt(), The benchmark arm reaches the run: `explore.reuse_views=false` = a traditional…, test_cli_traditional_arm_names_the_run_and_reuses_no_views(), The method table (planner/methods.py): what a run is flagged as reading, per…, test_uses_gt_by_method_and_rig(), One method table acquisition/planner/methods.py (+37 more)

### Community 3 - "Config and Session Loop"
Cohesion: 0.12
Nodes (33): run_session(), Coarse surface as patches: per `patch_m` voxel the centroid and the plane-fit…, surface_patches(), load_rig(), The Phase 2 baselines on the dry rig (fvs, volumetric_ig, orbit_rings), bench…, session(), test_fvs_spreads_the_views(), test_pool_rig_replays_a_pool() (+25 more)

### Community 4 - "NBV Bench and Explore"
Cohesion: 0.10
Nodes (37): acquisition_planner, _cands(), explore_once(), wrapped(), go(), is_frontier(), main(), make_oracle() (+29 more)

### Community 5 - "Coverage Model"
Cohesion: 0.10
Nodes (24): Planning without SfM in the loop: reconstructability rule must be calibrated to SfM, CoverageState, CoverageState: a GT-free photogrammetric coverage model over a proxy surface.…, Move the proxy surface and occluders by `d` in map (types.shifted); only before…, (mask over surface points, unit rays point->camera) for a camera at `pose`.…, Record a captured frame at its reported pose; returns the number of points it…, (cos to every stored ray, -1 where unused; cos of the closest one) for the…, Fraction of what a frame at `pose` would see that is already seen from a… (+16 more)

### Community 6 - "Pools, Tiers and Boundaries"
Cohesion: 0.07
Nodes (31): ast, Sensing modes: mono is the method, stereo presets are comparisons, SDK depth on pools through the kinematic ZED_M twin (Q6), ZED SVO recording for real-data depth study, Dependency rule (import boundaries), Module map: kinetix/, acquisition/, reconstruction/, Open questions Q1-Q6, Sensing modes: plan_depth and recon_input axes (+23 more)

### Community 7 - "Benchmark Reports and Q Sensitivity"
Cohesion: 0.12
Nodes (26): V1 q decision (methodology.md §6): how N@q reacts to q and to a shift of F_ref.…, {q: (share of cells reaching q, {method: mean N@q over its cells})}., table(), curves(), f_of(), fmt(), fmt_n(), kendall_tau() (+18 more)

### Community 8 - "Room Tour Planner"
Cohesion: 0.14
Nodes (24): Feasibility (acquisition/architecture.md §8): inside the workspace, at an…, apply_shift(), The session entry point (acquisition/architecture.md §5): picks the method's…, Model-based two-stage capture, after Liu et al. 2026 (Geo-NeRF, related_work.md…, _cost(), flight_time(), order_tour(), Tour planner (decision D12): plan the whole capture before take-off, then fly… (+16 more)

### Community 9 - "Room Fit"
Cohesion: 0.10
Nodes (27): compare(), components(), _extent(), face_coverage(), face_openings(), fit_scene(), _plane(), ndarray (+19 more)

### Community 10 - "Exploration Planner"
Cohesion: 0.12
Nodes (25): face_targets(), in_frustum(), los_clear(), next_view(), ndarray, OccupancyMap, Flight distance (m) to each point, at least the straight line; inf where the…, The point on the way to `goal` nearest to it that a straight leg from the drone… (+17 more)

### Community 11 - "Explore Tests"
Cohesion: 0.11
Nodes (22): hint_scene(), What the planner and the rig get in exploration mode: the take-off point, an…, explore(), explore_cfg(), Exploration of an unknown room (decision D13): ray-cast depth, the occupancy…, The live sim run: EKF2 drifted ~1.4 m over an 11 min exploration, the same wall…, Registration alone: a frame taken while the EKF is 0.4 m off in x, against a…, EKF2 drifts with flight time (live sim: 0.2 m by 5 min, >1 m by 10): exploring… (+14 more)

### Community 12 - "Metrics and Scene Build"
Cohesion: 0.11
Nodes (25): First object scene office_buddha; one capture per sim run, io, open3d, arr(), box(), fetch_gltf(), lights_usd(), main() (+17 more)

### Community 13 - "Occupancy Map"
Cohesion: 0.14
Nodes (11): OccupancyMap, ndarray, Free voxels with an unknown face neighbour: the edge of what the drone has seen…, Box dilation by rxy voxels in x and y, rz in z (separable)., Dilation radii in voxels. Centre-to-centre distances undercount the gap to an…, Voxels where the drone may stop: free, and no occupied or unknown voxel within…, Voxels the drone may pass through: known free and clear of occupied space.…, Integer voxel indices (n, 3) of map points and the mask of those inside the… (+3 more)

### Community 14 - "Rig Adapters and Drift"
Cohesion: 0.13
Nodes (8): Rig, DryRig, ndarray, Ray-cast depth of a box room (+ box obstacles) for the dry rig and tests: what…, (H/stride, W/stride) float32 depth; NaN beyond `max_range` (no return). `K` is…, render_depth(), Pose, Protocol

### Community 15 - "Geometry and Scorers"
Cohesion: 0.26
Nodes (17): group(), The paper's KD-tree grouping: take an ungrouped viewpoint, merge it with its k…, body_from_camera(), camera_from_body(), camera_pose(), camera_yaw(), inside(), point_box_distance() (+9 more)

### Community 16 - "MAVROS Rig"
Cohesion: 0.14
Nodes (6): MavrosRig, T_base_cam from TF (base_link -> zed_left_camera_frame_optical, bisg contract);…, `ros2 bag record` of rig.bag.topics into <run>/rosbag/ (a child process;…, map - world from the vehicle at rest (EKF2 body - Pegasus body); keeps the…, Height to fly home at. Object scenes: above the ROI keep-out. Room scenes…, Fly back over home at a safe height, land, disarm; stop the recorder.

### Community 17 - "Render Server"
Cohesion: 0.10
Nodes (18): carb, geometry_msgs_msg, isaacsim, isaacsim_core_experimental_utils_app, omni_replicator_core, omni_timeline, omni_usd, pil (+10 more)

### Community 18 - "NBV Loop"
Cohesion: 0.15
Nodes (17): depth_surface(), orbit_order(), ndarray, Stepwise next-best-view (architecture.md §4, §7): score the feasible…, Scorer gains for the feasible candidates, 0 elsewhere (a room grid has…, Index of the chosen candidate, or None when no feasible candidate has a…, Fixed-sequence baseline: one ring (closest to radius/height), in azimuth order,…, Fixed-sequence baseline over every ring: view k is on ring k mod n_rings (rings… (+9 more)

### Community 19 - "Candidate Scorers"
Cohesion: 0.17
Nodes (12): FvsScorer, make_scorer(), ndarray, RandomScorer, Scorers: score(cands, recon) -> gains >= 0 (interfaces.md §3). Selected by name…, The scorer for `method`. depth_coverage / coverage_oracle score like…, Photogrammetric coverage gain on the ROI proxy surface (recon/coverage.py). GT-…, Farthest-view sampling (the strong simple baseline of NeRF Director, Xiao et… (+4 more)

### Community 20 - "Core Types and Validation"
Cohesion: 0.14
Nodes (16): PoolRig (T0, interfaces.md §3): replays a pre-rendered view pool (data-…, V2 (methodology.md §4): repeat one cell's SfM mapping + dense scoring k times.…, importlib_util, json, os, pathlib, Dense points from an SfM model: COLMAP patch-match stereo + fusion in the CUDA…, shutil (+8 more)

### Community 21 - "Rig Path Flight"
Cohesion: 0.20
Nodes (9): on_depth(), on_img(), on_img(), settled(), Poll `cond` until true; the timeout is in sim seconds, with a wall-clock…, Stream a body setpoint and block until settled there., EKF2 says the drone moves faster than it can: the estimate has diverged (sim:…, Raise RigError(aborted) when the rig can no longer fly: the stream thread died,… (+1 more)

### Community 22 - "Occlusion and Explore Tests"
Cohesion: 0.18
Nodes (13): Live sim, second run: a 28-view exploration left the walls at 2-8 % seen and 15…, test_explore_then_tour_flies_a_tour_on_the_fitted_room(), test_explore_then_tour_matches_the_tour_on_the_scene_file_for_the_warehouse(), test_the_tour_is_not_flown_on_a_room_exploration_did_not_fit(), test_dry_tour_covers_the_warehouse_on_a_short_path(), test_room_dry_run_reaches_the_target_on_the_warehouse(), _session(), MeshOcclusion (+5 more)

### Community 23 - "Rig Liveness Tests"
Cohesion: 0.16
Nodes (17): _diverged_rig(), A dead rig must abort the session instead of timing out forever (2026-10-22…, A rig whose EKF2 position jumped `speed_jump_m` within the last half second…, A yaw step made PX4 turn at 60 deg/s and the ZED's pose lagged 4-5 deg…, A MavrosRig shell without ROS: only what _check_alive / _stream_loop touch., _rig(), test_check_alive_ok(), test_check_alive_raises() (+9 more)

### Community 24 - "Scene and Bench Configs"
Cohesion: 0.13
Nodes (17): Phase 2 baseline matrix (bench baselines), method: coverage_oracle, method: coverage_oracle_strict, method: depth_coverage, method: fvs, method: orbit, method: orbit_rings, method: random (+9 more)

### Community 25 - "Run Logging"
Cohesion: 0.19
Nodes (9): One steps.jsonl line: a chosen view has a finite gain (surface_normal's steps…, step_problems(), cmd_run(), _git(), Path, Run-directory writer (data-format.md §3): run.yaml, frames.jsonl, steps.jsonl,…, A consistency problem (kinetix/checks.py) or a warning: counted in the summary;…, RunLog (+1 more)

### Community 26 - "Depth Map Drift Registration"
Cohesion: 0.17
Nodes (9): OccupancyMap: a live voxel map of the room from depth images posed by the…, depth_points(), DriftTracker, best_around(), ndarray, DriftTracker: estimate how far the EKF2 pose has drifted by registering each…, Map-frame points (n, 3) of the valid near returns of a depth image (same…, Mean field value of `pts` shifted by each offset in T (m, 3). (+1 more)

### Community 27 - "Benchmark Matrix Runner"
Cohesion: 0.23
Nodes (15): argparse, cell_id(), cells(), flat(), Path, `kinetix bench --matrix config/bench/<name>.yaml` (paper/benchmark.md, data-…, A scene by name: $KINETIX_DATA/scenes/<name>, else kinetix/scenes/<name>.yaml;…, One session at max(budgets) + SfM + a score per budget. Never raises: an error… (+7 more)

### Community 28 - "Evaluation Protocol and Validation Benches"
Cohesion: 0.15
Nodes (16): V1 dense-scoring bench (bench dense), evaluation.yaml (shared N@q, F tolerance, statistics), F-score at 1 % of ROI diagonal, N@q: smallest n with F(n) >= q * F_ref(scene), Isaac rig (T1, render server), MeshOcclusion + k_min oracle, V4 GT-surface oracle bench (bench oracle), config/bench README (benchmark matrices) (+8 more)

### Community 29 - "Room Planner Tests"
Cohesion: 0.18
Nodes (13): frame(), Room scenes (decision D11): inside-out coverage, occlusion, matchable-angle…, test_frame_depth_file_is_recorded(), test_min_overlap_gates_views_that_cannot_register(), test_obstacle_occludes_the_wall_behind_it_but_not_its_own_face(), test_room_surface_normals_point_inward_and_floor_under_obstacle_is_dropped(), test_scene_and_coverage_shift_together(), test_triangulation_needs_a_matchable_baseline() (+5 more)

### Community 30 - "Surface Coverage Routing"
Cohesion: 0.21
Nodes (14): backproject(), ndarray, Map-frame points of a frame's depth inside the ROI box (minus a floor band),…, One level camera per patch: offset horizontally along the patch normal by…, run_surface(), blocked(), capture(), fly() (+6 more)

### Community 31 - "Benchmark Paper and Publication Plan"
Cohesion: 0.16
Nodes (14): Kinetix Benchmark Protocol, kinetix bench Harness, Contributions C1-C5, Claims We Must Not Make, Measurement-Paper Positioning, Publication Plan, Release Plan (code, pools, twins, real data), Study: Monocular vs Stereo in Kinetix (+6 more)

### Community 32 - "Reconstruction Metrics"
Cohesion: 0.23
Nodes (12): ndarray, Geometric metrics of a reconstruction against GT (paper/benchmark.md §3).…, Distance (m) from each point to the triangle mesh (V, F)., Distance (m) from each query point to its nearest neighbour in `points`., accuracy = mean recon -> GT mesh, completeness = mean GT observable points ->…, score(), to_mesh(), to_points() (+4 more)

### Community 33 - "Scenes and Digital Twin Setup"
Cohesion: 0.18
Nodes (13): kinetix docker compose service, Indoor feasibility constraints (workspace, no-fly, standoff, straight segment), bisg_isaac digital twin (Isaac Sim 6.0 + Pegasus + PX4 + MAVROS), map frame / world_to_map transform (ENU, EKF2 origin at spawn), Scene ROI / workspace / no_fly / altitude / standoff schema, simple_room_blocks scene, warehouse_room scene (kind: room), Warehouse world (Isaac Simple_Warehouse) (+5 more)

### Community 34 - "Docs Index, Roadmap and Architecture"
Cohesion: 0.22
Nodes (11): Kinetix architecture, Closed NBV capture loop, Original pitch: adaptive dynamic photogrammetry (superseded), Active vision framework with Next Best View, Original 28-week work plan (superseded), Data formats, Development (setup, testing, debugging, working together), Host setup (uv venv, .env, pre-sim checks) (+3 more)

### Community 35 - "Glossary and Method Stages"
Cohesion: 0.15
Nodes (13): Glossary of project labels and field terms, Former labels (ADR-Kxx, K-A..D, K0-K6), Component protocols (Sampler, Constraint, Scorer, DepthSource, Stop, Densifier), Core types (Pose, Intrinsics, Frame, Candidate, Box, Scene), ReconState (online SfM state, not built), Registration constraint (shared admissibility rule), SfM-anchored monocular depth (C1, Depth Anything V2), Method stages M0-M9 (+5 more)

### Community 36 - "Run Comparison Reports"
Cohesion: 0.27
Nodes (10): config_diff(), _flat(), _get(), load_run(), main(), Path, Compare flights by their SfM result: which acquisition setting gave the better…, _run() (+2 more)

### Community 37 - "Grid and Ring Samplers"
Cohesion: 0.27
Nodes (7): GridSampler, Candidate camera poses, 4-DoF (x, y, z, yaw) with the mount's fixed pitch…, Cameras on horizontal rings of radius r (from the ROI's vertical axis) at map…, ring_stack(), RingSampler, test_orbit_rings_prefixes_are_spread(), RigCaps

### Community 38 - "Proxy Validation (V3)"
Cohesion: 0.24
Nodes (10): test_gt_surface_thins_and_requires_the_npz(), main(), Path, V3 proxy validity (methodology.md §4): does the coverage a planner optimises…, {N: (coverage, min overlap of frames 2..N with what came before)} at GT poses., replay(), spearman(), validate() (+2 more)

### Community 39 - "Acquisition Log and Todo"
Cohesion: 0.18
Nodes (12): kinetix-step skill (one todo item per run), Fix the pass criterion before working, acquisition/log.md (dated lab notebook), Docs consolidation, label renaming and links (2026-12-02/03), Literature update December 2026: four contributions and N@q still open, V2 reproducibility: repeat noise ~0.006 F (pass), acquisition/todo.md (checklist), Acquisition goal: fewest images for a good reconstruction, and what needs depth (+4 more)

### Community 41 - "Tour Bench"
Cohesion: 0.35
Nodes (10): geometry(), intrinsics(), main(), plan_and_fly(), Path, Tour benchmark: what a planning knob costs in flight and what it buys in…, Viewing geometry of `poses` on the true surface of `scene` (see the module doc)., One dry-rig tour of the Warehouse with `coverage.depth_range_m` capped at… (+2 more)

### Community 42 - "Research Questions and Roadmap Decisions"
Cohesion: 0.22
Nodes (11): Open decisions for both areas (D14, paper split, scope, D09/D10), Claims C1-C5 as pitched (revised 2026-10-08), D08 Position as measurement paper; stronger baselines, D14 Four research questions; N@q becomes a metric (proposed), Occlusion-aware k_min coverage, V4 oracle upper bound (failing), V4 diagnosis: missing self-occlusion, pair saturation, registration, RQ1 Registration: predicted gain surviving SfM registration (+3 more)

### Community 43 - "Literature Update December 2026"
Cohesion: 0.20
Nodes (11): AGE-Capture [78], Grech et al. UAV Photogrammetry Viewpoint Planning [67], Kudela Review of UAV Trajectory and Camera Optimization [81], PerturbGS [71], Related Work and References, Narrowed Novelty Wording for All Contributions, Kinetix Literature Update December 2026, Room Photogrammetry Scoping Review (+3 more)

### Community 44 - "Box Geometry Tests"
Cohesion: 0.22
Nodes (7): The scene's room, workspace, obstacles and altitude band moved by d (a drift…, translated(), Real ZED depth is valid almost everywhere (14400/14400 rays in the sim). A…, test_render_depth_hits_the_wall_and_the_crate_first(), test_returns_beyond_the_range_carve_air_and_mark_no_wall(), Box, ndarray

### Community 45 - "Depth and Snapshot Streams"
Cohesion: 0.22
Nodes (8): on_frame(), writer(), ndarray, Path, Advance the streamed position towards `target` by at most cruise_mps x elapsed…, <run>/depth/<idx>.npy: float32 metres along the optical z, registered to the…, sensor_msgs/Image (bgra8 | bgr8 | rgba8 | rgb8) -> HxWx3 uint8 BGR, without…, to_bgr()

### Community 46 - "Project Docs Hub"
Cohesion: 0.20
Nodes (9): Large data in KINETIX_DATA outside the repo, Dependency rule: areas never import each other; kinetix/ imports neither, Build phase by phase (Phases 0-6), no widened scope, Pose convention T_map_cam (ENU map, OpenCV optical), Why ROS 2: alternatives rejected (MAVSDK, pyzed, Dora, Zenoh), ROS at the edges principle, Decision records D01-D14, Interfaces (protocols, CLI, ROS topics, frames) (+1 more)

### Community 47 - "Tiers and Component Protocols"
Cohesion: 0.20
Nodes (10): Baselines are configurations of the same loop, combo scorer (Kinetix method, C1), depth_frontier scorer, Sim3 alignment of SfM to rig poses (metric map frame), pose_source ablation axis (sfm, prior, gt), ReconState online reconstruction (pycolmap), Session loop run_session, sfm_uncertainty scorer (+2 more)

### Community 48 - "Densify and Offline Pipeline"
Cohesion: 0.20
Nodes (9): Explore-view bundle adjustment bug (low-point cameras thrown off), Pose + ZED depth saved per keyframe, Dense reconstruction for real completeness figure, Depth-aided reconstruction (ZED depth fusion / DN-Splatter), One metrics.json schema for every method, SfM bundle adjustment moves low-point cameras far from prior, Warehouse ground-truth mesh from bisg USD, Evaluation metrics and eval_valid guard against observable GT (+1 more)

### Community 49 - "Room Scan Script"
Cohesion: 0.53
Nodes (9): check(), die(), fly(), kx(), latest_run(), say(), sfm(), room_scan.sh script (+1 more)

### Community 50 - "Room Config and Tour Method"
Cohesion: 0.31
Nodes (9): Dense overlap experiment (0.25 m / 4 deg keyframes), Fine grid experiment (1.5 m spacing, 0.7 m layers), Sparse keyframes experiment (0.6 m / 9 deg), acquisition/config README (kinetix run settings), Config merge order: common < object|room < --config < key=value, room.yaml (kind: room scenes, D11), GridSampler (grid viewpoint candidates), Matchability model (match_max_deg, min_shared) (+1 more)

### Community 51 - "Box Constraints"
Cohesion: 0.25
Nodes (7): BoxConstraints, ndarray, grid_poses(), Positions on an xy grid with `spacing` m, centred in the workspace box, at the…, test_auto_grid_heights_fill_the_altitude_band(), test_grid_candidates_fill_the_workspace_and_room_constraints_skip_the_roi_shell(), test_grid_heights_outside_the_workspace_are_clipped_not_dropped()

### Community 53 - "Pool Rig"
Cohesion: 0.22
Nodes (3): _link(), PoolRig, Path

### Community 54 - "Flight Gates and Exploration Safety"
Cohesion: 0.22
Nodes (9): Step gates (step order, flight gate, scene gate, parked), Testbed cut to one scene (office_buddha), Validation to the flight gate: V3 coverage passes, overlap and V4 fail, S5 scale-up to 8-10 scenes, S6 transfer in sim (G3): V7, V8, flight gate, T2, EKF2 / sim ZED VIO drift failure mode, Exploration safety guards (stall/speed abort, time limit, tour gate), Flight gate before PX4/ROS (+1 more)

### Community 55 - "Object Scene Baselines"
Cohesion: 0.25
Nodes (8): object.yaml (kind: object scenes), depth_coverage depth_surface planning, NBV utility (gain - travel - yaw cost), orbit baseline, Ring-stack NBV candidates, surface_normal baseline (Liu et al. 2026), volumetric_ig baseline (occupancy map), Liu et al. 2026 (surface-normal NBV)

### Community 56 - "Rig Errors and Stuck Rig"
Cohesion: 0.29
Nodes (5): Every move times out, like a rig whose clock froze., _StuckRig, kind: unreachable | timeout | no_image | aborted (interfaces.md §3)., RigError, RuntimeError

### Community 57 - "Reconstruction Method Contract"
Cohesion: 0.25
Nodes (8): Areas meet only at the run directory and kinetix/, reconstruction/README.md (reconstruction and evaluation), Overlapping chunks merged by Sim3 on shared frames, Fair comparison rules (same frames, no GT input, same alignment, report failures), Planned feed-forward methods: Depth Anything 3, VGGT, Pi3, Method contract: run(run_dir) writes points, cameras.json, metrics.json in map frame, Run directory inputs (run.yaml, frames.jsonl, frames, depth), sfm.py pipeline: SIFT, video/covis pairing, rig check, prior poses

### Community 58 - "ROS Rig Interfaces"
Cohesion: 0.25
Nodes (8): Bandwidth budget of ZED streams, Executors and callback groups design, ZED depth confidence map for stereo_zed, kinetix/goto action (Goto.action), Lazy snapshot subscription, RosRig unified client for T1-T3, kinetix/snapshot service (Snapshot.srv), Zero-copy upgrade path (rclcpp intra-process in ZED container)

### Community 59 - "Monocular Depth Anchoring"
Cohesion: 0.29
Nodes (8): Depth Anchoring Ablation (decisive for C1), Method Contribution: SfM-Anchored Monocular Planner (RQ3), Depth Anything V2 [51], Jetson AGX Orin Depth Benchmark [77], Next Best Sense [38], Depth Model Drop-ins for Anchoring (MoGe-2, UniDepthV2, DA3), Monocular Depth-Edge Flying Points, VI-Depth Scale and Shift Alignment to Sparse VIO

### Community 60 - "Paper Contributions and Tiers"
Cohesion: 0.25
Nodes (8): Realism Tiers T0-T3, H1: Stereo Depth Helps Planning More Than Accuracy, What must an NBV planner know to choose photogrammetry images, Sensing Contribution (RQ2), Transfer Contribution (RQ4), Kadian et al. Sim2Real Predictivity [55], Rank Agreement Metrics (Kendall, Spearman, SRCC, MMRV), SIMPLER Mean Maximum Rank Violation

### Community 61 - "Registration Contribution"
Cohesion: 0.29
Nodes (8): Coverage Oracle Loses to Simple Baselines (V4), Registration Contribution (RQ1), Co-VGGT Co-visibility Prediction [73], COLMAP Structure-from-Motion Revisited [1], Wang et al. NBV Problem for SfM with RL [68], FLAF Feature-Constrained Active View Planning, MP-SfM (CVPR 2025), Pre-Capture COLMAP Registration Predictor

### Community 62 - "Viewpoint Reach and Distance"
Cohesion: 0.33
Nodes (7): Closer views experiment (range_factor 1.5), ndarray, Indices of a greedy covering set: repeatedly take the feasible candidate with…, Per-point far limit for `plan` (a CoverageState): `factor` x the closest…, reach_range(), select_viewpoints(), Viewing distance vs flight cost study (range_factor)

### Community 63 - "Unknown Room Exploration"
Cohesion: 0.29
Nodes (7): Unknown rooms: explore then tour (D13), OccupancyMap depthmap and roomfit, Room capture method tour (D11/D12), Explore flights: EKF2 drift, false obstacles, unseen end walls, Tour flown 2026-10-18: 2.0 min, 403 keyframes, ATE 8.2 cm, Sim ZED depth reads long up to 10 m, short beyond; false boxes on plain panels, Room track (parked)

### Community 64 - "Room Decisions D11 to D13"
Cohesion: 0.29
Nodes (7): Scene kinds: object (outside-in) vs room (inside-out), Scene folder (scene.yaml, usd, gt_mesh, bisg.yaml), D11 Room scenes: whole room is reconstruction target, D12 Rooms: pre-planned tour, continuous flight, rig-pose triangulation, D13 Unknown rooms: explore with ZED depth, fit room, then tour, Live voxel log-odds depth map at rig pose, MCAP flight recording

### Community 65 - "Baselines and View Pools"
Cohesion: 0.29
Nodes (7): Baseline Method Set (orbit_3ring, fvs, volumetric_ig, coverage_oracle), Dense Reference F_ref, View Pools (rings:4x60, tammes:128), FisherRF [48], MA-SCVP Learned View Planner [47], ObjView-Bench [46], Runnable T0 Pool Baselines (ObjView harness, PUN, AREA3D adapters)

### Community 66 - "Shared Acquisition Settings"
Cohesion: 0.47
Nodes (6): common.yaml (shared acquisition settings), Camera model (ZED Mini 720p), Coverage model (GT-free ROI proxy), Planner defaults (timeouts, ROI clearance), Rig settings (mavros/dry rig, cruise, tolerances), Slow tour experiment (0.5 m/s, 30 deg/s)

### Community 67 - "COLMAP MVS Densification"
Cohesion: 0.40
Nodes (6): COLMAP patch-match MVS densification, COLMAP MVS bench preset 640 px photometric (F 0.895 vs 0.916 default), colmap_mvs(), ndarray, Path, COLMAP's defaults except `max_image_size`; bench presets trade them for speed…

### Community 68 - "Paper Split and Venues"
Cohesion: 0.33
Nodes (6): Timeline Gates G1-G5, Venue Plan (RA-L P1, optional P0/P2/P3), Sensing Axes plan_depth and recon_input, Sensing Presets (mono, mono_noprior, stereo_plan, stereo_full, oracle_depth), Two-Paper Split: Planning (A) and Reconstruction (B), Recommendation B: Objects Now, Rooms Later

### Community 69 - "Benchmark and Sim2Real Notes"
Cohesion: 0.33
Nodes (6): Active View Selector (MASt3R-SfM) [80], BENBV-Net [76], Verma et al. Real-to-Sim Reconstruction Effects [82], Wang, Alsadik, Nex UAV View Planning with Metashape [79], GenNBV (CVPR 2024), Notes: Benchmarks, Metrics and Sim-to-Real Ranking

### Community 70 - "Room and Object Scope"
Cohesion: 0.40
Nodes (6): Five Open Room Gaps, Recommended Room Problem Statement, Doppelgangers++ (CVPR 2025), Object Scope (active plan), Research Scope: Objects and Rooms, Room Scope (parked candidate R-1 to R-5)

### Community 71 - "Explore Pass Settings"
Cohesion: 0.40
Nodes (5): Traditional baseline arm (explore reuse_views false), explore.register: depth-to-map drift registration, explore pass for an unknown room (D13), explore.face_weight: view score for the fitted room's unseen faces, explore.fit: room box and obstacle fitting parameters

### Community 72 - "MAVROS Rig"
Cohesion: 0.40
Nodes (4): MavrosRig (T2 sim flight / T3 real): flies the camera to each target through…, collections, signal, threading

### Community 74 - "Stop-and-Shoot and Hardware Bench"
Cohesion: 0.50
Nodes (4): D06 Stop-and-shoot capture in v1, T3 hardware bench checklist, capture_at sequence (setpoint, settle, stamped image), Phase 6 real drone + paper

### Community 75 - "Foundation Depth Notes"
Cohesion: 0.50
Nodes (4): AREA3D (CVPR 2026) [66], FrontierNet [39], VFM-Recon [75], Notes: Foundation Depth and Sensing

### Community 76 - "Room Photogrammetry Review"
Cohesion: 0.50
Nodes (4): FC-Planner Fast Aerial Coverage, ICON Drone Indoor Reconstruction, Reconstructability Heuristics (Smith, Plan3D, Roberts, Liu), Seven Room Claims Already Taken

### Community 77 - "Kinetix README"
Cohesion: 0.50
Nodes (4): Kinetix README, kinetix CLI commands (run, check, sfm, eval, bench, pool make), Kinetix: adaptive NBV photogrammetry with a monocular drone, Status 2026-12-02: office_buddha testbed, next the SfM-registration predictor; room capture parked

### Community 78 - "Data Prune Workflow"
Cohesion: 0.67
Nodes (3): Run data release assets (data/<run>/run.yaml), data/sync.sh release sync (prune), data prune GitHub workflow

### Community 79 - "Platform Reuse Decision"
Cohesion: 0.67
Nodes (3): bisg_isaac digital twin platform, D01 Reuse bisg_isaac through its interface contract only, Kinetix: few well-chosen images, drone NBV photogrammetry

### Community 80 - "SfM-Guided Depth References"
Cohesion: 0.67
Nodes (3): Dou et al. Monocular Depth for Photogrammetry (ISPRS 2026) [74], Murre SfM-Guided Monocular Depth [40], On-the-fly Feedback SfM [3]

### Community 81 - "View Planning Novelty Notes"
Cohesion: 0.67
Nodes (3): Mauro et al. View Importance [69], Mostegel et al. MVS Confidence Prediction [2], Notes: Registration-Aware View Planning Novelty Sweep

## Ambiguous Edges - Review These
- `On-the-fly Feedback SfM [3]` → `Dou et al. Monocular Depth for Photogrammetry (ISPRS 2026) [74]`  [AMBIGUOUS]
  docs/paper/research/reports/Kinetix literature update December 2026.md · relation: conceptually_related_to

## Knowledge Gaps
- **142 isolated node(s):** `SCENES_DIR`, `render_server.sh script`, `kinetix`, `Liu et al. SIGGRAPH Asia 2022 (aerial planner)`, `MACARONS` (+137 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 473 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **26 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **What is the exact relationship between `On-the-fly Feedback SfM [3]` and `Dou et al. Monocular Depth for Photogrammetry (ISPRS 2026) [74]`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **Why does `CoverageState` connect `Coverage Model` to `Room Decisions D11 to D13`, `SfM and Bench Harness`, `CLI and Run Checks`, `Config and Session Loop`, `Proxy Validation (V3)`, `Room Tour Planner`, `Tour Bench`, `Research Questions and Roadmap Decisions`, `Explore Tests`, `Box Geometry Tests`, `Rig Adapters and Drift`, `NBV Loop`, `Occlusion and Explore Tests`, `Rig Liveness Tests`, `Room Planner Tests`?**
  _High betweenness centrality (0.210) - this node is a cross-community bridge._
- **Are the 21 inferred relationships involving `Pose` (e.g. with `OccupancyMap` and `depth_points()`) actually correct?**
  _`Pose` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Are the 15 inferred relationships involving `Intrinsics` (e.g. with `OccupancyMap` and `depth_points()`) actually correct?**
  _`Intrinsics` has 15 INFERRED edges - model-reasoned connections that need verification._
- **Are the 26 inferred relationships involving `CoverageState` (e.g. with `depth_surface()` and `run_tour()`) actually correct?**
  _`CoverageState` has 26 INFERRED edges - model-reasoned connections that need verification._
- **What connects `SCENES_DIR`, `render_server.sh script`, `kinetix` to the rest of the system?**
  _142 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `SfM and Bench Harness` be split into smaller, more focused modules?**
  _Cohesion score 0.06351236146632566 - nodes in this community are weakly interconnected._