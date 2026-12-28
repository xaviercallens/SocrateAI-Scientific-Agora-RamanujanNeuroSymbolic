#!/usr/bin/env python3
"""Independent Step 2 verification of Dyson's rank identities for F0, F1, F2:
1. Direct partition enumeration for all 0 <= n <= 55: generate every partition tuple
   (p_1 >= p_2 >= ... >= p_k >= 1) of n, compute rank = p_1 - k (with rank(empty) = 0),
   and count N_enum(r, 7, n).
2. Combinatorial largest-part-minus-length DP (no q-series / Durfee square identity!)
   for all 0 <= n <= 422 (covering m <= 60): track partitions with parts <= L and length mod 7;
   the increment at step L counts partitions with largest part == L, giving rank = (L - length) mod 7.
3. Verify N_enum == N_dp for all 0 <= n <= 55, sum_r N_dp(r, 7, n) == p(n), rank symmetry
   N(r, 7, n) == N(-r, 7, n), and compare against a0(m), a1(m), a2(m) for 0 <= m <= 60.
"""
import json

def enum_ranks_mod7(n_max):
    counts = [[0] * 7 for _ in range(n_max + 1)]
    counts[0][0] = 1  # empty partition of 0 has rank 0

    def rec(rem, max_part, first_part, length):
        if rem == 0:
            r = (first_part - length) % 7
            counts[n_curr][r] += 1
            return
        upper = min(rem, max_part)
        for p in range(upper, 0, -1):
            rec(rem - p, p, first_part if length > 0 else p, length + 1)

    for n_curr in range(1, n_max + 1):
        rec(n_curr, n_curr, 0, 0)
    return counts

def dp_ranks_mod7(n_max):
    ranks = [[0] * 7 for _ in range(n_max + 1)]
    ranks[0][0] = 1  # empty partition of 0: rank 0

    # ways[n][c] = # partitions of n with parts < L and (#parts mod 7) == c
    ways = [[0] * 7 for _ in range(n_max + 1)]
    ways[0][0] = 1

    for L in range(1, n_max + 1):
        prev = [row[:] for row in ways]
        for n in range(L, n_max + 1):
            wn = ways[n]
            wprev = ways[n - L]
            # shifted by +1 part of size L
            wn[0] += wprev[6]
            wn[1] += wprev[0]
            wn[2] += wprev[1]
            wn[3] += wprev[2]
            wn[4] += wprev[3]
            wn[5] += wprev[4]
            wn[6] += wprev[5]
        # difference ways[n][c] - prev[n][c] is # partitions of n with largest part == L and length === c (mod 7)
        for n in range(L, n_max + 1):
            wn = ways[n]
            pn = prev[n]
            rn = ranks[n]
            for c in range(7):
                diff = wn[c] - pn[c]
                if diff:
                    rn[(L - c) % 7] += diff
    return ranks

def coeff_mock_seventh(M):
    def term_series(e, lo, hi):
        s = [0] * (M + 1)
        if e > M:
            return s
        s[e] = 1
        for k in range(lo, hi):
            for m in range(k, M + 1):
                s[m] += s[m - k]
        return s

    a0 = [0] * (M + 1)
    a1 = [0] * (M + 1)
    a2 = [0] * (M + 1)
    for n in range(0, M + 1):
        if n * n <= M:
            t0 = term_series(n * n, n + 1, 2 * n + 1)
            for m in range(M + 1):
                a0[m] += t0[m]
            if n >= 1:
                t1 = term_series(n * n, n, 2 * n)
                for m in range(M + 1):
                    a1[m] += t1[m]
        if n * n + n <= M:
            t2 = term_series(n * n + n, n + 1, 2 * n + 2)
            for m in range(M + 1):
                a2[m] += t2[m]
    return a0, a1, a2

def main():
    N_ENUM = 55  # covers 7m+2 <= 55 => m <= 7 by raw enumeration, and n=60 if we go to 60!
    N_ENUM = 60  # prompt explicitly suggested "n up to about 60" - let's enumerate all partitions up to n=60!
    M = 60
    N_MAX = 7 * M + 2  # 422

    enum_c = enum_ranks_mod7(N_ENUM)
    dp_c = dp_ranks_mod7(N_MAX)

    enum_matches_dp = (enum_c == dp_c[:N_ENUM + 1])
    # Check conjugation symmetry N(r, 7, n) == N(7 - r, 7, n)
    symmetry_ok = all(dp_c[n][r] == dp_c[n][(-r) % 7] for n in range(N_MAX + 1) for r in range(7))

    a0, a1, a2 = coeff_mock_seventh(M)

    N = lambda r, n: dp_c[n][r % 7]

    ok_a0_60 = all(a0[m] == N(0, 7 * m) - N(2, 7 * m) for m in range(0, M + 1))
    ok_a1_60 = all(a1[m] == N(2, 7 * m - 1) - N(3, 7 * m - 1) for m in range(1, M + 1))
    ok_a2_60 = all(a2[m] == N(1, 7 * m + 2) - N(2, 7 * m + 2) for m in range(0, M + 1))

    # Also check specifically on the raw partition enumeration range n <= 60 (m <= 8)
    ok_a0_enum = all(a0[m] == enum_c[7 * m][0] - enum_c[7 * m][2] for m in range(0, 9) if 7 * m <= N_ENUM)
    ok_a1_enum = all(a1[m] == enum_c[7 * m - 1][2] - enum_c[7 * m - 1][3] for m in range(1, 9) if 7 * m - 1 <= N_ENUM)
    ok_a2_enum = all(a2[m] == enum_c[7 * m + 2][1] - enum_c[7 * m + 2][2] for m in range(0, 9) if 7 * m + 2 <= N_ENUM)

    # Check the concrete examples in DOSSIER.md line 43: N(0,7,14)=N(2,7,14) and N(0,7,42)=N(2,7,42)
    ex_14 = {"N(0,7,14)": enum_c[14][0], "N(2,7,14)": enum_c[14][2], "equal": enum_c[14][0] == enum_c[14][2]}
    ex_42 = {"N(0,7,42)": enum_c[42][0], "N(2,7,42)": enum_c[42][2], "equal": enum_c[42][0] == enum_c[42][2]}

    out = {
        "N_ENUM": N_ENUM,
        "M_DP": M,
        "N_MAX_DP": N_MAX,
        "p_60_from_enum": sum(enum_c[60]),
        "enum_matches_dp_0_to_60": enum_matches_dp,
        "conjugation_symmetry_mod7_0_to_422": symmetry_ok,
        "ok_a0_direct_enum_n_le_60": ok_a0_enum,
        "ok_a1_direct_enum_n_le_60": ok_a1_enum,
        "ok_a2_direct_enum_n_le_60": ok_a2_enum,
        "ok_a0_combinatorial_dp_m_0_to_60": ok_a0_60,
        "ok_a1_combinatorial_dp_m_1_to_60": ok_a1_60,
        "ok_a2_combinatorial_dp_m_0_to_60": ok_a2_60,
        "example_n_14": ex_14,
        "example_n_42": ex_42,
    }
    print(json.dumps(out, indent=2))
    assert enum_matches_dp and symmetry_ok
    assert ok_a0_60 and ok_a1_60 and ok_a2_60
    assert ok_a0_enum and ok_a1_enum and ok_a2_enum
    assert ex_14["equal"] and ex_42["equal"]

if __name__ == "__main__":
    main()
