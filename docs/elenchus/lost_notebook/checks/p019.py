"""Exact checks for lost-notebook page 19 (image lost_nb_p-055.jpg).

Fifth-order mock theta functions expressed through phi and psi of page 20
(phi = -1 + sum q^(5n^2)/((q;q^5)_(n+1)(q^4;q^5)_n), psi likewise with q^2, q^3).
Entries 04 and 06 contain psi(q^2)/q and are checked after multiplying both sides by q.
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


def c01():
    lhs = S(lambda n: n * n, lambda n: (-1) ** n * qpoch(q, n, q ** 2))
    return lhs, theta(lambda n: n * (5 * n + 1) // 2) / prodres((2, 8), 10) - phi()


def c02():
    lhs = S(lambda n: (n + 1) ** 2, lambda n: (-1) ** n * qpoch(q, n, q ** 2))
    return lhs, q * theta(lambda n: n * (5 * n + 3) // 2) / prodres((4, 6), 10) - psi()


def c03():
    lhs = S(lambda n: (n + 1) * (n + 2) // 2, lambda n: qpoch(-q, n))
    num = theta(lambda n: 5 * n * n + 4 * n, lambda n: (-1) ** n)
    return lhs, phi().subs_pow(2) + q * num / prodres((2, 3), 5)


def c04():
    lhs = q * S(lambda n: n * (n + 1) // 2, lambda n: qpoch(-q, n))
    num = theta(lambda n: 5 * n * n + 2 * n, lambda n: (-1) ** n)
    return lhs, psi().subs_pow(2) + q * num / prodres((1, 4), 5)


def c05():
    lhs = S(lambda n: n * n, lambda n: 1 / qpoch(-q, n))
    th = theta(lambda n: 5 * n * n, lambda n: (-1) ** n)
    return lhs, th / prodres((1, 4), 5) - 2 * phi().subs_pow(2)


def c06():
    lhs = q * S(lambda n: n * (n + 1), lambda n: 1 / qpoch(-q, n))
    th = theta(lambda n: 5 * n * n, lambda n: (-1) ** n)
    return lhs, q * th / prodres((2, 3), 5) - 2 * psi().subs_pow(2)


CHECKS = {"p019-01": c01, "p019-02": c02, "p019-03": c03, "p019-04": c04, "p019-05": c05, "p019-06": c06}
