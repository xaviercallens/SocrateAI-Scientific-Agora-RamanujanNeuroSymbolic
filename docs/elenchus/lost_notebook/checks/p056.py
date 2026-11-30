"""Exact checks for lost-notebook manuscript page 056 (image lost_nb_p-092.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
q is Ramanujan's x. Every series is built from the general term stated under "Reading:" in
pages/p056.md, with enough terms that truncation at q^60 is exact. Free parameters are set to rational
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


def _fr():
    ps, ps5 = psi(1), psi(5)
    return (ps ** 2 - 5 * q * ps5 ** 2) / (ps ** 2 - q * ps5 ** 2)


def c01():
    return fm(1) ** 3 / fm(5) ** 3, psi(1) / psi(5) * _fr()


def c02():
    return fm(2) ** 6 / fm(10) ** 6, psi(1) ** 4 / psi(5) ** 4 * _fr()


def c03():
    # cleared of the pole: f^3(-x^2)/f^3(-x^10) * (phi^2(x) - phi^2(x^5)) = x phi(x)/phi(x^5) (5 phi^2(x^5) - phi^2(x))
    ph, ph5 = phi(1), phi(5)
    return fm(2) ** 3 / fm(10) ** 3 * (ph ** 2 - ph5 ** 2), q * ph / ph5 * (5 * ph5 ** 2 - ph ** 2)


def c04(literal=True):
    pm, pm5 = phi(1, -1), phi(5, -1)
    num = (5 * pm ** 2 - pm5 ** 2) if literal else (5 * pm5 ** 2 - pm ** 2)
    return fm(1) ** 6 / fm(5) ** 6 * (pm5 ** 2 - pm ** 2) * pm5 ** 4, q * pm ** 4 * num


def _k():
    U, V = rrcf(1), rrcf(2)
    return q * U * V * V, U, V


def c05():
    k, U, V = _k()
    return k * (1 - k) ** 2, q * U ** 5 * (1 + k) ** 2


def c05b():
    k, U, V = _k()
    return k * k * (1 + k), qp(2) * V ** 5 * (1 - k)


def c06():
    k, U, V = _k()
    return (1 - k * k + k) * q * psi(5) ** 2, psi(1) ** 2 * k


def _pr(minus=(), plus=(), mod=20):
    r = PS([1])
    for j in range(1, N):
        if j % mod in minus:
            r = r * (1 - qp(j))
        if j % mod in plus:
            r = r * (1 + qp(j))
    return r


def c07():
    return psi(2) + q * psi(10), fm(10) / _pr((1, 9, 11, 19), (3, 7, 13, 17))


def c08():
    return phi(1) + phi(5), 2 * rf(1, 9) * _pr((8, 12)) / _pr((4, 16))


def c09():
    return phi(1) - phi(5), 2 * q * rf(3, 7) * _pr((4, 16)) / _pr((8, 12))


def c10():
    return psi(2) + q * psi(10), rf(2, 8) * _pr((2, 3, 7, 8), mod=10) / _pr((1, 4, 6, 9), mod=10)


def c11():
    return psi(2) - q * psi(10), rf(4, 6) * _pr((1, 4, 6, 9), mod=10) / _pr((2, 3, 7, 8), mod=10)


AL, BE = (F(-1, 2), F(1, 2)), (F(1, 2), F(1, 2))        # (sqrt5-1)/2 and (sqrt5+1)/2 as (rational, sqrt5 part)


def _quad(c, n, sign):
    """1 + sign*c*x^n + x^2n in Q(sqrt5)."""
    return Q5(1 + sign * c[0] * qp(n) + qp(2 * n), sign * c[1] * qp(n))


def _c12():
    # (psi(x^2) - sqrt5 x psi(x^10)) * prod_{n odd} (1 + al x^n + x^2n)(1 + be x^n + x^2n) = (x^2; x^2)_inf
    P = Q5(1)
    for n in range(1, N, 2):
        P = P * _quad(AL, n, 1) * _quad(BE, n, 1)
    return Q5(psi(2), -1 * q * psi(10)) * P


def c12():
    return _c12().r, fm(2)


def c12b():
    # sqrt5 part: must vanish identically; returned shifted by the rational identity so that the check is not empty
    z = _c12()
    return z.r + z.s, fm(2)


def _c13():
    # (phi(x) + sqrt5 phi(x^5)) * prod_n (1 - c_n x^n + x^2n) = (1 + sqrt5)(x^2; x^2)_inf, c_n = al (n odd), be (n even)
    P = Q5(1)
    for n in range(1, N):
        P = P * _quad(AL if n % 2 else BE, n, -1)
    return Q5(phi(1), phi(5)) * P


def c13():
    return _c13().r, fm(2)


def c13b():
    return _c13().s, fm(2)


def c16():
    # y = sqrt(x): U(y) (y sqrt(K) + sqrt(1+k-k^2)) = K^(1/10) (1+k)^(4/5) (1-k)^(1/5), k = k(y^2) = y^2 K
    k, U, V = _k()
    K = U * V * V
    ky, Ky = k.subs_pow(2), K.subs_pow(2)
    return U * (q * nroot(Ky, 2) + nroot(1 + ky - ky * ky, 2)), \
        nroot(Ky, 10) * nroot(1 + ky, 5) ** 4 * nroot(1 - ky, 5)


def c17(extra=False):
    # x^(4/5)/(1 + x^4/(1 + x^8/...)) = 2 k^(4/5)/(sqrt(1-k^2) + sqrt(1-4k-k^2)):
    # U(x^4) (sqrt(1-k^2) + sqrt(1-4k-k^2)) = 2 K^(4/5)   [extra: times ((1-k)/(1+k))^(1/10)]
    k, U, V = _k()
    K = U * V * V
    rhs = 2 * nroot(K, 5) ** 4
    if extra:
        rhs = rhs * nroot((1 - k) / (1 + k), 10)
    return U.subs_pow(4) * (nroot(1 - k * k, 2) + nroot(1 - 4 * k - k * k, 2)), rhs


def c14b():
    # Second reader's interpretation of p056-14 (NOT the statement as written; ledger status NOT_CHECKED):
    # Q(x) = x f^6(-x^5)/f^6(-x), F = R, the mark before Q(x^(1/5))/Q(x) a tick and not a root sign, and
    # 'change sqrt5 to -sqrt5' meaning: multiply by the conjugate expression. Since
    # {F^(-5/2) + al^5 F^(5/2)}{F^(-5/2) + be^5 F^(5/2)} = F^-5 - 11 - F^5 for al, be = (-1 ± sqrt5)/2, this reads
    # Q(x^(1/5))/Q(x) = (R(x)^-5 - 11 - R(x)^5)/(R(x^(1/5))^-5 - 11 - R(x^(1/5))^5); after x -> x^5 and clearing:
    # f^12(-x^5) U(x^5)^5 (1 - 11 x U^5 - x^2 U^10) = (1 - 11 x^5 U(x^5)^5 - x^10 U(x^5)^10) U^5 f^6(-x) f^6(-x^25).
    U, U5 = rrcf(1), rrcf(5)
    A = 1 - 11 * qp(5) * U5 ** 5 - qp(10) * U5 ** 10
    B = 1 - 11 * q * U ** 5 - qp(2) * U ** 10
    return fm(5) ** 12 * U5 ** 5 * B, A * U ** 5 * fm(1) ** 6 * fm(25) ** 6


CHECKS = {"p056-14b": c14b,
          "p056-01": c01, "p056-02": c02, "p056-03": c03,
          "p056-04": c04,                      # as written
          "p056-04b": lambda: c04(False),      # numerator 5 phi^2(-x^5) - phi^2(-x): not as written
          "p056-05": lambda: also(c05, c05b), "p056-06": c06, "p056-07": c07, "p056-08": c08, "p056-09": c09,
          "p056-10": c10, "p056-11": c11,
          "p056-12": lambda: also(c12, c12b),  # rational part; the sqrt5 part must vanish
          "p056-13": lambda: also(c13, c13b),  # rational part and sqrt5 part
          "p056-15": c16,
          "p056-16": c17,                      # as written
          "p056-16b": lambda: c17(True)}       # with an extra factor ((1-k)/(1+k))^(1/10): not as written
