"""Exact check for lost notebook page 126 (image lost_nb_p-162.jpg).

The page lists the integers I..XII; they are read as the coefficients a_1..a_12 of
1/E_6(q) = 1/(1 - 504 sum_{n>=1} sigma_5(n) q^n)  (the series written on page 125).
The check compares the polynomial 1 + sum_{k=1..12} a_k q^k built from the digits read on the
page with the exact expansion truncated at q^12. The decimal approximations on the page are
not power series and are not checked here.
"""
from qcheck import PS, q, qpoch, agree  # noqa: F401

PAGE = [
    1,
    504,
    270648,
    144912096,
    77599626552,
    41553943041744,
    22251789971649504,
    11915647845248387520,
    6380729991419236488504,
    3416827666558895485479576,
    1829682703808504464920468048,
    979779820147442370107345764512,
    524663917940510191509934144603104,
]


def sigma5(n):
    return sum(d ** 5 for d in range(1, n + 1) if n % d == 0)


def c01():
    e6 = PS([1] + [-504 * sigma5(n) for n in range(1, PS.N)])
    inv = PS([1]) / e6
    return PS(PAGE), PS(inv.c[: len(PAGE)])


CHECKS = {"p126-01": c01}
