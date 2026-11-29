"""Exact checks for lost-notebook manuscript page 050 (image lost_nb_p-086.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
q is Ramanujan's x. Every series is built from the general term stated under "Reading:" in
pages/p050.md, with enough terms that truncation at q^60 is exact. Free parameters are set to rational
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


def _dis(k, inverse=False):
    """sum_n w_{5n+k} x^n for w = u (or v = 1/u), 60 terms, from the product form."""
    return PS(rr_coeffs(5 * N + 5, inverse)[k::5][:N])


def _half(k, inverse=False):
    return PS(rr_coeffs(2 * N + 2, inverse)[k::2][:N])


def c01():
    return rrcf(), (R(4, 11) - q * R(1, 14)) / fm(5)


def c02():
    return 1 / rrcf(), (R(7, 8) + q * R(2, 13)) / fm(5)


def _pr(res, s=1):
    r = PS([1])
    for k in range(1, N):
        if k % 5 in res:
            r = r * (1 + s * qp(k))
    return r


CHECKS = {
    "p050-01": c01, "p050-02": c02,
    "p050-05": lambda: (_dis(0), (R(34, 41) + qp(3) * R(16, 59)) / fm(1)),
    "p050-06": lambda: (_dis(1), -1 * (R(31, 44) + qp(2) * R(19, 56)) / fm(1)),
    "p050-07": lambda: (_dis(2), (R(29, 46) + qp(7) * R(4, 71)) / fm(1)),
    "p050-08": lambda: (_dis(3), -1 * qp(3) * (R(14, 61) - q * R(11, 64)) / fm(1)),
    "p050-09": lambda: (_dis(4), -1 * (R(26, 49) + qp(8) * R(1, 74)) / fm(1)),
    "p050-10": lambda: (_dis(0, True), (R(37, 38) + qp(4) * R(13, 62)) / fm(1)),
    "p050-11": lambda: (_dis(1, True), (R(32, 43) + qp(6) * R(7, 68)) / fm(1)),
    "p050-12": lambda: (_dis(2, True), -1 * q * (R(23, 52) - qp(7) * R(2, 73)) / fm(1)),
    "p050-13": lambda: (_dis(3, True), -1 * (R(28, 47) + q * R(22, 53)) / fm(1)),
    "p050-14": lambda: (_dis(4, True), -1 * qp(2) * (R(17, 58) - qp(3) * R(8, 67)) / fm(1)),
    "p050-15": lambda: (_half(0), _pr((1, 4)) * fm(2) / phi(5, -1)),
    "p050-16": lambda: (_half(1), 1 / _pr((2, 3)) * fm(10) / phi(5, -1)),            # as written (no minus sign)
    "p050-16b": lambda: (_half(1), -1 / _pr((2, 3)) * fm(10) / phi(5, -1)),          # with a minus sign
    "p050-17": lambda: (1 / rrcf(), _pr((2, 3)) * fm(2) / phi(5, -1)),               # as written: v_0 + v_1 x + v_2 x^2
    "p050-17b": lambda: (_half(0, True), _pr((2, 3)) * fm(2) / phi(5, -1)),          # subscripts emended to 0, 2, 4
    "p050-18": lambda: (_half(1, True), -1 / _pr((1, 4)) * fm(10) / phi(5, -1)),     # as written (-1)
    "p050-18b": lambda: (_half(1, True), 1 / _pr((1, 4)) * fm(10) / phi(5, -1)),     # without the minus sign
    "p050-19": lambda: (fm(1) ** 2 * fm(5) ** 2,
                        (psi(1) ** 2 - q * psi(5) ** 2) * (psi(1) ** 2 - 5 * q * psi(5) ** 2)),
    "p050-20": lambda: (16 * q * fm(2) ** 2 * fm(10) ** 2,
                        (phi(1) ** 2 - phi(5) ** 2) * (5 * phi(5) ** 2 - phi(1) ** 2)),
    "p050-21": lambda: (fm(1) ** 10 / fm(5) ** 2 - 125 * qp(2) * fm(5) ** 10 / fm(1) ** 2,
                        F(25, 24) * eis(3, 240, 5) - F(1, 24) * eis(3, 240)),
    "p050-22": lambda: (eis(3, 240), fm(1) ** 10 / fm(5) ** 2 + 250 * q * fm(1) ** 4 * fm(5) ** 4
                        + 3125 * qp(2) * fm(5) ** 10 / fm(1) ** 2),
    "p050-23": lambda: (eis(3, 240, 5), fm(1) ** 10 / fm(5) ** 2 + 10 * q * fm(1) ** 4 * fm(5) ** 4
                        + 5 * qp(2) * fm(5) ** 10 / fm(1) ** 2),
}
