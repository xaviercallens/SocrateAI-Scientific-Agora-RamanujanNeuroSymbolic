#!/usr/bin/env python3
"""H162 (round 14, re-test of the correction of H156 on new data). The three closed forms accepted in round 13 for
the 3-dissection of the Goellnitz-Gordon continued fraction GG and of 1/GG (two single products of period 24 and
one sum of two products), over 3000 coefficients per component; round 13 used 1000. GG built from cached factors
(r14_common), 1/GG by Newton's iteration; closed forms built factor by factor. Exact. One JSON line."""
import time

from r14_common import check_family, inverse, perturbed, quotient_series
from r14_forms import FORMS
from round5_lib import emit

T0 = time.time()
N, OLD, M = 3000, 1000, 3
d = FORMS["GG"]
s = quotient_series(8, [1, 7], [3, 5], M * N)
si = inverse(s, M * N)
res = check_family(d, s, si, N, OLD)
ok = all(v["all"] for v in res.values())
controls = perturbed(d, s, si, N)
cf = sum(1 for x in controls.values() if not x)
emit("H162", ok, f"GG to q^{M * N - 1}; components to x^{N - 1} (new: x^{OLD} to x^{N - 1})", len(res), cf, 3, T0,
     {"equal": res, "1/GG times GG is 1": inverse(si, 50) == s[:50], "controls": controls})
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
