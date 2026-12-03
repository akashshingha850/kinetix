# Glossary

Internal labels and the common academic term for each. Write the academic term in paper text and the label in brackets after it
the first time; the docs use the labels as short names.

**Project labels**

| Label | Academic term | Meaning | Home |
|---|---|---|---|
| RQ1–RQ4, H1–H4 | research questions, hypotheses | what the paper asks, and the falsifiable answer we expect | [research-questions.md §2](paper/research-questions.md#2-the-question) |
| Registration, Sensing, Method, Transfer | the four proposed contributions | registration-loss study, sensing study (mono vs stereo), anchored-depth planner (our method), sim-to-real transfer study; "Contribution 1–4" in the paper | [research-questions.md](paper/research-questions.md#contributions-in-plain-words) |
| C1–C5 | contributions (first plan, in force) | the October 2026 claims; Sensing = C2, Method = C1, Transfer = C4 + C5, C3 became the metric N@q | [publication-plan.md §2](paper/publication-plan.md#2-contributions-paper-wording-and-the-evidence-each-needs) |
| R-1–R-5 | candidate contributions for rooms | only if rooms are chosen | [scope.md §3](paper/scope.md#3-room-scope-candidate-if-rooms-are-chosen) |
| D01–D14 (Decision 1–14) | design decisions | a dated note of one decision: context, decision, consequences | [decisions.md](decisions.md) |
| M0–M9 | method stages | the pipeline of the planner, from image to next view | [methodology.md §2](methodology.md#2-the-method-stage-by-stage) |
| V0–V8 | validation checks | tests that an experiment can be trusted (reproducibility, upper bound, depth error, …) | [methodology.md §4](methodology.md#4-validation-architecture) |
| T0–T3 | evaluation tiers (levels of realism) | T0 offline replay of pre-rendered views, T1 live rendering, T2 software-in-the-loop autopilot (PX4 SITL), T3 real flight | [architecture.md](architecture.md) |
| S1–S8 | work packages | ordered steps to submission, each with an exit criterion | [roadmap.md](roadmap.md#steps-to-submission-2026-11-02-ordered-by-research-question) |
| G1–G5 | milestones (go/no-go points) | dated reviews; G2 decides whether the Method contribution goes into the paper | [publication-plan.md §5](paper/publication-plan.md#5-timeline-and-gates) |
| Phase 0–6 | build phases | the software phases; the S-steps replace them for planning | [roadmap.md](roadmap.md) |
| Paper A / B | planning paper / reconstruction paper | A: this work (IROS 2027); B: the reconstruction area's, later | [research-questions.md §6](paper/research-questions.md#6-two-papers-planning-now-reconstruction-later-proposed-2026-11-02-needs-both-areas) |
| oracle | upper bound | a planner allowed to see the ground truth; every honest method should score at or below it (V4) | [methodology.md §4.1](methodology.md#41-diagnosis-of-v4-2026-11-01-and-the-fix) |
| pool | view pool, candidate set | images pre-rendered at fixed poses around a scene, replayed in T0 | [data-format.md](data-format.md) |
| rig | platform back-end | how a view is taken: `dry` (no images), `pool`, `isaac` (render), `mavros` (flight) | [architecture.md §3a](architecture.md) |

**Former labels.** Until 2026-12-03 the docs used ADR-Kxx (now Dxx), K-A, K-B, K-C, K-D (now Registration, Sensing,
Method, Transfer), K0–K6 (now Phase 0–6) and author A / author B (now the acquisition / reconstruction area). The dated reports and research notes keep the old labels.

**Field terms**

| Term | Meaning |
|---|---|
| NBV | next-best-view planning: choose each next camera pose from what has been seen so far |
| SfM, MVS | structure from motion (camera poses + sparse 3D points from images) and multi-view stereo (the dense model); we use COLMAP for both, unmodified |
| registration | SfM succeeds in placing an image's camera in the model; an unregistered image adds nothing |
| F-score at τ (F@1 %) | harmonic mean of accuracy and completeness of the reconstruction against the ground-truth mesh, at a distance threshold τ = 1 % of the diagonal of the region of interest (ROI) box |
| N@q | images needed to reach q × the F-score of a dense capture of the same scene (sample efficiency) |
| ATE | absolute trajectory error: estimated vs true camera positions after alignment |
| GT | ground truth: the mesh or pose the result is scored against |
| TSDF | truncated signed distance field: a voxel map built from depth images |
| AbsRel | mean absolute relative depth error, the standard monocular-depth metric |
| Kendall τ | rank correlation: do two tiers order the methods the same way |
| VIO, EKF2 | visual-inertial odometry; PX4's state estimator that fuses it |
| SITL | software in the loop: the real autopilot code flying a simulated drone |
| GSD | ground sampling distance: surface size covered by one pixel |
| TLS | terrestrial laser scan, the usual reference for room accuracy |
