"""Exact checks for lost-notebook page 24 (image lost_nb_p-060.jpg).

Rogers-Ramanujan (mod 5) and Rogers-Selberg (mod 7) type identities with denominators
(1+q)(1+q^3)...(1-q^4)(1-q^8)..., and two identities for sum q^(n(n+1)/2)/(q^2;q^2)_n.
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

den = lambda n: qpoch(-q, n, q ** 2) * qpoch(q ** 4, n, q ** 4)
den1 = lambda n: den(n) * (1 + q ** (2 * n + 1))
t5 = lambda a: theta(lambda n: n * (5 * n + a) // 2, lambda n: (-1) ** n)
t7 = lambda a: theta(lambda n: n * (7 * n + a) // 2, lambda n: (-1) ** n)
Bser = lambda: S(lambda n: n * (n + 1) // 2, lambda n: 1 / qpoch(q ** 2, n, q ** 2))   # 1 + q/(1-q^2) + q^3/((1-q^2)(1-q^4)) + ...


def c06():
    lhs = qpoch(-q, None, q ** 2) * E(2) * Bser()
    rhs = S(lambda n: n * (2 * n + 1), lambda n: 1 / qpoch(-q ** 2, n, q ** 2)) \
        + 2 * S(lambda n: (n + 1) ** 2, lambda n: qpoch(-q ** 2, n, q ** 2))
    return lhs, rhs


def c07():
    rhs = S(lambda n: n * (n + 1), lambda n: qpoch(-q, n, q ** 2)) \
        + S(lambda n: n * (2 * n - 1), lambda n: 1 / qpoch(-q, n, q ** 2), start=1)
    return E(4) * Bser(), rhs


CHECKS = {
    "p024-01": lambda: (S(lambda n: 3 * n * n, lambda n: (-1) ** n / den(n)), t5(1) / E(2)),
    "p024-02": lambda: (S(lambda n: 3 * n * n - 2 * n, lambda n: (-1) ** n / den(n)),
                        S(lambda n: 3 * n * n + 2 * n, lambda n: (-1) ** n / den1(n))),
    "p024-02b": lambda: (S(lambda n: 3 * n * n - 2 * n, lambda n: (-1) ** n / den(n)), t5(3) / E(2)),
    "p024-03": lambda: (S(lambda n: 2 * n * n + 2 * n, lambda n: 1 / den(n)), t7(3) / E(2)),
    "p024-04": lambda: (S(lambda n: 2 * n * n, lambda n: 1 / den(n)), t7(1) / E(2)),
    "p024-05": lambda: (S(lambda n: 2 * n * n + 2 * n, lambda n: 1 / den1(n)), t7(5) / E(2)),
    "p024-06": c06,
    "p024-07": c07,
}
