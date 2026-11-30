"""Exact checks for lost notebook page 87 (image lost_nb_p-123.jpg). See pages/p087.md and ledger/p087.json.

The page is a table of p(n) mod 2, 3, 5, 7, 11 (n = 1..47 legible). Each check compares the cells read from the image
(None = illegible, left out) with the partition function computed exactly."""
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
# n: residues of p(n) mod 2, 3, 5, 7, 11 as read from the image
ROWS = {
    1: [1, 1, N_, N_, N_], 2: [0, 2, N_, 2, 2], 3: [N_, N_, 3, 3, 3], 4: [N_, N_, N_, 5, 5], 5: [1, 1, 2, 0, 7],
    6: [1, 2, 1, 4, 0], 7: [1, 0, 0, N_, 4], 8: [0, 1, 2, 1, 0], 9: [0, 0, 0, 2, 8], 10: [0, 0, 2, 0, 9],
    11: [0, 2, 1, 0, 1], 12: [1, 2, 2, 0, 0], 13: [1, 2, 1, 3, 2], 14: [1, 0, 0, 2, 3], 15: [0, 2, 1, 1, 0],
    16: [1, 0, 1, 0, 0], 17: [1, 0, 2, 3, 0], 18: [1, 1, 0, 0, 0], 19: [0, 1, 0, 0, 6], 20: [1, 0, 2, 4, 0],
    21: [0, 0, 2, 1, 0], 22: [0, 0, 2, 1, 1], 23: [1, 1, 0, 2, 1], 24: [1, 0, 0, 0, 2], 25: [0, 2, 3, 5, 0],
    26: [0, 0, 1, 0, 5], 27: [0, 1, 0, 0, 7], 28: [0, 1, 3, 1, 0], 29: [1, 2, 0, 1, 0], 30: [0, 0, 4, 4, 5],
    31: [0, 2, 2, N_, 0], 32: [1, 0, 4, 5, 0], 33: [1, 0, 3, 0, 1], 34: [0, 1, N_, 4, 1], 35: [1, 0, 3, 1, 0],
    36: [1, 1, 2, 1, 3], 37: [1, 1, 2, 0, 0], 38: [1, 2, 0, 3, 0], 39: [1, 0, 0, 0, 0], 40: [0, 0, 3, 0, 4],
    41: [1, 0, 3, 0, 0], 42: [0, 2, 4, 2, 0], 43: [1, 0, N_, 2, N_], 44: [1, 1, 0, N_, 1], 45: [N_, 1, N_, N_, 1],
    46: [N_, 0, 3, N_, N_], 47: [N_, N_, N_, N_, N_],
}
# rows 5..17 carry four more columns: p(n) mod 13, 17, 19, 23
EXTRA = {
    5: [N_, N_, N_, N_], 6: [11, 11, 11, N_], 7: [2, N_, N_, N_], 8: [9, N_, 3, N_], 9: [4, 13, 11, 7],
    10: [3, 8, 4, 19], 11: [4, 5, 18, 10], 12: [12, N_, 1, 8], 13: [10, 16, 6, 9], 14: [5, N_, 2, 20],
    15: [7, 6, 5, 15], 16: [10, N_, 3, 1], 17: [11, 8, 12, 21],
}
EXTRA_MODS = (13, 17, 19, 23)
# tallies: number of n in a range with p(n) = r (mod m), as read (None = blot)
TALLY_1_50 = {3: [22, 14, 14], 5: [15, 9, 12, 9, 5], 7: [17, 11, 8, 6, N_, N_, N_]}
TALLY_51_100 = {2: [21, 29], 3: [N_, N_, 20], 5: [17, 6, 7, 8, 12]}


def extra_check():
    p = partitions(17)
    cells = [(4 * (n - 5) + j, r[j], p[n] % EXTRA_MODS[j]) for n, r in EXTRA.items() for j in range(4)
             if r[j] is not None]
    return poly((v, e) for e, v, _ in cells), poly((w, e) for e, _, w in cells)


def tally_check(tally, lo, hi):
    p = partitions(hi)
    cells, e = [], 0
    for m, vals in tally.items():
        for r, v in enumerate(vals):
            if v is not None:
                cells.append((e, v, sum(1 for n in range(lo, hi + 1) if p[n] % m == r)))
            e += 1
    return poly((v, e) for e, v, _ in cells), poly((w, e) for e, _, w in cells)


CHECKS = {
    "p087-01": lambda: cells_check(ROWS, 1, 0, 2),
    "p087-02": lambda: cells_check(ROWS, 1, 1, 3),
    "p087-03": lambda: cells_check(ROWS, 1, 2, 5),
    "p087-04": lambda: cells_check(ROWS, 1, 3, 7),
    "p087-05": lambda: cells_check(ROWS, 1, 4, 11),
    "p087-06": extra_check,
    "p087-07": lambda: tally_check(TALLY_1_50, 1, 50),
    "p087-08": lambda: tally_check(TALLY_51_100, 51, 100),
}
