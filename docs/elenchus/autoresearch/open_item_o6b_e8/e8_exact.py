#!/usr/bin/env python3
"""Exact checks of the numbers behind E8SphericalDesign.lean and SphericalDesignSeven.lean.

    python3 -I e8_exact.py > outputs/e8_exact_output.jsonl

Python integers and fractions only; no library outside the standard one. One JSON line per check, then one
summary line. Exit code 0 only if every check is as expected.

A polynomial in y_0, ..., y_7 is a dictionary from exponent tuples to integers, so an "identity" below is an
equality of polynomials, coefficient by coefficient, and not an agreement at sample points.

Checks marked `control` are altered copies that MUST be refused: the row is as expected when the comparison
fails. They show that the comparisons used here can fail.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from itertools import combinations, product
from math import comb

N = 8
ROWS: list[dict] = []


def row(check: str, ok: bool, kind: str = "check", **facts) -> None:
    ROWS.append({"check": check, "kind": kind, **facts, "as_expected": bool(ok)})
    print(json.dumps(ROWS[-1], ensure_ascii=False), flush=True)


# ---------------------------------------------------------------- polynomials
def p_add(p: dict, q: dict, c: int = 1) -> dict:
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) + c * v
        if out[k] == 0:
            del out[k]
    return out


def p_mul(p: dict, q: dict) -> dict:
    out: dict = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            out[k] = out.get(k, 0) + v1 * v2
    return {k: v for k, v in out.items() if v != 0}


def p_scale(p: dict, c) -> dict:
    return {k: v * c for k, v in p.items() if v * c != 0}


def p_pow(p: dict, n: int, nvars: int) -> dict:
    out = {tuple([0] * nvars): 1}
    for _ in range(n):
        out = p_mul(out, p)
    return out


def linear_pow(v: tuple, d: int) -> dict:
    """(v . y)^d as a polynomial, by the multinomial formula over the non-zero coordinates of v. The
    multinomial coefficient is built as a product of binomial coefficients, so every number is an integer."""
    support = [i for i, x in enumerate(v) if x != 0]
    if not support:
        return {} if d else {tuple([0] * len(v)): 1}
    out: dict = {}

    def rec(pos: int, left: int, expo: list, coeff: int) -> None:
        x = v[support[pos]]
        if pos == len(support) - 1:
            key = [0] * len(v)
            for i, k in zip(support, expo + [left]):
                key[i] = k
            out[tuple(key)] = out.get(tuple(key), 0) + coeff * x ** left
            return
        for k in range(left + 1):
            rec(pos + 1, left - k, expo + [k], coeff * comb(left, k) * x ** k)

    rec(0, d, [], 1)
    return {k: c for k, c in out.items() if c != 0}


def moment_poly(vectors, d: int) -> dict:
    out: dict = {}
    for v in vectors:
        out = p_add(out, linear_pow(v, d))
    return out


def power_sum(k: int, nvars: int = N) -> dict:
    """y_0^k + ... + y_{nvars-1}^k."""
    return {tuple(k if j == i else 0 for j in range(nvars)): 1 for i in range(nvars)}


def evaluate(p: dict, y) -> int:
    total = 0
    for expo, c in p.items():
        term = c
        for e, yi in zip(expo, y):
            if e:
                term *= yi ** e
        total += term
    return total


def determinant(rows) -> Fraction:
    """Determinant of a square matrix of integers, by elimination on fractions."""
    m = [[Fraction(x) for x in r] for r in rows]
    n, det = len(m), Fraction(1)
    for c in range(n):
        pivot = next((r for r in range(c, n) if m[r][c] != 0), None)
        if pivot is None:
            return Fraction(0)
        if pivot != c:
            m[c], m[pivot] = m[pivot], m[c]
            det = -det
        det *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            if f:
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return det


# ---------------------------------------------------------------- the 240 roots
def roots_as_in_lean():
    """The two families of the Lean file, in doubled coordinates."""
    first = []
    for i, j in combinations(range(N), 2):
        for s1 in (1, -1):
            for s2 in (1, -1):
                v = [0] * N
                v[i], v[j] = 2 * s1, 2 * s2
                first.append(tuple(v))
    second = []
    for p in (1, -1):
        for b in product((1, -1), repeat=3):
            for c in product((1, -1), repeat=3):
                second.append((b[0], b[1], b[2], p * b[0] * b[1] * b[2], c[0], c[1], c[2], p * c[0] * c[1] * c[2]))
    return first, second


def in_e8(v) -> bool:
    """The lattice in doubled coordinates: all even or all odd, and the sum divisible by four."""
    return (all(x % 2 == 0 for x in v) or all(x % 2 != 0 for x in v)) and sum(v) % 4 == 0


def main() -> int:
    first, second = roots_as_in_lean()
    roots = first + second
    rootset = set(roots)
    row("count", len(first) == 112 and len(second) == 128 and len(rootset) == 240,
        first_kind=len(first), second_kind=len(second), distinct=len(rootset))

    box = [v for v in product(range(-2, 3), repeat=N) if in_e8(v)]
    norm8 = {v for v in box if sum(x * x for x in v) == 8}
    row("construction_equals_lattice_vectors_of_square_sum_8", norm8 == rootset,
        lattice_vectors_in_the_box=len(box), with_square_sum_8=len(norm8))
    sums = sorted({sum(x * x for x in v) for v in box})
    row("minimum_in_the_box", sums[0] == 0 and sums[1] == 8 and sum(1 for v in box if not any(v)) == 1,
        smallest_square_sums=sums[:4], box="{-2,...,2}^8")
    row("square_sum_and_opposite", all(sum(x * x for x in v) == 8 for v in roots)
        and all(tuple(-x for x in v) in rootset for v in roots))
    r0 = roots[0]
    dist: dict = {}
    for v in roots:
        s = sum(a * b for a, b in zip(r0, v))
        dist[s] = dist.get(s, 0) + 1
    row("scalar_products_with_one_root", dist == {8: 1, 4: 56, 0: 126, -4: 56, -8: 1},
        doubled_scalar_product_to_count={str(k): dist[k] for k in sorted(dist)})

    p2, p4, p6 = power_sum(2), power_sum(4), power_sum(6)
    p2_2, p2_3 = p_mul(p2, p2), p_mul(p_mul(p2, p2), p2)
    moments = {d: moment_poly(roots, d) for d in range(1, 9)}
    row("odd_moments_vanish", all(moments[d] == {} for d in (1, 3, 5, 7)))
    row("moment_two", moments[2] == p_scale(p2, 240), identity="sum (v.y)^2 = 240 p2")
    row("moment_four", moments[4] == p_scale(p2_2, 576), identity="sum (v.y)^4 = 576 p2^2")
    row("moment_six", moments[6] == p_scale(p2_3, 1920), identity="sum (v.y)^6 = 1920 p2^3",
        monomials=len(moments[6]))

    a = {d: moment_poly(first, d) for d in (2, 4, 6)}
    b = {d: moment_poly(second, d) for d in (2, 4, 6)}
    row("first_kind_formulas", a[2] == p_scale(p2, 112)
        and a[4] == p_add(p_scale(p2_2, 192), p_scale(p4, 256))
        and a[6] == p_add(p_scale(p_mul(p2, p4), 3840), p_scale(p6, -2048)),
        identities="112 p2; 192 p2^2 + 256 p4; 3840 p2 p4 - 2048 p6")
    row("second_kind_formulas", b[2] == p_scale(p2, 128)
        and b[4] == p_add(p_scale(p2_2, 384), p_scale(p4, -256))
        and b[6] == p_add(p_add(p_scale(p2_3, 1920), p_scale(p_mul(p2, p4), -3840)), p_scale(p6, 2048)),
        identities="128 p2; 384 p2^2 - 256 p4; 1920 p2^3 - 3840 p2 p4 + 2048 p6")

    p2_4 = p_mul(p2_2, p2_2)
    ones = tuple([1] * N)
    ratios = sorted({Fraction(moments[8][k], p2_4[k]) for k in p2_4 if k in moments[8]})
    row("moment_eight_is_not_a_multiple_of_p2_to_the_4",
        len(ratios) > 1 and moments[8].get(ones, 0) != 0 and ones not in p2_4,
        coefficient_ratios=[str(r) for r in ratios], coefficient_of_y0_to_y7=moments[8].get(ones, 0))

    ya, yb = (2, 2, 0, 0, 0, 0, 0, 0), (2, 1, 1, 1, 1, 0, 0, 0)
    ma = sum(sum(v[i] * ya[i] for i in range(N)) ** 8 for v in roots)
    mb = sum(sum(v[i] * yb[i] for i in range(N)) ** 8 for v in roots)
    design8 = Fraction(105 * 240, 8 * 10 * 12 * 14) * 8 ** 4
    row("eighth_moment_at_the_two_witnesses",
        sum(x * x for x in ya) == 8 and sum(x * x for x in yb) == 8 and ma == 40894464 and mb == 30572544
        and ma == evaluate(moments[8], ya) and mb == evaluate(moments[8], yb)
        and Fraction(ma, 4096) == 9984 and Fraction(mb, 4096) == 7464 and design8 == 7680,
        doubled=[ma, mb], unit_roots=[str(Fraction(ma, 4096)), str(Fraction(mb, 4096))],
        value_for_an_8_design_of_240_points=str(design8))
    for d in (2, 4, 6):
        same = all(sum(sum(v[i] * y[i] for i in range(N)) ** d for v in roots) == evaluate(moments[d], y)
                   for y in (ya, yb))
        if not same:
            row(f"evaluation_degree_{d}", False)

    n, card = 8, 240
    row("constants_of_the_unit_roots",
        Fraction(240, 8) == Fraction(card, n) == 30
        and Fraction(576, 64) == Fraction(3 * card, n * (n + 2)) == 9
        and Fraction(1920, 512) == Fraction(15 * card, n * (n + 2) * (n + 4)) == Fraction(15, 4),
        values=["30", "9", "15/4"], scale="(2 sqrt 2)^-d = 1/8, 1/64, 1/512 for d = 2, 4, 6")
    # the sixth moment of the sphere in dimensions 1, 2, 3, known in closed form:
    # x^6 on {1, -1}; cos^6 on the circle, of average binom(6, 3)/2^6; z^6 on the 2-sphere, of average 1/7
    row("sphere_constant_in_dimensions_1_2_3",
        [Fraction(15, m * (m + 2) * (m + 4)) for m in (1, 2, 3)] == [Fraction(1), Fraction(20, 64), Fraction(1, 7)],
        formula="15/(n(n+2)(n+4))", values=["1", "5/16", "1/7"])

    # the sums of powers of the eight "halves" (halfSum_* in the Lean file), as identities in a0..a3
    ok_half = True
    e4 = lambda *e: tuple(e)  # noqa: E731
    for sp in (1, -1):
        halves = [(s1, s2, s3, sp * s1 * s2 * s3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
        q = {j: moment_poly(halves, j) for j in range(0, 7)}
        s2_, s4_, s6_ = power_sum(2, 4), power_sum(4, 4), power_sum(6, 4)
        prod_all = {e4(1, 1, 1, 1): 1}
        pairs = {}
        for i, j in combinations(range(4), 2):
            pairs[tuple(2 if k in (i, j) else 0 for k in range(4))] = 1
        four_two = {}
        for i in range(4):
            for j in range(4):
                if i != j:
                    four_two[tuple(4 if k == i else 2 if k == j else 0 for k in range(4))] = 1
        triples = {}
        for t in combinations(range(4), 3):
            triples[tuple(2 if k in t else 0 for k in range(4))] = 1
        ok_half &= q[0] == {e4(0, 0, 0, 0): 8} and q[1] == {} and q[3] == {} and q[5] == {}
        ok_half &= q[2] == p_scale(s2_, 8)
        ok_half &= q[4] == p_add(p_add(p_scale(s4_, 8), p_scale(pairs, 48)), p_scale(prod_all, 192 * sp))
        ok_half &= q[6] == p_add(p_add(p_add(p_scale(s6_, 8), p_scale(four_two, 120)), p_scale(triples, 720)),
                                 p_scale(p_mul(prod_all, s2_), 960 * sp))
    row("sums_of_powers_of_the_halves", ok_half, degrees="0 to 6, for both values of the sign p")

    # polarisation identities of SphericalDesignSeven.lean; the variables stand for scalar products
    def lin(coeffs):
        return {tuple(1 if k == i else 0 for k in range(len(coeffs))): c for i, c in enumerate(coeffs) if c}

    def lp(coeffs, d=6):
        return p_pow(lin(coeffs), d, len(coeffs))

    lhs = {(2, 2, 2): 360}
    rhs: dict = {}
    for s in ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)):
        rhs = p_add(rhs, lp(s))
    for s in ((1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)):
        rhs = p_add(rhs, lp(s), -2)
    for s in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        rhs = p_add(rhs, lp(s), 4)
    row("polarisation_13_terms", lhs == rhs, identity="360 u^2 v^2 w^2 = 4 sums - 2 * 6 sums + 4 * 3 sixth powers")

    # 64 abcdef = [(a+b)^2 - (a-b)^2] [(c+d)^2 - (c-d)^2] [(e+f)^2 - (e-f)^2], and each product of three
    # squares is a combination of 13 sixth powers by the identity above: here the product is checked directly
    six = {(1, 1, 1, 1, 1, 1): 64}
    prod6: dict = {}
    for s1 in (1, -1):
        for s2 in (1, -1):
            for s3 in (1, -1):
                term = p_mul(p_mul(p_pow(lin((1, s1, 0, 0, 0, 0)), 2, 6), p_pow(lin((0, 0, 1, s2, 0, 0)), 2, 6)),
                             p_pow(lin((0, 0, 0, 0, 1, s3)), 2, 6))
                prod6 = p_add(prod6, term, s1 * s2 * s3)
    row("polarisation_8_signed_terms", six == prod6,
        identity="64 abcdef = sum over signs of s1 s2 s3 (a + s1 b)^2 (c + s2 d)^2 (e + s3 f)^2")

    lhs2 = {(4, 2): 360}
    rhs2 = p_add(p_add(p_add(p_add(p_add(p_scale(lp((1, 1)), 16), p_scale(lp((1, -1)), 16)), lp((1, 2)), -1),
                             lp((1, -2)), -1), lp((1, 0)), -30), lp((0, 1)), 96)
    row("polarisation_6_terms", lhs2 == rhs2,
        identity="360 a^4 e^2 = 16 (a+e)^6 + 16 (a-e)^6 - (a+2e)^6 - (a-2e)^6 - 30 a^6 + 96 e^6")

    simple = [(1, -1, -1, -1, -1, -1, -1, 1), (2, 2, 0, 0, 0, 0, 0, 0), (-2, 2, 0, 0, 0, 0, 0, 0),
              (0, -2, 2, 0, 0, 0, 0, 0), (0, 0, -2, 2, 0, 0, 0, 0), (0, 0, 0, -2, 2, 0, 0, 0),
              (0, 0, 0, 0, -2, 2, 0, 0), (0, 0, 0, 0, 0, -2, 2, 0)]
    # the matrix of Mathlib's lemma CartanMatrix.E_eight_eq, copied by hand from Mathlib/LinearAlgebra/Matrix/Cartan.lean
    cartan = [[2, 0, -1, 0, 0, 0, 0, 0], [0, 2, 0, -1, 0, 0, 0, 0], [-1, 0, 2, -1, 0, 0, 0, 0],
              [0, -1, -1, 2, -1, 0, 0, 0], [0, 0, 0, -1, 2, -1, 0, 0], [0, 0, 0, 0, -1, 2, -1, 0],
              [0, 0, 0, 0, 0, -1, 2, -1], [0, 0, 0, 0, 0, 0, -1, 2]]
    gram = [[sum(x * y for x, y in zip(u, v)) for v in simple] for u in simple]
    row("simple_roots", all(v in rootset for v in simple) and gram == [[4 * c for c in r] for r in cartan],
        gram_is="4 times the matrix copied from CartanMatrix.E_eight_eq")

    outside = (1, -1, -1, -1, -1, -1, -1, -1)
    gram_outside = [[sum(x * y for x, y in zip(u, v)) for v in [outside] + simple[1:]] for u in [outside] + simple[1:]]
    row("simple_roots_last_sign", gram_outside == gram and not in_e8(outside) and sum(outside) == -6,
        vector=list(outside),
        meaning="with the last sign of the first vector changed the Gram matrix is the same and the vector is not "
                "in the lattice: the Gram matrix alone does not fix the eight vectors")

    # the lattice: residues modulo 4. v.v modulo 8 and v.w modulo 4 depend on the classes modulo 4 only
    classes = [v for v in product(range(4), repeat=N) if in_e8(v)]
    even_ok = all(sum(x * x for x in v) % 8 == 0 for v in classes)
    integral_ok = all(sum(x * y for x, y in zip(v, w)) % 4 == 0 for v in classes for w in classes)
    row("lattice_even_and_integral", len(classes) == 256 and even_ok and integral_ok,
        classes_modulo_4=len(classes), index_in_Z8=4 ** N // len(classes),
        meaning="sum of squares divisible by 8 and sums of products divisible by 4, on all pairs of classes")
    det_simple = determinant(simple)
    det_gram = determinant(gram)
    row("simple_roots_basis", abs(det_simple) == 256 == 4 ** N // len(classes) and det_gram == 4 ** 8
        and determinant(cartan) == 1,
        determinant_of_the_eight_vectors=str(det_simple), determinant_of_the_gram_matrix=str(det_gram),
        determinant_of_the_cartan_matrix=str(determinant(cartan)),
        meaning="the eight vectors span a sublattice of index 256 of Z^8, the index of the lattice itself: they "
                "generate the lattice")

    def coefficients(v):
        """The coefficients of exists_coeff_of_inE8 in E8SphericalDesign.lean."""
        s4, k = sum(v) // 4, v[7]
        a = [(x + k) // 2 for x in v]
        return [k, s4 + k, s4 + 2 * k - a[0], a[2] + a[3] + a[4] + a[5] + a[6], a[3] + a[4] + a[5] + a[6],
                a[4] + a[5] + a[6], a[5] + a[6], a[6]]

    wrong = 0
    for v in box:
        c = coefficients(v)
        if tuple(sum(c[i] * simple[i][j] for i in range(N)) for j in range(N)) != v:
            wrong += 1
    row("coefficients_on_the_simple_roots", wrong == 0 and len(box) > 240,
        lattice_vectors_tested=len(box), wrong=wrong,
        meaning="the integer coefficients written in the Lean proof give back every lattice vector of the box")

    # the second family without the sign p in the last coordinate (the mutant definition_second_family)
    altered = []
    for p in (1, -1):
        for b in product((1, -1), repeat=3):
            for c in product((1, -1), repeat=3):
                altered.append((b[0], b[1], b[2], p * b[0] * b[1] * b[2], c[0], c[1], c[2], c[0] * c[1] * c[2]))
    all_false = (-1, -1, -1, 1, -1, -1, -1, -1)
    not_in = [v for v in altered if not in_e8(v)]
    row("second_family_without_the_sign", len(set(altered)) == 128 and all_false in altered
        and not in_e8(all_false) and sum(all_false) == -6 and len(not_in) == 64,
        vectors=len(set(altered)), outside_the_lattice=len(not_in), example=list(all_false))

    c1, c2 = (1, 1, 1, 1, 1, 1, 1, -1), (2, 2, 2, 2, 0, 0, 0, 0)
    row("the_two_lean_controls", sum(x * x for x in c1) == 8 and not in_e8(c1) and c1 not in rootset
        and in_e8(c2) and sum(x * x for x in c2) == 16 and c2 not in rootset)

    # one root of each pair {v, -v}: the first non-zero coordinate is positive
    half_set = [v for v in roots if next(x for x in v if x != 0) > 0]
    total = tuple(sum(v[i] for v in half_set) for i in range(N))
    row("half_of_the_roots_without_symmetry",
        len(half_set) == 120 and all(p_scale(moment_poly(half_set, d), 2) == moments[d] for d in (2, 4, 6))
        and any(total),
        points=len(half_set), even_moments="half of those of the 240 roots, in degrees 2, 4, 6",
        sum_of_the_vectors=list(total),
        meaning="the moments of degree 2, 4, 6 are those of the sphere for 120 points and the first moment is not zero")

    # the other convention for the signs (the mutant definition_sign_convention): the same 240 vectors, and three
    # statements on the helper `sgn` of the Lean file that become false
    def lean_roots(sgn) -> set:
        out = set()
        for i, j in combinations(range(N), 2):
            for b1 in (False, True):
                for b2 in (False, True):
                    v = [0] * N
                    v[i], v[j] = 2 * sgn(b1), 2 * sgn(b2)
                    out.add(tuple(v))
        for q in product((False, True), repeat=7):
            pp, b, c = sgn(q[0]), [sgn(x) for x in q[1:4]], [sgn(x) for x in q[4:7]]
            out.add((b[0], b[1], b[2], pp * b[0] * b[1] * b[2], c[0], c[1], c[2], pp * c[0] * c[1] * c[2]))
        return out

    def helper_failures(sgn) -> dict:
        """Numbers of cases in which three statements of the Lean file on `sgn` fail."""
        decide = sum(1 for a in (1, -1) if sgn(a == 1) != a)
        xor4 = sum(1 for a, b, c, d in product((False, True), repeat=4)
                   if sgn(not (a ^ b ^ c ^ d)) * sgn(a) * sgn(b) * sgn(c) != sgn(d))
        last = sum(1 for a in product((False, True), repeat=8)
                   if sum(sgn(x) for x in a) % 4 == 0
                   and sgn(not (a[0] ^ a[1] ^ a[2] ^ a[3])) * sgn(a[4]) * sgn(a[5]) * sgn(a[6]) != sgn(a[7]))
        return {"sgn_decide_of_sq_eq_one": decide, "sgn_xor_mul": xor4, "sgn_last_of_four_dvd": last}

    def sgn_lean(b: bool) -> int:
        return 1 if b else -1

    def sgn_other(b: bool) -> int:
        return -1 if b else 1

    fail_lean, fail_other = helper_failures(sgn_lean), helper_failures(sgn_other)
    row("sign_convention_changed", lean_roots(sgn_lean) == rootset and lean_roots(sgn_other) == rootset
        and not any(fail_lean.values()) and all(fail_other.values()),
        same_240_vectors=lean_roots(sgn_other) == rootset, failing_cases_with_the_convention_of_the_file=fail_lean,
        failing_cases_with_the_other_convention=fail_other,
        meaning="with -1 for true the set is the same and three statements on the helper are false")

    # vectors outside the lattice (the mutants without the hypothesis of membership)
    e1, ones = (1,) + (0,) * 7, (1,) * N
    row("a_vector_outside_the_lattice", not in_e8(e1) and in_e8(ones) and sum(x * x for x in e1) % 8 == 1
        and sum(x * y for x, y in zip(ones, e1)) % 4 == 1 and all(in_e8(v) for v in simple),
        vector=list(e1), sum_of_squares=1, sum_of_products_with_the_vector_of_ones=1,
        meaning="e1 is not in the lattice; the eight vectors are in it, and so is every integer combination of them")
    row("first_kind_alone_does_not_generate", all(x % 2 == 0 for v in first for x in v) and in_e8(ones),
        meaning="the 112 vectors of the first kind have even coordinates; (1,...,1) is in the lattice")

    # the regular heptagon: a 6-design of the circle, not a 7-design, and not its own opposite (the mutant
    # seven_from_six_without_symmetry). Exact arithmetic in Z[z]/(1 + z + ... + z^6), z a primitive 7th root of 1:
    # a vertex is (x, y) with x = (z^j + z^-j)/2 and y = (z^j - z^-j)/(2i).
    def cyc_reduce(c: list) -> tuple:
        """An element given by coefficients of z^0, z^1, ... reduced to the basis 1, z, ..., z^5."""
        r = [0] * 7
        for k, x in enumerate(c):
            r[k % 7] += x
        return tuple(r[k] - r[6] for k in range(6))

    def cyc_mul(u: tuple, v: tuple) -> tuple:
        c = [0] * 11
        for i, x in enumerate(u):
            for j, y in enumerate(v):
                c[i + j] += x * y
        return cyc_reduce(c)

    def cyc_pow(u: tuple, n: int) -> tuple:
        out = (1, 0, 0, 0, 0, 0)
        for _ in range(n):
            out = cyc_mul(out, u)
        return out

    def monomial_sum(a: int, b: int) -> tuple:
        """Sum over the seven vertices of (z^j + z^-j)^a (z^j - z^-j)^b."""
        total = [0] * 6
        for j in range(7):
            plus = cyc_reduce([1 if k in (j, (7 - j) % 7) else 0 for k in range(7)]) if j else (2, 0, 0, 0, 0, 0)
            minus_c = [0] * 7
            minus_c[j] += 1
            minus_c[(7 - j) % 7] -= 1
            term = cyc_mul(cyc_pow(plus, a), cyc_pow(cyc_reduce(minus_c), b))
            total = [t + x for t, x in zip(total, term)]
        return tuple(total)

    def double_factorial(n: int) -> int:
        return 1 if n <= 0 else n * double_factorial(n - 2)

    def circle_average(a: int, b: int) -> Fraction:
        if a % 2 or b % 2:
            return Fraction(0)
        return Fraction(double_factorial(a - 1) * double_factorial(b - 1), double_factorial(a + b))

    def heptagon_average(a: int, b: int):
        """The average of x^a y^b over the seven vertices, or None if it is not a rational number."""
        s7 = monomial_sum(a, b)
        if any(s7[1:]):
            return None
        if b % 2:
            return Fraction(0) if s7[0] == 0 else None
        return Fraction((-1) ** (b // 2) * s7[0], 7 * 2 ** (a + b))

    agree = {d: all(heptagon_average(a, d - a) == circle_average(a, d - a) for a in range(d + 1)) for d in range(8)}
    opposite = any(cyc_reduce([1 if k in (j, i) else 0 for k in range(7)] if i != j else
                              [2 if k == j else 0 for k in range(7)]) == (0,) * 6
                   for i in range(7) for j in range(7))
    row("heptagon_six_not_seven", all(agree[d] for d in range(7)) and not agree[7] and not opposite
        and heptagon_average(7, 0) == Fraction(1, 64),
        monomials_of_degree_at_most_6="the average over the seven vertices is the average over the circle",
        degree_7="x^7 has the average 1/64 over the vertices and 0 over the circle",
        own_opposite=opposite,
        meaning="a 6-design that is not its own opposite and is not a 7-design")

    # controls: altered data that the comparisons above must refuse
    row("control_first_kind_alone_fourth_moment", a[4] != p_scale(p2_2, Fraction(a[4][(4, 0, 0, 0, 0, 0, 0, 0)])),
        kind="control", altered="only the 112 roots of the first kind: the fourth moment is not a multiple of p2^2")
    signs_all = [tuple(s) for s in product((1, -1), repeat=N)]
    m4 = moment_poly(first + signs_all, 4)
    row("control_no_parity_condition_fourth_moment", m4 != p_scale(p2_2, m4[(4, 0, 0, 0, 0, 0, 0, 0)]),
        kind="control", altered="the 112 roots and all 256 sign vectors: the fourth moment is not a multiple of p2^2",
        vectors=len(first) + len(signs_all))
    row("control_wrong_constant", moments[4] != p_scale(p2_2, 577), kind="control", altered="577 in place of 576")
    row("control_eighth_moment_as_radial", moments[8] != p_scale(p2_4, moments[8][(8, 0, 0, 0, 0, 0, 0, 0)]),
        kind="control", altered="the eighth moment compared with a multiple of p2^4")
    m4 = moment_poly(first + altered, 4)
    row("control_second_family_without_the_sign", m4 != p_scale(p2_2, 576)
        and moment_poly(first + altered, 2) == p_scale(p2, 240),
        kind="control", altered="the second family without the sign p in its last coordinate: the fourth moment is "
                                "not 576 p2^2 (the second moment is still 240 p2)")
    lost = [v for v in roots if v != roots[0]]
    row("control_one_root_removed", moment_poly(lost, 2) != p_scale(p2, 240) and len(lost) == 239,
        kind="control", altered="239 roots: the second moment is not 240 p2")

    bad = sum(1 for r in ROWS if not r["as_expected"])
    print(json.dumps({"summary": True, "rows": len(ROWS),
                      "checks": sum(1 for r in ROWS if r["kind"] == "check"),
                      "controls": sum(1 for r in ROWS if r["kind"] == "control"),
                      "not_as_expected": bad}), flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
