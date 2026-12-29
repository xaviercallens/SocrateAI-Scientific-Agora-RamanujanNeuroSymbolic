#!/usr/bin/env python3
"""H163 (round 14, re-test of the correction of H157 on new data). For McLaughlin's R_(7,t), t = 1, 2, 3, the
seventeen closed forms accepted in round 13 for the 3-dissections of R_(7,t) and its reciprocal (nine single
products of period 21, eight sums of two products), over 3000 coefficients per component; round 13 used 1000.
Series from cached factors (r14_common), reciprocals by Newton's iteration; closed forms built factor by factor.
Exact. One JSON line."""
import time

from r14_common import check_family, inverse, perturbed, quotient_series
from r14_forms import FORMS
from round5_lib import emit

T0 = time.time()
N, OLD, M = 3000, 1000, 3
SPEC = {"R71": ([2, 5], [1, 6]), "R72": ([4, 3], [2, 5]), "R73": ([6, 1], [3, 4])}
res, controls = {}, {}
for t, (num, den) in SPEC.items():
    s = quotient_series(7, num, den, M * N)
    si = inverse(s, M * N)
    res[t] = check_family(FORMS[t], s, si, N, OLD)
    if t == "R71":
        controls = perturbed(FORMS[t], s, si, N)
ok = all(v["all"] for r in res.values() for v in r.values())
cf = sum(1 for x in controls.values() if not x)
emit("H163", ok, f"R_(7,t) to q^{M * N - 1}; components to x^{N - 1} (new: x^{OLD} to x^{N - 1})",
     sum(len(r) for r in res.values()), cf, 3, T0, {"equal": res, "controls (on t = 1)": controls})
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
