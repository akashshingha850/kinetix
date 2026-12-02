# Foundation depth, feed-forward 3D models and mono-vs-stereo sensing for NBV / active reconstruction (state as of 2026-12-02)

Verification legend used below:
- **[fetched]** = the arXiv abstract / HTML or publisher page was opened in this session and the claim was read there.
- **[snippet]** = seen only in a search-engine result snippet or summary; the ID and title exist in the index but the content was not opened. Re-check before citing in the paper.
- **[prior]** = ID/claim from the researcher's background knowledge (pre-mid-2026), not re-opened this session. Treat as unverified.
- Preprint vs peer-reviewed is stated per item where known.

## Q1. Has any work since 2025 done exactly K-C (online SfM-anchored relative depth for NBV / active reconstruction)? If not, what is closest?

### Takeaway
No. Searches found no paper that, inside an NBV or active-reconstruction loop, anchors a relative-depth foundation model to the planner's own incremental SfM sparse points and fuses the result into a TSDF for view scoring. The pieces exist separately: (a) offline SfM-anchored monocular depth + TSDF fusion (ISPRS 2026, Murre, SMDGS, VFM-Recon); (b) online scale alignment of monocular depth to SLAM/VIO sparse points for mapping, not planning (VI-Depth, GeoRefine, HI-SLAM2, endoscopy multi-map SLAM); (c) monocular / RGB-only active reconstruction that gets depth some other way (ActMVS: MVS; AREA3D: VGGT confidence with given poses, no scale; FrontierNet / Next Best Sense: metric-depth models or a depth camera).

### Cited Findings
**Closest: offline SfM-anchored monocular depth fused into TSDF (no planning)**
- Dou, Yu, Wang, Zhan, "Learning-based Monocular Depth Estimation for Photogrammetric 3D Reconstruction", ISPRS Archives XLIX-B2-2026, pp. 1345-1354 (peer-reviewed conference archive). Uses off-the-shelf MDE models without fine-tuning; SfM sparse points are used either as inference-time priors (model outputs globally consistent depth) or as a post-hoc scale correction; depth maps are fused with TSDF. Abstract names no specific models (mentions "denoising steps" and "ensemble size", which suggests a diffusion model, e.g. Marigold-type) and gives no metrics in the abstract; no view planning. This is K-C's fusion half done offline — [ISPRS Archives page, fetched](https://isprs-archives.copernicus.org/articles/XLIX-B2-2026/1345/2026/isprs-archives-XLIX-B2-2026-1345-2026.html)
- VFM-Recon (Ming et al., arXiv 2603.12657, v2 24 Oct 2026, comments say accepted to IEEE RA-L): adds a "lightweight scale alignment stage" so vision-foundation-model depth, which is scale-ambiguous, can be fused volumetrically with poses from another source; trained on ScanNet, Tanks and Temples F1 73.5 vs 35.7 SimpleRecon and 67.0 pi3. Abstract does not say whether alignment is global/local/shift or online; no planning — [arXiv abs, fetched](https://arxiv.org/abs/2603.12657)
- SMDGS (IEEE TVCG 2026): aligns monocular depth to the sparse SfM cloud with a nearest-neighbour scheme and uses it to regularise 3D Gaussian splatting (offline, no planning) — [DOI 10.1109/tvcg.2026.3682676, snippet](https://doi.org/10.1109/tvcg.2026.3682676); [PubMed 41979958, snippet](https://pubmed.ncbi.nlm.nih.gov/41979958/)
- MP-SfM (CVPR 2025, arXiv 2504.20040) puts monocular depth/normal priors inside SfM; it argues next-image selection by inlier-count is unstable and lifting points with monodepth makes registration more robust, and warns that dense matchers such as MASt3R can hallucinate inliers across surfaces. Relevant to K-C because the planner's own SfM is the anchor source — [arXiv 2504.20040, snippet](https://arxiv.org/pdf/2504.20040)
- Murre (CVPR 2025, SfM-guided diffusion monodepth, offline) is already known to Kinetix; not re-checked here.

**Online alignment to sparse SLAM / VIO points (mapping, not planning)**
- GeoRefine (arXiv 2205.01656): scales a pretrained depth network's predictions to SLAM map points by least squares because monocular SLAM is at arbitrary scale — [arXiv, snippet](https://arxiv.org/pdf/2205.01656)
- VI-Depth (Wofk et al., ICRA 2023, arXiv 2303.12134 [prior]) aligns monocular depth to sparse visual-inertial depth with global scale **and shift**, then dense scale refinement; this is the closest published template for K-C's "robust scale+shift in inverse depth" step (cited via a later paper's summary) — [snippet via search; original ID prior](https://arxiv.org/abs/2303.12134)
- 3D densification for multi-map monocular VSLAM in endoscopy (arXiv 2503.14346): per-keyframe scale aligning the depth map with the sparse points via Least Median of Squares + non-linear refinement (robust, online, scale only) — [arXiv, snippet](https://arxiv.org/pdf/2503.14346)
- HI-SLAM2 (arXiv 2411.17982): joint depth-and-scale adjustment (JDSA) module to resolve the scale ambiguity of monocular depth priors in monocular Gaussian SLAM — [arXiv, snippet](https://arxiv.org/html/2411.17982)
- Accord (arXiv 2611.25279, preprint): one camera + IMU, metric dense mapping, focuses on inter-window depth-scale consistency while keeping the VIO metric trajectory — [arXiv, snippet](https://arxiv.org/pdf/2611.25279)
- S^3 (arXiv 2611.35174, preprint): fuses UniDepthV2 metric single-frame depth with VGGT multi-view-consistent scale-free geometry in monocular 3DGS SLAM (training-free) — [arXiv, snippet](https://arxiv.org/pdf/2611.35174)
- Scalix (arXiv 2608.17553, preprint, submitted to IEEE): monocular SLAM with a per-keyframe scale state against drift — [arXiv, snippet](https://arxiv.org/pdf/2608.17553)
- CodeMapping (arXiv 2107.08994): sparse-point conditioning "acts as an online scale adjustment" — [arXiv, snippet](https://arxiv.org/html/2107.08994v1)

**Active / NBV systems with learned depth (none anchors to own SfM)**
- ActMVS (Pu, Han, Lian; arXiv 2606.01367, submitted 31 May 2026; comments list ICRA 2026): claims to be "the first framework for monocular active reconstruction"; depth from multi-view stereo guided by a view factor graph plus global depth optimisation; competitive with RGB-D methods (ActiveGS, NARUTO) on Replica. Next pose scored by view completeness + travel distance. Not SfM-anchored foundation depth — [arXiv abs, fetched](https://arxiv.org/abs/2606.01367); evaluation details [snippet](https://arxiv.org/html/2606.01367v1)
- AREA3D (Xu, Gan, Gu, Li, Zhan, Pfister; arXiv 2512.05131, v2 30 Jul 2026; listed as **CVPR 2026**): VGGT per-pixel depth confidence normalised and splatted into a voxel uncertainty field, fused with a VLM (InternVL3) semantic field; greedy NBV with frustum uncertainty decay (factor 0.3). **Poses are inputs; metric scale is not addressed; no SfM anchoring; no RGB-D/depth-sensor comparison; only rendering metrics (PSNR/SSIM/LPIPS), no geometric accuracy; simulation only** (CoppeliaSim, Habitat; Replica + OmniObject3D, object-level 4 initial / 25 total views); ~135-139 s total wall-clock for 5-40 views, hardware unstated — [arXiv abs, fetched](https://arxiv.org/abs/2512.05131); [HTML v2, fetched](https://arxiv.org/html/2512.05131v2)
- OA-NBV (arXiv 2603.11072, preprint, v2 Sep 2026): occlusion-aware NBV for viewing partially occluded humans; abstract does not state sensor or depth model — not related to foundation depth — [arXiv abs, fetched](https://arxiv.org/abs/2603.11072)
- Next Best Sense (2410.04680), FrontierNet (2501.04597, RA-L 2025) are already known to Kinetix (depth camera / Metric3D v2 metric depth, not SfM-anchored). FrontierNet confirmed in search index — [arXiv 2501.04597, snippet](https://arxiv.org/pdf/2501.04597)

### Inferences
- The K-C novelty claim survives this update, but it must be phrased narrowly: "online anchoring of relative foundation depth to the planner's own incremental SfM points, used to drive NBV scoring". Each individual step (scale+shift fit to sparse points, TSDF of anchored monodepth, NBV with learned depth) has prior art; the combination inside the loop does not, as far as found.
- Reviewers will likely cite VI-Depth (scale+shift to sparse VIO), ISPRS 2026 (SfM-anchored MDE + TSDF, offline) and AREA3D (feed-forward 3D for NBV, CVPR 2026). K-C should cite all three and position against them: AREA3D needs poses and ignores scale and geometry accuracy; ISPRS 2026 is offline and has no planning; VI-Depth is VIO-anchored mapping.
- AREA3D is the strongest new competitor for the "feed-forward 3D for NBV" angle and is peer-reviewed (CVPR 2026); it is a natural baseline or at least a related-work row.

### Gaps
- Full text of the ISPRS 2026 paper (which MDE models, metrics) was not read; check whether it reports AbsRel comparable to Kinetix's 0.035.
- VFM-Recon's alignment method (global/local/shift, online?) not read; open the v2 HTML.
- Searches cannot prove absence; a targeted Google Scholar / Semantic Scholar sweep for "scale-aligned monocular depth" + "next best view" in RA-L/IROS 2026 proceedings is still worth doing.

## Q2. Has any work run a same-planner mono vs stereo vs RGB-D comparison (K-B)? Closest?

### Takeaway
No controlled same-planner comparison of monocular vs small-baseline stereo (vs RGB-D) for NBV or active reconstruction was found. The closest items compare across *methods* (ActMVS vs RGB-D planners), compare depth *estimators* outside any planner (Jetson AGX Orin 2026 benchmark), or compare learned vs stereo depth for *navigation* on one drone (arXiv 2506.14975). K-B's 2x2 (planning depth x reconstruction input) design remains unclaimed.

### Cited Findings
- ActMVS compares its monocular pipeline against *different* RGB-D planners (ActiveGS, NARUTO) on eight Replica scenes, not the same planner with swapped sensors — [arXiv html, snippet](https://arxiv.org/html/2606.01367v1); [abs, fetched](https://arxiv.org/abs/2606.01367)
- AREA3D has no depth-sensor or RGB-D baseline at all (baselines: random/uniform, naive VLM planner, AIR-Embodied, FisherRF) — [HTML v2, fetched](https://arxiv.org/html/2512.05131v2)
- "Which Depth Estimator for Jetson AGX Orin? A 2026 Benchmark of Monocular and Stereo Methods" (Leaf Jiang, NODAR Inc.; arXiv 2610.27199, 19 Oct 2026, preprint; **author discloses commercial interest in stereo**): same hardware, same ground truth (Middlebury 2014, 10 indoor scenes 1.3-7.6 m). "Every stereo method beat every monocular method, even when monocular models received an oracle scale." Edge "flying points": 17-46% for monocular vs 2-9% learned stereo vs ~1% libSGM. Not a planning study — [arXiv html, fetched](https://arxiv.org/html/2610.27199v1)
- arXiv 2506.14975 ("Time-Optimized Safe Navigation ... through Learning Based Depth Completion"): on a real quadrotor, compares learned depth completion against Intel D455 stereo; reports learned depth better than the camera's stereo and agreement on scale within the common range. Navigation, not NBV — [arXiv, snippet](https://arxiv.org/pdf/2506.14975)
- MonoSpheres (arXiv 2511.17299; snippet says IEEE RA-L 2026): monocular-only UAV exploration; states exploration with only a monocular camera is "largely unsolved" and that depth-from-motion "will not, in principle, work reliably" without handling parallax and textureless surfaces. Monocular only, no stereo arm — [arXiv, snippet](https://arxiv.org/pdf/2511.17299)
- StereoPolicy (arXiv 2605.09989) compares stereo vs monocular RGB vs RGB-D inputs, but for manipulation policies, not view planning — [arXiv html, snippet](https://arxiv.org/html/2605.09989v1)
- Survey background: stereo degrades toward monocular when baseline << object distance; RGB-D limited by active range and pattern size — [PMC survey, snippet](https://pmc.ncbi.nlm.nih.gov/articles/PMC11415689/)

### Inferences
- K-B "first controlled study" phrasing is still defensible as of 2026-12-02, with the qualifier "to our knowledge" and an explicit related-work paragraph naming ActMVS (cross-method), the Jetson benchmark (estimator-level, no planner) and 2506.14975 (navigation).
- The Jetson benchmark is useful for K-B's hypothesis: at indoor 1-3 m object range, even a 63 mm baseline gives large disparities, so stereo should beat anchored monodepth as *reconstruction input*; the interesting K-B question is whether it matters for *planning*, where SfM-anchored monodepth may be "good enough". Note its conflict of interest when citing.
- RGB-D is a natural third arm (Next Best Sense-style), but the 2x2 mono/stereo design is the novel core; adding RGB-D only as a reference row keeps scope.

### Gaps
- No search covered IROS 2026 / ICRA 2026 proceedings directly; a sensor-ablation table could be buried in an NBV paper's supplementary. Not found in this session.

## Q3. Which current depth model is the best drop-in for anchoring to sparse SfM points at 5-40 views, and what runs on Jetson Orin NX in < 1-2 s?

### Takeaway
For K-C (per-image depth then scale+shift fit to SfM points), affine-invariant shape quality matters more than metric scale. On the only same-hardware 2026 benchmark, after oracle median scaling MoGe-2-L (~3.8% AbsRel), UniDepth V2-B (~3.9%), Metric3D v2-L (~4.0%) beat DA3 (~6.0%) and DA-V2-S (~8.9%); raw metric output is poor for all (12-60% AbsRel). DA-V2-S is the fastest (11.5 ms on AGX Orin, TensorRT FP16) and is ~0.1 s-class on Orin NX; MoGe-2 / UniDepthV2 Large are 0.2 s on AGX Orin and plausibly <1 s on Orin NX, but no Orin NX numbers exist for them. Multi-view feed-forward models (VGGT, pi3, DA3 any-view, MapAnything) give cross-view-consistent geometry but are heavy and have no verified Orin NX runtimes.

### Cited Findings
**Same-hardware benchmark (Jetson AGX Orin 64GB, JetPack 6.2, TensorRT 10.3 FP16 timing, MAXN; accuracy mostly FP32 PyTorch; Middlebury 2014 10 scenes)** — all from [arXiv 2610.27199 html, fetched](https://arxiv.org/html/2610.27199v1):

| Model | Input | AGX Orin GPU time | Metric AbsRel | Oracle-scaled AbsRel |
|---|---|---|---|---|
| Depth Anything V2-S (native) | 518x770 | 11.5 ms | 29.9% | ~8.9% |
| Depth Anything V2-B | 518x770 | 26.8 ms | 30.6% | n/r |
| Depth Anything V2-L | 518x770 | 84.5 ms | 32.5% | n/r |
| Depth Anything 3 Metric-L (true focal) | 350x504 | 33.2 ms | 12.3% | ~6.0% |
| Depth Pro (true focal) | 1536x1536 | 802.5 ms | 12.0% | n/r |
| UniDepth V2-S / L (true intrinsics) | 644x938 | 42.5 / 182.1 ms | 24.7% / 20.5% | V2-B ~3.9% |
| MoGe-2-S / L (true focal) | 700x1008 | 72.6 / 211.6 ms | 33.3% / 19.2% | L ~3.8% |
| Metric3D v2-S / L (true focal) | 616x1064 | 54.5 / 265.3 ms | 60.1% / 56.9% | L ~4.0% |
| ESS stereo (NVIDIA) | 576x960 | 8.6 ms | 0.70% | — |
| Fast-FoundationStereo 20-30-48 | 384x576 | 67.7 ms | 0.64% | — |
| libSGM quarter-res | ~497x720 | 6.1 ms | 1.18% | — |

- Same paper: FP16 TensorRT engines changed DA-V2-S full-res output by 17.5% and Depth Pro by 1.9%, so accuracy should be checked after FP16 export; monocular error does not improve above native input resolution and metric scale drifts beyond it (e.g., Metric3D v2 at full res) — [arXiv 2610.27199, fetched](https://arxiv.org/html/2610.27199v1)
- **No Orin NX numbers in that benchmark** — [fetched](https://arxiv.org/html/2610.27199v1)
- Orin NX data points: fine-tuned DA-V2 ViT-S, batch 4, TensorRT BF16 at 480x300: ~98.6 ms / 10.1 FPS on Orin NX vs ~50 ms / 19.9 FPS on AGX Orin (per batch of 4) — [arXiv 2603.01999, snippet](https://arxiv.org/pdf/2603.01999). This ~2x NX/AGX ratio is the only measured scaling factor found.
- DepthART (arXiv 2607.17099, preprint): its own tiny relative-depth models on Orin NX 8GB reach 102/86/55 FPS at 224^2 and 34/28/16 FPS at 448^2 (S/B/L, FP32+TF32); reports TensorRT FP16 gives the highest throughput — [arXiv, snippet](https://arxiv.org/pdf/2607.17099)
- DA-V2 metric at 392^2 FP16 ~10.1 ms engine-only on Orin Nano (model size unstated) — [kornia/vision-rt, snippet](https://github.com/kornia/vision-rt); TensorRT C++ port of DA-V2 — [alicaank/DepthAnythingV2-TensorRT, snippet](https://github.com/alicaank/DepthAnythingV2-TensorRT); old report that TRT was not faster than ONNX on Orin NX — [spacewalk01 issue #35, snippet](https://github.com/spacewalk01/depth-anything-tensorrt/issues/35)
- Other third-party rankings disagree: LuMon (lunar, arXiv 2604.09352) MapAnything and UniDepthV2 tied best AbsRel 0.03 — [snippet](https://arxiv.org/html/2604.09352); Pumpire (arXiv 2610.12423) MoGe-2 best overall depth+intrinsics but UniDepthV2 better at distance estimation — [snippet](https://arxiv.org/html/2610.12423)
- Depth Anything 3 (arXiv 2511.10647): single transformer for any-view depth + pose; authors claim it significantly outperforms VGGT in multi-view geometry and pose accuracy (self-reported) — [arXiv, snippet](https://arxiv.org/pdf/2511.10647)
- MoGe-2 (arXiv 2507.02546): monocular geometry with metric scale and sharp details — [arXiv, snippet](https://arxiv.org/pdf/2507.02546)
- LoopVGGT (arXiv 2611.38227, preprint): training-free looped inference applied to VGGT, pi3, DA3 and MapAnything (efficiency, not planning) — [snippet](https://arxiv.org/pdf/2611.38227); VGGT-Omega (arXiv 2605.15195) — [snippet](https://arxiv.org/pdf/2605.15195)
- IDs not re-checked this session [prior]: VGGT (arXiv 2503.11651, CVPR 2025), pi3 (arXiv 2507.13347), MapAnything (arXiv 2509.13414), UniDepthV2 (arXiv 2502.20110), Depth Pro (arXiv 2410.02073, ICLR 2025), MASt3R-SfM (arXiv 2409.19152, 3DV 2025), Prompt Depth Anything (arXiv 2412.14015, CVPR 2025; conditions DA on sparse/low-res metric depth — a learned alternative to post-hoc scale+shift). Metric3D v2 confirmed as TPAMI 2024 — [ACM DL, snippet](https://dl.acm.org/doi/10.1109/TPAMI.2024.3444912)

### Inferences
- Recommended order for K-C ablation: keep **DA-V2-S/B** as the fast default (fits <0.2 s on Orin NX by the ~2x AGX->NX ratio, inference only), and test **MoGe-2** and **UniDepthV2** (best oracle-scaled AbsRel, i.e. best shape for anchoring) and **DA3** as drop-ins. Since K-C fits scale+shift anyway, metric output is irrelevant; the oracle-scaled column is the relevant one, and Kinetix's 0.035 AbsRel with SfM anchoring is in the same band as the best oracle-scaled models on Middlebury (different data, not directly comparable).
- Estimated Orin NX budgets (inference only, extrapolated with the ~2x factor, unverified): DA-V2-S ~25 ms, DA3-Metric-L ~70 ms, UniDepthV2-L ~0.4 s, MoGe-2-L ~0.45 s, Depth Pro ~1.6 s (borderline). All but Depth Pro fit the 1-2 s budget; this needs a trtexec measurement on the actual Orin NX 16GB.
- Multi-view feed-forward models (VGGT/pi3/MapAnything/DA3 any-view) are better framed as a *baseline* for the planner (AREA3D-style) than as K-C's depth source: memory grows with view count (5-40 views), and their outputs are still scale-free unless poses/metric inputs are given (MapAnything accepts poses).
- FP16 export can silently degrade DA-V2-S (17.5% deviation reported); K-C should validate AbsRel after TensorRT conversion.

### Gaps
- No verified Orin NX (or Orin NX 16GB) runtimes for DA3, MoGe-2, UniDepthV2, VGGT, pi3 or MapAnything were found.
- No paper benchmarks these models specifically under "scale+shift fit to sparse SfM points at 5-40 views" for single indoor objects; the closest is oracle median scaling on Middlebury.
- Few-view pose accuracy tables for DA3 / pi3 / MapAnything were not read this session.

## Q4. What do recent papers report about the reliability of monocular / metric depth for planning (failure modes, scale drift)?

### Takeaway
Consistent message across 2025-2026: zero-shot metric depth is not metric enough for geometry (12-60% AbsRel on indoor scenes even with true intrinsics), scale drifts with resolution, domain and range, and monocular depth produces many "flying" points at depth discontinuities — exactly where NBV frontiers and object silhouettes are. Scale anchoring (to SLAM/SfM/VIO or a sensor) is the common fix. No paper was found that measures how these errors change *planning decisions* (view choice, coverage) as opposed to depth or reconstruction error.

### Cited Findings
- Monocular models need true focal length/intrinsics and still show 12-60% AbsRel; stereo improves with resolution, monocular does not and its metric scale shifts outside training resolution; 17-46% of monocular edge points are "flying" vs 2-9% learned stereo — [arXiv 2610.27199, fetched](https://arxiv.org/html/2610.27199v1)
- Recent metric models (Metric3D, UniDepth, MoGe, Depth Anything, Depth Pro) "still exhibit small but persistent scale drift in novel environments" — [Gamma-from-Mono, arXiv 2512.04303, snippet](https://arxiv.org/html/2512.04303)
- Foundation models show "scale-collapse": distant landmarks metrically underestimated — [WildMoGe / "Honey, I Shrunk the Arc de Triomphe!", arXiv 2606.02379, snippet](https://arxiv.org/pdf/2606.02379)
- Metric3D v2 notes affine-invariant models fail to recover metric scale, and mono-SLAM suffers scale drift in large scenes — [arXiv 2404.15506, snippet](https://arxiv.org/html/2404.15506v1)
- Monocular-only UAV exploration: depth-from-motion unreliable without parallax handling and on textureless surfaces — [MonoSpheres arXiv 2511.17299, snippet](https://arxiv.org/pdf/2511.17299)
- MASt3R-style dense matchers can hallucinate inliers across surfaces; inlier-count next-view selection is unstable — [MP-SfM arXiv 2504.20040, snippet](https://arxiv.org/pdf/2504.20040)
- Feed-forward VGGT confidence used as an uncertainty proxy (AREA3D) is evaluated only by rendering metrics, not geometry, so its reliability for geometric NBV is unproven — [arXiv 2512.05131v2, fetched](https://arxiv.org/html/2512.05131v2)
- GO-PRE (arXiv 2607.29037) argues surrogate uncertainty signals can be misaligned with rendering fidelity — [snippet](https://arxiv.org/pdf/2607.29037)
- ActMVS: single-image depth ablation raises Chamfer from 2.4 to 46 cm (given in the task brief from earlier Kinetix reading; not re-opened this session) — [arXiv 2606.01367](https://arxiv.org/abs/2606.01367)

### Inferences
- The Jetson benchmark's 30% (DA-V2) to 12% (DA3) metric AbsRel is consistent with Kinetix's own 0.20 unanchored vs 0.035 SfM-anchored result: anchoring removes most of the error, and the remaining error is shape/edge error.
- Edge "flying points" are the most planning-relevant failure: they create false surfaces/frontiers around object silhouettes in a TSDF. K-C should report a silhouette/edge metric or mask low-confidence edge pixels before fusion; this is also where stereo (K-B) should differ most.
- A K-B result showing planning is robust to monodepth errors while reconstruction is not would be new evidence; nothing found measures that split.

### Gaps
- No study found that quantifies the effect of depth error on NBV view choice or coverage efficiency.
- Other new 2026 feed-forward-for-exploration items seen only as snippets: "From Views to Worlds" (arXiv 2610.24676; VLM active exploration, DA3 by default, VGGT gives slight drop) — [snippet](https://arxiv.org/pdf/2610.24676); Auto3R (arXiv 2512.04528, data-driven uncertainty for automated scanning) — [snippet](https://arxiv.org/pdf/2512.04528); DA-NBV (arXiv 2608.08025, ships, UAV future work) — [snippet](https://arxiv.org/pdf/2608.08025); Hestia (arXiv 2508.01014) — [snippet](https://arxiv.org/pdf/2508.01014); "Active Visual Perception: Opportunities and Challenges" survey (arXiv 2512.03687) — [snippet](https://arxiv.org/pdf/2512.03687). Their depth sources were not checked; open before citing.
