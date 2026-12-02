"""bench/report.py: N@q interpolation and Kendall's tau."""
import math

from bench.report import QS, fmt_n, kendall_tau, n_at_q, seed_n_at_q


def test_n_at_q_interpolates_between_budgets():
    assert abs(n_at_q([5, 10, 20], [0.2, 0.5, 0.9], 0.7) - 15.0) < 1e-9
    assert n_at_q([5, 10], [0.8, 0.9], 0.5) == 5.0
    assert n_at_q([5, 10], [0.1, 0.2], 0.5) is None


def test_seed_n_at_q_is_per_seed():
    row = lambda s, f: {"seed": s, "fscore_1pct": f, "eval_valid": "True"}   # noqa: E731
    c = {10: [row("0", "0.2"), row("1", "0.8")], 20: [row("0", "0.6"), row("1", "0.9")]}
    assert seed_n_at_q(c, 0.5) == [17.5, 10.0]                 # the mean curve (0.5 at N = 10) would say 10
    ns = seed_n_at_q(c, 0.7)
    assert ns == [None, 10.0] and fmt_n(ns) == "10.0 (1/2)"
    assert fmt_n([None, None]) == "–"


def test_headline_q_comes_first():
    assert QS[0] == 0.9                                        # report.py uses QS[0] as the headline (config/bench/evaluation.yaml)


def test_kendall_tau():
    assert kendall_tau(list("abcd"), list("abcd")) == 1.0
    assert kendall_tau(list("abcd"), list("dcba")) == -1.0
    assert math.isclose(kendall_tau(list("abc"), list("acb")), 1 / 3)
