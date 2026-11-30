"""Exact checks for lost-notebook manuscript page 093 (image lost_nb_p-129.jpg). See pages/p093.md.

q is Ramanujan's x. Sheets (1) and (4) of a letter to Hardy on sums of fourth powers.
A finite agreement is evidence for the reading, not a proof."""
from fractions import Fraction as F

from qcheck import PS, q, qpoch, agree  # noqa: F401

R = 12  # |mu|, |nu| <= R covers every mu^2+mu*nu+nu^2 < 60 (the form is >= 3/4 max(mu,nu)^2)


def chi(n):
    """The character mod 3: 1, -1, 0 for n = 1, 2, 0 mod 3."""
    return (0, 1, -1)[n % 3]


def series(pairs):
    c = [F(0)] * PS.N
    for co, e in pairs:
        if 0 <= e < PS.N:
            c[e] += F(co)
    return PS(c)


def phi(m):
    """phi(x^m) = x^m + x^(4m) + x^(9m) + ..."""
    return series((1, m * k * k) for k in range(1, 9))


def p02():
    lhs = series((1, mu * mu + mu * nu + nu * nu) for mu in range(-R, R + 1) for nu in range(-R, R + 1))
    rhs = PS([1])
    for n in range(1, PS.N):
        if chi(n):
            rhs = rhs + 6 * chi(n) * series((1, n * m) for m in range(1, PS.N))
    return lhs, rhs


def p04():
    lhs = series((1, (mu * mu + mu * nu + nu * nu) ** 2) for mu in range(-R, R + 1) for nu in range(-R, R + 1))
    rhs = PS([1])
    for n in range(1, 8):
        if chi(n):
            rhs = rhs + 6 * chi(n) * phi(n * n)
    return lhs, rhs


CHECKS = {"p093-04": p02, "p093-06": p04}
