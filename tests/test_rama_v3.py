"""Tests of scripts/rama_v3.py (round 13)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import rama_search as rs  # noqa: E402
import rama_v2 as v  # noqa: E402
import rama_v3 as w  # noqa: E402


def test_kmul_equals_schoolbook():
    a = rs.product_series([1, -2, 0, 3], 200)
    b = rs.product_series([0, 1, -1], 200)
    assert w.kmul(a, b, 200) == v.mul(a, b, 200)


def test_family_u_is_round12_u():
    assert w.FAMILIES["u"] == [-1, 1, 1, -1, 0]


def test_cramer_formulas_hold():
    rep = w.cramer_components(rs.product_series(w.FAMILIES["u"], 300))
    assert rep["A0_times_D_equals_numerator"] and rep["B1_times_D_equals_numerator"]


def test_cramer_formulas_fail_on_a_changed_series():
    u = rs.product_series(w.FAMILIES["u"], 300)
    rep = w.cramer_components(u)
    d = rep["D"]
    assert w.kmul(u[0::3][:100], [x + (1 if i == 50 else 0) for i, x in enumerate(d)], 100) != rep["numerator_A0"]


def test_euler_int_matches_rama_search():
    from fractions import Fraction
    s = rs.product_series([1, -2, 0, 3, 1, -1, 0, 2], 60)
    assert w._euler_int(s, 12) == [int(x) for x in rs.euler_inverse([Fraction(x) for x in s])]


def test_selftest_small():
    rep = w.selftest(seed=7, count=2, n=300)
    assert rep["ok"], rep


def test_dissection_v3_length_not_divisible_by_m():
    """Reading of round 13, finding 1: with len(series) % m != 0 the stage indexed past the end of a base."""
    for n in (300, 301, 302):
        rows = w.dissection_v3(w.family("u", n), (3,), max_period=15)
        stages = sorted((row["of"], row["r"], row["stage"]) for row in rows)
        assert stages == [("1/s", 0, "product"), ("1/s", 1, "two products"), ("1/s", 2, "product"),
                          ("s", 0, "two products"), ("s", 1, "product"), ("s", 2, "product")]
        assert all(row["rebuilt_equal"] and row["length_used"] == 100 for row in rows if row["stage"] == "two products")
