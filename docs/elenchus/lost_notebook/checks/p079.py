"""Exact checks for lost notebook page 79 (image lost_nb_p-115.jpg). See pages/p079.md and ledger/p079.json."""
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


def psi0():
    return S(lambda n: qp((n + 1) * (n + 2) // 2) * qpoch(-qp(1), n))


def f0():
    return S(lambda n: qp(n * n) / qpoch(-qp(1), n))


def phi0m():
    """phi_0(-q) = sum (-1)^n q^{n^2} (q;q^2)_n"""
    return S(lambda n: (-1) ** n * qp(n * n) * qpoch(qp(1), n, qp(2)))


def c01b():
    """psi_0(q) - phi(q^2) = q (q^10;q^10)_inf H(q) H(q^2) / G(q)"""
    return psi0() - Phi().subs_pow(2), qp(1) * P(10, base=10) * H() * H().subs_pow(2) / G()


def c05b():
    """f_0(q) + 2 phi(q^2) = (q^5;q^5)_inf (q^5;q^10)_inf G(q)"""
    return f0() + 2 * Phi().subs_pow(2), P(5) * P(5, base=10) * G()


def c07b():
    """phi_0(-q) + phi(q) = (q^5;q^5)_inf G(q^2) H(q) / H(q^2)"""
    return phi0m() + Phi(), P(5) * G().subs_pow(2) * H() / H().subs_pow(2)


CHECKS = {"p079-01b": c01b, "p079-05b": c05b, "p079-07b": c07b}
