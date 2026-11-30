"""Exact checks for lost notebook page 58 (image lost_nb_p-094.jpg). See pages/p058.md and ledger/p058.json.

The page lists the coefficients lambda_n of
    prod_{k>=1} (1-q^k)/((1-x q^k)(1-q^k/x)) = sum_n lambda_n(x) q^n      (crank generating function)
as products of polynomials in a_k = x^k + x^{-k}. Each check is an exact polynomial identity in x:
x^n lambda_n(x) (degree 2n, palindromic) against the product written on the page. The qcheck variable q
stands for x here, so that agreement on all 60 coefficients is a proof of that polynomial identity.
"""
from qcheck import PS, q, qpoch, agree  # noqa: F401

NMAX = 26
_C = None


def crank():
    """C[n][e + NMAX] = coefficient of q^n x^e in the crank product, n <= NMAX (exact integers)."""
    global _C
    if _C is None:
        N, W = NMAX, 2 * NMAX + 1
        C = [[0] * W for _ in range(N + 1)]
        C[0][N] = 1
        for k in range(1, N + 1):
            for n in range(N, k - 1, -1):          # times (1 - q^k)
                a, b = C[n], C[n - k]
                for e in range(W):
                    a[e] -= b[e]
            for n in range(k, N + 1):              # divided by (1 - x q^k)
                a, b = C[n], C[n - k]
                for e in range(1, W):
                    a[e] += b[e - 1]
            for n in range(k, N + 1):              # divided by (1 - q^k / x)
                a, b = C[n], C[n - k]
                for e in range(W - 1):
                    a[e] += b[e + 1]
        _C = C
    return _C


def lam(n):
    """x^n lambda_n(x) as a polynomial in x (series variable)."""
    return PS(crank()[n][NMAX - n: NMAX + n + 1])


def pal(d, t):
    """x^d (sum_k t[k] a_k + t[0]) with a_k = x^k + x^-k, as a polynomial of degree 2d."""
    c = [0] * (2 * d + 1)
    for k, v in t.items():
        if k == 0:
            c[d] += v
        else:
            c[d + k] += v
            c[d - k] += v
    return PS(c)


def prod(fs):
    r = PS([1])
    for f in fs:
        r = r * f
    return r


a1, a2 = pal(1, {1: 1}), pal(2, {2: 1})
a1m = pal(1, {1: 1, 0: -1})                      # a1 - 1
a2p = pal(2, {2: 1, 0: 1})                       # a2 + 1
a3p = pal(3, {3: 1, 0: 1})                       # a3 + 1
c5 = pal(2, {2: 1, 1: -1, 0: 1})                 # a2 - a1 + 1
b5 = pal(4, {4: 1, 2: 1, 0: 1})                  # a4 + a2 + 1
R7 = pal(3, {3: 1, 2: 1, 1: 1, 0: 1})            # a3 + a2 + a1 + 1
R11 = pal(5, {5: 1, 4: 1, 3: 1, 2: 1, 1: 1, 0: 1})  # a5 + a4 + a3 + a2 + a1 + 1
d5 = pal(5, {5: 1, 3: 1, 1: 1, 0: 1})            # a5 + a3 + a1 + 1
d6 = pal(6, {6: 1, 4: 1, 3: 1, 2: 1, 1: 1, 0: 1})   # a6 + a4 + a3 + a2 + a1 + 1

# the page, coefficient by coefficient
W = {
    0: [], 1: [a1m], 2: [a2], 3: [a3p], 4: [b5],
    5: [d5],
    6: [d6],
    7: [a3p, b5],
    8: [a2, d6],
    9: [a2, a3p, b5],
    10: [a2, a3p, d5],
    11: [a1, a2, pal(8, {8: 1, 5: 1, 4: 1, 3: 1, 2: 1, 1: 1, 0: 2})],
    12: [R7, R11, pal(4, {4: 1, 3: -2, 2: 2, 1: -1, 0: 1})],
    13: [a1m, c5, pal(10, {10: 1, 9: 2, 8: 2, 7: 2, 6: 3, 5: 4, 4: 6, 3: 8, 2: 9, 1: 9, 0: 9})],
    14: [a2p, a3p, b5, pal(5, {5: 1, 3: -1, 1: 1, 0: 1})],
    15: [a1, a2, R11, pal(7, {7: 1, 6: -1, 4: 1, 1: 1})],
    16: [a3p, R7, R11, pal(5, {5: 1, 4: -2, 3: 2, 2: -2, 1: 3, 0: -3})],
    17: [a2p, a3p, R11, pal(7, {7: 1, 6: -1, 3: 1, 1: 1, 0: -1})],
    18: [b5, R7, R11, pal(6, {6: 1, 5: -2, 4: 1, 3: 1, 2: -1, 0: 1})],
    19: [a2, a1m, b5, R7, pal(9, {9: 1, 7: -1, 4: 1, 3: 2, 2: 1, 0: -1})],
    20: [c5, a3p, R11, pal(10, {10: 1, 6: 1, 4: 1, 3: 1, 2: 2, 1: 2, 0: 3})],
    21: [a1, a2, a3p, c5, R11, pal(8, {8: 1, 6: -1, 4: 1, 1: 1, 0: 2})],
}


def line1():
    """q^0..q^4 in one series: the coefficient of q^n is placed at x^{10 n} (blocks x^{10n}..x^{12n} do not overlap)."""
    sh = lambda n: PS([0] * (10 * n) + [1])
    return sum((sh(n) * lam(n) for n in range(5)), PS([0])), sum((sh(n) * prod(W[n]) for n in range(5)), PS([0]))


def coef(n):
    return lambda: (lam(n), prod(W[n]))


# Second reader: in the q^21 line the ink of the fifth factor shows a_5 + a_4 + a_2 + a_1 + 1 (no a_3).
W21_INK = [a1, a2, a3p, c5, pal(5, {5: 1, 4: 1, 2: 1, 1: 1, 0: 1}), pal(8, {8: 1, 6: -1, 4: 1, 1: 1, 0: 2})]

CHECKS = {"p058-01": line1}
for _n in range(5, 21):
    CHECKS["p058-%02d" % (_n - 3)] = coef(_n)
CHECKS["p058-18"] = lambda: (lam(21), prod(W21_INK))      # as inked (a_3 missing): mismatch
CHECKS["p058-18-corr"] = coef(21)                          # with a_3 restored
