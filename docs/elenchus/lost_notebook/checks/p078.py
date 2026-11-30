"""Exact checks for lost notebook page 78 (image lost_nb_p-114.jpg). See pages/p078.md and ledger/p078.json."""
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


def c14b():
    """Quintuple product identity (identification; the equality sign is not on the page):
    f(-q^2,-q^3) (q^5;q^5)_inf / f(-q,-q^4) = f(-q^7,-q^8) + q f(-q^2,-q^13)."""
    return theta(2, 3) * P(5) / theta(1, 4), theta(7, 8) + qp(1) * theta(2, 13)


def c01():
    """p078-01 with the faint last factor read as (1-2q+...)(1-q)(1-q^3)... (second reader):
    sum_{n>=0} q^n (q;q)_n/(-q;q)_n^2 = 4 sum_{n>=1} q^n (q;q)_{n-1}/(-q;q)_n^2 + phi(-q) (q;q^2)_inf."""
    lhs = S(lambda n: qp(n) * qpoch(qp(1), n) / (qpoch(-qp(1), n) * qpoch(-qp(1), n)))
    four = S(lambda n: qp(n) * qpoch(qp(1), n - 1) / (qpoch(-qp(1), n) * qpoch(-qp(1), n)), 1)
    return lhs, 4 * four + theta(1, 1) * qpoch(qp(1), None, qp(2))


def c13b():
    """Quintuple product, modulus 11 (identification): f(-q^5,-q^6) (q^11;q^11) / f(-q^3,-q^8)
    = f(-q^13,-q^20) + q^3 f(-q^2,-q^31)."""
    return theta(5, 6) * P(11, base=11) / theta(3, 8), theta(13, 20) + qp(3) * theta(2, 31)


def c13c():
    """Quintuple product, modulus 11 (identification): f(-q^2,-q^9) (q^11;q^11) / f(-q,-q^10)
    = f(-q^14,-q^19) + q f(-q^8,-q^25)."""
    return theta(2, 9) * P(11, base=11) / theta(1, 10), theta(14, 19) + qp(1) * theta(8, 25)


CHECKS = {"p078-14b": c14b, "p078-01": c01, "p078-13b": c13b, "p078-13c": c13c}
