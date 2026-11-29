"""Exact checks for lost-notebook manuscript page 014 (image lost_nb_p-050.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p014.md, with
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
    A, Ao = pl(a * q, q, 20), pl(-a * q, q * q)
    B, Bo = pl(q / a, q, 2 * N), pl(-q / a, q * q)
    lhs = sum(a ** n * qp(n * n) * Ao[n] / A[2 * n] for n in range(8))
    lhs = lhs + (1 - 1 / a) * sum(qp(n) * B[2 * n - 1] / Bo[n] for n in range(1, N))
    num = theta(lambda m: (a ** (3 * m), 3 * m * m - m), -5, 5) + theta(lambda m: (a ** (1 - 3 * m), 3 * m * m - m), -5, 5)
    den = theta(lambda m: (a ** m, m * (m - 1)), -8, 9)
    return lhs, psi_t() / (pl(a * q)[N] * Bo[N]) * num / den


def _sigma():
    M = pl(-q)
    return M, sum(qp(n * (n + 1) // 2) / M[n] for n in range(11))


def c02():
    M, s = _sigma()
    Qq = pl(q)
    return s, 1 + q * sum((-1) ** n * qp(n) * Qq[n] for n in range(N))


def c03():
    M, s = _sigma()
    S = M[N]
    rhs = 2 * (F(1, 2) * S + sum(S - M[n] for n in range(N))) - 2 * S * sum(qp(n) / (1 - qp(n)) for n in range(1, N))
    return s, rhs


def c04():
    M, s = _sigma()
    S, Qo = M[N], pl(q, q * q)
    rhs = 2 * (F(1, 2) * S + sum(S - 1 / Qo[n] for n in range(1, N + 1)))
    rhs = rhs - 2 * S * sum(qp(2 * n) / (1 - qp(2 * n)) for n in range(1, N // 2))
    return s, rhs


def _e5(a):
    A, Ao = pl(a * q, q, 20), pl(-a * q, q * q)
    B, Bo = pl(q / a, q, 2 * N), pl(-q / a, q * q, N + 1)
    lhs = sum(a ** (n + 1) * qp((n + 1) ** 2) * Ao[n] / A[2 * n + 1] for n in range(7))
    lhs = lhs - (1 - 1 / a) * sum(qp(n + 1) * B[2 * n] / Bo[n + 1] for n in range(N))
    num = theta(lambda m: (a ** (3 * m), 3 * m * (m - 1)), -5, 6)
    den = theta(lambda m: (a ** m, m * (m - 1)), -8, 9)
    return lhs, psi_t() / (pl(a * q)[N] * Bo[N]) * (q / a) * num / den


def _l6():
    Qq, O = pl(q, q, 20), pl(-q, q * q, 10)
    return sum(qp((n + 1) ** 2) * O[n] / Qq[2 * n + 1] for n in range(7))


def c06():  # literal: no factor q on the right
    return _l6(), theta(lambda m: (1, 3 * m * (m - 1)), 1, 6) / psi_m()


def c06b():  # right side multiplied by q
    return _l6(), q * theta(lambda m: (1, 3 * m * (m - 1)), 1, 6) / psi_m()


def c07():
    Qq, O = pl(q, q, 2 * N + 1), pl(-q, q * q)
    lhs = sum(qp(n) * O[n] / Qq[2 * n + 1] for n in range(N))
    return lhs, theta(lambda n: ((-1) ** ((n + 1) // 2), 3 * n * (n + 1) // 2), 0, 8) / phi_t(-1)


CHECKS = {
    "p014-01": lambda: _e1(F(2)), "p014-01b": lambda: _e1(F(-1, 3)),
    "p014-02": c02, "p014-03": c03, "p014-04": c04,
    "p014-05": lambda: _e5(F(2)), "p014-05b": lambda: _e5(F(-1, 3)),
    "p014-06": c06, "p014-06b": c06b, "p014-07": c07,
}
