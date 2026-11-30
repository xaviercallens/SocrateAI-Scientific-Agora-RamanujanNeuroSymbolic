"""Exact checks for lost notebook page 86 (image lost_nb_p-122.jpg). See pages/p086.md and ledger/p086.json."""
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


# first row of the three-row table (p086-01), read as coefficients of q^0..q^23
ROW1 = [1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 5, 5, 6, 7, 8, 9, 10, 11]
# the series line (p086-03): 2q^8 + 2q^9 + ... + 11q^23 as written
SERIES = {8: 2, 9: 2, 10: 2, 11: 3, 12: 3, 13: 3, 14: 4, 15: 4, 16: 5, 17: 5, 18: 6, 19: 7, 20: 8, 21: 9, 22: 10,
          23: 11}


def c03():
    # the written terms of the series are the entries 8..23 of row 1 (two independent transcriptions)
    return poly((c, e) for e, c in SERIES.items()), poly((ROW1[e], e) for e in range(8, 24))


# the list p086-05 as transcribed, struck numbers included (added by the second reader)
LIST05 = [8, 11, 14, 16, 18, 19, 20, 21, 22, 23]


def c05b():
    # (1 - q) * row 1, truncated at q^23, versus 1 + sum of q^e over the list
    diff = [ROW1[0]] + [ROW1[i] - ROW1[i - 1] for i in range(1, 24)]
    return poly((c, e) for e, c in enumerate(diff)), poly([(1, 0)] + [(1, e) for e in LIST05])


CHECKS = {"p086-03": c03, "p086-05b": c05b}
