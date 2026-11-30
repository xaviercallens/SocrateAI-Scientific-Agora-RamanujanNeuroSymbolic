"""Exact checks for lost notebook page 130 (image lost_nb_p-166.jpg): third order mock theta relations
and the two forms of the fifth order chi(q). See pages/p130.md and ledger/p130.json."""
from qcheck import PS, q, qpoch, agree  # noqa: F401


def qp(e):
    """q^e (zero series if e >= PS.N)."""
    return PS([0] * e + [1]) if 0 <= e < PS.N else PS([0])


def S(f, lo=0):
    """sum_{k>=lo} f(k); stops at the first term (after the first) of order >= PS.N."""
    s, k = PS([0]), lo
    while True:
        t = PS._lift(f(k))
        if t.order() >= PS.N and k > lo:
            return s
        s, k = s + t, k + 1


def sub(s, m, sign=1):
    """s(sign * q^m)."""
    out = [0] * PS.N
    for i, c in enumerate(s.c):
        if i * m < PS.N:
            out[i * m] = c * (sign ** i)
    return PS(out)


def theta(sign=-1, m=1):
    """1 + 2 sum_{n>=1} sign^n q^{m n^2}."""
    return PS([1]) + 2 * S(lambda n: (sign ** n) * qp(m * n * n), 1)


MQ = PS([0, -1])  # -q


# third order
def f3():
    return S(lambda n: qp(n * n) / (qpoch(MQ, n) * qpoch(MQ, n)))


def phi3():
    return S(lambda n: qp(n * n) / qpoch(-1 * q * q, n, q * q))


def psi3():
    return S(lambda n: qp(n * n) / qpoch(q, n, q * q), 1)


def chi3():
    def term(n):
        d = PS([1])
        for k in range(1, n + 1):
            d = d * (1 - qp(k) + qp(2 * k))
        return qp(n * n) / d
    return S(term)


def c_a():  # 2 phi(-q) - f(q) = f(q) + 4 psi(-q)
    return 2 * sub(phi3(), 1, -1) - f3(), f3() + 4 * sub(psi3(), 1, -1)


def c_b():  # f(q) + 4 psi(-q) = (1 - 2q + 2q^4 - ...)/((1+q)(1+q^2)...)
    return f3() + 4 * sub(psi3(), 1, -1), theta(-1) / qpoch(MQ, None)


def c_margin(c=3):  # 4 chi(q) - f(q) = c (1 - 2q^3 + 2q^12 - ...)^2/((1-q)(1-q^2)...)
    t = theta(-1, 3)
    return 4 * chi3() - f3(), c * t * t / qpoch(q, None)


def c_chi5():  # two forms of the fifth order chi(q)
    a = S(lambda n: qp(n) / qpoch(qp(n + 1), n))
    b = 1 + S(lambda n: qp(2 * n + 1) / qpoch(qp(n + 1), n + 1))
    return a, b


CHECKS = {"p130-08": c_a, "p130-09": c_b, "p130-10": c_margin, "p130-15": c_chi5}
