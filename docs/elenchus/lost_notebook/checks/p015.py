"""Exact checks for lost-notebook manuscript page 015 (image lost_nb_p-051.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p015.md, with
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


def c01():  # both sides divided by q^(1/2)
    C = [PS([1])]
    for k in range(7):
        C.append(C[-1] * (1 - qp(2 * k + 1) + qp(4 * k + 2)))
    Mo = pl(-q, q * q, 8)
    lhs = F(2, 3) * sum(qp(2 * n * (n + 1)) / C[n + 1] for n in range(6))
    lhs = lhs + F(1, 3) * sum(qp(2 * n * (n + 1)) / Mo[n + 1] ** 2 for n in range(6))
    return lhs, psi_m().subs_pow(3) ** 2 / qpoch(q * q, None, q * q)


def _e2(a):
    M, A, O = pl(-q), pl(-a * q, q, N + 1), pl(q, q * q, N // 2)
    lhs = sum(qp(n) * M[n] * A[n] for n in range(N))
    rhs = M[N] * A[N] * sum(qp(2 * n) * O[n] / A[2 * n + 1] for n in range(N // 2))
    return lhs, rhs


def _e4(a, b):
    A, B, Ai, Bi = pl(-a * q), pl(-b * q), pl(-q / a, q, 10), pl(-q / b)
    s1 = sum(qp(n * n) / (a ** n * Ai[n] * b ** n * Bi[n]) for n in range(8))
    lhs = s1 / (1 + a) + (1 + b) * sum(qp(n + 1) * A[n] * B[n] for n in range(N - 1))
    br = 1 / (1 + a) + sum(b ** n * qp(n * (n + 1) // 2) / (1 + a * qp(n)) for n in range(1, 11))
    br = br + sum(qp(n * (n + 1) // 2) / (b ** n * (a + qp(n))) for n in range(1, 11))
    return lhs, A[N] / (qpoch(q) * Bi[N]) * br


def _e5(a):
    A, B, M = pl(a * q, q * q), pl(q / a, q * q), pl(-q, q, 2 * N + 1)
    lhs = (1 + 1 / a) * sum(qp(n) * A[n] * B[n] / M[2 * n + 1] for n in range(N))
    return lhs, theta(lambda n: ((-1) ** n * (a ** n + a ** (-n - 1)), n * (n + 1)), 0, 8)


def _e6(a):
    A, B = pl(-a * q, q, 10), pl(-q / a, q, 10)
    lhs = sum(qp(n * n) / (A[n] * B[n]) for n in range(8)) / (1 + a) * qpoch(q)
    rhs = 1 / (1 + a) + sum((-1) ** n * qp(n * (3 * n + 1) // 2) * (1 / (1 + a * qp(n)) + 1 / (a + qp(n))) for n in range(1, 7))
    return lhs, rhs


CHECKS = {
    "p015-01": c01,
    "p015-02": lambda: _e2(F(2)), "p015-02b": lambda: _e2(F(-1, 3)),
    "p015-03": lambda: _e4(F(2), F(1)), "p015-03b": lambda: _e4(F(-1, 3), F(1)),
    "p015-04": lambda: _e4(F(2), F(3)), "p015-04b": lambda: _e4(F(-1, 3), F(1, 2)),
    "p015-05": lambda: _e5(F(2)), "p015-05b": lambda: _e5(F(-1, 3)),
    "p015-06": lambda: _e6(F(2)), "p015-06b": lambda: _e6(F(-1, 3)),
}
