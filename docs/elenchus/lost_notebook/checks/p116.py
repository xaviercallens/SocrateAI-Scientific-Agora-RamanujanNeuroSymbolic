"""Exact checks for lost-notebook manuscript page 116 (image lost_nb_p-152.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
q is Ramanujan's x. Identities in sqrt(x) are checked after x -> x^2 on both sides.
Statements about the asymptotic series T_1 + T_2 + T_5 + ... are not power-series identities; where the
page asserts a linear relation between such sums for different generating functions, the equivalent exact
linear relation between the generating functions is checked instead (explained in the ledger note).
A finite agreement is evidence for the reading, not a proof.
"""
from fractions import Fraction as F
from qcheck import PS, q, qpoch, agree

N = 60
ONE = PS([1])


def qp(e):
    """q^e (zero if e >= N)."""
    return PS([0] * e + [1]) if 0 <= e < N else PS([0])


def lam(c, p, m=1, odd=False, s=1):
    """1 + c * sum_k k^p y^k/(1 - y^k) with y = s*q^m (k over all k >= 1, or odd k only). Exact below q^N."""
    co = [F(0)] * N
    co[0] = F(1)
    for k in range(1, N):
        if odd and k % 2 == 0:
            continue
        j = 1
        while k * j * m < N:
            co[k * j * m] += c * k ** p * (s ** (k * j))
            j += 1
    return PS(co)


def B(m=1, s=1):
    """Ramanujan's phi of page 116: 1 + 24 sum_{k odd} k y^k/(1-y^k), y = s q^m."""
    return lam(24, 1, m, True, s)


def Q(m=1):
    """1 + 240 sum k^3 q^(mk)/(1-q^(mk))."""
    return lam(240, 3, m)


def R(m=1):
    """1 - 504 sum k^5 q^(mk)/(1-q^(mk))."""
    return lam(-504, 5, m)


def theta(s=1):
    """1 + 2 s q + 2 q^4 + 2 s q^9 + ... = sum_n s^n q^(n^2)."""
    co = [F(0)] * N
    for n in range(-8, 9):
        if n * n < N:
            co[n * n] += s ** abs(n)
    return PS(co)


def psi():
    """1 + q + q^3 + q^6 + ... = sum_{n>=0} q^(n(n+1)/2)."""
    co = [F(0)] * N
    for n in range(12):
        if n * (n + 1) // 2 < N:
            co[n * (n + 1) // 2] += 1
    return PS(co)


CHECKS = {
    "p116-02": lambda: (B(1) + B(1, -1), 2 * B(2)),
    "p116-03": lambda: (B(1) * B(1, -1) * B(2), R(2)),
    "p116-04": lambda: (5 * B() * B(), Q() + 4 * Q(2)),
    "p116-05": lambda: (7 * B() * B() * B(), -R() + 8 * R(2)),
    "p116-06": lambda: (F(2, 3) * (ONE / B(1) + ONE / B(1, -1)) - F(1, 3) * (ONE / B(2)), Q(2) / R(2)),
    "p116-07": lambda: (F(11, 24) * (ONE / B(1) + ONE / B(1, -1)) + F(1, 12) * (ONE / B(2)), Q(4) / R(2)),
}
