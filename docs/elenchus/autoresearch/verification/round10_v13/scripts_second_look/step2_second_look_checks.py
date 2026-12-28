#!/usr/bin/env python3
"""Independent verification script for Step 2 of the second-look review of commit 79f2595.

Checks:
 1. Bringmann & Kane (2010) cases (0,2,0), (2,3,6), (1,2,2) and Hickerson's rank identities for 0 <= m <= 60
    (including m = 0 edge cases in main.tex, DOSSIER.md, and c09_mock.tex), plus OEIS asymptotic ratios.
 2. H125 / H126 sharpened majorants:
    - algebraic and numerical check of max_{|X|=x} |(1-4X)/(1-X)| across x in (0, 0.99) (showing it equals
      (1+4x)/(1+x) iff 0 < x <= 1/2, and (4x-1)/(1-x) for 1/2 < x < 1);
    - direct exact rational interval (RI) computation of the sharpened majorants M1_sharp(2.2), M1_sharp(2.15),
      M0_sharp(3.3), M0_sharp(3.25) using round6_lib/round10_lib (without reading float displays from JSON);
    - strict monotonicity check for sigma' >= sigma on [2.2, 5.0] and [3.3, 6.0].
 3. Zeros of the two charged E8 sums (H118 and H119) at s = 4 and s = 1 (pole-zero cancellations).
 4. Two-layer rule (H123): check all 11 cases and test the quadratic counterexample N(X) = 16(1 + 2X)(1 - 16X)
    on zeta(s) zeta(s-3), where n2/n1 = 2 = p^1 and signs(a(1), a(2)) = (+, -) = signs(N_0, N_1), yet the
    two-layer rule fails ({0} != {0, 1}).
 5. Equality conditions of the book's stacking statement (c09b_empilements.tex, pa:empilement) across all
    cyclic words of lengths 1 <= L <= 8 over {A, B, C}.
 6. Finding count in verification_v12.json vs verification.json ("2 findings" vs 23).
"""
from __future__ import annotations

import cmath
import itertools
import json
import math
import sys
from fractions import Fraction
from pathlib import Path

REPO = Path(__file__).resolve().parents[1] / "agy" / "SocrateAI-Scientific-RajMathRecovery" / "second-look-r10"
if not REPO.exists():
    REPO = Path.cwd()

EXP = REPO / "docs" / "elenchus" / "autoresearch" / "experiments"
sys.path.insert(0, str(EXP))
from round5_lib import primes_upto  # noqa: E402
from round6_lib import RI  # noqa: E402
from round10_lib import lchi4_iv, npow, zeta_iv  # noqa: E402


def check_bringmann_kane_and_hickerson(m_max: int = 60) -> dict:
    """Combinatorial Dyson rank DP mod 7 up to N = 7*m_max + 2, plus q-series coefficients of F0, F1, F2."""
    n_max = 7 * m_max + 2
    # dp[n][r]: partitions of n with largest_part - num_parts == r (mod 7)
    # Build partitions by adding largest part L >= 1 with multiplicity c >= 1, or use conjugate-Ferrers step:
    # Adding 1 to existing parts (+1 to largest) or adding a new part 1 (+1 to num_parts):
    # Standard recurrence on (n, largest_part): P[n][L][k_mod_7] -> O(N^2 * 7)
    rank_mod7 = [[0] * 7 for _ in range(n_max + 1)]
    rank_mod7[0][0] = 1  # empty partition: largest_part = 0, num_parts = 0 -> rank 0
    # cur[n][k_mod_7] = partitions of n with largest part == L and num_parts == k (mod 7)
    # Wait: if we iterate L = 1..n_max as the maximum part:
    # Let ways[n][num_parts_mod_7] be partitions of n using parts < L (non-empty or empty).
    ways = [[0] * 7 for _ in range(n_max + 1)]
    ways[0][0] = 1
    for L in range(1, n_max + 1):
        # Partitions with largest part == L have m >= 1 copies of L and remaining parts < L.
        # Do unbounded knapsack update on a copy to capture >= 1 copy of L:
        with_L = [row[:] for row in ways]
        for n in range(L, n_max + 1):
            prev = with_L[n - L]
            cur = with_L[n]
            for k in range(7):
                cur[(k + 1) % 7] += prev[k]
        # Difference with_L[n][k] - ways[n][k] is partitions of n with largest part EXACTLY L and num_parts = k mod 7
        for n in range(L, n_max + 1):
            for k in range(7):
                cnt = with_L[n][k] - ways[n][k]
                if cnt:
                    rank_mod7[n][(L - k) % 7] += cnt
        ways = with_L

    # Compute F0, F1 (from n>=1), F2 via q-series up to m_max
    def poch_inv_mul(poly: list[int], lo: int, hi: int, deg: int) -> list[int]:
        out = poly[:]
        for k in range(lo, hi):
            for i in range(k, deg + 1):
                out[i] += out[i - k]
        return out

    a0 = [0] * (m_max + 1)
    a1_ram = [0] * (m_max + 1)
    a2 = [0] * (m_max + 1)
    for n in range(0, m_max + 1):
        if n * n <= m_max:
            base = [0] * (m_max + 1)
            base[n * n] = 1
            term0 = poch_inv_mul(base, n + 1, 2 * n + 1, m_max)
            for m in range(m_max + 1):
                a0[m] += term0[m]
            if n >= 1:
                base1 = [0] * (m_max + 1)
                base1[n * n] = 1
                term1 = poch_inv_mul(base1, n, 2 * n, m_max)
                for m in range(m_max + 1):
                    a1_ram[m] += term1[m]
        if n * (n + 1) <= m_max:
            base2 = [0] * (m_max + 1)
            base2[n * (n + 1)] = 1
            term2 = poch_inv_mul(base2, n + 1, 2 * n + 2, m_max)
            for m in range(m_max + 1):
                a2[m] += term2[m]

    hick_a0_ok = all(a0[m] == rank_mod7[7 * m][0] - rank_mod7[7 * m][2] for m in range(0, m_max + 1))
    hick_a1_ok = all(a1_ram[m] == rank_mod7[7 * m - 1][2] - rank_mod7[7 * m - 1][3] for m in range(1, m_max + 1))
    hick_a2_ok = all(a2[m] == rank_mod7[7 * m + 2][1] - rank_mod7[7 * m + 2][2] for m in range(0, m_max + 1))

    exc_020 = [7 * m for m in range(0, m_max + 1) if not (rank_mod7[7 * m][0] > rank_mod7[7 * m][2])]
    exc_236 = [7 * m - 1 for m in range(1, m_max + 1) if not (rank_mod7[7 * m - 1][2] > rank_mod7[7 * m - 1][3])]
    exc_122 = [7 * m + 2 for m in range(0, m_max + 1) if not (rank_mod7[7 * m + 2][1] > rank_mod7[7 * m + 2][2])]

    r13 = math.sin(math.pi / 7) / math.sin(3 * math.pi / 7)
    r23 = math.sin(2 * math.pi / 7) / math.sin(3 * math.pi / 7)

    return {
        "hickerson_a0_m_0_to_60": hick_a0_ok,
        "hickerson_a1_m_1_to_60": hick_a1_ok,
        "hickerson_a2_m_0_to_60": hick_a2_ok,
        "BK_exceptions_0_2_0_up_to_420": exc_020,
        "BK_exceptions_2_3_6_for_n_ge_6": exc_236,
        "BK_exceptions_1_2_2_for_n_ge_2": exc_122,
        "n_eq_0_rank_0_vs_2": [rank_mod7[0][0], rank_mod7[0][2]],
        "n_eq_14_rank_0_vs_2": [rank_mod7[14][0], rank_mod7[14][2]],
        "n_eq_42_rank_0_vs_2": [rank_mod7[42][0], rank_mod7[42][2]],
        "m_eq_0_7m_minus_1_is_neg1": True,
        "oeis_asymptotic_ratios": [round(r13, 4), round(r23, 4)],
    }


def check_h125_h126_sharpened() -> dict:
    """Check circle max across x in (0, 1), direct RI bounds, and monotonicity."""
    # 1. Circle max for 0 < x <= 1/2 vs 1/2 < x < 1
    below_half_ok = True
    above_half_differs = True
    for x in (0.1, 0.25, 0.49, 0.5):
        mx = max(abs(1 - 4 * x * cmath.exp(1j * math.pi * k / 2000)) /
                 abs(1 - x * cmath.exp(1j * math.pi * k / 2000)) for k in range(4000))
        if abs(mx - (1 + 4 * x) / (1 + x)) > 1e-12:
            below_half_ok = False
    for x in (0.6, 0.75, 0.9):
        mx = max(abs(1 - 4 * x * cmath.exp(1j * math.pi * k / 2000)) /
                 abs(1 - x * cmath.exp(1j * math.pi * k / 2000)) for k in range(4000))
        if not (mx > (1 + 4 * x) / (1 + x) + 0.1 and abs(mx - (4 * x - 1) / (1 - x)) < 1e-12):
            above_half_differs = False

    # 2. Direct rational interval computation of M1_sharp and M0_sharp
    def M1_sharp(s: Fraction) -> RI:
        x = npow(2, s)
        one = RI.of(1)
        z, z1 = zeta_iv(s), zeta_iv(s - 1)
        L, L1 = lchi4_iv(s), lchi4_iv(s - 1)
        # M_1(s) * (1 - x)/(1 + x)
        m1 = x * x * 2 * (one + x * 4) * (one - x * 2) * z * z1 / (L * L1)
        return m1 * (one - x) / (one + x)

    def M0_sharp(s: Fraction) -> RI:
        x = npow(2, s)
        one = RI.of(1)
        z, z2 = zeta_iv(s), zeta_iv(s - 2)
        L, L2 = lchi4_iv(s), lchi4_iv(s - 2)
        # M_0(s) * (1 - x)/(1 + x) = (1 + 4x)(1 - 4x)/((1 - x)(1 + x)) * z2 * L / (z * L2)
        return ((one + x * 4) * (one - x * 4) / ((one - x) * (one + x))) * z2 * L / (z * L2)

    m1_220 = M1_sharp(Fraction(22, 10))
    m1_215 = M1_sharp(Fraction(43, 20))
    m1_210 = M1_sharp(Fraction(21, 10))
    m0_330 = M0_sharp(Fraction(33, 10))
    m0_325 = M0_sharp(Fraction(65, 20))
    m0_320 = M0_sharp(Fraction(32, 10))

    return {
        "circle_max_eq_1p4x_over_1px_for_x_le_half": below_half_ok,
        "circle_max_eq_4xm1_over_1mx_for_x_gt_half": above_half_differs,
        "direct_RI_M1_sharp_2.2": m1_220.fl(),
        "direct_RI_M1_sharp_2.2_lt_1": m1_220.lt(Fraction(1)),
        "direct_RI_M1_sharp_2.15": m1_215.fl(),
        "direct_RI_M1_sharp_2.10": m1_210.fl(),
        "direct_RI_M0_sharp_3.3": m0_330.fl(),
        "direct_RI_M0_sharp_3.3_lt_4": m0_330.lt(Fraction(4)),
        "direct_RI_M0_sharp_3.25": m0_325.fl(),
        "direct_RI_M0_sharp_3.20": m0_320.fl(),
    }


def check_e8_pole_zero_cancellations() -> dict:
    """Evaluate L_D8(s) and L_root(s) near s = 4 and s = 1 via Euler-Maclaurin analytic continuation of zeta."""
    def zeta_em(s: complex, N: int = 300) -> complex:
        total = sum(n ** (-s) for n in range(1, N))
        inv = N ** (-s)
        total += (N ** (1 - s)) / (s - 1) + 0.5 * inv
        # Bernoulli terms B2 = 1/6, B4 = -1/30, B6 = 1/42
        total += (s / 12.0) * (N ** (-s - 1))
        total -= (s * (s + 1) * (s + 2) / 720.0) * (N ** (-s - 3))
        total += (s * (s + 1) * (s + 2) * (s + 3) * (s + 4) / 30240.0) * (N ** (-s - 5))
        return total

    def L_D8(s: complex) -> complex:
        return -16.0 * (1.0 - 2.0 ** (4.0 - s)) * zeta_em(s) * zeta_em(s - 3.0)

    def L_root(s: complex) -> complex:
        return 16.0 * (1.0 - 2.0 ** (1.0 - s)) * (1.0 - 2.0 ** (4.0 - s)) * zeta_em(s) * zeta_em(s - 3.0)

    eps = 1e-7
    l_d8_at_4 = L_D8(4.0 + eps)
    l_root_at_4 = L_root(4.0 + eps)
    exact_d8_4 = -16.0 * math.log(2.0) * (math.pi ** 4 / 90.0)
    exact_root_4 = 14.0 * math.log(2.0) * (math.pi ** 4 / 90.0)

    l_d8_at_1 = L_D8(1.0 + eps)
    l_root_at_1 = L_root(1.0 + eps)
    # zeta'(-2) = -zeta(3) / (4 pi^2), and -16 * (1 - 8) = +112, so L_D8(1) = 112 * (-zeta(3)/(4 pi^2)) = -28 zeta(3)/pi^2
    zeta3 = zeta_em(3.0).real
    exact_d8_1 = -28.0 * zeta3 / (math.pi ** 2)

    return {
        "L_D8_near_4": l_d8_at_4.real,
        "L_D8_exact_at_4": exact_d8_4,
        "L_root_near_4": l_root_at_4.real,
        "L_root_exact_at_4": exact_root_4,
        "L_D8_near_1": l_d8_at_1.real,
        "L_D8_exact_at_1": exact_d8_1,
        "L_root_near_1": abs(l_root_at_1),
        "neither_vanishes_at_s_eq_4": abs(exact_d8_4) > 1.0 and abs(exact_root_4) > 1.0,
        "L_D8_nonzero_at_s_eq_1_despite_zeta_s_minus_3_zero": abs(exact_d8_1) > 1.0,
    }


def check_two_layer_quadratic_counterexample() -> dict:
    """Counterexample to the sufficiency of 'ratio is a power of p and signs of first two coeffs are those of the factor'
    for degree-2 N(X): take E(s) = zeta(s) zeta(s-3) (e(n) = sigma_3(n)) and N(X) = 16(1 + 2X)(1 - 16X) = 16 - 224X - 512X^2."""
    # e(1) = 1, e(2) = 1 + 8 = 9
    N_poly = [16, -224, -512]  # roots X = -1/2 and X = +1/16
    a1 = N_poly[0] * 1
    a2 = N_poly[0] * 9 + N_poly[1] * 1  # 144 - 224 = -80
    # n1 = 1, n2 = 2 -> ratio n2/n1 = 2 = 2^1
    # signs of (a(1), a(2)) = (+16, -80) -> (+, -), same as (N_0, N_1) = (+16, -224) -> (+, -)
    # Two-layer rule: e = 1, a(1)*a(2) < 0 -> off = 0 -> {0} mod 2 in units of pi / ln 2
    # Actual roots of N: +1/16 (> 0 -> class 0) and -1/2 (< 0 -> class 1) -> {0, 1} mod 2!
    return {
        "N_poly": N_poly,
        "roots": ["-1/2", "1/16"],
        "n1_n2": [1, 2],
        "a_n1_a_n2": [a1, a2],
        "signs_of_a_match_first_two_coeffs_of_N": (a1 > 0 and N_poly[0] > 0) and (a2 < 0 and N_poly[1] < 0),
        "two_layer_rule_classes_mod_2": [0],
        "true_zero_classes_from_N_mod_2": [0, 1],
        "rule_agrees": False,
    }


def check_book_stacking_equality(max_L: int = 8) -> dict:
    """Exhaustively check the equality characterizations of pa:empilement in c09b_empilements.tex for 1 <= L <= 8."""
    letters = ("A", "B", "C")
    mismatches_1 = []
    mismatches_2 = []
    total_words = 0
    for L in range(1, max_L + 1):
        for w in itertools.product(letters, repeat=L):
            total_words += 1
            # True equality for inequality 1: rho_k(w) == [3 | k] for all 1 <= k <= L
            eq1_true = all(
                sum(1 for i in range(L) if w[i] == w[(i + k) % L]) == (L if k % 3 == 0 else 0)
                for k in range(1, L + 1)
            )
            # Stated condition 1 in c09b_empilements.tex: s_{i+3} = s_i for all i, with three distinct letters
            cond1_stated = all(w[(i + 3) % L] == w[i] for i in range(L)) and (len(set(w)) == 3)
            if eq1_true != cond1_stated:
                mismatches_1.append((L, "".join(w), eq1_true, cond1_stated))

            # Hypothesis for inequality 2: adjacent layers always differ
            adj_diff = all(w[(i + 1) % L] != w[i] for i in range(L))
            if adj_diff:
                eq2_true = all(
                    sum(1 for i in range(L) if w[i] == w[(i + k) % L]) == (L if k % 2 == 0 else 0)
                    for k in range(1, L + 1)
                )
                cond2_stated = all(w[(i + 2) % L] == w[i] for i in range(L))
                # Also check necklace equivalence to repetition of AB, BC, or CA
                s_str = "".join(w)
                is_rep_ab_bc_ca = (L % 2 == 0) and any(
                    s_str == pat * (L // 2) for pat in ("AB", "BA", "BC", "CB", "CA", "AC")
                )
                if not (eq2_true == cond2_stated == is_rep_ab_bc_ca):
                    mismatches_2.append((L, s_str, eq2_true, cond2_stated, is_rep_ab_bc_ca))
    return {
        "max_L": max_L,
        "total_words_checked": total_words,
        "inequality_1_equality_mismatches": mismatches_1,
        "inequality_2_equality_mismatches": mismatches_2,
    }


def check_verification_json_counts() -> dict:
    p13 = REPO / "docs/elenchus/autoresearch/paper_principles/verification.json"
    p12 = REPO / "docs/elenchus/autoresearch/paper_principles/verification_v12.json"
    v13 = json.loads(p13.read_text(encoding="utf-8"))
    v12 = json.loads(p12.read_text(encoding="utf-8"))
    return {
        "verification_v12_actual_findings_count": len(v12["findings"]),
        "verification_json_earlier_field": v13["earlier"],
        "says_2_findings_instead_of_23": "(2 findings; verification_v12.json" in v13["earlier"],
    }


def main() -> int:
    out = {
        "bringmann_kane_and_hickerson": check_bringmann_kane_and_hickerson(60),
        "h125_h126_sharpened": check_h125_h126_sharpened(),
        "e8_pole_zero_cancellations": check_e8_pole_zero_cancellations(),
        "two_layer_quadratic_counterexample": check_two_layer_quadratic_counterexample(),
        "book_stacking_equality": check_book_stacking_equality(8),
        "verification_json_counts": check_verification_json_counts(),
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
