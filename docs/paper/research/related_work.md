# Related Work

## Traditional Photogrammetry

- **Structure-from-Motion (SfM)**: COLMAP [\[1\]](#ref1), Agisoft Metashape, RealityCapture. Rely on dense image sets from manual or grid-based paths.
- **Drone-based Systems**: Commercial solutions (DJI Terra, Pix4D) use pre-planned missions with high overlap (70–90%). Quality-driven autonomous re-capture for UAVs using multi-view-stereo confidence prediction [\[2\]](#ref2) represents an early online feedback loop, recently extended to full on-the-fly SfM with predictive path planning [\[3\]](#ref3).
- **Open-Source Pipelines**: OpenDroneMap (ODM/WebODM) [\[4\]](#ref4) is a widely used open-source photogrammetry pipeline covering SfM, MVS, meshing, and orthophoto generation, with accuracy recently benchmarked against commercial software [\[49\]](#ref49); it internally uses OpenSfM [\[5\]](#ref5) for the SfM stage. OpenSfM is a Python/C++ incremental SfM library with a modular design. Both assume fully passive, pre-planned image sets and have no adaptive replanning capability.

Limitations: Inefficient for indoor objects; do not adapt to scene geometry; no object-centric view selection.

## Coverage Path Planning (CPP)

Coverage path planning — finding a path that visits all points of an area or volume — is the dominant flight-planning paradigm for commercial UAV photogrammetry [\[6\]](#ref6). Understanding its strengths and limitations is essential for motivating Kinetix's adaptive approach.

- **Classic 2D Coverage (Boustrophedon / Lawnmower)**: Parallel back-and-forth sweeps over a polygon, implemented by DJI Terra, Pix4DCapture, and most commercial planners. A reformulation as a Generalized Traveling Salesman Problem [\[7\]](#ref7) minimizes transition costs between cells, achieving 14% lower path cost. These methods are efficient on flat terrain but are open-loop — they do not respond to reconstruction quality and generate far more images than necessary.
- **3D Coverage for Terrain & Structures**: CPP has been extended to 3D terrain [\[8\]](#ref8), generating UAV paths that minimize battery consumption while achieving photogrammetric coverage of complex surfaces, and to large structures such as buildings via multi-UAV CPP [\[9\]](#ref9). These approaches require a known 3D model as input — they are model-based and cannot handle unknown or partially known indoor objects.
- **Adaptive CPP**: An explore-then-exploit approach for aerial 3D reconstruction [\[10\]](#ref10) first builds a coarse proxy from an initial exploratory flight, then targets low-quality regions with subsequent exploitation flights. Geo-NeRF [\[50\]](#ref50) uses the same two-stage structure for close-range capture. A coarse flight trains a NeRF that is put in metric scale with RTK poses. One viewpoint per mesh face is then placed 5 cm out along the face normal, merged by KD-tree grouping and ordered by nearest neighbour. Planning on the NeRF mesh instead of an SfM+MVS mesh adds 4.2–4.9 dB PSNR. The work is outdoors, plans once with no view selection, and reports image metrics only (two targets, no geometric ground truth). A separate line of work adapts UAV altitude and resolution online based on incoming semantic segmentation quality [\[11\]](#ref11). These works demonstrate that adaptive replanning substantially reduces flight time and image count.
- **Survey**: A comprehensive review of model-free and model-based viewpoint and path-planning algorithms for UAV-based 3D reconstruction [\[12\]](#ref12) covers both CPP and NBV paradigms and documents the shift toward adaptive, scene-aware methods.

Collectively, CPP methods represent the state of practice. Kinetix departs from CPP by replacing fixed-coverage geometry with uncertainty-driven NBV selection, requiring no pre-existing 3D model, and optimizing directly for reconstruction quality rather than area coverage.

## Active Vision and Next Best View (NBV)

- **Next Best View Planning**: Classic problem formalized in early work [\[13\]](#ref13) and surveyed comprehensively [\[14\]](#ref14).
- **Uncertainty-based NBV**: Methods using volumetric uncertainty or information gain, e.g., receding-horizon voxel exploration [\[15\]](#ref15), a foundational information-gain formulation [\[16\]](#ref16), and a rigorous comparison of information-gain metrics for object reconstruction [\[17\]](#ref17). These have been extended to object-level reconstruction with explicit positioning uncertainty [\[18\]](#ref18).
- **Learning-based View Planning**: A supervised 3D-CNN predicts the NBV from partial point clouds [\[19\]](#ref19), while reinforcement learning (Scan-RL) learns a view policy for drone-based scanning [\[20\]](#ref20). More recently, NeurAR [\[21\]](#ref21) and Neu-NBV [\[22\]](#ref22) integrate NBV selection with neural-rendering uncertainty estimation.
- **Frontier-Based Exploration**: Frontier-based exploration [\[23\]](#ref23) — navigating toward boundaries between known free space and unknown space — has become a standard baseline for autonomous exploration planners including [\[15\]](#ref15).

## Monocular 3D Reconstruction

- **Neural Radiance Fields (NeRF)** [\[24\]](#ref24) and accelerated variants such as Instant-NGP [\[25\]](#ref25) and 3D Gaussian Splatting [\[26\]](#ref26) achieve high quality but typically require dense, calibrated views.
- **Sparse-view methods**: pixelNeRF [\[27\]](#ref27) uses a learned scene prior for few-shot novel-view synthesis. SparseNeRF [\[28\]](#ref28) distills monocular depth-rank supervision to enable NeRF training from 3–5 views. Zero-1-to-3 [\[29\]](#ref29) demonstrates diffusion-based novel-view synthesis from a single image.
- **Monocular depth foundation models**: Depth Anything [\[30\]](#ref30) provides robust zero-shot monocular depth estimation trained on 60M+ images, offering a scalable depth prior for systems lacking metric sensors.

## Drone-Specific Adaptive Photogrammetry

- **Autonomous Exploration**: Environment-level exploration with UAVs using receding-horizon NBV [\[15\]](#ref15) and autonomous volumetric exploration of large-scale environments under severe odometry drift [\[31\]](#ref31) have both been demonstrated.
- **Object-centric Scanning**: Efficient next-best-scan planning for object surface reconstruction using robotic arms [\[32\]](#ref32) offers principles that are applicable but not directly transferable to drone platforms.
- **Prediction-Boosted Reconstruction**: PredRecon [\[33\]](#ref33) uses a surface prediction module to complete partial reconstructions on the fly, then plans hierarchical coverage paths to fill gaps; achieves high-quality reconstruction in a single flight over outdoor structures.
- **Heterogeneous Multi-UAV Reconstruction**: SOAR [\[34\]](#ref34) employs a LiDAR-equipped explorer and camera-equipped photographers cooperating via frontier-based scheduling; demonstrates simultaneous exploration and high-quality photographing for fast autonomous reconstruction.
- **Recent Works**:
  - Online SfM feedback with quality-aware replanning [\[3\]](#ref3).
  - Neural-uncertainty-driven NBV validated on real robots [\[21\]](#ref21), [\[22\]](#ref22).
  - Adaptive CPP with semantic-quality feedback [\[11\]](#ref11).
  - Monocular active scene reconstruction: ActMVS [\[35\]](#ref35) plans views for scene-level reconstruction from monocular multi-view stereo (view factor graph + global depth optimisation), evaluated in simulation, and reports performance competitive with RGB-D methods.
  - Foundation-model-guided structure scanning with drones: FlyCo [\[36\]](#ref36).

## Closest Recent Work (2024–2026)

Found by the novelty search ([reports/kinetix-novelty-search.md](reports/kinetix-novelty-search.md)). Each of these takes one of the claims Kinetix originally planned:

- **RGB-only object NBV on a real drone**: Hestia [\[37\]](#ref37) is a learned hierarchical NBV policy trained in Isaac Lab and deployed on a Crazyflie with an RGB camera and a learned depth predictor (MASt3R/DUSt3R). Real-world results are qualitative, localisation is external (Lighthouse), and reconstruction is MASt3R-SfM.
- **Foundation depth inside NBV/exploration**: Next Best Sense [\[38\]](#ref38) uses Depth Anything V2 / Metric3D V2 for object NBV on a robot arm, with scale aligned to a real depth camera. FrontierNet [\[39\]](#ref39) detects frontiers and information gain from posed RGB plus monocular metric depth on a Spot robot, and shows that classical planners degrade with predicted depth. Murre [\[40\]](#ref40) fuses SfM-guided monocular depth into a TSDF, but offline and with no view planning.
- **Monocular active reconstruction**: ActMVS [\[35\]](#ref35) (scenes, simulation only). Replacing its MVS depth with single-image depth raises Chamfer from ~2.4 cm to ~46 cm. MACARONS [\[41\]](#ref41) uses self-supervised RGB-only NBV.
- **Image savings already reported**: ~72 % fewer images for a monocular toy drone [\[42\]](#ref42), ~53 % at equal F-score for learned aerial planning [\[43\]](#ref43), 70 vs 150 views with farthest-view sampling [\[44\]](#ref44), and half the views in PUN [\[45\]](#ref45).
- **Benchmark protocols**: ObjView-Bench [\[46\]](#ref46) (128-view Tammes sphere, 5,691 Objaverse++ objects, budgets K=5/30, reachability on a real arm) argues that deployment constraints change method rankings, but for a tabletop arm with coverage metrics. MA-SCVP [\[47\]](#ref47) is the public learned object-NBV baseline of the same group. FisherRF [\[48\]](#ref48) selects views RGB-only from a candidate pool via 3DGS Fisher information.

Common pattern: every geometric evaluator above scores its *own* reconstruction (back-projected depth, online 3DGS, neural surface). None evaluates the selected image set through an unmodified COLMAP SfM→MVS pipeline against a GT mesh.

## Update 2026-12-02 (literature search, [report](reports/Kinetix%20literature%20update%20December%202026.md))

Five searches, one per claim plus rooms; notes in `research_notes/Kinetix literature update December 2026/`. Every "open" below is an
absence-of-evidence finding (no proceedings tables of contents were swept). Items marked *(to check)* in the references were seen only
as an abstract or search snippet.

- **Status changes of the closest works.** ObjView-Bench [\[46\]](#ref46) is accepted to NeurIPS 2026 (per arXiv v2) and released code and
  data on 2026-10-27; it is RGB-D only (no SfM/MVS), counts K = 5/30 after one start view, and at K = 30 all methods tie (normalised
  coverage ≈ 0.998). Its harness bundles MA-SCVP [\[47\]](#ref47), NBV-Net and BENBV-Net [\[76\]](#ref76). Hestia [\[37\]](#ref37) (v4, WACV 2026) has public
  BSD-3 training code and a real-drone demo repo (MASt3R depth); still no quantitative real-world result. ActMVS [\[35\]](#ref35) has MIT code
  (scene-level, sim only). PUN [\[45\]](#ref45) is ICLR 2026 with code. AREA3D [\[66\]](#ref66) (CVPR 2026): VGGT depth confidence + a VLM
  semantic field, poses given, rendering metrics only, simulation only. VIN-NBV: unchanged, no code.
- **Registration and view selection (Registration contribution).** No paper measures the share of NBV-selected views that COLMAP fails to register, or a
  pre-capture predictor of registration used inside a planner. Overlap / connectivity constraints are taken: Grech et al.
  [\[67\]](#ref67) score viewpoint sets on parallax, overlap and view-graph connectivity for SfM (sim, outdoor); Wang et al.
  [\[68\]](#ref68) define "an NBV problem for SfM" (RL, object scale; full text not read, the closest framing); Mauro et al.
  [\[69\]](#ref69) and Schmid et al. [\[70\]](#ref70) select views from sparse-SfM content or under MVS overlap constraints. Registration
  failure at few views is reported outside NBV: COLMAP registers 3 of 12 random views of a scene [\[71\]](#ref71); pair selection raises the
  registered share from 0.78 to 0.93 [\[72\]](#ref72). Learned co-visibility exists but is not used in a planner [\[73\]](#ref73).
  Localizability-aware planning keeps VO/SLAM tracking alive between close frames, a different problem from wide-baseline offline SfM.
- **Anchored foundation depth (Method).** Offline, SfM sparse points already correct monocular depth before TSDF fusion
  [\[74\]](#ref74), and VFM-Recon [\[75\]](#ref75) aligns foundation-model depth before volumetric fusion; neither plans views. Online scale
  alignment to SLAM/VIO points exists for mapping. Nothing found anchors relative depth to the planner's own incremental SfM to score
  views. On an AGX Orin benchmark [\[77\]](#ref77) (preprint, author from a stereo company), after scale fitting MoGe-2 / UniDepthV2 reach
  ~3.8–3.9 % AbsRel vs ~8.9 % for DA-V2-S; raw metric output is 12–60 % off; 17–46 % of monocular points at depth edges are flying
  points vs 2–9 % for learned stereo; TensorRT FP16 changed DA-V2-S output by 17.5 %.
- **Mono vs stereo in one planner (Sensing).** Still not found. AGE-Capture [\[78\]](#ref78) uses one camera-ray interface for RGB and
  range sensors but (in the part read) does not ablate sensing; it is LiDAR-based and reports PSNR only.
- **Evaluation, N@q and tier transfer (Transfer).** Views-to-a-coverage-level (BENBV-Net [\[76\]](#ref76)) and normalising to a dense
  reference (ObjView-Bench's NSC; Wang, Alsadik & Nex [\[79\]](#ref79) with Metashape) exist separately; N@q combines them with a
  photogrammetric F-score. Active View Selector [\[80\]](#ref80) scores F-score at 1 % through MASt3R-SfM, not COLMAP. A review states
  that a SITL → HIL → indoor → outdoor evaluation ladder for UAV camera planning is "suggested but not yet established" [\[81\]](#ref81);
  sim-to-real rank metrics come from navigation [\[55\]](#ref55) and real-to-sim robot evaluation [\[82\]](#ref82). No NBV paper on
  Isaac Sim + PX4 SITL was found.
- **Rooms (parked track).** The 2026-10-28 question is still open. AGE-Capture [\[78\]](#ref78) now holds real indoor UAV capture that
  stops itself (9 real scenes, Jetson Orin NX, LiDAR + FAST-LIVO2, PSNR only, no geometric error vs a scan); TRACE [\[83\]](#ref83)
  plans whole trajectories (sim RGB-D). The October review missed an ICRA 2024 indoor UAV implicit-reconstruction paper [\[84\]](#ref84).

## Gaps This Work Addresses

Claims C1–C5 stay in force until [D14](../../decisions.md#d14--four-research-questions-registration-loss-becomes-a-question-nq-becomes-a-metric-2026-11-02-proposed) (the four contributions, [research-questions.md](../research-questions.md)) is accepted; each gap names both.

- **Registration loss (Registration; new since 2026-11-02)**: NBV papers score their own reconstruction, so none measures how many planned views
  unmodified COLMAP fails to register at 5–30 images, or what F-score that costs. Overlap and connectivity terms are taken
  [\[67\]](#ref67)–[\[70\]](#ref70); a pre-capture predictor of COLMAP registration, validated against COLMAP and shared by every compared
  method as an admissibility gate, is not.
- **Scale from the reconstruction itself (C1 / Method)**: prior foundation-depth NBV takes scale from a depth sensor [\[38\]](#ref38), uses a
  metric-depth model [\[39\]](#ref39) or a feed-forward model's confidence with given poses [\[66\]](#ref66); SfM-anchored depth fusion
  exists offline [\[74\]](#ref74), [\[75\]](#ref75). Naive monocular depth is unreliable for planning [\[35\]](#ref35), [\[77\]](#ref77). Kinetix
  anchors relative depth *online* to its own incremental SfM and uses it to score views, so planning needs no depth sensor and no
  metric-depth model.
- **What depth is for (C2 / Sensing)**: no work keeps one NBV planner fixed and swaps monocular, small-baseline stereo and RGB-D input;
  cross-paper comparisons mix planners and representations [\[35\]](#ref35). In the planning paper alone this reads "depth *for choosing
  views*"; separating it from depth as reconstruction input needs both papers ([research-questions.md §6](../research-questions.md#6-two-papers-planning-now-reconstruction-later-proposed-2026-11-02-needs-both-areas)).
- **Images-to-quality (C3, a metric under [D14](../../decisions.md#d14--four-research-questions-registration-loss-becomes-a-question-nq-becomes-a-metric-2026-11-02-proposed))**: views to a coverage level [\[76\]](#ref76) and normalisation to a dense reference
  [\[46\]](#ref46), [\[79\]](#ref79) exist separately; N@q combines them with a photogrammetric F-score against a dense capture of the same object.
- **Realism tiers (C4 / Transfer)**: object NBV benchmarks are depth-based view spheres [\[46\]](#ref46) or simulators without flight dynamics; the
  staged ladder is named as missing [\[81\]](#ref81). No protocol measures how rankings shift from photoreal replay to PX4 SITL to real flight.
- **Quantitative real flights through unmodified COLMAP (C5 / Transfer)**: drone object NBV with real flights is qualitative [\[37\]](#ref37) or
  predates modern pipelines [\[42\]](#ref42); other photogrammetric evaluations use MASt3R-SfM [\[80\]](#ref80) or Metashape [\[79\]](#ref79).
  Kinetix reports Chamfer / F-score / N@q on real flights through unmodified COLMAP → MVS against scanned GT.
- **CPP vs NBV**: CPP methods [\[8\]](#ref8), [\[7\]](#ref7) plan globally but cannot react to local reconstruction quality. The image-count
  reduction over fixed patterns is a result consistent with [\[42\]](#ref42)–[\[45\]](#ref45), measured against the strongest baseline.

## References

Cross-checked on 2026-10-08 against Crossref (publisher DOIs) and the arXiv API. Every entry has a DOI link except
[4] and [5], for which no DOI exists (FIG proceedings abstract; software repository). Papers published only on
arXiv use their arXiv DOI (`10.48550/arXiv.*`). Where an arXiv version exists it is linked as well.

<a id="ref1"></a>[1] J. L. Schönberger and J.-M. Frahm, "Structure-from-motion revisited," in *Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2016, pp. 4104–4113. DOI: [10.1109/CVPR.2016.445](https://doi.org/10.1109/CVPR.2016.445)

<a id="ref2"></a>[2] C. Mostegel, M. Rumpler, F. Fraundorfer, and H. Bischof, "UAV-based autonomous image acquisition with multi-view stereo quality assurance by confidence prediction," in *Proc. IEEE Conf. Comput. Vis. Pattern Recognit. Workshops (CVPRW)*, 2016, pp. 1–10. DOI: [10.1109/CVPRW.2016.8](https://doi.org/10.1109/CVPRW.2016.8) · arXiv: [1605.01923](https://arxiv.org/abs/1605.01923)

<a id="ref3"></a>[3] L. Lou, W. Li, W. Gan, Y. Yu, T. Wang, X. Wang, and Z. Zhan, "On-the-fly feedback structure from motion: Online explore-and-exploit unmanned aerial vehicle photogrammetry with incremental mesh quality-aware indicator and predictive path planning," *IEEE Geosci. Remote Sens. Mag.*, vol. 14, no. 4, pp. 219–239, 2026. DOI: [10.1109/MGRS.2026.3687205](https://doi.org/10.1109/MGRS.2026.3687205) · arXiv: [2512.02375](https://arxiv.org/abs/2512.02375)

<a id="ref4"></a>[4] G. Vacca, "WEB Open Drone Map (WebODM): A software open source for photogrammetry process," in *FIG Working Week 2020: Smart Surveyors for Land and Water Management*, Amsterdam, 2020. *No DOI exists (FIG proceedings).* [Online]. Available: [fig.net/.../TS01B_vacca_10728_abs.pdf](https://www.fig.net/resources/proceedings/fig_proceedings/fig2020/papers/ts01b/TS01B_vacca_10728_abs.pdf)

<a id="ref5"></a>[5] Mapillary, "OpenSfM: Open source structure-from-motion," software, 2014. *No DOI exists (software).* [Online]. Available: [github.com/mapillary/OpenSfM](https://github.com/mapillary/OpenSfM)

<a id="ref6"></a>[6] E. Galceran and M. Carreras, "A survey on coverage path planning for robotics," *Robot. Auton. Syst.*, vol. 61, no. 12, pp. 1258–1276, 2013. DOI: [10.1016/j.robot.2013.09.004](https://doi.org/10.1016/j.robot.2013.09.004)

<a id="ref7"></a>[7] R. Bähnemann, N. Lawrance, J. J. Chung, M. Pantic, R. Siegwart, and J. Nieto, "Revisiting boustrophedon coverage path planning as a generalized traveling salesman problem," in *Field and Service Robotics (FSR 2019)*, Springer Proc. Adv. Robot., 2021, pp. 277–290. DOI: [10.1007/978-981-15-9460-1_20](https://doi.org/10.1007/978-981-15-9460-1_20) · arXiv: [1907.09224](https://arxiv.org/abs/1907.09224)

<a id="ref8"></a>[8] M. Torres, D. A. Pelta, J. L. Verdegay, and J. C. Torres, "Coverage path planning with unmanned aerial vehicles for 3D terrain reconstruction," *Expert Syst. Appl.*, vol. 55, pp. 441–451, 2016. DOI: [10.1016/j.eswa.2016.02.007](https://doi.org/10.1016/j.eswa.2016.02.007)

<a id="ref9"></a>[9] W. Jing, D. Deng, Y. Wu, and K. Shimada, "Multi-UAV coverage path planning for the inspection of large and complex structures," in *Proc. IEEE/RSJ Int. Conf. Intell. Robots Syst. (IROS)*, 2020, pp. 1480–1486. DOI: [10.1109/IROS45743.2020.9341089](https://doi.org/10.1109/IROS45743.2020.9341089) · arXiv: [2007.13065](https://arxiv.org/abs/2007.13065)

<a id="ref10"></a>[10] C. Peng and V. Isler, "Adaptive view planning for aerial 3D reconstruction," in *Proc. Int. Conf. Robot. Autom. (ICRA)*, 2019, pp. 2981–2987. DOI: [10.1109/ICRA.2019.8793532](https://doi.org/10.1109/ICRA.2019.8793532) · arXiv: [1805.00506](https://arxiv.org/abs/1805.00506)

<a id="ref11"></a>[11] F. Stache, J. Westheider, F. Magistri, C. Stachniss, and M. Popović, "Adaptive path planning for UAVs for multi-resolution semantic segmentation," *Robot. Auton. Syst.*, vol. 159, Art. 104288, 2023. DOI: [10.1016/j.robot.2022.104288](https://doi.org/10.1016/j.robot.2022.104288) · arXiv: [2203.01642](https://arxiv.org/abs/2203.01642)

<a id="ref12"></a>[12] M. Maboudi, M. Homaei, S. Song, S. Malihi, M. Saadatseresht, and M. Gerke, "A review on viewpoints and path planning for UAV-based 3-D reconstruction," *IEEE J. Sel. Topics Appl. Earth Observ. Remote Sens.*, vol. 16, pp. 5026–5048, 2023. DOI: [10.1109/JSTARS.2023.3276427](https://doi.org/10.1109/JSTARS.2023.3276427) · arXiv: [2205.03716](https://arxiv.org/abs/2205.03716)

<a id="ref13"></a>[13] C. Connolly, "The determination of next best views," in *Proc. IEEE Int. Conf. Robot. Autom. (ICRA)*, vol. 2, 1985, pp. 432–435. DOI: [10.1109/ROBOT.1985.1087372](https://doi.org/10.1109/ROBOT.1985.1087372)

<a id="ref14"></a>[14] W. R. Scott, G. Roth, and J.-F. Rivest, "View planning for automated three-dimensional object reconstruction and inspection," *ACM Comput. Surv.*, vol. 35, no. 1, pp. 64–96, 2003. DOI: [10.1145/641865.641868](https://doi.org/10.1145/641865.641868)

<a id="ref15"></a>[15] A. Bircher, M. Kamel, K. Alexis, H. Oleynikova, and R. Siegwart, "Receding horizon 'next-best-view' planner for 3D exploration," in *Proc. IEEE Int. Conf. Robot. Autom. (ICRA)*, 2016, pp. 1462–1468. DOI: [10.1109/ICRA.2016.7487281](https://doi.org/10.1109/ICRA.2016.7487281)

<a id="ref16"></a>[16] S. Isler, R. Sabzevari, J. Delmerico, and D. Scaramuzza, "An information gain formulation for active volumetric 3D reconstruction," in *Proc. IEEE Int. Conf. Robot. Autom. (ICRA)*, 2016, pp. 3477–3484. DOI: [10.1109/ICRA.2016.7487527](https://doi.org/10.1109/ICRA.2016.7487527)

<a id="ref17"></a>[17] J. Delmerico, S. Isler, R. Sabzevari, and D. Scaramuzza, "A comparison of volumetric information gain metrics for active 3D object reconstruction," *Auton. Robots*, vol. 42, no. 2, pp. 197–208, 2018. DOI: [10.1007/s10514-017-9634-0](https://doi.org/10.1007/s10514-017-9634-0)

<a id="ref18"></a>[18] J. I. Vasquez-Gomez, L. E. Sucar, and R. Murrieta-Cid, "View/state planning for three-dimensional object reconstruction under uncertainty," *Auton. Robots*, vol. 41, no. 1, pp. 89–109, 2017. DOI: [10.1007/s10514-015-9531-3](https://doi.org/10.1007/s10514-015-9531-3)

<a id="ref19"></a>[19] M. Mendoza, J. I. Vasquez-Gomez, H. Taud, L. E. Sucar, and C. Reta, "Supervised learning of the next-best-view for 3D object reconstruction," *Pattern Recognit. Lett.*, vol. 133, pp. 224–231, 2020. DOI: [10.1016/j.patrec.2020.02.024](https://doi.org/10.1016/j.patrec.2020.02.024) · arXiv: [1905.05833](https://arxiv.org/abs/1905.05833)

<a id="ref20"></a>[20] D. Peralta, J. Casimiro, A. M. Nilles, J. A. Aguilar, R. Atienza, and R. Cajote, "Next-best view policy for 3D reconstruction," in *Computer Vision – ECCV 2020 Workshops*, Lecture Notes in Computer Science, Springer, 2020, pp. 558–573. DOI: [10.1007/978-3-030-66823-5_33](https://doi.org/10.1007/978-3-030-66823-5_33) · arXiv: [2008.12664](https://arxiv.org/abs/2008.12664)

<a id="ref21"></a>[21] Y. Ran, J. Zeng, S. He, J. Chen, L. Li, Y. Chen, G. Lee, and Q. Ye, "NeurAR: Neural uncertainty for autonomous 3D reconstruction with implicit neural representations," *IEEE Robot. Autom. Lett.*, vol. 8, no. 2, pp. 1125–1132, 2023. DOI: [10.1109/LRA.2023.3235686](https://doi.org/10.1109/LRA.2023.3235686) · arXiv: [2207.10985](https://arxiv.org/abs/2207.10985)

<a id="ref22"></a>[22] L. Jin, X. Chen, J. Rückin, and M. Popović, "NeU-NBV: Next best view planning using uncertainty estimation in image-based neural rendering," in *Proc. IEEE/RSJ Int. Conf. Intell. Robots Syst. (IROS)*, 2023, pp. 11305–11312. DOI: [10.1109/IROS55552.2023.10342226](https://doi.org/10.1109/IROS55552.2023.10342226) · arXiv: [2303.01284](https://arxiv.org/abs/2303.01284)

<a id="ref23"></a>[23] B. Yamauchi, "A frontier-based approach for autonomous exploration," in *Proc. IEEE Int. Symp. Comput. Intell. Robot. Autom. (CIRA)*, 1997, pp. 146–151. DOI: [10.1109/CIRA.1997.613851](https://doi.org/10.1109/CIRA.1997.613851)

<a id="ref24"></a>[24] B. Mildenhall, P. P. Srinivasan, M. Tancik, J. T. Barron, R. Ramamoorthi, and R. Ng, "NeRF: Representing scenes as neural radiance fields for view synthesis," in *Computer Vision – ECCV 2020*, Lecture Notes in Computer Science, Springer, 2020, pp. 405–421. DOI: [10.1007/978-3-030-58452-8_24](https://doi.org/10.1007/978-3-030-58452-8_24) · arXiv: [2003.08934](https://arxiv.org/abs/2003.08934)

<a id="ref25"></a>[25] T. Müller, A. Evans, C. Schied, and A. Keller, "Instant neural graphics primitives with a multiresolution hash encoding," *ACM Trans. Graph.*, vol. 41, no. 4, Art. 102, 2022. DOI: [10.1145/3528223.3530127](https://doi.org/10.1145/3528223.3530127)

<a id="ref26"></a>[26] B. Kerbl, G. Kopanas, T. Leimkühler, and G. Drettakis, "3D Gaussian splatting for real-time radiance field rendering," *ACM Trans. Graph.*, vol. 42, no. 4, Art. 139, 2023. DOI: [10.1145/3592433](https://doi.org/10.1145/3592433)

<a id="ref27"></a>[27] A. Yu, V. Ye, M. Tancik, and A. Kanazawa, "pixelNeRF: Neural radiance fields from one or few images," in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2021, pp. 4576–4585. DOI: [10.1109/CVPR46437.2021.00455](https://doi.org/10.1109/CVPR46437.2021.00455)

<a id="ref28"></a>[28] G. Wang, Z. Chen, C. C. Loy, and Z. Liu, "SparseNeRF: Distilling depth ranking for few-shot novel view synthesis," in *Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV)*, 2023, pp. 9031–9042. DOI: [10.1109/ICCV51070.2023.00832](https://doi.org/10.1109/ICCV51070.2023.00832) · arXiv: [2303.16196](https://arxiv.org/abs/2303.16196)

<a id="ref29"></a>[29] R. Liu, R. Wu, B. Van Hoorick, P. Tokmakov, S. Zakharov, and C. Vondrick, "Zero-1-to-3: Zero-shot one image to 3D object," in *Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV)*, 2023, pp. 9264–9275. DOI: [10.1109/ICCV51070.2023.00853](https://doi.org/10.1109/ICCV51070.2023.00853) · arXiv: [2303.11328](https://arxiv.org/abs/2303.11328)

<a id="ref30"></a>[30] L. Yang, B. Kang, Z. Huang, X. Xu, J. Feng, and H. Zhao, "Depth anything: Unleashing the power of large-scale unlabeled data," in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2024, pp. 10371–10381. DOI: [10.1109/CVPR52733.2024.00987](https://doi.org/10.1109/CVPR52733.2024.00987) · arXiv: [2401.10891](https://arxiv.org/abs/2401.10891)

<a id="ref31"></a>[31] L. Schmid, V. Reijgwart, L. Ott, J. Nieto, R. Siegwart, and C. Cadena, "A unified approach for autonomous volumetric exploration of large scale environments under severe odometry drift," *IEEE Robot. Autom. Lett.*, vol. 6, no. 3, pp. 4504–4511, 2021. DOI: [10.1109/LRA.2021.3068954](https://doi.org/10.1109/LRA.2021.3068954) · arXiv: [2010.09859](https://arxiv.org/abs/2010.09859)

<a id="ref32"></a>[32] S. Kriegel, C. Rink, T. Bodenmüller, and M. Suppa, "Efficient next-best-scan planning for autonomous 3D surface reconstruction of unknown objects," *J. Real-Time Image Process.*, vol. 10, no. 4, pp. 611–631, 2015. DOI: [10.1007/s11554-013-0386-6](https://doi.org/10.1007/s11554-013-0386-6)

<a id="ref33"></a>[33] C. Feng, H. Li, F. Gao, B. Zhou, and S. Shen, "PredRecon: A prediction-boosted planning framework for fast and high-quality autonomous aerial reconstruction," in *Proc. IEEE Int. Conf. Robot. Autom. (ICRA)*, 2023, pp. 1207–1213. DOI: [10.1109/ICRA48891.2023.10160933](https://doi.org/10.1109/ICRA48891.2023.10160933) · arXiv: [2302.04488](https://arxiv.org/abs/2302.04488)

<a id="ref34"></a>[34] M. Zhang, C. Feng, Z. Li, G. Zheng, Y. Luo, Z. Wang, J. Zhou, S. Shen, and B. Zhou, "SOAR: Simultaneous exploration and photographing with heterogeneous UAVs for fast autonomous reconstruction," in *Proc. IEEE/RSJ Int. Conf. Intell. Robots Syst. (IROS)*, 2024, pp. 10975–10982. DOI: [10.1109/IROS58592.2024.10801474](https://doi.org/10.1109/IROS58592.2024.10801474) · arXiv: [2409.02738](https://arxiv.org/abs/2409.02738)

<a id="ref35"></a>[35] G. Pu, Y. Han, and Z. Lian, "ActMVS: Active scene reconstruction with monocular multi-view stereo," in *Proc. IEEE Int. Conf. Robot. Autom. (ICRA)*, 2026, pp. 18735–18742. DOI: [10.1109/ICRA57385.2026.11696006](https://doi.org/10.1109/ICRA57385.2026.11696006) · arXiv: [2606.01367](https://arxiv.org/abs/2606.01367)

<a id="ref36"></a>[36] C. Feng, G. Zheng, T. Zhuang, Y. Wu, F. He, H. Li, J. Zheng, S. Shen, and B. Zhou, "FlyCo: Foundation model-empowered drones for autonomous 3D structure scanning in open-world environments," *arXiv preprint* arXiv:2601.07558, 2026. DOI: [10.48550/arXiv.2601.07558](https://doi.org/10.48550/arXiv.2601.07558)

<a id="ref37"></a>[37] C.-Y. Lu, Z. Zhuang, N. T. T. Le, D. Xiao, Y.-C. Chang, T. Do, S. Sridhar, and C.-T. Lin, "Hestia: Voxel-face-aware hierarchical next-best-view acquisition for efficient 3D reconstruction," in *Proc. IEEE/CVF Winter Conf. Appl. Comput. Vis. (WACV)*, 2026, pp. 5302–5312. DOI: [10.1109/WACV61042.2026.00514](https://doi.org/10.1109/WACV61042.2026.00514) · arXiv: [2508.01014](https://arxiv.org/abs/2508.01014)

<a id="ref38"></a>[38] M. Strong, B. Lei, A. Swann, W. Jiang, K. Daniilidis, and M. Kennedy, "Next best sense: Guiding vision and touch with FisherRF for 3D Gaussian splatting," in *Proc. IEEE Int. Conf. Robot. Autom. (ICRA)*, 2025, pp. 3204–3210. DOI: [10.1109/ICRA55743.2025.11127233](https://doi.org/10.1109/ICRA55743.2025.11127233) · arXiv: [2410.04680](https://arxiv.org/abs/2410.04680)

<a id="ref39"></a>[39] B. Sun, H. Chen, S. Leutenegger, C. Cadena, M. Pollefeys, and H. Blum, "FrontierNet: Learning visual cues to explore," *IEEE Robot. Autom. Lett.*, vol. 10, no. 7, pp. 6576–6583, 2025. DOI: [10.1109/LRA.2025.3569122](https://doi.org/10.1109/LRA.2025.3569122) · arXiv: [2501.04597](https://arxiv.org/abs/2501.04597)

<a id="ref40"></a>[40] H. Guo, H. Zhu, S. Peng, H. Lin, Y. Yan, T. Xie, W. Wang, X. Zhou, and H. Bao, "Multi-view reconstruction via SfM-guided monocular depth estimation," in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2025, pp. 5272–5282. DOI: [10.1109/CVPR52734.2025.00497](https://doi.org/10.1109/CVPR52734.2025.00497)

<a id="ref41"></a>[41] A. Guédon, T. Monnier, P. Monasse, and V. Lepetit, "MACARONS: Mapping and coverage anticipation with RGB online self-supervision," in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2023, pp. 940–951. DOI: [10.1109/CVPR52729.2023.00097](https://doi.org/10.1109/CVPR52729.2023.00097) · arXiv: [2303.03315](https://arxiv.org/abs/2303.03315)

<a id="ref42"></a>[42] R. Huang, D. Zou, R. Vaughan, and P. Tan, "Active image-based modeling with a toy drone," in *Proc. IEEE Int. Conf. Robot. Autom. (ICRA)*, 2018. DOI: [10.1109/ICRA.2018.8460673](https://doi.org/10.1109/ICRA.2018.8460673) · arXiv: [1705.01010](https://arxiv.org/abs/1705.01010)

<a id="ref43"></a>[43] Y. Liu, L. Lin, Y. Hu, K. Xie, C.-W. Fu, H. Zhang, and H. Huang, "Learning reconstructability for drone aerial path planning," *ACM Trans. Graph.*, vol. 41, no. 6, Art. 197, 2022. DOI: [10.1145/3550454.3555433](https://doi.org/10.1145/3550454.3555433) · arXiv: [2209.10174](https://arxiv.org/abs/2209.10174)

<a id="ref44"></a>[44] W. Xiao, R. Santa Cruz, D. Ahmedt-Aristizabal, O. Salvado, C. Fookes, and L. Lebrat, "NeRF Director: Revisiting view selection in neural volume rendering," in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2024, pp. 20742–20751. DOI: [10.1109/CVPR52733.2024.01960](https://doi.org/10.1109/CVPR52733.2024.01960) · arXiv: [2406.08839](https://arxiv.org/abs/2406.08839)

<a id="ref45"></a>[45] Z. Zhang, F. Xu, and M. Zhang, "Peering into the unknown: Active view selection with neural uncertainty maps for 3D reconstruction," in *Proc. Int. Conf. Learn. Represent. (ICLR)*, 2026. DOI (arXiv version; ICLR does not assign DOIs): [10.48550/arXiv.2506.14856](https://doi.org/10.48550/arXiv.2506.14856) · [ICLR 2026 poster page](https://iclr.cc/virtual/2026/poster/10008352)

<a id="ref46"></a>[46] S. Pan, H. Hu, X. Huang, B. Wingender, and M. Bennewitz, "ObjView-Bench: Rethinking difficulty and deployment for object-centric view planning," *arXiv preprint* arXiv:2605.10707, 2026. DOI: [10.48550/arXiv.2605.10707](https://doi.org/10.48550/arXiv.2605.10707)

<a id="ref47"></a>[47] S. Pan, H. Hu, H. Wei, N. Dengler, T. Zaenker, M. Dawood, and M. Bennewitz, "Integrating one-shot view planning with a single next-best view via long-tail multiview sampling," *IEEE Trans. Robot.*, vol. 41, pp. 394–414, 2025. DOI: [10.1109/TRO.2024.3507993](https://doi.org/10.1109/TRO.2024.3507993) · Code (MA-SCVP): [github.com/psc0628/MA-SCVP](https://github.com/psc0628/MA-SCVP)

<a id="ref48"></a>[48] W. Jiang, B. Lei, and K. Daniilidis, "FisherRF: Active view selection and mapping with radiance fields using Fisher information," in *Computer Vision – ECCV 2024*, Lecture Notes in Computer Science, Springer, 2025, pp. 422–440. DOI: [10.1007/978-3-031-72624-8_24](https://doi.org/10.1007/978-3-031-72624-8_24) · arXiv: [2311.17874](https://arxiv.org/abs/2311.17874)

<a id="ref49"></a>[49] A. Kostrzewa, A. Płatek-Żak, P. Banat, and Ł. Wilk, "Open-source vs. commercial photogrammetry: Comparing accuracy and efficiency of OpenDroneMap and Agisoft Metashape," *Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci.*, vol. XLVIII-1/W4-2025, pp. 65–72, 2025. DOI: [10.5194/isprs-archives-XLVIII-1-W4-2025-65-2025](https://doi.org/10.5194/isprs-archives-XLVIII-1-W4-2025-65-2025)

<a id="ref50"></a>[50] H. Liu, Y. Zou, L. Yang, H. Chen, L. Xia, and L. Li, "Closer nap-of-the-object photogrammetry with geographic neural radiance fields," *Drones*, vol. 10, no. 7, Art. 524, 2026. DOI: [10.3390/drones10070524](https://doi.org/10.3390/drones10070524)

### Method and evaluation references (added 2026-11-02 for the stage rationale, methodology.md §2.1)

Venue and DOI of [51]–[53], [55]–[57] checked on the web 2026-11-02. **[54], [58]–[61] still need the Crossref check** (§8 of [publication-plan.md](../publication-plan.md)) before they go into the paper.

<a id="ref51"></a>[51] L. Yang, B. Kang, Z. Huang, Z. Zhao, X. Xu, J. Feng, and H. Zhao, "Depth Anything V2," in *Advances in Neural Information Processing Systems (NeurIPS)*, 2024. DOI: [10.52202/079017-0688](https://doi.org/10.52202/079017-0688) · arXiv: [2406.09414](https://arxiv.org/abs/2406.09414)

<a id="ref52"></a>[52] R. Ranftl, K. Lasinger, D. Hafner, K. Schindler, and V. Koltun, "Towards robust monocular depth estimation: Mixing datasets for zero-shot cross-dataset transfer," *IEEE Trans. Pattern Anal. Mach. Intell.*, vol. 44, no. 3, pp. 1623–1637, 2022. DOI: [10.1109/TPAMI.2020.3019967](https://doi.org/10.1109/TPAMI.2020.3019967)

<a id="ref53"></a>[53] P. Moreels and P. Perona, "Evaluation of features detectors and descriptors based on 3D objects," *Int. J. Comput. Vis.*, vol. 73, no. 3, pp. 263–284, 2007. DOI: [10.1007/s11263-006-9967-1](https://doi.org/10.1007/s11263-006-9967-1)

<a id="ref54"></a>[54] W. Hartmann, M. Havlena, and K. Schindler, "Predicting matchability," in *Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2014. [Online]. Available: [CVF open access](https://openaccess.thecvf.com/content_cvpr_2014/papers/Hartmann_Predicting_Matchability_2014_CVPR_paper.pdf) *(DOI to check)*

<a id="ref55"></a>[55] A. Kadian, J. Truong, A. Gokaslan, A. Clegg, E. Wijmans, S. Lee, M. Savva, S. Chernova, and D. Batra, "Sim2Real predictivity: Does evaluation in simulation predict real-world performance?," *IEEE Robot. Autom. Lett.*, vol. 5, no. 4, 2020. DOI: [10.1109/LRA.2020.3013848](https://doi.org/10.1109/LRA.2020.3013848) · arXiv: [1912.06321](https://arxiv.org/abs/1912.06321)

<a id="ref56"></a>[56] A. Knapitsch, J. Park, Q.-Y. Zhou, and V. Koltun, "Tanks and Temples: Benchmarking large-scale scene reconstruction," *ACM Trans. Graph.*, vol. 36, no. 4, 2017. DOI: [10.1145/3072959.3073599](https://doi.org/10.1145/3072959.3073599)

<a id="ref57"></a>[57] J. Demšar, "Statistical comparisons of classifiers over multiple data sets," *J. Mach. Learn. Res.*, vol. 7, pp. 1–30, 2006. *No DOI (JMLR).* [Online]. Available: [jmlr.org/papers/v7/demsar06a.html](https://www.jmlr.org/papers/v7/demsar06a.html)

<a id="ref58"></a>[58] B. Curless and M. Levoy, "A volumetric method for building complex models from range images," in *Proc. SIGGRAPH*, 1996, pp. 303–312. DOI: [10.1145/237170.237269](https://doi.org/10.1145/237170.237269) *(to check)*

<a id="ref59"></a>[59] J. L. Schönberger, E. Zheng, J.-M. Frahm, and M. Pollefeys, "Pixelwise view selection for unstructured multi-view stereo," in *Computer Vision – ECCV 2016*, LNCS, Springer, 2016. DOI: [10.1007/978-3-319-46487-9_31](https://doi.org/10.1007/978-3-319-46487-9_31) *(to check)*

<a id="ref60"></a>[60] S. Umeyama, "Least-squares estimation of transformation parameters between two point patterns," *IEEE Trans. Pattern Anal. Mach. Intell.*, vol. 13, no. 4, pp. 376–380, 1991. DOI: [10.1109/34.88573](https://doi.org/10.1109/34.88573) *(to check)*

<a id="ref61"></a>[61] S. Holm, "A simple sequentially rejective multiple test procedure," *Scand. J. Statist.*, vol. 6, no. 2, pp. 65–70, 1979. *No DOI (JSTOR).* *(to check)*

<a id="ref62"></a>[62] M. Tatarchenko, S. R. Richter, R. Ranftl, Z. Li, V. Koltun, and T. Brox, "What do single-view 3D reconstruction networks learn?," in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2019. [Online]. Available: [CVF open access](https://openaccess.thecvf.com/content_CVPR_2019/html/Tatarchenko_What_Do_Single-View_3D_Reconstruction_Networks_Learn_CVPR_2019_paper.html) · DOI: [10.1109/CVPR.2019.00352](https://doi.org/10.1109/CVPR.2019.00352) · arXiv: [1905.03678](https://arxiv.org/abs/1905.03678). Used for: F-score with d as a fraction of the reconstructed volume's side length; "suggest evaluating the F-score at distance thresholds of 1% and below".

<a id="ref63"></a>[63] W. R. Scott, G. Roth, and J.-F. Rivest, "View planning for automated three-dimensional object reconstruction and inspection," *ACM Comput. Surv.*, vol. 35, no. 1, pp. 64–96, 2003. DOI: [10.1145/641865.641868](https://doi.org/10.1145/641865.641868). Used for: view-plan quality and efficiency measured against a reference plan; its criticism of one reviewed work's termination criteria, which "do not relate to objective performance requirements".

<a id="ref64"></a>[64] T. Schöps, J. L. Schönberger, S. Galliani, T. Sattler, K. Schindler, M. Pollefeys, and A. Geiger, "A multi-view stereo benchmark with high-resolution images and multi-camera videos," in *Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2017. [Online]. Available: DOI: [10.1109/CVPR.2017.272](https://doi.org/10.1109/CVPR.2017.272) · [CVF open access](https://openaccess.thecvf.com/content_cvpr_2017/papers/Schops_A_Multi-View_Stereo_CVPR_2017_paper.pdf). Used for: accuracy, completeness and their F-score at a fixed distance tolerance as the ranking metric.

<a id="ref65"></a>[65] R. Agarwal, M. Schwarzer, P. S. Castro, A. Courville, and M. G. Bellemare, "Deep reinforcement learning at the edge of the statistical precipice," in *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv: [2108.13264](https://arxiv.org/abs/2108.13264) (NeurIPS 2021 Outstanding Paper Award, per the arXiv page; no DOI). Used for: stratified bootstrap confidence intervals over few runs, sample-efficiency curves.


### Added 2026-12-02 (literature update; *(to check)* = seen as abstract or snippet only, verify before citing)

<a id="ref66"></a>[66] AREA3D: active reconstruction with a feed-forward 3D model (VGGT) and a VLM semantic field, *CVPR 2026*. arXiv: [2512.05131](https://arxiv.org/abs/2512.05131). Code: [TianlingXu/AREA3D](https://github.com/TianlingXu/AREA3D) (uses VGGT-Omega / InternVL2.5, not the paper's models). *(author list to check)*

<a id="ref67"></a>[67] Grech et al., "Iterative Hybrid Discrete-Continuous Viewpoint Planning for UAV Photogrammetry," EUVIP 2026 (per arXiv comment). arXiv: [2608.05718](https://arxiv.org/abs/2608.05718). *(to check: full text, COLMAP use)*

<a id="ref68"></a>[68] Wang et al., a next-best-view problem for structure from motion solved with reinforcement learning, *Expert Systems with Applications*, vol. 271, 126674, 2025. DOI: [10.1016/j.eswa.2025.126674](https://doi.org/10.1016/j.eswa.2025.126674). *(to check: title, reward, SfM software)*

<a id="ref69"></a>[69] M. Mauro et al., view importance for next-best-view and image selection from sparse SfM, *BMVC 2014*. DOI: [10.5244/C.28.69](https://doi.org/10.5244/C.28.69). *(to check)*

<a id="ref70"></a>[70] K. Schmid et al., view planning for multi-view stereo 3D reconstruction with an autonomous multicopter, *J. Intell. Robot. Syst.*, 2012. DOI: [10.1007/s10846-011-9576-2](https://doi.org/10.1007/s10846-011-9576-2). *(to check)*

<a id="ref71"></a>[71] Youn, Kwon, Kim, Oh, PerturbGS, arXiv preprint, 2026-11-29. arXiv: [2611.39362](https://arxiv.org/abs/2611.39362). Used for: §8.3, COLMAP registers 3 of 12 views (quote verified).

<a id="ref72"></a>[72] Im and Choi, DEAL (pair-budget selection for SfM), arXiv preprint, 2026-11. arXiv: [2611.07498](https://arxiv.org/abs/2611.07498). *(to check)*

<a id="ref73"></a>[73] Ziliotto, Serafini, Ballan, Campari, Co-VGGT (pairwise co-visibility from RGB), arXiv preprint, 2026-07. arXiv: [2607.09503](https://arxiv.org/abs/2607.09503).

<a id="ref74"></a>[74] Dou, Yu, Wang, Zhan, "Learning-based Monocular Depth Estimation for Photogrammetric 3D Reconstruction," *ISPRS Arch.*, vol. XLIX-B2-2026, pp. 1345–1354, 2026. *(to check: DOI, models, metrics)*

<a id="ref75"></a>[75] Ming et al., VFM-Recon, arXiv: [2603.12657](https://arxiv.org/abs/2603.12657) (v2 2026-10-24; accepted to RA-L per arXiv comment). *(to check: whether alignment is online)*

<a id="ref76"></a>[76] BENBV-Net, "Boundary Exploration of Next Best View Policy in 3D Robotic Scanning," arXiv: [2412.10444](https://arxiv.org/abs/2412.10444), 2024. *(to check)*

<a id="ref77"></a>[77] Monocular and stereo depth on Jetson AGX Orin (TensorRT FP16, Middlebury 2014), arXiv preprint, 2026-10. arXiv: [2610.27199](https://arxiv.org/abs/2610.27199). Author from a stereo-camera company (conflict of interest). *(author list to check)*

<a id="ref78"></a>[78] Jin, Bu, Frosi, Guo, Ren, Matteucci, AGE-Capture, arXiv preprint, 2026-11-19. arXiv: [2611.26048](https://arxiv.org/abs/2611.26048). Read up to its appendix.

<a id="ref79"></a>[79] Wang, Alsadik, Nex, UAV view planning evaluated with Metashape against a traditional flight plan, *ISPRS Ann.*, vol. X-2-W2-2025, p. 207, 2025. [Online](https://isprs-annals.copernicus.org/articles/X-2-W2-2025/207/2025/). *(to check: title)*

<a id="ref80"></a>[80] Wang, Bhalgat, Li, Prisacariu, Active View Selector, arXiv preprint, 2025. arXiv: [2506.19844](https://arxiv.org/abs/2506.19844).

<a id="ref81"></a>[81] J. Kůdela, "A Review of Joint UAV Trajectory and Camera Orientation Optimization," *Information*, vol. 17, no. 9, 911, 2026. DOI: [10.3390/info17090911](https://doi.org/10.3390/info17090911).

<a id="ref82"></a>[82] Verma et al., "Measuring Asset and Scene Reconstruction Effects in Real-to-Sim Robot Evaluation," arXiv preprint, 2026. arXiv: [2610.00731](https://arxiv.org/abs/2610.00731).

<a id="ref83"></a>[83] TRACE (trajectory-level active reconstruction), arXiv preprint, 2026-08. arXiv: [2608.02304](https://arxiv.org/abs/2608.02304). *(to check)*

<a id="ref84"></a>[84] Indoor UAV frontier exploration with implicit reconstruction, *ICRA 2024*. arXiv: [2404.10218](https://arxiv.org/abs/2404.10218). *(to check: title, authors)*
