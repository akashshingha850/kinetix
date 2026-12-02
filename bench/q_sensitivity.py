"""V1 q decision (methodology.md §6): how N@q reacts to q and to a shift of F_ref. `python bench/q_sensitivity.py [<bench dir>]`, default bench/dense."""
import statistics as st
import sys
from pathlib import Path

from bench.report import curves, f_of, kendall_tau, load, seed_n_at_q
from kinetix.config import kinetix_data

UNREACHED = 120                 # a cell that never reaches q counts as this many views in the means: above the largest budget (80), otherwise arbitrary
QS = [0.8, 0.85, 0.9, 0.95, 1.0]

rows = load([Path(sys.argv[1]) if len(sys.argv) > 1 else kinetix_data() / "bench/dense"])
cur, _ = curves(rows)
prefixes = {}                   # scene -> {budget: F of the reference prefix}
for r in rows:
    if r["label"] == "reference":
        prefixes.setdefault(r["scene"], {})[int(r["budget"])] = f_of(r)
scenes = sorted(prefixes)
methods = sorted({lab for _, _, lab in cur})


def table(fref: dict, qs: list) -> dict:
    """{q: (share of cells reaching q, {method: mean N@q over its cells})}."""
    out = {}
    for q in qs:
        cells = {m: [n for k, c in cur.items() if k[2] == m for n in seed_n_at_q(c, q * fref[k[1]])] for m in methods}
        every = [n for v in cells.values() for n in v]
        out[q] = (sum(n is not None for n in every) / len(every),
                  {m: st.mean(UNREACHED if n is None else n for n in v) for m, v in cells.items()})
    return out


def rank(means: dict) -> list:
    return sorted(means, key=means.get)


fr = {s: prefixes[s][max(prefixes[s])] for s in scenes}
print("F_ref / prefixes / spread:", {s: (fr[s], [prefixes[s][k] for k in sorted(prefixes[s])], round(max(prefixes[s].values()) - min(prefixes[s].values()), 3)) for s in scenes})
base = table(fr, QS)
headline = rank(base[0.9][1])
for q in QS:
    print(f"q={q}: pairs reaching q within 80 views {base[q][0]:.0%}; Kendall tau of method ranking vs q=0.9: {kendall_tau(rank(base[q][1]), headline):.2f}")
for d in (-0.03, 0, 0.03):
    t = table({s: fr[s] + d for s in scenes}, [0.9, 0.95])
    for q in (0.9, 0.95):
        print(f"F_ref {d:+.2f}, q={q}: reach {t[q][0]:.0%}, mean N@q over methods {st.mean(t[q][1].values()):.1f}, tau vs base {kendall_tau(rank(t[q][1]), headline):.2f}")
for name, f in (("max prefix", max), ("mean prefix", st.mean)):
    alt = {s: f(prefixes[s].values()) for s in scenes}
    t = table(alt, [0.9])
    print(name, {s: round(alt[s], 3) for s in scenes}, "reach", f"{t[0.9][0]:.0%}", "tau vs base", round(kendall_tau(rank(t[0.9][1]), headline), 2))
