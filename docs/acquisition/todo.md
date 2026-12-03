# Acquisition todo

**Goal.** Choose the fewest images that still give a good reconstruction, with a monocular drone, and show which part of that
choice needs depth ([research-questions.md](../paper/research-questions.md)). Acquisition owns which images are taken:
candidates, planning, rigs and flights. Reconstruction owns what is built from them.

This file is the short checklist, in goal order. [log.md](log.md) is the dated lab notebook with the
numbers and run IDs. Steps S1–S8 and their exit tests: [roadmap.md](../roadmap.md). Checks V0–V8: [methodology.md](../methodology.md).

Checked against the code, `data/` and `$KINETIX_DATA/bench` on 2026-11-05. Unit tests: 88 passed (`acquisition`, `kinetix`, `bench`; 2026-12-02).

## Where we are

| Step | What it settles | State |
|---|---|---|
| S1 frozen evaluation (G1) | can we trust the score? | 🟡 V2 green (front end too, range 0.006); G1 text aligned; N@q proposed, waiting on reconstruction; coverage AUC not built |
| S2 registration (RQ1) | do the chosen views survive SfM? | ⬜ problem diagnosed, predictor not started |
| S3 C1 components (RQ3) | do the monocular planner's parts work? | 🟡 depth anchoring first pass only |
| S4 claims on T0 (RQ2, RQ3; G2) | does the method work? | ⬜ scorers not built |
| S5 scale-up | does it hold beyond one scene? | ⬜ |
| S6 transfer in sim (RQ4; G3) | does it survive PX4 flight? | 🟡 rigs flown, sparse T0–T1 on Buddha |
| S7 real flight (RQ4; G4) | does it survive a real drone? | ⬜ needs bisg Phase 5 |
| S8 paper + release (G5) | | ⬜ |

No step has a fixed date. Gates G1–G5 mark which step a paper gate waits on ([publication-plan.md §5](../paper/publication-plan.md#5-timeline-and-gates)).

## Next up

Work this list one item at a time with `/kinetix-step` (`.claude/skills/kinetix-step/`).

1. Confirm N@q with reconstruction (S1): proposal in [methodology.md §6](../methodology.md#6-statistics), open points listed there.
2. Build the SfM registration predictor (S2). Every later number depends on it. The Registration novelty sweep runs first (literature update 2026-12).
3. Re-run `config/bench/oracle.yaml` with the predictor; V4 green (S2). The oracle stays the GT upper bound [methodology.md](../methodology.md) defines.
4. Set the default `coverage.k_min` from the oracle runs (S2).

PR #5 (`acquisition` → `main`) is open since 2026-10-30; keep it updated, the rule is at least weekly.

## Done

**Platform**
- [x] Phase 0 docs, Python env, mono-vs-stereo study, novelty search
- [x] `kinetix/` shared library, flat two-author layout, one method table (`planner/methods.py`)
- [x] Rigs for every tier: `dry`, `pool` (T0), `isaac` (T1), `mavros` (T2)
- [x] Render server, batch and serve (`sim/render_server.py`)
- [x] Debug aids: `kinetix run --strict`, `kinetix check`

**Planner and baselines**
- [x] NBV loop: candidates on rings, seed, selection with travel cost, gain-plateau stop, feasibility constraints
- [x] Methods: `orbit`, `orbit_rings`, `random`, `fvs`, `roi_coverage`, `depth_coverage`, `volumetric_ig`, `coverage_oracle`, `surface_normal`
- [x] Coverage model: self-occlusion (`MeshOcclusion`) and `k_min` views per point
- [x] First depth anchoring code: `mapping/monodepth.py` (Depth Anything V2 fitted to SfM points)

**Evaluation (built here for the bench)**
- [x] `office_buddha` scene and its 192-view ring pool; testbed cut to this one scene (2026-11-05)
- [x] `kinetix bench`, `kinetix eval`, `bench/validate.py`, `reconstruction/densify.py`
- [x] Baseline matrix, sparse and dense, on the three scenes of 2026-11-01
- [x] V0 metrics green
- [x] V1 reference quality: `F_ref` 0.86–0.93 (the decision on q is still open)
- [x] V3 coverage half: ρ 0.76 predicts completeness at `k_min` 3
- [x] V5a first pass: AbsRel 0.035 anchored vs 0.20 metric, using anchors from the final 80-view model
- [x] T0–T1 transfer on Buddha: τ 0.87, F@80 within 0.035 for 5 of 6 methods (sparse scoring)

**Flights.** None of these count as paper results: they checked the plumbing before the flight gate.
- [x] Object demo (2026-10-11) and `office_buddha` flights (2026-10-31), one capture per sim run
- [x] Room capture: method `tour`, `--explore` on an unknown room, MCAP per flight, frozen run `20261028-163032`

## To do, by step

### S1: frozen evaluation (G1)
- [ ] Decide and write down N@q relative to `F_ref`, with reconstruction (proposed in [methodology.md §6](../methodology.md#6-statistics), 2026-11-05: q = 0.9 headline). The Chair reference never reached 0.9 of its own F, and it returns in S5
- [x] V2: same cell 5 times, F within 0.01: 0.8194 ×5, range 0 (mapping + MVS from stored features, 2026-11-05)
- [x] V2 front end: repeat from the images, same cell, F within 0.01: range 0.0061 (0.8164-0.8225) over 5, though the SfM database differs per repeat (`bench/v2_repeat.py 5 --front`, 2026-12-02)
- [ ] Coverage AUC in `bench/report.py` (a [benchmark.md](../paper/benchmark.md) metric, roadmap Phase 2; not built)
- [x] Align G1 in [publication-plan.md §5](../paper/publication-plan.md#5-timeline-and-gates) with roadmap S1; the Tammes pool is S5 (2026-12-02, docs consolidation on `acquisition`)

### S2: registration
- [ ] Predictor of SfM registration to replace `coverage.min_overlap`, shared by every adaptive method (`kinetix/coverage.py`: shared path, own PR)
- [ ] V3 overlap half: ρ ≥ 0.7 (now 0.24)
- [ ] Re-run `config/bench/oracle.yaml`; V4 green: oracle ≥ every GT-free method (now 1 of 24 cells). The oracle stays as [methodology.md](../methodology.md) defines it, the GT upper bound (user, 2026-12-02, for now)
- [ ] Set the default `coverage.k_min` (2 in `common.yaml`; 3 was as good or better in the oracle runs)
- [ ] Novelty sweep for the Registration contribution before calling the result a contribution

### S3: C1 components
- [ ] `mapping/state.py`: online pycolmap ReconState. V5c: same registered set as offline SfM, centres within 1 % of D
- [ ] V5a again with the anchors an online model really has at 5–20 views, and against `mono_stereo_anchor`
- [ ] `mapping/depth/`: depth sources selected by `sensing.plan_depth`
- [ ] TSDF from anchored depth. V5b: IoU ≥ 0.7 against the map from GT depth
- [ ] V5d: planning step under 2 s at 40 frames

### S4: claims on T0 (G2)
- [ ] Scorers `sfm_uncertainty`, `depth_frontier`, `combo` (`planner/scorers/` holds no scorer files yet)
- [ ] Sensing presets `config/sensing/*.yaml`: mono, mono_noprior, stereo_plan, stereo_full, oracle_depth
- [ ] Anchoring variants and `recon.pose_source: sfm | prior | gt`
- [ ] Matrices `config/bench/ablation.yaml` and `sensing.yaml`
- [ ] Missing baselines: `grid_hemisphere`, `fisherrf`, `ma_scvp`
- [ ] Run `office_buddha` × 3 seeds, V6, **C1 go/no-go**
- [ ] `orbit` seeds are not independent at large budgets: all 3 use the same 24 views, only the order differs (view overlap 0.67 at N = 20, 1.00 at 24). Decide how V6 counts them
- [ ] Novelty sweep #1, including registration-aware NBV

### S5: scale-up
- [ ] Freeze planner weights on `office_buddha` before any new scene runs
- [ ] Check asset licences (SimReady, Objaverse++, GSO, OmniObject3D), then fix the object set
- [ ] Back to 8–10 scenes, at least 3 from GSO/Objaverse++; restore `office_monster` and `office_chair` from git
- [ ] `tammes:128` pool with reachability masks and the 10 % test split
- [ ] Pools with ZED SDK depth (`render_server.py --zed-depth`), if [D10](../decisions.md#d10--pools-carry-real-zed-sdk-depth-rendered-through-the-twin-2026-10-10-proposed) is accepted
- [ ] V1 on every new scene: F_ref ≥ 0.8, F rises over the reference prefixes, N@q reachable
- [ ] Full matrix × 5 seeds, regenerated with one command

### S6: transfer in sim (G3 for V7/V8, then T2)
- [ ] V7: T1 transfer with dense scoring on 2 scenes
- [ ] V8: pose noise on T0, up to 5 cm + 2°
- [ ] Flight gate review ([methodology.md §5](../methodology.md#5-flight-gate-before-px4--ros)) and T2 protocol fixed in advance. **No new T2 work for the object paper before this**
- [ ] T2: 4 methods × 5 seeds, one fresh sim per capture (bisg todo: yaw swings on a second flight)
- [ ] Phase 4 exit tests: 20-image session unattended, capture pose error under 0.10 m / 3°, F within 0.1 of T1
- [ ] Topic whitelist per sensing preset; `stereo_plan` on T2 with ZED SDK depth
- [ ] `zed_mapping` baseline and the ZED half of the depth study
- [ ] Freeze the method at G3: bug fixes only after that

### S7: real flight (G4, needs bisg Phase 5)
- [ ] Arrange the scanner for real-object ground truth, by G3
- [ ] Decide the ZED mount pitch (Q1)
- [ ] 3 real objects with scanned GT; runs of `orbit_rings`, `fvs`, Kinetix, `stereo_plan`

### S8: paper + release (G5)
- [ ] Every table regenerates from `kinetix bench`
- [ ] Release pools or their generators, depending on licences
- [ ] Flight video (T2 and T3)
- [ ] Novelty sweep #2 at G5, arXiv of the last 3 months
- [ ] [publication-plan.md §8](../paper/publication-plan.md#8-pre-submission-checklist) pre-submission checklist green

## Waiting on reconstruction
- [ ] Stereo-rig SfM (`recon_input: stereo_rig`): needed for `stereo_full` and the stereo baselines in S4
- [ ] Known-pose SfM sits 3–6 mm off: find it before the `pose_source` ablation in S4
- [ ] `sfm.py` moves cameras with few points far off their prior pose: every explore + tour flight (rooms)

## Decisions (both areas)
- [ ] Accept or reject [D14](../decisions.md#d14--four-research-questions-registration-loss-becomes-a-question-nq-becomes-a-metric-2026-11-02-proposed) (RQ1–RQ4, Registration–Transfer). C1–C5 stay in force until then
- [ ] Scene count before S5: the flight gate ([methodology.md §5](../methodology.md#5-flight-gate-before-px4--ros) item 1: V0–V4 on 3 scenes), V6 and the roadmap Phase 3 exit test still say 3 scenes, but the testbed is one scene until S5 and S6 runs alongside S5. Decide which wins
- [ ] Two-paper split, planning paper at IROS 2027 (deadline 2027-03-01; confirm on the IROS site)
- [ ] Research scope: objects only, objects now + a room paper later (recommended), rooms only, or both in one paper. Options and
  candidate room contributions R-1–R-5: [scope.md](../paper/scope.md#5-options)
- [ ] Review [D10](../decisions.md#d10--pools-carry-real-zed-sdk-depth-rendered-through-the-twin-2026-10-10-proposed) (pools with SDK depth) and [D09](../decisions.md#d09--ros-2-pipeline-ros-at-the-edges-one-goto-action--one-snapshot-service-2026-10-10-proposed) (ROS 2 pipeline proposal)
- [ ] Review the contribution wording and venue plan. The 2026-12-02 literature update proposes narrower Registration / Sensing / Method wording
  ([research-questions.md §4](../paper/research-questions.md#4-novelty-status-sweep-of-2026-12-02-extends-2026-10-08-and-2026-11-02), last column) and Registration as the lead claim
- [ ] Proposals from the 2026-12-02 literature update (report "Changes to make"), each a method decision before it goes into [benchmark.md](../paper/benchmark.md):
  ObjView-Bench harness for `ma_scvp` / `nbv_net` / `benbv_net` (on GT and anchored depth) instead of a lone `ma_scvp`; `area3d`, `pun`
  via a candidate-view adapter; `hestia` on T1/T2; `mono_metric_noanchor` as DA3 Metric-L or Depth Pro instead of Metric3D v2 (57–60 %
  metric error makes it a strawman); MoGe-2 / UniDepthV2 / DA3 as anchoring drop-ins; depth-edge masking; AbsRel after TensorRT FP16 in
  V5a; N@q reach rate + censoring and q ∈ {0.8, 0.9, 0.95}; Spearman / Pearson / MMRV next to Kendall τ; randomised start views
- [ ] The kinetix GitHub repo is public and indexed: searches for Isaac Sim + PX4 NBV return it first. Keep it public before submission?

## Room track (parked)

Outside the object paper, and the roadmap keeps it as it is. These items are real, but they wait unless rooms become a target
([scope.md](../paper/scope.md#3-room-scope-candidate-if-rooms-are-chosen)).

**Capture experiments**
- [ ] Fly each `config/experiments/` overlay twice with `--explore`, then `acquisition.compare`. No run in `data/` has an `experiment:` tag yet
- [ ] Control: budget 120 at a flat 12 m, plus a resolution metric (GSD or point density), before trading flight time for distance
- [ ] Fly a tour on the fitted altitude band: the roof beams count as obstacles there, untested in flight
- [ ] `explore.reuse_views` true vs false: compare flight time, registration, ATE, completeness

**Explore**
- [ ] Blobs ignore `obstacle_reach_m`, so roof beams and floor stripes block the closed/stable stop and explore always runs to `max_steps` (`explore.py:378`, `roomfit.py:164`)
- [ ] Legs use up `max_steps` (8–12 of 20 on the sim); `max_time_s` already bounds the flight
- [ ] Large rooms: 2 of 4 flights at 20 steps missed the y- end. Try a pitch-up sweep or a larger budget
- [ ] Capture only after the VIO settles: 4–5.5° spikes after big turns
- [ ] Continuous forward legs instead of stop-and-shoot (16 s a view)
- [ ] False boxes from ZED depth on plain panels; tune `depth_range_m`, `clearance`, `closed_target` on real ZED depth, in a room with obstacles

**Tour**
- [ ] Re-plan online from real keyframe coverage (dry 0.91 vs flown 0.79)
- [ ] Try 1.5 m/s and size it against motion blur on the real ZED (the sim renders no blur)
- [ ] Keep the camera within ±45° of the flight direction: the ZED is the only obstacle sensor
- [ ] Long flights drift ~0.4 % of distance: keep tours short
- [ ] `scripts/room_scan.sh` still defaults to `roi_coverage`, which crashed in the room: make `tour` the default

**Rig**
- [ ] `--rig mavros` once aborted on DDS discovery and segfaulted on exit (rc 139)
- [ ] ZED image stamps are wall clock in the sim
- [ ] MRGCS can start only `--rig mavros`

## Housekeeping
- [ ] `tests/fixtures/pool_tiny/` (git-lfs); `test_baselines.py` uses a fake pool for now
- [ ] Move `kinetix/scenes/` to `$KINETIX_DATA`
- [ ] Crossref-check references [54] and [58]–[61]
- [ ] Never count these as GT-free: the 5 isaac runs of 2026-10-31 listed in the log say `uses_gt: false` but read GT depth
- [x] Update stale notes: roadmap Phase 3 `ml` extra (installed), the log's header (2026-12-02)
- [ ] Monthly [watch list](#watch-list)

## Watch list

Every two weeks until G2 (literature update 2026-12-02), then monthly; novelty sweeps at G2, G4 and G5. Refs: [related_work.md](../paper/research/related_work.md).
- Wang et al. ESWA 2025 [68], "an NBV problem for SfM": read the full text (the closest Registration framing)
- Grech et al. 2026 [67]: full text; does it use COLMAP or count unregistered views?
- Dou et al. ISPRS 2026 [74] and the On-the-fly Feedback SfM group (arXiv 2512.02375): same group? Together they would hold both halves of the Method contribution
- AGE-Capture [78]: new versions, code, any sensing ablation (Sensing) or geometric metric
- ObjView-Bench [46]: licence, Appendix G (sim vs real UR5e rankings), leaderboard. Released 2026-10-27 (NeurIPS 2026)
- Co-VGGT [73] or any co-visibility predictor used inside a planner (Registration)
- GO-PRE (ICML 2026) / AGILE-GS: object or scene, RGB or RGB-D
- VIN-NBV code release
- New arXiv preprints on Isaac Sim + PX4 NBV, monocular/foundation-depth NBV, or mono-vs-stereo active reconstruction
- Room-scale: AGE-Capture / TRACE successors, Doppelgangers++ (aliasing in repetitive interiors)
- Closed 2026-12-02: ActMVS code (MIT), Hestia code (BSD-3 + demo repo), AREA3D backbone (VGGT, verified), PUN code (ICLR 2026)
