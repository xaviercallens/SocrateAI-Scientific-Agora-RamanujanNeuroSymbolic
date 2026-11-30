"""Exact checks for lost-notebook page 17 (image lost_nb_p-053.jpg).

Third-order type identities for sum q^(n^2) / prod (1 - 2 cos(theta) q^k + q^(2k)).
Identities with coefficients in Q(sqrt d) are checked component-wise: a series
a(q) + b(q) sqrt(d) is carried as the pair (a, b) and the rational part and the
sqrt(d) part are compared separately (ids "..." and "...b").
"""
from fractions import Fraction as Fr
from qcheck import PS, q, qpoch, agree

N = 60
Z = PS([0])


def S(e, term, lim=62):
    """sum over n < lim of q^e(n) * term(n), skipping terms of order >= N"""
    return sum((q ** e(n) * term(n) for n in range(lim) if e(n) < N), Z)


def theta(e, sign=lambda n: 1, rng=range(-40, 41)):
    c = [0] * N
    for n in rng:
        if 0 <= e(n) < N:
            c[e(n)] += sign(n)
    return PS(c)


def cyc(n, s):
    """prod_{k<=n} (1 + s q^k + q^2k), s rational"""
    r = PS([1])
    for k in range(1, n + 1):
        r = r * (1 + s * q ** k + q ** (2 * k))
    return r


def neg(s):
    """q -> -q"""
    return PS([(-1) ** m * c for m, c in enumerate(s.c)])


class QS:
    """a + b sqrt(d), a and b power series"""

    def __init__(s, a, b, d):
        s.a, s.b, s.d = PS._lift(a), PS._lift(b), d

    def _l(s, o):
        return o if isinstance(o, QS) else QS(o, 0, s.d)

    def __add__(s, o):
        o = s._l(o)
        return QS(s.a + o.a, s.b + o.b, s.d)

    def __sub__(s, o):
        o = s._l(o)
        return QS(s.a - o.a, s.b - o.b, s.d)

    def __mul__(s, o):
        o = s._l(o)
        return QS(s.a * o.a + s.d * (s.b * o.b), s.a * o.b + s.b * o.a, s.d)

    def inv(s):
        n = (s.a * s.a - s.d * (s.b * s.b)).inv()
        return QS(s.a * n, -(s.b * n), s.d)

    def __truediv__(s, o):
        return s * s._l(o).inv()


def cycQ(n, d):
    """prod_{k<=n} (1 + sqrt(d) q^k + q^2k)"""
    r = QS(1, 0, d)
    for k in range(1, n + 1):
        r = r * QS(1 + q ** (2 * k), q ** k, d)
    return r


def gQ(d):
    """1 + sum_{n>=1} q^(n^2) / prod_{k<=n} (1 + sqrt(d) q^k + q^2k)"""
    t = QS(1, 0, d)
    for n in range(1, 8):
        t = t + QS(q ** (n * n), 0, d) / cycQ(n, d)
    return t


E = lambda m=1: qpoch(q ** m, None, q ** m)
phi_m = lambda: theta(lambda n: n * n, lambda n: (-1) ** n)            # 1 - 2q + 2q^4 - ...
tri = lambda: theta(lambda n: n * (n + 1) // 2, rng=range(0, 40))      # 1 + q + q^3 + q^6 + ...
# 1 - q - q^3 + q^6 + q^10 - - + + : sign (-1)^ceil(n/2) on q^(n(n+1)/2)
num4 = lambda: theta(lambda n: n * (n + 1) // 2, lambda n: (-1) ** ((n + 1) // 2), rng=range(0, 40))


def c01():
    lhs = S(lambda n: n * n, lambda n: 1 / cyc(n, 1))
    br = S(lambda n: n * n, lambda n: (-1) ** n * qpoch(q, n, q ** 2) / qpoch(-q, 2 * n))
    pent = theta(lambda n: n * (3 * n + 1) // 2)                       # 1 + q + q^2 + q^5 + q^7 + ...
    return lhs, Fr(3, 2) * br - Fr(1, 2) * phi_m() ** 2 / pent


def c02():
    lhs = S(lambda n: n * n, lambda n: 1 / cyc(n, -1))
    f = S(lambda n: n * n, lambda n: 1 / qpoch(-q, n) ** 2)
    th3 = theta(lambda n: 3 * n * n, lambda n: (-1) ** n)
    return lhs, Fr(1, 4) * f + Fr(3, 4) * th3 ** 2 / E()


def c03():
    # q -> q^3
    def den(n):
        r = PS([1])
        for k in range(1, 3 * n + 2):
            if k % 3:
                r = r * (1 + q ** k)
        return r
    lhs = S(lambda n: 3 * n * n, lambda n: 1 / den(n))
    f3 = S(lambda n: 3 * n * n, lambda n: 1 / qpoch(-q ** 3, n, q ** 3) ** 2)
    return lhs, 1 - Fr(1, 4) * f3 + Fr(1, 4) * phi_m() ** 2 / E(3)


def c04():
    # q -> q^8; most faithful reading, does NOT agree
    lhs = S(lambda n: 8 * n * n, lambda n: 1 / (qpoch(q, n + 1, q ** 8) * qpoch(q ** 7, n, q ** 8)))
    om = S(lambda n: 8 * n * (n + 1), lambda n: 1 / qpoch(q ** 4, n + 1, q ** 8) ** 2)
    return lhs, Fr(1, 2) + Fr(1, 2) * q * om + Fr(1, 2) * tri() ** 2 / E(8)


def _c06():
    f1 = S(lambda n: n * n, lambda n: 1 / cyc(n, -1))
    f2 = S(lambda n: n * n, lambda n: 1 / cyc(n, 1))
    lhs = QS(Fr(1, 2), Fr(1, 2), 3) * neg(f1) + QS(Fr(1, 2), Fr(1, 6), 3) * neg(f2)
    prod = num4() * E(4) / E(6)
    rhs = gQ(3) + QS(0, Fr(2, 3), 3) * QS(prod, 0, 3) / cycQ(60, 3)    # 2/sqrt3 = (2/3) sqrt3
    return lhs, rhs


def _c08():
    # f(iq) = A + iB with A (even n) and B (odd n) real; LHS = (1 + sqrt2/2) A - (sqrt2/2) B
    def di(n):
        r = PS([1])
        for k in range(1, n + 1):
            r = r * (1 + (-1) ** k * q ** (2 * k))
        return r
    A = S(lambda n: 4 * n * n, lambda n: 1 / di(2 * n))
    B = S(lambda n: (2 * n + 1) ** 2, lambda n: 1 / di(2 * n + 1))
    lhs = QS(1, Fr(1, 2), 2) * A - QS(0, Fr(1, 2), 2) * B
    prod = num4() * qpoch(-q ** 2, None, q ** 4)                       # (1+q^2)(1+q^6)(1+q^10)...
    rhs = gQ(2) + QS(0, Fr(1, 2), 2) * QS(prod, 0, 2) / cycQ(60, 2)    # 1/sqrt2 = (1/2) sqrt2
    return lhs, rhs


_cache = {}


def _get(name, fn):
    if name not in _cache:
        _cache[name] = fn()
    return _cache[name]


CHECKS = {
    "p017-01": c01,
    "p017-02": c02,
    "p017-03": c03,
    "p017-04": c04,
    "p017-07": lambda: tuple(x.a for x in _get("c06", _c06)),
    "p017-07b": lambda: tuple(x.b for x in _get("c06", _c06)),
    "p017-09": lambda: tuple(x.a for x in _get("c08", _c08)),
    "p017-09b": lambda: tuple(x.b for x in _get("c08", _c08)),
}
