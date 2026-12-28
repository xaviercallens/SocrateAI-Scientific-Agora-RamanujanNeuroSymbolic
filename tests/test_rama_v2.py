"""Small, fast checks of scripts/rama_v2.py (the full self-test is `python3 scripts/rama_v2.py --selftest`)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import pytest  # noqa: E402

import rama_search as rs  # noqa: E402
import rama_v2 as v  # noqa: E402


def test_theta_is_jacobi_triple_product() -> None:
    # f(-x, -x^2) = (x; x)_inf (Euler's pentagonal theorem)
    n = 120
    assert v.theta(1, 2, -1, -1, n) == rs._qpoch(1, 1, n)


def test_compiler_rogers_ramanujan_G() -> None:
    spec = {"kind": "sum", "parts": [{"exp": [1, 0, 0, 1], "den": [[1, 1, 0, 1, 1, 0]]}]}
    assert v.compile_spec(spec, 150) == rs.product_series([1, 0, 0, 1, 0], 150)


def test_theta_stage_finds_G_and_refuses_a_change() -> None:
    g = rs.product_series([1, 0, 0, 1, 0], 150)
    r = v.theta_stage(g)
    assert r is not None and r["denominator"] == "f(-x)" and r["numerator"] == [[0, 1, 2, 3, -1, -1]]
    g[140] += 1
    assert v.theta_stage(g) is None


def test_compiler_gate_on_all_specs() -> None:
    gate = v.compiler_gate(v.load_specs())
    assert gate["ok"] and gate["agree"] == gate["specs"] == gate["canaries_refused"]


def test_class_d_must_be_above_the_limit() -> None:
    with pytest.raises(ValueError):
        rs.decoys(1, 1, 200, d_periods=(13, 18), max_period=20)


def test_pochhammer_with_minus_one() -> None:
    # sum_{n>=0} q^n (-1; q)_n = 1 + 2q + 2q^2 + 4q^3 + ... (reading of round 12, finding 2)
    spec = {"kind": "sum", "parts": [{"exp": [0, 1, 0, 1], "num": [[-1, 0, 0, 1, 1, 0]]}]}
    assert v.compile_spec(spec, 6)[:4] == [1, 2, 2, 4]


def test_sparse_monomials_are_not_a_theta_function() -> None:
    # (1 + x^90 + x^140) / f(-x) was accepted as f(x^90, x^140) / f(-x) (reading of round 12, finding 5)
    n = 400
    num = [0] * n
    for e in (0, 90, 140):
        num[e] = 1
    assert v.theta_stage(v.mul(num, v.inverse(v.denominators(n)["f(-x)"], n), n)) is None
