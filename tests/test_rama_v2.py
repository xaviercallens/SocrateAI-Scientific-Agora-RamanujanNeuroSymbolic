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
