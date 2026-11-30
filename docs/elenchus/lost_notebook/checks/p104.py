"""Exact checks for lost-notebook manuscript page 104 (image lost_nb_p-140.jpg).

Run through tools/lost_notebook/validate_ledger.py (which puts qcheck on sys.path, precision 60).
p104-01: the 13 tabulated coefficients p_0..p_12 against the expansion of
1/(1 - 504 sum_{k>=1} k^5 x^k/(1-x^k)), both sides cut after x^12 (the table stops there).
Only 13 coefficients are tested; agree() returns 60 because both sides are polynomials of degree 12.
A finite agreement is evidence for the reading, not a proof.
"""
from qcheck import PS, q, qpoch, agree  # noqa: F401

N = 60
TABLE = [1, 504, 270648, 144912096, 77599626552, 41553943041744, 22251789971649504, 11915647845248387520, 6380729991419236488504, 3416827666558895485479576, 1829682703808504464920468048, 979779820147442370107345764512, 524663917940510191509934144603104]


def e6():
    c = [0] * N
    c[0] = 1
    for k in range(1, N):
        for j in range(1, N):
            if k * j < N:
                c[k * j] -= 504 * k ** 5
    return PS(c)


def p104_01():
    full = PS([1]) / e6()
    return PS(full.c[:13]), PS(TABLE)


CHECKS = {"p104-01": p104_01}
