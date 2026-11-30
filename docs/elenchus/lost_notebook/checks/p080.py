"""Exact checks for lost notebook page 80 (image lost_nb_p-116.jpg). See pages/p080.md and ledger/p080.json."""
from fractions import Fraction as F

import qcheck
from qcheck import PS, q, qpoch, agree  # noqa: F401


# ---- helpers (exact; every series is truncated at q^(PS.N-1)) ----
def qp(e):
    """q^e, built at the current precision (zero series if e >= PS.N)."""
    return PS([0] * e + [1]) if 0 <= e < PS.N else PS([0])


def S(f, lo=0):
    """sum_{n>=lo} f(n); the orders of the terms increase with n, so the loop stops
    exactly at the first term (after the first) of order >= PS.N."""
    s, n = PS([0]), lo
    while True:
        t = PS._lift(f(n))
        if t.order() >= PS.N and n > lo:
            return s
        s, n = s + t, n + 1


def P(*res, base=5):
    """prod over the residues a of (q^a; q^base)_inf."""
    r = PS([1])
    for a in res:
        r = r * qpoch(qp(a), None, qp(base))
    return r


def theta(a, b):
    """Ramanujan's f(-q^a, -q^b) = sum_{n in Z} (-1)^n q^{a n(n+1)/2 + b n(n-1)/2}."""
    c = [0] * PS.N
    for n in range(-PS.N, PS.N + 1):
        e = (a * n * (n + 1) + b * n * (n - 1)) // 2
        if 0 <= e < PS.N:
            c[e] += (-1) ** n
    return PS(c)


def G():
    return P(1, 4).inv()          # Rogers-Ramanujan G(q) = 1/((q;q^5)(q^4;q^5))


def H():
    return P(2, 3).inv()          # H(q) = 1/((q^2;q^5)(q^3;q^5))


def Phi():
    """Ramanujan's phi(q) of page 77: -1 + sum_{n>=0} q^{5n^2}/((q;q^5)_{n+1} (q^4;q^5)_n)."""
    return S(lambda n: qp(5 * n * n) / (qpoch(qp(1), n + 1, qp(5)) * qpoch(qp(4), n, qp(5)))) - 1


def Psi():
    """-1 + sum_{n>=0} q^{5n^2}/((q^2;q^5)_{n+1} (q^3;q^5)_n)."""
    return S(lambda n: qp(5 * n * n) / (qpoch(qp(2), n + 1, qp(5)) * qpoch(qp(3), n, qp(5)))) - 1


# ---- series with coefficients in Q(sqrt5): x(q) + sqrt5 * y(q) ----
class K:
    def __init__(self, x, y=0):
        self.x, self.y = PS._lift(x), PS._lift(y)

    @staticmethod
    def lift(o):
        return o if isinstance(o, K) else K(o)

    def __add__(self, o):
        o = K.lift(o)
        return K(self.x + o.x, self.y + o.y)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.x, -self.y)

    def __sub__(self, o):
        return self + (-K.lift(o))

    def __mul__(self, o):
        o = K.lift(o)
        return K(self.x * o.x + 5 * (self.y * o.y), self.x * o.y + self.y * o.x)

    __rmul__ = __mul__

    def inv(self):
        d = (self.x * self.x - 5 * (self.y * self.y)).inv()
        return K(self.x * d, -(self.y * d))

    def __truediv__(self, o):
        return self * K.lift(o).inv()


def k5(a, b=0):
    """the constant a + b*sqrt5"""
    return K(PS([F(a)]), PS([F(b)]))


GOLD = (F(1, 2), F(1, 2))        # (sqrt5+1)/2
HALF = 30                        # coefficients of each part kept by enc()


def enc(s):
    """Encode x + sqrt5*y as one rational series: coefficient 2m is x_m, 2m+1 is y_m (m < 30).
    Two encoded series agree on all 60 coefficients iff the rational parts and the sqrt5 parts
    each agree on their first 30 coefficients."""
    s = K.lift(s)
    c = []
    for m in range(HALF):
        c += [s.x.c[m], s.y.c[m]]
    return PS(c)


_COMP = {}


def comp(r):
    """sum_m a_{5m+r} q^m (m < 30), where sum a_n q^n = F(q) =
    sum_{n>=0} q^{n^2} / prod_{k=1..n} (1 + ((sqrt5+1)/2) q^k + q^{2k})   (page 80).
    F is computed at a temporarily raised precision (5*30+5 terms), then the precision is restored."""
    if not _COMP:
        old = PS.N
        qcheck.set_precision(5 * HALF + 5)
        try:
            g = k5(*GOLD)
            s, den, n = K(1), K(1), 1
            while n * n < PS.N:
                den = den * (K(1) + g * K(qp(n)) + K(qp(2 * n)))
                s = s + K(qp(n * n)) / den
                n += 1
            for rr in range(5):
                _COMP[rr] = ([s.x.c[5 * m + rr] for m in range(HALF)], [s.y.c[5 * m + rr] for m in range(HALF)])
        finally:
            qcheck.set_precision(old)
    x, y = _COMP[r]
    return K(PS(x), PS(y))


def Aq():
    return P(5) * G() * G() / H()     # (1-q^2-q^3+...)/((1-q)^2(1-q^4)^2...) = (q^5;q^5) G^2/H


def Dq():
    return P(5) * H() * H() / G()     # (1-q-q^4+...)/((1-q^2)^2(1-q^3)^2...) = (q^5;q^5) H^2/G


def chi0():
    return S(lambda n: qp(n) / qpoch(qp(n + 1), n))


def chi1():
    return S(lambda n: qp(n) / qpoch(qp(n + 1), n + 1))


def T(a):
    """sum_{n>=0} a^{3n} q^{n(3n+1)/2} (1 - a^2 q^{2n+1}) = 1 - a^2 q + a^3 q^2 - a^5 q^5 + a^6 q^7 - ..."""
    return S(lambda n: a ** (3 * n) * qp(n * (3 * n + 1) // 2) * (1 - a * a * qp(2 * n + 1)))


def Th(a):
    return S(lambda n: (-1) ** n * a ** (2 * n) * qp(n * (n + 1) // 2))


def Sa(a):
    """sum_{n>=0} q^n / ((1+aq)...(1+aq^n) (1+q/a)...(1+q^n/a))"""
    return S(lambda n: qp(n) / (qpoch(-a * qp(1), n) * qpoch(-qp(1) / a, n)))


def c02(a):
    """As read: 2a * Sa(a)/(1+a) = a*T(a) + T(1/a)."""
    a = F(a)
    return 2 * a * Sa(a) / (1 + a), a * T(a) + T(1 / a)


def c02b(a):
    """Completed with the theta terms the page leaves out (hidden in the trailing dots, if at all)."""
    a = F(a)
    pr = qpoch(-a * qp(1)) * qpoch(-qp(1) / a)
    return 2 * a * Sa(a) / (1 + a), a * T(a) + T(1 / a) - (a * a * Th(a) + Th(1 / a)) / ((1 + a) * pr)


def c06():
    """a_0 + a_5 q + a_10 q^2 + ... = A(q) - ((5+sqrt5)/2) phi(q)"""
    return enc(comp(0)), enc(K(Aq()) - k5(F(5, 2), F(1, 2)) * K(Phi()))


def c07():
    """a_1 + a_6 q + ... = (q^5;q^5) G(q)"""
    return enc(comp(1)), enc(K(P(5) * G()))


def c08():
    """a_2 + a_7 q + ... = -((sqrt5+1)/2) (q^5;q^5) H(q)"""
    return enc(comp(2)), enc(k5(F(-1, 2), F(-1, 2)) * K(P(5) * H()))


def c10():
    """F(q) = 1 + sum_{n>=1} q^{n^2} prod_{k<=n} (1 - g q^k + g q^{2k} - q^{3k}) / (q^5;q^5)_n, g = (sqrt5+1)/2.
    Compared on the first 30 coefficients (rational and sqrt5 parts interleaved)."""
    g = k5(*GOLD)
    lhs, den, n = K(1), K(1), 1
    while n * n < HALF:
        den = den * (K(1) + g * K(qp(n)) + K(qp(2 * n)))
        lhs = lhs + K(qp(n * n)) / den
        n += 1
    rhs, num, n = K(1), K(1), 1
    while n * n < HALF:
        num = num * (K(1) - g * K(qp(n)) + g * K(qp(2 * n)) - K(qp(3 * n)))
        rhs = rhs + K(qp(n * n)) * num / K(qpoch(qp(5), n, qp(5)))
        n += 1
    return enc(lhs), enc(rhs)


CHECKS = {
    "p080-02": lambda: c02(2),
    "p080-02b": lambda: c02b(2),
    "p080-02c": lambda: c02b(-3),
    "p080-06": c06,
    "p080-07": c07,
    "p080-08": c08,
    "p080-10": c10,
}
