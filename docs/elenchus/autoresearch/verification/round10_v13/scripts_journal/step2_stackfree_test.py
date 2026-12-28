#!/usr/bin/env python3
"""Step 2 independent verification of Proposition prop:stackfree, Remark rem:energy, and mutants.

Uses exact Fractions with rigorous geometric tail bounds (zero shared code with repository).
"""
from __future__ import annotations

import itertools
import json
import math
import random
from fractions import Fraction


def rho(word: tuple[int, ...], k: int) -> Fraction:
    L = len(word)
    matches = sum(1 for i in range(L) if word[i] == word[(i + k) % L])
    return Fraction(matches, L)


def is_cubic_cycle(word: tuple[int, ...]) -> bool:
    L = len(word)
    return all(word[(i + 1) % L] != word[i] and word[(i + 3) % L] == word[i] for i in range(L))


def is_constant_word(word: tuple[int, ...]) -> bool:
    return len(set(word)) == 1


def tail_bound(x: Fraction, K: int) -> Fraction:
    """Rigorous upper bound on sum_{k >= K+1} x^(k^2) for 0 < x < 1, K >= 1.
    For k = K + 1 + j (j >= 0), k^2 = (K+1)^2 + 2(K+1)j + j^2 >= (K+1)^2 + (2K+3)j.
    """
    num = x ** ((K + 1) ** 2)
    den = 1 - (x ** (2 * K + 3))
    return num / den


def certify_lower_against_abc(word: tuple[int, ...], x: Fraction) -> tuple[bool, Fraction]:
    """Certify sum_{k>=1} (rho_k(word) - [3|k]) x^(k^2) >= 0 with equality iff cubic cycle."""
    if is_cubic_cycle(word):
        # Verify exact term-by-term vanishing up to k = 3 * len(word)
        ok = all(rho(word, k) == (Fraction(1) if k % 3 == 0 else Fraction(0)) for k in range(1, 3 * len(word) + 1))
        return ok, Fraction(0)

    for K in (8, 16, 32, 64, 120):
        partial = Fraction(0)
        for k in range(1, K + 1):
            c = rho(word, k) - (Fraction(1) if k % 3 == 0 else Fraction(0))
            if c:
                partial += c * (x ** (k * k))
        tb = tail_bound(x, K)
        lb = partial - tb
        if lb > 0:
            return True, lb
        if partial + tb < 0:
            return False, partial + tb
    raise RuntimeError(f"Undecided after K=120 for word={word}, x={x}")


def certify_upper_against_aa(word: tuple[int, ...], x: Fraction) -> tuple[bool, Fraction]:
    """Certify sum_{k>=1} (1 - rho_k(word)) x^(k^2) >= 0 with equality iff constant word."""
    if is_constant_word(word):
        ok = all(rho(word, k) == Fraction(1) for k in range(1, len(word) + 1))
        return ok, Fraction(0)

    for K in (8, 16, 32, 64):
        partial = Fraction(0)
        for k in range(1, K + 1):
            c = Fraction(1) - rho(word, k)
            if c:
                partial += c * (x ** (k * k))
        tb = tail_bound(x, K)
        lb = partial - tb
        if lb > 0:
            return True, lb
    raise RuntimeError(f"Upper bound undecided for word={word}, x={x}")


def spectral_weights(word: tuple[int, ...]) -> tuple[list[float], list[float]]:
    L = len(word)
    u = [math.cos(2.0 * math.pi * j / L) for j in range(L)]
    w = []
    for j in range(L):
        tot = 0.0
        for a in (0, 1, 2):
            re = sum(math.cos(-2.0 * math.pi * i * j / L) for i in range(L) if word[i] == a)
            im = sum(math.sin(-2.0 * math.pi * i * j / L) for i in range(L) if word[i] == a)
            tot += (re * re + im * im) / (L * L)
        w.append(tot)
    return u, w


def direct_3d_gaussian_energy(word: tuple[int, ...], alpha: float, h: float, R_inplane: int = 12, K_layer: int = 18) -> float:
    """Direct 3D enumeration of Gaussian pair energy per atom for triangular layers A2 + v_{s_i}."""
    L = len(word)
    # Basis of A2: e1 = (1, 0), e2 = (1/2, sqrt(3)/2); deep-hole shift tau = (1/2, 1/(2*sqrt(3)))
    rt3 = math.sqrt(3.0)
    shifts = [(0.0, 0.0), (0.5, 0.5 / rt3), (1.0, 1.0 / rt3)]
    total = 0.0
    for i in range(L):
        sx_i, sy_i = shifts[word[i]]
        for k in range(-K_layer, K_layer + 1):
            sx_ik, sy_ik = shifts[word[(i + k) % L]]
            dx0 = sx_ik - sx_i
            dy0 = sy_ik - sy_i
            dz2 = (k * h) ** 2
            for m in range(-R_inplane, R_inplane + 1):
                for n in range(-R_inplane, R_inplane + 1):
                    if k == 0 and m == 0 and n == 0:
                        continue
                    lx = m + 0.5 * n + dx0
                    ly = (0.5 * rt3) * n + dy0
                    r2 = lx * lx + ly * ly + dz2
                    total += math.exp(-alpha * r2)
    return total / L


def remark_formula_energy(word: tuple[int, ...], alpha: float, h: float, R_inplane: int = 12, K_layer: int = 18) -> float:
    """Formula of Remark rem:energy: theta_tau * sum x^(k^2) + (theta_0 - theta_tau) * sum rho_k x^(k^2) - 1."""
    rt3 = math.sqrt(3.0)
    theta0 = 0.0
    thetatau = 0.0
    for m in range(-R_inplane, R_inplane + 1):
        for n in range(-R_inplane, R_inplane + 1):
            lx0 = m + 0.5 * n
            ly0 = (0.5 * rt3) * n
            theta0 += math.exp(-alpha * (lx0 * lx0 + ly0 * ly0))
            lxt = lx0 + 0.5
            lyt = ly0 + 0.5 / rt3
            thetatau += math.exp(-alpha * (lxt * lxt + lyt * lyt))
    x = math.exp(-alpha * h * h)
    s_all = sum(x ** (k * k) for k in range(-K_layer, K_layer + 1))
    s_rho = sum(float(rho(word, k)) * (x ** (k * k)) for k in range(-K_layer, K_layer + 1))
    return thetatau * s_all + (theta0 - thetatau) * s_rho - 1.0


def main() -> None:
    scales = [Fraction(1, 50), Fraction(1, 10), Fraction(1, 3), Fraction(1, 2), Fraction(3, 4), Fraction(9, 10), Fraction(49, 50)]

    # 1. Exhaustive test on all 3^L words for 1 <= L <= 7 (3,279 words) at 5 scales
    exhaustive_scales = [Fraction(1, 20), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5), Fraction(19, 20)]
    exhaustive_cases = 0
    cubic_count = 0
    const_count = 0
    min_positive_margin = Fraction(1, 1)
    min_margin_example = None

    for L in range(1, 8):
        for w in itertools.product((0, 1, 2), repeat=L):
            if is_cubic_cycle(w):
                cubic_count += 1
            if is_constant_word(w):
                const_count += 1
            for x in exhaustive_scales:
                ok_lo, lb = certify_lower_against_abc(w, x)
                assert ok_lo, f"Lower bound failed on {w} at x={x}"
                ok_hi, ub = certify_upper_against_aa(w, x)
                assert ok_hi, f"Upper bound failed on {w} at x={x}"
                if lb > 0 and lb < min_positive_margin:
                    min_positive_margin = lb
                    min_margin_example = (w, str(x), float(lb))
                exhaustive_cases += 1

    # 2. Random words (2,000 words of lengths 8..60, equal neighbours allowed) across all 7 scales
    rng = random.Random(20261228)
    random_cases = 0
    max_fourier_err = 0.0
    for idx in range(2000):
        L = rng.randint(8, 60)
        if idx % 4 == 0:
            # Stuttered near-cubic words (e.g. ABC... with one repeated letter)
            base = [i % 3 for i in range(L)]
            pos = rng.randrange(L)
            base[pos] = base[(pos - 1) % L]
            w = tuple(base)
        elif idx % 4 == 1:
            # High equal-neighbour words
            cur = 0
            arr = []
            for _ in range(L):
                if rng.random() > 0.65:
                    cur = (cur + rng.choice((1, 2))) % 3
                arr.append(cur)
            w = tuple(arr)
        else:
            w = tuple(rng.randrange(3) for _ in range(L))

        # Check spectral measure & nu mean on first 200 random words
        if idx < 200:
            u, weights = spectral_weights(w)
            assert abs(sum(weights) - 1.0) < 1e-12
            assert weights[0] >= 1.0 / 3.0 - 1e-12
            rho1 = float(rho(w, 1))
            mean_u = sum(wj * uj for wj, uj in zip(weights, u))
            max_fourier_err = max(max_fourier_err, abs(mean_u - rho1))
            nu_mean = 1.5 * (rho1 - 1.0 / 3.0)
            assert nu_mean >= -0.5 - 1e-12

        for x in scales:
            ok_lo, _ = certify_lower_against_abc(w, x)
            assert ok_lo, f"Random lower bound failed on {w} at x={x}"
            ok_hi, _ = certify_upper_against_aa(w, x)
            assert ok_hi, f"Random upper bound failed on {w} at x={x}"
            random_cases += 1

    # 3. Check Remark rem:energy formula vs direct 3D lattice sum on words WITH and WITHOUT equal neighbours
    energy_test_words = {
        "ABC": (0, 1, 2),
        "AAB": (0, 0, 1),
        "AB": (0, 1),
        "AABB": (0, 0, 1, 1),
        "AA": (0,),
    }
    energy_checks = {}
    for name, w in energy_test_words.items():
        e_direct = direct_3d_gaussian_energy(w, alpha=0.8, h=0.9)
        e_formula = remark_formula_energy(w, alpha=0.8, h=0.9)
        energy_checks[name] = {"direct_3d": e_direct, "remark_formula": e_formula, "abs_diff": abs(e_direct - e_formula)}
        assert abs(e_direct - e_formula) < 1e-12
    assert energy_checks["ABC"]["direct_3d"] < energy_checks["AB"]["direct_3d"] < energy_checks["AAB"]["direct_3d"] < energy_checks["AA"]["direct_3d"]

    # 4. Mutant M1: Drop monotonicity of Theta while keeping strict convexity on [-1, 1]!
    # Kernel K_mut(u) = (u - 1/2)^2 is strictly convex on [-1, 1], so for words with s_{i+1} != s_i (rho_1 = 0),
    # Jensen's inequality still makes ABC the unique global minimiser (value 1/3*(1/4) + 2/3*(1) = 3/4 = 0.75).
    # Without monotonicity of K_mut, words with equal neighbours (rho_1 > 0) beat ABC!
    k_mut = lambda u_val: (u_val - 0.5) ** 2
    s_abc_mut = (1.0 / 3.0) * k_mut(1.0) + (2.0 / 3.0) * k_mut(-0.5)  # 0.75
    adj_diff_min = 1e9
    equal_neigh_min = 1e9
    equal_neigh_witness = None
    for L in range(1, 7):
        for w in itertools.product((0, 1, 2), repeat=L):
            u, weights = spectral_weights(w)
            val = sum(wj * k_mut(uj) for wj, uj in zip(weights, u))
            has_eq = any(w[i] == w[(i + 1) % L] for i in range(L))
            if not has_eq:
                adj_diff_min = min(adj_diff_min, val)
                if not is_cubic_cycle(w):
                    assert val > s_abc_mut + 1e-12
            else:
                if val < equal_neigh_min:
                    equal_neigh_min = val
                    equal_neigh_witness = "".join("ABC"[c] for c in w)
    assert abs(adj_diff_min - s_abc_mut) < 1e-12
    assert equal_neigh_min < s_abc_mut - 0.1  # Mutant M1 fails once equal neighbours are allowed!

    # 5. Mutant M2: False upper-bound variant sum_{k>=1} (rho_k(s) - [2|k]) x^(k^2) <= 0 once equal neighbours allowed
    w_aab = (0, 0, 1)
    x_half = Fraction(1, 2)
    diff_aab_ab = sum((rho(w_aab, k) - (Fraction(1) if k % 2 == 0 else Fraction(0))) * (x_half ** (k * k)) for k in range(1, 20))
    assert diff_aab_ab > 0  # Mutant M2 killed: AAB beats AB above!

    out = {
        "exhaustive_words_L_1_to_7": sum(3 ** L for L in range(1, 8)),
        "exhaustive_word_scale_cases": exhaustive_cases,
        "cubic_words_in_L_1_to_7": cubic_count,
        "constant_words_in_L_1_to_7": const_count,
        "smallest_positive_margin_L_1_to_7": min_margin_example,
        "random_words_L_8_to_60": 2000,
        "random_word_scale_cases": random_cases,
        "max_fourier_rho1_error": max_fourier_err,
        "remark_energy_3d_cross_check_alpha_0.8_h_0.9": energy_checks,
        "mutant_M1_convex_non_increasing_kernel_(u-0.5)^2": {
            "ABC_value": s_abc_mut,
            "min_over_adjacent_different_words_L_le_6": adj_diff_min,
            "min_over_equal_neighbour_words_L_le_6": equal_neigh_min,
            "witness_beating_ABC": equal_neigh_witness,
        },
        "mutant_M2_false_[2|k]_upper_bound_at_AAB_x_1/2": float(diff_aab_ab),
        "all_assertions_passed": True,
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
