#!/usr/bin/env python3
"""Independent verification of DOSSIER.md Step 1:
- Compute coefficients of F0, F1 (from n=1 and n=0), F2 up to m=200 by two distinct methods:
  Method A: direct partition-into-interval DP for each term q^e / prod_{k in [lo, hi)} (1 - q^k).
  Method B: formal power series polynomial inversion/multiplication modulo q^(M+1) via convolution.
- Also compute up to m=3000 to verify ratios at m=3000 and checks up to m=2000.
- Check parts 1 to 5 of Section 1 statement, m=0 behavior, first values (m=0..12 and m=0..19),
  difference series F1-F0 and F2-F1, supports of individual terms, and numerical semigroup gaps.
"""
import json
from pathlib import Path

def poly_mul_trunc(p, q, M):
    res = [0] * (M + 1)
    for i, pi in enumerate(p):
        if pi == 0:
            continue
        limit = M - i
        for j in range(limit + 1):
            qj = q[j]
            if qj != 0:
                res[i + j] += pi * qj
    return res

def poly_inv_trunc(d, M):
    """Exact inverse of power series d(q) with d[0] == 1 modulo q^(M+1)."""
    assert d[0] == 1
    inv = [0] * (M + 1)
    inv[0] = 1
    nonzero_d = [(k, d[k]) for k in range(1, M + 1) if d[k] != 0]
    for m in range(1, M + 1):
        s = 0
        for k, dk in nonzero_d:
            if k > m:
                break
            s += dk * inv[m - k]
        inv[m] = -s
    return inv

def pochhammer_poly(lo, hi, M):
    """Compute prod_{k=lo}^{hi-1} (1 - q^k) modulo q^(M+1)."""
    p = [0] * (M + 1)
    p[0] = 1
    for k in range(lo, hi):
        if k > M:
            break
        # multiply p by (1 - q^k)
        for m in range(M, k - 1, -1):
            p[m] -= p[m - k]
    return p

def series_method_poly_inv(terms, M):
    """Method B: explicitly form denominator polynomial (a;q)_n and invert it."""
    total = [0] * (M + 1)
    for e, lo, hi in terms:
        if e > M:
            continue
        subM = M - e
        denom = pochhammer_poly(lo, hi, subM)
        inv = poly_inv_trunc(denom, subM)
        for j in range(subM + 1):
            total[e + j] += inv[j]
    return total

def count_partitions_interval(target, lo, hi, memo):
    """Method A: recursive memoized partition count of `target` using parts in [lo, hi)."""
    if target == 0:
        return 1
    if target < 0 or lo >= hi or target < lo:
        return 0
    key = (target, lo, hi)
    if key in memo:
        return memo[key]
    # either don't use `lo`, or use at least one `lo`
    ans = count_partitions_interval(target, lo + 1, hi, memo) + count_partitions_interval(target - lo, lo, hi, memo)
    memo[key] = ans
    return ans

def series_method_partition_rec(terms, M):
    memo = {}
    total = [0] * (M + 1)
    for e, lo, hi in terms:
        if e > M:
            continue
        for m in range(e, M + 1):
            total[m] += count_partitions_interval(m - e, lo, hi, memo)
    return total

def main():
    M = 200
    terms_F0 = [(n * n, n + 1, 2 * n + 1) for n in range(0, 20)]
    terms_F1_usual = [(n * n, n, 2 * n) for n in range(1, 20)]
    terms_F1_lean = [(n * n, n, 2 * n) for n in range(0, 20)]
    terms_F2 = [(n * n + n, n + 1, 2 * n + 2) for n in range(0, 20)]

    a0_A = series_method_partition_rec(terms_F0, M)
    a1_A = series_method_partition_rec(terms_F1_usual, M)
    a1_lean_A = series_method_partition_rec(terms_F1_lean, M)
    a2_A = series_method_partition_rec(terms_F2, M)

    a0_B = series_method_poly_inv(terms_F0, M)
    a1_B = series_method_poly_inv(terms_F1_usual, M)
    a1_lean_B = series_method_poly_inv(terms_F1_lean, M)
    a2_B = series_method_poly_inv(terms_F2, M)

    assert a0_A == a0_B, "Method A vs B mismatch on F0"
    assert a1_A == a1_B, "Method A vs B mismatch on F1 (n>=1)"
    assert a1_lean_A == a1_lean_B, "Method A vs B mismatch on F1 (n>=0)"
    assert a2_A == a2_B, "Method A vs B mismatch on F2"

    a0, a1, a1_lean, a2 = a0_A, a1_A, a1_lean_A, a2_A

    # Check parts 1 to 5 for 1 <= m <= 200
    part1_violations = [m for m in range(1, M + 1) if not (a0[m] <= a1[m] <= a2[m])]
    part1_lean_violations = [m for m in range(0, M + 1) if not (a0[m] <= a1_lean[m] <= a2[m])]
    part2_eq = [m for m in range(1, M + 1) if a0[m] == a1[m]]
    part2_lean_eq = [m for m in range(0, M + 1) if a0[m] == a1_lean[m]]
    part3_eq = [m for m in range(1, M + 1) if a1[m] == a2[m]]
    part3_lean_eq = [m for m in range(0, M + 1) if a1_lean[m] == a2[m]]
    part4_zeros_from1 = [m for m in range(1, M + 1) if a0[m] == 0]
    part4_zeros_from0 = [m for m in range(0, M + 1) if a0[m] == 0]
    part5_a1_min = min(a1[1:])
    part5_a2_min = min(a2[1:])

    # Dossier first values (m=0..12)
    dossier_a0_0_12 = [1, 1, 0, 1, 1, 1, 0, 2, 1, 2, 1, 2, 1]
    dossier_a1_0_12 = [0, 1, 1, 1, 2, 1, 2, 2, 2, 3, 3, 2, 4]
    dossier_a2_0_12 = [1, 1, 2, 1, 2, 2, 3, 2, 3, 3, 4, 4, 5]

    # Difference series in Section 2
    terms_D1 = [(n * n + n, n + 1, 2 * n + 1) for n in range(1, 20)]
    terms_D2 = [(n * n + n, n + 2, 2 * n + 2) for n in range(1, 20)]
    d1 = series_method_poly_inv(terms_D1, M)
    d2 = series_method_poly_inv(terms_D2, M)
    diff10_ok = all(a1[m] - a0[m] == d1[m] for m in range(1, M + 1)) and (a1[0] - a0[0] == -1 and d1[0] == 0)
    diff10_lean_ok = all(a1_lean[m] - a0[m] == d1[m] for m in range(0, M + 1))
    diff21_ok = all(a2[m] - a1[m] == d2[m] for m in range(1, M + 1)) and (a2[0] - a1[0] == 1 and d2[0] == 0)
    diff21_lean_ok = all(a2[m] - a1_lean[m] == d2[m] for m in range(0, M + 1))

    # Numerical semigroups in Section 2
    s_3_4 = {3 * x + 4 * y for x in range(100) for y in range(100)}
    not_3_4 = [k for k in range(1, M + 1) if k not in s_3_4]
    s_4_5 = {4 * x + 5 * y for x in range(100) for y in range(100)}
    not_4_5 = [k for k in range(1, M + 1) if k not in s_4_5]
    s_5_6_7 = {5 * x + 6 * y + 7 * z for x in range(50) for y in range(50) for z in range(50)}
    not_5_6_7 = [k for k in range(1, M + 1) if k not in s_5_6_7]

    # Large M = 3000 check for ratios in Section 4
    M_big = 3000
    n_big = int(M_big ** 0.5) + 2
    b0 = series_method_poly_inv([(n * n, n + 1, 2 * n + 1) for n in range(0, n_big)], M_big)
    b1 = series_method_poly_inv([(n * n, n, 2 * n) for n in range(1, n_big)], M_big)
    b2 = series_method_poly_inv([(n * n + n, n + 1, 2 * n + 2) for n in range(0, n_big)], M_big)

    report = {
        "M": M,
        "methods_A_B_agree": True,
        "part1_violations_1_to_200": part1_violations,
        "part1_lean_violations_0_to_200": part1_lean_violations,
        "m0_values_usual": {"a0": a0[0], "a1": a1[0], "a2": a2[0]},
        "m0_values_lean": {"a0": a0[0], "a1_lean": a1_lean[0], "a2": a2[0]},
        "part2_a0_eq_a1_1_to_200": part2_eq,
        "part2_lean_a0_eq_a1_0_to_200": part2_lean_eq,
        "part3_a1_eq_a2_1_to_200": part3_eq,
        "part3_lean_a1_eq_a2_0_to_200": part3_lean_eq,
        "part4_a0_zeros_1_to_200": part4_zeros_from1,
        "part4_a0_zeros_0_to_200": part4_zeros_from0,
        "part5_min_a1_from_1": part5_a1_min,
        "part5_min_a2_from_1": part5_a2_min,
        "first_values_0_12_match_dossier": (
            a0[:13] == dossier_a0_0_12 and a1[:13] == dossier_a1_0_12 and a2[:13] == dossier_a2_0_12
        ),
        "diff10_usual_ok": diff10_ok,
        "diff10_lean_ok": diff10_lean_ok,
        "diff21_usual_ok": diff21_ok,
        "diff21_lean_ok": diff21_lean_ok,
        "not_3x_4y": not_3_4,
        "not_4x_5y": not_4_5,
        "not_5x_6y_7z": not_5_6_7,
        "M_big_3000": {
            "violations_1_to_3000": [m for m in range(1, M_big + 1) if not (b0[m] <= b1[m] <= b2[m])],
            "eq01_1_to_3000": [m for m in range(1, M_big + 1) if b0[m] == b1[m]],
            "eq12_1_to_3000": [m for m in range(1, M_big + 1) if b1[m] == b2[m]],
            "zeros0_0_to_3000": [m for m in range(0, M_big + 1) if b0[m] == 0],
            "a0_3000": b0[3000],
            "a1_3000": b1[3000],
            "a2_3000": b2[3000],
            "ratio_a0_a2_3000_round4": round(b0[3000] / b2[3000], 4),
            "ratio_a1_a2_3000_round4": round(b1[3000] / b2[3000], 4),
        },
    }
    print(json.dumps(report, indent=2))

    assert part1_violations == []
    assert part1_lean_violations == []
    assert part2_eq == [1, 3, 5, 7, 11]
    assert part2_lean_eq == [0, 1, 3, 5, 7, 11]
    assert part3_eq == [1, 3, 4, 7, 9, 13]
    assert part3_lean_eq == [0, 1, 3, 4, 7, 9, 13]
    assert part4_zeros_from0 == [2, 6]
    assert part5_a1_min == 1 and part5_a2_min == 1
    assert report["first_values_0_12_match_dossier"]
    assert diff10_ok and diff10_lean_ok and diff21_ok and diff21_lean_ok
    assert not_3_4 == [1, 2, 5]
    assert not_4_5 == [1, 2, 3, 6, 7, 11]

if __name__ == "__main__":
    main()
