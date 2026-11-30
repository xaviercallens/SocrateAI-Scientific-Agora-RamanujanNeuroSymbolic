"""Exact checks for lost-notebook manuscript page 118 (image lost_nb_p-154.jpg).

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


A = lambda: Q() / R()          # sum a_n x^n
V = lambda: ONE / B()          # sum b_n x^n

# Second reader: the page statements p118-01/02/03 are about the asymptotic terms T and are NOT_CHECKED.
# What is checked exactly is the derived relation between generating functions (entries p118-06/07/08),
# obtained by assuming a_n = sum of all T and b_n = -3 (sum of even-suffix T).
CHECKS = {
    "p118-06": lambda: (Q(2) / R(), F(11, 16) * A() + F(5, 16) * V()),
    "p118-07": lambda: (theta(-1) ** 8 / R(), F(2, 3) * A() + F(1, 3) * V()),
    "p118-08": lambda: (qp(1) * psi() ** 8 / R(), F(1, 768) * (A() - V())),
}
