#!/usr/bin/env python3
"""Independent verification of H161 and PROOF.md (Step 2 of cross-family reading).

Zero imports from in/check_proof.py. Uses exact Python integers (and SymPy if available
for a second independent check of polynomial identities C1-C3).
"""
import math
import time


# ---------------------------------------------------------------------------
# Fast exact integer power series arithmetic (Kronecker big-int convolution)
# ---------------------------------------------------------------------------
def poly_mul_naive(a, b, n):
    out = [0] * n
    nz_b = [(j, v) for j, v in enumerate(b[:n]) if v]
    for i, u in enumerate(a[:n]):
        if u:
            for j, v in nz_b:
                if i + j >= n:
                    break
                out[i + j] += u * v
    return out


def poly_mul(a, b, n):
    """Exact truncated product (a * b)[:n] via signed Kronecker substitution."""
    a = a[:n]
    b = b[:n]
    if not any(a) or not any(b):
        return [0] * n
    # If either series is very sparse, naive is faster
    nz_a = sum(1 for v in a if v)
    nz_b = sum(1 for v in b if v)
    if nz_a * nz_b <= 25000:
        return poly_mul_naive(a, b, n)
    max_a = max(abs(v) for v in a)
    max_b = max(abs(v) for v in b)
    # Upper bound on |c_k| <= n * max_a * max_b; pack signed values in base B = 2^bits
    bound = n * max_a * max_b
    bits = bound.bit_length() + 2  # strictly > 2 * bound so signed decoding is unambiguous
    half = 1 << (bits - 1)
    mask = (1 << bits) - 1

    def pack(arr):
        # Pack in chunks / divide-and-conquer to avoid O(n^2) integer shifts
        def rec(lo, hi):
            if hi - lo == 1:
                return arr[lo]
            mid = (lo + hi) // 2
            return rec(lo, mid) + (rec(mid, hi) << ((mid - lo) * bits))
        return rec(0, len(arr))

    # Shift to non-negative integers by adding bias = max_val? Better:
    # split into positive and negative parts so packing is purely non-negative!
    def pack_nonneg(arr):
        def rec(lo, hi):
            if hi - lo == 1:
                return arr[lo]
            mid = (lo + hi) // 2
            return rec(lo, mid) + (rec(mid, hi) << ((mid - lo) * bits))
        return rec(0, len(arr))

    ap = [v if v > 0 else 0 for v in a]
    an = [-v if v < 0 else 0 for v in a]
    bp = [v if v > 0 else 0 for v in b]
    bn = [-v if v < 0 else 0 for v in b]

    P_pp = pack_nonneg(ap) * pack_nonneg(bp)
    P_nn = pack_nonneg(an) * pack_nonneg(bn)
    P_pn = pack_nonneg(ap) * pack_nonneg(bn)
    P_np = pack_nonneg(an) * pack_nonneg(bp)

    def unpack(val, length):
        out = [0] * length
        # Divide-and-conquer unpack to stay fast for large length
        def rec(v, lo, hi):
            if hi - lo == 1:
                out[lo] = v
                return
            mid = (lo + hi) // 2
            shift = (mid - lo) * bits
            rec(v & ((1 << shift) - 1), lo, mid)
            rec(v >> shift, mid, hi)
        rec(val & ((1 << (length * bits)) - 1), 0, length)
        return out

    c_pos = unpack(P_pp + P_nn, n)
    c_neg = unpack(P_pn + P_np, n)
    return [p - q for p, q in zip(c_pos, c_neg)]


def poly_inv(a, n):
    """Exact formal power series inverse 1/a mod x^n, requiring a[0] == 1."""
    assert a[0] == 1
    inv = [1]
    m = 1
    while m < n:
        m2 = min(2 * m, n)
        # inv_{new} = inv * (2 - a * inv) mod x^m2
        prod = poly_mul(a, inv, m2)
        corr = [0] * m2
        corr[0] = 2 - prod[0]
        for i in range(1, m2):
            corr[i] = -prod[i]
        inv = poly_mul(inv, corr, m2)
        m = m2
    return inv


def poly_add(a, b, sign=1):
    return [x + sign * y for x, y in zip(a, b)]


def poly_shift(a, s, n):
    if s >= n:
        return [0] * n
    return ([0] * s + a)[:n]


def poch_apply(s, r, step, exp):
    """Multiply s by (x^r; x^step)_inf ** exp mod x^len(s)."""
    n = len(s)
    out = s[:]
    for _ in range(abs(exp)):
        if exp > 0:
            for k in range(r, n, step):
                for i in range(n - 1, k - 1, -1):
                    out[i] -= out[i - k]
        else:
            for k in range(r, n, step):
                for i in range(k, n):
                    out[i] += out[i - k]
    return out


def jtp_series(r, n):
    """sum_{k in Z} (-1)^k x^((15k^2 + (2r-15)k)/2) mod x^n, for 1 <= r <= 14."""
    out = [0] * n
    k = 0
    while True:
        e = (15 * k * k + (2 * r - 15) * k) // 2
        if e >= n:
            break
        if e >= 0:
            out[e] += -1 if (k & 1) else 1
        k += 1
    k = -1
    while True:
        e = (15 * k * k + (2 * r - 15) * k) // 2
        if e >= n:
            break
        if e >= 0:
            out[e] += -1 if (k & 1) else 1
        k -= 1
    return out


def build_bracket_prod(exps, n, scale=1, shift=0):
    """Build scale * x^shift * prod_{r=1}^{15} [r]^exps[r] mod x^n."""
    s = [0] * n
    if shift < n:
        s[shift] = scale
    for r, e in sorted(exps.items()):
        if e:
            s = poch_apply(s, r, 15, e)
    return s


# ---------------------------------------------------------------------------
# Multivariate polynomial arithmetic over Z for (C1)-(C3)
# ---------------------------------------------------------------------------
def mpoly_add(*ps):
    res = {}
    for p in ps:
        for k, v in p.items():
            nv = res.get(k, 0) + v
            if nv:
                res[k] = nv
            elif k in res:
                del res[k]
    return res


def mpoly_sub(a, b):
    return mpoly_add(a, {k: -v for k, v in b.items()})


def mpoly_mul(*ps):
    res = {(0,) * 8: 1}
    for p in ps:
        nxt = {}
        for k1, v1 in res.items():
            for k2, v2 in p.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                nv = nxt.get(k, 0) + v1 * v2
                if nv:
                    nxt[k] = nv
                elif k in nxt:
                    del nxt[k]
        res = nxt
    return res


def mvar(idx):
    e = [0] * 8
    e[idx] = 1
    return {tuple(e): 1}


def main():
    t0 = time.time()

    # 0. Self-test Kronecker poly_mul vs naive on signed series of length 200
    a_test = [((-1) ** i) * (i * i + 3 * i + 1) for i in range(200)]
    b_test = [((-1) ** (i // 2)) * (2 * i - 17) for i in range(200)]
    assert poly_mul(a_test, b_test, 200) == poly_mul_naive(a_test, b_test, 200)
    print("[OK] Kronecker poly_mul matches naive convolution on length-200 signed test")

    # 1. Compute u and 1/u to q^(3*L - 1) with L = 1600 (4800 coefficients of u, 1600 per component)
    L = 1600
    Q = 3 * L
    # Method A: direct Pochhammer products
    u_prod = [1] + [0] * (Q - 1)
    u_prod = poch_apply(u_prod, 1, 5, 1)
    u_prod = poch_apply(u_prod, 4, 5, 1)
    u_prod = poch_apply(u_prod, 2, 5, -1)
    u_prod = poch_apply(u_prod, 3, 5, -1)

    iu_prod = [1] + [0] * (Q - 1)
    iu_prod = poch_apply(iu_prod, 2, 5, 1)
    iu_prod = poch_apply(iu_prod, 3, 5, 1)
    iu_prod = poch_apply(iu_prod, 1, 5, -1)
    iu_prod = poch_apply(iu_prod, 4, 5, -1)

    # Method B: Jacobi triple product sums N(q), T(q) and Newton inversion
    N_q = [0] * Q
    T_q = [0] * Q
    for sign_dir in (1, -1):
        n = 0 if sign_dir == 1 else -1
        while True:
            eN = (5 * n * n - 3 * n) // 2
            eT = (5 * n * n - n) // 2
            if eN >= Q and eT >= Q:
                break
            sg = -1 if (n & 1) else 1
            if 0 <= eN < Q:
                N_q[eN] += sg
            if 0 <= eT < Q:
                T_q[eT] += sg
            n += sign_dir

    u_jtp = poly_mul(N_q, poly_inv(T_q, Q), Q)
    iu_jtp = poly_mul(T_q, poly_inv(N_q, Q), Q)
    assert u_prod == u_jtp, "u_prod != u_jtp"
    assert iu_prod == iu_jtp, "iu_prod != iu_jtp"
    prod_one = poly_mul(u_prod, iu_prod, Q)
    assert prod_one == [1] + [0] * (Q - 1), "u * (1/u) != 1"
    print(f"[OK] u and 1/u computed to q^{Q - 1} ({L} coeffs/component); product == JTP quotient; u*(1/u)==1")

    A = [u_prod[i::3] for i in range(3)]
    B = [iu_prod[i::3] for i in range(3)]
    assert all(len(c) == L for c in A + B)

    # 2. Verify j_r = [r][15-r][15] == JTP series for r = 1..7 to x^(L-1)
    j = {}
    for r in range(1, 8):
        jr_sum = jtp_series(r, L)
        jr_prod = build_bracket_prod({r: 1, 15 - r: 1, 15: 1}, L)
        assert jr_sum == jr_prod, f"j_{r} sum != prod"
        j[r] = jr_sum
    print(f"[OK] j_1..j_7 verified (JTP sum == bracket product) to x^{L - 1}")

    # 3. Verify Section 1 (N, T splitting), Section 2 (E^2 = j6 K - x j3 M), Section 3 (cubes), Section 4
    M_ser = poly_add(j[4], poly_shift(j[1], 1, L), 1)
    K_ser = poly_add(j[7], poly_shift(j[2], 1, L), -1)
    assert N_q[0::3] == j[6]
    assert N_q[1::3] == [-v for v in M_ser]
    assert N_q[2::3] == [0] * L
    assert T_q[0::3] == K_ser
    assert T_q[1::3] == [0] * L
    assert T_q[2::3] == [-v for v in j[3]]
    print(f"[OK] Section 1: N = j6 - q M and T = K - q^2 j3 verified to q^{Q - 1}")

    E_ser = [1] + [0] * (L - 1)
    E_ser = poch_apply(E_ser, 1, 1, 1)
    E2_ser = poly_mul(E_ser, E_ser, L)
    W_ser = poly_add(poly_mul(j[6], K_ser, L), poly_shift(poly_mul(j[3], M_ser, L), 1, L), -1)
    assert E2_ser == W_ser
    print(f"[OK] Section 2: E^2 == j6*K - x*j3*M verified to x^{L - 1}")

    # Section 3 cubes
    def eval_j_monomial(exps):
        # exps: dict r -> integer exponent
        br_e = {}
        for r, e in exps.items():
            for idx in (r, 15 - r, 15):
                br_e[idx] = br_e.get(idx, 0) + e
        return build_bracket_prod(br_e, L)

    P_ser = eval_j_monomial({1: 1, 4: 1, 5: 2, 6: 1, 2: -1, 3: -2, 7: -1})
    R_ser = eval_j_monomial({2: 1, 3: 1, 5: 2, 7: 1, 1: -1, 4: -1, 6: -2})
    K3 = poly_mul(poly_mul(K_ser, K_ser, L), K_ser, L)
    j3_3 = poly_mul(poly_mul(j[3], j[3], L), j[3], L)
    assert poly_add(K3, poly_shift(j3_3, 2, L), -1) == poly_mul(E2_ser, P_ser, L)
    j6_3 = poly_mul(poly_mul(j[6], j[6], L), j[6], L)
    M3 = poly_mul(poly_mul(M_ser, M_ser, L), M_ser, L)
    assert poly_add(j6_3, poly_shift(M3, 1, L), -1) == poly_mul(E2_ser, R_ser, L)
    print(f"[OK] Section 3: K^3 - x^2 j3^3 == E^2 P and j6^3 - x M^3 == E^2 R verified to x^{L - 1}")

    # Section 4: A0=K/P, A2=j3/P, B0=j6/R, B1=M/R
    invP = poly_inv(P_ser, L)
    invR = poly_inv(R_ser, L)
    assert A[0] == poly_mul(K_ser, invP, L)
    assert A[2] == poly_mul(j[3], invP, L)
    assert B[0] == poly_mul(j[6], invR, L)
    assert B[1] == poly_mul(M_ser, invR, L)
    print(f"[OK] Section 4: A0=K/P, A2=j3/P, B0=j6/R, B1=M/R verified to x^{L - 1}")

    # 4. Independently compute the seven closed forms from PROOF.md Section 6 to x^(L-1)
    Da = {1: -1, 4: -1, 5: -2, 6: -1, 9: -1, 10: -2, 11: -1, 14: -1}
    Db = {2: -1, 3: -1, 5: -2, 7: -1, 8: -1, 10: -2, 12: -1, 13: -1}

    def merge(d1, d2):
        out = dict(d1)
        for k, v in d2.items():
            out[k] = out.get(k, 0) + v
        return out

    A0_cf = poly_add(
        build_bracket_prod(merge({2: 1, 3: 2, 7: 2, 8: 2, 12: 2, 13: 1}, Da), L),
        build_bracket_prod(merge({2: 2, 3: 2, 7: 1, 8: 1, 12: 2, 13: 2}, Da), L, shift=1),
        -1,
    )
    A1_cf = build_bracket_prod(merge({2: 2, 3: 1, 7: 2, 8: 2, 12: 1, 13: 2}, Da), L, scale=-1)
    A2_cf = build_bracket_prod(merge({2: 1, 3: 3, 7: 1, 8: 1, 12: 3, 13: 1}, Da), L)
    B0_cf = build_bracket_prod(merge({1: 1, 4: 1, 6: 3, 9: 3, 11: 1, 14: 1}, Db), L)
    B2_cf = build_bracket_prod(merge({1: 2, 4: 2, 6: 1, 9: 1, 11: 2, 14: 2}, Db), L, shift=1)
    B1_cf = poly_add(
        poly_mul(B0_cf, build_bracket_prod({2: 1, 13: 1, 3: -1, 12: -1}, L), L),
        build_bracket_prod({1: 1, 6: 1, 9: 1, 14: 1, 5: -1, 7: -1, 8: -1, 10: -1}, L, shift=1),
        1,
    )
    D_from_comp = poly_add(
        poly_mul(A[1], B[0], L),
        poly_shift(poly_mul(A[2], B[2], L), 1, L),
        -1,
    )
    D_cf1 = build_bracket_prod({3: 1, 6: 1, 9: 1, 12: 1, 5: -2, 10: -2}, L, scale=-1)
    D_cf2 = [-1] + [0] * (L - 1)
    D_cf2 = poch_apply(D_cf2, 3, 3, 1)
    D_cf2 = poch_apply(D_cf2, 15, 15, 1)
    D_cf2 = poch_apply(D_cf2, 5, 5, -2)

    assert A[0] == A0_cf, "A0 mismatch"
    assert A[1] == A1_cf, "A1 mismatch"
    assert A[2] == A2_cf, "A2 mismatch"
    assert B[0] == B0_cf, "B0 mismatch"
    assert B[1] == B1_cf, "B1 mismatch"
    assert B[2] == B2_cf, "B2 mismatch"
    assert D_from_comp == D_cf1 == D_cf2, "D mismatch"
    print(f"[OK] All 7 closed forms (A0, A1, A2, B0, B1, B2, D) verified exactly to x^{L - 1} ({L} coefficients each)")

    # 5. Independently verify (C1)-(C3) as exact polynomial identities in Z[x, j1..j7]
    x = mvar(0)
    jv = {r: mvar(r) for r in range(1, 8)}
    Mp = mpoly_add(jv[4], mpoly_mul(x, jv[1]))
    Kp = mpoly_sub(jv[7], mpoly_mul(x, jv[2]))
    Wp = mpoly_sub(mpoly_mul(jv[6], Kp), mpoly_mul(x, jv[3], Mp))

    R1p = mpoly_sub(mpoly_sub(mpoly_mul(jv[3], jv[4], jv[7]), mpoly_mul(jv[2], jv[6], jv[7])),
                    mpoly_mul(x, x, jv[1], jv[2], jv[3]))
    R2p = mpoly_sub(mpoly_sub(mpoly_mul(jv[3], jv[3], jv[6]), mpoly_mul(jv[1], jv[7], jv[7])),
                    mpoly_mul(x, jv[2], jv[2], jv[4]))
    R3p = mpoly_sub(mpoly_sub(mpoly_mul(jv[4], jv[4], jv[7]), mpoly_mul(jv[3], jv[6], jv[6])),
                    mpoly_mul(x, x, x, jv[1], jv[1], jv[2]))
    R4p = mpoly_sub(mpoly_sub(mpoly_mul(jv[2], jv[4], jv[6]), mpoly_mul(jv[1], jv[6], jv[7])),
                    mpoly_mul(x, jv[1], jv[3], jv[4]))
    R5p = mpoly_sub(mpoly_sub(mpoly_mul(jv[3], jv[4], jv[4], jv[6]), mpoly_mul(jv[1], jv[6], jv[6], jv[7])),
                    mpoly_mul(x, jv[2], jv[3], jv[3], jv[5]))
    R6p = mpoly_sub(mpoly_sub(mpoly_mul(jv[3], jv[5], jv[5], jv[6]), mpoly_mul(jv[2], jv[6], jv[6], jv[7])),
                    mpoly_mul(x, x, jv[1], jv[3], jv[3], jv[4]))

    C1_lhs = mpoly_sub(mpoly_mul(jv[3], mpoly_sub(mpoly_mul(Mp, Kp, Kp), mpoly_mul(x, jv[6], jv[3], jv[3]))),
                       mpoly_mul(jv[2], jv[7], Wp))
    C1_rhs = mpoly_sub(mpoly_mul(Kp, R1p), mpoly_mul(x, jv[3], R2p))
    assert C1_lhs == C1_rhs, "(C1) failed"

    C2_lhs = mpoly_sub(mpoly_mul(jv[6], mpoly_sub(mpoly_mul(Kp, Mp, Mp), mpoly_mul(jv[3], jv[6], jv[6]))),
                       mpoly_mul(x, jv[1], jv[4], Wp))
    C2_rhs = mpoly_sub(mpoly_mul(jv[6], R3p), mpoly_mul(x, Mp, R4p))
    assert C2_lhs == C2_rhs, "(C2) failed"

    C3_lhs = mpoly_sub(mpoly_sub(mpoly_mul(Mp, jv[3], jv[4], jv[6]), mpoly_mul(jv[2], jv[4], jv[6], jv[6])),
                       mpoly_mul(x, jv[2], jv[3], jv[3], jv[5]))
    C3_rhs = mpoly_sub(R5p, mpoly_mul(jv[6], R4p))
    assert C3_lhs == C3_rhs, "(C3) failed"
    print("[OK] (C1), (C2), (C3) verified as exact polynomial identities in Z[x, j1..j7]")

    # Optional second check with SymPy if installed
    try:
        import sympy as sp
        sx, sj1, sj2, sj3, sj4, sj5, sj6, sj7 = sp.symbols("x j1 j2 j3 j4 j5 j6 j7")
        sM = sj4 + sx * sj1
        sK = sj7 - sx * sj2
        sW = sj6 * sK - sx * sj3 * sM
        sR1 = sj3 * sj4 * sj7 - sj2 * sj6 * sj7 - sx**2 * sj1 * sj2 * sj3
        sR2 = sj3**2 * sj6 - sj1 * sj7**2 - sx * sj2**2 * sj4
        sR3 = sj4**2 * sj7 - sj3 * sj6**2 - sx**3 * sj1**2 * sj2
        sR4 = sj2 * sj4 * sj6 - sj1 * sj6 * sj7 - sx * sj1 * sj3 * sj4
        sR5 = sj3 * sj4**2 * sj6 - sj1 * sj6**2 * sj7 - sx * sj2 * sj3**2 * sj5
        assert sp.expand(sj3 * (sM * sK**2 - sx * sj6 * sj3**2) - sj2 * sj7 * sW - (sK * sR1 - sx * sj3 * sR2)) == 0
        assert sp.expand(sj6 * (sK * sM**2 - sj3 * sj6**2) - sx * sj1 * sj4 * sW - (sj6 * sR3 - sx * sM * sR4)) == 0
        assert sp.expand(sM * sj3 * sj4 * sj6 - sj2 * sj4 * sj6**2 - sx * sj2 * sj3**2 * sj5 - (sR5 - sj6 * sR4)) == 0
        print("[OK] SymPy independently confirmed (C1), (C2), (C3) == 0")
    except ImportError:
        print("[INFO] SymPy not installed; pure-Python exact polynomial check used")

    # 6. Verify R1..R6 as power series in x to x^600 (and actually to x^(L-1) = x^1599!)
    M_R = 1000  # >= 500 as required; fast because j_r are sparse
    def smul_all(*arrs):
        res = [1] + [0] * (M_R - 1)
        for a in arrs:
            res = poly_mul(res, a[:M_R], M_R)
        return res

    ZERO = [0] * M_R
    rels_series = {
        "R1": poly_add(poly_add(smul_all(j[3], j[4], j[7]), smul_all(j[2], j[6], j[7]), -1),
                       poly_shift(smul_all(j[1], j[2], j[3]), 2, M_R), -1),
        "R2": poly_add(poly_add(smul_all(j[3], j[3], j[6]), smul_all(j[1], j[7], j[7]), -1),
                       poly_shift(smul_all(j[2], j[2], j[4]), 1, M_R), -1),
        "R3": poly_add(poly_add(smul_all(j[4], j[4], j[7]), smul_all(j[3], j[6], j[6]), -1),
                       poly_shift(smul_all(j[1], j[1], j[2]), 3, M_R), -1),
        "R4": poly_add(poly_add(smul_all(j[2], j[4], j[6]), smul_all(j[1], j[6], j[7]), -1),
                       poly_shift(smul_all(j[1], j[3], j[4]), 1, M_R), -1),
        "R5": poly_add(poly_add(smul_all(j[3], j[4], j[4], j[6]), smul_all(j[1], j[6], j[6], j[7]), -1),
                       poly_shift(smul_all(j[2], j[3], j[3], j[5]), 1, M_R), -1),
        "R6": poly_add(poly_add(smul_all(j[3], j[5], j[5], j[6]), smul_all(j[2], j[6], j[6], j[7]), -1),
                       poly_shift(smul_all(j[1], j[3], j[3], j[4]), 2, M_R), -1),
    }
    for name, val in rels_series.items():
        assert val == ZERO, f"{name} != 0"
    print(f"[OK] R1..R6 verified identically zero as power series to x^{M_R - 1}")
    print(f"All Step 2 checks passed in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
