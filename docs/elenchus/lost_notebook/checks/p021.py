"""Exact checks for lost-notebook page 21 (image lost_nb_p-057.jpg).

Quotients of fifth-order mock theta functions by 1 + q + q^3 + q^6 + ..., and a two-variable
identity checked at a = 1/2, -2/3, 3. The three asymptotic formulas have no exact check.
"""
from fractions import Fraction as Fr
from qcheck import PS, q, qpoch, agree

N = 60
Z = PS([0])


def S(e, term, lim=62, start=0):
    """sum over start <= n < lim of q^e(n) * term(n), skipping terms of order >= N"""
    return sum((q ** e(n) * term(n) for n in range(start, lim) if e(n) < N), Z)


def theta(e, sign=lambda n: 1, rng=range(-40, 41)):
    c = [0] * N
    for n in rng:
        if 0 <= e(n) < N:
            c[e(n)] += sign(n)
    return PS(c)


def prodres(res, m, power=1):
    """prod over k >= 1 with k mod m in res of (1 - q^k)^power"""
    r = PS([1])
    for k in range(1, N):
        if k % m in res:
            r = r * (1 - q ** k)
    return r ** power


E = lambda m=1: qpoch(q ** m, None, q ** m)
_cache = {}


def memo(fn):
    def w():
        if fn.__name__ not in _cache:
            _cache[fn.__name__] = fn()
        return _cache[fn.__name__]
    return w


# the page-20 functions (phi and psi INCLUDE the "-1" of page 20)
@memo
def phi():
    return -1 + S(lambda n: 5 * n * n, lambda n: 1 / (qpoch(q, n + 1, q ** 5) * qpoch(q ** 4, n, q ** 5)), 10)


@memo
def psi():
    return -1 + S(lambda n: 5 * n * n, lambda n: 1 / (qpoch(q ** 2, n + 1, q ** 5) * qpoch(q ** 3, n, q ** 5)), 10)


@memo
def A():
    return theta(lambda n: n * (5 * n + 1) // 2, lambda n: (-1) ** n) / prodres((1, 4), 5, 2)


@memo
def D():
    return theta(lambda n: n * (5 * n + 3) // 2, lambda n: (-1) ** n) / prodres((2, 3), 5, 2)


@memo
def B():
    return E(5) / prodres((1, 4), 5)


@memo
def C():
    return E(5) / prodres((2, 3), 5)

tri = lambda: theta(lambda n: n * (n + 1) // 2, rng=range(0, 40))
psi1 = lambda: S(lambda n: n * (n + 1) // 2, lambda n: qpoch(-q, n))             # 1 + q(1+q) + q^3(1+q)(1+q^2) + ...
psi0 = lambda: S(lambda n: (n + 1) * (n + 2) // 2, lambda n: qpoch(-q, n))       # q + q^3(1+q) + ...
den = lambda n: qpoch(-q, n, q ** 2) * qpoch(q ** 4, n, q ** 4)


def c05():
    return psi1() / tri(), S(lambda n: 2 * n, lambda n: 1 / den(n))


def c06():
    return (1 + psi0()) / tri(), S(lambda n: 4 * n, lambda n: 1 / den(n))


def c07():
    return psi0() / tri(), S(lambda n: 2 * n + 1, lambda n: 1 / (den(n) * (1 + q ** (2 * n + 1))))


def c08(a):
    def go():
        lhs = S(lambda n: n, lambda n: 1 / (qpoch(-q, n) * qpoch(a * q, n, q ** 2)))
        s1 = S(lambda n: 2 * n * n, lambda n: a ** n / qpoch(a * q, n, q ** 2))
        s2 = S(lambda n: n * n, lambda n: (-a) ** n * qpoch(q, n, q ** 2))
        return lhs, 2 * s1 - qpoch(q, None, q ** 2) / qpoch(a * q, None, q ** 2) * s2
    return go


CHECKS = {"p021-05": c05, "p021-06": c06, "p021-07": c07,
          "p021-08": c08(Fr(1, 2)), "p021-08b": c08(Fr(-2, 3)), "p021-08c": c08(Fr(3))}
