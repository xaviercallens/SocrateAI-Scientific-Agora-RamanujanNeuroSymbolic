"""Exact checks for lost notebook page 82 (image lost_nb_p-118.jpg). See pages/p082.md and ledger/p082.json."""
from fractions import Fraction as F

from qcheck import PS, q, qpoch, agree  # noqa: F401


def qp(e):
    """q^e (zero series if e is outside [0, PS.N))."""
    return PS([0] * e + [1]) if 0 <= e < PS.N else PS([0])


def poly(terms):
    """sum c*q^e for (c, e) in terms; exponents >= PS.N are dropped."""
    c = [F(0)] * PS.N
    for co, e in terms:
        if 0 <= e < PS.N:
            c[e] += F(co)
    return PS(c)


def trunc(s, d):
    """Keep the coefficients of q^0..q^d only."""
    return PS(s.c[: d + 1])


def partitions(n):
    p = [1] + [0] * n
    for k in range(1, n + 1):
        for m in range(k, n + 1):
            p[m] += p[m - k]
    return p



def f(a, Q):
    """f(a) = sum_{n>=0} a^{3n} Q^{n(3n+1)/2} (1 - a^2 Q^{2n+1}); a may be a number or a series, Q a series."""
    s = PS([0])
    for n in range(8):
        s = s + a ** (3 * n) * Q ** (n * (3 * n + 1) // 2) * (1 - a * a * Q ** (2 * n + 1))
    return s


def c04(a):
    """[Not on the page] 2/(1+a) sum q^n/((-aq)_n(-q/a)_n)
       = f(a) + f(1/a)/a - sum_{n>=0}(-1)^n (a^{2n+1}+a^{-2n-1}) q^{n(n+1)/2} / ((1+a)(-aq)_inf(-q/a)_inf)."""
    a = F(a)
    S = sum((qp(n) / (qpoch(-a * q, n) * qpoch(-q / a, n)) for n in range(PS.N)), PS([0]))
    theta = poly(((-1) ** n * (a ** (2 * n + 1) + a ** (-2 * n - 1)), n * (n + 1) // 2) for n in range(12))
    P = qpoch(-a * q) * qpoch(-q / a)
    return 2 * S / (1 + a), f(a, q) + f(1 / a, q) / a - theta / ((1 + a) * P)


# a = -q^{-k/5}, after q -> q^5: a = -q^{-k}, 1/a = -q^k, base Q = q^5.  f(a) and f(1/a)/a are then
# polynomials-in-q series; they are built term by term (negative powers of q cancel inside each term).
def f_spec(k):
    """f(a) at a = -q^{-k}, Q = q^5: sum (-1)^n q^{-3kn + 5n(3n+1)/2} (1 - q^{10n+5-2k})."""
    t = []
    for n in range(6):
        e = -3 * k * n + 5 * n * (3 * n + 1) // 2
        t += [((-1) ** n, e), (-((-1) ** n), e + 10 * n + 5 - 2 * k)]
    return poly(t)


def g_spec(k):
    """f(1/a)/a at a = -q^{-k}, Q = q^5: -q^k sum (-1)^n q^{3kn + 5n(3n+1)/2} (1 - q^{10n+5+2k})."""
    t = []
    for n in range(6):
        e = k + 3 * k * n + 5 * n * (3 * n + 1) // 2
        t += [(-((-1) ** n), e), ((-1) ** n, e + 10 * n + 5 + 2 * k)]
    return poly(t)


L15 = [(1, 0), (-1, 1), (-1, 4), (1, 15), (1, 23)]            # 1 - q - q^4 + q^15 + q^23
L16 = [(-1, 2), (1, 11), (1, 18)]                             # -q^2 + q^11 + q^18
L17 = [(1, 0), (-1, 3), (-1, 7), (1, 20), (1, 29)]            # 1 - q^3 - q^7 + q^20 + q^29
L18 = [(-1, 1), (1, 8), (1, 14), (-1, 31)]                    # -q + q^8 + q^14 - q^31
L19 = [(1, 0), (1, 1), (1, 3), (1, 7), (-1, 8), (-1, 14), (-1, 20), (-1, 29), (1, 31)]  # inside 2 - ( ... )


def c06():
    """[Not on the page] the a = -q^{-1/5} case of c04 after q -> q^5:
       -2q sum q^{5n}/((q;q^5)_{n+1}(q^4;q^5)_n) = f + f(1/a)/a - Theta/((q;q^5)_inf (q^4;q^5)_inf),
       Theta = sum_{n>=0} (-1)^n (q^{5n(n+1)/2-2n} + q^{5n(n+1)/2+2n+2})."""
    q5 = q ** 5
    S = sum((qp(5 * n) / (qpoch(q, n + 1, q5) * qpoch(q ** 4, n, q5)) for n in range(13)), PS([0]))
    Th = poly([((-1) ** n, 5 * n * (n + 1) // 2 - 2 * n) for n in range(8)]
              + [((-1) ** n, 5 * n * (n + 1) // 2 + 2 * n + 2) for n in range(8)])
    return -2 * q * S, f_spec(1) + g_spec(1) - Th / (qpoch(q, None, q5) * qpoch(q ** 4, None, q5))


CHECKS = {
    "p082-04b": lambda: c04(2),
    "p082-04c": lambda: c04(F(1, 3)),
    "p082-06b": c06,
    # written leading terms against the series, compared through the last written exponent only
    "p082-15": lambda: (poly(L15), trunc(f_spec(2), 23)),
    "p082-16": lambda: (poly(L16), trunc(g_spec(2), 18)),
    "p082-17": lambda: (poly(L17), trunc(f_spec(1), 29)),
    "p082-18": lambda: (poly(L18), trunc(g_spec(1), 31)),
    # 2 - (1 + q + q^3 + q^7 - q^8 - q^14 - q^20 - q^29 + q^31) = (line 17) + (line 18), exact polynomial identity
    "p082-19": lambda: (2 - poly(L19), poly(L17) + poly(L18)),
}
