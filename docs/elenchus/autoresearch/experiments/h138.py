#!/usr/bin/env python3
"""H138 (round 10). Z^2 minus one class of a sublattice M of index m, at equal density with Z^2: per point,
((m-2) theta_Z2(q) + theta_M(q))/(m-1) at q = p^(m-1) against theta_Z2(p^m).
Statement: (m-2) theta_Z2(p^(m-1)) + theta_M(p^(m-1)) >= (m-1) theta_Z2(p^m) for the 32 sublattices of index 2..6 and p = j/20,
with equality exactly for m = 2, M = D2. Exact rationals; series cut where the tail (T1, r_2(n) <= 4n) is below 1e-60.
The pair-count formula itself is checked by brute force on coordinates for norms <= 30. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import hnf_sublattices, sublattice_series, depleted_pair_counts, series_at, terms_needed

T0 = time.time()
NMAX = 3200
FORM = lambda x, y: x * x + y * y
BOUND = 4
r = sublattice_series(((1, 0), (0, 1)), FORM, NMAX)
SUBS = [(m, b) for m in range(2, 7) for b in hnf_sublattices(m)]
SER = {(m, b): sublattice_series(b, FORM, NMAX) for m, b in SUBS}
pair_ok = all(depleted_pair_counts(b, FORM, 30) == [F((m - 2) * r[n] + SER[(m, b)][n], m - 1) for n in range(31)] for m, b in SUBS)
D2 = (2, ((2, 0), (1, 1)))
d2_identity = all(SER[D2][n] == (r[n // 2] if n % 2 == 0 else 0) for n in range(NMAX + 1))
XS = [F(j, 20) for j in range(1, 20)]
CACHE = {}


def val(c: list, q: F, key) -> tuple:
    if (key, q) not in CACHE:
        n = terms_needed(q, 60, BOUND)
        assert n <= NMAX
        CACHE[(key, q)] = series_at(c[:n + 1], q, BOUND)
    return CACHE[(key, q)]


strict, viol, k2_false, stripes_rev_false = {}, [], False, False
margin = None
for m, b in SUBS:
    st = True
    for p in XS:
        t_lo, t_hi = val(r, p ** (m - 1), "Z2")
        s_lo, s_hi = val(SER[(m, b)], p ** (m - 1), (m, b))
        u_lo, u_hi = val(r, p ** m, "Z2")
        lhs_lo, lhs_hi = (m - 2) * t_lo + s_lo, (m - 2) * t_hi + s_hi
        if not lhs_lo > (m - 1) * u_hi:
            st = False
            if (m, b) != D2:
                viol.append((m, b, str(p)))
        elif margin is None or lhs_lo - (m - 1) * u_hi < margin[0]:
            margin = (lhs_lo - (m - 1) * u_hi, m, b, str(p))
        if s_hi < t_lo:                                  # theta_M < theta_Z2: the uncorrected inequality is false here
            k2_false = True
        if m == 2 and b != D2[1] and lhs_lo > (m - 1) * u_hi:
            stripes_rev_false = True
    strict[(m, b)] = st
ok = pair_ok and d2_identity and not viol and all(strict[k] for k in strict if k != D2)
controls = {"K1 strict inequality for all 32": all(strict.values()),
            "K2 without the density correction ((m-1) theta_Z2(p^(m-1)) on the right)": not k2_false,
            "K3 the reverse inequality for the stripes of index 2": not stripes_rev_false}
cf = sum(1 for v in controls.values() if not v)
detail = {"sublattices by index": {str(m): len(hnf_sublattices(m)) for m in range(2, 7)}, "pair-count formula by brute force (norms <= 30)": pair_ok,
          "theta_D2(q) = theta_Z2(q^2) coefficientwise (the equality case)": d2_identity, "not certified strict (other than D2)": viol[:5],
          "smallest certified margin (display; index, basis, p)": [float(margin[0]), margin[1], [list(v) for v in margin[2]], margin[3]],
          "controls (True = perturbed statement still holds)": controls}
emit("H138", ok, "32 sublattices of index 2..6, p = j/20", 32 * len(XS), cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
