# Kinetix

*Fewer flights. Smarter views. Better models.*

Adaptive next-best-view photogrammetry of indoor objects and whole rooms with a monocular drone. Simulation and flight run on
the `bisg_isaac` digital twin (`~/bisg_isaac`) (Isaac Sim 6.0 + Pegasus + PX4 + MAVROS).

**Status (2026-12-02):** object testbed on one scene (`office_buddha`). The evaluation is frozen except the N@q level (S1; V0–V2
green), next is the SfM-registration predictor (S2). Whole-room capture (tour + explore) flies on the twin and is parked. Steps and
dates: [docs/roadmap.md](docs/roadmap.md); what is open: [docs/acquisition/todo.md](docs/acquisition/todo.md).

## Quick start

```bash
uv sync --extra ml
uv run python scripts/check_env.py
```

## Commands

| Command | Description |
|---|---|
| `uv run kinetix run --scene S --method M --rig dry --strict` | one capture session → `data/<run>/` (rigs: `dry`, `pool`, `isaac`, `mavros`) |
| `uv run kinetix check data/<run>` | consistency check of run directories; the gate before the next step |
| `uv run kinetix sfm data/<run>` | offline SfM over a run's frames → `data/<run>/sfm/` |
| `uv run kinetix eval data/<run>` | score the SfM model against the scene's ground truth |
| `uv run kinetix bench --matrix config/bench/<name>.yaml` | scenes × methods × seeds × budgets → `results.csv` + `report.md` |
| `uv run kinetix pool make --scene S` | render a view pool for offline replay (T0) |
| `uv run pytest` | unit + `t0` tests (`-m t1` / `-m t2` need the sim) |

All flags: [docs/interfaces.md §6](docs/interfaces.md#6-cli-kinetix-via-uv-run-kinetix-). Setup, tests, debugging: [docs/development.md](docs/development.md).

## Documentation

📖 **Start here: [docs/](docs/README.md)** for the overview, research questions and links to every doc. Architecture:
[docs/architecture.md](docs/architecture.md). Why things are as they are: [docs/decisions.md](docs/decisions.md).

## Contributing

Two areas share this repo ([Working together](docs/development.md#working-together)): `acquisition/` decides which images are taken,
`reconstruction/` what is made from them, and `kinetix/` is the small library both use. Each area has its own branch and todo;
shared paths (`kinetix/`, interfaces, data format, publication plan, dependencies) change in a separate PR.
