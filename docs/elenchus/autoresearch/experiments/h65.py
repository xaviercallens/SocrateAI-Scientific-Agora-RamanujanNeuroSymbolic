#!/usr/bin/env python3
"""H65 (round 5): lost notebook p. 52, table of alpha and alpha(1 - alpha), degree 9.
Exact arithmetic in Q(sqrt5, r) with r^3 = m (m = 2 and m = 10), elements as 6 Fractions on the
basis sqrt5^i r^j. One process, one JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from fractions import Fraction as F

from round5_lib import emit

T0 = time.time()


class Field:
    """Q(sqrt5, r), r^3 = m. An element is a dict-free list e[i][j], i < 2, j < 3."""

    def __init__(self, m: int):
        self.m = m

    def el(self, coeffs) -> list:
        return [[F(coeffs[i][j]) for j in range(3)] for i in range(2)]

    def const(self, c) -> list:
        return self.el([[c, 0, 0], [0, 0, 0]])

    def add(self, a, b):
        return [[a[i][j] + b[i][j] for j in range(3)] for i in range(2)]

    def sub(self, a, b):
        return [[a[i][j] - b[i][j] for j in range(3)] for i in range(2)]

    def mul(self, a, b):
        r = [[F(0)] * 3 for _ in range(2)]
        for i in range(2):
            for j in range(3):
                if a[i][j] == 0:
                    continue
                for k in range(2):
                    for l in range(3):
                        if b[k][l] == 0:
                            continue
                        c = a[i][j] * b[k][l]
                        ii = i + k
                        if ii == 2:
                            c *= 5
                            ii = 0
                        jj = j + l
                        if jj >= 3:
                            c *= self.m
                            jj -= 3
                        r[ii][jj] += c
        return r

    def inv(self, a):
        """Inverse by solving a * x = 1 (6 x 6 linear system over Q)."""
        cols = []
        for k in range(2):
            for l in range(3):
                e = [[F(0)] * 3 for _ in range(2)]
                e[k][l] = F(1)
                p = self.mul(a, e)
                cols.append([p[i][j] for i in range(2) for j in range(3)])
        n = 6
        mat = [[cols[c][r] for c in range(n)] + [F(1 if r == 0 else 0)] for r in range(n)]
        for c in range(n):
            piv = next(i for i in range(c, n) if mat[i][c] != 0)
            mat[c], mat[piv] = mat[piv], mat[c]
            mat[c] = [v / mat[c][c] for v in mat[c]]
            for i in range(n):
                if i != c and mat[i][c] != 0:
                    f = mat[i][c]
                    mat[i] = [v - f * w for v, w in zip(mat[i], mat[c])]
        x = [mat[i][n] for i in range(n)]
        return [[x[3 * i + j] for j in range(3)] for i in range(2)]

    def div(self, a, b):
        return self.mul(a, self.inv(b))

    def pow(self, a, e: int):
        r = self.const(1)
        for _ in range(e):
            r = self.mul(r, a)
        return r


def run(m: int):
    K = Field(m)
    one = K.const(1)
    s5 = K.el([[0, 0, 0], [1, 0, 0]])
    r = K.el([[0, 1, 0], [0, 0, 0]])
    r2 = K.mul(r, r)
    g = K.el([[F(1, 2), 0, 0], [F(1, 2), 0, 0]])           # (1 + sqrt5)/2
    return K, one, s5, r, r2, g


# ---- left column, degree 9: Q(sqrt5, 2^(1/3)) ---------------------------------------------------
K, one, s5, c, c2, g = run(2)
two_s5 = K.mul(K.const(2), s5)
pre_plus = K.div(K.add(s5, one), two_s5)                   # (sqrt5 + 1)/(2 sqrt5)
pre_minus = K.div(K.sub(s5, one), two_s5)                  # (sqrt5 - 1)/(2 sqrt5)
cm1 = K.sub(c, one)


def alpha_left(inner, expo: int = 8, pre=None):
    base = K.div(cm1, K.add(one, K.mul(g, inner)))
    return K.mul(pre if pre is not None else pre_plus, K.pow(base, expo))


rhs_left = K.mul(K.const(F(1, 5)), K.pow(K.div(cm1, K.add(c2, one)), 8))


def a1a(a):
    return K.mul(a, K.sub(one, a))


alpha = alpha_left(c)
main_left = a1a(alpha) == rhs_left
alpha_ink = alpha_left(c2)
ink_left = a1a(alpha_ink) == rhs_left
ginv = K.inv(g)
alpha_conj = K.mul(pre_minus, K.pow(K.div(cm1, K.sub(one, K.mul(c, ginv))), 8))
aux_sum = K.add(alpha, alpha_conj) == one
aux_prod = K.mul(alpha, alpha_conj) == rhs_left
aux_factor = K.mul(K.add(one, K.mul(g, c)), K.sub(one, K.mul(c, ginv))) == K.mul(cm1, K.add(c2, one))

# rows 1 and 3 (calibration)
row1 = a1a(pre_plus) == K.const(F(1, 5))
gm = K.el([[F(-1, 2), 0, 0], [F(1, 2), 0, 0]])             # (sqrt5 - 1)/2
five_s5_inv = K.inv(K.mul(K.const(5), s5))
row3 = a1a(K.mul(five_s5_inv, K.pow(gm, 5))) == K.const(F(1, 125))
row1c = a1a(pre_minus) == K.const(F(1, 5))
row3c = a1a(K.mul(five_s5_inv, K.pow(g, 5))) == K.const(F(1, 125))

# ---- right column ('Conjugate'), degree 9: Q(sqrt5, 10^(1/3)) -----------------------------------
K10, one10, s510, t, t2, g10 = run(10)
five_s5_inv10 = K10.inv(K10.mul(K10.const(5), s510))
coef = K10.div(K10.add(K10.const(3), s510), K10.mul(K10.const(2), s510))   # (3 + sqrt5)/(2 sqrt5)
beta = K10.mul(K10.mul(five_s5_inv10, K10.pow(g10, 5)),
               K10.pow(K10.div(K10.sub(t, one10), K10.add(one10, K10.mul(coef, t))), 8))
rhs_right = K10.mul(K10.const(F(1, 125)),
                    K10.pow(K10.div(K10.sub(t, one10), K10.add(one10, K10.mul(K10.const(F(1, 5)), t2))), 8))
main_right = K10.mul(beta, K10.sub(one10, beta)) == rhs_right

controls = {
    "left row 9 with c^2 (the 4^(1/3) of the ink) inside (1 + g c)": ink_left,
    "left row 9 with exponent 4 on the left only": a1a(alpha_left(c, 4)) == rhs_left,
    "left row 9 with prefactor (sqrt5 - 1)/(2 sqrt5)": a1a(alpha_left(c, 8, pre_minus)) == rhs_left,
}
cf = sum(1 for v in controls.values() if not v)
ok = main_left and main_right and row1 and row3 and row1c and row3c


def iroot(n: int, k: int) -> int:
    """Floor of the k-th root of n."""
    lo, hi = 0, 1
    while hi ** k <= n:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid
    return lo


def approx(K_, a, m):
    """Decimal value from 60-digit rational approximations of the two radicals (display only)."""
    s = F(iroot(5 * 10 ** 120, 2), 10 ** 60)
    r_ = F(iroot(m * 10 ** 180, 3), 10 ** 60)
    return float(sum(a[i][j] * s ** i * r_ ** j for i in range(2) for j in range(3)))


detail = {
    "left row 9 with 2^(1/3): alpha(1-alpha) = (1/5)((c-1)/(c^2+1))^8 exactly": main_left,
    "right row 9 ('Conjugate', 10^(1/3)) exactly as read": main_right,
    "rows 1 and 3, both columns (1/5, 1/125)": [row1, row3, row1c, row3c],
    "auxiliary: alpha + alpha' = 1": aux_sum,
    "auxiliary: alpha alpha' = right side": aux_prod,
    "auxiliary: (1 + g c)(1 - c/g) = (c - 1)(c^2 + 1)": aux_factor,
    "controls_hold(should be false)": controls,
    "decimal values, for orientation only (not evidence)": {
        "alpha(1-alpha) with 2^(1/3)": approx(K, a1a(alpha), 2),
        "alpha(1-alpha) with 4^(1/3)": approx(K, a1a(alpha_ink), 2),
        "right side": approx(K, rhs_left, 2)},
    "statements_tried": 6 + 3 + len(controls),
}
emit("H65", ok, "exact identities in Q(sqrt5, 2^(1/3)) and Q(sqrt5, 10^(1/3))", 6, cf, len(controls), T0, detail)
