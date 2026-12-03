# Indoor room photogrammetry by an autonomous camera-only drone: update to the 2026-10-28 scoping review

Search date: 2026-12-02. Method: 9 web searches, 11 arXiv API keyword queries sorted by submission date (abs: fields; indoor/UAV/drone/reconstruction, photogrammetry+indoor, "active reconstruction", "view planning", "Gaussian splatting"+exploration, "motion blur"+UAV, SfM+"pose prior", coverage path+indoor), arXiv API metadata checks for 16 IDs, and Crossref checks for 2 DOIs.

**What was read and how deeply:**
- **Full HTML text:** Return-to-Home MAV 3DGS (arXiv 2610.04013), AGE-Capture (arXiv 2611.26048, first 100k of 111k characters), and ASIP-Planner (arXiv 2605.11119). Each was read through an LLM extraction prompt, not line by line.
- **Abstract only (arXiv API):** Matisse, GAVIS, Grech et al., OccamView, 2D GauSS-MI, TRACE, GO-PRE, R3-RECON, DroneTex, Doppelgangers++, the ICRA 2024 implicit indoor reconstruction paper, and RAVEN.
- **Not re-read:** ICON (DCE 2025). Its cells below come from the 2026-10-28 review.
- **No full text available:** Gao et al. (AutCon 2023), which is paywalled. Crossref confirms the title, venue and authors, but the record has no abstract.

"Peer-reviewed" below means the arXiv comment or journal_ref states acceptance, or a DOI resolves. arXiv "accepted" comments were not checked against the proceedings.

---

## Q1. What new indoor autonomous-drone reconstruction systems appeared in late 2026, and does any quantify photogrammetric accuracy vs a laser scan while minimising images or flight time?

### Takeaway
One important new real-UAV system appeared: **AGE-Capture** (arXiv 2611.26048, 2026-11-19, preprint). It flies autonomously in 6 real indoor scenes and stops itself when it judges the reconstruction complete, using on average 58.2 % of the mission-time budget in simulation. But it localises with **LiDAR** (FAST-LIO2 / FAST-LIVO2) and reports **only PSNR/SSIM/LPIPS**. It gives no geometric error against a scan or mesh and models no pose drift. No work found up to 2026-12-02 scores photogrammetric (geometric) accuracy against a laser scan while minimising images or flight time for a camera-only indoor drone.

### Cited Findings

**New work, 2026-07 to 2026-12-02 (preprints unless stated)**

- **AGE-Capture** (Jin, Bu, Frosi, Guo, Ren, Matteucci; Politecnico di Milano group; arXiv 2611.26048, 2026-11-19, preprint, 18 pp.). Read in full.
  - **What it does:** active capture for real UAVs. A "renderability" state scores candidate views, "reconstruction-frontier viewpoints" drive region screening and **autonomous termination**, and planning is hierarchical and dynamics-aware with asynchronous event-driven capture. [arXiv abs](https://arxiv.org/abs/2611.26048)
  - **Simulation results:** across 10 indoor and outdoor Habitat scenes, PSNR is 3.30–3.53 dB higher than online baselines (ActiveGS, TRACE), using **58.2 % of the common mission-time budget**, with 91.0–93.3 % lower peak GPU memory. Mean PSNR is 25.53 dB vs 22.00 dB (ActiveGS) and 22.23 dB (TRACE). [arXiv abs](https://arxiv.org/abs/2611.26048); [full text](https://arxiv.org/html/2611.26048)
  - **Real platform:** Jetson Orin NX 16 GB, CUAV Nora FC, **Livox MID-360 LiDAR-IMU** and a Hikrobot RGB camera (1920×1200, 10 Hz, **fixed 2 ms exposure**). Onboard localisation is FAST-LIO2. Offline camera poses come from FAST-LIVO2 refined in GLUEMAP. The paper mentions no GNSS or mocap and **does not model pose error or drift**. [full text](https://arxiv.org/html/2611.26048)
  - **Real scenes:** 9 in total. Six are indoor (Workshop, Office, Hall 1, Hall 2, Garage, Gym) and three outdoor. Scene sizes are not reported. Capture lasted 132.2–278.9 s, with 49–115 "event frames" per scene (RGB sampled at 2 Hz). Evaluation uses 100 random non-event images. Real-world PSNR ranges from 18.30 to 28.74 dB. Real flights were capped at 1.0 m/s speed, 0.5 m/s² acceleration and 2.0 rad/s yaw rate. [full text](https://arxiv.org/html/2611.26048)
  - **Metrics and reconstruction:** PSNR, SSIM and LPIPS only. There is **no cm/Chamfer error against a mesh or TLS**. Real reconstruction is offline 3DGS (30k iterations) with LiDAR points projected to depth maps for Gaussian initialisation and depth supervision. [full text](https://arxiv.org/html/2611.26048)
  - **Budget knob:** raising the termination threshold τ_fine from 0.10 to 0.15 cuts mission time 31.7–42.4 % at a cost of 0.63–1.31 dB PSNR. This is an explicit quality-vs-time trade-off, but in rendering terms. A panoramic camera instead of a pinhole adds 3.08 dB and cuts mission time from 559.2 s to 229.8 s. [full text](https://arxiv.org/html/2611.26048)
  - **Image count:** reported (117–593 views in sim) but **not minimised as an objective**. Pseudo-update cuts repeated observations: disabling it adds 27.3 % matched observations. [full text](https://arxiv.org/html/2611.26048)
- **R3-RECON** (same group; arXiv 2601.07484, 2026-01, preprint). AGE-Capture builds on this renderability field over SE(3), which runs on a voxel map without radiance-field training. On Replica it beats active GS baselines "with matched view and time budgets". [arXiv abs](https://arxiv.org/abs/2601.07484)
- **Return-to-Home MAV 3DGS** (Krisshnakumar, Yang, Niinuma; arXiv 2610.04013, 2026-10-02; IROS 2026 per the earlier review, not re-checked). Read in full; it was already charted in the 2026-10-28 review. The full text resolves its "?" cells:
  - **Sensors and poses:** a simulated forward-facing RGB-D camera, with **Habitat ground-truth poses** and no VIO drift modelled. [full text](https://arxiv.org/html/2610.04013)
  - **Budgets and image count:** B = 80/120/180/240 s, with an RTH reserve of 0.1B. The number of images is **not reported**. [full text](https://arxiv.org/html/2610.04013)
  - **Metrics:** Coverage % and Error cm against the GT surface, with a 5 cm threshold, and no PSNR. Gibson results: ours 88.8 % / 6.27 cm, ActiveSplat 89.6 % / 4.85 cm, ActiveGS 70.4 % / 13.12 cm. [full text](https://arxiv.org/html/2610.04013)
  - **Real flight:** none. [full text](https://arxiv.org/html/2610.04013)
- **ASIP-Planner** (Jin, Xu, Shen, Han, Ye, Shimada; CMU; arXiv 2605.11119 v2; IROS 2026 per the earlier review). Read in full.
  - **Sensors:** a **D435i + Livox Mid-360 LiDAR** with LIO localisation (FAST-LIO2). Flights were real, in an office building and a tunnel. [full text](https://arxiv.org/html/2605.11119)
  - **Coverage and path:** the metric is the percentage of inspection-target surface observed (99.5–99.9 % for all methods). Path length is 209–291 m vs 312–425 m for FC-Planner and HCPP. Viewpoint count and flight time are not reported. [full text](https://arxiv.org/html/2605.11119)
  - **Images:** used for SAM segmentation and YOLO crack detection, **not SfM**, with no geometric accuracy against GT. [full text](https://arxiv.org/html/2605.11119)
- **2D GauSS-MI** (Xie & Pan; arXiv 2609.21516, 2026-09-18, preprint). A 2DGS active-reconstruction successor of GauSS-MI. It uses a probabilistic reliability model for each 2D splat that depends on the viewing direction, plus mutual information that uses surface orientation. It reports a balance of visual and geometric quality on 8 Replica scenes, with RGB-D in simulation. [arXiv abs](https://arxiv.org/abs/2609.21516)
- **TRACE** (Zheng et al., JHU; arXiv 2608.02304, preprint). Treats active reconstruction as **ergodic coverage**, optimising the whole trajectory instead of greedy NBV. +1.5 dB PSNR on Replica. [arXiv abs](https://arxiv.org/abs/2608.02304)
- **OccamView** (Gao et al.; arXiv 2608.16499, preprint). Object-conditioned view selection for **frame-budgeted** active 3DGS (RGB-D). It improves completion across five frame budgets on Replica and MP3D. Its v3 comment says "The research method need to be further polished", so treat it as weak. [arXiv abs](https://arxiv.org/abs/2608.16499)
- **GO-PRE** (Song et al.; arXiv 2607.29037; ICML 2026 per the arXiv comment). NBV by predictive rendering entropy over a user-specified target-view manifold, "under limited capture budgets". [arXiv abs](https://arxiv.org/abs/2607.29037)
- **Matisse** (Yu, …, Carlone; MIT; arXiv 2609.38746, 2026-09-30, preprint). Training-free evidential information gain from a pretrained generative 3D model. It **unifies view acquisition and keyframe selection** under a compute budget and is object- or multi-object-scale. [arXiv abs](https://arxiv.org/abs/2609.38746)
- **GAVIS** (Xue, …, Dellaert, Tsiotras, Xu; arXiv 2605.30342, 2026-05-28, preprint). An anisotropic visibility field for 3DGS uncertainty, with real-time (200 FPS) uncertainty and active mapping by maximum information gain. [arXiv abs](https://arxiv.org/abs/2605.30342)
- **Grech et al., "Iterative Hybrid Discrete-Continuous Viewpoint Planning for UAV Photogrammetry"** (arXiv 2608.05718, 2026-08-06, preprint; the ID is verified via the arXiv API). It scores surface points with **photogrammetric heuristics (frontality, imaging distance, parallax, multi-view observation count)** and the view set by visibility, pairwise overlap and graph connectivity. It refines viewpoints with CMA-ES and removes redundant ones. It works from a proxy reconstruction and reports accuracy and completeness gains on three synthetic scenes (outdoor survey framing). [arXiv abs](https://arxiv.org/abs/2608.05718)
- **RAVEN** (Chen, Zhang, Jiang, Shen; HKUST; arXiv 2610.37111, 2026-10-27). Active SLAM for quadrotors under localisation uncertainty, trading exploration against active loop closure. Its target is the map and trajectory, not photogrammetry. It was already in the review; the ID is re-verified. [arXiv abs](https://arxiv.org/abs/2610.37111)

**Important earlier work the 2026-10-28 review missed**

- **Autonomous Implicit Indoor Scene Reconstruction with Frontier Exploration** (arXiv 2404.10218; **ICRA 2024** per journal_ref). Frontier exploration for coverage is combined with uncertainty-driven reconstruction views and an adaptive mode switch to save time. It was deployed on a UAV. It is an indoor explore-then-exploit precedent alongside Gao 2023. [arXiv abs](https://arxiv.org/abs/2404.10218)
- **Gao et al., hierarchical multi-UAV cooperative framework for infrastructure inspection and reconstruction** (*Control Theory and Technology*, 2024, DOI 10.1007/s11768-024-00202-0, verified via Crossref). It is the multi-UAV explore-then-exploit follow-up to Gao AutCon 2023. [Crossref/Springer](https://link.springer.com/article/10.1007/s11768-024-00202-0)
- **Gao et al., AutCon 2023.** Crossref confirms the authors Gao, Wang, Wang, Zhao, Zhai, Chen, Chen and a publication date of 2023-04. A secondary scholar-profile page says it was "examined in GPS-denied and cluttered indoor environment", with "centimeter-level positioning accuracy" and "reconstruction error within 3 cm". **This is unverified** against the paper, which is paywalled and was not read. [Crossref DOI 10.1016/j.autcon.2023.104753](https://doi.org/10.1016/j.autcon.2023.104753); [secondary profile](https://www.bohrium.com/scholar/512061e2/Ruoyu_Wang)
- **DroneTex: Aerial Path Planning for Urban Geometry and Texture Co-Capture** (Xiong et al., ACM TOG / SIGGRAPH Asia 2025, DOI 10.1145/3763292 per arXiv 2509.22227). A multi-objective planner that jointly maximises texture fidelity and geometric accuracy and minimises the number of views. It is outdoor and urban, and belongs with Smith, Plan3D and Liu in the review's "reconstructability heuristics" claim. [arXiv abs](https://arxiv.org/abs/2509.22227)
- **"From Photons to Physics: Autonomous Indoor Drones and the Future of Objective Property Assessment"** (arXiv 2508.01965, 2025). A perspective paper, not a method. It frames 3DGS-based active viewpoint selection and pose-error-aware uncertainty as future directions for indoor drones. [arXiv](https://arxiv.org/pdf/2508.01965)
- **Indoor Asset Detection in Large-Scale 360° Drone-Captured Imagery via 3DGS** (Tang & Zakhor, arXiv 2604.05316; CVPR 2026 workshop per the search snippet) and its 2024 predecessor (arXiv 2410.11285). Indoor 3DGS from **piloted** 360° drone video, with no planning. [arXiv](https://arxiv.org/abs/2604.05316)

### Charting the closest works against the Kinetix constraints

✓ = meets it, ✗ = does not, ? = not found in what was read. "Accuracy vs GT" means geometric error against a scan or mesh, not PSNR. Read depth is given in the last column.

| Work | Indoor, no GNSS | Few images | Short flight | Camera only | Depth used | Photogrammetric output | Real flight | Accuracy vs GT | Read |
|---|---|---|---|---|---|---|---|---|---|
| AGE-Capture, arXiv 2611.26048 (preprint) | ✓ 6 indoor scenes (LIO, not VIO) | partial: counts reported, redundant observations pruned, not minimised | ✓ self-termination, 58.2 % of budget (sim) | ✗ Livox MID-360 | LiDAR / depth for exploration; LiDAR depth for 3DGS init and supervision | 2DGS/3DGS (not SfM) | ✓ 9 scenes | ✗ PSNR only | full (100k/111k) |
| RTH MAV 3DGS, arXiv 2610.04013 (IROS 2026) | ✓ (sim, GT poses) | ? not reported | ✓ hard flight-time budget + RTH | ✗ RGB-D | TSDF scaffold for navigation; RGB-D into 3DGS | 3DGS | ✗ | ✓ cm error + coverage vs GT surface (sim) | full |
| ICON drone, BuildSys 2024 / DCE 2025 | ✓ VIO | ✗ | ✗ | ✓ D435i + GoPro | RGB-D for navigation; mono depth prior | COLMAP + planar 3DGS | ✓ 3 rooms | ✓ vs TLS 5–7 cm | full (2026-10-28, 100k chars) |
| ASIP-Planner, arXiv 2605.11119 (IROS 2026) | ✓ (LIO) | ? | path 209–291 m vs 312–425 m | ✗ Mid-360 + D435i | occupancy map | ✗ (inspection, detection) | ✓ office + tunnel | ✗ | full |
| Gao et al., AutCon 2023 | ✓ | ? | explore-then-exploit | ? | ? | scene reconstruction | ✓ | "within 3 cm" (secondary, unverified) | metadata only |
| Implicit indoor recon + frontier, ICRA 2024 (2404.10218) | ✓ indoor | ? | adaptive mode switch to save time | ? | ? | implicit neural | ✓ UAV deployment | ? | abstract |
| 2D GauSS-MI 2609.21516 / TRACE 2608.02304 / OccamView 2608.16499 / R3-RECON 2601.07484 | indoor (Replica, sim) | frame / view budgets (OccamView, R3-RECON) | ? | ✗ RGB-D | ✓ | 2DGS/3DGS | ✗ | 2D GauSS-MI: geometric quality; others: PSNR / completion | abstract |
| Grech et al. 2608.05718 | ✗ outdoor / synthetic | ✓ redundant viewpoints removed | ? | ✓ RGB | ✗ | photogrammetry | ✗ synthetic | ✓ accuracy / completeness | abstract |

### Inferences
- AGE-Capture is the new nearest competitor on **"short flight, real UAV, autonomous termination"**, and it covers indoor halls, offices and a gym. A Kinetix room paper can no longer claim "first real-UAV active capture that decides when it is done" or "reconstruction-driven termination". The distinguishing axes left are camera-only VIO (no LiDAR), **geometric** accuracy against TLS or a mesh rather than PSNR, and explicitly minimising images at a target accuracy.
- RTH's full text shows its "error" is a cm surface error against the GT mesh, but with ground-truth poses. So a drift-free sim gives about 3–6 cm in apartments. This is a useful lower bound and a contrast to ICON's real 5–7 cm against TLS with VIO.
- The active-GS field (TRACE, 2D GauSS-MI, OccamView, GO-PRE, Matisse, GAVIS) is moving toward **budgeted** acquisition (frame budgets, ergodic trajectories, keyframe selection). Every one of these works is simulated RGB-D with GT poses, judged by rendering or completion. A frame budget is now standard vocabulary, so Kinetix should frame N@q against these.

### Gaps
- The last 11k characters of AGE-Capture (likely appendix or tables) were not read. Indoor scene sizes are not reported in the paper.
- The Gao AutCon 2023 full text is paywalled. Its "3 cm" figure comes only from a secondary profile page.
- No IROS 2026 / CoRL 2026 proceedings table of contents was searched directly. Only arXiv and web search were used, so peer-reviewed-only papers without preprints may be missed.
- Acceptance claims made only in arXiv comments (GO-PRE at ICML 2026; IROS 2026 for RTH and ASIP) were not checked against the proceedings.

---

## Q2. Has anyone studied acquisition geometry (distance/GSD, parallax, overlap, speed) vs accuracy under VIO drift indoors?

### Takeaway
No. No study was found that varies distance/GSD, parallax, overlap or speed and measures SfM/MVS geometric accuracy in a **room** under **VIO** poses. The new photogrammetric-heuristic planner (Grech et al., 2608.05718) and DroneTex are outdoor or synthetic. Drift-aware work (RAVEN) targets map and trajectory consistency. VIO-aided SfM work exists but does not vary acquisition geometry.

### Cited Findings
- Grech et al. score views by **frontality, imaging distance, parallax and multi-view observation count**, and score view sets by **pairwise overlap and graph connectivity**. They evaluate on three synthetic scenes from a proxy reconstruction (outdoor UAV survey). [arXiv 2608.05718](https://arxiv.org/abs/2608.05718)
- AGE-Capture fixes exposure at 2 ms and reports that event-frame median angular speed was **32.1–53.3 % lower** than across all RGB frames. The authors say lower angular speed at acquisition "helps reduce rotational displacement during exposure". Achieved linear speeds are not reported (cap 1.0 m/s), and blur is not linked to geometric accuracy. [full text](https://arxiv.org/html/2611.26048)
- RTH uses Habitat GT poses and states that RTH feasibility is "map-relative" with no VIO drift modelled. [full text](https://arxiv.org/html/2610.04013)
- **VIO-aided SfM** (Jiang et al., arXiv 2101.09657; venue not verified) initialises camera poses from VIO and then runs SfM. Per the search snippet, it reports better accuracy than SfM or VIO alone. It notes that plain COLMAP **merged two floors with similar appearance**, an aliasing failure, and struggled where matches were sparse. [arXiv 2101.09657](https://arxiv.org/pdf/2101.09657); snippet only, not read.
- FlyMeThrough reports that COLMAP struggled on building-scale indoor scenes because of cumulative drift and no loop closure, with errors spreading through large, repetitive spaces. A commercial tool coped better. [arXiv 2508.20034](https://arxiv.org/pdf/2508.20034); search snippet only.
- **Doppelgangers++** (Xiangli, Cai, Chen, Byrne, Snavely; **CVPR 2025**, open-access PDF confirmed). A classifier on MASt3R decoder features prunes doppelganger edges from the COLMAP scene graph before SfM. Training adds everyday scenes beyond landmarks, and the paper says the earlier Doppelgangers fails "to generalize to domains beyond landmarks (e.g., to office buildings)". [arXiv 2412.05826](https://arxiv.org/abs/2412.05826); [CVPR 2025 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Xiangli_Doppelgangers_Improved_Visual_Disambiguation_with_Geometric_3D_Features_CVPR_2025_paper.pdf)
- Motion blur and rolling shutter in UAV photogrammetry are studied **outdoors only**:
  - The Pix4D ISPRS rolling-shutter paper (Vautherin et al., ISPRS Annals 2016; authors and venue from memory, **unverified**) shows that rolling-shutter modelling matters at survey speeds. [PDF](https://assets.ctfassets.net/go54bjdzbrgi/63gbWFoaLC0Uow2Yq2K4yg/c8f3077d7acee00cc2649d16859f22de/pix4d-isprs-paper-rolling-shutter-final-edited.pdf)
  - A two-step rolling-shutter correction (ISPRS J. P&RS 2019, S0924271619302849, authors not verified) reports 30–60 % better 3D accuracy in block configuration and 15–25 % in corridor configuration. [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0924271619302849); figures from a search snippet.
  - Sieberth et al., "Motion blur disturbs" (ResearchGate; venue not verified) is the motion-blur-in-photogrammetry reference the earlier review could not verify. It is still unverified. [ResearchGate](https://www.researchgate.net/publication/269727226_Motion_blur_disturbs_-_the_influence_of_motion-blurred_images_in_photogrammetry)
- The arXiv query `"motion blur" AND UAV` (most recent first) returned only detection, tracking and event-camera papers, with no photogrammetry-accuracy study, in 2026. [arXiv API query](https://export.arxiv.org/api/query?search_query=abs:%22motion+blur%22+AND+abs:UAV&sortBy=submittedDate&sortOrder=descending)

### Inferences
- Gap 1 (geometry vs accuracy indoors under drift) and gap 5 (speed vs blur indoors) from the 2026-10-28 review **remain open**. Grech et al. are the closest methodological neighbour: the same heuristic list as Kinetix's planner, but outdoor, synthetic and with GNSS-free questions unaddressed. Cite them as the newest example of "reconstructability heuristics are taken".
- AGE-Capture's choice to capture at low angular speed is a design heuristic, not a measured accuracy-vs-speed curve. Kinetix can cite it as motivation.
- Repetitive interiors are a documented COLMAP failure mode (floors merged; repetitive spaces). Known-pose SfM with VIO priors plus Doppelgangers++ pruning is a defensible pipeline choice, but nobody has measured its effect for a drone in a room.

### Gaps
- No full-text check of Jiang et al. 2101.09657 or of the FlyMeThrough failure claims; both rest on search snippets.
- No ISPRS Archives search was made for 2025–2026 indoor UAV photogrammetry accuracy studies (e.g., ISPRS GSW 2025). The ISPRS hit on Doppelgangers in an archives volume (XLVIII-1-W4-2025-95) was not opened.

---

## Q3. Any new results on using stereo depth for planning vs for reconstruction indoors?

### Takeaway
Nothing new isolates this. The 2026 systems split the roles in the same way: range data (LiDAR or RGB-D) drives **exploration and navigation**, and RGB drives the **reconstruction utility**. Depth then re-enters as 3DGS initialisation or supervision. No work keeps the planner fixed and ablates depth as a reconstruction input against mono, and none uses a passive stereo camera such as the ZED.

### Cited Findings
- AGE-Capture "decoupl[es] geometric exploration from reconstruction observations" through a "unified camera-ray interface". Range sensors give geometry, free space, candidate generation and feasibility, while RGB rays update the renderability state. In real flights, LiDAR points projected to depth maps give Gaussian initialisation and depth supervision. [arXiv abs](https://arxiv.org/abs/2611.26048); [full text](https://arxiv.org/html/2611.26048)
- AGE-Capture's sensor-adaptability study varies range sensor and camera model. The reported numbers compare panoramic with pinhole RGB (+3.08 dB, 559.2 s → 229.8 s). No mono-vs-depth reconstruction ablation was found in the part read. [full text](https://arxiv.org/html/2611.26048)
- RTH fuses depth into a TSDF/occupancy scaffold for collision checks, a Voronoi roadmap and free-space carving. Posed RGB-D frames feed 3DGS, but the paper does not detail how depth enters the optimisation. [full text](https://arxiv.org/html/2610.04013)
- ASIP-Planner attributes coverage gaps in the office flight to **windows and transparent doors that the RGB-D sensor could not reliably observe**. This is a documented indoor depth-sensing failure that affects planning. [full text](https://arxiv.org/html/2605.11119)
- 2D GauSS-MI and OccamView use RGB-D observations both to build the map and for view scoring, with no depth ablation. [2609.21516](https://arxiv.org/abs/2609.21516); [2608.16499](https://arxiv.org/abs/2608.16499)

### Inferences
- Gap 3 ("what stereo depth is for in room photogrammetry") **remains open**, and it is sharper now that AGE-Capture has made "range for exploration, RGB for reconstruction" the explicit design. A Kinetix ablation would be new on two counts: using stereo depth (not LiDAR) in both roles, and scoring geometric accuracy (not PSNR).

### Gaps
- No 2026 paper was found evaluating ZED or other passive-stereo depth as an SfM/MVS/3DGS prior indoors on a drone. The 2024 RAS ZED 2i depth-accuracy paper remains the sensor reference.

---

## Q4. Is the open research question from the 2026-10-28 review still open?

### Takeaway
**Yes, with one more claim taken and two citations to add.** The question is: which acquisition variables govern photogrammetric accuracy of a room for a camera-only, VIO-only drone, and what is the fewest-images / shortest-flight acquisition that reaches a stated accuracy? Every component is still unmet in combination:

- no real camera-only VIO indoor system minimises images or flight time against **geometric** accuracy vs TLS;
- no study of acquisition geometry vs accuracy under VIO drift indoors;
- no depth-role ablation;
- no indoor blur-vs-speed curve.

### Cited Findings
- **ICON**: VIO, real flights, accuracy vs TLS, but neither images nor flight time is minimised. [DCE 2025](https://doi.org/10.1017/dce.2025.10017) (charted in the 2026-10-28 review)
- **AGE-Capture**: real flights with self-termination and time efficiency, but LiDAR-based and PSNR only. [arXiv 2611.26048](https://arxiv.org/abs/2611.26048)
- **RTH**: flight-time budget with cm error vs GT, but sim with GT poses. [arXiv 2610.04013](https://arxiv.org/html/2610.04013)
- **ASIP-Planner**: real indoor coverage with shorter paths, but LiDAR and no reconstruction accuracy. [arXiv 2605.11119](https://arxiv.org/html/2605.11119)
- **Grech et al.**: photogrammetric distance/parallax/overlap heuristics, but outdoor and synthetic. [arXiv 2608.05718](https://arxiv.org/abs/2608.05718)

### Inferences
- **Add to the "claims taken" table:**
  - "Autonomous, reconstruction-driven termination / efficient capture on a real UAV indoors": AGE-Capture (preprint).
  - "Frame-budgeted active 3DGS": OccamView, R3-RECON, GO-PRE.
  - "Trajectory-level (non-greedy) active reconstruction": TRACE.
  - "Photogrammetric heuristic (distance/parallax/overlap/connectivity) viewpoint planning, 2026": Grech et al.
- **Baselines to consider:** AGE-Capture and TRACE are now the natural "efficient active capture" baselines, alongside FC-Planner-style coverage and ICON-style exploration. AGE-Capture's τ_fine sweep (time vs PSNR) is the nearest published analogue to a Kinetix images × time × accuracy Pareto front. Kinetix's version differs in reporting geometric error against TLS or a mesh, and in running without LiDAR.
- Repeat the arXiv sweep before G2. AGE-Capture appeared 13 days before this search, so the field is moving monthly.

### Gaps
- No search was made in Chinese-language venues or in IEEE Xplore early-access directly. RA-L / T-RO early-access papers without arXiv versions may be missed.
- Some recent arXiv results were judged on abstracts alone: OccamView, 2D GauSS-MI, TRACE, GO-PRE, Matisse and GAVIS. Any of them might include a real-UAV or geometric-error experiment not stated in the abstract.
