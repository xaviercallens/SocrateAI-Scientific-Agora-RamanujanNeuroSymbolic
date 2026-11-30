"""Exact checks for lost notebook page 88 (image lost_nb_p-124.jpg). See pages/p088.md and ledger/p088.json.

Continuation of the table of page 87: p(n) mod 2, 3, 5, 7, 11 for n = 51..100 (left) and 101..150 (right).
Only the left column is checked here; the right column is too overlaid by show-through for an independent reading."""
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


def partitions(n):
    p = [1] + [0] * n
    for k in range(1, n + 1):
        for m in range(k, n + 1):
            p[m] += p[m - k]
    return p


def cells_check(rows, n0, col, mod):
    """rows: {n: [readings]} (None = illegible cell). Compares, on the legible cells only, the transcribed
    residue in column col with p(n) mod `mod`; the cell of row n sits at exponent n - n0."""
    p = partitions(max(rows))
    lhs = poly((r[col], n - n0) for n, r in rows.items() if r[col] is not None)
    rhs = poly((p[n] % mod, n - n0) for n, r in rows.items() if r[col] is not None)
    return lhs, rhs


N_ = None
ROWS = {
    51: [1, 0, 3, 4, 0], 52: [1, 0, 4, 0, 0], 53: [1, 0, 1, 0, 8], 54: [1, 1, 0, 0, 0], 55: [0, 1, 1, 0, 1],
    56: [1, 2, 3, 3, 0], 57: [0, 0, 4, 2, 2], 58: [0, 2, 0, 2, 0], 59: [0, 1, 0, 3, 0], 60: [1, 2, 2, 5, 7],
    61: [1, 0, 0, 0, 0], 62: [0, 1, 1, 4, 0], 63: [1, 0, 4, 2, 6], 64: [0, 1, 0, 2, N_], 65: [0, 2, 3, 2, 9],
    66: [0, 2, N_, 3, N_], 67: [1, 2, 4, 5, N_], 68: [1, 0, 0, 0, 2], 69: [N_, 2, 0, 4, 3], 70: [0, 0, 3, 3, 5],
    71: [1, 0, 0, 2, 7], 72: [N_, 1, 3, 4, 0], 73: [1, 1, 4, 6, 4], 74: [0, 2, 0, N_, 0], 75: [0, 0, 4, 0, 0],
    76: [1, 2, 1, 0, N_], 77: [1, 1, 3, N_, N_], 78: [0, 2, 4, 2, 0], 79: [N_, 2, 0, 4, 2], 80: [0, 0, 1, 3, 3],
    81: [1, 1, 2, 5, 0], 82: [1, N_, 0, 0, 0], 83: [1, 2, 4, 0, N_], 84: [0, 2, 0, 3, 0], 85: [1, 2, 2, 3, 0],
    86: [0, 1, 2, 6, 8], 87: [1, 2, 3, 6, 0], 88: [1, 0, 4, 3, N_], 89: [1, 1, 0, 0, 1], 90: [1, 2, 3, 1, 2],
    91: [1, 1, 4, 3, 3], 92: [1, 2, 2, 3, 5], 93: [1, 2, 2, 4, 7], 94: [0, 2, 0, 3, 0], 95: [N_, 1, 4, 5, 4],
    96: [0, 2, 4, 0, N_], 97: [0, 0, 0, 0, 8], 98: [0, 1, 1, 4, N_], 99: [1, 1, 0, 3, N_], 100: [0, 1, 2, 4, N_],
}

CHECKS = {
    "p088-01": lambda: cells_check(ROWS, 51, 0, 2),
    "p088-02": lambda: cells_check(ROWS, 51, 1, 3),
    "p088-03": lambda: cells_check(ROWS, 51, 2, 5),
    "p088-04": lambda: cells_check(ROWS, 51, 3, 7),
    "p088-05": lambda: cells_check(ROWS, 51, 4, 11),
}
