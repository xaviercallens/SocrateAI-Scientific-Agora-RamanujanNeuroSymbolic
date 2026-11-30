"""Exact checks for lost notebook page 64 (image lost_nb_p-100.jpg). See pages/p064.md and ledger/p064.json."""
from qcheck import PS, q, qpoch, agree  # noqa: F401

# coefficients of q^0..q^33 as written on the page
W = [1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 2, 3, 2, 3, 2, 3, 3]


def trunc(s, d):
    return PS(PS._lift(s).c[: d + 1])


def quotient():
    """(q^11;q^11)_inf^2 / sum_n (-1)^n q^{n(11n+7)/2}  =  (q^11;q^11)_inf / ((q^2;q^11)_inf (q^9;q^11)_inf)."""
    q11 = q ** 11
    E11 = qpoch(q11, None, q11)
    c = [0] * PS.N
    for n in range(-PS.N, PS.N + 1):
        e = n * (11 * n + 7) // 2
        if 0 <= e < PS.N:
            c[e] += (-1) ** n
    return E11 * E11 / PS(c)


CHECKS = {
    "p064-05": lambda: (trunc(qpoch(q), 11), PS([1, -1, -1, 0, 0, 1, 0, 1])),
    "p064-06": lambda: (trunc(qpoch(q) ** 2, 7), PS([1, -2, -1, 2, 1, 2, -2])),
    "p064-07": lambda: (trunc(quotient(), 33), PS(W)),
}
