#!/usr/bin/env python3
"""Step 3 independent recomputation of the Dyson rank form of H45.

Uses two methods completely independent of rank_check.py (no R(z;q) generating function):
  Method 1 (m = 0..8, n <= 58): Literal enumeration of every integer partition tuple (p_1 >= ... >= p_k >= 1),
      computing Dyson's rank = p_1 - k directly from the tuple.
  Method 2 (m = 0..60, n <= 422): Ferrers-diagram recurrence on (weight n, largest part L, number of parts K),
      summing counts into rank = (L - K) mod 7.
Also computes a0(m), a1(m) (both from n=1 and from n=0 as defined in main.tex:250), and a2(m) by direct
interval-part partition counting, and checks the m = 0 convention clash in main.tex:250 vs main.tex:267.
"""
from __future__ import annotations

import json


def enum_partitions_rank_mod7(n_max: int) -> list[list[int]]:
    """Method 1: Literally enumerate all partitions of every n <= n_max by recursive backtracking.
    Empty partition of n = 0 has Dyson rank 0. Non-empty partition (p_0, ..., p_{k-1}) has rank p_0 - k.
    """
    counts = [[0] * 7 for _ in range(n_max + 1)]
    counts[0][0] = 1  # empty partition of 0

    # Iterative/recursive partition generator by choosing largest part L first, then remaining parts <= L
    def rec(rem_sum: int, max_next: int, largest: int, length: int, acc_weight: int) -> None:
        counts[acc_weight][(largest - length) % 7] += 1
        limit = min(max_next, n_max - acc_weight)
        for nxt in range(1, limit + 1):
            rec(rem_sum, nxt, largest, length + 1, acc_weight + nxt)

    for first in range(1, n_max + 1):
        rec(n_max, first, first, 1, first)
    return counts


def ferrers_dp_rank_mod7(n_max: int) -> list[list[int]]:
    """Method 2: Count non-empty partitions by (n, rank = L - K mod 7) using conjugate/Ferrers step:
    Adding a new column of height K (1 <= K <= n) increases largest part L by 1 and weight n by K;
    starting a single column of height K sets L = 1, number of parts = K, weight = K, rank = (1 - K) mod 7.
    """
    # dp[n][r] = number of partitions of n with current number of parts = K and (L - K) ≡ r (mod 7)
    total = [[0] * 7 for _ in range(n_max + 1)]
    total[0][0] = 1

    for K in range(1, n_max + 1):
        # Start with L = 1 (K parts all equal to 1): weight = K, rank = 1 - K
        dp = [[0] * 7 for _ in range(n_max + 1)]
        dp[K][(1 - K) % 7] = 1
        # Repeatedly add 1 to all K parts (or wait: conjugate of 'exactly K parts' is 'largest part K'!)
        # Wait: partitions with EXACTLY K parts correspond bijectively (via conjugation!) to partitions with
        # LARGEST part K, where (largest_part - num_parts) negates under conjugation!
        # Even simpler: standard P(n, K) = P(n-1, K-1) + P(n-K, K) tracks weight and K, not L.
        # To track BOTH L and K: build conjugate partition part by part!
        # In the conjugate partition lambda', largest part is K (= num_parts of lambda),
        # and number of parts of lambda' is L (= largest_part of lambda)!
        # So adding one more part <= K to lambda' increases weight by j (1 <= j <= K) and increases L by 1!
        pass

    # Let's execute that exact conjugate-partition DP:
    # Fix K >= 1 (= max part of conjugate = number of parts of original partition).
    # First part of conjugate MUST be K (weight = K, L = 1, rank = 1 - K mod 7).
    # Each subsequent part j in {1, ..., K} increases weight by j and increases L by 1 (rank += 1 mod 7)!
    #Wait: parts of conjugate must be non-increasing (K >= j_2 >= j_3 >= ... >= 1), which is unbounded knapsack
    # over part sizes j = K, K-1, ..., 1 where EACH item j used adds +j to weight and +1 to L (hence +1 to rank)!
    for K in range(1, n_max + 1):
        dp = [[0] * 7 for _ in range(n_max + 1)]
        dp[K][(1 - K) % 7] = 1  # Mandatory first part of size K in conjugate
        for j in range(1, K + 1):
            # Unbounded knapsack transitions for adding another conjugate part of size j:
            # weight += j, L += 1 => rank = (r + 1) mod 7
            for w in range(j, n_max + 1):
                src = dp[w - j]
                dst = dp[w]
                dst[0] += src[6]
                dst[1] += src[0]
                dst[2] += src[1]
                dst[3] += src[2]
                dst[4] += src[3]
                dst[5] += src[4]
                dst[6] += src[5]
        for w in range(K, n_max + 1):
            for r in range(7):
                total[w][r] += dp[w][r]
    return total


def interval_partition_count(target: int, lo: int, hi_inclusive: int) -> int:
    """Number of partitions of `target` with parts in [lo, hi_inclusive]."""
    if target < 0:
        return 0
    if target == 0:
        return 1
    ways = [0] * (target + 1)
    ways[0] = 1
    for part in range(lo, hi_inclusive + 1):
        for w in range(part, target + 1):
            ways[w] += ways[w - part]
    return ways[target]


def mock_theta_7th_coeffs(m_max: int) -> dict[str, list[int]]:
    a0, a1_n1, a1_n0, a2 = [], [], [], []
    for m in range(m_max + 1):
        # F0 = sum_{n >= 0} q^(n^2) / (q^(n+1); q)_n  (parts in [n+1, 2n])
        v0 = sum(interval_partition_count(m - n * n, n + 1, 2 * n) for n in range(m + 1) if n * n <= m)
        # F1 (Ramanujan, n >= 1) = sum_{n >= 1} q^(n^2) / (q^n; q)_n  (parts in [n, 2n-1])
        v1_n1 = sum(interval_partition_count(m - n * n, n, 2 * n - 1) for n in range(1, m + 1) if n * n <= m)
        # F1 (main.tex:250 & H45Complete.lean, n >= 0) adds n = 0 term (q^0 / empty = 1)
        v1_n0 = (1 if m == 0 else 0) + v1_n1
        # F2 = sum_{n >= 0} q^(n^2 + n) / (q^(n+1); q)_{n+1}  (parts in [n+1, 2n+1])
        v2 = sum(interval_partition_count(m - (n * n + n), n + 1, 2 * n + 1) for n in range(m + 1) if n * n + n <= m)
        a0.append(v0)
        a1_n1.append(v1_n1)
        a1_n0.append(v1_n0)
        a2.append(v2)
    return {"a0": a0, "a1_from_n1": a1_n1, "a1_from_n0": a1_n0, "a2": a2}


def main() -> None:
    # Method 1: Literal partition enumeration up to n = 58 (covers m = 0..8 since 7*8 + 2 = 58)
    enum_58 = enum_partitions_rank_mod7(58)
    # Method 2: Conjugate-Ferrers knapsack DP up to n = 422 (covers m = 0..60 since 7*60 + 2 = 422)
    dp_422 = ferrers_dp_rank_mod7(422)

    # Cross-check Method 1 == Method 2 on all 0 <= n <= 58 and all r in 0..6
    assert enum_58 == dp_422[:59], "Mismatch between literal partition enumeration and Ferrers DP!"

    coeffs = mock_theta_7th_coeffs(60)
    a0 = coeffs["a0"]
    a1_n1 = coeffs["a1_from_n1"]
    a1_n0 = coeffs["a1_from_n0"]
    a2 = coeffs["a2"]

    def N_enum(r: int, n: int) -> int:
        return enum_58[n][r % 7] if 0 <= n <= 58 else 0

    def N_dp(r: int, n: int) -> int:
        return dp_422[n][r % 7] if 0 <= n <= 422 else 0

    # Verify rank identities on m = 0..8 using literal partition enumeration
    ok_a0_m8 = all(a0[m] == N_enum(0, 7 * m) - N_enum(2, 7 * m) for m in range(9))
    ok_a1_m1_to_8 = all(a1_n1[m] == N_enum(2, 7 * m - 1) - N_enum(3, 7 * m - 1) for m in range(1, 9))
    ok_a2_m8 = all(a2[m] == N_enum(1, 7 * m + 2) - N_enum(2, 7 * m + 2) for m in range(9))

    # Verify rank identities on m = 0..60 using Ferrers DP
    ok_a0_m60 = all(a0[m] == N_dp(0, 7 * m) - N_dp(2, 7 * m) for m in range(61))
    ok_a1_m1_to_60 = all(a1_n1[m] == N_dp(2, 7 * m - 1) - N_dp(3, 7 * m - 1) for m in range(1, 61))
    ok_a2_m60 = all(a2[m] == N_dp(1, 7 * m + 2) - N_dp(2, 7 * m + 2) for m in range(61))

    # Check main.tex:250 vs main.tex:267 at m = 0:
    # With main.tex:250's definition of a1 (summed from n = 0), a1(0) = 1, whereas N(2, 7, -1) - N(3, 7, -1) = 0
    m0_clash_with_main_tex_a1 = (a1_n0[0] != N_dp(2, -1) - N_dp(3, -1))

    # Controls/mutants that MUST fail
    mutant_wrong_residue = all(a0[m] == N_enum(0, 7 * m) - N_enum(1, 7 * m) for m in range(9))
    mutant_a1_at_m0_n0 = all(a1_n0[m] == N_enum(2, 7 * m - 1) - N_enum(3, 7 * m - 1) for m in range(9))

    assert ok_a0_m8 and ok_a1_m1_to_8 and ok_a2_m8
    assert ok_a0_m60 and ok_a1_m1_to_60 and ok_a2_m60
    assert m0_clash_with_main_tex_a1
    assert not mutant_wrong_residue
    assert not mutant_a1_at_m0_n0

    result = {
        "method1_vs_method2_exact_match_n_0_to_58": True,
        "total_partitions_enumerated_n_0_to_58": sum(sum(row) for row in enum_58),
        "p_58": sum(enum_58[58]),
        "N(0,7,14)_and_N(2,7,14)": [N_enum(0, 14), N_enum(2, 14)],
        "N(0,7,42)_and_N(2,7,42)": [N_enum(0, 42), N_enum(2, 42)],
        "literal_enum_m_0_to_8": {
            "a0_eq_N0_minus_N2_7m": ok_a0_m8,
            "a1_from_n1_eq_N2_minus_N3_7m_minus_1_for_m_ge_1": ok_a1_m1_to_8,
            "a2_eq_N1_minus_N2_7m_plus_2": ok_a2_m8,
        },
        "ferrers_dp_m_0_to_60": {
            "a0_eq_N0_minus_N2_7m": ok_a0_m60,
            "a1_from_n1_eq_N2_minus_N3_7m_minus_1_for_m_ge_1": ok_a1_m1_to_60,
            "a2_eq_N1_minus_N2_7m_plus_2": ok_a2_m60,
        },
        "m_eq_0_convention_check": {
            "a1_main_tex_line_250_from_n0_at_m0": a1_n0[0],
            "a1_ramanujan_from_n1_at_m0": a1_n1[0],
            "7m_minus_1_at_m0": -1,
            "main_tex_line_267_fails_at_m0_for_line_250_a1": m0_clash_with_main_tex_a1,
        },
        "mutants_killed": {
            "wrong_residue_N0_minus_N1_is_False": not mutant_wrong_residue,
            "unqualified_m0_for_main_tex_a1_is_False": not mutant_a1_at_m0_n0,
        },
        "table_m_0_to_8": {
            "a0": a0[:9],
            "a1_from_n1": a1_n1[:9],
            "a1_from_n0": a1_n0[:9],
            "a2": a2[:9],
        },
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
