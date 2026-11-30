"""Exact checks for lost notebook page 76 (image lost_nb_p-112.jpg). See pages/p076.md and ledger/p076.json."""
from fractions import Fraction as F

import qcheck
from qcheck import PS, q, qpoch, agree  # noqa: F401


# ---- helpers (exact; every series is truncated at q^(PS.N-1)) ----
def qp(e):
    """q^e, built at the current precision (zero series if e >= PS.N)."""
    return PS([0] * e + [1]) if 0 <= e < PS.N else PS([0])


def S(f, lo=0):
    """sum_{n>=lo} f(n); the orders of the terms increase with n, so the loop stops
    exactly at the first term (after the first) of order >= PS.N."""
    s, n = PS([0]), lo
    while True:
        t = PS._lift(f(n))
        if t.order() >= PS.N and n > lo:
            return s
        s, n = s + t, n + 1


def P(*res, base=5):
    """prod over the residues a of (q^a; q^base)_inf."""
    r = PS([1])
    for a in res:
        r = r * qpoch(qp(a), None, qp(base))
    return r


def theta(a, b):
    """Ramanujan's f(-q^a, -q^b) = sum_{n in Z} (-1)^n q^{a n(n+1)/2 + b n(n-1)/2}."""
    c = [0] * PS.N
    for n in range(-PS.N, PS.N + 1):
        e = (a * n * (n + 1) + b * n * (n - 1)) // 2
        if 0 <= e < PS.N:
            c[e] += (-1) ** n
    return PS(c)


def G():
    return P(1, 4).inv()          # Rogers-Ramanujan G(q) = 1/((q;q^5)(q^4;q^5))


def H():
    return P(2, 3).inv()          # H(q) = 1/((q^2;q^5)(q^3;q^5))


def Phi():
    """Ramanujan's phi(q) of page 77: -1 + sum_{n>=0} q^{5n^2}/((q;q^5)_{n+1} (q^4;q^5)_n)."""
    return S(lambda n: qp(5 * n * n) / (qpoch(qp(1), n + 1, qp(5)) * qpoch(qp(4), n, qp(5)))) - 1


def Psi():
    """-1 + sum_{n>=0} q^{5n^2}/((q^2;q^5)_{n+1} (q^3;q^5)_n)."""
    return S(lambda n: qp(5 * n * n) / (qpoch(qp(2), n + 1, qp(5)) * qpoch(qp(3), n, qp(5)))) - 1


def fpos(a, b):
    """f(q^a, q^b) = sum_{n in Z} q^{a n(n+1)/2 + b n(n-1)/2}."""
    c = [0] * PS.N
    for n in range(-PS.N, PS.N + 1):
        e = (a * n * (n + 1) + b * n * (n - 1)) // 2
        if 0 <= e < PS.N:
            c[e] += 1
    return PS(c)


def psi(m):
    return S(lambda n: qp(m * n * (n + 1) // 2))


def phi(m):
    return 1 + 2 * S(lambda n: qp(m * n * n), 1)


def c08():
    """q -> q^8: psi(q^{1/8}) becomes sum q^{n(n+1)} = psi(q^2); q^{1/4} -> q^2, q^{3/2} -> q^12, q^{3/4} -> q^6."""
    rhs = fpos(56, 72) + qp(2) * fpos(40, 88) + qp(12) * fpos(8, 120) + qp(6) * fpos(24, 104)
    return psi(2), rhs


def c09():
    """q -> q^2: phi(q^{1/2}) = phi(q^2) + 2 q^{1/2} psi(q^4) becomes phi(q) = phi(q^4) + 2 q psi(q^8)."""
    return phi(1), phi(4) + 2 * qp(1) * psi(8)


CHECKS = {"p076-08": c08, "p076-09": c09}
