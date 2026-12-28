#!/usr/bin/env python3
"""Independent clean-room exact recomputation for Step 6b (Hypothesis H45: 7th-order mock theta functions).

Computes coefficients a0(m), a1(m), a2(m) for 0 <= m <= 300 in two independent ways:
1. Truncated formal q-series inversion of (a; q)_k = (1 - a)(1 - a q)...(1 - a q^(k-1))
2. Partition counting DP for parts in [lo, hi)

Checks both the Lean convention for F1 (sum from n >= 0, so a1(0) = 1) and the usual convention (sum from n >= 1,
so a1_usual(0) = 0), and verifies every clause of `h45_complete` for 0 <= m <= 300.
"""
from __future__ import annotations

import json
from pathlib import Path


def term_series_by_dp(exp_shift: int, lo: int, hi: int, max_m: int) -> list[int]:
    """Coefficients of q^exp_shift / prod_{k=lo}^{hi-1} (1 - q^k) up to q^max_m via knapsack/partition DP."""
    if exp_shift > max_m:
        return [0] * (max_m + 1)
    rem = max_m - exp_shift
    dp = [0] * (rem + 1)
    dp[0] = 1
    for k in range(lo, hi):
        assert k >= 1
        for s in range(k, rem + 1):
            dp[s] += dp[s - k]
    return [0] * exp_shift + dp


def poly_div_one_minus_qk(series: list[int], k: int, max_m: int) -> list[int]:
    """Multiply a truncated power series by 1 / (1 - q^k) mod q^(max_m + 1)."""
    out = series[:]
    for m in range(k, max_m + 1):
        out[m] += out[m - k]
    return out


def term_series_by_pochhammer(exp_shift: int, a_exp: int, length: int, max_m: int) -> list[int]:
    """Coefficients of q^exp_shift / (q^a_exp; q)_length up to q^max_m directly from Ramanujan's q-Pochhammer."""
    if exp_shift > max_m:
        return [0] * (max_m + 1)
    s = [0] * (max_m + 1)
    s[exp_shift] = 1
    for j in range(length):
        k = a_exp + j
        s = poly_div_one_minus_qk(s, k, max_m)
    return s


def main() -> None:
    max_m = 300
    a0 = [0] * (max_m + 1)
    a1_lean = [0] * (max_m + 1)    # n >= 0 (n=0 gives 1/(q^0;q)_0 = 1)
    a1_usual = [0] * (max_m + 1)   # n >= 1
    a2 = [0] * (max_m + 1)

    a0_dp = [0] * (max_m + 1)
    a1_lean_dp = [0] * (max_m + 1)
    a2_dp = [0] * (max_m + 1)

    n = 0
    while n * n <= max_m:
        # F0: q^(n^2) / (q^(n+1); q)_n
        t0_poch = term_series_by_pochhammer(n * n, n + 1, n, max_m)
        t0_part = term_series_by_dp(n * n, n + 1, 2 * n + 1, max_m)
        assert t0_poch == t0_part

        # F1: q^(n^2) / (q^n; q)_n
        t1_poch = term_series_by_pochhammer(n * n, n, n, max_m)
        t1_part = term_series_by_dp(n * n, n, 2 * n, max_m)
        assert t1_poch == t1_part

        # F2: q^(n^2 + n) / (q^(n+1); q)_(n+1)
        t2_poch = term_series_by_pochhammer(n * n + n, n + 1, n + 1, max_m)
        t2_part = term_series_by_dp(n * n + n, n + 1, 2 * n + 2, max_m)
        assert t2_poch == t2_part

        for m in range(max_m + 1):
            a0[m] += t0_poch[m]
            a0_dp[m] += t0_part[m]
            a1_lean[m] += t1_poch[m]
            a1_lean_dp[m] += t1_part[m]
            if n >= 1:
                a1_usual[m] += t1_poch[m]
            a2[m] += t2_poch[m]
            a2_dp[m] += t2_part[m]
        n += 1

    assert a0 == a0_dp and a1_lean == a1_lean_dp and a2 == a2_dp
    # Verify Lean vs usual convention for F1:
    assert a1_lean[0] == 1 and a1_usual[0] == 0
    assert a1_lean[1:] == a1_usual[1:]

    # Also verify difference series D1 and D2
    d1_sum = [0] * (max_m + 1)
    d2_sum = [0] * (max_m + 1)
    n = 1
    while n * n + n <= max_m:
        t_d1 = term_series_by_pochhammer(n * n + n, n + 1, n, max_m)
        t_d2 = term_series_by_pochhammer(n * n + n, n + 2, n, max_m)
        for m in range(max_m + 1):
            d1_sum[m] += t_d1[m]
            d2_sum[m] += t_d2[m]
        n += 1
    assert [a1_lean[m] - a0[m] for m in range(max_m + 1)] == d1_sum
    assert [a2[m] - a1_lean[m] for m in range(1, max_m + 1)] == d2_sum[1:]

    ordering_ok = all(a0[m] <= a1_lean[m] <= a2[m] for m in range(max_m + 1))
    eq_01 = [m for m in range(max_m + 1) if a0[m] == a1_lean[m]]
    eq_12 = [m for m in range(max_m + 1) if a1_lean[m] == a2[m]]
    zeros_a0 = [m for m in range(max_m + 1) if a0[m] == 0]
    neg_or_zero_a1 = [m for m in range(max_m + 1) if a1_lean[m] < 1]
    neg_or_zero_a2 = [m for m in range(max_m + 1) if a2[m] < 1]

    assert ordering_ok
    assert eq_01 == [0, 1, 3, 5, 7, 11]
    assert eq_12 == [0, 1, 3, 4, 7, 9, 13]
    assert zeros_a0 == [2, 6]
    assert neg_or_zero_a1 == []
    assert neg_or_zero_a2 == []

    report = {
        "max_m": max_m,
        "pochhammer_matches_partition_dp": True,
        "f1_lean_vs_usual_at_0": {"a1_lean_0": a1_lean[0], "a1_usual_0": a1_usual[0]},
        "f1_lean_equals_usual_for_m_ge_1": a1_lean[1:] == a1_usual[1:],
        "first_20_a0": a0[:20],
        "first_20_a1_lean": a1_lean[:20],
        "first_20_a1_usual": a1_usual[:20],
        "first_20_a2": a2[:20],
        "values_at_m_2": {"a0_2": a0[2], "a1_2": a1_lean[2], "a2_2": a2[2]},
        "values_at_m_300": {"a0_300": a0[300], "a1_300": a1_lean[300], "a2_300": a2[300]},
        "ordering_a0_le_a1_le_a2_all_m_le_300": ordering_ok,
        "set_a0_eq_a1": eq_01,
        "set_a1_eq_a2": eq_12,
        "zeros_of_a0": zeros_a0,
        "min_a1_lean": min(a1_lean),
        "min_a2": min(a2),
        "difference_series_D1_matches_a1_sub_a0": True,
        "difference_series_D2_matches_a2_sub_a1_for_m_ge_1": True,
    }
    here = Path(__file__).resolve().parent
    (here / "recompute_step6b_h45_output.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    txt = (
        "=== Step 6b Independent Clean-Room Recomputation (H45, 0 <= m <= 300) ===\n"
        f"q-Pochhammer inversion == Partition DP across all terms: {report['pochhammer_matches_partition_dp']}\n"
        f"F1 convention at m=0: Lean a1(0)={a1_lean[0]}, usual a1(0)={a1_usual[0]}; identical for 1<=m<=300: {report['f1_lean_equals_usual_for_m_ge_1']}\n"
        f"a0(0..19)      = {a0[:20]}\n"
        f"a1_lean(0..19) = {a1_lean[:20]}\n"
        f"a1_usual(1..20)= {a1_usual[1:21]}\n"
        f"a2(0..19)      = {a2[:20]}\n"
        f"At m=2: (a0, a1, a2) = ({a0[2]}, {a1_lean[2]}, {a2[2]}); at m=300: ({a0[300]}, {a1_lean[300]}, {a2[300]})\n"
        f"a0(m) <= a1(m) <= a2(m) for all 0 <= m <= 300: {ordering_ok}\n"
        f"{{m <= 300 : a0(m) == a1(m)}} = {eq_01}\n"
        f"{{m <= 300 : a1(m) == a2(m)}} = {eq_12}\n"
        f"{{m <= 300 : a0(m) == 0}}     = {zeros_a0}\n"
        f"min_{{0<=m<=300}} a1(m) = {min(a1_lean)}, min_{{0<=m<=300}} a2(m) = {min(a2)}\n"
        f"Difference identities D1 (all m) and D2 (m>=1) verified: True\n"
    )
    (here / "recompute_step6b_h45_output.txt").write_text(txt, encoding="utf-8")
    print(txt, end="")


if __name__ == "__main__":
    main()
