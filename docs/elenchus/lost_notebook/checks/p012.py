"""Exact checks for lost-notebook manuscript page 012 (image lost_nb_p-048.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p012.md, with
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


def _e1(a):
    A, Qq = pl(-a * q, q, 2 * N), pl(q)
    return (sum(qp(n) * A[2 * n] / A[n] / Qq[n] for n in range(N)),
            theta(lambda n: (a ** n, 3 * n * (n + 1) // 2), 0, 8) / Qq[N])


def c02():
    Qq, O = pl(q, q, 2 * N), pl(-q, q * q)
    return sum(qp(n) * O[n] / Qq[2 * n] for n in range(N)), rf(1, 2, -1, 1) / phi_t(-1)


def c03():
    Qq, E = pl(q, q, 2 * N + 1), pl(-q * q, q * q)
    return sum(qp(n) * E[n] / Qq[2 * n + 1] for n in range(N)), rf(2, 10, -1, -1) / phi_t(-1)


def _e4(a):
    Qq, A, B = pl(q, q, 2 * N), pl(-a * q), pl(-q / a)
    lhs = sum(qp(n) * Qq[2 * n] / Qq[n] / (A[n] * B[n]) for n in range(N))
    s2 = theta(lambda n: ((-1) ** n * a ** (3 * n), n * (3 * n + 2)), 0, 6)
    s2 = s2 + theta(lambda n: ((-1) ** n * a ** (3 * n + 1), n * (3 * n + 2) + 2 * n + 1), 0, 6)
    rhs = (1 + a) * theta(lambda n: ((-a) ** n, n * (n + 1)), 0, 8) - a * s2 / (A[N] * B[N])
    return lhs, rhs


def _e56(s):
    Qq, O = pl(q, q, 26), pl(-q, q * q, 12)
    lhs = sum((-1) ** n * qp(n * (n + 1 + 2 * s) // 2) * O[n] * Qq[n] / Qq[2 * n + 1] for n in range(11))
    if s == 0:
        rhs = theta(lambda n: ((-1) ** n, n * (4 * n + 1)), 0, 5) + theta(lambda n: ((-1) ** n, n * (4 * n + 1) + 6 * n + 3), 0, 5)
    else:
        rhs = theta(lambda n: ((-1) ** n, n * (4 * n + 3)), 0, 5) + theta(lambda n: ((-1) ** n, n * (4 * n + 3) + 2 * n + 1), 0, 5)
    return lhs, rhs


def _e7(a, b):
    Qq, A, B, Q2 = pl(q), pl(a * q, q, 20), pl(b * q, q * q), pl(q * q, q * q, 10)
    lhs = sum(a ** n * qp(n) / (Qq[n] * B[n]) for n in range(N))
    rhs = sum((-b) ** n * qp(n * n) * A[2 * n] / Q2[n] for n in range(8)) / (pl(a * q)[N] * B[N])
    return lhs, rhs


def _e8(a, b):
    Qq, A, B, Q2 = pl(q, q, 12), pl(a * q * q, q * q), pl(b * q), pl(q * q, q * q)
    lhs = sum(a ** n * qp(2 * n) / (Q2[n] * B[2 * n]) for n in range(N // 2))
    rhs = sum((-b) ** n * qp(n * (n + 1) // 2) * A[n] / Qq[n] for n in range(11)) / (A[N] * B[N])
    return lhs, rhs


CHECKS = {
    "p012-01": lambda: _e1(F(2)), "p012-01b": lambda: _e1(F(-1, 3)),
    "p012-02": c02, "p012-03": c03,
    "p012-04": lambda: _e4(F(2)), "p012-04b": lambda: _e4(F(-1, 3)),
    "p012-05": lambda: _e56(0), "p012-06": lambda: _e56(1),
    "p012-07": lambda: _e7(F(2), F(3)), "p012-07b": lambda: _e7(F(-1, 3), F(1, 2)),
    "p012-08": lambda: _e8(F(2), F(3)), "p012-08b": lambda: _e8(F(-1, 3), F(1, 2)),
}
