# Research questions, contributions and novelty

Written 2026-11-02. **Proposed (decision record [D14](../decisions.md#d14--four-research-questions-registration-loss-becomes-a-question-nq-becomes-a-metric-2026-11-02-proposed))**: it refines the contributions C1–C5 of [D08](../decisions.md#d08--position-kinetix-as-a-measurement-paper-strengthen-baselines-and-protocol-compatibility-2026-10-08-accepted) and does not replace them
until both areas accept it.
It is based on the novelty search ([research/reports/kinetix-novelty-search.md](research/reports/kinetix-novelty-search.md), 2026-10-08),
the first dense benchmark results ([../methodology.md §4](../methodology.md#4-validation-architecture)) and a targeted check on 2026-11-02 (below). Experiments:
[benchmark.md](benchmark.md). Venue and dates: [publication-plan.md](publication-plan.md). References `[n]` are in
[research/related_work.md](research/related_work.md). Scope (objects now, rooms undecided): [scope.md](scope.md). Labels and their
academic terms: [the glossary](../glossary.md).

## Contributions in plain words

Four proposed contributions, named Registration, Sensing, Method and Transfer; in the paper they would be "Contribution 1–4". C1–C5 are the contributions
first planned in October 2026 ([publication-plan.md §2](publication-plan.md#2-contributions-paper-wording-and-the-evidence-each-needs)),
in force until both areas accept this refinement.

| Contribution | Kind | In one sentence | Why we think it matters (our data) | Answers | Was |
|---|---|---|---|---|---|
| **Registration** | measurement + a check | A planner picks views that look useful on its own map, but the photogrammetry software (COLMAP) cannot fit some of them into the model; we measure how much of the expected gain is lost this way, and test a check, run before an image is taken, that predicts whether it will fit. | The ground-truth upper bound (the "oracle") should beat every other method, yet it loses to a simple baseline in 23 of 24 settings, because 13–82 % of its images are never registered ([methodology.md §4.1](../methodology.md#41-diagnosis-of-v4-2026-11-01-and-the-fix)). | RQ1 | new |
| **Sensing** | controlled study | With one planner fixed, compare a single camera against the ZED stereo camera, and separate depth used to *choose* views from depth used to *build* the model. | A 63 mm stereo baseline sees only ~2.4° of parallax at 1.5 m, against 15–30° between planned views, so stereo depth may help planning far more than reconstruction. | RQ2 | C2 |
| **Method** | our planner (anchored depth) | A single-camera planner: a depth-estimation network gives each image a depth map of unknown scale, and the 3D points the SfM has already built fix that scale, so no depth sensor is needed. | ActMVS reports that unanchored single-image depth makes the reconstruction error ~20× worse (Chamfer ~2.4 → ~46 cm). | RQ3 | C1 |
| **Transfer** | sim-to-real measurement | Run the same methods at four levels of realism (offline replay, live rendering, simulated autopilot, real flight) and measure how their ranking changes. | A ranking found in replay is worth little if it flips in flight; no view-planning paper measures this. | RQ4 | C4 + C5 |

The headline metric, N@q (the number of images needed to reach a fraction q of the quality of a dense capture), was contribution C3
and is now only a metric. Formal wording: [§3](#3-contributions-paper-wording-conditional-where-marked); novelty status of each: [§4](#4-novelty-status-sweep-of-2026-12-02-extends-2026-10-08-and-2026-11-02).

## 1. Why refine C1–C5

1. **Five contributions are too many for six RA-L pages.** Two of them are instruments, not findings. N@q (C3) is a metric, and its
   definition is still open: the Chair reference never reaches 0.9 of its own F (methodology V1). The tier protocol (C4) has a
   peer-reviewed precedent: Kadian et al. [[55](research/related_work.md#ref55)] measure sim→real predictivity as the correlation of method results across sim and
   real, for navigation in RA-L. C4 is still new for NBV photogrammetry, but as a measurement, not as a protocol idea.
2. **Kinetix's own data point at a stronger finding.** The coverage oracle loses to a simple GT-free baseline (`orbit`, `fvs`,
   `volumetric_ig`, `depth_coverage`) in 23 of 24 cells (V4). Its objective does predict completeness (ρ 0.76, V3), but 13–82 % of its views at 10–20 images do not register in SfM. At
   small budgets, *registration*, not coverage, decides the result. The surveyed NBV papers score their own reconstruction, not an
   unmodified COLMAP pipeline (novelty search), so they cannot see this effect.
3. **C1 is unbuilt**, its go/no-go is at G2 (2026-12-17), and the paper must stand if it fails ([publication-plan §6](publication-plan.md#6-risks-and-contingencies)). The question
   set below keeps the paper alive in every branch of that decision.

## 2. The question

> **What must a next-best-view planner know to choose images for photogrammetry, and can a monocular drone know it?**

| RQ | Question | Hypothesis (falsifiable) | Measured by | Old claim |
|---|---|---|---|---|
| **RQ1** | How much of a planner's predicted gain survives SfM registration, and does a registration-aware admissibility rule recover it? | H1: at ≤ 20 images, unregistered views explain most of the gap between the coverage oracle and the best simple baseline; with a registration rule, the oracle bounds every GT-free method (V4 green). | registered fraction and F@1 % vs N, oracle with / without the rule; ρ(predicted, registered) ≥ 0.7 (V3) | new (from V4) |
| **RQ2** | What is depth for in NBV photogrammetry: choosing views or building the model? | H2: stereo depth improves *planning* (N@q) far more than *reconstruction* (F at a fixed N), because a 63 mm baseline subtends ~2.4° at 1.5 m against 15–30° between planned views. | 2×2: `plan_depth` {none, mono, stereo, gt} × `recon_input` {left, stereo_rig+depth} | C2 |
| **RQ3** | Can a monocular planner recover the planning value of depth, with scale taken from its own SfM? | H3: DA-V2 anchored to the SfM points [[51](research/related_work.md#ref51), [52](research/related_work.md#ref52)] reaches the N@q of `stereo_plan` within its CI, and beats a metric-depth model without anchoring [[35](research/related_work.md#ref35), [39](research/related_work.md#ref39)]. | anchoring ablation `mono` / `mono_metric_noanchor` / `mono_stereo_anchor` / `none`; V5a AbsRel | C1 |
| **RQ4** | Do the conclusions of RQ1–RQ3 survive PX4 dynamics and a real flight? | H4: method rankings keep Kendall τ ≥ 0.8 from T0 to T2, and the sign of each RQ effect holds on T3 with scanned GT. | τ T0↔T1↔T2↔T3 (the predictivity measure of [[55](research/related_work.md#ref55)], here on rankings); ΔN@q per tier; real Chamfer / F | C4 + C5 |

N@q stays the headline *metric* (the number of images needed to reach q · F_ref) and goes into the method section. It stops being
a contribution, which removes the weakest claim and the open definition from the claims list. Decision needed (V1): q relative to
the scene's own F_ref, which is what §6 of [methodology.md](../methodology.md) already computes.

## 3. Contributions (paper wording, conditional where marked)

| # | Contribution | Holds if | Fallback |
|---|---|---|---|
| **Registration** | A measurement, through an unmodified COLMAP SfM→MVS pipeline, of how much few-view NBV gain is lost to image registration, and a registration-aware admissibility rule that every compared method shares. | RQ1: the rule turns V4 green and the effect is large at ≤ 20 views; it survives the novelty sweep (below) | report the loss as a finding without a rule |
| **Sensing** | The first controlled study, to our knowledge, of monocular vs small-baseline stereo sensing inside one NBV planner, separating depth for planning from depth for reconstruction. | always: either sign of H2 is a result | — |
| **Method** | A monocular NBV planner that anchors a relative-depth foundation model to the scale of its own incremental SfM, needing no depth sensor or metric-depth model. | RQ3 go at G2 | drop the Method contribution; the best variant is "the planner", and Registration, Sensing and Transfer carry the paper |
| **Transfer** | A tier-transfer measurement (pool replay → render → PX4 SITL → real PX4/Jetson flight with scanned GT) of how NBV rankings and savings change with realism, with the released pools, twins and code. | RQ4: real flights are quantitative (G4) | Plan B venue timing ([publication-plan §5](publication-plan.md#5-timeline-and-gates)) |

The image saving stays a *result*: "X % fewer images than the best fixed and Y % fewer than the best adaptive baseline, consistent
with ~53–72 % reported before [[42](research/related_work.md#ref42), [43](research/related_work.md#ref43), [44](research/related_work.md#ref44)]".

## 4. Novelty status (sweep of 2026-12-02; extends 2026-10-08 and 2026-11-02)

Evidence: [research/reports/Kinetix literature update December 2026.md](research/reports/Kinetix%20literature%20update%20December%202026.md)
and [related_work.md](research/related_work.md) "Update 2026-12-02". "Open" = not found by search; no proceedings were swept. The
"how to word it" column is a proposal: changing §3 is part of the [D14](../decisions.md#d14--four-research-questions-registration-loss-becomes-a-question-nq-becomes-a-metric-2026-11-02-proposed) decision (both areas).

| Claim | Status 2026-12-02 | Closest prior work | How to word it (proposed) |
|---|---|---|---|
| Registration | **open**: the measurement is unmeasured anywhere; the rule is open only as a validated predictor | NBV for SfM with RL [[68](research/related_work.md#ref68)] (full text unread, the main framing threat); overlap / connectivity sets [[67](research/related_work.md#ref67)]; [[69](research/related_work.md#ref69)], [[70](research/related_work.md#ref70)]; COLMAP's next-view criterion [[1](research/related_work.md#ref1)]; MP-SfM (CVPR 2025); Mostegel [[2](research/related_work.md#ref2)]; co-visibility prediction [[73](research/related_work.md#ref73)]; registration failure off-NBV [[71](research/related_work.md#ref71)], [[72](research/related_work.md#ref72)] | (a) "the first measurement, to our knowledge, of the share of NBV-selected views that unmodified COLMAP fails to register at 5–30 images, and the F-score gap to the same planner with oracle poses"; (b) "a pre-capture predictor of COLMAP registration, validated against COLMAP, as an admissibility gate shared by every method". Never "an overlap or connectivity term" |
| Sensing: mono vs stereo inside one planner | open | ActMVS [[35](research/related_work.md#ref35)] (different planners); depth benchmark [[77](research/related_work.md#ref77)]; AGE-Capture [[78](research/related_work.md#ref78)] (sensor-agnostic, no ablation in the part read); Next Best Sense [[38](research/related_work.md#ref38)] | in Paper A: "depth *for choosing views*"; the planning-vs-reconstruction split only with Paper B |
| Method: SfM-anchored relative depth for object NBV | open, only in its online, in-the-loop form | offline SfM-corrected depth fusion [[74](research/related_work.md#ref74)]; VFM-Recon [[75](research/related_work.md#ref75)]; AREA3D [[66](research/related_work.md#ref66)] (VGGT, poses given); Hestia [[37](research/related_work.md#ref37)] (MASt3R); Next Best Sense [[38](research/related_work.md#ref38)]; FrontierNet [[39](research/related_work.md#ref39)]; Murre [[40](research/related_work.md#ref40)] | "online anchoring to the planner's own incremental SfM points, driving NBV scoring"; never "foundation depth in NBV" or "SfM-anchored depth fusion" alone |
| Transfer | open for NBV; the idea is not new | Kadian [[55](research/related_work.md#ref55)]; real-to-sim evaluation [[82](research/related_work.md#ref82)]; the ladder named as missing [[81](research/related_work.md#ref81)]; ObjView-Bench [[46](research/related_work.md#ref46)] (NeurIPS 2026, depth only, arm replay) | claim the measurement, cite [[55](research/related_work.md#ref55)], [[82](research/related_work.md#ref82)] as method and [[81](research/related_work.md#ref81)] for the gap |
| N@q (a metric under [D14](../decisions.md#d14--four-research-questions-registration-loss-becomes-a-question-nq-becomes-a-metric-2026-11-02-proposed)) | open as a combination | views-to-coverage [[76](research/related_work.md#ref76)]; normalised coverage NSC [[46](research/related_work.md#ref46)]; reference flight plan [[79](research/related_work.md#ref79)]; Scott [[63](research/related_work.md#ref63)] | "images to q · F_ref, F-score through COLMAP MVS"; report the reach rate, treat unreached runs as censored |
| quantitative real-drone object NBV vs scanned GT through unmodified COLMAP | open | Hestia [[37](research/related_work.md#ref37)] (qualitative, public code); evaluations via MASt3R-SfM [[80](research/related_work.md#ref80)] or Metashape [[79](research/related_work.md#ref79)] | keep "unmodified COLMAP" explicit |
| first NBV evaluation on Isaac Sim + PX4 SITL | open (absence of evidence) | GenNBV (Isaac Gym, no autopilot) | final check at G2 |

Every "first" keeps "to our knowledge" and must survive the sweeps at G2, G4 and G5 ([publication-plan §3](publication-plan.md#3-claims-we-must-not-make), [§8](publication-plan.md#8-pre-submission-checklist)). Watch list:
[../acquisition/todo.md](../acquisition/todo.md#watch-list).

## 5. What each RQ needs, in order

The steps, dates and exit criteria are in [../roadmap.md](../roadmap.md) ("Steps to submission"). In short: frozen evaluation
(V1, V2) → RQ1 (registration model, V3/V4) → RQ3 components (V5) → RQ2 + RQ3 on T0 (V6, G2) → scale-up to 8–10 scenes → RQ4 in sim
(V7, V8, flight gate, T2) → RQ4 real (T3, G4) → write and release (G5). RQ1 comes first because its rule is shared by every adaptive
method: it changes every number after it.

## 6. Two papers: planning now, reconstruction later (proposed 2026-11-02, needs both areas)

The RQ2 2×2 already splits along the line between the two areas: `plan_depth` (rows) is planning, `recon_input` (columns) is
reconstruction. Each claim goes in exactly one paper.

| | **Paper A: planning** (conference) | **Paper B: reconstruction** (co-author, later) |
|---|---|---|
| Question | what must the planner know to choose images (RQ1, RQ3, RQ2 rows, RQ4 on T0–T2) | what to build the model from (RQ2 columns: left vs stereo + depth as input; densifiers; metric scale) |
| Contributions | Registration (loss + rule); Method if G2 is a go; Sensing reduced to *depth for choosing views*; Transfer on T0→T1→T2 | its own; it may use A's captures and must cite A |
| Reconstruction | **fixed and frozen at S1, not a contribution**: unmodified COLMAP incremental SfM [[1](research/related_work.md#ref1)] + PatchMatch MVS and fusion [[59](research/related_work.md#ref59)], Sim(3) alignment to GT [[60](research/related_work.md#ref60)], accuracy / completeness / F-score at τ [[56](research/related_work.md#ref56)], registered fraction | the subject of the paper: MVS vs 3DGS [[26](research/related_work.md#ref26)], stereo / ZED depth input, scale |
| Data | T0 pools, T1, T2 (S1–S6); T3 only if S7 lands before the deadline | the released captures + the real flights of S7 (scanned GT) |
| Must not report | a densifier or `recon_input` comparison | planner rankings or image savings as its result |

**Venue for A: IROS 2027, paper deadline 2027-03-01** (IEEE RAS listing, 2026-11-02; confirm on the IROS 2027 site; 6 pages + extra,
RA-L option open). Roadmap S6 delivers T2 by 2027-02-11, which leaves 18 days of results writing. So intro, related work, method and
protocol are written from G2 (2026-12-17), and S1–S6 slip by no more than a week. If S6 slips further, the fallback is ICRA 2028
(ICRA 2027's deadline was 2026-09-15, so expect ~2027-09-15), which also lets T3 in.

What this changes, on acceptance: [publication-plan §5](publication-plan.md#5-timeline-and-gates)'s P1 (RA-L, all claims, May 2027) becomes Paper A at IROS. The real flight
(C5 / RQ4-T3) moves to Paper B or to a journal extension of A. Sensing loses its "separates the two uses of depth" wording, because only A + B
together show the full 2×2. A cites B's preprint, or reports the columns as future work. Dual publication: B's primary claims must be
new relative to A (IEEE policy on prior publication), and B cites A for the captures and the protocol. Authorship order for each
paper is decided by the authors ([publication-plan §8](publication-plan.md#8-pre-submission-checklist)).
