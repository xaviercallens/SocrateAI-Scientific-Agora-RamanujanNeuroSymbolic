"""Exact checks for lost-notebook manuscript page 010 (image lost_nb_p-046.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
Every series is built from the general term stated under "Reading:" in pages/p010.md, with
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


def _xy(a, b, i, j):
    """p010-01 as re-read by the second reader, at x = q^i, y = q^j.

    Left: the n-th denominator carries a factor y^n in the ink ('y(1-ax)(1-by)', 'y^2(1-ax)(1-ax^2)...'),
    so the general term is (ab)^n (xy)^(n(n+1)/2) / (y^n (ax;x)_n (by;y)_n).
    Right: 1 - b + b * sum (ab)^n (xy)^(n(n+1)/2) / ((ax;x)_(n+1) (by;y)_n).
    """
    AX, BY = pl(a * qp(i), qp(i), 14), pl(b * qp(j), qp(j), 14)
    T = lambda n: n * (n + 1) // 2
    lhs = sum((a * b) ** n * qp((i + j) * T(n) - j * n) / (AX[n] * BY[n]) for n in range(12))
    rhs = 1 - b + b * sum((a * b) ** n * qp((i + j) * T(n)) / (AX[n + 1] * BY[n]) for n in range(12))
    return lhs, rhs


def c01():  # x = q, y = q^2, a = 2, b = 3
    return _xy(F(2), F(3), 1, 2)


def c01b():  # x = q^2, y = q, a = -1/3, b = 1/2
    return _xy(F(-1, 3), F(1, 2), 2, 1)


def c01c():  # x = q^3, y = q^2, a = 5/7, b = -2
    return _xy(F(5, 7), F(-2), 3, 2)


def _m(ex, shift):
    Q4, Mo = pl(q ** 4, q ** 4, 10), pl(-q, q * q, 10)
    return sum((-1) ** n * qp(ex(n)) / (Q4[n] * Mo[n + shift]) for n in range(8))


_E = lambda: qpoch(q * q, None, q * q)
_S = lambda: qpoch(q ** 7, None, q ** 7)


def c02():
    return _m(lambda n: n * n, 0), (rf(10, 11) - q * rf(4, 17)) / _E()


def c03():
    return _m(lambda n: n * n, 0), _S() / _E() * rf(2, 5, -1, -1) / rf(1, 6)


def c04():
    return _m(lambda n: n * (n + 2), 0), (rf(8, 13) - q * q * rf(1, 20)) / _E()


def c05():
    return _m(lambda n: n * (n + 2), 0), _S() / _E() * rf(3, 4, -1, -1) / rf(2, 5)


def c06():
    return _m(lambda n: n * (n + 2), 1), (rf(5, 16) - q * rf(2, 19)) / _E()


def c07():
    return _m(lambda n: n * (n + 2), 1), _S() / _E() * rf(1, 6, -1, -1) / rf(3, 4)


def _ab(a, b, n):
    Qq, A = pl(q, q, 12), pl(-a * q, q, 12 * n)
    B, Qn = pl(-b * qp(n), qp(n)), pl(qp(n), qp(n), 12)
    lhs = B[N] * sum(a ** k * qp(k * (k + 1) // 2) / (Qq[k] * B[k]) for k in range(11))
    rhs = pl(-a * q)[N] * sum(b ** k * qp(n * k * (k + 1) // 2) / (Qn[k] * A[n * k]) for k in range(11))
    return lhs, rhs


def c08():
    return _ab(F(2), F(3), 2)


def c08b():
    return _ab(F(-1, 3), F(1, 2), 3)


def c08c():
    return _ab(F(2), F(3), 1)


def c09():
    Qq = pl(q)
    return sum(qp(n) / Qq[n] ** 2 for n in range(N)), theta(lambda n: ((-1) ** n, n * (n + 1) // 2), 0, 11) / Qq[N] ** 2


def c10():
    Qq = pl(q)
    return (sum(qp(2 * n) / Qq[n] ** 2 for n in range(N // 2)),
            theta(lambda n: ((-1) ** n * (2 if n else 1), n * (n + 1) // 2), 0, 11) / Qq[N] ** 2)


def c11():
    Qq, Q2 = pl(q, q, 12), pl(q * q, q * q, 12)
    lhs = phi_t(-1) * sum(qp(n * (n + 1) // 2) / Qq[n] ** 2 for n in range(11))
    rhs = sum((-1) ** n * qp(n * (n + 1) // 2) / Q2[n] for n in range(11))
    return lhs, rhs


CHECKS = {"p010-01": c01, "p010-01b": c01b, "p010-01c": c01c, "p010-02": c02, "p010-03": c03, "p010-04": c04, "p010-05": c05, "p010-06": c06,
          "p010-07": c07, "p010-08": c08, "p010-08b": c08b, "p010-08c": c08c, "p010-09": c09, "p010-10": c10,
          "p010-11": c11}
