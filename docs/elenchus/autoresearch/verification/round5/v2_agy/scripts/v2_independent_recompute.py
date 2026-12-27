#!/usr/bin/env python3
"""Independent V2 exact recomputation for H76, H62, H65, H71, H61.

Rules enforced:
- Written from scratch by V2; imports NO repository code (`round5_lib.py` not touched).
- Uses ONLY Python integers and `fractions.Fraction` (no floating-point arithmetic anywhere).
- Exits non-zero immediately if any mathematical check or negative control fails.
"""
from __future__ import annotations

import sys
from fractions import Fraction


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def require(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


# ==============================================================================
# 1. H76: Brute-force Loeschian square sums up to N = 10^4
# ==============================================================================
def check_h76() -> None:
    N = 10_000
    # Generate all Loeschian numbers m = a^2 + a*b + b^2 <= 100 (since m^2 <= 10^4 => m <= 100)
    # Check both integer (a, b in [-120, 120]) and non-negative (a, b >= 0) give identical set <= 100.
    loesch_int: set[int] = set()
    for a in range(-120, 121):
        for b in range(-120, 121):
            val = a * a + a * b + b * b
            if 0 <= val <= 100:
                loesch_int.add(val)
    loesch_nat: set[int] = set()
    for a in range(0, 101):
        for b in range(0, 101):
            val = a * a + a * b + b * b
            if val <= 100:
                loesch_nat.add(val)
    require(loesch_int == loesch_nat, "H76: integer vs natural Loeschian sets differ")
    require(
        sorted(x for x in loesch_nat if x <= 11) == [0, 1, 3, 4, 7, 9],
        "H76: Loeschian numbers <= 11 mismatch",
    )

    # Squares of Loeschian numbers <= N
    sq_list = sorted(x * x for x in loesch_nat if x * x <= N)

    # Compute exact minimum k >= 1 such that n is a sum of k squares of Loeschian numbers, for 1 <= n <= N.
    # Use integer bitmask layers: bit n is 1 iff n is representable with k terms (including 0^2).
    mask_all = (1 << (N + 1)) - 1
    reachable = 1  # {0} with 0 terms
    min_terms = [0] + [999] * N
    layers = [reachable]
    for k in range(1, 10):
        nxt = 0
        for s in sq_list:
            nxt |= (reachable << s) & mask_all
        newly = nxt & ~reachable
        # Record min_terms = k for newly reached n
        tmp = newly
        while tmp:
            lowbit = tmp & -tmp
            n = lowbit.bit_length() - 1
            min_terms[n] = k
            tmp ^= lowbit
        reachable = nxt
        layers.append(reachable)

    def in_three_families(n: int) -> bool:
        m = n
        while m % 16 == 0:
            m //= 16
        return (m % 16 == 8) or (m == 121) or (m == 137)

    # Verify full characterization on 1 <= n <= 10^4
    fam_count = 0
    for n in range(1, N + 1):
        w = min_terms[n]
        if n == 137:
            require(w == 9, f"H76: expected w(137)=9, got {w}")
        else:
            require(w <= 8, f"H76: expected w({n})<=8, got {w}")
        in_fam = in_three_families(n)
        if in_fam:
            fam_count += 1
        require((w >= 8) == in_fam, f"H76: family mismatch at n={n}: w={w}, in_fam={in_fam}")

    # Verify descent 16*n in S_k <=> n in S_k for all k <= 7 and 1 <= 16*n <= 10^4
    for k in range(1, 8):
        lay = layers[k]
        for n in range(1, N // 16 + 1):
            in_n = bool((lay >> n) & 1)
            in_16n = bool((lay >> (16 * n)) & 1)
            require(in_n == in_16n, f"H76: descent failed at k={k}, n={n}")

    # Verify descent FAILS at k = 8, n = 137 (137 not in S_8, 2192 = 16*137 in S_8)
    require(not bool((layers[8] >> 137) & 1), "H76: 137 should not be in S_8")
    require(bool((layers[8] >> 2192) & 1), "H76: 2192 should be in S_8")

    # Verify explicit witnesses in H76.lean / deep/H76.md
    require(7 * (4**2) + 3**2 == 121, "H76: 121 witness")
    require(9**2 + 7**2 + 7 * (1**2) == 137, "H76: 137 witness")
    require(43 in loesch_nat and 13 in loesch_nat, "H76: 43 or 13 not Loeschian")
    require(43**2 + 13**2 + 9**2 + 9**2 + 3**2 + 3 * (1**2) == 2192, "H76: 2192 witness")

    print(
        f"[H76 PASS] Exact brute-force verified for all 1..{N}: "
        f"w(137)=9, w(n)<=8 for all n!=137, w(n)>=8 iff n in 3 families ({fam_count} members <= {N}), "
        f"descent 16n<->n holds for k<=7 and fails at (k=8, n=137)."
    )


# ==============================================================================
# 2. H62: Exact power-series identities in Z[[x]] up to x^120 (n <= 60)
# ==============================================================================
def ps_add(a: list[int], b: list[int], c1: int = 1, c2: int = 1) -> list[int]:
    return [c1 * x + c2 * y for x, y in zip(a, b)]


def ps_mul(a: list[int], b: list[int], deg: int) -> list[int]:
    out = [0] * (deg + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j in range(0, deg + 1 - i):
            out[i + j] += ai * b[j]
    return out


def ps_pow(a: list[int], k: int, deg: int) -> list[int]:
    res = [1] + [0] * deg
    base = a[:]
    e = k
    while e > 0:
        if e & 1:
            res = ps_mul(res, base, deg)
        e >>= 1
        if e:
            base = ps_mul(base, base, deg)
    return res


def ps_inv_unit1(a: list[int], deg: int) -> list[int]:
    require(a[0] == 1, "ps_inv_unit1 requires constant term 1")
    inv = [0] * (deg + 1)
    inv[0] = 1
    for n in range(1, deg + 1):
        s = 0
        for i in range(1, n + 1):
            s += a[i] * inv[n - i]
        inv[n] = -s
    return inv


def ps_V(a: list[int], deg: int) -> list[int]:
    out = [0] * (deg + 1)
    for m in range(0, deg // 2 + 1):
        out[2 * m] = a[m]
    return out


def check_h62() -> None:
    N = 60
    DEG = 2 * N  # 120

    def sigma_series(power: int) -> list[int]:
        s = [0] * (DEG + 1)
        for d in range(1, DEG + 1):
            dp = d**power
            for m in range(d, DEG + 1, d):
                s[m] += dp
        return s

    sig1 = sigma_series(1)
    sig3 = sigma_series(3)
    sig5 = sigma_series(5)

    P = [1] + [-24 * sig1[n] for n in range(1, DEG + 1)]
    Q = [1] + [240 * sig3[n] for n in range(1, DEG + 1)]
    R = [1] + [-504 * sig5[n] for n in range(1, DEG + 1)]

    # Build phi both from odd Lambert sum and from 2 P(x^2) - P(x) and verify equality
    phi_odd = [1] + [0] * DEG
    for k in range(1, DEG + 1, 2):
        for m in range(k, DEG + 1, k):
            phi_odd[m] += 24 * k
    phi_P = ps_add(ps_V(P, DEG), P, 2, -1)
    require(phi_odd == phi_P, "H62: phi odd-divisor definition != 2 P(x^2) - P(x)")

    # Three level-2 relations
    Q2 = ps_V(Q, DEG)
    R2 = ps_V(R, DEG)
    phi2 = ps_mul(phi_odd, phi_odd, DEG)
    phi3 = ps_mul(phi2, phi_odd, DEG)
    require(R == ps_add(phi3, ps_mul(Q, phi_odd, DEG), 4, -3), "H62: relation (A) failed")
    require([4 * x for x in Q2] == ps_add(phi2, Q, 5, -1), "H62: relation (C) failed")
    require([2 * x for x in R2] == ps_add(ps_mul(Q2, phi_odd, DEG), phi3, 3, -1), "H62: relation (B) failed")

    # Verify b_2 arithmetic stated in deep/H62.md line 37: 1800 - 792 - 1008 = 0
    require(phi3[2] == 1800, f"H62: expected [x^2](phi^3)=1800, got {phi3[2]}")
    require(3 * ps_mul(Q2, phi_odd, DEG)[2] == 792, "H62: expected 3*[x^2](Q(x^2)*phi)=792")
    require(2 * R2[2] == -1008, f"H62: expected 2*[x^2](R(x^2))=-1008, got {2 * R2[2]}")

    invPhi = ps_inv_unit1(phi_odd, DEG)
    invR = ps_inv_unit1(R, DEG)
    Q_over_R = ps_mul(Q, invR, DEG)
    invPhi_sq = ps_mul(invPhi, invPhi, DEG)
    Q2_over_R2 = ps_mul(Q_over_R, Q_over_R, DEG)

    # Check (i) and (ii) for all 0 <= n <= 60
    for n in range(0, N + 1):
        lhs_i = 3 * Q_over_R[n] + invPhi[n]
        rhs_i = 4 * invPhi[2 * n]
        require(lhs_i == rhs_i, f"H62 (i) failed at n={n}: {lhs_i} != {rhs_i}")

        lhs_ii = 9 * Q2_over_R2[n]
        rhs_ii = invPhi_sq[n] + 8 * invPhi_sq[2 * n]
        require(lhs_ii == rhs_ii, f"H62 (ii) failed at n={n}: {lhs_ii} != {rhs_ii}")

    # Negative control: 4 -> 2 in (i) fails at n = 0
    require(3 * Q_over_R[0] + invPhi[0] != 2 * invPhi[0], "H62: negative control should fail")

    # Recurrence G_k and closed forms G_3..G_6, plus trace identity for k = 0..6, n <= 60
    R_sq = ps_mul(R, R, DEG)
    G: list[list[int]] = [
        [3] + [0] * DEG,
        [3 * x for x in Q],
        [9 * x for x in ps_mul(Q, Q, DEG)],
    ]
    for k in range(0, 4):
        gk3 = ps_add(ps_mul([3 * x for x in Q], G[k + 2], DEG), ps_mul([4 * x for x in R_sq], G[k], DEG), 1, -1)
        G.append(gk3)

    require(G[3] == ps_add(ps_pow(Q, 3, DEG), R_sq, 27, -12), "H62: G_3 closed form mismatch")
    require(G[4] == ps_add(ps_pow(Q, 4, DEG), ps_mul(Q, R_sq, DEG), 81, -48), "H62: G_4 closed form mismatch")
    require(G[5] == ps_add(ps_pow(Q, 5, DEG), ps_mul(ps_pow(Q, 2, DEG), R_sq, DEG), 243, -180), "H62: G_5 mismatch")
    g6_cf = ps_add(
        ps_add(ps_pow(Q, 6, DEG), ps_mul(ps_pow(Q, 3, DEG), R_sq, DEG), 729, -648),
        ps_pow(R, 4, DEG),
        1,
        48,
    )
    require(G[6] == g6_cf, "H62: G_6 closed form mismatch")

    for k in range(0, 7):
        invPhi_k = ps_pow(invPhi, k, DEG)
        rhs_series = ps_mul(G[k], ps_pow(invR, k, DEG), DEG)
        for n in range(0, N + 1):
            lhs = ((-1) ** k) * invPhi_k[n] + (2 ** (k + 1)) * invPhi_k[2 * n]
            require(lhs == rhs_series[n], f"H62 trace failed at k={k}, n={n}")

    print(
        f"[H62 PASS] Identities (i), (ii), trace k=0..6 verified for all n=0..{N}; "
        f"relations (A),(B),(C) and G_3..G_6 verified to x^{DEG}."
    )


# ==============================================================================
# 3. H65: Exact norm & trace computation in Q(sqrt(5))(c) and Q(sqrt(5))(t)
# ==============================================================================
class CubicField:
    """Exact arithmetic in L = Q(r) where r^3 = m (irreducible over Q for m in {2, 10})."""

    def __init__(self, m: int) -> None:
        self.m = m

    def zero(self) -> tuple[Fraction, Fraction, Fraction]:
        return (Fraction(0), Fraction(0), Fraction(0))

    def const(self, q: int | Fraction) -> tuple[Fraction, Fraction, Fraction]:
        return (Fraction(q), Fraction(0), Fraction(0))

    def gen(self) -> tuple[Fraction, Fraction, Fraction]:
        return (Fraction(0), Fraction(1), Fraction(0))

    def add(self, a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, Fraction, Fraction]:
        return (a[0] + b[0], a[1] + b[1], a[2] + b[2])

    def sub(self, a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, Fraction, Fraction]:
        return (a[0] - b[0], a[1] - b[1], a[2] - b[2])

    def neg(self, a: tuple[Fraction, ...]) -> tuple[Fraction, Fraction, Fraction]:
        return (-a[0], -a[1], -a[2])

    def mul(self, a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, Fraction, Fraction]:
        m = self.m
        c0 = a[0] * b[0] + m * (a[1] * b[2] + a[2] * b[1])
        c1 = a[0] * b[1] + a[1] * b[0] + m * (a[2] * b[2])
        c2 = a[0] * b[2] + a[1] * b[1] + a[2] * b[0]
        return (c0, c1, c2)

    def inv(self, a: tuple[Fraction, ...]) -> tuple[Fraction, Fraction, Fraction]:
        # Solve multiplication matrix M_a * x = (1, 0, 0)^T over Q by exact Gaussian elimination
        m = self.m
        mat = [
            [a[0], m * a[2], m * a[1], Fraction(1)],
            [a[1], a[0], m * a[2], Fraction(0)],
            [a[2], a[1], a[0], Fraction(0)],
        ]
        for col in range(3):
            piv = next((row for row in range(col, 3) if mat[row][col] != 0), None)
            require(piv is not None, f"CubicField(m={m}): division by zero on {a}")
            mat[col], mat[piv] = mat[piv], mat[col]
            pv = mat[col][col]
            mat[col] = [x / pv for x in mat[col]]
            for row in range(3):
                if row != col and mat[row][col] != 0:
                    fac = mat[row][col]
                    mat[row] = [u - fac * v for u, v in zip(mat[row], mat[col])]
        res = (mat[0][3], mat[1][3], mat[2][3])
        require(self.mul(a, res) == self.const(1), "CubicField inverse check failed")
        return res

    def div(self, a: tuple[Fraction, ...], b: tuple[Fraction, ...]) -> tuple[Fraction, Fraction, Fraction]:
        return self.mul(a, self.inv(b))

    def pow(self, a: tuple[Fraction, ...], k: int) -> tuple[Fraction, Fraction, Fraction]:
        res = self.const(1)
        for _ in range(k):
            res = self.mul(res, a)
        return res


class QuadOverCubic:
    """Exact arithmetic in K = L(sqrt(5)) = L + L*s with s^2 = 5, over L = Q(r)."""

    def __init__(self, m: int) -> None:
        self.L = CubicField(m)

    def const(self, q: int | Fraction) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...]]:
        return (self.L.const(q), self.L.zero())

    def of_L(self, x: tuple[Fraction, ...]) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...]]:
        return (x, self.L.zero())

    def s(self) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...]]:
        return (self.L.zero(), self.L.const(1))

    def r(self) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...]]:
        return (self.L.gen(), self.L.zero())

    def conj(self, z: tuple[tuple[Fraction, ...], tuple[Fraction, ...]]) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...]]:
        """Galois conjugate s -> -s over Q(r)."""
        return (z[0], self.L.neg(z[1]))

    def norm_to_L(self, z: tuple[tuple[Fraction, ...], tuple[Fraction, ...]]) -> tuple[Fraction, Fraction, Fraction]:
        """Exact relative norm N_{Q(sqrt5)(r) / Q(r)}(u + v*s) = u^2 - 5*v^2 in Q(r)."""
        u2 = self.L.mul(z[0], z[0])
        v2 = self.L.mul(z[1], z[1])
        five_v2 = self.L.mul(self.L.const(5), v2)
        return self.L.sub(u2, five_v2)

    def add(self, x, y):
        return (self.L.add(x[0], y[0]), self.L.add(x[1], y[1]))

    def sub(self, x, y):
        return (self.L.sub(x[0], y[0]), self.L.sub(x[1], y[1]))

    def mul(self, x, y):
        five_v1v2 = self.L.mul(self.L.const(5), self.L.mul(x[1], y[1]))
        u = self.L.add(self.L.mul(x[0], y[0]), five_v1v2)
        v = self.L.add(self.L.mul(x[0], y[1]), self.L.mul(x[1], y[0]))
        return (u, v)

    def inv(self, x):
        # (u + v*s)^(-1) = (u - v*s) / (u^2 - 5*v^2)
        nrm = self.norm_to_L(x)
        nrm_inv = self.L.inv(nrm)
        return (self.L.mul(x[0], nrm_inv), self.L.mul(self.L.neg(x[1]), nrm_inv))

    def div(self, x, y):
        return self.mul(x, self.inv(y))

    def pow(self, x, k: int):
        res = self.const(1)
        for _ in range(k):
            res = self.mul(res, x)
        return res


def check_h65() -> None:
    # --- Part A: Q(sqrt(5))(c) with c^3 = 2 ---
    K2 = QuadOverCubic(2)
    L2 = K2.L
    one = K2.const(1)
    s = K2.s()
    c = K2.r()
    c_L = L2.gen()
    g = K2.div(K2.add(one, s), K2.const(2))  # (1 + s)/2

    # Relative norm in Q(sqrt5)(c) / Q(c) of (1 + g*c):
    den_alpha = K2.add(one, K2.mul(g, c))
    norm_den = K2.norm_to_L(den_alpha)
    # Expected in Q(c): (c - 1)(c^2 + 1) = c^3 - c^2 + c - 1 = 1 + c - c^2
    c_minus_1_L = L2.sub(c_L, L2.const(1))
    c2_plus_1_L = L2.add(L2.mul(c_L, c_L), L2.const(1))
    expected_norm = L2.mul(c_minus_1_L, c2_plus_1_L)
    require(norm_den == (Fraction(1), Fraction(1), Fraction(-1)), f"H65: unexpected norm_den={norm_den}")
    require(norm_den == expected_norm, "H65: N(1 + g*c) != (c - 1)(c^2 + 1)")
    require(K2.mul(den_alpha, K2.conj(den_alpha)) == K2.of_L(expected_norm), "H65: (1+gc)(1-c/g) mismatch")

    # Verify reduced eighth powers printed in deep/H65.md lines 41-43
    v8 = K2.pow(den_alpha, 8)
    w8 = K2.pow(K2.conj(den_alpha), 8)
    z8 = L2.pow(c2_plus_1_L, 8)
    require(
        v8 == ((Fraction(1233), Fraction(958), Fraction(752)), (Fraction(560), Fraction(422), Fraction(336))),
        f"H65: (1+gc)^8 coefficients mismatch: {v8}",
    )
    require(w8 == K2.conj(v8), "H65: (1-c/g)^8 != conj((1+gc)^8)")
    require(z8 == (Fraction(673), Fraction(536), Fraction(416)), f"H65: (c^2+1)^8 mismatch: {z8}")

    # Compute alpha, alpha', norm, trace, and alpha*(1 - alpha)
    pref = K2.div(K2.add(s, one), K2.mul(K2.const(2), s))
    quot = K2.div(K2.sub(c, one), den_alpha)
    alpha = K2.mul(pref, K2.pow(quot, 8))
    alpha_conj = K2.conj(alpha)
    rhs_L = L2.mul(L2.const(Fraction(1, 5)), L2.pow(L2.div(c_minus_1_L, c2_plus_1_L), 8))

    require(K2.add(alpha, alpha_conj) == one, "H65: alpha + alpha' != 1")
    require(K2.norm_to_L(alpha) == rhs_L, "H65: N(alpha) != (1/5)((c-1)/(c^2+1))^8")
    require(K2.mul(alpha, K2.sub(one, alpha)) == K2.of_L(rhs_L), "H65: alpha(1-alpha) identity failed")

    # Verify cube-root-of-4 ink reading (c^2 inside 1 + g*c^2) fails in Q(sqrt5)(c) AND satisfies LHS < RHS over R
    c2 = K2.mul(c, c)
    alpha_ink = K2.mul(pref, K2.pow(K2.div(K2.sub(c, one), K2.add(one, K2.mul(g, c2))), 8))
    lhs_ink = K2.mul(alpha_ink, K2.sub(one, alpha_ink))
    require(lhs_ink != K2.of_L(rhs_L), "H65: ink reading with c^2 unexpectedly equaled RHS!")

    # Certified rational interval comparison over R (pure Fractions, zero floats):
    # sqrt(5) in [22360679/10^7, 22360680/10^7], 2^(1/3) in [12599210/10^7, 12599211/10^7]
    s_lo, s_hi = Fraction(22360679, 10**7), Fraction(22360680, 10**7)
    c_lo, c_hi = Fraction(12599210, 10**7), Fraction(12599211, 10**7)
    require(s_lo**2 < 5 < s_hi**2, "H65: sqrt(5) bracket invalid")
    require(c_lo**3 < 2 < c_hi**3, "H65: cbrt(2) bracket invalid")
    g_lo = (1 + s_lo) / 2
    pref_hi = (s_hi + 1) / (2 * s_lo)
    alpha_ink_hi = pref_hi * ((c_hi - 1) / (1 + g_lo * (c_lo**2))) ** 8
    rhs_real_lo = Fraction(1, 5) * ((c_lo - 1) / (c_hi**2 + 1)) ** 8
    # On [0, 1/2], x(1-x) <= x; check alpha_ink_hi < rhs_real_lo (hence alpha_ink*(1-alpha_ink) < rhs)
    require(alpha_ink_hi < rhs_real_lo, "H65: rational enclosure failed to prove ink LHS < RHS")

    # --- Part B: Q(sqrt(5))(t) with t^3 = 10 ---
    K10 = QuadOverCubic(10)
    L10 = K10.L
    one10 = K10.const(1)
    s10 = K10.s()
    t = K10.r()
    t_L = L10.gen()
    g10 = K10.div(K10.add(one10, s10), K10.const(2))
    kappa = K10.div(K10.add(K10.const(3), s10), K10.mul(K10.const(2), s10))

    den_beta = K10.add(one10, K10.mul(kappa, t))
    norm_den_beta = K10.norm_to_L(den_beta)
    t_minus_1_L = L10.sub(t_L, L10.const(1))
    one_plus_t2_5_L = L10.add(L10.const(1), L10.mul(L10.const(Fraction(1, 5)), L10.mul(t_L, t_L)))
    require(norm_den_beta == L10.mul(t_minus_1_L, one_plus_t2_5_L), "H65: N(1+kappa*t) != (t-1)(1+t^2/5)")

    # Verify reduced eighth powers printed in deep/H65.md lines 61-63
    d1_8 = K10.pow(den_beta, 8)
    require(
        d1_8
        == (
            (Fraction(20277, 5), Fraction(9342, 5), Fraction(20304, 25)),
            (Fraction(9072, 5), Fraction(20898, 25), Fraction(9072, 25)),
        ),
        f"H65: (1+kappa*t)^8 mismatch: {d1_8}",
    )
    zt8 = L10.pow(one_plus_t2_5_L, 8)
    require(
        zt8 == (Fraction(1593, 25), Fraction(3672, 125), Fraction(1728, 125)),
        f"H65: (1+t^2/5)^8 mismatch: {zt8}",
    )

    pref_beta = K10.div(K10.pow(g10, 5), K10.mul(K10.const(5), s10))
    beta = K10.mul(pref_beta, K10.pow(K10.div(K10.sub(t, one10), den_beta), 8))
    rhs_beta_L = L10.mul(L10.const(Fraction(1, 125)), L10.pow(L10.div(t_minus_1_L, one_plus_t2_5_L), 8))
    require(K10.add(beta, K10.conj(beta)) == one10, "H65: beta + beta' != 1")
    require(K10.norm_to_L(beta) == rhs_beta_L, "H65: N(beta) != RHS")
    require(K10.mul(beta, K10.sub(one10, beta)) == K10.of_L(rhs_beta_L), "H65: beta(1-beta) failed")

    print(
        "[H65 PASS] Exact norms, traces, 8th-power reductions, and identities verified in "
        "Q(sqrt5)(2^(1/3)) and Q(sqrt5)(10^(1/3)); c^2 ink reading proved strictly smaller."
    )


# ==============================================================================
# 4. H71: Exact rational enclosures for Z_h(s) at s = 8, 9, 10, 11
# ==============================================================================
def compute_tau_exact(M: int) -> list[int]:
    """Compute tau(0..M) in pure integer arithmetic from X * prod_{m>=1} (1 - X^m)^24."""
    prod = [1] + [0] * M
    for m in range(1, M):
        # Multiply prod by (1 - X^m)^24? Simpler: first build Euler E(X) = prod (1 - X^m) by pentagonal theorem,
        # then raise to 24th power by 4 squarings + 1 multiplication! O(M^2) with tiny constant.
        break
    euler = [0] * (M + 1)
    euler[0] = 1
    k = 1
    while True:
        p1 = k * (3 * k - 1) // 2
        p2 = k * (3 * k + 1) // 2
        if p1 > M and p2 > M:
            break
        sgn = -1 if (k & 1) else 1
        if p1 <= M:
            euler[p1] += sgn
        if p2 <= M:
            euler[p2] += sgn
        k += 1
    e24 = ps_pow(euler, 24, M - 1)
    return [0] + e24  # X * E(X)^24


def check_h71() -> None:
    M = 200
    tau = compute_tau_exact(M)
    require(tau[1] == 1 and tau[2] == -24 and tau[3] == 252 and tau[4] == -1472 and tau[5] == 4830, "H71: tau values")
    for n in range(1, M + 1):
        require(5 * abs(tau[n]) <= 6 * (n**6), f"H71: Hecke bound violated at n={n}")

    # Exact rational interval [lo, hi] for zeta(s) (s >= 8):
    # sum_{n=1}^N n^(-s) + tail, with 0 < tail < 1 / ((s - 1) * N^(s - 1))
    NZ = 40
    zeta_iv: dict[int, tuple[Fraction, Fraction]] = {}
    for s in (8, 10, 11):
        part = sum((Fraction(1, n**s) for n in range(1, NZ + 1)), Fraction(0))
        tail = Fraction(1, (s - 1) * (NZ ** (s - 1)))
        zeta_iv[s] = (part, part + tail)
    zeta_iv[9] = (Fraction(1), Fraction(2))  # multiplied by zeta(-2) = 0

    # Exact rational interval [lo, hi] for L(Delta, s) (s in {8, 9, 10, 11}):
    # sum_{n=1}^M tau(n) n^(-s) +/- (6/5) / ((s - 7) * M^(s - 7))
    L_iv: dict[int, tuple[Fraction, Fraction]] = {}
    for s in (8, 9, 10, 11):
        part = sum((Fraction(tau[n], n**s) for n in range(1, M + 1)), Fraction(0))
        err = Fraction(6, 5 * (s - 7) * (M ** (s - 7)))
        L_iv[s] = (part - err, part + err)

    K = Fraction(65520, 691)
    zeta_neg = {8: Fraction(1, 120), 9: Fraction(0), 10: Fraction(-1, 12), 11: Fraction(-1, 2)}

    def iv_mul(c: Fraction, iv: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
        if c >= 0:
            return (c * iv[0], c * iv[1])
        return (c * iv[1], c * iv[0])

    def Z_iv(h: int, s: int) -> tuple[Fraction, Fraction]:
        t1 = iv_mul(K * zeta_neg[s], zeta_iv[s])
        t2 = iv_mul(Fraction(24 * h) - K, L_iv[s])
        return (t1[0] + t2[0], t1[1] + t2[1])

    def iv_sign(iv: tuple[Fraction, Fraction]) -> int:
        if iv[1] < 0:
            return -1
        if iv[0] > 0:
            return 1
        return 0

    # Required check: s = 8, 9, 10, 11 for h = 4, 5, 6, 30 (plus 0, 2, 3)
    expected_signs = {
        0: [-1, -1, -1, -1],
        2: [-1, -1, -1, -1],
        3: [-1, -1, -1, -1],
        4: [1, 1, -1, -1],
        5: [1, 1, 1, -1],
        6: [1, 1, 1, 1],
        30: [1, 1, 1, 1],
    }
    for h, want in expected_signs.items():
        got = [iv_sign(Z_iv(h, s)) for s in (8, 9, 10, 11)]
        require(0 not in got, f"H71: undecided sign at h={h}: {[Z_iv(h, s) for s in (8,9,10,11)]}")
        require(got == want, f"H71: sign mismatch at h={h}: got {got}, expected {want}")

    # Also check every printed constant and table bound in deep/H71.md!
    require(24 * 3 - K == Fraction(-15768, 691), "H71: c_3 mismatch")
    require(24 * 4 - K == Fraction(816, 691), "H71: c_4 mismatch")
    require(24 * 5 - K == Fraction(17400, 691), "H71: c_5 mismatch")
    require(24 * 6 - K == Fraction(33984, 691), "H71: c_6 mismatch")
    require(Fraction(1) - Fraction(24, 2048) - Fraction(1, 60) == Fraction(3731, 3840), "H71: L(11) bound")
    require(Fraction(3731, 3840) > Fraction(9716, 10000), "H71: 3731/3840 > 0.9716")
    require(Fraction(1) - Fraction(24, 256) - Fraction(3, 5) == Fraction(49, 160), "H71: L(8) bound = 0.30625")
    require(Fraction(49, 160) == Fraction(30625, 100000), "H71: 0.30625 exact")

    b_10_le4 = Fraction(-5460) + Fraction(816) * Fraction(8, 5)
    require(b_10_le4 == Fraction(-20772, 5), f"H71: -4154.4 check failed: {b_10_le4}")  # -4154.4
    b_10_ge5 = Fraction(-5460) * (1 + Fraction(1, 256)) + Fraction(17400) * Fraction(2, 5)
    require(b_10_ge5 == Fraction(94635, 64) and b_10_ge5 > 1478, f"H71: >1478 check failed: {b_10_ge5}")
    b_11_le5 = Fraction(-32760) + Fraction(17400) * Fraction(8, 5)
    require(b_11_le5 == Fraction(-4920), "H71: -4920 check failed")
    b_11_ge6 = Fraction(-32760) * (1 + Fraction(1, 512)) + Fraction(33984) * Fraction(3731, 3840)
    require(b_11_ge6 == Fraction(62517, 320) and b_11_ge6 > 195, f"H71: >195 check failed: {b_11_ge6}")
    b_8_le3 = Fraction(546) * (1 + Fraction(1, 64)) - Fraction(15768) * Fraction(49, 160)
    require(b_8_le3 == Fraction(-683907, 160) and b_8_le3 < -4274, f"H71: <-4274 check failed: {b_8_le3}")

    print(
        "[H71 PASS] Rational bounds decided all signs at s=8,9,10,11 for h in {0,2,3,4,5,6,30} "
        "(h=4:[+,+,-,-], h=5:[+,+,+,-], h=6,30:[+,+,+,+]) and verified every bound in deep/H71.md."
    )


# ==============================================================================
# 5. H61: Exact finite-window functional equation G(1/D, -v/D) = -D * G(D, v)
#         + double-series involution D(u)*D(-u/D(u)) = 1 up to (u^6, x^30)
# ==============================================================================
def e_exp(j: int, k: int) -> int:
    return j * (j + 1) + k * (j + 1) + (k * (k - 1)) // 2


def G_window(x: Fraction, p: list[Fraction], D: Fraction, v: Fraction, K: int, M: int) -> Fraction:
    total = Fraction(0)
    for k in range(K):
        inner = Fraction(0)
        for j in range(-1 - k - M, M + 1):
            e = e_exp(j, k)
            require(e >= 0, f"H61: negative exponent e({j},{k})={e}")
            dj = (D**j) if j >= 0 else (Fraction(1, 1) / (D ** (-j)))
            sgn = -1 if ((j + k) & 1) else 1
            inner += sgn * dj * (x**e)
        total += (v**k) * p[k] * inner
    return total


def check_h61() -> None:
    # 5a. Finite-window functional equation G(1/D, -v/D) = -D * G(D, v) across multiple windows and rational points
    p_coeffs = [
        Fraction(1),
        Fraction(7, 5),
        Fraction(-11, 3),
        Fraction(19, 8),
        Fraction(23, 13),
        Fraction(-5, 2),
    ]
    for K, M in [(4, 3), (6, 5)]:
        for x, D, v in [
            (Fraction(2, 3), Fraction(5, 7), Fraction(3, 11)),
            (Fraction(-3, 5), Fraction(-4, 9), Fraction(7, 2)),
            (Fraction(2), Fraction(3), Fraction(-5, 4)),
        ]:
            lhs = G_window(x, p_coeffs, Fraction(1) / D, -v / D, K, M)
            rhs = -D * G_window(x, p_coeffs, D, v, K, M)
            require(lhs == rhs, f"H61: G_symm failed on window K={K}, M={M}: {lhs} != {rhs}")
            # Also check (D, v) = (1, 0) lies on every truncated curve (K >= 1)
            require(G_window(x, p_coeffs, Fraction(1), Fraction(0), K, M) == 0, "H61: G(1, 0) != 0")
            # Negative control: +v/D instead of -v/D fails
            require(
                G_window(x, p_coeffs, Fraction(1) / D, v / D, K, M) != rhs,
                "H61: +v/D negative control unexpectedly passed",
            )

    # Shifted window control from H61.lean (`35 != 5` for k=1, M=1, E=2, x=2)
    lhs_shift = sum(Fraction(2) ** j * (Fraction(2) ** e_exp(j, 1)) for j in range(-2, 2))
    rhs_shift = (Fraction(2) ** (-2)) * sum((Fraction(1, 2) ** j) * (Fraction(2) ** e_exp(j, 1)) for j in range(-2, 2))
    require(lhs_shift == 35 and rhs_shift == 5, f"H61: shifted window values {lhs_shift}, {rhs_shift} != 35, 5")

    # 5b. Formal double series check in Z[[x]][[u]] up to (u^6, x^30)
    U_ORD = 6
    X_DEG = 29  # modulo x^30

    def qpoch_inv_z(k: int) -> list[int]:
        poly = [1] + [0] * X_DEG
        for t in range(1, k + 1):
            for d in range(X_DEG, t - 1, -1):
                poly[d] -= poly[d - t]
        return ps_inv_unit1(poly, X_DEG)

    def gbinom_z(j: int, i: int) -> int:
        num = 1
        den = 1
        for t in range(i):
            num *= j - t
            den *= t + 1
        return num // den

    # Build A_{k, i} in Z[[x]] / (x^30)
    A = [[([0] * (X_DEG + 1)) for _ in range(U_ORD + 1)] for _ in range(U_ORD + 1)]
    for k in range(U_ORD + 1):
        qinv = qpoch_inv_z(k)
        for i in range(U_ORD + 1):
            c_ser = [0] * (X_DEG + 1)
            for j in range(-20, 21):
                e = e_exp(j, k)
                if e <= X_DEG:
                    sgn = -1 if (j & 1) else 1
                    c_ser[e] += sgn * gbinom_z(j, i)
            ki_sgn = -1 if ((k + i) & 1) else 1
            A[k][i] = ps_mul([ki_sgn * v for v in c_ser], qinv, X_DEG)

    require(all(v == 0 for v in A[0][0]), "H61: A_{0,0} != 0")
    neg_A01 = [-v for v in A[0][1]]
    inv_neg_A01 = ps_inv_unit1(neg_A01, X_DEG)

    # Solve sum_{k, i} A_{k, i} u^k w^i = 0 for w = sum_{m=1}^{U_ORD} y_m u^m
    ZERO_X = [0] * (X_DEG + 1)
    ONE_X = [1] + [0] * X_DEG

    def b_mul(P: list[list[int]], Q: list[list[int]]) -> list[list[int]]:
        R = [ZERO_X[:] for _ in range(U_ORD + 1)]
        for a in range(U_ORD + 1):
            for b in range(U_ORD + 1 - a):
                R[a + b] = ps_add(R[a + b], ps_mul(P[a], Q[b], X_DEG))
        return R

    w = [ZERO_X[:] for _ in range(U_ORD + 1)]
    for _ in range(U_ORD + 1):
        w_pows = [[ONE_X[:]] + [ZERO_X[:] for _ in range(U_ORD)]]
        for i in range(1, U_ORD + 1):
            w_pows.append(b_mul(w_pows[-1], w))
        rhs_u = [ZERO_X[:] for _ in range(U_ORD + 1)]
        for k in range(U_ORD + 1):
            for i in range(U_ORD + 1):
                if (k, i) == (0, 1):
                    continue
                for d in range(k, U_ORD + 1):
                    rhs_u[d] = ps_add(rhs_u[d], ps_mul(A[k][i], w_pows[i][d - k], X_DEG))
        w = [ZERO_X[:]] + [ps_mul(rhs_u[d], inv_neg_A01, X_DEG) for d in range(1, U_ORD + 1)]

    # Check y_1 = 1 / ((1 - x) psi(x)^2)
    psi = [0] * (X_DEG + 1)
    m = 0
    while m * (m + 1) // 2 <= X_DEG:
        psi[m * (m + 1) // 2] = 1
        m += 1
    one_minus_x = [1, -1] + [0] * (X_DEG - 1)
    y1_expected = ps_inv_unit1(ps_mul(one_minus_x, ps_mul(psi, psi, X_DEG), X_DEG), X_DEG)
    require(w[1] == y1_expected, "H61: y_1 != 1/((1-x)*psi(x)^2)")
    require(w[2] == ZERO_X, "H61: y_2 != 0")
    require(w[4] == ps_mul(w[1], w[3], X_DEG), "H61: y_4 != y_1 * y_3")
    y6_exp = ps_add(
        ps_add(ps_mul(w[1], w[5], X_DEG), ps_mul(w[3], w[3], X_DEG), 2, 1),
        ps_mul(ps_pow(w[1], 3, X_DEG), w[3], X_DEG),
        1,
        -1,
    )
    require(w[6] == y6_exp, "H61: y_6 relation failed")

    # Check D(u) * D(-u / D(u)) = 1 mod (u^7, x^30)
    D_ser = [ONE_X[:]] + [[-v for v in w[k]] for k in range(1, U_ORD + 1)]
    D_inv = [ONE_X[:]] + [ZERO_X[:] for _ in range(U_ORD)]
    for d in range(1, U_ORD + 1):
        acc = ZERO_X[:]
        for a in range(1, d + 1):
            acc = ps_add(acc, ps_mul(D_ser[a], D_inv[d - a], X_DEG))
        D_inv[d] = [-v for v in acc]
    v_sub = [ZERO_X[:]] + [[-v for v in D_inv[d - 1]] for d in range(1, U_ORD + 1)]
    D_comp = [ONE_X[:]] + [ZERO_X[:] for _ in range(U_ORD)]
    v_pow = [ONE_X[:]] + [ZERO_X[:] for _ in range(U_ORD)]
    for k in range(1, U_ORD + 1):
        v_pow = b_mul(v_pow, v_sub)
        for d in range(U_ORD + 1):
            D_comp[d] = ps_add(D_comp[d], ps_mul(D_ser[k], v_pow[d], X_DEG))
    prod = b_mul(D_ser, D_comp)
    require(prod[0] == ONE_X and all(prod[d] == ZERO_X for d in range(1, U_ORD + 1)), "H61: D(u)*D(-u/D(u)) != 1")

    print(
        "[H61 PASS] Finite-window G(1/D,-v/D)=-D*G(D,v), G(1,0)=0, shifted-window control (35 vs 5), "
        "and double-series D(u)D(-u/D(u))=1, y_1, y_2, y_4, y_6 verified mod (u^7, x^30)."
    )


def main() -> None:
    check_h76()
    check_h62()
    check_h65()
    check_h71()
    check_h61()
    print("ALL V2 INDEPENDENT EXACT RECOMPUTATIONS PASSED.")


if __name__ == "__main__":
    main()
