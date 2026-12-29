#!/usr/bin/env python3
"""H164 (round 14, re-test of the correction of H158 on new data). The four closed forms accepted in round 13 for
the 6-dissection of u and 1/u (two single products of period 30, two sums of two products), over 3000
coefficients per component; round 13 used 1000. u = H/G from the Rogers-Ramanujan sums (a second method, as in
H161), 1/u = G/H, inverses by Newton's iteration; closed forms built factor by factor. Exact. One JSON line."""
import time

from r14_common import check_family, inverse, perturbed
from r14_forms import FORMS
from round5_lib import emit, kmul

T0 = time.time()
N, OLD, M = 3000, 1000, 6
L = M * N


def rr_sum(shift: int, n: int) -> list[int]:
    """sum_k q^(k^2 + shift k) / (q;q)_k modulo q^n (shift 0: G, shift 1: H), term by term (as in h161.py)."""
    out = [0] * n
    term = [1] + [0] * (n - 1)
    k = 0
    while True:
        for i in range(n):
            out[i] += term[i]
        k += 1
        step = 2 * k - 1 + shift
        if k * k + shift * k >= n:
            break
        new = [0] * n
        for i in range(n - step):
            new[i + step] = term[i]
        for i in range(k, n):
            new[i] += new[i - k]
        term = new
    return out


G, H = rr_sum(0, L), rr_sum(1, L)
s = kmul(H, inverse(G, L), L)
si = kmul(G, inverse(H, L), L)
d = FORMS["u"]
res = check_family(d, s, si, N, OLD)
ok = all(v["all"] for v in res.values())
controls = perturbed(d, s, si, N)
cf = sum(1 for x in controls.values() if not x)
emit("H164", ok, f"u = H/G to q^{L - 1}; components to x^{N - 1} (new: x^{OLD} to x^{N - 1})", len(res), cf, 3, T0,
     {"equal": res, "u times 1/u is 1 to q^49": kmul(s, si, 50) == [1] + [0] * 49, "controls": controls})
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
