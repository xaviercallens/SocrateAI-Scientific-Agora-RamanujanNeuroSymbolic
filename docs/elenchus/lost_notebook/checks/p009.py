"""Exact checks for lost-notebook manuscript page 009 (image lost_nb_p-045.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p009.md, with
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


def _tenth():
    O, M = pl(q, q * q, 12), pl(-q, q, 20)
    phi = sum(qp(n * (n + 1) // 2) / O[n + 1] for n in range(11))
    psi = sum(qp((n + 1) * (n + 2) // 2) / O[n + 1] for n in range(11))
    X = sum((-1) ** n * qp(n * n) / M[2 * n] for n in range(8))
    chi = sum((-1) ** n * qp((n + 1) ** 2) / M[2 * n + 1] for n in range(8))
    return phi, psi, X, chi


def _tw(s, m):
    """multiply the coefficient of q^n by m[n mod 3] (cube-root-of-unity dissection)."""
    return PS([c * m[i % 3] for i, c in enumerate(s.c)])


def _neg(s, k):
    """s(-q^k)."""
    return PS([c * (-1 if (i // k) % 2 else 1) for i, c in enumerate(s.subs_pow(k).c)])


# (1)-(4): q -> q^3 on both sides, so q^(1/3) becomes q.
def c05():
    phi, psi, X, chi = _tenth()
    lhs = q * q * phi.subs_pow(9) - _tw(psi, (0, 1, -1))
    rhs = -q * phi_t(-1) / phi_t(-1).subs_pow(3) * rf(1, 4, -1, -1).subs_pow(3) / qpoch(q ** 3, None, q ** 6)
    return lhs, rhs


def c06():  # both sides multiplied by q^(2/3), i.e. by q^2 after q -> q^3
    phi, psi, X, chi = _tenth()
    lhs = psi.subs_pow(9) + q * q * _tw(phi, (1, -1, 0))
    rhs = q * q * phi_t(-1) / phi_t(-1).subs_pow(3) * rf(2, 3, -1, -1).subs_pow(3) / qpoch(q ** 3, None, q ** 6)
    return lhs, rhs


def c07():
    phi, psi, X, chi = _tenth()
    lhs = X.subs_pow(9) - _tw(chi, (1, -1, 0))
    rhs = psi_t() / psi_t().subs_pow(3) * rf(4, 6, -1, -1).subs_pow(3) / qpoch(-q ** 3, None, q ** 3)
    return lhs, rhs


def c08():
    phi, psi, X, chi = _tenth()
    lhs = chi.subs_pow(9) + q * q * _tw(X, (0, 1, -1))
    rhs = -q ** 3 * psi_t() / psi_t().subs_pow(3) * rf(2, 8, -1, -1).subs_pow(3) / qpoch(-q ** 3, None, q ** 3)
    return lhs, rhs


# (5), (6): q -> q^2 on both sides; (5) is also multiplied by q (q^2 after the substitution).
def c09():
    phi, psi, X, chi = _tenth()
    lhs = q * q * phi - q * _neg(psi, 4) + chi.subs_pow(8)
    rhs = q * q * phi_t() * rf(1, 4, 1, -1).subs_pow(2) / psi_m().subs_pow(2)
    return lhs, rhs


def c10():
    phi, psi, X, chi = _tenth()
    lhs = psi + q * _neg(phi, 4) + X.subs_pow(8)
    rhs = phi_t() * rf(2, 3, -1, 1).subs_pow(2) / psi_m().subs_pow(2)
    return lhs, rhs


CHECKS = {"p009-05": c05, "p009-06": c06, "p009-07": c07, "p009-08": c08, "p009-09": c09, "p009-10": c10}
