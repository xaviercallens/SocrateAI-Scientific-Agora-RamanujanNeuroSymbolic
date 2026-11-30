"""Exact checks for lost notebook page 63 (image lost_nb_p-099.jpg). See pages/p063.md and ledger/p063.json."""
from qcheck import PS, q, qpoch, agree  # noqa: F401

# coefficients of q^0..q^100 as written on the page (the validator compares the first 60)
W = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 5, 5, 5, 6, 6, 6,
     7, 7, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 16, 17, 17, 18, 18, 20, 20, 21, 22, 23,
     24, 25, 26, 27, 28, 30, 30, 32, 33, 34, 35, 37, 38, 40, 41, 43, 44, 46, 47, 50, 51, 53, 55, 57, 59, 62, 63,
     66, 68, 71, 72, 76, 78, 81, 83, 87]


def quotient():
    """(q^11;q^11)_inf^2 / sum_n (-1)^n q^{n(11n+9)/2}  =  (q^11;q^11)_inf / ((q;q^11)_inf (q^10;q^11)_inf)."""
    q11 = q ** 11
    E11 = qpoch(q11, None, q11)
    c = [0] * PS.N
    for n in range(-PS.N, PS.N + 1):
        e = n * (11 * n + 9) // 2
        if 0 <= e < PS.N:
            c[e] += (-1) ** n
    return E11 * E11 / PS(c)


CHECKS = {"p063-02": lambda: (quotient(), PS(W))}
