"""Exact checks for lost-notebook manuscript page 053 (image lost_nb_p-089.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
q is Ramanujan's x. Every series is built from the general term stated under "Reading:" in
pages/p053.md, with enough terms that truncation at q^60 is exact. Free parameters are set to rational
values; identities in fractional powers of x are checked after x -> x^M; integrals are checked in
differentiated form (x d/dx of both sides) where that is an exact reformulation.
Ids ending in a letter that are not in the ledger are alternative (not-as-written) forms quoted in notes.
A finite agreement is evidence for the reading, not a proof.
"""
from fractions import Fraction as F
from math import gcd
from qcheck import PS, q, qpoch, agree

N = 60


def qp(e):
    """q^e (zero if e >= N)."""
    return PS([0] * e + [1]) if 0 <= e < N else PS([0])


def rf(a, b, sa=1, sb=1):
    """Ramanujan's f(sa*q^a, sb*q^b) = sum_n (sa q^a)^(n(n+1)/2) (sb q^b)^(n(n-1)/2), a, b >= 0, a+b > 0."""
    c = [F(0)] * N
    for n in range(-130, 131):
        e = a * n * (n + 1) // 2 + b * n * (n - 1) // 2
        if 0 <= e < N:
            c[e] += F(sa) ** (n * (n + 1) // 2) * F(sb) ** (n * (n - 1) // 2)
    return PS(c)


def R(a, b):
    """f(-q^a, -q^b)."""
    return rf(a, b, -1, -1)


def fm(m=1):
    """f(-q^m) = (q^m; q^m)_infinity."""
    return rf(m, 2 * m, -1, -1)


def phi(m=1, s=1):
    """phi(s q^m) = sum_n s^n q^(m n^2)."""
    return rf(m, m, s, s)


def psi(m=1):
    """psi(q^m) = sum_{n>=0} q^(m n(n+1)/2)."""
    return rf(m, 3 * m)


def eis(k, coef, m=1):
    """1 + coef * sum_{n>=1} n^k q^(mn)/(1-q^(mn))."""
    c = [F(0)] * N
    c[0] = F(1)
    for n in range(1, N):
        for j in range(1, N):
            if m * n * j < N:
                c[m * n * j] += F(coef) * n ** k
    return PS(c)


def nroot(s, n):
    """n-th root (constant term 1) of a series with constant term 1, exact, coefficient by coefficient."""
    assert s.c[0] == 1
    r = PS([1])
    for _ in range(7):                      # Newton, doubles the number of exact coefficients
        r = ((n - 1) * r + s / r ** (n - 1)) * F(1, n)
    return r


def deriv(s):
    """x d/dx."""
    return PS([i * x for i, x in enumerate(s.c)])


def rrcf(m=1, K=60):
    """1/(1 + q^m/(1 + q^2m/(1 + ...))) evaluated literally as a continued fraction."""
    t = PS([1])
    for k in range(K, 0, -1):
        t = 1 + qp(m * k) / t
    return 1 / t


class LP:
    """Laurent polynomial in two symbols u, v: {(a, b): coefficient}."""

    def __init__(self, d=None):
        self.d = {k: F(c) for k, c in (d or {}).items() if c}

    @staticmethod
    def lift(x):
        return x if isinstance(x, LP) else LP({(0, 0): x})

    def __add__(self, o):
        o = LP.lift(o)
        d = dict(self.d)
        for k, c in o.d.items():
            d[k] = d.get(k, 0) + c
        return LP(d)

    __radd__ = __add__

    def __neg__(self):
        return LP({k: -c for k, c in self.d.items()})

    def __sub__(self, o):
        return self + (-LP.lift(o))

    def __rsub__(self, o):
        return LP.lift(o) - self

    def __mul__(self, o):
        o = LP.lift(o)
        d = {}
        for (a, b), c in self.d.items():
            for (a2, b2), c2 in o.d.items():
                k = (a + a2, b + b2)
                d[k] = d.get(k, 0) + c * c2
        return LP(d)

    __rmul__ = __mul__

    def __pow__(self, n):
        if n < 0:
            assert len(self.d) == 1      # only monomials are inverted
            ((a, b), c), = self.d.items()
            return LP({(-a * -n, -b * -n): 1 / c ** -n})
        r = LP({(0, 0): 1})
        for _ in range(n):
            r = r * self
        return r


SU, SV = LP({(1, 0): 1}), LP({(0, 1): 1})


def lp_eval(sides, U, V, eu, ev):
    """Evaluate Laurent polynomials at u = x^eu * U(x), v = x^ev * V(x) (U, V series with constant term 1,
    eu, ev rational). Substitutes x -> q^M to make every exponent an integer and multiplies every side by the
    same power of q so that no negative power remains. Returns the list of series."""
    eu, ev = F(eu), F(ev)
    exps = [a * eu + b * ev for s in sides for (a, b) in s.d]
    lo = min(exps)
    M = 1
    for e in exps:
        M = M * (e - lo).denominator // gcd(M, (e - lo).denominator)
    Um, Vm = U.subs_pow(M), V.subs_pow(M)
    Ui, Vi = 1 / Um, 1 / Vm
    out = []
    for s in sides:
        tot = PS([0])
        for (a, b), c in s.d.items():
            e = int((a * eu + b * ev - lo) * M)
            if e < N:
                tot = tot + c * qp(e) * (Um ** a if a >= 0 else Ui ** -a) * (Vm ** b if b >= 0 else Vi ** -b)
        out.append(tot)
    return out


class Q5:
    """Series with coefficients in Q(sqrt5): r + s*sqrt5, r and s rational series."""

    def __init__(self, r, s=0):
        self.r, self.s = PS._lift(r), PS._lift(s)

    @staticmethod
    def lift(x):
        return x if isinstance(x, Q5) else Q5(x)

    def __add__(self, o):
        o = Q5.lift(o)
        return Q5(self.r + o.r, self.s + o.s)

    __radd__ = __add__

    def __sub__(self, o):
        o = Q5.lift(o)
        return Q5(self.r - o.r, self.s - o.s)

    def __mul__(self, o):
        o = Q5.lift(o)
        return Q5(self.r * o.r + 5 * self.s * o.s, self.r * o.s + self.s * o.r)

    __rmul__ = __mul__


def also(primary, *others):
    """Run the primary check and return its pair; the other checks (other parameter values, the other
    component of an identity over Q(sqrt5), ...) must agree on all N coefficients or the check fails."""
    pair = primary()
    for o in others:
        lo, ro = o()
        assert agree(lo, ro) == N, "secondary check disagrees"
    return pair


def _uv():
    """U, V with u = x^(1/5) U(x), v = x^(2/5) V(x) (Rogers-Ramanujan fractions in x and x^2)."""
    return rrcf(1), rrcf(2)


def c02():
    # x -> x^5:  psi(x)/psi(x^25) = (1-k)/(U V) + x (1+k)/V + x^3,  u = x U(x^5), v = x^2 V(x^5), k = u v^2
    U, V = rrcf(5), rrcf(10)
    k = qp(5) * U * V * V
    return psi(1) / psi(25), (1 - k) / (U * V) + q * (1 + k) / V + qp(3)


def _v15():
    return q * fm(3) ** 2 * fm(15) ** 2 / (fm(1) ** 2 * fm(5) ** 2)


def c04():
    # x d/dx of both sides. With w = (1-3v)/(1+3v), T = tan(phi/2) = w/sqrt5:
    # d(rhs) = -(1/5) * 10 dw / sqrt(5(5+w^2)^2 - 36 w^2); the radicand is 144 at x = 0.
    v = _v15()
    w = (1 - 3 * v) / (1 + 3 * v)
    rad = (5 * (5 + w * w) ** 2 - 36 * w * w) * F(1, 144)
    return q * fm(1) * fm(3) * fm(5) * fm(15), -2 * deriv(w) / (12 * nroot(rad, 2))


def c05():
    # x d/dx: (8/5) psi^5(x)/psi(x^5) = 8/5 + 2 xU'/U + 3 xV'/V + 10 x k'/(1 - 4k - k^2), k = u v^2 = x U V^2
    U, V = _uv()
    k = q * U * V * V
    return F(8, 5) * psi(1) ** 5 / psi(5), F(8, 5) + 2 * deriv(U) / U + 3 * deriv(V) / V + 10 * deriv(k) / (1 - 4 * k - k * k)


def _abc7(ink=False):
    """f^7(-x)/f(-x^7), x f^3(-x) f^3(-x^7), x^2 f^7(-x^7)/f(-x).
    ink=True: third term with the denominator f(-x^7) that is written on the page in p053-06, -07, -08."""
    return fm(1) ** 7 / fm(7), q * fm(1) ** 3 * fm(7) ** 3, qp(2) * fm(7) ** 7 / (fm(7) if ink else fm(1))


def _cbrt7():
    a, b, c = _abc7()
    return nroot(a + 13 * b + 49 * c, 3)


def c06(ink=False):
    a, b, c = _abc7(ink)
    return eis(3, 240), (a + 5 * 49 * b + 7 ** 4 * c) * _cbrt7()


def c07(ink=False):
    a, b, c = _abc7(ink)
    return eis(3, 240, 7), (a + 5 * b + c) * _cbrt7()


def _conj7(al, be, ink=False):
    """(a + al*b + be*c)(a + al'*b + be'*c) for al = (r, s) meaning r + s*sqrt7, be likewise."""
    a, b, c = _abc7(ink)
    tr = lambda z: 2 * z[0]
    nm = lambda z: z[0] * z[0] - 7 * z[1] * z[1]
    cross = 2 * (al[0] * be[0] - 7 * al[1] * be[1])          # al*be' + al'*be
    return a * a + tr(al) * a * b + nm(al) * b * b + tr(be) * a * c + cross * b * c + nm(be) * c * c


def c08(ink=False):
    return eis(5, -504), _conj7((F(-49 * 5), F(-49 * 2)), (F(-343 * 21), F(-343 * 8)), ink)


def c09():
    return eis(5, -504, 7), _conj7((F(7), F(2)), (F(21), F(8)))


def c10():
    U, V = _uv()
    k = q * U * V * V
    return k * (1 - k) ** 2, q * U ** 5 * (1 + k) ** 2          # k((1-k)/(1+k))^2 = u^5


def c10b():
    U, V = _uv()
    k = q * U * V * V
    return k * k * (1 + k), qp(2) * V ** 5 * (1 - k)            # k^2 (1+k)/(1-k) = v^5


def _k():
    U, V = _uv()
    return q * U * V * V


def c11():
    k = _k()
    return k * (1 + k - k * k) ** 5, q * qpoch(-q) ** 24 * (1 - k * k) * (1 - 4 * k - k * k) ** 5


def c12():
    k = _k()
    return k ** 5 * (1 + k - k * k), qp(5) * qpoch(-qp(5), None, qp(5)) ** 24 * (1 - k * k) ** 5 * (1 - 4 * k - k * k)


def c14():
    # x d/dx, with s = sqrt(v) = x f(-x)f(-x^35)/(f(-x^5)f(-x^7)) and t = s^2 in the integral:
    # x^2 f(-x)f(-x^5)f(-x^7)f(-x^35) = s * (x s') / sqrt((1+s-s^2)(1-5s-9s^3-5s^5-s^6))
    s = q * fm(1) * fm(35) / (fm(5) * fm(7))
    P = (1 + s - s * s) * (1 - 5 * s - 9 * s ** 3 - 5 * s ** 5 - s ** 6)
    return qp(2) * fm(1) * fm(5) * fm(7) * fm(35), s * deriv(s) / nroot(P, 2)


def _leg7(n):
    return {0: 0, 1: 1, 2: 1, 4: 1, 3: -1, 5: -1, 6: -1}[n % 7]


def _lam(k):
    """sum_n (n/7) n^k x^n/(1-x^n)."""
    c = [F(0)] * N
    for n in range(1, N):
        for j in range(1, N):
            if n * j < N:
                c[n * j] += _leg7(n) * n ** k
    return PS(c)


def c15():
    a, b, c = _abc7()
    return 8 * a + 49 * b, 8 - 7 * _lam(2)


def c16():
    a, b, c = _abc7()
    cc = [F(0)] * N
    for n in range(1, N):
        for m in range(1, N):
            if n * m < N:
                cc[n * m] += _leg7(n) * m * m                 # sum_n (n/7) sum_m m^2 x^(mn)
    return 8 * c + b, PS(cc)


def c17():
    return _cbrt7(), 1 + 2 * _lam(0)


CHECKS = {"p053-02": c02, "p053-04": c04, "p053-05": c05, "p053-06": lambda: c06(True), "p053-07": lambda: c07(True),
          "p053-08": lambda: c08(True),      # as written: third term over f(-x^7)
          "p053-06b": c06, "p053-07b": c07, "p053-08b": c08,   # third term over f(-x) (not as written)
          "p053-09": c09, "p053-10": lambda: also(c10, c10b), "p053-11": c11, "p053-12": c12, "p053-14": c14,
          "p053-15": c15, "p053-16": c16, "p053-17": c17}
