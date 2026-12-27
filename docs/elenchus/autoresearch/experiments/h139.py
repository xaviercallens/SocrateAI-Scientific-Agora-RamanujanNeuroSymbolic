#!/usr/bin/env python3
"""H139 (round 10). The triangular lattice A2 (norm X^2 + XY + Y^2) minus one class of a sublattice M of index m <= 6, equal density:
(m-2) theta_A2(p^(m-1)) + theta_M(p^(m-1)) > (m-1) theta_A2(p^m), p = j/20. (A consequence of the universal optimality of A2, if proved.)
Method of h138.py with r_A(n) <= 6n. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import hnf_sublattices, sublattice_series, depleted_pair_counts, series_at, terms_needed

T0 = time.time()
NMAX = 3200
FORM = lambda x, y: x * x + x * y + y * y
BOUND = 6
r = sublattice_series(((1, 0), (0, 1)), FORM, NMAX)
SUBS = [(m, b) for m in range(2, 7) for b in hnf_sublattices(m)]
SER = {(m, b): sublattice_series(b, FORM, NMAX) for m, b in SUBS}
pair_ok = all(depleted_pair_counts(b, FORM, 30) == [F((m - 2) * r[n] + SER[(m, b)][n], m - 1) for n in range(31)] for m, b in SUBS)
HONEY = (3, ((3, 0), (1, 1)))
KAGOME = (4, ((2, 0), (0, 2)))
honey_ok = all(SER[HONEY][n] == (r[n // 3] if n % 3 == 0 else 0) for n in range(NMAX + 1))
kag_ok = all(SER[KAGOME][n] == (r[n // 4] if n % 4 == 0 else 0) for n in range(NMAX + 1))
XS = [F(j, 20) for j in range(1, 20)]
CACHE = {}


def val(c: list, q: F, key) -> tuple:
    if (key, q) not in CACHE:
        n = terms_needed(q, 60, BOUND)
        assert n <= NMAX
        CACHE[(key, q)] = series_at(c[:n + 1], q, BOUND)
    return CACHE[(key, q)]


viol, k2_false, honey_rev_false, margin = [], False, False, None
for m, b in SUBS:
    for p in XS:
        t_lo, t_hi = val(r, p ** (m - 1), "A2")
        s_lo, s_hi = val(SER[(m, b)], p ** (m - 1), (m, b))
        u_lo, u_hi = val(r, p ** m, "A2")
        lhs_lo = (m - 2) * t_lo + s_lo
        if not lhs_lo > (m - 1) * u_hi:
            viol.append((m, b, str(p)))
        elif margin is None or lhs_lo - (m - 1) * u_hi < margin[0]:
            margin = (lhs_lo - (m - 1) * u_hi, m, b, str(p))
        if s_hi < t_lo:
            k2_false = True
        if (m, b) == HONEY and lhs_lo > (m - 1) * u_hi:
            honey_rev_false = True
ok = pair_ok and not viol
controls = {"K1 the reverse inequality for the honeycomb": not honey_rev_false, "K2 without the density correction": not k2_false}
cf = sum(1 for v in controls.values() if not v)
detail = {"sublattices by index": {str(m): len(hnf_sublattices(m)) for m in range(2, 7)}, "pair-count formula by brute force (norms <= 30)": pair_ok,
          "the bases used for honeycomb and kagome are sqrt3 A2 and 2 A2 (coefficientwise)": [honey_ok, kag_ok],
          "not certified": viol[:5], "smallest certified margin (display; index, basis, p)": [float(margin[0]), margin[1], [list(v) for v in margin[2]], margin[3]],
          "controls (True = perturbed statement still holds)": controls}
emit("H139", ok, "32 sublattices of index 2..6, p = j/20", 32 * len(XS), cf, len(controls), T0, detail)
if not (honey_ok and kag_ok and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
