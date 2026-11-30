"""Exact checks for lost-notebook manuscript page 110 (image lost_nb_p-146.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
The page is a table of rational numbers lambda_s and a_s. The only exact statement that ties them together is
the page's own recurrence (a formal power series identity in x once Z(s) is replaced by lambda_s times the
stated power of Gamma(1/4)): each check substitutes the tabulated rationals in that recurrence and compares
the two sides as polynomials in q (= a fixed multiple of x^4). The recurrences themselves and the
normalisations lambda_4 = 1/12, a_2 = 1/4 are only verified numerically (mpmath), see the ledger notes.
A finite agreement is evidence for the reading, not a proof.
"""

from fractions import Fraction as F
from qcheck import PS, q, qpoch, agree


def _prod(*xs):
    r = 1
    for x in xs:
        r *= x
    return r


# lambda_s exactly as written on manuscript page 110 (numerator, denominator factors as written)
LAM = {
    4: F(1, 12),
    8: F(1, 84),
    12: F(1, _prod(6, 11, 13)),
    16: F(1, _prod(17, 18, 26)),
    20: F(1, _prod(13, 17, 18, 19)),
    24: F(5, _prod(13, 17, 23, 26, 27)),
    28: F(1, _prod(13, 17, 27, 29, 39)),
    32: F(223, _prod(17, 26, 27, 29, 31, 34, 39)),
    36: F(61, _prod(3, 13, 17, 26, 29, 37, 39, 51)),
    40: F(2381, _prod(13, 17, 26, 27, 29, 37, 39, 41, 51)),
    44: F(1805, _prod(3, 13, 17, 29, 37, 39, 39, 41, 43, 51)),
    48: F(5811265, _prod(17, 21, 29, 34, 37, 39**4, 41, 47, 51)),
    52: F(8887, _prod(3**5, 7, 13**3, 17**3, 29, 37, 41, 53)),
    56: F(3189629, _prod(3**7, 7, 13**4, 17**3, 29**2, 37, 41, 53)),
    60: F(2 * 2630966033, _prod(3**6, 7, 13**5, 17**3, 29**2, 37, 41, 53, 59, 61)),
}

# a_s exactly as written on manuscript pages 111 (a_2 .. a_24) and 110 (a_26, a_28, a_30)
A = {
    2: F(1, 4), 4: F(1, 12), 6: F(1, 40), 8: F(1, 140), 10: F(1, 480), 12: F(1, 1650),
    14: F(11, 62400), 16: F(1, 19500), 18: F(211, 14144000), 20: F(41, 9447750),
    22: F(1607, 1272960000), 24: F(7, 19061250),
    26: F(1511, 14144000000), 28: F(113, 3636140625), 30: F(2603099, 287943552000000),
}


def euler_a(k):
    """a_{4k} obtained from lambda_{4k}: Z_1(s) = Z(s) (1 - (1+i)^(-s)), (1+i)^4 = -4, and the two normalisations."""
    return LAM[4 * k] * (1 - F(1, (-4) ** k)) * F(4, 5) ** k


def lam_identity(K):
    """Page 110: 12 {3 x^4 Z(4) + 7 x^8 Z(8) + ...}^2 = 1.7.9 x^8 Z(8) + 3.11.13 x^12 Z(12) + ...
    with Z(4k) = lambda_{4k} c^k / 5^k (c = Gamma(1/4)^8/(8 pi)^2) and y = c x^4 -> q: a polynomial identity in q,
    compared through q^K using only the tabulated lambda_4 .. lambda_{4K}."""
    m = {k: LAM[4 * k] / 5 ** k for k in range(1, K + 1)}
    lhs = [F(0)] * (K + 1)
    for i in range(1, K + 1):
        for j in range(1, K + 1 - i):
            lhs[i + j] += 12 * (4 * i - 1) * m[i] * (4 * j - 1) * m[j]
    rhs = [F(0), F(0)] + [(2 * k - 3) * (4 * k - 1) * (4 * k + 1) * m[k] for k in range(2, K + 1)]
    return PS(lhs), PS(rhs)


def a_identity(K):
    """Page 111: 4 {x^2 Z_1(2) + x^6 Z_1(6) + ...}^2 = 3 x^4 Z_1(4) + 7 x^8 Z_1(8) + ...
    with Z_1(s) = a_s d^(s/2) (d = Gamma(1/4)^4/(16 pi)) and d^2 x^4 -> q, compared through q^K using the tabulated
    a_2 .. a_{4K-2} and a_4 .. a_{4K} (a_32, not on the page, is taken from lambda_32 through euler_a)."""
    a4 = lambda k: A[4 * k] if 4 * k in A else euler_a(k)
    lhs = [F(0)] * (K + 1)
    for i in range(K):
        for j in range(K - i):
            lhs[i + j + 1] += 4 * A[4 * i + 2] * A[4 * j + 2]
    rhs = [F(0)] + [(4 * k - 1) * a4(k) for k in range(1, K + 1)]
    return PS(lhs), PS(rhs)


CHECKS = {
    "p110-03": lambda: lam_identity(5),
    "p110-04": lambda: lam_identity(7),
    "p110-05": lambda: lam_identity(8),
    "p110-08": lambda: lam_identity(9),
    "p110-09": lambda: lam_identity(10),
    "p110-10": lambda: lam_identity(11),
    "p110-11": lambda: lam_identity(12),
    "p110-12": lambda: lam_identity(13),
    "p110-13": lambda: lam_identity(14),
    "p110-14": lambda: lam_identity(15),
    "p110-15": lambda: a_identity(7),
    "p110-16": lambda: a_identity(7),
    "p110-17": lambda: a_identity(8),
}
