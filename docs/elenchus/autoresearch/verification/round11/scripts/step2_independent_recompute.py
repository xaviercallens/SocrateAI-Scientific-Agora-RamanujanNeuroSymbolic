#!/usr/bin/env python3
"""Step 2: Independent recomputation of Round 11 identities (H144, H145, H147, H149)
and comparison against docs/elenchus/lost_notebook/sequences.json.

Written from scratch with zero imports from docs/elenchus/autoresearch/experiments/.
"""
import json
import pathlib
import time

REPO = pathlib.Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round11-reading")
OUT = pathlib.Path("/mnt/data/xdev-cache/agora-wt/agy-round11-out")
SEQ_PATH = REPO / "docs/elenchus/lost_notebook/sequences.json"


# --- Pure-Python truncated formal power series arithmetic modulo x^(N+1) ---

def poly_add(a: list[int], b: list[int], sign: int = 1) -> list[int]:
    n = max(len(a), len(b))
    res = [0] * n
    for i, v in enumerate(a):
        res[i] += v
    for i, v in enumerate(b):
        res[i] += sign * v
    return res


def poly_mul(a: list[int], b: list[int], deg: int) -> list[int]:
    res = [0] * (deg + 1)
    la = min(len(a), deg + 1)
    lb = min(len(b), deg + 1)
    for i in range(la):
        ai = a[i]
        if ai == 0:
            continue
        limit = min(lb, deg + 1 - i)
        for j in range(limit):
            res[i + j] += ai * b[j]
    return res


def poly_inv(a: list[int], deg: int) -> list[int]:
    """Exact integer inverse of series a with a[0] in {1, -1} modulo x^(deg+1)."""
    assert a[0] in (1, -1), f"Non-unit constant term {a[0]}"
    inv = [0] * (deg + 1)
    a0 = a[0]
    inv[0] = a0
    nonzero_a = [(j, a[j]) for j in range(1, min(len(a), deg + 1)) if a[j] != 0]
    for n in range(1, deg + 1):
        s = 0
        for j, aj in nonzero_a:
            if j > n:
                break
            s += aj * inv[n - j]
        inv[n] = -a0 * s
    return inv


def mul_one_minus_c_xq(poly: list[int], coeff: int, power: int, deg: int) -> None:
    """In-place multiply poly by (1 + coeff * x^power) modulo x^(deg+1)."""
    if power > deg or coeff == 0:
        return
    for n in range(deg, power - 1, -1):
        poly[n] += coeff * poly[n - power]


def div_one_plus_c_xq(poly: list[int], coeff: int, power: int, deg: int) -> None:
    """In-place divide poly by (1 + coeff * x^power) modulo x^(deg+1)."""
    if power > deg or coeff == 0:
        return
    for n in range(power, deg + 1):
        poly[n] -= coeff * poly[n - power]


def pochhammer_inf(sign_a: int, exp_a: int, step_q: int, deg: int) -> list[int]:
    """Compute (sign_a * x^exp_a ; x^step_q)_inf = prod_{j>=0} (1 - sign_a * x^(exp_a + j*step_q))."""
    res = [0] * (deg + 1)
    res[0] = 1
    e = exp_a
    while e <= deg:
        mul_one_minus_c_xq(res, -sign_a, e, deg)
        e += step_q
    return res


def euler_exponents(series: list[int], max_n: int) -> list[int]:
    """Given F(x) = 1 + sum_{n>=1} a_n x^n = prod_{m>=1} (1 - x^m)^(-c_m), return [0, c_1, ..., c_max_n]."""
    assert series[0] == 1, f"Expected constant term 1, got {series[0]}"
    b = [0] * (max_n + 1)
    for n in range(1, max_n + 1):
        s = n * series[n]
        for j in range(1, n):
            s -= b[j] * series[n - j]
        b[n] = s
    c = [0] * (max_n + 1)
    for n in range(1, max_n + 1):
        s = b[n]
        for d in range(1, n):
            if n % d == 0:
                s -= d * c[d]
        assert s % n == 0, f"Non-integer Euler exponent at n={n}: {s}/{n}"
        c[n] = s // n
    return c


def smallest_period(seq_1based: list[int]) -> int | None:
    """Return smallest p >= 1 (with at least 2 full periods, p <= N // 2) such that seq_1based[n] == seq_1based[n + p]."""
    N = len(seq_1based) - 1
    for p in range(1, N // 2 + 1):
        if all(seq_1based[n] == seq_1based[n + p] for n in range(1, N - p + 1)):
            return p
    return None


def ramanujan_f(sign_a: int, exp_a: int, sign_b: int, exp_b: int, deg: int) -> list[int]:
    """Ramanujan general theta function f(a, b) = sum_{k in Z} a^(k(k+1)/2) b^(k(k-1)/2)
    for a = sign_a * x^exp_a, b = sign_b * x^exp_b with exp_a > 0, exp_b > 0."""
    assert exp_a > 0 and exp_b > 0
    res = [0] * (deg + 1)
    res[0] = 1  # k = 0
    k = 1
    while True:
        t_plus = k * (k + 1) // 2
        t_minus = k * (k - 1) // 2
        e_pos = exp_a * t_plus + exp_b * t_minus
        e_neg = exp_a * t_minus + exp_b * t_plus  # for -k: (-k)(-k+1)//2 = t_minus, (-k)(-k-1)//2 = t_plus
        if e_pos > deg and e_neg > deg:
            break
        if e_pos <= deg:
            s_pos = (sign_a ** t_plus) * (sign_b ** t_minus)
            res[e_pos] += s_pos
        if e_neg <= deg:
            s_neg = (sign_a ** t_minus) * (sign_b ** t_plus)
            res[e_neg] += s_neg
        k += 1
    return res


def pochhammer_base_inf(sign_a: int, exp_a: int, sign_q: int, step_q: int, deg: int) -> list[int]:
    """Compute (sign_a * x^exp_a ; sign_q * x^step_q)_inf = prod_{j>=0} (1 - sign_a * (sign_q^j) * x^(exp_a + j*step_q))."""
    res = [0] * (deg + 1)
    res[0] = 1
    j = 0
    while exp_a + j * step_q <= deg:
        e = exp_a + j * step_q
        c = -sign_a * (sign_q ** j)
        mul_one_minus_c_xq(res, c, e, deg)
        j += 1
    return res


def ramanujan_f_jacobi(sign_a: int, exp_a: int, sign_b: int, exp_b: int, deg: int) -> list[int]:
    """Jacobi triple product (-a; ab)_inf (-b; ab)_inf (ab; ab)_inf for cross-checking ramanujan_f."""
    step = exp_a + exp_b
    sign_ab = sign_a * sign_b
    p1 = pochhammer_base_inf(-sign_a, exp_a, sign_ab, step, deg)
    p2 = pochhammer_base_inf(-sign_b, exp_b, sign_ab, step, deg)
    p3 = pochhammer_base_inf(sign_ab, step, sign_ab, step, deg)
    return poly_mul(poly_mul(p1, p2, deg), p3, deg)


def check_page54(ledger: dict, deg: int = 500) -> dict:
    """Verify H144 (a)-(d) to x^deg and compare against p054-20..23."""
    specs = [
        ("a", "p054-20", lambda k: k * k, lambda k: 2 * k, {1, 3, 4, 5, 7, 9, 11, 13, 15, 16, 17, 19}),
        ("b", "p054-21", lambda k: k * (k + 1), lambda k: 2 * k + 1, {1, 2, 5, 6, 8, 9, 11, 12, 14, 15, 18, 19}),
        ("c", "p054-22", lambda k: k * (k + 1), lambda k: 2 * k, {2, 3, 4, 5, 6, 7, 13, 14, 15, 16, 17, 18}),
        ("d", "p054-23", lambda k: k * (k + 2), lambda k: 2 * k + 1, {1, 3, 5, 7, 8, 9, 11, 12, 13, 15, 17, 19}),
    ]
    out = {}
    for label, lid, exp_fn, poch_fn, residue_set in specs:
        # Compute LHS sum_{k>=0} x^exp_fn(k) / (x;x)_poch_fn(k)
        lhs = [0] * (deg + 1)
        inv_poch = [0] * (deg + 1)
        inv_poch[0] = 1
        cur_m = 0
        k = 0
        while True:
            e = exp_fn(k)
            if e > deg:
                break
            target_m = poch_fn(k)
            while cur_m < target_m:
                cur_m += 1
                div_one_plus_c_xq(inv_poch, -1, cur_m, deg)
            for n in range(e, deg + 1):
                lhs[n] += inv_poch[n - e]
            k += 1

        # Compute RHS product
        rhs = [0] * (deg + 1)
        rhs[0] = 1
        for m in range(1, deg + 1):
            if (m % 20) in residue_set:
                div_one_plus_c_xq(rhs, -1, m, deg)

        c = euler_exponents(lhs, deg)
        per = smallest_period(c)
        expected_c20 = [1 if (m % 20) in residue_set else 0 for m in range(1, 21)]
        ledger_coeffs = ledger[lid]["coeffs"]
        out[lid] = {
            "label": label,
            "deg": deg,
            "lhs_equals_rhs": (lhs == rhs),
            "smallest_period": per,
            "c_1_to_20": c[1:21],
            "c_matches_S": (c[1:21] == expected_c20),
            "ledger_len": len(ledger_coeffs),
            "matches_ledger": (lhs[: len(ledger_coeffs)] == ledger_coeffs),
        }
    return out


def check_page22(ledger: dict, deg: int = 400) -> dict:
    """Verify H145 (a)-(d) to q^deg and compare against p022-02, -05, -03, -06."""
    # Common building blocks
    # theta4(q) = sum_{m in Z} (-1)^m q^(m^2) = f(-q, -q)
    theta4 = [0] * (deg + 1)
    theta4[0] = 1
    m = 1
    while m * m <= deg:
        theta4[m * m] += 2 * (-1 if (m & 1) else 1)
        m += 1
    assert theta4 == ramanujan_f(-1, 1, -1, 1, deg), "theta4 != f(-q,-q)"

    psi2 = [0] * (deg + 1)
    m = 0
    while m * (m + 1) <= deg:
        psi2[m * (m + 1)] += 1
        m += 1

    # (a) p022-02: sum q^(k(k+1))/(-q;q)_k - 2 sum (-1)^k q^(2(k+1)^2 - 1) (q^2;q^4)_k = theta4 / (q^2,q^3;q^5)_inf
    s1_a = [0] * (deg + 1)
    inv_negq = [0] * (deg + 1)
    inv_negq[0] = 1
    k = 0
    while k * (k + 1) <= deg:
        if k > 0:
            div_one_plus_c_xq(inv_negq, 1, k, deg)
        e = k * (k + 1)
        for n in range(e, deg + 1):
            s1_a[n] += inv_negq[n - e]
        k += 1

    s2_a = [0] * (deg + 1)
    poch_q2_q4 = [0] * (deg + 1)
    poch_q2_q4[0] = 1
    k = 0
    while 2 * (k + 1) ** 2 - 1 <= deg:
        if k > 0:
            mul_one_minus_c_xq(poch_q2_q4, -1, 4 * k - 2, deg)
        e = 2 * (k + 1) ** 2 - 1
        sgn = -1 if (k & 1) else 1
        for n in range(e, deg + 1):
            s2_a[n] += sgn * poch_q2_q4[n - e]
        k += 1
    lhs_a = poly_add(s1_a, s2_a, sign=-2)
    den_a = poly_mul(pochhammer_inf(1, 2, 5, deg), pochhammer_inf(1, 3, 5, deg), deg)
    rhs_a = poly_mul(theta4, poly_inv(den_a, deg), deg)

    # (b) p022-05: sum q^(k^2)/(-q;q)_k - 2 sum (-1)^k q^(2k^2) (q^2;q^4)_k = -theta4 / (q,q^4;q^5)_inf
    s1_b = [0] * (deg + 1)
    inv_negq = [0] * (deg + 1)
    inv_negq[0] = 1
    k = 0
    while k * k <= deg:
        if k > 0:
            div_one_plus_c_xq(inv_negq, 1, k, deg)
        e = k * k
        for n in range(e, deg + 1):
            s1_b[n] += inv_negq[n - e]
        k += 1

    s2_b = [0] * (deg + 1)
    poch_q2_q4 = [0] * (deg + 1)
    poch_q2_q4[0] = 1
    k = 0
    while 2 * k * k <= deg:
        if k > 0:
            mul_one_minus_c_xq(poch_q2_q4, -1, 4 * k - 2, deg)
        e = 2 * k * k
        sgn = -1 if (k & 1) else 1
        for n in range(e, deg + 1):
            s2_b[n] += sgn * poch_q2_q4[n - e]
        k += 1
    lhs_b = poly_add(s1_b, s2_b, sign=-2)
    den_b = poly_mul(pochhammer_inf(1, 1, 5, deg), pochhammer_inf(1, 4, 5, deg), deg)
    rhs_b = [-v for v in poly_mul(theta4, poly_inv(den_b, deg), deg)]

    # (c) p022-03: sum q^(k(k+1)/2) (-q;q)_k - sum q^((2k+1)^2)/(q^2;q^4)_(k+1) = psi2(q) / (q^4,q^16;q^20)_inf
    s1_c = [0] * (deg + 1)
    poch_negq = [0] * (deg + 1)
    poch_negq[0] = 1
    k = 0
    while k * (k + 1) // 2 <= deg:
        if k > 0:
            mul_one_minus_c_xq(poch_negq, 1, k, deg)
        e = k * (k + 1) // 2
        for n in range(e, deg + 1):
            s1_c[n] += poch_negq[n - e]
        k += 1

    s2_c = [0] * (deg + 1)
    inv_q2_q4 = [0] * (deg + 1)
    inv_q2_q4[0] = 1
    k = 0
    while (2 * k + 1) ** 2 <= deg:
        div_one_plus_c_xq(inv_q2_q4, -1, 4 * k + 2, deg)
        e = (2 * k + 1) ** 2
        for n in range(e, deg + 1):
            s2_c[n] += inv_q2_q4[n - e]
        k += 1
    lhs_c = poly_add(s1_c, s2_c, sign=-1)
    den_c = poly_mul(pochhammer_inf(1, 4, 20, deg), pochhammer_inf(1, 16, 20, deg), deg)
    rhs_c = poly_mul(psi2, poly_inv(den_c, deg), deg)

    # (d) p022-06: sum q^((k+1)(k+2)/2) (-q;q)_k - sum q^(4(k+1)^2)/(q^2;q^4)_(k+1) = q psi2(q) / (q^8,q^12;q^20)_inf
    # Compute to deg + 1 so (d)/q is accurate to deg
    deg1 = deg + 1
    s1_d = [0] * (deg1 + 1)
    poch_negq = [0] * (deg1 + 1)
    poch_negq[0] = 1
    k = 0
    while (k + 1) * (k + 2) // 2 <= deg1:
        if k > 0:
            mul_one_minus_c_xq(poch_negq, 1, k, deg1)
        e = (k + 1) * (k + 2) // 2
        for n in range(e, deg1 + 1):
            s1_d[n] += poch_negq[n - e]
        k += 1

    s2_d = [0] * (deg1 + 1)
    inv_q2_q4 = [0] * (deg1 + 1)
    inv_q2_q4[0] = 1
    k = 0
    while 4 * (k + 1) ** 2 <= deg1:
        div_one_plus_c_xq(inv_q2_q4, -1, 4 * k + 2, deg1)
        e = 4 * (k + 1) ** 2
        for n in range(e, deg1 + 1):
            s2_d[n] += inv_q2_q4[n - e]
        k += 1
    lhs_d_full = poly_add(s1_d, s2_d, sign=-1)
    psi2_1 = [0] * (deg1 + 1)
    m = 0
    while m * (m + 1) <= deg1:
        psi2_1[m * (m + 1)] += 1
        m += 1
    den_d = poly_mul(pochhammer_inf(1, 8, 20, deg1), pochhammer_inf(1, 12, 20, deg1), deg1)
    rhs_d_over_q = poly_mul(psi2_1, poly_inv(den_d, deg1), deg1)[: deg + 1]
    rhs_d = [0] + rhs_d_over_q[:deg]
    lhs_d = lhs_d_full[: deg + 1]
    assert lhs_d_full[0] == 0
    lhs_d_over_q = lhs_d_full[1 : deg + 2]

    c_c = euler_exponents(rhs_c, deg)
    c_d = euler_exponents(rhs_d_over_q, deg)
    # Also check series in x = q^2
    rhs_c_q2 = [rhs_c[2 * i] for i in range(deg // 2 + 1)]
    rhs_d_q2 = [rhs_d_over_q[2 * i] for i in range(deg // 2 + 1)]
    c_c_q2 = euler_exponents(rhs_c_q2, deg // 2)
    c_d_q2 = euler_exponents(rhs_d_q2, deg // 2)

    results = {}
    for label, lid, lhs, rhs in [
        ("a", "p022-02", lhs_a, rhs_a),
        ("b", "p022-05", lhs_b, rhs_b),
        ("c", "p022-03", lhs_c, rhs_c),
        ("d", "p022-06", lhs_d, rhs_d),
    ]:
        lcoeffs = ledger[lid]["coeffs"]
        results[lid] = {
            "label": label,
            "deg": deg,
            "lhs_equals_rhs": (lhs == rhs),
            "ledger_len": len(lcoeffs),
            "matches_ledger": (lhs[: len(lcoeffs)] == lcoeffs),
        }
    results["p022-03"]["smallest_period_in_q"] = smallest_period(c_c)
    results["p022-03"]["c_1_to_20_in_q"] = c_c[1:21]
    results["p022-03"]["odd_powers_all_zero"] = all(rhs_c[i] == 0 for i in range(1, deg + 1, 2))
    results["p022-03"]["smallest_period_in_q2"] = smallest_period(c_c_q2)
    results["p022-03"]["c_1_to_10_in_q2"] = c_c_q2[1:11]

    results["p022-06"]["lhs_over_q_equals_rhs_over_q"] = (lhs_d_over_q == rhs_d_over_q)
    results["p022-06"]["smallest_period_over_q_in_q"] = smallest_period(c_d)
    results["p022-06"]["c_1_to_20_over_q_in_q"] = c_d[1:21]
    results["p022-06"]["odd_powers_over_q_all_zero"] = all(rhs_d_over_q[i] == 0 for i in range(1, deg + 1, 2))
    results["p022-06"]["smallest_period_over_q_in_q2"] = smallest_period(c_d_q2)
    results["p022-06"]["c_1_to_10_over_q_in_q2"] = c_d_q2[1:11]
    return results


def check_page50_and_h149(ledger: dict, m_dissect: int = 400, m_signs: int = 1000) -> dict:
    """Verify H147 (ten 5-dissection formulas to m_dissect, ledger p050-05..14),
    Jacobi triple product check on Ramanujan's f(a,b), and H149 (signs and zeros to m_signs)."""
    max_m = max(m_dissect, m_signs)
    deg_q = 5 * max_m + 4

    # u(q) = (q, q^4; q^5)_inf / (q^2, q^3; q^5)_inf, v(q) = 1/u(q) built directly factor by factor
    u = [0] * (deg_q + 1)
    v = [0] * (deg_q + 1)
    u[0] = 1
    v[0] = 1
    for m in range(1, deg_q + 1):
        r5 = m % 5
        if r5 in (1, 4):
            mul_one_minus_c_xq(u, -1, m, deg_q)
            div_one_plus_c_xq(v, -1, m, deg_q)
        elif r5 in (2, 3):
            div_one_plus_c_xq(u, -1, m, deg_q)
            mul_one_minus_c_xq(v, -1, m, deg_q)
    # Cross-check u * v == 1 up to q^600 via poly_mul
    uv_check = poly_mul(u[:601], v[:601], 600)
    assert uv_check[0] == 1 and all(x == 0 for x in uv_check[1:]), "u * v != 1"

    # Check f(-x) = f(-x, -x^2) = (x; x)_inf and Jacobi triple product on mixed signs
    deg_f_test = 150
    for sa, ea, sb, eb in [(-1, 34, -1, 41), (-1, 1, -1, 2), (1, 3, -1, 5), (1, 2, 1, 7)]:
        assert ramanujan_f(sa, ea, sb, eb, deg_f_test) == ramanujan_f_jacobi(sa, ea, sb, eb, deg_f_test), (
            f"Jacobi triple product mismatch for ({sa},{ea},{sb},{eb})"
        )

    f_minus_x = pochhammer_inf(1, 1, 1, m_dissect)
    assert f_minus_x == ramanujan_f(-1, 1, -1, 2, m_dissect), "f(-x) != f(-x, -x^2)"
    inv_f_minus_x = poly_inv(f_minus_x, m_dissect)

    def build_rhs(outer_sign: int, outer_shift: int, a1: int, b1: int, inner_sign: int, inner_shift: int, a2: int, b2: int) -> tuple[list[int], list[int]]:
        """Build outer_sign * x^outer_shift * {f(-x^a1, -x^b1) + inner_sign * x^inner_shift * f(-x^a2, -x^b2)} / f(-x).
        Returns (rhs, inner_numerator)."""
        t1 = ramanujan_f(-1, a1, -1, b1, m_dissect)
        t2_raw = ramanujan_f(-1, a2, -1, b2, m_dissect)
        t2 = [0] * (m_dissect + 1)
        for i in range(m_dissect + 1 - inner_shift):
            t2[i + inner_shift] = t2_raw[i]
        num = poly_add(t1, t2, sign=inner_sign)
        quot = poly_mul(num, inv_f_minus_x, m_dissect)
        rhs = [0] * (m_dissect + 1)
        for i in range(m_dissect + 1 - outer_shift):
            rhs[i + outer_shift] = outer_sign * quot[i]
        return rhs, num

    # Ten formulas: (series_vec, residue, ledger_id, outer_sign, outer_shift, a1, b1, inner_sign, inner_shift, a2, b2)
    dissection_specs = [
        ("u", 0, "p050-05", +1, 0, 34, 41, +1, 3, 16, 59),
        ("u", 1, "p050-06", -1, 0, 31, 44, +1, 2, 19, 56),
        ("u", 2, "p050-07", +1, 0, 29, 46, +1, 7, 4, 71),
        ("u", 3, "p050-08", -1, 3, 14, 61, -1, 1, 11, 64),
        ("u", 4, "p050-09", -1, 0, 26, 49, +1, 8, 1, 74),
        ("v", 0, "p050-10", +1, 0, 37, 38, +1, 4, 13, 62),
        ("v", 1, "p050-11", +1, 0, 32, 43, +1, 6, 7, 68),
        ("v", 2, "p050-12", -1, 1, 23, 52, -1, 7, 2, 73),
        ("v", 3, "p050-13", -1, 0, 28, 47, +1, 1, 22, 53),
        ("v", 4, "p050-14", -1, 2, 17, 58, -1, 3, 8, 67),
    ]

    dissection_results = {}
    for sv_name, r, lid, osgn, osh, a1, b1, isgn, ish, a2, b2 in dissection_specs:
        vec = u if sv_name == "u" else v
        lhs = [vec[5 * m + r] for m in range(m_dissect + 1)]
        rhs, num = build_rhs(osgn, osh, a1, b1, isgn, ish, a2, b2)
        lcoeffs = ledger[lid]["coeffs"]
        # Check f(-x) * lhs against shifted numerator and ternary property
        prod_fx_lhs = poly_mul(f_minus_x, lhs, m_dissect)
        is_ternary = all(val in (-1, 0, 1) for val in prod_fx_lhs)
        dissection_results[lid] = {
            "component": f"{sv_name}_(5m+{r})",
            "m_dissect": m_dissect,
            "a1_plus_b1": a1 + b1,
            "a2_plus_b2": a2 + b2,
            "lhs_equals_rhs": (lhs == rhs),
            "ledger_len": len(lcoeffs),
            "matches_ledger": (lhs[: len(lcoeffs)] == lcoeffs),
            "fx_times_component_ternary": is_ternary,
        }

    # Check H149 signs and zeros for 0 <= m <= m_signs
    u_zeros_by_res = {r: [m for m in range(m_signs + 1) if u[5 * m + r] == 0] for r in range(5)}
    v_zeros_by_res = {r: [m for m in range(m_signs + 1) if v[5 * m + r] == 0] for r in range(5)}

    h149_checks = {
        "m_signs": m_signs,
        "u_5m_gt_0": all(u[5 * m] > 0 for m in range(m_signs + 1)),
        "u_5m1_lt_0": all(u[5 * m + 1] < 0 for m in range(m_signs + 1)),
        "u_5m2_gt_0": all(u[5 * m + 2] > 0 for m in range(m_signs + 1)),
        "u_5m3_zeros": u_zeros_by_res[3],
        "u_5m3_neg_elsewhere": all(u[5 * m + 3] < 0 for m in range(m_signs + 1) if m not in {0, 1, 2, 4}),
        "u_5m4_lt_0": all(u[5 * m + 4] < 0 for m in range(m_signs + 1)),
        "v_5m_gt_0": all(v[5 * m] > 0 for m in range(m_signs + 1)),
        "v_5m1_gt_0": all(v[5 * m + 1] > 0 for m in range(m_signs + 1)),
        "v_5m2_zeros": v_zeros_by_res[2],
        "v_5m2_neg_elsewhere": all(v[5 * m + 2] < 0 for m in range(m_signs + 1) if m not in {0}),
        "v_5m3_lt_0": all(v[5 * m + 3] < 0 for m in range(m_signs + 1)),
        "v_5m4_zeros": v_zeros_by_res[4],
        "v_5m4_neg_elsewhere": all(v[5 * m + 4] < 0 for m in range(m_signs + 1) if m not in {0, 1}),
        "all_u_zeros_n": [5 * m + r for r in range(5) for m in u_zeros_by_res[r]],
        "all_v_zeros_n": [5 * m + r for r in range(5) for m in v_zeros_by_res[r]],
    }

    return {
        "jacobi_triple_product_checks_passed": True,
        "dissections": dissection_results,
        "h149": h149_checks,
    }


def main() -> None:
    t0 = time.time()
    ledger = json.loads(SEQ_PATH.read_text(encoding="utf-8"))
    p54 = check_page54(ledger, deg=500)
    p22 = check_page22(ledger, deg=400)
    p50_149 = check_page50_and_h149(ledger, m_dissect=400, m_signs=1000)
    elapsed = round(time.time() - t0, 3)

    summary = {
        "elapsed_seconds": elapsed,
        "page54_H144": p54,
        "page22_H145": p22,
        "page50_H147_and_H149": p50_149,
    }
    out_file = OUT / "step2_independent_recompute.json"
    out_file.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
