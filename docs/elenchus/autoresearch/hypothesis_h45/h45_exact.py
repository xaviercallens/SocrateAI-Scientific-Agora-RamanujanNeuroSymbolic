#!/usr/bin/env python3
"""Exact recomputation for hypothesis H45: the coefficients of the three seventh order mock theta functions.

Plain Python integers; nothing is shared with the Lean files. One JSON object per line on the standard output;
the exit code is 1 if a row is not as expected.

With (a; q)_n = (1 - a)(1 - a q) ... (1 - a q^(n-1)):

    F0 = sum_{n >= 0} q^(n^2) / (q^(n+1); q)_n          parts n+1 .. 2n
    F1 = sum_{n >= 1} q^(n^2) / (q^n; q)_n              parts n .. 2n-1     (the usual convention: no term n = 0)
    F2 = sum_{n >= 0} q^(n^2 + n) / (q^(n+1); q)_(n+1)  parts n+1 .. 2n+1

The Lean file H45.lean starts the sum of F1 at n = 0, with the term 1: its a1(0) is 1 where the usual one is 0.
Both conventions are computed here; they differ at m = 0 only.

What is computed, for the exponents m <= N (N = 2000 by default; a window, not a proof):
  * the three series, by multiplying power series, and for m <= 80 a second time by counting partitions with
    parts in an interval by a recursion on the largest part;
  * the first 20 coefficients against the terms displayed by the OEIS (A053275, A053276, A053277), typed here
    from the pages as they were read on 2026-12-27;
  * the order a0 <= a1 <= a2, the exponents where a0 = 0, where a0 = a1, where a1 = a2;
  * the two differences against the series
        sum_{n >= 1} q^(n^2 + n) / (q^(n+1); q)_n   and   sum_{n >= 1} q^(n^2 + n) / (q^(n+2); q)_n ;
  * the numbers that are not sums of 3s and 4s, of 4s and 5s, of 5s, 6s and 7s (the proof uses these three
    lists), and the terms that the Lean proof uses as witnesses;
  * controls that must fail: each list with one element removed, added or changed, and the order with two
    sequences exchanged.
"""
import json
import sys
from functools import lru_cache

N_DEFAULT = 2000
SMALL = 80
OEIS = {  # the terms displayed on the pages, offset 0, first 20
    "A053275 (F0)": [1, 1, 0, 1, 1, 1, 0, 2, 1, 2, 1, 2, 1, 3, 2, 3, 3, 3, 2, 5],
    "A053276 (F1)": [0, 1, 1, 1, 2, 1, 2, 2, 2, 3, 3, 2, 4, 4, 4, 4, 6, 5, 6, 6],
    "A053277 (F2)": [1, 1, 2, 1, 2, 2, 3, 2, 3, 3, 4, 4, 5, 4, 6, 5, 7, 7, 8, 8],
}
ZEROS_A0 = [2, 6]
EQUAL_01 = [0, 1, 3, 5, 7, 11]
EQUAL_12 = [0, 1, 3, 4, 7, 9, 13]
COUNT = {"rows": 0, "controls": 0, "not_as_expected": 0}


def emit(row: dict, control: bool = False) -> bool:
    COUNT["rows"] += 1
    COUNT["controls"] += 1 if control else 0
    row["kind"] = "control" if control else "check"
    if not row["as_expected"]:
        COUNT["not_as_expected"] += 1
    print(json.dumps(row, ensure_ascii=False), flush=True)
    return bool(row["as_expected"])


def term(shift: int, lo: int, hi: int, n_max: int) -> list[int]:
    """Coefficients up to q^n_max of q^shift / ((1 - q^lo) ... (1 - q^hi)); the product is 1 if hi < lo."""
    a = [0] * (n_max + 1)
    if shift > n_max:
        return a
    a[shift] = 1
    for k in range(lo, hi + 1):
        for i in range(shift + k, n_max + 1):
            a[i] += a[i - k]
    return a


def add(a: list[int], b: list[int]) -> list[int]:
    return [x + y for x, y in zip(a, b)]


def series(n_max: int) -> dict[str, list[int]]:
    zero = [0] * (n_max + 1)
    f0, f1, f2, d1, d2 = zero[:], zero[:], zero[:], zero[:], zero[:]
    n = 0
    while n * n <= n_max:
        f0 = add(f0, term(n * n, n + 1, 2 * n, n_max))
        f2 = add(f2, term(n * n + n, n + 1, 2 * n + 1, n_max))
        if n >= 1:
            f1 = add(f1, term(n * n, n, 2 * n - 1, n_max))
            d1 = add(d1, term(n * n + n, n + 1, 2 * n, n_max))
            d2 = add(d2, term(n * n + n, n + 2, 2 * n + 1, n_max))
        n += 1
    return {"F0": f0, "F1": f1, "F2": f2, "D1": d1, "D2": d2}


@lru_cache(maxsize=None)
def parts_in(m: int, lo: int, hi: int) -> int:
    """Number of partitions of m with all parts in lo .. hi, by a recursion on the largest part allowed."""
    if m == 0:
        return 1
    if hi < lo or m < 0:
        return 0
    return parts_in(m - hi, lo, hi) + parts_in(m, lo, hi - 1)


def by_counting(m: int) -> tuple[int, int, int]:
    a0 = sum(parts_in(m - n * n, n + 1, 2 * n) for n in range(0, m + 1) if n * n <= m)
    a1 = sum(parts_in(m - n * n, n, 2 * n - 1) for n in range(1, m + 1) if n * n <= m)
    a2 = sum(parts_in(m - n * n - n, n + 1, 2 * n + 1) for n in range(0, m + 1) if n * n + n <= m)
    return a0, a1, a2


def gaps(gens: list[int], bound: int) -> list[int]:
    """The numbers 1 .. bound that are not sums of elements of gens (with repetition)."""
    ok = [False] * (bound + 1)
    ok[0] = True
    for v in range(1, bound + 1):
        ok[v] = any(v >= g and ok[v - g] for g in gens)
    return [v for v in range(1, bound + 1) if not ok[v]]


def main() -> int:
    n_max = int(sys.argv[1]) if len(sys.argv) > 1 else N_DEFAULT
    s = series(n_max)
    a0, a1u, a2 = s["F0"], s["F1"], s["F2"]
    a1 = a1u[:]
    a1[0] += 1  # the convention of H45.lean: the term n = 0 of F1 is 1
    ms = range(n_max + 1)
    ok = True

    small = min(SMALL, n_max)
    bad = [m for m in range(small + 1) if by_counting(m) != (a0[m], a1u[m], a2[m])]
    ok &= emit({"check": "two_methods", "window": [0, small], "disagreements": bad,
                "note": "product of power series against a count of partitions by recursion",
                "as_expected": not bad})
    for name, key in (("A053275 (F0)", a0), ("A053276 (F1)", a1u), ("A053277 (F2)", a2)):
        ok &= emit({"check": "oeis_first_terms", "sequence": name, "oeis": OEIS[name], "computed": key[:20],
                    "as_expected": key[:20] == OEIS[name]})
    ok &= emit({"check": "first_values", "m": list(range(30)), "a0": a0[:30], "a1_usual": a1u[:30],
                "a1_lean": a1[:30], "a2": a2[:30], "as_expected": True})

    viol = [m for m in ms if not a0[m] <= a1[m] <= a2[m]]
    ok &= emit({"check": "ordering", "window": [0, n_max], "violations": viol, "as_expected": not viol})
    viol_u = [m for m in ms if not a0[m] <= a1u[m] <= a2[m]]
    ok &= emit({"check": "ordering_usual_convention", "window": [0, n_max], "violations": viol_u,
                "note": "with the usual F1 the order fails at m = 0 only: a1 = 0 < a0 = 1",
                "as_expected": viol_u == [0]})

    zeros = [m for m in ms if a0[m] == 0]
    e01 = [m for m in ms if a0[m] == a1[m]]
    e12 = [m for m in ms if a1[m] == a2[m]]
    e01u = [m for m in ms if a0[m] == a1u[m]]
    e12u = [m for m in ms if a1u[m] == a2[m]]
    ok &= emit({"check": "zeros_of_a0", "window": [0, n_max], "found": zeros, "as_expected": zeros == ZEROS_A0})
    ok &= emit({"check": "a0_equals_a1", "window": [0, n_max], "found": e01, "found_usual_convention": e01u,
                "as_expected": e01 == EQUAL_01 and e01u == EQUAL_01[1:]})
    ok &= emit({"check": "a1_equals_a2", "window": [0, n_max], "found": e12, "found_usual_convention": e12u,
                "as_expected": e12 == EQUAL_12 and e12u == EQUAL_12[1:]})
    ok &= emit({"check": "positivity", "window": [0, n_max], "min_a1_lean": min(a1), "min_a2": min(a2),
                "min_a1_usual_from_1": min(a1u[1:]), "a1_usual_at_0": a1u[0],
                "as_expected": min(a1) >= 1 and min(a2) >= 1 and min(a1u[1:]) >= 1 and a1u[0] == 0})
    ok &= emit({"check": "values_at_2", "a0": a0[2], "a1": a1[2], "a2": a2[2],
                "as_expected": (a0[2], a1[2], a2[2]) == (0, 1, 2)})

    d1_bad = [m for m in ms if a1[m] - a0[m] != s["D1"][m]]
    d2_bad = [m for m in ms if a2[m] - a1[m] != s["D2"][m]]
    ok &= emit({"check": "first_difference", "window": [0, n_max], "disagreements": d1_bad,
                "series": "sum_{n>=1} q^(n^2+n) / ((1 - q^(n+1)) ... (1 - q^(2n)))", "as_expected": not d1_bad})
    ok &= emit({"check": "second_difference", "window": [0, n_max], "disagreements": d2_bad,
                "series": "sum_{n>=1} q^(n^2+n) / ((1 - q^(n+2)) ... (1 - q^(2n+1)))", "as_expected": not d2_bad})

    g34, g45, g567 = gaps([3, 4], 200), gaps([4, 5], 200), gaps([5, 6, 7], 200)
    ok &= emit({"check": "numbers_that_are_not_sums", "of_3_and_4": g34, "of_4_and_5": g45, "of_5_6_7": g567,
                "window": [1, 200],
                "as_expected": g34 == [1, 2, 5] and g45 == [1, 2, 3, 6, 7, 11] and g567 == [1, 2, 3, 4, 8, 9]})

    # the terms that the Lean proof uses as witnesses
    t0 = {n: term(n * n, n + 1, 2 * n, n_max) for n in (0, 1, 2)}
    t_d1 = {n: term(n * n + n, n + 1, 2 * n, n_max) for n in (1, 2)}
    t_d2 = {n: term(n * n + n, n + 2, 2 * n + 1, n_max) for n in (1, 2, 3)}

    def w_a0(m: int) -> int:
        return t0[0][m] if m == 0 else (t0[1][m] if m % 2 == 1 else t0[2][m])

    def w_01(m: int) -> int:
        return t_d1[1][m] if m % 2 == 0 else t_d1[2][m]

    def w_12(m: int) -> int:
        return t_d2[1][m] if m % 3 == 2 else (t_d2[3][m] if m == 12 else t_d2[2][m])

    miss0 = [m for m in ms if m not in ZEROS_A0 and w_a0(m) < 1]
    miss01 = [m for m in ms if m not in EQUAL_01 and w_01(m) < 1]
    miss12 = [m for m in ms if m not in EQUAL_12 and w_12(m) < 1]
    ok &= emit({"check": "witness_terms", "window": [0, n_max],
                "a0_positive": "m = 0: n = 0; m odd: n = 1; m even: n = 2", "missing_a0": miss0,
                "a0_below_a1": "m even: n = 1; m odd: n = 2", "missing_01": miss01,
                "a1_below_a2": "m = 2 mod 3: n = 1; m = 12: n = 3; otherwise n = 2", "missing_12": miss12,
                "as_expected": not miss0 and not miss01 and not miss12})
    # at the exceptional exponents every term vanishes, and the first term that never contributes there
    ok &= emit({"check": "first_exponent_of_the_later_terms", "T0_3": 9, "D1_3": 12, "D2_4": 20,
                "coefficients_there": [term(9, 4, 6, 30)[9], term(12, 4, 6, 30)[12], term(20, 6, 9, 30)[20]],
                "as_expected": [term(9, 4, 6, 30)[9], term(12, 4, 6, 30)[12], term(20, 6, 9, 30)[20]] == [1, 1, 1]})

    tail01 = min(a1[m] - a0[m] for m in range(12, n_max + 1))
    tail12 = min(a2[m] - a1[m] for m in range(14, n_max + 1))
    far = n_max // 2
    ok &= emit({"check": "differences_far_out", "min_a1_minus_a0_from_12": tail01, "min_a2_minus_a1_from_14": tail12,
                "from": far, "min_a1_minus_a0_from_there": min(a1[m] - a0[m] for m in range(far, n_max + 1)),
                "min_a2_minus_a1_from_there": min(a2[m] - a1[m] for m in range(far, n_max + 1)),
                "min_a0_from_there": min(a0[far:]),
                "as_expected": tail01 >= 1 and tail12 >= 1})

    # controls: each comparison must fail on an altered list
    for name, found, good in (("zeros_of_a0", zeros, ZEROS_A0), ("a0_equals_a1", e01, EQUAL_01),
                              ("a1_equals_a2", e12, EQUAL_12)):
        altered = {"one_removed": good[:-1], "one_added": sorted(good + [good[-1] + 2]),
                   "one_changed": good[:-1] + [good[-1] + 1]}
        for how, lst in altered.items():
            ok &= emit({"check": f"control_{name}_{how}", "list": lst, "comparison_holds": found == lst,
                        "as_expected": found != lst}, control=True)
    swapped = [m for m in ms if not a0[m] <= a2[m] <= a1[m]]
    ok &= emit({"check": "control_order_exchanged", "violations": len(swapped), "first": swapped[:5],
                "as_expected": len(swapped) > 0}, control=True)
    wrong = add(s["D1"], term(2, 2, 2, n_max))
    ok &= emit({"check": "control_first_difference_with_a_term_twice",
                "disagreements": sum(1 for m in ms if a1[m] - a0[m] != wrong[m]),
                "as_expected": any(a1[m] - a0[m] != wrong[m] for m in ms)}, control=True)

    # the numbers quoted by the rows of mutants.py: where each changed statement is false
    ok &= emit({"check": "mutant_zeros", "a0_at_6": a0[6], "a0_at_8": a0[8],
                "as_expected": a0[6] == 0 and a0[8] == 1})
    ok &= emit({"check": "mutant_equal_01", "a0_a1_at_11": [a0[11], a1[11]], "a0_a1_at_9": [a0[9], a1[9]],
                "as_expected": a0[11] == a1[11] == 2 and (a0[9], a1[9]) == (2, 3)})
    ok &= emit({"check": "mutant_equal_12", "a1_a2_at_13": [a1[13], a2[13]], "a1_a2_at_4": [a1[4], a2[4]],
                "a1_a2_at_5": [a1[5], a2[5]],
                "as_expected": a1[13] == a2[13] == 4 and a1[4] == a2[4] == 2 and (a1[5], a2[5]) == (1, 2)})
    shifted01 = sum(term(n * n + n, n + 1, 2 * n, 10)[2] for n in (2, 3))
    ok &= emit({"check": "mutant_first_difference_shifted", "m": 2, "a1_minus_a0": a1[2] - a0[2],
                "sum_of_the_terms_n_2_and_3": shifted01, "as_expected": a1[2] - a0[2] == 1 and shifted01 == 0})
    shifted12 = term(0, 2, 1, 10)[2]
    ok &= emit({"check": "mutant_second_difference_shifted", "m": 2, "a2_minus_a1": a2[2] - a1[2],
                "term_n_0_alone": shifted12, "as_expected": a2[2] - a1[2] == 1 and shifted12 == 0})
    wrong_d1 = sum(term(n * n, n + 1, 2 * n, 10)[1] for n in (1,))
    ok &= emit({"check": "mutant_first_difference_exponent", "m": 1, "a1_minus_a0": a1[1] - a0[1],
                "sum_with_the_exponent_n_squared": wrong_d1,
                "q_times_the_term_1_of_F0_at_2": term(2, 2, 2, 10)[2], "changed_term_1_at_2": term(1, 2, 2, 10)[2],
                "as_expected": a1[1] - a0[1] == 0 and wrong_d1 == 1 and term(2, 2, 2, 10)[2] == 1
                and term(1, 2, 2, 10)[2] == 0})
    wrong_d2 = sum(term(n * n + n, n + 1, 2 * n + 1, 10)[4] for n in (1, 2, 3))
    ok &= emit({"check": "mutant_second_difference_interval", "m": 4, "a2_minus_a1": a2[4] - a1[4],
                "sum_with_the_parts_from_n_plus_1": wrong_d2, "as_expected": a2[4] - a1[4] == 0 and wrong_d2 == 1})
    four_as_3x_5y = [(x, y) for x in range(3) for y in range(2) if 3 * x + 5 * y == 4]
    ok &= emit({"check": "mutant_support", "term_2_of_F0_at_8": term(4, 3, 4, 10)[8],
                "ways_to_write_4_as_3x_plus_5y": four_as_3x_5y,
                "as_expected": term(4, 3, 4, 10)[8] == 1 and not four_as_3x_5y})
    # (1 - q)(1 + q) = 1 - q^2: a product of two coefficients above the coefficient of the product
    phi, psi = [1, -1, 0], [1, 1, 0]
    prod = [sum(phi[i] * psi[k - i] for i in range(k + 1)) for k in range(3)]
    ok &= emit({"check": "mutant_product_without_sign", "phi": phi, "psi": psi, "product": prod,
                "coefficient_0_of_phi_times_coefficient_1_of_psi": phi[0] * psi[1],
                "as_expected": prod == [1, 0, -1] and phi[0] * psi[1] == 1 > prod[1]})
    pairs = [(2, 3), (3, 4), (4, 5), (5, 6)]
    const = [term(0, lo, hi, 12)[0] for lo, hi in pairs]
    ok &= emit({"check": "mutant_constant_coefficient", "parts": pairs,
                "constant_coefficient_of_1_over_(1-q^a)(1-q^b)": const, "as_expected": const == [1, 1, 1, 1]})
    ok &= emit({"check": "mutant_values", "a1_lean_at_0": a1[0], "a1_usual_at_0": a1u[0], "a1_at_1": a1[1],
                "a0_a1_at_2": [a0[2], a1[2]], "a2_at_2": a2[2],
                "as_expected": a1[0] == 1 and a1u[0] == 0 and a1[1] == 1 and (a0[2], a1[2]) == (0, 1) and a2[2] == 2})

    print(json.dumps({"summary": True, "window": [0, n_max], "rows": COUNT["rows"],
                      "checks": COUNT["rows"] - COUNT["controls"], "controls": COUNT["controls"],
                      "not_as_expected": COUNT["not_as_expected"], "all_as_expected": bool(ok)}), flush=True)
    return 0 if ok and COUNT["not_as_expected"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
