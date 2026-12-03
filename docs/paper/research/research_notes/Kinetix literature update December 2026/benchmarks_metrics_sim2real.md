# Benchmarks, metrics and sim-to-real ranking stability for NBV / active 3D reconstruction (state as of 2026-12-02)

Source-status legend: **[read]** = abstract/HTML page opened and read by me; **[snippet]** = only seen in a search-result summary, not opened (verify before citing); **[PR]** = peer-reviewed / accepted venue stated on the page; **[pre]** = preprint with no venue stated.

## Q1. Is there now a benchmark with photoreal RGB + COLMAP-style evaluation for object view planning? What does ObjView-Bench release, and which protocol details matter?

### Takeaway
No. I found no 2024-2026 benchmark for object view planning that scores photoreal RGB through SfM/MVS (COLMAP or similar). ObjView-Bench (NeurIPS 2026) is the closest public benchmark. It is depth-only: rendered RGB-D is fused into point clouds and scored by surface coverage normalised to a dense 360-view reference. It released code and data on GitHub. Other 2024-2026 work still evaluates each method on its own setup (GenNBV: coverage AUC in Isaac Gym; active 3DGS: PSNR/SSIM/LPIPS). The only photogrammetric (SfM/MVS vs GT) evaluations of NBV I found are single studies, not benchmarks. Kinetix's T0 (photoreal pool, COLMAP MVS, F-score vs GT) remains a gap in the literature.

### Cited Findings
**ObjView-Bench** (Pan, Hu, Huang, Wingender, Bennewitz; arXiv 2605.10707, v1 11 May 2026, v2 6 Nov 2026; arXiv comment "Accepted to NeurIPS 2026") [read][PR-accepted] — [arXiv](https://arxiv.org/abs/2605.10707), [HTML v2](https://arxiv.org/html/2605.10707v2)
- Candidate set: a fixed Tammes-128 sphere set. Annotation cameras sit on a radius-3.0 sphere and look at the object origin. Learned discrete methods keep their Tammes-128 action spaces, and BENBV-Net seeds from Tammes-128, then generates boundary candidates dynamically. — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Budgets: fixed K=5 and K=30. **K counts algorithm-selected views after the initial observation.** There is also an automatic setting capped at 128 views (safety cap of 129 visited views). Iterative methods stop by "Map-Stabilization MS@0.02": relative voxel-count gain below 1 % for three consecutive steps. — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Sensing: sequential RGB-D rendered from hidden geometry, converted to point clouds and fused. **No SfM, MVS, NeRF or 3DGS anywhere in the protocol.** — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Metrics:
  - SC@τ: the fraction of the GT surface point cloud covered (τ = 0.02 in the tables).
  - **NSC@τ: SC normalised by a reference built from fusing a dense `tammes_360` view set under the same reachability constraint.** The authors say this makes whole-sphere and quarter-sphere results comparable, because their observable ceilings differ.
  - Path cost (camera travel in normalised coordinates), #views, and planning runtime.
  - No AUC and no success-rate metric.
  
  — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Difficulty attributes (computed on the object side):
  - r_vis: the asymptotic observable-surface ratio, from a lognormal-CDF fit.
  - d_sat: the view count where the fitted curve enters a sustained low-gain regime.
  - **d_plan: the minimum number of Tammes-128 views covering the protocol-coverable universe, solved exactly as a set-cover integer program (Gurobi).**
  
  — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Reachability: "whole" sphere vs "quarter" sphere. Real data come from a UR5e with RGB-D, where on average only 45.4 of 128 candidates were reachable (range 26-74) across 5 objects × 5 placements (Appendix G). — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Methods:
  - Classical: Random+TSP, RSE, RSE-Mov.
  - Learned: NBV-Net, BENBV-Net, MA-SCVP.
  - Hybrid: PoinTr-C+NBV, PoinTr-C+SCP, PoinTr-C+MCP.
  
  — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Data:
  - Objaverse objects filtered with Objaverse++ (about 800K down to about 185K candidates), leaving 5,691 objects.
  - Main pool of 5,523 (Main-Train-Public 4,995; Main-Hidden-Test 528), plus 168 slow-saturation diagnostic objects.
  - Hidden-test geometry stays server-side.
  
  — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Results on the 528 hidden-test episodes (appendix tables, NSC@0.02):
  - K=5 whole: RSE 0.979, NBV-Net 0.978, PoinTr-C+MCP 0.973, BENBV-Net 0.956, Random+TSP 0.939, RSE-Mov 0.891.
  - K=5 quarter: NBV-Net falls to 0.472 because its trajectories terminate early.
  - K=30 whole and K=30 quarter: methods are near-tied at about 0.997-0.998, so the ranking is effectively flat.
  
  — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Statistics:
  - All reported experiments use a single start view (`start_view_id=0`), so there is no across-start variance.
  - Metrics are averaged over objects. In the parts I read, I saw no seeds, CIs or bootstrap.
  - Objects whose saturation exceeds 128 views are moved to a separate slow-saturation pool rather than dropped.
  
  — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Release:
  - Project page [objview-bench.github.io](https://objview-bench.github.io/), linking code at [github.com/objview-bench/objview_bench](https://github.com/objview-bench/objview_bench) and data at [github.com/objview-bench/objview_dataset](https://github.com/objview-bench/objview_dataset).
  - The page says the aim is to study behaviour "rather than to produce a single fixed-protocol leaderboard".
  - No license is stated on the page. Robot videos are "to be added".
  
  — [project page](https://objview-bench.github.io/)

**Other 2024-2026 protocols (each is a method paper with its own evaluation, not a shared benchmark)**
- GenNBV (CVPR 2024) [snippet][PR]:
  - Isaac Gym, Houses3K + OmniObject3D, drone with a 5-D free action space.
  - Metrics: final coverage ratio, mean coverage AUC, accuracy (cm), and number of views.
  - It argues coverage and view count should not be reported separately, because coverage is strongly correlated with view count.
  
  — [CVF](https://openaccess.thecvf.com/content/CVPR2024/papers/Chen_GenNBV_Generalizable_Next-Best-View_Policy_for_Active_3D_Reconstruction_CVPR_2024_paper.pdf), [arXiv 2402.16174](https://arxiv.org/html/2402.16174v2), [code](https://github.com/zjwzcx/GenNBV)
- Active View Selector (Wang, Bhalgat, Li, Prisacariu, Oxford; arXiv 2506.19844, Jun 2025) [read][pre]:
  - Starts from 4 farthest-point views and adds views up to 20.
  - Uses about 200 candidates per Mip-NeRF360 scene.
  - SfM-coverage protocol: surface coverage ratio (SCR) at τ = 0.01 × reference scene extent, plus F-score averaged over thresholds 0.001/0.01/0.1, with **MASt3R as the SfM backbone (not COLMAP)**.
  - NVS via 3DGS. No seeds, CIs or real robot.
  
  — [arXiv HTML](https://arxiv.org/html/2506.19844v1)
- GO-PRE (Song et al.; arXiv 2607.29037, Jul 2026; "Accepted at ICML 2026") [read abstract][PR-accepted]: predictive-rendering-entropy NBV. Defines a "global" protocol and a "goal-oriented" protocol, the latter over a user-specified target view manifold. The abstract gives no metrics or budgets. — [arXiv](https://arxiv.org/abs/2607.29037)
- AREA3D (arXiv 2512.05131) [snippet][pre]: claims a "unified active reconstruction benchmark" spanning object-centric and scene-level regimes, scored with PSNR/SSIM/LPIPS (rendering, not geometry). — [arXiv HTML](https://arxiv.org/html/2512.05131)
- AGILE-GS (arXiv 2609.34176) [snippet][pre]: active 3DGS NBV evaluated on Mip-NeRF360, Tanks and Temples and Deep Blending, **plus an Isaac Sim embodied protocol** (robot-arm lab digital twin) against random view sampling. — [arXiv](https://arxiv.org/html/2609.34176)
- Other 2025-2026 active-3DGS / NBV methods with their own setups [snippet]:
  - OccamView (2608.16499): frame-budgeted object-conditioned 3DGS — [arXiv](https://arxiv.org/pdf/2608.16499)
  - GauSS-MI (2504.21067) — [arXiv](https://arxiv.org/html/2504.21067)
  - DynActiveGS (2608.01178): notes Gibson as the traditional static active-reconstruction benchmark — [arXiv](https://arxiv.org/html/2608.01178v1)
  - LiTe-GS (2609.30393) — [arXiv](https://arxiv.org/pdf/2609.30393)
  - Hestia (2508.01014) — [arXiv](https://arxiv.org/pdf/2508.01014)
  - FRA-NBV (2608.01950) — [arXiv](https://arxiv.org/pdf/2608.01950)
  - ObjSplat (2601.06997) — [arXiv](https://arxiv.org/pdf/2601.06997)
- VIN-NBV (Frahm et al.; arXiv 2505.06219 v3, Aug 2025) [read abstract][pre]:
  - Predicts the "Relative Reconstruction Improvement" of a candidate view.
  - Claims about +30 % reconstruction quality over a coverage criterion under the same greedy policy, and about +40 % over Scan-RL and GenNBV.
  - The abstract does not state the metric or pipeline.
  
  — [arXiv](https://arxiv.org/abs/2505.06219)
- ActMVS (Pu, Han, Lian; arXiv 2606.01367; "ICRA 2026") [read abstract][PR-stated]: monocular-MVS active scene reconstruction on Replica, competitive with RGB-D methods. A search snippet says it uses AirSim + Ego-planner, but that is not on the abstract page. — [arXiv](https://arxiv.org/abs/2606.01367), [code](https://github.com/TrickyGo/ActMVS)

**Photogrammetric (RGB → SfM/MVS → GT) NBV evaluations: single studies, not benchmarks**
- Wang, Alsadik, Nex (Univ. Twente), "Autonomous UAV 3D Reconstruction using Prediction-Based Next Best View", ISPRS Annals X-2/W2-2025 (UAV-g 2025), peer-reviewed [read][PR]:
  - Runs MACARONS NBV on two bridge models.
  - Renders the planned trajectories in Blender with realistic intrinsics and reconstructs with **Agisoft Metashape**.
  - Compares against GT point clouds and against a traditional flight plan: 88 % coverage vs GT, 90 % relative to the traditional plan, and a "37.5 % efficiency raise".
  - **Coverage relative to a conventional dense flight plan is close in spirit to N@q's F_ref.**
  
  — [ISPRS Annals PDF](https://isprs-annals.copernicus.org/articles/X-2-W2-2025/207/2025/isprs-annals-X-2-W2-2025-207-2025.pdf), DOI 10.5194/isprs-annals-X-2-W2-2025-207-2025
- Grech et al., "Iterative Hybrid Discrete-Continuous Viewpoint Planning for UAV Photogrammetry", arXiv 2608.05718, accepted to EUVIP 2026 [read abstract][PR-accepted]: three synthetic scenes; accuracy and completeness vs prior UAV planners. The abstract does not name metrics or a real flight. — [arXiv](https://arxiv.org/abs/2608.05718)
- Martine benchmark (Bruneau et al.; arXiv 2611.11602; NeurIPS 2026 E&D track) [read abstract][PR-accepted]:
  - Real controlled captures: 28 objects, 84 views on a spherical cap, 9568×6376 px, GT scans.
  - Benchmarks MVS, photogrammetry, neural, 3DGS and photometric-stereo reconstruction across viewpoint coverage, resolution and lighting.
  - Chamfer distance, best 0.058 mm.
  - It is not a view-planning benchmark. Its fixed real view pool with GT could, however, serve as a discrete replay pool, if the license allows.
  
  — [arXiv](https://arxiv.org/abs/2611.11602), [project](https://martine-benchmark.github.io/)
- A search snippet attributes view subsets of 40/20/10/5 to Martine, with COLMAP and PGSR failing at 5 views on a vase and COLMAP at F = 70.6 % overall. **This is not on the abstract page; verify.** — [arXiv HTML](https://arxiv.org/html/2611.11602v1)

### Inferences
- The space for "photoreal RGB + MVS-scored object NBV benchmark" is still open as of 2026-12-02. ObjView-Bench is the benchmark reviewers will compare Kinetix to, and it is depth/coverage-only.
- Mapping Kinetix onto ObjView-Bench requires:
  - Kinetix's budget counting (K after the initial view vs total images), which needs a stated convention.
  - Tammes-128 vs the Kinetix pool size.
  - NSC (coverage normalised to a dense 360-view reference under the same reachability) vs N@q (F-score normalised to a dense capture). Kinetix could also report NSC@τ on its T0 pool as a bridge metric.
  - The single start view. Kinetix could randomise start views and report variance, which ObjView-Bench does not.
- ObjView-Bench's K=30 near-saturation (NSC ≈ 0.998, methods tied) shows that coverage saturates fast for objects. **Photogrammetric F-score (with SfM failure modes, texture and baseline effects) is likely to separate methods where coverage cannot. That is the main argument for N@q over coverage.** This is an inference, not measured.
- ObjView-Bench's d_plan (an exact set-cover minimum) gives an oracle lower bound on views. Kinetix could compute an analogous oracle N@q on the T0 pool (greedy or ILP over the pool with F-score), to normalise "image savings" against an oracle and not only against the dense reference.

### Gaps
- I did not read ObjView-Bench Appendix G (UR5e real replay), so I could not confirm whether method rankings held on real data, whether rank correlations were computed, or what license the code/data carry. The HTML was truncated in my reads around Appendix E/G.
- I did not open the GO-PRE, AREA3D or VIN-NBV full texts for budgets and metrics.
- I did not check the 2025 NBV taxonomy review by Abdulateef (ISPRS Open Journal of Photogrammetry and Remote Sensing), mentioned in search results.

## Q2. Who else reports "views to reach X % of a reference quality"? How do they define the reference, choose the threshold and handle censoring?

### Takeaway
"Views to reach X % coverage" exists, but in absolute coverage terms: BENBV-Net (2024) reports views to first reach 50/80/90 % coverage, and HOF networks (2019) report views for 70/80/90 %. Normalising quality to a dense reference capture of the same object exists:
- ObjView-Bench's NSC divides by a Tammes-360 dense reference.
- The UAV-g 2025 study reports coverage relative to a traditional flight plan.
- Scott et al. 2003's efficiency vs a reference plan is the classical precedent.

I found no paper that combines both: views-to-threshold where the threshold is a fraction of a dense-reference quality. No paper I found handles censoring (runs that never reach the threshold) explicitly with survival-style methods. Thresholds are chosen by convention (80/90 %), not justified statistically.

### Cited Findings
- **BENBV-Net / "Boundary Exploration of Next Best View Policy in 3D Robotic Scanning"** (arXiv 2412.10444, 2024) [snippet]: defines the number of views needed to first reach or exceed 50 %, 80 % and 90 % coverage. Random baselines need about 10 views (3D Repository) and about 13 (ShapeNet) to reach 90 %, and the proposed policy needs 7 on 3D Repository. The same method is a baseline in ObjView-Bench. — [arXiv](https://arxiv.org/pdf/2412.10444)
- **Higher Order Function Networks for View Planning** (arXiv 1910.02066) [snippet]: reports viewpoint counts to reach 70/80/90 % surface coverage, for example about 9 views for 90 % on a mug. — [arXiv](https://arxiv.org/pdf/1910.02066)
- **NBV-Net** (arXiv 1905.05833) [snippet]: uses 80 % coverage as the stop criterion; does not report a views-to-90 % count. — [arXiv](https://arxiv.org/html/1905.05833v1)
- **GenNBV** [snippet]: reports coverage at a fixed budget (for example 97.12 % at 20 views) and coverage AUC, deliberately not views-to-threshold. — [arXiv](https://arxiv.org/html/2402.16174v2)
- **ObjView-Bench NSC** [read]: the reference is the fused coverage of a dense `tammes_360` set *under the same reachability constraint*, so "100 %" means "as good as a dense capture can do here". This is the same normalisation logic as N@q's F_ref. — [HTML v2](https://arxiv.org/html/2605.10707v2)
- **ObjView-Bench d_sat** [read]: views at which a fitted lognormal-CDF coverage curve enters a sustained low-gain regime (ΔN = 10, window 20, ε = 0.1 % of surface). Objects with d_sat > 128 are routed to a separate "slow-saturation" pool. **This is effectively handling censoring by exclusion or stratification, not estimation.** — [HTML v2](https://arxiv.org/html/2605.10707v2)
- **UAV-g 2025 (Wang, Alsadik, Nex)** [read]: reference = a traditional flight plan reconstructed with the same Metashape pipeline. Reports 90 % coverage relative to it, with a 37.5 % efficiency gain. — [ISPRS Annals](https://isprs-annals.copernicus.org/articles/X-2-W2-2025/207/2025/isprs-annals-X-2-W2-2025-207-2025.pdf)
- Iterative SfM view planning (Remote Sensing 2020, doi 10.3390/rs12132169) [snippet]: a field test on a water tank used 63 % fewer photographs than a comparable manual flight. This is an "image savings vs reference capture" figure. — [MDPI](https://doi.org/10.3390/rs12132169)
- "Bag of Views" NBV (arXiv 2307.05832) [snippet]: claims quality reconstructions using down to 5 % of the baseline view count. — [arXiv](https://arxiv.org/html/2307.05832)
- Droneulator (Swindell et al.; arXiv 2605.23386, May 2026) [read][pre]: COLMAP on 18/36/54 simulated UAV images gives 6.5k/34.8k/79.1k dense points, with diminishing returns from 36 to 54. It also uses a single RL seed, which the authors flag as a limitation. — [arXiv HTML](https://arxiv.org/html/2605.23386)
- COLMAP needs a minimum number of views: FOCUS (arXiv 2502.06367) [snippet] reports that COLMAP has the highest view requirement, with a significant accuracy drop and outright failures below about 15 views. — [arXiv](https://arxiv.org/pdf/2502.06367)
- Validating COLMAP output: "Hold-Out Self-Validation Cannot Certify the Accuracy of Photogrammetric Reconstructions" (arXiv 2607.24852) [snippet] reports a standard score stuck at 1.00 across models whose error differed 13-fold. — [arXiv](https://arxiv.org/pdf/2607.24852)
- The censoring search found no Kaplan-Meier or survival-analysis treatment in active perception or reconstruction. Right-censored budgets appear only in an active-learning paper, "Budget-constrained Active Learning" (arXiv 2510.12144) [snippet]. — [arXiv](https://arxiv.org/html/2510.12144v1)
- An active-perception survey (arXiv 2512.03687) [snippet] notes that many studies use a fixed action budget instead of a learned stop rule. — [arXiv](https://arxiv.org/pdf/2512.03687)

### Inferences
- N@q appears new in combining (a) views-to-threshold with (b) a threshold defined relative to a same-object dense reference with (c) a photogrammetric F-score. Each piece has a precedent:
  - (a) BENBV-Net, HOF networks.
  - (b) ObjView-Bench NSC, UAV-g 2025, Scott 2003.
  - (c) Tatarchenko 2019 and Tanks and Temples.
- Censoring is under-handled in the field. A defensible protocol for Kinetix:
  - Report N@q as right-censored at the budget cap.
  - Give the reach rate (fraction of runs reaching q·F_ref) next to N@q.
  - Summarise with a Kaplan-Meier median N@q, or the restricted mean (area over the reach curve up to the cap), rather than dropping unreached runs.
  - Report N@q at several q (for example 0.8/0.9/0.95), because the field chooses thresholds by convention.
  
  The restricted mean equals a coverage-AUC-like quantity, which links to GenNBV and SCONE.
- Because COLMAP fails below about 15 views on some objects (FOCUS) and F-score is noisy, N@q curves will be non-monotone and step-like. Use "first reach and stay above for m further views", or a fitted curve like ObjView-Bench's lognormal-CDF, to avoid single-view flukes.

### Gaps
- I did not verify the BENBV-Net and HOF numbers in the PDFs (snippet only).
- I did not re-open Scott et al. 2003 or Smith et al. 2018 for their exact reference-plan definitions; I relied on the task context.
- I found no paper that justifies a specific q (for example 0.9) statistically.

## Q3. Has anyone measured how NBV / active-reconstruction rankings change between sim tiers or between sim and real flight? Any rank-correlation results?

### Takeaway
Not for NBV or active reconstruction, as far as I found. Two candidates fall short:
- ObjView-Bench reports Spearman and Kendall rank stability, but only of **object difficulty** under protocol changes (pool size, radius), not of method rankings across tiers. Its real UR5e replay has only a few reachable views, and I could not confirm a rank comparison.
- A 2026 review of UAV trajectory and camera planning explicitly says a staged sim-to-real evaluation ladder is "suggested but not yet established".

Sim-vs-real rank agreement is measured rigorously in other domains:
- Navigation: Kadian SRCC.
- Manipulation: SIMPLER MMRV/Pearson, and 2026 real-to-sim follow-ups.

These supply the metrics K-D would borrow. **K-D appears unclaimed for view planning or photogrammetry.**

### Cited Findings
- **ObjView-Bench protocol-sensitivity rank correlations** (object-difficulty rankings, not methods) [read]:
  - 64 vs 128 candidates: Spearman ρ = 0.9853, Kendall τ_b = 0.9266, median rank shift 3.44 %, top-20 % overlap 90.59 %.
  - 192 vs 128: ρ = 0.9911, τ_b = 0.9508.
  - Radius 2.7 vs 3.0: ρ = 0.9932, τ_b = 0.9616.
  - Radius 3.3 vs 3.0: ρ = 0.9934, τ_b = 0.9623.
  - A sequential-fusion diagnostic (Table 13) shows the nearest and farthest traversal orders swapping rank under clean data.
  
  — [HTML v2](https://arxiv.org/html/2605.10707v2)
- ObjView-Bench method rankings shift with protocol: NBV-Net ranks 2nd at K=5 whole (NSC 0.978) but collapses to 0.472 at K=5 quarter, and all methods tie at K=30 [read]. So deployment constraints change rankings, and budget saturation erases them. — [HTML v2](https://arxiv.org/html/2605.10707v2)
- **Kůdela, J. (2026), "A Review of Joint UAV Trajectory and Camera Orientation Optimization", *Information* 17(9):911** (MDPI, peer-reviewed) [read]:
  - Defines a deployment loss Δ_SR = E[J_real] − Ĵ and warns that "a scalar difference can hide compensating failures". It recommends a vector of discrepancies (path cost, coverage/visibility, camera pose, constraint violations).
  - "Agreement between simulation and hardware at one level does not imply agreement at the others" (geometric visibility vs perceptual usability vs task success).
  - Proposes a staged validation path: SITL → HIL flight controller → HIL gimbal → indoor flight → outdoor.
  - Says multi-fidelity ideas "suggest, but do not yet establish for joint UAV–camera planning, an evaluation ladder".
  - Names "fidelity bias", where low fidelity rejects candidates whose advantage appears only at higher fidelity.
  - Simulators cited: AirSim, Flightmare, FlightGoggles, Agilicious, 3DGS digital twins.
  - Of 62 direct studies, 41 report both sim and hardware validation, 14 sim only, 7 hardware only.
  
  — [MDPI](https://www.mdpi.com/2078-2489/17/9/911), DOI [10.3390/info17090911](https://doi.org/10.3390/info17090911)
- **Kadian et al., Sim2Real Predictivity** (RA-L 2020; arXiv 1912.06321) [snippet]:
  - SRCC = Pearson correlation of sim vs real metrics across models.
  - CVPR19 Habitat challenge settings: SRCC 0.18 for success. The cause was simulated corner-cutting through non-navigable space.
  - The paper notes that rank correlation could be used instead.
  
  — [arXiv](https://arxiv.org/html/1912.06321v1)
- **SIMPLER** (Li et al., arXiv 2405.05941, CoRL 2024) [snippet]: introduces Mean Maximum Rank Violation (MMRV) because Pearson captures only linear fit. MMRV averages each policy's worst-case rank violation, and 0 means no rank violations vs real. About 1,500 episodes each in real and sim. Per-task r and MMRV values are in the repo. — [arXiv](https://arxiv.org/html/2405.05941v1), [project](https://simpler-env.github.io), [code](https://github.com/simpler-env/SimplerEnv)
- "A Practical Recipe Towards Improving Sim-and-Real Correlation for VLA Evaluation" (arXiv 2606.10366, 2026) [snippet]: reports Spearman, Pearson and MMRV together. — [arXiv](https://arxiv.org/pdf/2606.10366)
- **Verma et al., "Measuring Asset and Scene Reconstruction Effects in Real-to-Sim Robot Evaluation"** (arXiv 2610.00731, Sep/Oct 2026) [read][pre]:
  - 2 policies × 5 tasks = 10 cells, 20 runs per cell.
  - Authored reconstruction: Pearson r = 0.90, mean score error 6.97 pp. Default open-source recipe: r = 0.51, error 17.54 pp.
  - **Shows that sim fidelity (asset/scene reconstruction) materially changes sim-real agreement.** Harness and per-trial scores released.
  
  — [arXiv](https://arxiv.org/abs/2610.00731), [code](https://github.com/Kaedim/yam-sim-harness-oss)
- A reconstruction-based simulator (named in a search summary among ReVeal 2609.23910, YUBI-Real2Sim 2610.17521 and Agentic RSR 2610.10479) reported MMRV = 0.000, with r = 0.98 and 0.99 on two tasks [snippet]. **Which paper it is was not confirmed.** — [ReVeal](https://arxiv.org/pdf/2609.23910), [YUBI-Real2Sim](https://arxiv.org/html/2610.17521)
- UAV reconstruction planners validated in both AirSim and real flight, but without a matched sim-vs-real gap or rank analysis [snippet]:
  - AeroTraj/ARES (arXiv 2104.08634): about 10 cm accuracy; AirSim error attributed to SLAM — [arXiv](https://arxiv.org/pdf/2104.08634)
  - Onboard flying-camera view planning (arXiv 2308.00134): metric correlated with reconstruction quality in sim — [arXiv](https://arxiv.org/pdf/2308.00134)
  - PredRecon (arXiv 2302.04488): AirSim only, F-score — [arXiv](https://arxiv.org/pdf/2302.04488)
- Within-sim predictor-vs-outcome rank check [snippet]: "Learning Reconstructability for Drone Aerial Path Planning" (arXiv 2209.10174) reports Spearman correlation between predicted reconstructability and actual reconstruction quality. This is sim only, not cross-tier. — [arXiv](https://arxiv.org/html/2209.10174v1)

### Inferences
- K-D (method-ranking Kendall τ plus image-savings change across T0 → T1 → T2 → T3) has no direct precedent in view planning or photogrammetry. The closest are:
  - Kadian (navigation, Pearson SRCC).
  - SIMPLER (manipulation, MMRV).
  - Verma et al. 2026 (fidelity ablation changes r from 0.51 to 0.90).
  - ObjView-Bench (Kendall τ_b for protocol sensitivity of object difficulty).
  
  K-D can cite all four as methodology and the Kůdela 2026 review as stating the gap.
- Report Kendall τ_b, Spearman ρ, Pearson r (SRCC) and MMRV together, because each catches a different failure.
- With few methods (for example 5-8), Kendall τ has very wide CIs. Bootstrap over objects (and seeds), report the CI on τ, and also report pairwise "does A still beat B" agreement.
- ObjView-Bench's K=30 tie suggests rankings at loose budgets carry no information. K-D should measure rank stability at the budget or threshold where methods actually differ, for example around N@0.9, not at saturation.

### Gaps
- I could not read ObjView-Bench Appendix G, so I do not know whether it reports sim-to-real method-ranking agreement on the UR5e.
- I did not verify the exact SIMPLER r/MMRV values or the Kadian RA-L details beyond the snippet.
- I found no study comparing the same NBV or photogrammetry flight plan in AirSim, Flightmare or Isaac Sim against a real flight with a matched metric.

## Q4. What statistical practice do recent active-perception / view-planning benchmarks use, and is there NBV work on Isaac Sim + PX4 SITL?

### Takeaway
Statistical practice is weak:
- ObjView-Bench averages over 528 hidden objects from a single start view, with no seeds, CIs or bootstrap seen.
- Active View Selector reports single values.
- Droneulator uses one RL seed.
- Only the robot-manipulation real-to-sim papers report per-cell trial counts (20 per cell) and correlation metrics.

I found no NBV or active-reconstruction paper on Isaac Sim + PX4 SITL with Pegasus. Isaac-family use for NBV is GenNBV (Isaac Gym, Crazyflie-like drone without PX4) and AGILE-GS (Isaac Sim robot-arm lab). Drone NBV work otherwise uses AirSim or Blender.

### Cited Findings
- ObjView-Bench [read]:
  - Single start view, object-averaged metrics.
  - Dispersion statistics are kept for full tables "when needed".
  - The multi-object diagnostic uses one layout seed per object count.
  - I saw no CIs or bootstrap in the sections read.
  
  — [HTML v2](https://arxiv.org/html/2605.10707v2)
- Active View Selector [read]: no seeds, repeated runs, variances or CIs; per-scene tables plus a mean. — [arXiv HTML](https://arxiv.org/html/2506.19844v1)
- Droneulator [read]: a single-seed SAC run, which the authors call a limitation. It contrasts itself with Isaac Sim, which it marks as not having PX4 in its feature table, and with AirSim and Flightmare. — [arXiv HTML](https://arxiv.org/html/2605.23386)
- Verma et al. 2026 [read]: 20 runs per cell, Pearson r and mean score error, scored by a third-party evaluator against the same real trials. — [arXiv](https://arxiv.org/abs/2610.00731)
- GenNBV [snippet]: Isaac Gym, Houses3K/OmniObject3D. — [GitHub](https://github.com/zjwzcx/GenNBV)
- AGILE-GS [snippet]: Isaac Sim embodied protocol with a robot-arm lab digital twin. — [arXiv](https://arxiv.org/html/2609.34176)
- Pegasus Simulator (arXiv 2307.05263, v2 Apr 2024) [snippet]: an Isaac Sim extension for multirotors with PX4 SITL/HITL. I found no NBV paper built on it. — [arXiv](https://arxiv.org/html/2307.05263v2)
- Other drone active reconstruction [snippet]: SOAR (arXiv 2409.02738, heterogeneous UAVs, exploration plus photographing) and ExploreGS (2025, onboard camera-only 3DGS, sim plus real; simulator not identified). — [SOAR](https://arxiv.org/pdf/2409.02738)
- UAV-g 2025 [read]: uses Blender rendering and Metashape, not a flight simulator. — [ISPRS Annals](https://isprs-annals.copernicus.org/articles/X-2-W2-2025/207/2025/isprs-annals-X-2-W2-2025-207-2025.pdf)
- Note: a search for "Isaac Sim PX4 NBV" returned the project's own repo (`akashshingha850/kinetix`) as the closest hit. That is self, not prior work.

### Inferences
- Rigorous statistics would be a differentiator for Kinetix:
  - Stratified bootstrap CIs over objects × start views × seeds (Agarwal et al. 2021).
  - Censoring-aware N@q.
  - CIs on Kendall τ.
  
  The field's bar is low: single start view, single seed, no CIs.
- T2 (Isaac Sim + Pegasus + PX4 SITL + simulated ZED) appears to be the first NBV or photogrammetry evaluation tier on a full autopilot SITL stack in Isaac Sim, based on my searches. That claim needs a final check.

### Gaps
- I did not search the IROS/ICRA 2025-2026 proceedings directly. Peer-reviewed Isaac Sim + PX4 reconstruction papers without an arXiv version could be missed.
- I did not check whether any benchmark uses rliable-style IQM or stratified bootstrap.
- I did not verify the ExploreGS simulator or venue.
