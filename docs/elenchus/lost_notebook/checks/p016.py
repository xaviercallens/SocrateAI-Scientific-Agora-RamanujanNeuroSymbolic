"""Exact checks for lost-notebook manuscript page 016 (image lost_nb_p-052.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p016.md, with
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


def _D(K=12):
    """D[n] = (1+q)(1-q^2)(1+q^3)... (n factors) = (-q; -q)_n."""
    out = [PS([1])]
    for k in range(1, K + 1):
        out.append(out[-1] * (1 - (-1) ** k * qp(k)))
    return out


def _sg(e):
    return -1 if e % 2 else 1


def _e12(a, which):
    A, A2 = pl(a * q, q, 10), pl(a * a * q * q, q * q, 12)
    Q2, Q4, D = pl(q * q, q * q, 10), pl(q ** 4, q ** 4, 8), _D()
    pre = pl(-a * q)[N] / pl(-q)[N]
    T = lambda n: n * (n + 1) // 2
    if which == 1:
        lhs = pre * sum(qp(n * n) * A[n] / Q2[n] for n in range(8))
        rhs = sum((-1) ** n * qp(2 * n * n) * A2[2 * n] / Q4[n] for n in range(6))
        rhs = rhs + a * q * sum(_sg(T(n) + n) * qp(T(n) + n) * A2[n] / D[n] for n in range(11))
    else:
        lhs = pre * sum(qp(n * (n + 1)) * A[n] / Q2[n] for n in range(8))
        rhs = sum(_sg(T(n)) * qp(T(n)) * A2[n] / D[n] for n in range(11))
        rhs = rhs + a * sum((-1) ** n * qp(2 * n * n + 4 * n + 1) * A2[2 * n] / Q4[n] for n in range(6))
    return lhs, rhs


def _e3(a, b):
    A, Q2, Qq = pl(a * q), pl(q * q, q * q, 10), pl(q)
    B1, B2 = pl(-b * q, q * q), pl(-b * q * q, q * q)
    lhs = sum(b ** n * qp(n * n) * A[n] / Q2[n] for n in range(8)) / A[N]
    rhs = B1[N] * sum(a ** (2 * n) * qp(2 * n) / (Qq[2 * n] * B1[n]) for n in range(N // 2))
    rhs = rhs + B2[N] * sum(a ** (2 * n + 1) * qp(2 * n + 1) / (Qq[2 * n + 1] * B2[n]) for n in range(N // 2))
    return lhs, rhs


def c04():
    Qq, Mo = pl(q, q, 20), pl(-q, q * q, 10)
    lhs = sum(qp(n * n) * Mo[n] / Qq[2 * n] for n in range(8))
    return lhs, phi_t(-1).subs_pow(6) / qpoch(q)


def c05():
    Qq, Me = pl(q, q, 20), pl(-q * q, q * q, 10)
    lhs = sum(qp(n * (n + 1)) * Me[n] / Qq[2 * n + 1] for n in range(8))
    return lhs, rf(1, 5) / phi_t(-1).subs_pow(2)


def c06():
    O, M = pl(q, q * q), pl(-q, q, 2 * N)
    phi6 = sum((-1) ** n * qp(n * n) * O[n] / M[2 * n] for n in range(8))
    lhs = phi6 + 2 * sum(qp(n) * M[2 * n - 1] / O[n] for n in range(1, N))
    lam = 1 + 6 * sum((1 if k % 3 == 1 else -1) * qp(2 * k) / (1 - qp(2 * k)) for k in range(1, N // 2) if k % 3)
    return lhs, lam / qpoch(q)


CHECKS = {
    "p016-01": lambda: _e12(F(2), 1), "p016-01b": lambda: _e12(F(-1, 3), 1),
    "p016-02": lambda: _e12(F(2), 2), "p016-02b": lambda: _e12(F(-1, 3), 2),
    "p016-03": lambda: _e3(F(2), F(3)), "p016-03b": lambda: _e3(F(-1, 3), F(1, 2)),
    "p016-04": c04, "p016-05": c05, "p016-06": c06,
}
