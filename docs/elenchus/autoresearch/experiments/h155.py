#!/usr/bin/env python3
"""H155 (round 13). The Cramer determinant D = A1 B0 - x A2 B2 of the 3-dissections u = A0 + q A1 + q^2 A2,
1/u = B0 + q B1 + q^2 B2 (x = q^3) is a single product. u to q^5999. Exact. One JSON line."""
import time

from r13_common import rs, v, w
from round5_lib import emit

T0 = time.time()
U = w.FAMILIES["u"]
M = 6000


def product(s: list[int]) -> dict | None:
    cand, _ = rs.search(s, w.MAX_PERIOD_V3)
    return None if cand is None else {"expression": cand.expression, "period": len(cand.period),
                                      "exponents": cand.period, "shift": cand.shift, "scale": cand.scale}


u = rs.product_series(U, M)
cr = w.cramer_components(u)
d = cr["D"]
pd = product(d)
ok = pd is not None and cr["A0_times_D_equals_numerator"] and cr["B1_times_D_equals_numerator"]
# reported: the two numerators
num = {"numerator of A0": product(cr["numerator_A0"]), "numerator of B1": product(cr["numerator_B1"])}
# controls
A = [u[r::3][:M // 3] for r in range(3)]
iv = v.inverse(u, M)
B = [iv[r::3][:M // 3] for r in range(3)]
p1 = w.kmul(A[1], B[0], M // 3)
p2 = [0] + w.kmul(A[2], B[2], M // 3)[:M // 3 - 1]
k1 = product([a + b for a, b in zip(p1, p2)]) is not None
k2 = product(d[:-1] + [d[-1] + 1]) is not None
k3 = product(w.cramer_components(rs.product_series(U, 150))["D"]) is not None
controls = {"K1 A1 B0 + x A2 B2 (sign changed) is a product": k1, "K2 D with its last coefficient + 1 is a product": k2,
            "K3 D from 150 coefficients of u is a product": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"D is a product": pd, "Cramer formulas give back A0 and B1": [cr["A0_times_D_equals_numerator"],
                                                                         cr["B1_times_D_equals_numerator"]],
          "first coefficients of D": d[:12], "(reported) numerators": num, "controls": controls}
emit("H155", ok, f"u to q^{M - 1}, D to x^{M // 3 - 1}", 1, cf, 3, T0, detail)
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
