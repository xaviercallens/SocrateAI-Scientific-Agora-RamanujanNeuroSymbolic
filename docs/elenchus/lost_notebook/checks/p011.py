"""Exact checks for lost-notebook manuscript page 011 (image lost_nb_p-047.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p011.md, with
enough terms that truncation at q^60 is exact. Free parameters are set to rational values.
A finite agreement is evidence for the reading, not a proof.
"""
from fractions import Fraction as F
from qcheck import PS, q, qpoch, agree

N = 60


def pl(a, base=None, K=N):
    """P[n] = (a; base)_n for n = 0..K, built incrementally."""
    a = PS._lift(a)
    base = PS([0, 1]) if base is None else PS._lift(base)
    out, p = [PS([1])], a
    for _ in range(K):
        out.append(out[-1] * (1 - p))
        p = p * base
    return out


def qp(e):
    """q^e (zero if e >= N)."""
    return PS([0] * e + [1]) if e < N else PS([0])


def theta(f, lo, hi):
    """sum_{n=lo..hi} c*q^e where f(n) = (c, e)."""
    c = [F(0)] * N
    for n in range(lo, hi + 1):
        co, e = f(n)
        if 0 <= e < N:
            c[e] += F(co)
    return PS(c)


def rf(a, b, sa=1, sb=1):
    """Ramanujan's f(sa*q^a, sb*q^b) = sum_n (sa q^a)^(n(n+1)/2) (sb q^b)^(n(n-1)/2)."""
    return theta(lambda n: (F(sa) ** (n * (n + 1) // 2) * F(sb) ** (n * (n - 1) // 2),
                            a * n * (n + 1) // 2 + b * n * (n - 1) // 2), -14, 14)


def phi_t(s=1):
    """theta phi(s*q) = sum_n s^n q^(n^2)."""
    return theta(lambda n: (F(s) ** abs(n), n * n), -8, 8)


def psi_t():
    """theta psi(q) = sum_{n>=0} q^(n(n+1)/2)."""
    return theta(lambda n: (1, n * (n + 1) // 2), 0, 11)


def psi_m():
    """psi(-q) = 1 - q - q^3 + q^6 + q^10 - ..."""
    return theta(lambda n: ((-1) ** ((n + 1) // 2), n * (n + 1) // 2), 0, 11)


def _main(a, b):
    Q2, B, Qq = pl(q * q, q * q), pl(b * q), pl(q, q, 20)
    Ao, Ae = pl(a * q, q * q), pl(a * q * q, q * q)
    lhs = sum(a ** n * qp(n) / (Q2[n] * B[n]) for n in range(N))
    r1 = sum(b ** (2 * n) * qp(n * (2 * n + 1)) * Ao[n] / Qq[2 * n] for n in range(6)) / (Ao[N] * B[N])
    r2 = sum(b ** (2 * n + 1) * qp((n + 1) * (2 * n + 1)) * Ae[n] / Qq[2 * n + 1] for n in range(6)) / (Ae[N] * B[N])
    return lhs, r1 - r2


def _cor12(a, s):  # s = 0: Cor. I, s = 1: Cor. II
    Qq, A2, Q2 = pl(q, q, 14), pl(a * q * q, q * q, 14), pl(q * q, q * q, 14)
    A24, A44 = pl(a * q * q, q ** 4), pl(a * q ** 4, q ** 4)
    lhs = qpoch(q * q, None, q ** 4) * sum(qp((n + s) * (n + s + 1) // 2) * A2[n] / Qq[n] for n in range(12))
    rhs = A44[N] * sum(qp((2 * n + s) ** 2) * A24[n] / Q2[2 * n] for n in range(5))
    rhs = rhs + A24[N] * sum(qp((2 * n + 1 + s) ** 2) * A44[n] / Q2[2 * n + 1] for n in range(5))
    return lhs, rhs


def _cor3(a):
    Qq, A, Q2 = pl(q, q, 20), pl(a * q, q, 20), pl(q * q, q * q, 10)
    Ao, Ae = pl(a * q, q * q), pl(a * q * q, q * q)
    lhs = qpoch(q, None, q * q) * sum((-1) ** n * qp(n * (n + 1)) * A[2 * n] / Q2[n] for n in range(8))
    rhs = Ae[N] * sum(qp(n * (2 * n + 1)) * Ao[n] / Qq[2 * n] for n in range(6))
    rhs = rhs - Ao[N] * sum(qp((n + 1) * (2 * n + 1)) * Ae[n] / Qq[2 * n + 1] for n in range(6))
    return lhs, rhs


CHECKS = {
    "p011-01": lambda: _main(F(2), F(3)), "p011-01b": lambda: _main(F(1, 2), F(-2, 3)),
    "p011-02": lambda: _cor12(F(2), 0), "p011-02b": lambda: _cor12(F(-1, 3), 0),
    "p011-03": lambda: _cor12(F(2), 1), "p011-03b": lambda: _cor12(F(-1, 3), 1),
    "p011-04": lambda: _cor3(F(2)), "p011-04b": lambda: _cor3(F(-1, 3)),
}
