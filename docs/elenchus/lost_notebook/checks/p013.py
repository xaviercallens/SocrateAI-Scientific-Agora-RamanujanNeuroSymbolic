"""Exact checks for lost-notebook manuscript page 013 (image lost_nb_p-049.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p013.md, with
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


def _alt(K=N):
    """B[n] = (1-q)(1+q^2)(1-q^3)(1+q^4)... (n factors) = (q; -q)_n."""
    out = [PS([1])]
    for k in range(1, K + 1):
        out.append(out[-1] * (1 + (-1) ** k * qp(k)))
    return out


def _false(m):
    """sum_{n>=0} (-1)^n q^(m n(n+1)/2)."""
    return theta(lambda n: ((-1) ** n, m * n * (n + 1) // 2), 0, 11)


def c01():
    O, M = pl(q, q * q, 10), pl(-q, q, 20)
    return sum((-1) ** n * qp(n * (n + 1)) * O[n] / M[2 * n + 1] for n in range(8)), _false(1)


def c02():
    O, M = pl(q, q * q), pl(-q, q, 2 * N + 1)
    return sum(qp(n) * O[n] * O[n] / M[2 * n + 1] for n in range(N)), _false(2)


def c03():
    O, M = pl(q, q * q), pl(-q, q, 2 * N + 1)
    return sum(qp(n) * O[n] / M[2 * n + 1] for n in range(N)), _false(3)


def c04():
    O, Mo = pl(q, q * q), pl(-q, q * q, N + 1)
    return sum(qp(n) * O[n] / Mo[n + 1] for n in range(N)), _false(4)


def c05():
    B, Mo = _alt(), pl(-q, q * q, N + 1)
    return sum(qp(n) * B[n] / Mo[n + 1] for n in range(N)), _false(6)


def c06():
    O, M = pl(q, q * q), pl(-q, q, N)
    lhs = sum(qp(2 * n + 1) * M[2 * n] / (O[n + 1] * O[n + 1]) for n in range(N // 2))
    rhs = F(1, 2) * _false(1) / O[N] ** 3 - F(1, 2) * _false(2)
    return lhs, rhs


def _sixth():
    O, M = pl(q, q * q, 13), pl(-q, q, 20)
    phi = sum((-1) ** n * qp(n * n) * O[n] / M[2 * n] for n in range(8))
    psi = sum((-1) ** n * qp((n + 1) ** 2) * O[n] / M[2 * n + 1] for n in range(8))
    rho = sum(qp(n * (n + 1) // 2) * M[n] / O[n + 1] for n in range(11))
    sig = sum(qp((n + 1) * (n + 2) // 2) * M[n] / O[n + 1] for n in range(11))
    return phi, psi, rho, sig


def c09():  # q -> q^3, both sides multiplied by q^3
    phi, psi, rho, sig = _sixth()
    lhs = q ** 3 * phi.subs_pow(9) - q ** 3 * psi - psi.subs_pow(9)
    rhs = q ** 3 * psi_t().subs_pow(3) * qpoch(q ** 6, None, q ** 6) ** 2 / (psi_t() * psi_t().subs_pow(9))
    return lhs, rhs


def c10():  # q -> q^3, both sides multiplied by q
    phi, psi, rho, sig = _sixth()
    lhs = PS([c * (0, 1, -1)[i % 3] for i, c in enumerate(psi.c)])
    rhs = q * psi_t() * psi_t().subs_pow(9) * qpoch(q ** 3, None, q ** 6) ** 2 / psi_t().subs_pow(3)
    return lhs, rhs


def c11():  # both sides multiplied by q
    phi, psi, rho, sig = _sixth()
    return psi.subs_pow(2) + q * rho, q * qpoch(-q, None, q * q) ** 2 * rf(1, 5)


def c12():
    phi, psi, rho, sig = _sixth()
    return F(1, 2) * phi.subs_pow(2) + sig, F(1, 2) * qpoch(-q, None, q * q) ** 2 * phi_t().subs_pow(3)


def _t():
    Mo, B = pl(-q, q * q, N + 1), _alt()
    return [Mo[n] / B[n] for n in range(N + 1)]


def c13():  # divergent series read as the mean of two consecutive partial sums (stable below q^60)
    phi, psi, rho, sig = _sixth()
    t = _t()
    mu = sum((-1) ** n * t[n] for n in range(N)) + F(1, 2) * t[N]
    return F(1, 2) * phi.subs_pow(2) + sig, phi.subs_pow(2) - mu


def c14():  # both sides multiplied by q
    phi, psi, rho, sig = _sixth()
    t = _t()
    lam = sum(qp(n) * t[n] for n in range(N))
    return psi.subs_pow(2) + q * rho, 2 * psi.subs_pow(2) + q * lam


CHECKS = {"p013-01": c01, "p013-02": c02, "p013-03": c03, "p013-04": c04, "p013-05": c05, "p013-06": c06,
          "p013-09": c09, "p013-10": c10, "p013-11": c11, "p013-12": c12, "p013-13": c13, "p013-14": c14}
