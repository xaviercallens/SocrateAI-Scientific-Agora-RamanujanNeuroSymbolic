"""Exact checks for lost notebook page 60 (image lost_nb_p-096.jpg). See pages/p060.md and ledger/p060.json.

Working sheet. Where the page gives only the first coefficients of an expansion, both sides are cut at the
last written power before comparison (function trunc); the ledger note of each entry says so.
"""
from qcheck import PS, q, qpoch, agree  # noqa: F401


def qp(e):
    return PS([0] * e + [1]) if 0 <= e < PS.N else PS([0])


def S(f, lo=0):
    s, k = PS([0]), lo
    while True:
        t = PS._lift(f(k))
        if t.order() >= PS.N and k > lo:
            return s
        s, k = s + t, k + 1


def trunc(s, d):
    return PS(PS._lift(s).c[: d + 1])


q5 = q ** 5
E5 = lambda: qpoch(q5, None, q5)
f14 = lambda: qpoch(q, None, q5) * qpoch(q ** 4, None, q5) * E5()       # 1 - q - q^4 + q^7 + q^13 - ...
f23 = lambda: qpoch(q ** 2, None, q5) * qpoch(q ** 3, None, q5) * E5()  # 1 - q^2 - q^3 + q^9 + q^11 - ...


def Phi1():
    """1/(1-q) + q^5/((1-q)(1-q^4)(1-q^6)) + q^20/((1-q)(1-q^4)(1-q^6)(1-q^9)(1-q^11)) + ..."""
    return S(lambda n: qp(5 * n * n) / (qpoch(q, n + 1, q5) * qpoch(q ** 4, n, q5)))


def X1():
    """q/(1-q) + q^3/((1-q^2)(1-q^3)) + q^5/((1-q^3)(1-q^4)(1-q^5)) + ..."""
    return S(lambda n: qp(2 * n + 1) / qpoch(qp(n + 1), n + 1))


def X2():
    """q/(1-q) + q^3/((1-q^2)(1-q^3)) + q^7/((1-q^3)(1-q^4)(1-q^5)) + ...  (exponents n^2+n+1)"""
    return S(lambda n: qp(n * n + n + 1) / qpoch(qp(n + 1), n + 1))


def F0():
    """1 + q^2/(1-q) + q^8/((1-q)(1-q^3)) + ..."""
    q2 = q * q
    return S(lambda n: qp(2 * n * n) / qpoch(q, n, q2))


def S1():
    """(1 - q^2 - q^3 + ...)/((1-q)^2 (1-q^4)^2 (1-q^6)^2 (1-q^9)^2 ...)"""
    return f23() / (qpoch(q, None, q5) * qpoch(q ** 4, None, q5)) ** 2


def theta15():
    """1 - q^7 - q^8 + q^29 + ... + q (1 - q^2 - q^13 + q^19 + ...)"""
    t = lambda b: sum(((-1) ** n * qp(n * (15 * n + b) // 2) for n in range(-4, 5)), PS([0]))
    return t(1) + q * t(11)


def phi0m():
    """1 - q(1-q) + q^4(1-q)(1-q^3) - ...  = sum (-1)^n q^{n^2} (q;q^2)_n"""
    q2 = q * q
    return S(lambda n: (-1) ** n * qp(n * n) * qpoch(q, n, q2))


W13 = [1, 0, 2, 1, 2, 1, 2, 1, 3]
W05 = [1, 2, 2, 1, 2, 3, 4, 3, 3, 4, 6, 6]
W09 = [0, 1, 1, 2, 1, 3, 2, 3, 3, 5, 3, 6]
W11 = [0, 1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1]
W15 = [1, 0, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1]

CHECKS = {
    # most literal reading of the first two lines: -2 (q/(1-q) + q^5/((1-q)(1-q^4)(1-q^6)) + q^20/...) = 2 + X1
    "p060-01": lambda: (-2 * (Phi1() - 1), 2 + X1()),
    # identification: line 3 equals 1 + 3 (q/(1-q) + q^5/((1-q)(1-q^4)(1-q^6)) + ...)
    "p060-03-id": lambda: (S1() + X1(), 1 + 3 * (Phi1() - 1)),
    "p060-05": lambda: (trunc(S1(), 11), PS(W05)),
    "p060-06-id": lambda: (theta15() * E5() / f14(), S1()),
    "p060-08": lambda: (q / (1 - q) + q5 / ((1 - q) * (1 - q ** 4) * (1 - q ** 6)),
                        q / (1 - q) * (1 + q ** 4 / ((1 - q ** 4) * (1 - q ** 6)))),
    "p060-09": lambda: (trunc(X1(), 11), PS(W09)),
    "p060-11": lambda: (trunc(Phi1() - F0(), 12), PS(W11)),
    # second reader: 1/(1-q) + q^5/((1-q)(1-q^4)(1-q^6)) + ... - q(1-q) + q^4(1-q)(1-q^3) - ...  cut at q^8
    "p060-13": lambda: (trunc(Phi1() + phi0m() - 1, 8), PS(W13)),
    "p060-15": lambda: (trunc((Phi1() - F0()) / q, 11), PS(W15)),
}
