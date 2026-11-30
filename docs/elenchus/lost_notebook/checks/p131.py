"""Exact checks for lost notebook page 131 (image lost_nb_p-167.jpg): relations between the fifth order
mock theta functions of the first family. See pages/p131.md and ledger/p131.json."""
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


# fifth order, first family (definitions on page 130 and line 1 of page 131)
def f0():
    return S(lambda n: qp(n * n) / qpoch(MQ, n))


def phi0():
    return S(lambda n: qp(n * n) * qpoch(MQ, n, q * q))


def psi0():
    return S(lambda n: qp((n + 1) * (n + 2) // 2) * qpoch(MQ, n))


def chi0():
    return S(lambda n: qp(n) / qpoch(qp(n + 1), n))


def F0():
    return S(lambda n: qp(2 * n * n) / qpoch(q, n, q * q))


def rhs_theta():  # (1 - 2q + 2q^4 - 2q^9 + ...)/((1-q)(1-q^4)(1-q^6)(1-q^9)...)
    return theta(-1) / (qpoch(q, None, qp(5)) * qpoch(qp(4), None, qp(5)))


def c02():  # phi(-q) + chi(q) = 2 F(q)
    return sub(phi0(), 1, -1) + chi0(), 2 * F0()


def c03():  # f(-q) + 2F(q^2) - 2 = phi(-q^2) + psi(-q)
    return sub(f0(), 1, -1) + 2 * sub(F0(), 2) - 2, sub(phi0(), 2, -1) + sub(psi0(), 1, -1)


def c03x():  # variant without the minus signs: f(q) + 2F(q^2) - 2 against the quotient
    return f0() + 2 * sub(F0(), 2) - 2, rhs_theta()


def c04():  # phi(-q^2) + psi(-q) = 2 phi(-q^2) - f(q)
    return sub(phi0(), 2, -1) + sub(psi0(), 1, -1), 2 * sub(phi0(), 2, -1) - f0()


def c05():  # 2 phi(-q^2) - f(q) = quotient
    return 2 * sub(phi0(), 2, -1) - f0(), rhs_theta()


def c06(m=4):  # psi(q) - F(q^2) + 1 = q (1+q^2+q^6+q^12+...)/((1-q^8)(1-q^12)(1-q^28)...)
    num = S(lambda n: qp(n * (n + 1)))
    den = qpoch(qp(2 * m), None, qp(5 * m)) * qpoch(qp(3 * m), None, qp(5 * m))
    return psi0() - sub(F0(), 2) + 1, q * num / den


CHECKS = {"p131-02": c02, "p131-03": c03, "p131-04": c04, "p131-05": c05, "p131-06": c06}

# Alternative readings that the computation rejects (not ledger entries; quoted in the notes):
# f(q) instead of f(-q) in p131-03 agrees on 1 term only; denominators (1-q^4)(1-q^6)(1-q^14)...
# instead of (1-q^8)(1-q^12)(1-q^28)... in p131-06 agree on 5 terms only.
ALTERNATIVES = {"p131-03 with f(q)": c03x, "p131-06 with H(q^2)": lambda: c06(2)}
