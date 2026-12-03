# Research scope: objects and rooms

Written 2026-12-03. **Open decision**: both scene classes run in the code, and only the object track has a paper plan. This file is the
one home for the choice between them. When the choice is made it becomes a decision record (Dxx) in [decisions.md](../decisions.md), and this file then
records only the chosen scope. Labels (RQ, Registration–Transfer, S, G, V, T) are defined in [the glossary](../glossary.md).

## 1. The two problems side by side

| | **Objects** (active plan) | **Rooms** (parked since 2026-10-28) |
|---|---|---|
| Target | one object, 0.3–2 m, on a floor or table | a whole room: walls, floor, ceiling, and the furniture in it |
| Camera geometry | outside-in: views on rings around the object | inside-out: the drone flies inside the surface it captures ([D11](../decisions.md#d11--room-scenes-the-whole-room-is-the-reconstruction-target-2026-10-17-accepted)) |
| Research question | *what must an NBV planner know to choose images, and can a monocular drone know it?* ([research-questions.md §2](research-questions.md#2-the-question)) | *which acquisition variables govern a room's photogrammetric accuracy, and what is the fewest-images, shortest-flight capture that reaches a stated accuracy?* ([room review](research/reports/room-photogrammetry-scoping-review.md)) |
| What limits the result (our data) | **registration**: at 10–20 views, 13–82 % of the oracle's views do not register in SfM ([methodology.md §4.1](../methodology.md#41-diagnosis-of-v4-2026-11-01-and-the-fix)) | **far, flat, repetitive surfaces**: identical 6 m bays give false matches ([D11](../decisions.md#d11--room-scenes-the-whole-room-is-the-reconstruction-target-2026-10-17-accepted)); 84 % of points triangulated from > 9 m, 33 % wall completeness ([log](../acquisition/log.md#now--room-photogrammetry-warehouse-kinetixsceneswarehouse_roomyaml)) |
| Ground truth | sim: the object mesh; real: a scanned object (scanner by G3, [roadmap S7](../roadmap.md#steps-to-submission-2026-11-02-ordered-by-research-question)) | sim: the Warehouse USD; real: a TLS or mesh reference, not in the roadmap |
| Built | T0 pools, baselines, dense evaluation, V0–V2 green; the C1 planner (Method) is not built yet | `tour` ([D12](../decisions.md#d12--rooms-plan-the-tour-before-take-off-fly-it-continuously-triangulate-at-the-rig-poses-2026-10-18-accepted)), `--explore` + room fit ([D13](../decisions.md#d13--unknown-rooms-explore-with-the-zed-depth-at-the-ekf2-pose-fit-the-room-then-tour-2026-10-24-accepted-dry-rig-only)), flown on T2 |
| Best result so far | one testbed scene (`office_buddha`), 3 seeds | tour 2.0 min, 108 m, 403/403 registered, ATE 8.2 cm vs GT (2026-10-18); completeness only 0.35 in the emptied room |
| Closest prior work | Hestia, ObjView-Bench, ActMVS, AREA3D ([related_work.md](research/related_work.md#update-2026-12-02-literature-search-report)) | ICON drone, AGE-Capture, FC-Planner / SOAR ([room review](research/reports/room-photogrammetry-scoping-review.md#seven-claims-are-taken), [Dec update](research/reports/Kinetix%20literature%20update%20December%202026.md#the-room-question-is-still-open-but-age-capture-takes-self-terminating-indoor-capture)) |
| Open after the 2026-12-02 sweep | all four contributions and N@q, each in a narrow wording ([research-questions.md §4](research-questions.md#4-novelty-status-sweep-of-2026-12-02-extends-2026-10-08-and-2026-11-02)) | all five room gaps ([§3](#3-room-scope-candidate-if-rooms-are-chosen) below); "first real UAV that decides when it is done" is taken by AGE-Capture |
| Paper plan | Paper A, IROS 2027 (deadline 2027-03-01), [roadmap S1–S8](../roadmap.md#steps-to-submission-2026-11-02-ordered-by-research-question) | none |

## 2. Object scope (current plan)

**In scope.** Single objects indoors, a monocular camera for planning (stereo as the comparison), unmodified COLMAP SfM → PatchMatch
MVS as the frozen evaluation, tiers T0–T2, then T3 if S7 lands in time. The questions RQ1–RQ4 and contributions Registration, Sensing, Method and Transfer are in
[research-questions.md](research-questions.md#contributions-in-plain-words). **Out of scope.** New reconstruction methods (Paper B,
reconstruction area), learned planners trained by us, outdoor scenes, swarms.

## 3. Room scope (candidate, if rooms are chosen)

The research question stands as worded in the [room review](research/reports/room-photogrammetry-scoping-review.md#recommended-problem-statement).
Each candidate contribution below fills one of the review's five open gaps.

| # | Candidate contribution | Gap | Object analogue | What it still needs |
|---|---|---|---|---|
| R-1 | how distance / GSD, parallax and overlap drive SfM accuracy in a room under VIO drift (a measurement) | 1 | — | experiment overlays flown twice ([todo](../acquisition/todo.md#room-track-parked)); an accuracy metric against the USD mesh |
| R-2 | the images × flight-time × accuracy trade-off (Pareto front, N@q) of a camera-only room capture, against fixed patterns, exploration-only capture (ICON style) and fast coverage (FC-Planner style) | 2 | N@q | a stated accuracy target; baselines |
| R-3 | stereo depth for planning vs as reconstruction input in a room | 3 | Sensing | the RQ2 2×2 on room scenes |
| R-4 | whether planned revisits or SfM pose priors with a known sigma reduce photogrammetric error per image or per second flown | 4 | — | drift modelled on T0/T1, or flown |
| R-5 | speed vs blur indoors | 5 | — | real flights only: the sim renders no motion blur |
| (shared) | registration loss: false matches between repeated bays and views too far apart to match | — | Registration | measure on the room flights already in `data/` |

**Claims a room paper cannot make**: the tour (FC-Planner, SOAR), explore-then-exploit, reconstructability heuristics, "first autonomous
indoor photogrammetry drone" (ICON), active indoor 3DGS, "first real UAV that stops when the capture is complete" (AGE-Capture, LiDAR,
PSNR only). The full list: [room review, "Seven claims are taken"](research/reports/room-photogrammetry-scoping-review.md#seven-claims-are-taken)
plus the [December additions](research/reports/Kinetix%20literature%20update%20December%202026.md#the-room-question-is-still-open-but-age-capture-takes-self-terminating-indoor-capture).

**Risks specific to rooms.** No real-room reference scan. Explore is validated on the dry rig only, and no strategy closes the Warehouse in
20 views. Repetitive interiors need the rig poses to stop false matches, so `pose_source: sfm` alone fails there. Indoor-UAV preprints
arrive monthly (RTH, RAVEN, AGE-Capture in Oct–Nov 2026).

## 4. What both tracks share

The evaluation (unmodified COLMAP, F-score against a mesh, N@q), the tiers T0–T3 and the rigs, the registration question (Registration), the
sensing study (Sensing) and the tier-transfer measurement (Transfer) apply to both scene classes. The method that differs is the planner: the Method contribution
(SfM-anchored mono depth for object NBV) versus a tour or explore planner for rooms.

## 5. Options

| Option | The paper claims | Fits IROS 2027-03-01 | Reuses | Main risk |
|---|---|---|---|---|
| **A. Objects only** (the current plan) | all four contributions on objects | yes, if S1–S6 slip ≤ 1 week | all S1 work | the rooms gap ages; AGE-Capture-like work may close it |
| **B. Objects now, rooms as a second paper after G3** | Paper A as in A; a room paper (R-1, R-2, R-3) for ICRA 2028 or a journal | yes | A + the room code | two papers to run; room GT must be found |
| **C. Rooms only** | R-1, R-2, R-3 (+ Registration on rooms) | unlikely: no accuracy metric, no reference scan, explore unflown | room code; the evaluation | restarts the question set three months before the deadline |
| **D. One paper, two scene classes** | Registration, Sensing, Transfer measured on objects *and* rooms; Method objects only | tight | both | twice the experiments in six pages; reviewers see two half-papers |

**Recommendation: B.** The object track has the frozen evaluation, a working testbed and a dated plan to G2 (2026-12-17). A room paper
needs a reference scan and an accuracy metric that the object track does not provide. One cheap step serves both: measure Registration's
registration loss on the room flights already recorded, because the room data already shows the same mechanism (P(match) 0.36–0.48
below 30° between views, 0.04 at 60–90°, [D11](../decisions.md#d11--room-scenes-the-whole-room-is-the-reconstruction-target-2026-10-17-accepted)).

## 6. Decision needed

Who decides: both areas (the scope sets what Paper A and Paper B contain, [research-questions.md §6](research-questions.md#6-two-papers-planning-now-reconstruction-later-proposed-2026-11-02-needs-both-areas)).
Tracked in [acquisition/todo.md, Decisions](../acquisition/todo.md#decisions-both-areas). On a decision: write the decision record; for B or D, add a room row to
[roadmap.md](../roadmap.md) and room metrics to [benchmark.md](benchmark.md); for C, rewrite
[research-questions.md §2–3](research-questions.md#2-the-question) for rooms.
