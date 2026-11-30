"""Exact checks for lost-notebook manuscript page 069 (image lost_nb_p-105.jpg).

Run through tools/lost_notebook/validate_ledger.py (qcheck on sys.path, precision 60).
The page is a bare table of coefficients; the series it is compared with (the third-order
mock theta function chi) is an identification, not written on this page (its terms are
written on manuscript page 72). A finite agreement is evidence for the reading, not a proof.
"""
from qcheck import PS, q, qpoch, agree

N = 60

# The table as read, column by column (each column is twelve consecutive exponents).
TABLE = [
    1, 1, 1, 0, 0, 0, 1, 1, 0, 0, -1, 0,          # q^0 .. q^11
    1, 1, 1, -1, 0, 0, 0, 1, 0, 0, -1, 0,         # q^12 .. q^23
    1, 1, 1, 0, -1, -1, 1, 1, 0, -1, -1, 0,       # q^24 .. q^35
    1, 2, 1, -1, -1, 0, 1, 1, 0, -1, -2, 0,       # q^36 .. q^47
    1, 2, 1, -1, -1, -1, 1, 2, 1, -1, -2, -1,     # q^48 .. q^59
    2, 2, 1, -1,                                  # q^60 .. q^63 (beyond the truncation)
]


def qp(e):
    return PS([0] * e + [1]) if e < N else PS([0])


def c01():
    chi = sum(qp(n * n) * qpoch(-q, n) / qpoch(-q ** 3, n, q ** 3) for n in range(8))
    return chi, PS(TABLE[:N])


CHECKS = {"p069-01": c01}
