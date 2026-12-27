#!/usr/bin/env python3
"""H119 (round 10). E8 with the character chi_v(x) = (-1)^(x.v), v = (1,1,0,...,0) (kernel A1 + E7): B(m) = sum_{|x|^2 = 2m} chi_v(x).
Statement: B(m) = 16 sigma_3(m) for m odd, -((96 * 8^k + 240)/7) sigma_3(u) for m = 2^k u, k >= 1; by enumeration for m <= 10 and
through [q^(2m)] (theta_4^2 theta_3^6 + theta_3^2 theta_4^6)/2 for m <= 2000 (the half-integer coset contributes 0: checked for m <= 10
by the enumeration, which includes it). One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit, spow
from round10_lib import e8_shell_sums, theta3, theta4, sigma_k, odd_part, mul

T0 = time.time()
M, ME = 2000, 10
E8 = e8_shell_sums(ME)
s3 = sigma_k(3, M + 1)
Q = 2 * M + 1
t3, t4 = theta3(Q), theta4(Q)
u = mul(mul(spow(t4, 2, Q), spow(t3, 6, Q), Q), [1], Q)
w = mul(spow(t3, 2, Q), spow(t4, 6, Q), Q)
B = [0] + [(u[2 * m] + w[2 * m]) // 2 for m in range(1, M + 1)]
assert all((u[2 * m] + w[2 * m]) % 2 == 0 for m in range(1, M + 1))


def closed(m: int, sign_odd: int = 1, c: int = 240) -> F:
    k, o = odd_part(m)
    if k == 0:
        return F(sign_odd * 16 * s3[m])
    return F(-(96 * 8 ** k + c) * s3[o], 7)


enum_ok = all(E8["root"][m] == B[m] for m in range(1, ME + 1))
ok = enum_ok and all(B[m] == closed(m) for m in range(1, M + 1))
dir_ok = all(B[m] == 16 * s3[m] - (288 * s3[m // 2] if m % 2 == 0 else 0) + (512 * s3[m // 4] if m % 4 == 0 else 0) for m in range(1, M + 1))
# orthogonality of the 256 characters of E8/2E8 (1 trivial, 120 of root type, 135 of D8 type), m <= 10
orth = all(E8["count"][m] + 120 * E8["root"][m] + 135 * E8["d8"][m] == (256 * 240 * s3[m // 4] if m % 4 == 0 else 0) for m in range(1, ME + 1))
controls = {"K1 -16 sigma_3(m) for m odd": all(B[m] == closed(m, -1) for m in range(1, M + 1)),
            "K2 (96 * 8^k - 240)": all(B[m] == closed(m, 1, -240) for m in range(1, M + 1)),
            "K3 v = (2,0,...,0) gives the same sums (m <= 10)": E8["first"][1:] == E8["root"][1:]}
cf = sum(1 for v in controls.values() if not v)
detail = {"B(1..10) by enumeration": E8["root"][1:], "enumeration = series, m <= 10": enum_ok,
          "B(m) = 16 sigma_3(m) - 288 sigma_3(m/2) + 512 sigma_3(m/4), m <= 2000 (16 (1 - 2X)(1 - 16X) zeta(s) zeta(s-3), X = 2^(-s), variable m)": dir_ok,
          "character orthogonality for m <= 10: N(m) + 120 B(m) + 135 A(m) = 256 * 240 sigma_3(m/4)": orth,
          "note": "The plan wrote the orthogonality check with '1' in place of the number of vectors N(m) = 240 sigma_3(m) and with the right side "
                  "'256 #{x: |x|^2 = m/2}'; the line above is the correct identity (vectors of 2 E8 of norm 2m are twice vectors of norm m/2 = 2 (m/4)).",
          "controls (True = perturbed statement still holds)": controls}
emit("H119", ok and dir_ok, "m <= 10 by enumeration; m <= 2000 through theta series", M + ME, cf, len(controls), T0, detail)
if not (orth and cf == len(controls)):
    sys.exit(1)
if not (ok and dir_ok):
    sys.exit(2)
