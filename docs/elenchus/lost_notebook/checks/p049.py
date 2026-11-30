"""Exact checks for lost-notebook manuscript page 049 (image lost_nb_p-085.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
q is Ramanujan's x. Every series is built from the general term stated under "Reading:" in
pages/p049.md, with enough terms that truncation at q^60 is exact. Free parameters are set to rational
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


def rr_coeffs(n, inverse=False):
    """First n coefficients (plain integers) of u = (x,x^4;x^5)_inf/(x^2,x^3;x^5)_inf, the product form of
    1/(1 + x/(1 + x^2/(1 + ...))) (Rogers-Ramanujan); inverse=True gives v = 1/u."""
    c = [0] * n
    c[0] = 1
    num, den = ((2, 3), (1, 4)) if inverse else ((1, 4), (2, 3))
    for k in range(1, n):
        if k % 5 in num:
            for i in range(n - 1, k - 1, -1):
                c[i] -= c[i - k]
        if k % 5 in den:
            for i in range(k, n):
                c[i] += c[i - k]
    return c


# u_n and v_n as read from the table of the page, n = 0..100 (u_0 = v_0 = 1 are not in the table).
# Readings of overwritten cells: u_7 = 1, u_59 = -57 (see pages/p049.md).
# As written in the ink and wrong: u_98 = -59 (second reader; exact -58), v_94 = -123 (exact -137).
TU = [
    1, -1, 1, 0, -1, 1, -1, 1, 0, -1, 2, -3, 2, 0, -2, 4, -4, 3, -1, -3,
    6, -7, 5, 0, -5, 9, -10, 7, -1, -7, 14, -16, 11, -1, -11, 20, -22, 16, -2, -15,
    29, -33, 23, -2, -23, 41, -45, 32, -4, -30, 57, -64, 45, -4, -43, 78, -86, 60, -7, -57,
    107, -119, 83, -8, -79, 143, -157, 110, -12, -103, 191, -212, 147, -14, -139, 253, -277, 193, -22, -180,
    332, -366, 254, -25, -238, 432, -473, 328, -35, -305, 561, -616, 426, -43, -397, 720, -787, 545, -59, -504,
    923,
]
TV = [
    1, 1, 0, -1, 0, 1, 1, -1, -2, 0, 2, 2, -1, -3, -1, 3, 3, -2, -5, -1,
    6, 5, -3, -8, -2, 8, 7, -5, -12, -2, 13, 12, -7, -18, -4, 18, 16, -11, -26, -5,
    27, 24, -14, -37, -8, 37, 33, -21, -52, -10, 53, 47, -29, -72, -15, 71, 63, -40, -98, -19,
    99, 88, -53, -133, -27, 131, 115, -73, -178, -35, 177, 156, -95, -236, -48, 232, 204, -127, -311, -61,
    308, 270, -165, -407, -82, 397, 348, -216, -528, -104, 519, 455, -277, -682, -123, 664, 580, -359, -875, -172,
    855,
]
U1000 = [5993121914765, -6350438492321, 4250929592570, -425926536804, -3696977344774]   # u_1000 .. u_1004
V1000 = [5610128323077, 4746999287152]                                                     # v_1000, v_1001


def c03():
    return rrcf(), PS(TU[:N])                       # the continued fraction itself, coefficients 0..59


def c04():
    return 1 / rrcf(), PS(TV[:N])


def c05():
    return PS(rr_coeffs(101)[41:]), PS(TU[41:])     # coefficients 41..100 (60 of them), product form


def c05b():
    # not as written: u_98 = -58 instead of the -59 of the ink
    t = list(TU)
    t[98] = -58
    return PS(rr_coeffs(101)[41:]), PS(t[41:])


def c06():
    return PS(rr_coeffs(101, True)[41:]), PS(TV[41:])


def c08():
    return PS(rr_coeffs(1005)[1000:] + rr_coeffs(1002, True)[1000:]), PS(U1000 + V1000)


CHECKS = {"p049-03": c03, "p049-04": c04, "p049-05": c05, "p049-05b": c05b, "p049-06": c06, "p049-08": c08}
