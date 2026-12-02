# Object-centric NBV / active reconstruction: update since 2026-10-08 (checked 2026-12-02)

Scope: status changes for the Kinetix watch list, plus new 2026 object-NBV / active-reconstruction work. Budget-limited pass (about 25 tool calls). Repo dates come from the GitHub API (`gh api repos/...`) on 2026-12-02. Items marked UNVERIFIED come only from search snippets. Nobody opened their arXiv pages.

## Q1. Which watch-list items released code/data or changed status?

### Takeaway
Three watch-list items changed in ways that matter. **ObjView-Bench** was accepted at **NeurIPS 2026** and released code and dataset on 2026-10-27, after our 2026-10-08 search. **Hestia** has public training code (Isaac Lab) and a public real-drone demo repo (MASt3R RGB-to-depth), updated 2026-11-11. **AREA3D** is confirmed as RGB-only, uses a **VGGT** backbone plus an InternVL VLM, has code, and has no real-robot experiments. ActMVS has code (ICRA 2026, scene-level Replica only). PUN is now ICLR 2026 with code.

### Cited Findings
**ObjView-Bench (Pan, Hu, Huang, Wingender, Bennewitz; Bonn; arXiv 2605.10707)**
- Accepted at NeurIPS 2026. The listing links the project page https://objview-bench.github.io/, code https://github.com/objview-bench/objview_bench, dataset https://github.com/objview-bench/objview_dataset and OpenReview https://openreview.net/forum?id=BOgzWFvn2S — [HRL Bonn publication page](https://www.hrl.uni-bonn.de/publications/2026/pan26objviewbench); [NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/139674)
- GitHub API: objview_bench was created 2026-10-27 and last pushed 2026-11-14. objview_dataset was created 2026-10-27 and last pushed 2026-11-06. Both postdate the 2026-10-08 search — [repo](https://github.com/objview-bench/objview_bench)
- The benchmark README lists oracle baselines (e.g. `oracle_greedy_nsc01`, run with `--max-visited-view-num 6`), C++/CUDA planners (Gurobi stack), learned planning networks **NBV-Net, MA-SCVP, BENBV**, PoinTr shape completion, a `Tammes_sphere` folder, and a render cache — [benchmark/README](https://github.com/objview-bench/objview_bench/tree/main/benchmark)
- Methods receive sequential **RGB-D** observations rendered from selected poses. Reachability is tested with "whole" and "quarter" sphere view spaces. Rankings change with difficulty, budget and reachability — [arXiv 2605.10707](https://arxiv.org/pdf/2605.10707)

**Hestia (Lu, Zhuang, Le, Xiao, Chang, Do, Sridhar, Lin; UTS + Brown; arXiv 2508.01014)**
- arXiv v4 is dated 15 May 2026. The title is now "Hestia: Voxel-Face-Aware Hierarchical Next-Best-View Acquisition for Efficient 3D Reconstruction". Comments say WACV 2026 accepted. The abstract claims ≥4% coverage gain, a 50% Chamfer Distance reduction, ≥12% better coverage at a 5-image budget, and "feasibility for real-world" NBV — [arXiv abs](https://arxiv.org/abs/2508.01014)
- Code is public at https://github.com/johnnylu305/Hestia-NBV (BSD-3, about 192 stars, last pushed 2026-03-01). It is RL-based and built on Isaac Lab 2.1 with Isaac Sim 4.5.0. The README has a Dec-2025 table of reproduced CR/CD results, e.g. Omni3D 96.9 / 4, and downloadable checkpoints — [Hestia-NBV repo](https://github.com/johnnylu305/Hestia-NBV)
- The real-world demo code is at https://github.com/johnnylu305/Hestia-NBV-Demo (last pushed **2026-11-11**). It covers "Hestia-NBV for next-best-view prediction and **MASt3R for RGB-to-depth conversion**" plus drone communication and control — [Hestia-NBV-Demo](https://github.com/johnnylu305/Hestia-NBV-Demo)
- The project page is https://johnnylu305.github.io/hestia_web/ (the `/hestia/` URL quoted on arXiv returned 404) — [repo README](https://github.com/johnnylu305/Hestia-NBV)
- A secondary summary says the real demo flies a Crazyflie with an RGB camera and MASt3R pointmaps. We had no quantitative real-world metric to check, so the earlier note "qualitative real results" stands — [search summary of arXiv PDF](https://arxiv.org/pdf/2508.01014)

**AREA3D (Xu, Gan, Gu, Li, Zhan, Pfister; Harvard VCG; arXiv 2512.05131)**
- Accepted at CVPR 2026: the CVF supplemental and the CVPR virtual poster 36395 exist — [CVPR poster](https://cvpr.thecvf.com/virtual/2026/poster/36395); [CVF supplemental](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Xu_AREA3D_Active_Reconstruction_CVPR_2026_supplemental.pdf)
- **Backbone confirmed:** "We adopt VGGT as our backbone feed-forward model". View selection uses VGGT per-pixel confidence. Input is **RGB**; depth is "optional" but no RGB-D experiment is run. The VLM in the paper cites InternVL3 — [arXiv HTML v2](https://arxiv.org/html/2512.05131)
- The code README uses **VGGT-Omega** weights (`facebook/VGGT-Omega`, `vggt_omega_1b_512.pt`) and **InternVL2.5-8B**. These differ from the paper's VGGT / InternVL3, so the release and the paper may use different models. Repo created 2025-11-27, last pushed 2026-08-26, 18 stars — [AREA3D repo](https://github.com/TianlingXu/AREA3D)
- Object-level runs use OmniObject3D in CoppeliaSim: single object, 5-object and 7-object tabletop, 4 initial views, budget T=25. Scene-level runs use Replica in Habitat, T=40. Metrics are **PSNR/SSIM/LPIPS only**, rendered through PGSR 3DGS; there is **no Chamfer/F-score**. Baselines: random, uniform, naive VLM, AIR-Embodied, FisherRF. **No real-world experiments** — [arXiv HTML v2](https://arxiv.org/html/2512.05131)

**ActMVS (Pu, Han, Lian; PKU; arXiv 2606.01367)**
- The repo describes itself as the "Pytorch Implementation ... for ICRA 2026". It is MIT-licensed and has code (mapping/, planning/, simulator/, `active_reconstruction.py`, `generate_mesh.py`). It uses Replica in a forked habitat-sim, 2DGS rasterization and **MVSAnywhere** depth, with a default 600 s budget. The README says more instructions are "coming soon". Last pushed 2026-06-01 — [ActMVS repo](https://github.com/TrickyGo/ActMVS)
- It is scene-level only (Replica) and simulation only. It trails RGB-D ActiveGS on most metrics, with about 1200 s average runtime — [arXiv PDF](https://arxiv.org/pdf/2606.01367)
- Note: the ICRA 2026 claim comes from the authors' repo. We did not check it against an ICRA proceedings listing.

**PUN (Zhang, Xu, Zhang; arXiv 2506.14856)**
- Accepted at **ICLR 2026**. The repo news says it was accepted 2026-01-26 and that code and data were released 2026-03-02 — [ICLR 2026 poster](https://iclr.cc/virtual/2026/poster/10008352); [spring520/PUN](https://github.com/spring520/PUN)
- UPNet predicts an uncertainty map from a single image. The planner picks the highest-uncertainty candidate after filtering. The authors claim generalisation to novel categories without retraining — [arXiv 2506.14856](https://arxiv.org/pdf/2506.14856)

**VIN-NBV (Frahm et al., UNC; arXiv 2505.06219)**
- No change found. The latest version is v3 (25 Aug 2025). There is no venue in the comments and no code link; the project page is https://noahfrahm.github.io/VIN-NBVProjectPage. The authors claim about 40% lower error than Scan-RL and GenNBV — [arXiv abs v3](https://arxiv.org/abs/2505.06219v3)

### Inferences
- ObjView-Bench is now a peer-reviewed (NeurIPS 2026), public, object-centric discrete-view-pool benchmark. Kinetix's T0 replay should probably be reported on, or mapped to, its Tammes view space and budgets, or reviewers will ask why not. It is RGB-D-native, so Kinetix's RGB-only and mono-vs-stereo axis (K-B) stays distinct.
- AREA3D is the closest "feed-forward-3D-model-driven NBV" competitor to K-C. It uses VGGT confidence for view selection, but it is evaluated photometrically with no metric scale, no SfM anchoring and no robot. That leaves K-C (relative-depth model anchored to online SfM scale) and the "evaluated through unmodified COLMAP against GT meshes" claim intact.
- Hestia now has public RGB-only real-drone code (MASt3R depth on a Crazyflie). That makes it a must-cite, and possibly runnable, baseline on the same Isaac stack family. It weakens any claim that Kinetix is the "first RGB-only real-drone object NBV"; we found no quantitative real result versus scanned GT, so Kinetix's quantitative claim survives.

### Gaps
- Not re-checked this pass: GenNBV, MA-SCVP (now included inside ObjView-Bench), DM-OSVP++ (2504.11674), MACARONS, FisherRF, ActiveGS, NeRF Director, GraspView, Liu et al. 2022, Huang et al. 2017. We have no status change to report for them.
- Hestia v4: real-drone setup details and whether any real-world metric is reported were not checked in the PDF. The Crazyflie detail comes from a search summary.
- Is the AREA3D VGGT-Omega / InternVL2.5 release the same configuration as the paper? Unknown.
- ActMVS acceptance not checked in the ICRA 2026 program.

## Q2. New 2026 object-NBV / active-reconstruction papers, and which are closest to Kinetix

### Takeaway
Nothing new since 2026-10-08 hits Kinetix's exact combination: object-level, RGB-only, real PX4/Jetson drone, unmodified COLMAP, scanned GT. The new 2026 work splits into two groups. One is 3DGS-based NBV, mostly scene-level and RGB-D (AGILE-GS, GO-PRE at ICML 2026, OccamView withdrawn, OUGS). The other is UAV scene capture (AGE-Capture, Nov 2026, real flights, scene-level). AGE-Capture is the newest aerial work with real flights; ObjView-Bench and AREA3D stay the closest object-level works.

### Cited Findings
- **AGE-Capture** (Jin, Bu, Frosi, Guo, Ren, Matteucci; arXiv **2611.26048**, 19 Nov 2026, preprint, no venue):
  - Autonomous UAV capture for high-fidelity **scene** reconstruction. Views are scored by renderability, with reconstruction-frontier viewpoints for screening and termination, plus dynamics-aware hierarchical planning.
  - A unified camera-ray interface lets range sensors and RGB cameras share one pipeline.
  - In ten simulated scenes it reports +3.30–3.53 dB PSNR over online baselines, using 58.2% of the mission-time budget, and claims onboard closed-loop flight in **nine real scenes**.
  - Platform, PX4 use and code are not stated; no code link.
  - Source: [arXiv abs](https://arxiv.org/abs/2611.26048)
- **GO-PRE** (Song, Li, Li, He, Wang, Zhang; arXiv **2607.29037**, 31 Jul 2026; **ICML 2026**): NBV that maximises the reduction of predictive rendering entropy over a user-specified target-view manifold, computed in real time. The abstract does not state object vs scene, sensing or platform; no code link — [arXiv abs](https://arxiv.org/abs/2607.29037)
- **AGILE-GS** (Mollaei Khass, Motee; arXiv **2609.34176**, 28 Sep 2026, preprint):
  - Optimises an anchor pose on SE(3) by Riemannian gradient ascent on expected information gain, then builds a ridge-leverage shortlist. AGILE-GS+ adds Fisher information gain on that shortlist.
  - Claims 10–100x lower selection latency while matching baselines, and mentions "closed-loop embodied acquisition".
  - Sensing and datasets are not stated in the abstract; no code.
  - Source: [arXiv abs](https://arxiv.org/abs/2609.34176)
- **OccamView** (Gao et al.; arXiv **2608.16499**): **withdrawn** (v3, 23 Oct 2026). It was RGB-D, Replica/Matterport3D and 3DGS — [arXiv abs](https://arxiv.org/abs/2608.16499)
- UNVERIFIED (search snippets only):
  - **OUGS** (arXiv 2511.09397, Eurographics 2026): object-aware 3DGS uncertainty for active view selection — [arXiv PDF](https://arxiv.org/pdf/2511.09397)
  - **LiTe-GS** (arXiv 2609.30393): oracle-efficient 3DGS NBV — [arXiv PDF](https://arxiv.org/pdf/2609.30393)
  - **SA-ResGS** (arXiv 2601.03024) — [alphaXiv](https://www.alphaxiv.org/abs/2601.03024)
  - **Motion-Uncertainty-Aware NBV for Moving Object Reconstruction** (arXiv 2605.17593, RSS 2026 per snippet; Harvard REACT) — [arXiv abs](https://arxiv.org/abs/2605.17593)
  - **Receding-Horizon NBV for leaf surface reconstruction** (arXiv 2607.28995, UAV, IROS 2026 per snippet) — [arXiv](https://arxiv.org/html/2607.28995)
  - **DA-NBV** for ships at sea (arXiv 2608.08025) — [arXiv PDF](https://arxiv.org/pdf/2608.08025)
  - **Quality-guided UAV Surface Exploration** (arXiv 2511.20353, v3 May 2026) — [arXiv](https://arxiv.org/html/2511.20353)
- A search for VGGT/feed-forward-driven NBV found nothing new beyond AREA3D. Neighbours (EO-VGGT 2607.00417, TALO 2512.02341) are not NBV — [search: arXiv 2507.14501 survey, 2512.02341](https://arxiv.org/pdf/2512.02341)

### Inferences
- **Closest to Kinetix overall:**
  1. Hestia: object, RGB plus MASt3R, real drone, code, Isaac.
  2. AREA3D: object plus scene, RGB, VGGT, code, sim only.
  3. ObjView-Bench: object, discrete pool, RGB-D, code, NeurIPS.
  4. AGE-Capture: UAV real flights, RGB or range, scene-level.
  5. ActMVS: monocular MVS, scene, sim, code.
- **K-B (mono-vs-stereo in one planner):** no paper found does it. AGE-Capture's sensor-agnostic camera-ray interface is the nearest: same pipeline, different sensors. It may compare sensors. UNVERIFIED: we did not read the PDF tables. This is a potential threat to check.
- **K-C (relative-depth FM anchored to online SfM scale):** not found. Hestia uses MASt3R metric-ish pointmaps, AREA3D uses VGGT confidence, ActMVS uses MVSAnywhere. None anchors to the planner's own SfM scale.
- **K-D (replay → render → SITL → real tier transfer with scanned GT):** not found in any reviewed paper.

### Gaps
- No systematic sweep of the ICRA/IROS/CoRL 2026 accepted-paper lists or RA-L 2026 issues; the coverage here is search-based.
- AGE-Capture's PDF was not read: platform, PX4, sensor comparison tables and whether GT is used are all unknown.
- GO-PRE and AGILE-GS PDFs were not read: object vs scene and RGB vs RGB-D are unknown.

## Q3. Does any new work claim a real-drone quantitative object NBV result vs scanned GT, or evaluate through COLMAP/MVS?

### Takeaway
No. We found no 2026 paper reporting quantitative real-drone **object** NBV results against a scanned GT mesh, or evaluating through unmodified COLMAP SfM→MVS. The real-flight claims are Hestia (object, apparently qualitative) and AGE-Capture (scene, PSNR-style metrics in sim; real-world metrics unclear).

### Cited Findings
- AREA3D reports only PSNR/SSIM/LPIPS via 3DGS, with no real-world tests — [arXiv HTML](https://arxiv.org/html/2512.05131)
- AGE-Capture reports simulated PSNR gains and claims real flights in nine scenes; the abstract mentions no GT mesh comparison — [arXiv abs](https://arxiv.org/abs/2611.26048)
- Hestia claims "feasibility for real-world" NBV. The real-world quantitative metric is not visible in the abstract — [arXiv abs](https://arxiv.org/abs/2508.01014)
- ActMVS uses MVS (MVSAnywhere) internally, not COLMAP, and Replica sim only — [ActMVS repo](https://github.com/TrickyGo/ActMVS)
- A search for "NBV drone Isaac Sim PX4 COLMAP real flight" returned only engineering repos. One was an Isaac 6.1 X500 turbine-inspection project using RTAB-Map with no NBV. The Kinetix repo itself (github.com/akashshingha850/kinetix) also showed up in the public search index — [search result](https://github.com/akashshingha850/kinetix); [x500-turbine-inspection](https://github.com/prakash-aryan/x500-turbine-inspection)

### Inferences
- The claim "quantitative indoor object NBV on a PX4/Jetson drone evaluated through unmodified COLMAP against scanned GT" appears still unclaimed as of 2026-12-02, within the limits of this search.
- The Kinetix repo is publicly indexed. If the novelty claims are not yet published, the team should decide whether public visibility is intended.

### Gaps
- Hestia's and AGE-Capture's real-world sections were not read in full.

## Q4. Which baselines with public code are runnable on a discrete view pool (T0 replay)?

### Takeaway
The best option is ObjView-Bench. It ships a Tammes-sphere view pool, a render cache, oracle greedy baselines, and NBV-Net, MA-SCVP and BENBV inference, so it is a ready-made discrete-pool harness. Hestia, PUN and AREA3D have public code but need adapters. Hestia is a continuous 5-DoF RL policy, PUN selects from candidate views, and AREA3D picks from candidate views over VGGT.

### Cited Findings
- ObjView-Bench: `Tammes_sphere/`, `render_cache_worker.py`, oracle baselines, and `planning_network/NBVNET`, `MASCVP`, `BENBV` with PoinTr completion. It runs with a `--max-visited-view-num` budget — [benchmark/README](https://github.com/objview-bench/objview_bench/tree/main/benchmark)
- Hestia-NBV: Isaac Lab 2.1 / Isaac Sim 4.5.0 training and test code with checkpoints. It predicts 5-DoF viewpoints, so it is continuous, not pool-based — [Hestia-NBV](https://github.com/johnnylu305/Hestia-NBV)
- PUN: code and data released 2026-03-02. It scores candidate viewpoints by predicted uncertainty — [spring520/PUN](https://github.com/spring520/PUN)
- AREA3D: code with VGGT-Omega and InternVL2.5-8B. The object setting uses OmniObject3D in CoppeliaSim with candidate views — [AREA3D repo](https://github.com/TianlingXu/AREA3D)
- ActMVS: code released, but scene exploration in habitat-sim with a time budget. It is not a discrete object pool — [ActMVS repo](https://github.com/TrickyGo/ActMVS)

### Inferences
- For T0: use ObjView-Bench oracle, MA-SCVP and NBV-Net as pool baselines, and add PUN and AREA3D through a candidate-view adapter. Hestia would need snapping to the nearest pool view, or would be reported only in continuous Isaac runs.
- The ObjView-Bench baselines take depth/point-cloud input. Running them on Kinetix's RGB-only replay needs either GT depth (an oracle-depth tier) or Kinetix's own anchored depth, which itself is an interesting K-C ablation.

### Gaps
- Licences and pretrained-weight availability for ObjView-Bench's MA-SCVP, NBV-Net and BENBV were not checked. Neither was PUN's candidate-view format.
- Hestia-NBV-Demo's licence is NOASSERTION, so its reuse terms are unclear.
