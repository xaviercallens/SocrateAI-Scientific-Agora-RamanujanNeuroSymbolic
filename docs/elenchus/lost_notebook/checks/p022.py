"""Exact checks for lost-notebook page 22 (image lost_nb_p-058.jpg).

Linear relations between fifth-order mock theta functions (base q) and the series of page 19/20
in base q^2, each equal to a theta quotient.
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

psi1 = lambda: S(lambda n: n * (n + 1) // 2, lambda n: qpoch(-q, n))             # 1 + q(1+q) + ...
psi0 = lambda: S(lambda n: (n + 1) * (n + 2) // 2, lambda n: qpoch(-q, n))       # q + q^3(1+q) + ...
f0 = lambda: S(lambda n: n * n, lambda n: 1 / qpoch(-q, n))                      # 1 + q/(1+q) + ...
f1 = lambda: S(lambda n: n * (n + 1), lambda n: 1 / qpoch(-q, n))                # 1 + q^2/(1+q) + ...
X2 = lambda: S(lambda n: 2 * n * n, lambda n: (-1) ** n * qpoch(q ** 2, n, q ** 4))              # 1 - q^2(1-q^2) + ...
Y2 = lambda: S(lambda n: 2 * (n + 1) ** 2 - 1, lambda n: (-1) ** n * qpoch(q ** 2, n, q ** 4))   # q - q^7(1-q^2) + ...
G9 = lambda: S(lambda n: (2 * n + 1) ** 2, lambda n: 1 / qpoch(q ** 2, n + 1, q ** 4))           # q/(1-q^2) + q^9/... + ...
G4 = lambda: S(lambda n: 4 * (n + 1) ** 2, lambda n: 1 / qpoch(q ** 2, n + 1, q ** 4))           # q^4/(1-q^2) + q^16/... + ...
th = lambda: theta(lambda n: n * n)
thm = lambda: theta(lambda n: n * n, lambda n: (-1) ** n)
tri2 = lambda: theta(lambda n: n * (n + 1), rng=range(0, 40))                    # 1 + q^2 + q^6 + q^12 + ...


def mixed(minus, plus):
    """prod (1 - q^k) for k mod 10 in minus, times prod (1 + q^k) for k mod 10 in plus"""
    r = PS([1])
    for k in range(1, N):
        if k % 10 in minus:
            r = r * (1 - q ** k)
        if k % 10 in plus:
            r = r * (1 + q ** k)
    return r


def c07():
    lhs = S(lambda n: n * (2 * n - 1), lambda n: 1 / qpoch(q, n, q ** 2), start=1) \
        + S(lambda n: n * (n + 1), lambda n: (-1) ** n * qpoch(q, n, q ** 2))
    rhs = E(2) ** 2 * S(lambda n: n * (n + 1) // 2, lambda n: 1 / qpoch(q, n) ** 2)
    return lhs, rhs


CHECKS = {
    "p022-01": lambda: (psi1() + Y2(), f1() + 2 * G9()),
    "p022-01b": lambda: (psi1() + Y2(), th() / mixed((2, 8), (3, 7))),
    "p022-02": lambda: (f1() - 2 * Y2(), thm() / prodres((2, 3), 5)),
    "p022-03": lambda: (psi1() - G9(), tri2() / prodres((4, 16), 20)),
    "p022-04": lambda: (psi0() + X2(), f0() + 2 * G4()),
    "p022-04b": lambda: (psi0() + X2(), th() / mixed((4, 6), (1, 9))),
    "p022-05": lambda: (f0() - 2 * X2(), -1 * (thm() / prodres((1, 4), 5))),
    "p022-06": lambda: (psi0() - G4(), q * tri2() / prodres((8, 12), 20)),
    "p022-07": c07,
}
