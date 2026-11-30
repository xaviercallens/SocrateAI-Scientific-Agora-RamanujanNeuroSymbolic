"""Exact checks for lost-notebook page 18 (image lost_nb_p-054.jpg).

5-dissection of F(q) = 1 + sum q^(n^2)/prod_{k<=n}(1 - 2 q^k cos(2n pi/5) + q^2k).
Computed for n = 1 with x = 2cos(2pi/5), x^2 = 1 - x; the case n = 2 is the Galois conjugate.
Each coefficient is u + v x; a check compares the packed series U(q^2) + q V(q^2), i.e. the
component sum_m a_(5m+r) q^m for m < 30, both parts (so F(q) is used up to q^154).
Trigonometric constants for n = 1: 2cos(2pi/5) = x, 4 sin^2(pi/5) = 2 - x, 4 sin^2(2pi/5) = 3 + x.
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


# ---- exact arithmetic in Z[x][[q]], x^2 = 1 - x  (x = 2cos(2pi/5) or its conjugate 2cos(4pi/5)) ----
# A series is a pair (U, V) of integer lists: sum (U[m] + V[m] x) q^m, kept to q^(M-1).
# The 5-dissection needs the series far beyond q^60, so this part does not use PS.
M = 160


def _div_factor(U, V, k):
    """divide by (1 - x q^k + q^2k): g[m] = h[m] + x g[m-k] - g[m-2k], with (u + v x) x = v + (u - v) x"""
    GU, GV = U[:], V[:]
    for m in range(k, M):
        a, b = GV[m - k], GU[m - k] - GV[m - k]
        GU[m] += a
        GV[m] += b
        if m >= 2 * k:
            GU[m] -= GU[m - 2 * k]
            GV[m] -= GV[m - 2 * k]
    return GU, GV


@memo
def f_series():
    """1 + sum_{n>=1} q^(n^2) / prod_{k<=n} (1 - x q^k + q^2k)"""
    U = [0] * M
    V = [0] * M
    U[0] = 1
    DU = [0] * M
    DV = [0] * M
    DU[0] = 1
    k = 1
    while k * k < M:
        DU, DV = _div_factor(DU, DV, k)
        for m in range(k * k, M):
            U[m] += DU[m - k * k]
            V[m] += DV[m - k * k]
        k += 1
    return U, V


@memo
def F_series():
    """prod_{k>=1} (1 - q^k) / (1 - x q^k + q^2k)"""
    U = [0] * M
    V = [0] * M
    U[0] = 1
    for k in range(1, M):
        U, V = _div_factor(U, V, k)
        for m in range(M - 1, k - 1, -1):
            U[m] -= U[m - k]
            V[m] -= V[m - k]
    return U, V


def pack(U, V):
    """one PS holding 30 + 30 exact coefficients: U(q^2) + q V(q^2)"""
    c = [0] * 60
    for m in range(30):
        c[2 * m] = U[m]
        c[2 * m + 1] = V[m]
    return PS(c)


def component(UV, r):
    """sum_m a_(5m+r) q^m of the series UV, for m < 30, packed"""
    U, V = UV
    return pack([U[5 * m + r] for m in range(30)], [V[5 * m + r] for m in range(30)])


def claimed(u, v):
    """the claimed component u(q) + v(q) x (u, v rational series), packed the same way"""
    return pack(PS._lift(u).c, PS._lift(v).c)


SHIFT = lambda: 1 / (1 - q)   # added to both sides when the claim is "component = 0"


def M15(a):
    """sum_n q^(15 n^2) / ((q^a; q^15)_(n+1) (q^(15-a); q^15)_n)"""
    return S(lambda n: 15 * n * n, lambda n: 1 / (qpoch(q ** a, n + 1, q ** 15) * qpoch(q ** (15 - a), n, q ** 15)), 4)


def c05():
    # most faithful reading of a scratch line; does NOT agree
    lhs = psi().subs_pow(3) / q + (1 / prodres((1, 4), 5)) * E(5) / E(15)
    return lhs, M15(1) + q ** 4 * M15(4)


def c06():
    # most faithful reading of a scratch line; does NOT agree
    lhs = phi().subs_pow(3) + M15(2) - q ** 5 * M15(7)
    return lhs, (1 / prodres((2, 3), 5)) * E(5) / E(15)


CHECKS = {
    # F(q^(1/5)): component of q^(r/5)
    "p018-04": lambda: (component(f_series(), 0), claimed(A() - 2 * phi(), phi())),          # A - (2 - x) phi
    "p018-04b": lambda: (component(f_series(), 1), claimed(B(), 0)),
    "p018-04c": lambda: (component(f_series(), 2), claimed(0, C())),                          # x C
    # -x (D + (3 + x) psi/q) = -(psi/q) + x (-D - 2 psi/q)
    "p018-04d": lambda: (component(f_series(), 3), claimed(-(psi() / q), -D() - 2 * (psi() / q))),
    "p018-04e": lambda: (component(f_series(), 4) + SHIFT(), SHIFT()),
    "p018-05": c05,
    "p018-06": c06,
}
