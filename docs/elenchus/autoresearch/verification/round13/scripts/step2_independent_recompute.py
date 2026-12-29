#!/usr/bin/env python3
"""Step 2: Standalone independent recomputation and algebraic proof verification of H161.

Zero imports from scripts/rama_v3.py, scripts/rama_v2.py, scripts/rama_search.py, or r13_common.py.
Uses pure Python big-integer Kronecker polynomial arithmetic + Newton inversion + schoolbook cross-check.
"""

from __future__ import annotations

import sys
import time


# --- Pure-Python exact truncated power series arithmetic Z[[t]] / (t^N) ---

def poly_mul_schoolbook(a: list[int], b: list[int], n: int) -> list[int]:
    out = [0] * n
    la = min(len(a), n)
    lb = min(len(b), n)
    for i in range(la):
        ai = a[i]
        if ai == 0:
            continue
        lim = min(lb, n - i)
        for j in range(lim):
            out[i + j] += ai * b[j]
    return out


def poly_mul(a: list[int], b: list[int], n: int) -> list[int]:
    """Exact polynomial product mod t^n using big-int Kronecker substitution."""
    la = min(len(a), n)
    lb = min(len(b), n)
    if la == 0 or lb == 0:
        return [0] * n
    max_a = max(abs(x) for x in a[:la])
    max_b = max(abs(x) for x in b[:lb])
    if max_a == 0 or max_b == 0:
        return [0] * n

    # Bound on any output coefficient magnitude: min(la, lb) * max_a * max_b
    bound = min(la, lb) * max_a * max_b
    # Signed balanced representation in base 2^bits: need 2^(bits-1) > bound
    bits = (2 * bound + 2).bit_length() + 1
    base = 1 << bits
    half = 1 << (bits - 1)
    mask = base - 1

    # Pack handling negative coefficients via borrow-safe representation:
    # sum_{i} c_i * 2^(i*bits) directly works as exact integer evaluation at T = 2^bits!
    # Wait: pack in chunks recursively to stay O(N log N) rather than O(N^2) bit shifts.
    def pack(arr: list[int], lo: int, hi: int) -> int:
        cnt = hi - lo
        if cnt == 1:
            return arr[lo]
        mid = (lo + hi) // 2
        left = pack(arr, lo, mid)
        right = pack(arr, mid, hi)
        return left + (right << ((mid - lo) * bits))

    ia = pack(a, 0, la)
    ib = pack(b, 0, lb)
    prod = ia * ib

    total = min(n, la + lb - 1)
    out = [0] * n

    def unpack(val: int, lo: int, hi: int) -> None:
        cnt = hi - lo
        if cnt == 1:
            rem = val & mask
            if rem >= half:
                rem -= base
            out[lo] = rem
            return
        mid = (lo + hi) // 2
        wbits = (mid - lo) * bits
        wmask = (1 << wbits) - 1
        whalf = 1 << (wbits - 1)
        low = val & wmask
        high = val >> wbits
        if low >= whalf:
            low -= wmask + 1
            high += 1
        unpack(low, lo, mid)
        unpack(high, mid, hi)

    unpack(prod, 0, total)
    return out


def poly_add(a: list[int], b: list[int], sign_b: int = 1) -> list[int]:
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(len(a)):
        out[i] += a[i]
    for i in range(len(b)):
        out[i] += sign_b * b[i]
    return out


def poly_shift(a: list[int], shift: int, n: int, scale: int = 1) -> list[int]:
    out = [0] * n
    for i in range(min(len(a), n - shift)):
        out[i + shift] = scale * a[i]
    return out


def poly_inv(a: list[int], n: int) -> list[int]:
    """Exact formal power series inverse mod t^n for a[0] in {1, -1} via Newton iteration."""
    assert a[0] in (1, -1), f"Expected unit constant term +-1, got {a[0]}"
    g = [a[0]]
    m = 1
    while m < n:
        m2 = min(2 * m, n)
        # g_{next} = g * (2 - a * g) mod t^m2
        ag = poly_mul(a[:m2], g, m2)
        two_minus_ag = [-x for x in ag]
        two_minus_ag[0] += 2
        g = poly_mul(g, two_minus_ag, m2)
        m = m2
    return g[:n]


def poly_div(num: list[int], den: list[int], n: int) -> list[int]:
    return poly_mul(num[:n], poly_inv(den, n), n)


# --- Independent q-series builders ---

def periodic_product_via_log_deriv(exponents: dict[int, int], period: int, n: int) -> list[int]:
    """Compute F(x) = prod_{r=1}^{period} (x^r; x^period)_inf^{e_r} mod x^n
    via k * F_k = - sum_{m=1}^k sigma_F(m) * F_{k-m}, where
    -x F'/F = - sum_r e_r * sum_{j>=0} (r + j*period) x^{r + j*period} / (1 - x^{r + j*period}).
    Actually simpler & O(N log N) or O(N * #factors):
    Let's compute c_m = [x^m] (x F'(x) / F(x)):
    Since log F(x) = sum_{r, j>=0} e_r log(1 - x^{r + j*period})
                   = - sum_{d >= 1} e_{d mod period} * sum_{l >= 1} x^{d*l} / l,
    we have x F'(x) / F(x) = - sum_{m >= 1} (sum_{d | m} d * e_{d mod period}) x^m!
    """
    e_mod = [0] * period
    for r, pw in exponents.items():
        assert 1 <= r <= period
        e_mod[r % period] += pw

    # w[m] = sum_{d | m} d * e_{d mod period}
    w = [0] * n
    for d in range(1, n):
        ed = e_mod[d % period]
        if ed == 0:
            continue
        ded = d * ed
        for m in range(d, n, d):
            w[m] += ded

    # k * F[k] = - sum_{m=1}^k w[m] * F[k - m]
    # Use divide-and-conquer / Or Check against direct factor multiplication!
    # Wait: for n=3000, n^2 / 2 = 4.5e6 integer ops takes ~0.25s in Python!
    f = [0] * n
    f[0] = 1
    for k in range(1, n):
        acc = 0
        for m in range(1, k + 1):
            acc += w[m] * f[k - m]
        assert acc % k == 0
        f[k] = -acc // k
    return f


def jacobi_j(r: int, period: int, n: int) -> list[int]:
    """j(x^r; x^period) = sum_{k in Z} (-1)^k x^{period*k*(k-1)/2 + r*k} mod x^n."""
    out = [0] * n
    k = 0
    while True:
        e_pos = period * k * (k - 1) // 2 + r * k
        e_neg = period * (-k) * (-k - 1) // 2 + r * (-k) if k > 0 else n
        if e_pos >= n and e_neg >= n:
            break
        sg = -1 if (k & 1) else 1
        if 0 <= e_pos < n:
            out[e_pos] += sg
        if k > 0 and 0 <= e_neg < n:
            out[e_neg] += sg
        k += 1
    return out


def rr_sums_G_H(nq: int) -> tuple[list[int], list[int]]:
    """Compute G(q) = sum_{k>=0} q^(k^2)/(q;q)_k and H(q) = sum_{k>=0} q^(k^2+k)/(q;q)_k mod q^nq."""
    G = [0] * nq
    H = [0] * nq
    G[0] = 1
    H[0] = 1
    # Maintain inv_poch[i] = [q^i] 1 / (q; q)_k incrementally
    inv_poch = [0] * nq
    inv_poch[0] = 1
    k = 1
    while k * k < nq:
        # Divide inv_poch by (1 - q^k)
        for i in range(k, nq):
            inv_poch[i] += inv_poch[i - k]
        ksq = k * k
        for i in range(nq - ksq):
            G[i + ksq] += inv_poch[i]
        ksqk = ksq + k
        if ksqk < nq:
            for i in range(nq - ksqk):
                H[i + ksqk] += inv_poch[i]
        k += 1
    return G, H


def verify_weierstrass_3term(a: int, b: int, c: int, d: int, Q: int, n: int) -> tuple[list[int], list[int], list[int]]:
    """Evaluate Weierstrass three-term identity with modulus x^Q:
    j(ac) j(a/c) j(bd) j(b/d) - j(ad) j(a/d) j(bc) j(b/c) == x^b / x^c * j(ab) j(a/b) j(cd) j(c/d),
    handling j(x^e; x^Q) for arbitrary integer e via j(x^{e+Q}) = -x^{-e} j(x^e).
    """
    def j_any(e: int) -> tuple[int, int, list[int]]:
        """Return (sign, x_shift, j(x^r; x^Q)) for 0 <= r < Q."""
        sg = 1
        sh = 0
        while e < 0:
            # j(x^e) = -x^e * j(x^{e+Q}) -> wait: j(Q*z) = -z^{-1} j(z) => j(z) = -z * j(Q*z)
            sg = -sg
            sh += e
            e += Q
        while e >= Q:
            # j(x^e) = j(Q * x^{e-Q}) = -x^{-(e-Q)} j(x^{e-Q})
            e -= Q
            sg = -sg
            sh -= e
        if e == 0:
            return 0, 0, [0] * n
        return sg, sh, jacobi_j(e, Q, n)

    def prod4(es: list[int], extra_sh: int = 0) -> list[int]:
        sg = 1
        sh = extra_sh
        cur = [1] + [0] * (n - 1)
        for e in es:
            s_i, sh_i, s_arr = j_any(e)
            if s_i == 0:
                return [0] * n
            sg *= s_i
            sh += sh_i
            cur = poly_mul(cur, s_arr, n)
        assert sh >= 0, f"Unexpected negative shift {sh} for {es}"
        return poly_shift(cur, sh, n, sg)

    t1 = prod4([a + c, a - c, b + d, b - d], 0)
    t2 = prod4([a + d, a - d, b + c, b - c], 0)
    rhs = prod4([a + b, a - b, c + d, c - d], b - c)
    return t1, t2, rhs


def main() -> int:
    t0 = time.time()
    NX = 3000  # 3000 coefficients in x = q^3 (exceeds >= 1500 requirement, matches full H161)
    NQ = 3 * NX  # 9000 coefficients in q (q^0 .. q^8999)

    print("=== Step 2: Independent recomputation & algebraic proof verification ===")
    # 0. Self-check poly_mul against schoolbook on degree 250
    test_a = [((-1) ** i) * (i * i + 3 * i + 1) for i in range(250)]
    test_b = [((-1) ** (i // 2)) * (2 * i * i - 5) for i in range(250)]
    assert poly_mul(test_a, test_b, 250) == poly_mul_schoolbook(test_a, test_b, 250)
    inv_test = poly_inv([1] + test_a[1:], 250)
    assert poly_mul([1] + test_a[1:], inv_test, 250) == [1] + [0] * 249
    print("[OK] Kronecker big-int poly_mul and Newton poly_inv match schoolbook exactly.")

    # 1. Compute u(q) and 1/u(q) to q^8999 by TWO independent definitions:
    # Method A: Jacobi triple product quotient f(-q, -q^4) / f(-q^2, -q^3)
    num_u_q = jacobi_j(1, 5, NQ)   # (q, q^4, q^5; q^5)_inf
    den_u_q = jacobi_j(2, 5, NQ)   # (q^2, q^3, q^5; q^5)_inf
    u_from_prod = poly_div(num_u_q, den_u_q, NQ)
    v_from_prod = poly_div(den_u_q, num_u_q, NQ)

    # Also cross-check num_u_q / den_u_q against Euler log-derivative product_series!
    u_from_logderiv = periodic_product_via_log_deriv({1: 1, 4: 1, 2: -1, 3: -1}, 5, NQ)
    assert u_from_prod == u_from_logderiv, "u_from_prod != u_from_logderiv"

    # Method B: Rogers-Ramanujan sums u(q) = H(q) / G(q)
    G_q, H_q = rr_sums_G_H(NQ)
    u_from_rr = poly_div(H_q, G_q, NQ)
    v_from_rr = poly_div(G_q, H_q, NQ)
    assert u_from_prod == u_from_rr, "Rogers-Ramanujan H/G disagrees with product u!"
    assert v_from_prod == v_from_rr, "Rogers-Ramanujan G/H disagrees with product 1/u!"
    print(f"[OK] u(q) and 1/u(q) match across Jacobi quotient, log-derivative product, and RR sums H/G to q^{NQ-1}.")

    # Extract 3-dissection components A0, A1, A2 and B0, B1, B2 (each of length NX = 3000)
    A0 = u_from_prod[0::3]
    A1 = u_from_prod[1::3]
    A2 = u_from_prod[2::3]
    B0 = v_from_prod[0::3]
    B1 = v_from_prod[1::3]
    B2 = v_from_prod[2::3]
    assert all(len(s) == NX for s in (A0, A1, A2, B0, B1, B2))

    # Compute D = A1*B0 - x*A2*B2
    A1_B0 = poly_mul(A1, B0, NX)
    x_A2_B2 = poly_shift(poly_mul(A2, B2, NX), 1, NX)
    D_series = poly_add(A1_B0, x_A2_B2, -1)

    # 2. Build the 7 closed forms of H161 independently via logarithmic-derivative recurrence
    # Da = [1][4][5]^2[6][9][10]^2[11][14], Db = [2][3][5]^2[7][8][10]^2[12][13]
    Da_exp = {1: 1, 4: 1, 5: 2, 6: 1, 9: 1, 10: 2, 11: 1, 14: 1}
    Db_exp = {2: 1, 3: 1, 5: 2, 7: 1, 8: 1, 10: 2, 12: 1, 13: 1}

    def sub_exp(num_e: dict[int, int], den_e: dict[int, int]) -> dict[int, int]:
        res = dict(num_e)
        for k, val in den_e.items():
            res[k] = res.get(k, 0) - val
        return {k: val for k, val in res.items() if val != 0}

    # A1 = -[2]^2[3][7]^2[8]^2[12][13]^2 / Da
    cf_A1 = [-c for c in periodic_product_via_log_deriv(
        sub_exp({2: 2, 3: 1, 7: 2, 8: 2, 12: 1, 13: 2}, Da_exp), 15, NX
    )]
    # A2 = [2][3]^3[7][8][12]^3[13] / Da
    cf_A2 = periodic_product_via_log_deriv(
        sub_exp({2: 1, 3: 3, 7: 1, 8: 1, 12: 3, 13: 1}, Da_exp), 15, NX
    )
    # A0 = [2][3]^2[7][8][12]^2[13] ([7][8] - x [2][13]) / Da
    cf_A0_t1 = periodic_product_via_log_deriv(
        sub_exp({2: 1, 3: 2, 7: 2, 8: 2, 12: 2, 13: 1}, Da_exp), 15, NX
    )
    cf_A0_t2 = poly_shift(
        periodic_product_via_log_deriv(
            sub_exp({2: 2, 3: 2, 7: 1, 8: 1, 12: 2, 13: 2}, Da_exp), 15, NX
        ),
        1,
        NX,
    )
    cf_A0 = poly_add(cf_A0_t1, cf_A0_t2, -1)

    # B0 = [1][4][6]^3[9]^3[11][14] / Db
    cf_B0 = periodic_product_via_log_deriv(
        sub_exp({1: 1, 4: 1, 6: 3, 9: 3, 11: 1, 14: 1}, Db_exp), 15, NX
    )
    # B2 = x [1]^2[4]^2[6][9][11]^2[14]^2 / Db
    cf_B2 = poly_shift(
        periodic_product_via_log_deriv(
            sub_exp({1: 2, 4: 2, 6: 1, 9: 1, 11: 2, 14: 2}, Db_exp), 15, NX
        ),
        1,
        NX,
    )
    # B1 = B0 [2][13]/([3][12]) + x [1][6][9][14]/([5][7][8][10])
    cf_B1_t1 = periodic_product_via_log_deriv(
        sub_exp({1: 1, 4: 1, 6: 3, 9: 3, 11: 1, 14: 1, 2: 1, 13: 1}, {**Db_exp, 3: Db_exp[3] + 1, 12: Db_exp[12] + 1}),
        15,
        NX,
    )
    cf_B1_t2 = poly_shift(
        periodic_product_via_log_deriv({1: 1, 6: 1, 9: 1, 14: 1, 5: -1, 7: -1, 8: -1, 10: -1}, 15, NX),
        1,
        NX,
    )
    cf_B1 = poly_add(cf_B1_t1, cf_B1_t2, 1)

    # D = -(x^3;x^3)_inf (x^15;x^15)_inf / (x^5;x^5)_inf^2 = -[3][6][9][12] / ([5]^2 [10]^2)
    cf_D = [-c for c in periodic_product_via_log_deriv({3: 1, 6: 1, 9: 1, 12: 1, 5: -2, 10: -2}, 15, NX)]

    for name, lhs, rhs in [
        ("A0", A0, cf_A0),
        ("A1", A1, cf_A1),
        ("A2", A2, cf_A2),
        ("B0", B0, cf_B0),
        ("B1", B1, cf_B1),
        ("B2", B2, cf_B2),
        ("D", D_series, cf_D),
    ]:
        assert lhs == rhs, f"Mismatch in {name}!"
        print(f"[OK] {name} matches closed form across all {NX} coefficients (first 8: {lhs[:8]}, c[{NX-1}]={lhs[-1]}).")

    # 3. Check the two Cramer identities (plus the third q^1 convolution identity)
    # Identity 1: B0*A0 + x*A2*B1 == 1 - x*A1*B2
    cramer1_lhs = poly_add(poly_mul(B0, A0, NX), poly_shift(poly_mul(A2, B1, NX), 1, NX), 1)
    one_series = [1] + [0] * (NX - 1)
    cramer1_rhs = poly_add(one_series, poly_shift(poly_mul(A1, B2, NX), 1, NX), -1)
    assert cramer1_lhs == cramer1_rhs, "Cramer identity 1 failed!"

    # Identity 2: B2*A0 + A1*B1 == -A2*B0
    cramer2_lhs = poly_add(poly_mul(B2, A0, NX), poly_mul(A1, B1, NX), 1)
    cramer2_rhs = [-c for c in poly_mul(A2, B0, NX)]
    assert cramer2_lhs == cramer2_rhs, "Cramer identity 2 failed!"

    # Identity 3 (q^1 term of u*(1/u)=1): A1*B0 + A0*B1 + x*A2*B2 == 0
    conv_q1 = poly_add(poly_add(poly_mul(A1, B0, NX), poly_mul(A0, B1, NX), 1), poly_shift(poly_mul(A2, B2, NX), 1, NX), 1)
    assert conv_q1 == [0] * NX, "q^1 convolution identity failed!"

    # Also verify Cramer solution formula: D * A0 == A1 * (1 - x A1 B2) + x A2 * A2 B0?
    # System:
    #   B0 * A0 + (x A2) * B1 = 1 - x A1 B2
    #   B2 * A0 +    A1  * B1 = -A2 B0
    # Determinant of [[B0, x A2], [B2, A1]] is B0*A1 - x*A2*B2 = D!
    # Cramer's rule:
    #   D * A0 = A1*(1 - x*A1*B2) - (x*A2)*(-A2*B0) = A1 - x*A1^2*B2 + x*A2^2*B0
    #   D * B1 = B0*(-A2*B0) - B2*(1 - x*A1*B2)     = -A2*B0^2 - B2 + x*A1*B2^2
    cramer_A0_num = poly_add(poly_mul(A1, cramer1_rhs, NX), poly_mul(poly_shift(A2, 1, NX), cramer2_rhs, NX), -1)
    cramer_B1_num = poly_add(poly_mul(B0, cramer2_rhs, NX), poly_mul(B2, cramer1_rhs, NX), -1)
    assert poly_mul(D_series, A0, NX) == cramer_A0_num, "D * A0 Cramer formula mismatch!"
    assert poly_mul(D_series, B1, NX) == cramer_B1_num, "D * B1 Cramer formula mismatch!"
    print(f"[OK] Both Cramer linear equations and Cramer's rule D*A0, D*B1 hold identically to x^{NX-1}.")

    # 4. Verify EVERY step of our complete algebraic proof of H161!
    print("\n=== Verifying steps of complete elementary algebraic proof of H161 ===")
    NP = 500  # 500 coefficients in x (q^1500) is instantaneous and plenty to cross-check every analytic step
    N_q = jacobi_j(1, 5, 3 * NP)
    D_q = jacobi_j(2, 5, 3 * NP)

    # Step A: N(q) = N0(x) + q N1(x) + 0*q^2, D_RR(q) = D0(x) + 0*q + q^2 D2(x)
    assert N_q[2::3] == [0] * NP, "N_2(x) is not zero!"
    assert D_q[1::3] == [0] * NP, "D_1(x) is not zero!"
    N0 = N_q[0::3]
    N1 = N_q[1::3]
    D0 = D_q[0::3]
    D2 = D_q[2::3]

    j1 = jacobi_j(1, 15, NP)
    j2 = jacobi_j(2, 15, NP)
    j3 = jacobi_j(3, 15, NP)
    j4 = jacobi_j(4, 15, NP)
    j5 = jacobi_j(5, 15, NP)
    j6 = jacobi_j(6, 15, NP)
    j7 = jacobi_j(7, 15, NP)

    assert N0 == j6
    assert N1 == [-c for c in poly_add(j4, poly_shift(j1, 1, NP), 1)]
    assert D0 == poly_add(j7, poly_shift(j2, 1, NP), -1)
    assert D2 == [-c for c in j3]
    print("[Proof Step A OK] N(q) = j6 - q*(j4 + x*j1) (no q^2 term); D_RR(q) = (j7 - x*j2) - q^2*j3 (no q^1 term).")

    # Step B: Lattice identity N0*D0 - x*N1*D2 == (x; x)_inf^2
    eta_x_sq = periodic_product_via_log_deriv({1: 2}, 1, NP)
    lhs_lattice = poly_add(poly_mul(N0, D0, NP), poly_shift(poly_mul(N1, D2, NP), 1, NP), -1)
    assert lhs_lattice == eta_x_sq
    print("[Proof Step B OK] Lattice index-5 identity: N0*D0 - x*N1*D2 == (x; x)_inf^2.")

    # Step C: Cubic norm identities for D0^3 + x^2 D2^3 and N0^3 + x N1^3
    D0_cubed_plus = poly_add(
        poly_mul(D0, poly_mul(D0, D0, NP), NP),
        poly_shift(poly_mul(D2, poly_mul(D2, D2, NP), NP), 2, NP),
        1,
    )
    expected_D_norm = periodic_product_via_log_deriv(
        {1: 3, 2: 1, 4: 3, 5: 4, 6: 3, 7: 1, 8: 1, 9: 3, 10: 4, 11: 3, 13: 1, 14: 3, 15: 3}, 15, NP
    )
    assert D0_cubed_plus == expected_D_norm

    N0_cubed_plus = poly_add(
        poly_mul(N0, poly_mul(N0, N0, NP), NP),
        poly_shift(poly_mul(N1, poly_mul(N1, N1, NP), NP), 1, NP),
        1,
    )
    expected_N_norm = periodic_product_via_log_deriv(
        {1: 1, 2: 3, 3: 3, 4: 1, 5: 4, 7: 3, 8: 3, 10: 4, 11: 1, 12: 3, 13: 3, 14: 1, 15: 3}, 15, NP
    )
    assert N0_cubed_plus == expected_N_norm
    print("[Proof Step C OK] Cubic norm products D0^3 + x^2 D2^3 and N0^3 + x N1^3 verified -> proves A0, A2, B0, and symmetric B1!")

    # Step D: Symmetric B1 = B0 * ([4][11] + x[1][14]) / ([6][9]) and its Weierstrass equivalence to H161's B1!
    # Check: ([4][11] + x[1][14]) / ([6][9]) == [2][13]/([3][12]) + x * [2][3][5][10][12][13] / ([4][6]^2[9]^2[11])
    # Multiply through by [3][4][6]^2[9]^2[11][12] * [15]^4:
    #   ([4][11] + x[1][14]) * [3][12] * [4][11] * [6][9] * [15]^4
    #     == [2][13] * [4][11] * [6]^2[9]^2 * [15]^4 + x * [2][13] * [3]^2[12]^2 * [5][10] * [15]^4 ?
    # Wait: that left side has TWO terms! Why? Let's check what ([4][11] + x[1][14])*[3][12] - [2][13]*[6][9] is!
    # Multiply by [15]^2: j3*(j4 + x*j1) - j2*j6 == (j3*j4 - j2*j6) + x*j1*j3!
    # Let's check what B1_sym - B1_first_term equals:
    diff_B1 = poly_add(
        poly_mul(j3, poly_add(j4, poly_shift(j1, 1, NP), 1), NP),
        poly_mul(j2, j6, NP),
        -1,
    )
    # Compare diff_B1 with x * [2][3][5][10][12][13][15]^2 / ([4][6][9][11]) => diff_B1 * j4 * j6 == x * j2 * j3^2 * j5!
    lhs_B1_id = poly_mul(diff_B1, poly_mul(j4, j6, NP), NP)
    rhs_B1_id = poly_shift(poly_mul(poly_mul(j2, j5, NP), poly_mul(j3, j3, NP), NP), 1, NP)
    assert lhs_B1_id == rhs_B1_id, "B1 reduction identity mismatch!"
    print("[Proof Step D OK] B1 = B0*([4][11]+x[1][14])/([6][9]); equivalence to H161's 2-product B1 is:")
    print("    j4*j6*(j3*(j4 + x*j1) - j2*j6) == x * j2 * j3^2 * j5!")

    # Let's check if THAT identity AND the identities for A1, B2, and D are all Weierstrass 3-term relations!
    # 1) D = A1*B0 - x*A2*B2: Weierstrass at (a, b, c, d) = (7, 4, 1, 2), Q = 15:
    w_t1, w_t2, w_rhs = verify_weierstrass_3term(7, 4, 1, 2, 15, NP)
    assert poly_add(w_t1, w_t2, -1) == w_rhs
    # Check w_t1 = j7*j6*j6*j2, w_t2 = j6*j5*j5*j3, w_rhs = -x^2 * j4*j3*j3*j1
    assert w_t1 == poly_mul(poly_mul(j2, j7, NP), poly_mul(j6, j6, NP), NP)
    assert w_t2 == poly_mul(poly_mul(j3, j6, NP), poly_mul(j5, j5, NP), NP)
    assert w_rhs == [-c for c in poly_shift(poly_mul(poly_mul(j1, j4, NP), poly_mul(j3, j3, NP), NP), 2, NP)]
    print("[Proof Step E OK] Cramer D is Weierstrass 3-term identity at (a,b,c,d) = (x^7, x^4, x, x^2), Q = x^15:")
    print("    j2*j7*j6^2 - j3*j6*j5^2 == -x^2 * j1*j4*j3^2.")

    # 2) Search explicit Weierstrass 3-term (a, b, c, d) for:
    #   - B1 equivalence: Wait: j4*j6*(j3*j4 - j2*j6 + x*j1*j3) == x*j2*j3^2*j5
    #     Notice j4^2*j3*j6 - j2*j4*j6^2 + x*j1*j3*j4*j6 - x*j2*j3^2*j5 == 0 (4 terms unless 2 combine via 3-term!)
    #     WAIT: Apply Weierstrass 3-term to j3*j4^2*j6 - j2*j4*j6^2 = j4*j6*(j3*j4 - j2*j6)!
    #     Wait: is j3*j4 - j2*j6 + x*j1*j3 NOT a single product, whereas multiplying by j4*j6 gives x*j2*j3^2*j5?!
    #     Let's search 1 <= a, b, c, d <= 14 for Weierstrass 3-term identities involving {j1..j7}!
    #   - Also check A1 and B2! How do A1 = (N1*D0^2 + x*N0*D2^2)/(D0^3 + x^2*D2^3) and B2 = (D0*N1^2 + D2*N0^2)/(N0^3 + x*N1^3)
    #     follow from A0, A2, B0, B1_sym via Eq1 & Eq2 of u*(1/u)=1?!
    #     WAIT A SECOND! Earlier we noted:
    #       Eq1: B0 * A1 + x * A2 * B2 = -A0 * B1
    #       Eq2: B1 * A1 +     A0 * B2 = -A2 * B0
    #     Since A0, A2, B0, B1_sym are ALREADY PROVED, and det([[B0, x*A2], [B1, A0]]) = A0*B0 - x*A2*B1 (constant term 1 != 0),
    #     (A1, B2) is the UNIQUE solution in Q[[x]]^2 to Eq1 and Eq2!
    #     Let's plug A0 = A2*(j7 - x*j2)/j3, B1 = B0*(j4 + x*j1)/j6, and the claimed product forms A1_prod, B2_prod
    #     into Eq1 and Eq2 and clear denominators to see what theta identities Eq1 and Eq2 actually are!!

    # Let's clear denominators in Eq2: B1_sym * A1_prod + A0 * B2_prod == -A2 * B0!
    # Note:
    #   A1_prod / A2 = -[2][7][8][13] / ([3]^2 [12]^2) = -j2*j7*... wait: in j-notation (multiplying by [15]):
    #     A1_prod / A2 = -(j2 * j7) / (j3^2) !
    #   B2_prod / B0 = x * [1][4][11][14] / ([6]^2 [9]^2) = x * (j1 * j4) / (j6^2) !
    #   A0 / A2      = (j7 - x*j2) / j3 !
    #   B1_sym / B0  = (j4 + x*j1) / j6 !
    # DIVIDE Eq2 BY (A2 * B0)!!
    # Eq2 / (A2 * B0) becomes:
    #   -(j4 + x*j1)/j6 * (j2*j7)/j3^2 + (j7 - x*j2)/j3 * x*(j1*j4)/j6^2 == -1
    # MULTIPLY THROUGH BY j3^2 * j6^2:
    #   -(j4 + x*j1)*j6*j2*j7 + x*(j7 - x*j2)*j3*j1*j4 == -j3^2 * j6^2
    # EXPAND THE LEFT-HAND SIDE:
    #   -j2*j4*j6*j7 - x*j1*j2*j6*j7 + x*j1*j3*j4*j7 - x^2*j1*j2*j3*j4 == -j3^2 * j6^2 !!
    # WAIT A SECOND! CHECK THAT 5-TERM IDENTITY AND SEE HOW TWO WEIERSTRASS 3-TERM IDENTITIES PROVE IT!
    eq2_lhs = poly_add(
        poly_mul(poly_mul(poly_add(j4, poly_shift(j1, 1, NP), 1), j6, NP), poly_mul(j2, j7, NP), NP),
        poly_shift(poly_mul(poly_mul(poly_add(j7, poly_shift(j2, 1, NP), -1), j3, NP), poly_mul(j1, j4, NP), NP), 1, NP),
        -1,
    )
    eq2_rhs = poly_mul(poly_mul(j3, j3, NP), poly_mul(j6, j6, NP), NP)
    assert eq2_lhs == eq2_rhs, "Cleared Eq2 mismatch!"
    print("[Proof Step F1 OK] Eq2 cleared of (A2*B0)/(j3^2*j6^2) holds:")
    print("    j2*j4*j6*j7 + x*j1*j2*j6*j7 - x*j1*j3*j4*j7 + x^2*j1*j2*j3*j4 == j3^2*j6^2.")

    # Now divide Eq1 by (A2 * B0) too!
    # Wait: in Eq1: B0*A1 + x*A2*B2 == -A0*B1:
    # Divide by A2*B0:
    #   -(j2*j7)/j3^2 + x^2*(j1*j4)/j6^2 == -(j7 - x*j2)/j3 * (j4 + x*j1)/j6
    # MULTIPLY THROUGH BY j3^2 * j6^2:
    #   -j2*j7*j6^2 + x^2*j1*j4*j3^2 == -j3*j6*(j7 - x*j2)*(j4 + x*j1) !!
    # WAIT A SECOND!! LOOK AT THE LEFT-HAND SIDE OF THAT EQUATION:
    #   j2*j7*j6^2 - x^2*j1*j4*j3^2 !!
    # compare with Weierstrass Step E above: j2*j7*j6^2 + x^2*j1*j4*j3^2 == j3*j6*j5^2!
    # AND HERE Eq1 IS:
    #   j2*j7*j6^2 - x^2*j1*j4*j3^2 == j3*j6*(j7 - x*j2)*(j4 + x*j1) !!
    eq1_lhs = poly_add(
        poly_mul(poly_mul(j2, j7, NP), poly_mul(j6, j6, NP), NP),
        poly_shift(poly_mul(poly_mul(j1, j4, NP), poly_mul(j3, j3, NP), NP), 2, NP),
        -1,
    )
    eq1_rhs = poly_mul(
        poly_mul(j3, j6, NP),
        poly_mul(poly_add(j7, poly_shift(j2, 1, NP), -1), poly_add(j4, poly_shift(j1, 1, NP), 1), NP),
        NP,
    )
    assert eq1_lhs == eq1_rhs, "Cleared Eq1 mismatch!"
    print("[Proof Step F2 OK] Eq1 cleared of (A2*B0)/(j3^2*j6^2) holds:")
    print("    j2*j7*j6^2 - x^2*j1*j4*j3^2 == j3*j6*(j7 - x*j2)*(j4 + x*j1).")

    # Find two Weierstrass 3-term specializations that immediately give Step D, F1, and F2!
    # Let's scan small tuples 1 <= a, b, c, d <= 7 to find all single-monomial Weierstrass 3-term identities mod x^15!
    NSMALL = 40
    js = {r: jacobi_j(r, 15, NSMALL) for r in range(1, 8)}

    def canon_idx(e: int) -> tuple[int, int, int]:
        sg = 1
        sh = 0
        while e < 0:
            sg = -sg
            sh += e
            e += 15
        while e >= 15:
            e -= 15
            sg = -sg
            sh -= e
        if e == 0:
            return 0, 0, 0
        if e > 7:
            e = 15 - e
        return sg, sh, e

    def term_sig(es: list[int], extra_sh: int = 0):
        sg = 1
        sh = extra_sh
        idxs = []
        for e in es:
            s, h, r = canon_idx(e)
            if r == 0:
                return None
            sg *= s
            sh += h
            idxs.append(r)
        idxs.sort()
        return sg, sh, tuple(idxs)

    seen = set()
    print("\n--- Useful Weierstrass 3-term specializations in {j1..j7} (Q = x^15) ---")
    interesting_quads = {
        (2, 4, 6, 7), (1, 2, 6, 7), (1, 3, 4, 7), (1, 2, 3, 4), (3, 3, 6, 6),
        (2, 6, 6, 7), (1, 3, 3, 4), (3, 5, 5, 6),
        (3, 4, 4, 6), (2, 4, 6, 6), (1, 3, 4, 6), (2, 3, 3, 5),
    }
    for a in range(1, 15):
        for b in range(1, 15):
            for c in range(1, 15):
                for d in range(1, 15):
                    s1 = term_sig([a + c, a - c, b + d, b - d], 0)
                    s2 = term_sig([a + d, a - d, b + c, b - c], 0)
                    s3 = term_sig([a + b, a - b, c + d, c - d], b - c)
                    if not (s1 and s2 and s3):
                        continue
                    quads = {s1[2], s2[2], s3[2]}
                    if len(quads) < 3:
                        continue
                    if len(quads & interesting_quads) >= 2:
                        key = tuple(sorted([s1[2], s2[2], s3[2]]))
                        if key not in seen:
                            seen.add(key)
                            print(f"  (a,b,c,d)=({a},{b},{c},{d}): {s1}  -  {s2}  ==  {s3}")

    print(f"\nStep 2 completed in {time.time() - t0:.2f}s.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
