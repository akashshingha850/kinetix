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

## Documentation

Start at **[docs/README.md](docs/README.md)**: reading paths by role, the one home of each topic, and how to debug a run. Two authors
share this repo ([docs/collaboration.md](docs/collaboration.md)): `acquisition/` decides which images are taken, `reconstruction/`
what is made from them, and `kinetix/` is the small library both use.
