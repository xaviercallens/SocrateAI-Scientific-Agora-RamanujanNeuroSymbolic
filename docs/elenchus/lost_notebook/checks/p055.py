"""Exact checks for lost-notebook manuscript page 055 (image lost_nb_p-091.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
q is Ramanujan's x. Every series is built from the general term stated under "Reading:" in
pages/p055.md, with enough terms that truncation at q^60 is exact. Free parameters are set to rational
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


u, v = SU, SV
uv, a, b = u * v, u * v ** -1, v * u ** -1          # a = u/v, b = v/u
s = a + b


def rel(l, r, U, V, eu, ev):
    L, Rr = lp_eval([LP.lift(l), LP.lift(r)], U, V, eu, ev)
    return L, Rr


def B1(n):
    """u = f(-x)/(x^(1/6) f(-x^5)), v = f(-x^n)/(x^(n/6) f(-x^5n))."""
    return fm(1) / fm(5), fm(n) / fm(5 * n), F(-1, 6), F(-n, 6)


def B2(n):
    """x = y^5: u^2 = f(-y)/(y f(-y^25)), v^2 = f(-y^n)/(y^n f(-y^25n))."""
    return nroot(fm(1) / fm(25), 2), nroot(fm(n) / fm(25 * n), 2), F(-1, 2), F(-n, 2)


def B4(n):
    """u = f(-x)/(x^((n-1)/24) f(-x^n)), v = f(-x^5)/(x^(5(n-1)/24) f(-x^5n))."""
    return fm(1) / fm(n), fm(5) / fm(5 * n), F(-(n - 1), 24), F(-5 * (n - 1), 24)


def B5(n):
    """u = f(-x^n)/(x^((5-n)/24) f(-x^5)), v = f(-x)/(x^((5n-1)/24) f(-x^5n))."""
    return fm(n) / fm(5), fm(1) / fm(5 * n), F(-(5 - n), 24), F(-(5 * n - 1), 24)


def c14():
    G = sum(qp(n * n) / qpoch(q, n) for n in range(9))
    H = sum(qp(n * n + n) / qpoch(q, n) for n in range(9))
    return G ** 11 * H, 1 + 11 * q * G ** 6 * H ** 6 + q * q * G * H ** 11


CHECKS = {
    "p055-02": lambda: rel(uv + 5 * uv ** -1, a ** 3 + b ** 3, *B1(2)),
    "p055-03": lambda: rel(uv ** 3 + 125 * uv ** -3, -(a ** 6 - b ** 6) - 9 * (a ** 3 + b ** 3), *B1(3)),
    # both sides multiplied by (u/v + v/u) to clear the last term 4/(u/v + v/u)
    "p055-04": lambda: rel((uv ** 3 + 125 * uv ** -3) * s,
                           (a ** 5 + b ** 5 - 8 * (a ** 3 + b ** 3) + 4 * s) * s + 4, *B1(4)),
    "p055-05": lambda: rel(uv ** 2 + 25 * uv ** -2 + 5 * (uv + 5 * uv ** -1) + 15, b ** 3, *B1(5)),
    "p055-06": lambda: rel(uv ** 3 + 125 * uv ** -3,
                           -(a ** 4 - b ** 4) - 7 * (a ** 3 + b ** 3) - 7 * (a ** 2 - b ** 2) + 14 * s, *B1(7)),
    "p055-08": lambda: rel(uv + 5 * uv ** -1, a ** 3 + b ** 3 - 2 * s, *B2(2)),
    # as written (second reader): (u/v)^2 + (v/u)^2 - 6(u/v + v/u) - 9
    "p055-09": lambda: rel(uv ** 2 + 25 * uv ** -2 + 3 * s * (uv + 5 * uv ** -1), a ** 2 + b ** 2 - 6 * s - 9, *B2(3)),
    # first reader's transcription, exponents 4, 4 (not what the ink has)
    "p055-09c": lambda: rel(uv ** 2 + 25 * uv ** -2 + 3 * s * (uv + 5 * uv ** -1), a ** 4 + b ** 4 - 6 * s - 9, *B2(3)),
    # not as written: -6{(u/v)^2 + (v/u)^2}; referred to in the note of p055-09
    "p055-09b": lambda: rel(uv ** 2 + 25 * uv ** -2 + 3 * s * (uv + 5 * uv ** -1),
                            a ** 4 + b ** 4 - 6 * (a ** 2 + b ** 2) - 9, *B2(3)),
    "p055-12": c14,
    "p055-14": lambda: rel(uv ** 2 + 4 * uv ** -2, b ** 3 - a ** 3, *B4(2)),
    "p055-15": lambda: rel(uv ** 2 + 9 * uv ** -2 + 5, b ** 3 - a ** 3, *B4(3)),
    "p055-16": lambda: rel(uv ** 2 + 16 * uv ** -2, b ** 3 + a ** 3 - 5 * s, *B4(4)),
    "p055-17": lambda: rel(uv ** 2 + 25 * uv ** -2 + 5 * (uv + 5 * uv ** -1) + 15, b ** 3, *B4(5)),
    "p055-18": lambda: rel(uv ** 2 + 49 * uv ** -2 - 5, b ** 3 - a ** 3 - 5 * (b ** 2 + a ** 2), *B4(7)),
    "p055-20": lambda: rel(uv - 5 * uv ** -1, b ** 2 - 4 * a ** 2, *B5(2)),
    "p055-21": lambda: rel(uv ** 3 - 125 * uv ** -3, b ** 4 - 81 * a ** 4 + b ** 2 - 9 * a ** 2, *B5(3)),
}
