# Kinetix documentation

[← Repository](../README.md)

The main doc. It gives the project overview and links to every other doc in the repo. Each topic has one home doc; this page
only points to them. If two docs disagree, the home wins.

## Overview

Kinetix captures **few, well-chosen images** of an indoor object or a whole room with a drone and reconstructs it with a standard
photogrammetry pipeline (COLMAP SfM, then MVS or 3D Gaussian Splatting). The method is **monocular**; the drone's ZED Mini also
gives stereo, which runs through the same loop as a measured comparison. One planner runs on four tiers, from offline replay (T0) to
real flight (T3), on the `bisg_isaac` digital twin (Isaac Sim 6.0 + Pegasus + PX4 + MAVROS) and the real drone.

Two areas share the repo. They meet only at the run directory and the small `kinetix/` library ([working together](development.md#working-together)).

```mermaid
flowchart LR
    B["bisg_isaac<br/>sim twin + real drone"]
    A["acquisition/<br/>NBV planner + rigs"]
    D[("run directory<br/>data/&lt;run&gt;/")]
    R["reconstruction/<br/>SfM, densify, evaluate"]
    K["kinetix/<br/>shared library + CLI"]
    B -- images + poses --> A
    A -- writes --> D
    D -- reads --> R
    K -.- A
    K -.- R
```

## Research questions

1. **RQ1 (Registration)** How much of a planner's predicted gain survives SfM registration, and does a registration-aware rule recover it?
2. **RQ2 (Sensing)** What is depth for in NBV photogrammetry: choosing views or building the model?
3. **RQ3 (Method)** Can a monocular planner recover the planning value of depth, with scale taken from its own SfM?
4. **RQ4 (Transfer)** Do the conclusions of RQ1–RQ3 survive PX4 dynamics and a real flight?

Hypotheses, metrics and novelty status: [research-questions](paper/research-questions.md) (proposed, [D14](decisions.md#d14--four-research-questions-registration-loss-becomes-a-question-nq-becomes-a-metric-2026-11-02-proposed)). Objects vs rooms is still open: [scope](paper/scope.md).

## Documentation map

Each link is the home doc of its topic.

| Area | Status and plan | Research | Implementation |
| --- | --- | --- | --- |
| System (`kinetix/`) | [Roadmap: steps S1–S8, phases, dates](roadmap.md) | [Methodology: stages M0–M9, validation V0–V8, N@q, statistics](methodology.md) | [Architecture: tiers T0–T3, module map, method × rig](architecture.md) · [Interfaces: protocols, CLI, ROS topics, frames](interfaces.md) · [Data format: run directory, pools, bench](data-format.md) |
| Acquisition | [Todo: where we are, next up](acquisition/todo.md) · [Lab log: dated results, run IDs](acquisition/log.md) | [Sensing study: mono vs stereo (RQ2)](paper/research/mono-vs-stereo.md) | [Planner: session loop, rooms, NBV scoring](acquisition/architecture.md) · [ROS 2 node graph](acquisition/ros-pipeline.md) |
| Reconstruction | [Todo](reconstruction/todo.md) | [Benchmark: baselines, metrics, reporting](paper/benchmark.md) | [Package overview](../reconstruction/README.md) · [Offline pipeline](reconstruction/pipeline.md) |
| Paper | [Publication plan: contributions, venue, gates G1–G5](paper/publication-plan.md) | [Research questions](paper/research-questions.md) · [Scope: objects vs rooms](paper/scope.md) · [Related work and bibliography](paper/research/related_work.md) · [Literature searches](paper/research/reports/) | — |

Shared:

- [Development](development.md): [setup](development.md#setup), [testing](development.md#testing), [debugging a run](development.md#debug-a-run), [working together](development.md#working-together) (ownership, branches, data sync)
- [Decisions](decisions.md): D01–D14, why things are as they are
- [Glossary](glossary.md): project labels with their academic terms, and field terms
- [Archive](archive/): the original pitch and week plan (2026-10), superseded

## Status and timeline

Object testbed on one scene (`office_buddha`). The evaluation is frozen except the N@q level (S1; V0–V2 green). Next is the
SfM-registration predictor (S2). Whole-room capture (tour + explore) flies on the twin and is parked. Target: IROS 2027. Current
status: [acquisition/todo](acquisition/todo.md) "Where we are". Steps and dates: [roadmap](roadmap.md).
