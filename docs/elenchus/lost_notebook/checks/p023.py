"""Exact checks for lost-notebook page 23 (image lost_nb_p-059.jpg).

5-dissection of 1 + sum q^(n^2)/prod_{k<=n}(1 + ((sqrt5+1)/2) q^k + q^2k) = sum a_m q^m.
Here x = 2cos(4pi/5) = -(sqrt5+1)/2, so 1 + ((sqrt5+1)/2) q^k + q^2k = 1 - x q^k + q^2k and
x^2 = 1 - x, sqrt5 = -1 - 2x. Each a_m is u + v x; a check compares the packed series
U(q^2) + q V(q^2), i.e. sum_m a_(5m+r) q^m for m < 30, both parts (series used up to q^154).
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

Rp = lambda: S(lambda n: n, lambda n: 1 / qpoch(q ** (n + 1), n), start=1)     # q/(1-q^2) + q^2/((1-q^3)(1-q^4)) + ...
R2 = lambda: S(lambda n: n - 1, lambda n: 1 / qpoch(q ** n, n), start=1)       # 1/(1-q) + q/((1-q^2)(1-q^3)) + ...
phi1 = lambda: phi() + 1                                                       # 1/(1-q) + q^5/((1-q)(1-q^4)(1-q^6)) + ...
f0 = lambda: S(lambda n: n * n, lambda n: 1 / qpoch(-q, n))


def c02():
    # -((sqrt5-1)/6) A - ((5+sqrt5)/6)(-1 + Rp);  -(sqrt5-1)/6 = (1+x)/3,  (5+sqrt5)/6 = (2-x)/3
    u = A() * Fr(1, 3) - (Rp() - 1) * Fr(2, 3)
    v = A() * Fr(1, 3) + (Rp() - 1) * Fr(1, 3)
    return component(f_series(), 0), claimed(u, v)


def c05():
    # ((3+sqrt5)/6) D + (sqrt5/3) R2;  (3+sqrt5)/6 = (1-x)/3,  sqrt5/3 = (-1-2x)/3
    u = D() * Fr(1, 3) - R2() * Fr(1, 3)
    v = -1 * (D() * Fr(1, 3)) - R2() * Fr(2, 3)
    return component(f_series(), 3), claimed(u, v)


def c09():
    lhs = f0() + 2 * phi1().subs_pow(2)
    return lhs, 2 + theta(lambda n: 5 * n * n, lambda n: (-1) ** n) / prodres((1, 4), 5)


CHECKS = {
    "p023-02": c02,
    "p023-03": lambda: (component(f_series(), 1), claimed(B(), 0)),
    "p023-04": lambda: (component(f_series(), 2), claimed(0, C())),      # -((sqrt5+1)/2) C = x C
    "p023-05": c05,
    "p023-06": lambda: (component(f_series(), 4) + SHIFT(), SHIFT()),
    "p023-07": lambda: (2 + Rp() + A(), 3 * phi1()),
    "p023-08": lambda: (phi1(), 1 + S(lambda n: 2 * n * n, lambda n: 1 / qpoch(q, n, q ** 2), start=1)
                        + q * theta(lambda n: 5 * n * (n + 1) // 2, rng=range(0, 30)) / prodres((4, 6), 10)),
    "p023-09": c09,
    "p023-10": lambda: (S(lambda n: n * n, lambda n: (-1) ** n * qpoch(q, n, q ** 2)) + phi1(),
                        1 + theta(lambda n: n * (5 * n + 1) // 2) / prodres((2, 8), 10)),
}
