# Kinetix docs: start here

Each topic has **one home**. Other docs link to it instead of repeating it; if two docs disagree, the home wins. Read in the order of
your role and stop when you have what you need.

## Reading paths

| You want to | Read, in order |
|---|---|
| understand the project in 15 min | [paper/research-questions.md](paper/research-questions.md) §2 → [architecture.md](architecture.md) §1, §3, §3a → [roadmap.md](roadmap.md) "Steps to submission" |
| know what to do next (acquisition) | [acquisition/todo.md](acquisition/todo.md) "Where we are" + "Next up" → the step in [roadmap.md](roadmap.md) → its V-check in [methodology.md](methodology.md) §4 |
| work on acquisition (planner, rigs, flight) | [architecture.md](architecture.md) §3a, §4 → [acquisition/architecture.md](acquisition/architecture.md) → [interfaces.md](interfaces.md) → [acquisition/todo.md](acquisition/todo.md) |
| work on reconstruction / evaluation | [data-format.md](data-format.md) §3 → [reconstruction/pipeline.md](reconstruction/pipeline.md) → [methodology.md](methodology.md) §4 → [reconstruction/todo.md](reconstruction/todo.md) |
| write or review the paper | [paper/research-questions.md](paper/research-questions.md) → [paper/research/related_work.md](paper/research/related_work.md) → [methodology.md](methodology.md) (§2.1: evidence for every stage) → [paper/benchmark.md](paper/benchmark.md) → [paper/publication-plan.md](paper/publication-plan.md) |
| set up a machine | [setup.md](setup.md) → [testing.md](testing.md) |

## One home per topic

| Topic | Home | Elsewhere only as a link |
|---|---|---|
| research questions, contributions K-A–K-D (proposed), novelty status | [paper/research-questions.md](paper/research-questions.md) | ADR-K14 records the decision |
| contributions C1–C5 (in force until ADR-K14 is accepted), venue, gates G1–G5, release | [paper/publication-plan.md](paper/publication-plan.md) | CLAUDE.md, benchmark.md |
| related work and the bibliography `[n]` | [paper/research/related_work.md](paper/research/related_work.md) | every doc cites `[n]` from it |
| literature searches (dated evidence) | [paper/research/reports/](paper/research/reports/) | raw notes in `research_notes/` |
| the method stages M0–M9, validation checks V0–V8, flight gate, N@q definition and statistics | [methodology.md](methodology.md) | benchmark.md, evaluation.yaml |
| baselines, metrics, matrices, reporting rules | [paper/benchmark.md](paper/benchmark.md) | `config/bench/` |
| steps S1–S8, phases K0–K6, dates | [roadmap.md](roadmap.md) | todo files, publication-plan §5 |
| what is open now (acquisition) | [acquisition/todo.md](acquisition/todo.md) | — |
| dated results and run IDs (acquisition) | [acquisition/log.md](acquisition/log.md) | — |
| system, tiers T0–T3, module map, method × rig | [architecture.md](architecture.md) | — |
| session loop, rooms (tour, explore), NBV scoring, constraints | [acquisition/architecture.md](acquisition/architecture.md) (§5–8 continue architecture.md) | — |
| APIs, ROS topics, frames | [interfaces.md](interfaces.md) (change here first) | — |
| run directory, pools, bench folders | [data-format.md](data-format.md) | — |
| why things are as they are (ADR-K01…K14) | [decisions.md](decisions.md) | — |
| who owns what, branches, data sync | [collaboration.md](collaboration.md) | — |

## Every document, one line each

| Doc | Answers | Kind |
|---|---|---|
| [architecture.md](architecture.md) | what the system is, tiers T0–T3, module map, the method × rig table (§3a) | reference |
| [methodology.md](methodology.md) | the method stage by stage, why each stage (§2.1, cited), validation V0–V8, statistics and N@q (§6), threats | reference |
| [interfaces.md](interfaces.md) | Python protocols, ROS topics, frames | contract |
| [data-format.md](data-format.md) | what a run directory, pool and bench folder contain | contract |
| [decisions.md](decisions.md) | ADR-K01…K14 | record |
| [roadmap.md](roadmap.md) | steps to submission S1–S8, K-phase deliverables | plan |
| [testing.md](testing.md), [setup.md](setup.md) | test levels and markers; install, environment, data root | how-to |
| [collaboration.md](collaboration.md) | owners, folder tree, branches, frozen runs, data sync | how-to |
| [acquisition/todo.md](acquisition/todo.md) | checklist: where we are, next up, open items by step, watch list | plan |
| [acquisition/log.md](acquisition/log.md) | lab notebook: dated results with numbers and run IDs | record |
| [acquisition/architecture.md](acquisition/architecture.md), [acquisition/ros-pipeline.md](acquisition/ros-pipeline.md) | the planner loop, rooms, NBV; ROS 2 node graph (proposed, ADR-K09) | reference |
| [reconstruction/pipeline.md](reconstruction/pipeline.md), [reconstruction/todo.md](reconstruction/todo.md) | the offline pipeline; author B's todo | area |
| [paper/research-questions.md](paper/research-questions.md) | RQ1–RQ4, K-A–K-D, novelty status (ADR-K14, proposed) | paper |
| [paper/publication-plan.md](paper/publication-plan.md) | C1–C5, venue, gates, risks, release | paper |
| [paper/benchmark.md](paper/benchmark.md) | baselines, metrics, matrices | paper |
| [paper/research/related_work.md](paper/research/related_work.md) | related work by theme, gaps, bibliography | paper |
| [paper/research/mono-vs-stereo.md](paper/research/mono-vs-stereo.md) | the sensing study design (RQ2) | paper |
| [paper/research/reports/](paper/research/reports/) | literature searches: objects 2026-10-08, rooms 2026-10-28, update 2026-12 | evidence |
| [archive/](archive/) | the original pitch and week plan (2026-10), superseded | history |

## Debug a run

Each step has a gate: do not start the next until `kinetix check` says `ok` for this one.

| Debug aid | What it does | Where |
|---|---|---|
| `WARN` lines in `log.txt` | every frame and step is checked as it is written (finite poses, unit quaternions, the image/depth files exist, finite gains), and Python/numpy warnings land here too, not only on stderr; `summary.warnings` counts them | always on (kinetix/checks.py, runlog.py) |
| `stop_reason: error` | a crash still closes the run: traceback in `log.txt`, `summary.error` | always on |
| `--strict` | the first NaN (`np.seterr(invalid="raise")`), Python warning or check problem raises, so the traceback points at the line that made it. On `mavros` it ends the flight and the rig lands | `kinetix run ... --strict` |
| `kinetix check <runs>` | the same checks offline + stop reason, frame count, `uses_gt` vs the method table; notes the failed moves and the reached-vs-target and pose-vs-GT error | after every run, every tier |

1. **Same method, simplest rig first, strict.** `uv run kinetix run --scene <scene> --method <m> --rig dry --strict planner.budget=5`,
   then `kinetix check <run>`. If it fails here, the fault is in the planner, not in ROS, Isaac or PX4 ([architecture.md](architecture.md)
   §3a lists which rig each method can use).
2. **Read the run directory** ([data-format.md](data-format.md) §3), in this order: `grep -E "WARN|ERROR" log.txt`, then `log.txt` (one
   line per step: chosen view, gain, feasible count, pose error), `steps.jsonl` (`top5` candidates, `n_feasible`, `error` of a failed
   move), `frames.jsonl` (`pose` vs `gt_pose`), `run.yaml` (resolved config, `uses_gt`, git sha, `summary`).
3. **Then climb the tiers**: `pool` (T0, rendered views, `--strict`) → `isaac` (T1, `--strict`) → `mavros` on the sim (T2) → real (T3).
   On T2/T3 run without `--strict` (a warning should not land the drone) and gate on `kinetix check` afterwards. A result that changes
   between two tiers is caused by what the higher tier adds: continuous poses, then dynamics and the ZED twin, then the real sensors.
4. **Score it**: `uv run kinetix eval <run>` (SfM, then metrics against the GT). `uv run python -m acquisition.compare <runs>` puts
   runs side by side with the config keys that differ.
