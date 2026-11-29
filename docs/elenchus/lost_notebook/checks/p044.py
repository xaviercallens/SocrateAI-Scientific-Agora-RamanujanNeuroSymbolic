"""Exact checks for lost notebook page 44 (image lost_nb_p-080.jpg). x of the manuscript is q here."""
from fractions import Fraction as F
from qcheck import PS, q, qpoch, agree

x = q


def cf(num, depth=70):
    """1/(1 + num(1)/(1 + num(2)/(1 + ...))), cut at a depth whose tail has order >= 60."""
    v = PS([1])
    for k in range(depth, 0, -1):
        v = 1 + num(k) / v
    return 1 / v


def pr(r, m):
    return qpoch(x**r, None, x**m)


def sqrt1(t):
    """Exact square root of a power series with constant term 1."""
    s = [F(1)] + [F(0)] * (PS.N - 1)
    for n in range(1, PS.N):
        s[n] = (t.c[n] - sum(s[k] * s[n-k] for k in range(1, n))) / 2
    return PS(s)


def theta(s):
    """x d/dx (exact on a truncated series)."""
    return PS([i * c for i, c in enumerate(s.c)])


def P(m):
    return 1 - 24 * sum(n * x**(m*n) / (1 - x**(m*n)) for n in range(1, 60) if m*n < 60)


def eis():
    E1, E5 = qpoch(x), qpoch(x**5, None, x**5)
    lam = x * E5**6 / E1**6
    S = sqrt1(1 + 22*lam + 125*lam*lam)
    return E1, E5, lam, S


def ode(lam, Fl, S):
    # 1 + (25/2) lam + (5/(2 lam)) F^2 = F'(lam) S, multiplied by lam * (x d lam/dx) to stay exact
    return (lam + F(25, 2)*lam*lam + F(5, 2)*Fl*Fl) * theta(lam), lam * theta(Fl) * S


def c01():
    E1, E5, lam, S = eis()
    Fl = (S - P(1) * E5 / E1**5) / 30        # F defined by p044-01
    return ode(lam, Fl, S)


def c02():
    E1, E5, lam, S = eis()
    Fl = (S - P(1) * E5 / E1**5) / 30        # F defined by p044-01
    return P(5), E1**5 / E5 * (S - 6*Fl)


def c03():
    E1, E5, lam, S = eis()
    Fl = (S - P(5) * E5 / E1**5) / 6         # F defined by p044-02
    return ode(lam, Fl, S)


tri = lambda: sum((-1)**n * x**(n*(n+1)//2) for n in range(11))
false36 = lambda: (sum((-1)**n * x**(n*(3*n+2)) for n in range(5))
                   + sum((-1)**(n-1) * x**(n*(3*n-2)) for n in range(1, 6)))
neg = lambda s: PS([(-1)**i * c for i, c in enumerate(s.c)])   # x -> -x

CHECKS = {
    "p044-01": c01,
    "p044-02": c02,
    "p044-03": c03,
    "p044-05": lambda: (pr(1, 4) * pr(3, 4) / pr(2, 4)**2, cf(lambda k: x**k if k % 2 else x**k + x**(k//2))),
    "p044-06": lambda: (tri(), cf(lambda k: x**k if k % 2 else x**k - x**(k//2))),
    "p044-07": lambda: (pr(1, 5) * pr(4, 5) / (pr(2, 5) * pr(3, 5)), cf(lambda k: x**k)),
    "p044-08": lambda: (pr(1, 6) * pr(5, 6) / pr(3, 6)**2, cf(lambda k: x**k + x**(2*k))),
    "p044-09": lambda: (neg(pr(1, 6) * pr(5, 6) / pr(3, 6)**2), cf(lambda k: x**(2*k) + (-1)**k * x**k)),
    "p044-10": lambda: (false36(), cf(lambda k: x**(2*k) - x**k)),
    "p044-11": lambda: (neg(false36()), cf(lambda k: x**(2*k) - (-1)**k * x**k)),
    "p044-12": lambda: (pr(1, 8) * pr(7, 8) / (pr(3, 8) * pr(5, 8)), cf(lambda k: x**(2*k) + x**k if k % 2 else x**(2*k))),
    "p044-13": lambda: (neg(pr(1, 8) * pr(7, 8) / (pr(3, 8) * pr(5, 8))), cf(lambda k: x**(2*k) - x**k if k % 2 else x**(2*k))),
    "p044-14": lambda: (tri(), cf(lambda k: x**(2*k-1) + x**(2*k))),
    "p044-15": lambda: (qpoch(-x**3, None, x**4) / qpoch(-x, None, x**4),
                        cf(lambda k: x**(2*k-1) if k % 2 else x**(2*k-1) + x**k)),
    "p044-16": lambda: (sum(x**(n*(3*n+1)//2) for n in range(7)) - sum(x**(n*(3*n-1)//2) for n in range(1, 7)),
                        2 / (2 + 2*x / (1 / cf(lambda k: x**(k+1) + x**(2*k+1))))),
}
