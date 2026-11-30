"""Exact checks for lost notebook page 83 (image lost_nb_p-119.jpg). See pages/p083.md and ledger/p083.json.

The page is numerical scratch work; the two checks below were added by the second reader."""
from fractions import Fraction as F

from qcheck import PS


def poly(terms):
    """sum c*q^e for (c, e) in terms; exponents >= PS.N are dropped."""
    c = [F(0)] * PS.N
    for co, e in terms:
        if 0 <= e < PS.N:
            c[e] += F(co)
    return PS(c)


def crank_rows(nmax):
    """rows[n] = {m: M(m, n)}: coefficient of z^m q^n in prod_{k>=1} (1-q^k)/((1-z q^k)(1-q^k/z)), n <= nmax.
    Exact integer arithmetic on Laurent polynomials in z (independent of the page)."""
    rows = [dict() for _ in range(nmax + 1)]
    rows[0][0] = 1
    for k in range(1, nmax + 1):
        new = [dict(r) for r in rows]                     # multiply by (1 - q^k)
        for n in range(nmax + 1 - k):
            for m, v in rows[n].items():
                new[n + k][m] = new[n + k].get(m, 0) - v
        rows = new
        for dz in (1, -1):                                # divide by (1 - z^dz q^k)
            for n in range(k, nmax + 1):
                for m, v in list(rows[n - k].items()):
                    rows[n][m + dz] = rows[n].get(m + dz, 0) + v
    return rows


# p083-06, the two struck rows as transcribed: exponent m -> multiplicity
ROW_POS = {16: 1, 14: 1, 13: 1, 12: 2, 11: 3, 10: 4, 9: 6, 8: 8, 7: 10, 6: 13, 5: 15, 4: 18, 3: 20, 2: 22, 1: 23, 0: 23}
ROW_NEG = {11: -1, 9: -2, 8: -1, 7: -3, 6: -3, 5: -5, 4: -4, 3: -7, 2: -6, 1: -8, 0: -6}


def c06b():
    # sum of the two rows (page)  versus  M(m, 16), m = 0..16 (computed); M(m,16) is stored at exponent m
    page = poly(list((v, m) for m, v in ROW_POS.items()) + list((v, m) for m, v in ROW_NEG.items()))
    M16 = crank_rows(16)[16]
    return page, poly((M16.get(m, 0), m) for m in range(0, 17))


# p083-08, the four rows as transcribed (exponent 2 of the third row is uncertain and left out of the check)
R1 = {11: 1, 10: 2, 9: 3, 8: 4, 7: 5, 6: 6, 5: 7, 4: 7, 3: 7}
R2 = {8: 1, 7: 2, 6: 3, 5: 4, 4: 5, 3: 6, 2: 7, 1: 7, 0: 7}
R3 = {5: 1, 4: 2, 3: 3, 1: 12, 0: 12}
R4 = {11: 1, 10: 2, 9: 3, 8: 5, 7: 7, 6: 9, 5: 12, 4: 14, 3: 16, 2: 18, 1: 19, 0: 19}
CELLS = [11, 10, 9, 8, 7, 6, 5, 4, 3, 1, 0]


def c08b():
    lhs = poly((R1.get(m, 0) + R2.get(m, 0) + R3.get(m, 0), m) for m in CELLS)
    return lhs, poly((R4[m], m) for m in CELLS)


CHECKS = {"p083-06b": c06b, "p083-08b": c08b}
