"""Exact checks for lost-notebook manuscript page 089 (image lost_nb_p-125.jpg). See pages/p089.md.

The page continues the table of pages 87-88: p(n) mod 2, 3, 5, 7, 11, here for n = 151..200.
Only the cells read from the image BEFORE the residues were computed are checked (27 cells in
rows 151..160, 7 of them added by the second reader); every other cell is left out (None). A finite agreement is evidence, not a proof."""
from fractions import Fraction as F

from qcheck import PS, q, qpoch, agree  # noqa: F401

MODS = (2, 3, 5, 7, 11)
N_ = None
ROWS = {
    151: [N_, N_, N_, N_, 6],  # rows 151-153, 154 (cols 1-3), 155 (col 4): added by the second reader
    152: [N_, N_, N_, N_, 0],
    153: [N_, N_, N_, N_, 0],
    154: [0, 1, 0, N_, 2],
    155: [1, 1, N_, 6, 1],
    156: [1, 2, N_, 3, 4],
    157: [N_, N_, N_, N_, 3],
    158: [0, 1, 2, 1, 5],
    159: [N_, N_, N_, N_, 7],
    160: [0, 0, 1, 1, 0],
}


def partitions(n):
    p = [1] + [0] * n
    for k in range(1, n + 1):
        for m in range(k, n + 1):
            p[m] += p[m - k]
    return p


def cells():
    """The cell (row n, column c) sits at exponent 5*(n-151)+c; legible cells only."""
    p = partitions(200)
    a, b = [F(0)] * PS.N, [F(0)] * PS.N
    for n, r in ROWS.items():
        for c, v in enumerate(r):
            if v is not None:
                a[5 * (n - 151) + c] = F(v)
                b[5 * (n - 151) + c] = F(p[n] % MODS[c])
    return PS(a), PS(b)


CHECKS = {"p089-01": cells}
