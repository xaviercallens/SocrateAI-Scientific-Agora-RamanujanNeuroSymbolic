"""Exact checks for lost-notebook manuscript page 067 (image lost_nb_p-103.jpg).

Run through tools/lost_notebook/validate_ledger.py (qcheck on sys.path, precision 60).
Only the last two lines of the page are checked: the list of exponents written there is
compared with the generalized pentagonal numbers. A finite agreement is evidence for the
reading, not a proof.
"""
from qcheck import PS, q, qpoch, agree

N = 60

WRITTEN = [0, 1, 2, 5, 7, 12, 15, 22, 26, 35, 40, 51, 57, 70, 77, 92, 100]


def c12():
    lhs = [0] * N
    for e in WRITTEN:
        if e < N:
            lhs[e] += 1
    rhs = [0] * N
    for n in range(-8, 9):
        e = n * (3 * n - 1) // 2
        if e < N:
            rhs[e] += 1
    return PS(lhs), PS(rhs)


CHECKS = {"p067-12": c12}
