"""Exact checks for lost notebook page 85 (image lost_nb_p-121.jpg). See pages/p085.md and ledger/p085.json."""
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



def bilateral(expo):
    """sum_{n in Z} (-1)^n q^{expo(n)} / (1 - q^{5n+1}), with the terms n = -m < 0 rewritten as
    (-1)^{m-1} q^{expo(-m) + 5m - 1} / (1 - q^{5m-1}) (this is how the page writes them)."""
    s = PS([0])
    for n in range(0, 8):
        s = s + (-1) ** n * qp(expo(n)) / (1 - qp(5 * n + 1))
    for m in range(1, 8):
        s = s + (-1) ** (m - 1) * qp(expo(-m) + 5 * m - 1) / (1 - qp(5 * m - 1))
    return s


def c01():
    # reading of p085-01 (without the factor 2) = (q^5;q^5)_inf sum q^{5n^2}/((q;q^5)_{n+1}(q^4;q^5)_n)
    q5 = q ** 5
    lhs = bilateral(lambda n: 5 * n * (3 * n + 1) // 2)
    rhs = qpoch(q5, None, q5) * sum((qp(5 * n * n) / (qpoch(q, n + 1, q5) * qpoch(q ** 4, n, q5))
                                     for n in range(5)), PS([0]))
    return lhs, rhs


def c02():
    # reading of p085-02 = (q^5;q^5)_inf^2 / ((q;q^5)_inf (q^4;q^5)_inf)
    q5 = q ** 5
    lhs = bilateral(lambda n: 5 * n * (n + 1) // 2)
    rhs = qpoch(q5, None, q5) ** 2 / (qpoch(q, None, q5) * qpoch(q ** 4, None, q5))
    return lhs, rhs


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


# p085-03 (added by the second reader): rows 1..6 of the sideways table, as transcribed, in the basis (1, a_1, a_2)
TABLE = {1: (-1, 1, 0),     # a_1 - 1
         2: (0, 0, 1),      # a_2
         3: (0, -1, -1),    # -a_2 - a_1
         4: (0, -1, 0),     # -a_1
         5: (0, 0, 0),      # 0
         6: (-1, 0, -1)}    # -(a_2 + 1)


def reduce7(row):
    """sum_m M z^m at z = exp(2 pi i/7), a_k = z^k + z^-k, a_3 = -1 - a_1 - a_2: coordinates on (1, a_1, a_2)."""
    c = [F(0)] * 4
    for m, v in row.items():
        r = m % 7
        r = min(r, 7 - r)
        c[r] += F(v) if r == 0 else F(v, 2)      # M(m) = M(-m): each a_r collects the pair m, -m
    return c[0] - c[3], c[1] - c[3], c[2] - c[3]


def c03b():
    rows = crank_rows(6)
    page = poly((TABLE[n][j], 3 * (n - 1) + j) for n in TABLE for j in range(3))
    comp = poly((reduce7(rows[n])[j], 3 * (n - 1) + j) for n in TABLE for j in range(3))
    return page, comp


CHECKS = {"p085-01b": c01, "p085-02b": c02, "p085-03b": c03b}
