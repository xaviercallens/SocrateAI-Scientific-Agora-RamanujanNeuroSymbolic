#!/usr/bin/env python3
"""Independent V2 exact verification of unit-root and unnormalized root moments for A_2^k (Step 3)."""
from __future__ import annotations

from fractions import Fraction
import sympy as sp

# The 6 unnormalized roots of one copy of A_2 in R^3: e_i - e_j (i != j)
A2_ROOTS: list[tuple[int, int, int]] = [
    (1, -1, 0),
    (-1, 1, 0),
    (1, 0, -1),
    (-1, 0, 1),
    (0, 1, -1),
    (0, -1, 1),
]


def check_in_root_space(a: list[tuple[Fraction, Fraction, Fraction]], k: int) -> None:
    assert len(a) == k, f"expected {k} blocks, got {len(a)}"
    for idx, blk in enumerate(a):
        assert len(blk) == 3
        assert blk[0] + blk[1] + blk[2] == 0, f"block {idx} sum is {sum(blk)} != 0"


def norm_sq_frac(a: list[tuple[Fraction, Fraction, Fraction]]) -> Fraction:
    return sum((c * c for blk in a for c in blk), Fraction(0))


def unit_roots_sympy(k: int) -> list[list[tuple[sp.Expr, sp.Expr, sp.Expr]]]:
    inv_s2 = 1 / sp.sqrt(2)
    roots = []
    for j in range(k):
        for r in A2_ROOTS:
            vec = [
                (inv_s2 * r[0], inv_s2 * r[1], inv_s2 * r[2]) if b == j else (sp.Integer(0), sp.Integer(0), sp.Integer(0))
                for b in range(k)
            ]
            roots.append(vec)
    return roots


def inner_sympy(a: list[tuple[Fraction, Fraction, Fraction]], x: list[tuple[sp.Expr, sp.Expr, sp.Expr]]) -> sp.Expr:
    total = sp.Integer(0)
    for blk_a, blk_x in zip(a, x):
        for ca, cx in zip(blk_a, blk_x):
            total += sp.Rational(ca.numerator, ca.denominator) * cx
    return total


def unnorm_moment_frac(a: list[tuple[Fraction, Fraction, Fraction]], j: int) -> Fraction:
    total = Fraction(0)
    for blk_a in a:
        for r in A2_ROOTS:
            ip = blk_a[0] * r[0] + blk_a[1] * r[1] + blk_a[2] * r[2]
            total += ip ** j
    return total


def F(num: int, den: int = 1) -> Fraction:
    return Fraction(num, den)


def main() -> None:
    test_vectors: dict[int, list[tuple[str, list[tuple[Fraction, Fraction, Fraction]]]]] = {
        1: [
            ("v1 = (1, -1/3, -2/3)", [(F(1), F(-1, 3), F(-2, 3))]),
            ("v2 = (3/2, -1/2, -1)", [(F(3, 2), F(-1, 2), F(-1))]),
            ("hex_x = (7, -7, 0)", [(F(7), F(-7), F(0))]),
            ("hex_y = (8, -5, -3)", [(F(8), F(-5), F(-3))]),
        ],
        2: [
            ("u1 = (1, -1/2, -1/2) + (1/3, 2/3, -1)", [(F(1), F(-1, 2), F(-1, 2)), (F(1, 3), F(2, 3), F(-1))]),
            ("u2 = (3/5, -1/5, -2/5) + (0, 0, 0)", [(F(3, 5), F(-1, 5), F(-2, 5)), (F(0), F(0), F(0))]),
            ("o6_x = (1, -1, 0) + (1, 1, -2)", [(F(1), F(-1), F(0)), (F(1), F(1), F(-2))]),
            ("o6_y = (2, -2, 0) + (0, 0, 0)", [(F(2), F(-2), F(0)), (F(0), F(0), F(0))]),
        ],
        3: [
            (
                "w1 = (1, -1, 0) + (1/2, 1/2, -1) + (1/3, -2/3, 1/3)",
                [(F(1), F(-1), F(0)), (F(1, 2), F(1, 2), F(-1)), (F(1, 3), F(-2, 3), F(1, 3))],
            ),
            (
                "w2 = (2, -1, -1) + (0, 0, 0) + (0, 0, 0)",
                [(F(2), F(-1), F(-1)), (F(0), F(0), F(0)), (F(0), F(0), F(0))],
            ),
            (
                "w3 = (1, -1, 0) + (1, -1, 0) + (1, -1, 0)",
                [(F(1), F(-1), F(0)), (F(1), F(-1), F(0)), (F(1), F(-1), F(0))],
            ),
        ],
    }

    for k in (1, 2, 3):
        uroots = unit_roots_sympy(k)
        card_X = len(uroots)
        n_dim = 2 * k
        assert card_X == 6 * k
        for x in uroots:
            nsq = sp.simplify(sum(c * c for blk in x for c in blk))
            assert nsq == 1, f"unit root norm^2 = {nsq}"

        print(f"=== k = {k} (|X| = {card_X}, n = dim(rootSpace {k}) = {n_dim}) ===")
        for label, a in test_vectors[k]:
            check_in_root_space(a, k)
            a_nsq = norm_sq_frac(a)
            target_m2 = Fraction(card_X, n_dim) * a_nsq
            target_m4 = Fraction(3 * card_X, n_dim * (n_dim + 2)) * (a_nsq ** 2)
            target_m6 = Fraction(15 * card_X, n_dim * (n_dim + 2) * (n_dim + 4)) * (a_nsq ** 3)

            moments_unit: dict[int, Fraction] = {}
            moments_unnorm: dict[int, Fraction] = {}
            for j in range(1, 7):
                # Direct sum over unit roots with sympy sqrt(2)
                s_sym = sp.simplify(sum(inner_sympy(a, x) ** j for x in uroots))
                assert s_sym.is_rational, f"unexpected irrational moment {s_sym}"
                p_num, q_den = int(sp.fraction(s_sym)[0]), int(sp.fraction(s_sym)[1])
                m_unit = Fraction(p_num, q_den)

                # Cross-check with pure fractions on unnormalized roots
                m_unnorm = unnorm_moment_frac(a, j)
                if j % 2 == 1:
                    assert m_unnorm == 0 and m_unit == 0
                else:
                    assert m_unit == m_unnorm / (2 ** (j // 2))
                moments_unit[j] = m_unit
                moments_unnorm[j] = m_unnorm

            assert moments_unit[1] == 0
            assert moments_unit[2] == target_m2, f"m2 mismatch: {moments_unit[2]} != {target_m2}"
            assert moments_unit[3] == 0
            assert moments_unit[5] == 0
            if k == 1:
                assert moments_unit[4] == target_m4, f"k=1 m4 mismatch: {moments_unit[4]} != {target_m4}"
            else:
                assert moments_unit[4] != target_m4, f"k={k} m4 unexpectedly matched target for {label}"

            print(
                f"  {label}: |a|^2 = {a_nsq}\n"
                f"    unit-root moments j=1..6: {[str(moments_unit[j]) for j in range(1, 7)]}\n"
                f"    2nd target (|X|/n)|a|^2 = {target_m2} (match={moments_unit[2] == target_m2})\n"
                f"    4th target 3|X|/(n(n+2))|a|^4 = {target_m4} (actual={moments_unit[4]}, match={moments_unit[4] == target_m4})\n"
                f"    6th sphere target 15|X|/(n(n+2)(n+4))|a|^6 = {target_m6} (actual={moments_unit[6]}, unnorm={moments_unnorm[6]})"
            )
        print()

    # Explicit verification of moment_six_not_radial docstring numbers for k = 1
    hex_x = [(F(7), F(-7), F(0))]
    hex_y = [(F(8), F(-5), F(-3))]
    assert norm_sq_frac(hex_x) == 98 and norm_sq_frac(hex_y) == 98
    m6_unnorm_x = unnorm_moment_frac(hex_x, 6)
    m6_unnorm_y = unnorm_moment_frac(hex_y, 6)
    assert m6_unnorm_x == 15529668, f"got {m6_unnorm_x}"
    assert m6_unnorm_y == 13196868, f"got {m6_unnorm_y}"
    print(
        f"moment_six_not_radial check (k=1, |a|^2 = 98):\n"
        f"  unnormalized moment 6 of 7(e0 - e1)      = {m6_unnorm_x} (unit-root sum = {m6_unnorm_x / 8})\n"
        f"  unnormalized moment 6 of 8e0 - 5e1 - 3e2 = {m6_unnorm_y} (unit-root sum = {m6_unnorm_y / 8})\n"
        f"  difference (unnormalized) = {m6_unnorm_x - m6_unnorm_y}, (unit-root) = {(m6_unnorm_x - m6_unnorm_y) / 8}\n"
        f"ALL STEP 3 CHECKS PASSED."
    )


if __name__ == "__main__":
    main()
