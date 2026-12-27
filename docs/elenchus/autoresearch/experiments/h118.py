#!/usr/bin/env python3
"""H118 (round 10). E8 with the character chi = +1 on D8, -1 on D8 + (1/2)^8: A(m) = sum_{|x|^2 = 2m} chi(x).
Statement: A(m) = (-1)^m r_8(m) = (16/7)(8^(k+1) - 15) sigma_3(u), m = 2^k u; by enumeration of E8 for m <= 10 and through
[q^(2m)](theta_3^8 + theta_4^8) - 240 sigma_3(m) for m <= 2000 (uses #{x in E8: |x|^2 = 2m} = 240 sigma_3(m), checked for m <= 10).
One JSON line; "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit, spow
from round10_lib import e8_shell_sums, theta3, theta4, sigma_k, odd_part

T0 = time.time()
M, ME = 2000, 10
E8 = e8_shell_sums(ME)
s3 = sigma_k(3, M + 1)
Q = 2 * M + 1
t38, t48 = spow(theta3(Q), 8, Q), spow(theta4(Q), 8, Q)
r8 = t38
A = [0] + [t38[2 * m] + t48[2 * m] - 240 * s3[m] for m in range(1, M + 1)]


def closed(m: int, shift: int = 15) -> F:
    k, u = odd_part(m)
    return F(16 * (8 ** (k + 1) - shift) * s3[u], 7)


count_ok = all(E8["count"][m] == 240 * s3[m] for m in range(1, ME + 1))
enum_ok = all(E8["d8"][m] == A[m] for m in range(1, ME + 1))
ok = count_ok and enum_ok and all(A[m] == (-1) ** m * r8[m] == closed(m) for m in range(1, M + 1))
# Dirichlet form -16 X^0 (1 - 16 X) zeta(s) zeta(s-3): A(m) = -16 sigma_3(m) + 256 sigma_3(m/2)
dir_ok = all(A[m] == -16 * s3[m] + (256 * s3[m // 2] if m % 2 == 0 else 0) for m in range(1, M + 1))
controls = {"K1 A(m) = r_8(m) without the sign": all(A[m] == r8[m] for m in range(1, M + 1)),
            "K2 (8^(k+1) - 1) in place of (8^(k+1) - 15)": all(A[m] == closed(m, 1) for m in range(1, M + 1)),
            "K3 the root character (-1)^(x_1 + x_2) gives the same sums (m <= 10)": E8["root"][1:] == E8["d8"][1:]}
cf = sum(1 for v in controls.values() if not v)
detail = {"A(1..10) by enumeration": E8["d8"][1:], "number of vectors, m = 1..10": E8["count"][1:],
          "#E8 vectors = 240 sigma_3(m), m <= 10": count_ok, "enumeration = series, m <= 10": enum_ok,
          "A(m) = -16 sigma_3(m) + 256 sigma_3(m/2), m <= 2000 (the Dirichlet series -16 (1 - 2^(4-s)) zeta(s) zeta(s-3) in the variable m)": dir_ok,
          "note": "In the variable m the series is sum A(m) m^(-s) = -16 (1 - 16 * 2^(-s)) zeta(s) zeta(s-3); the factor 2^(-s) of the "
                  "statement comes from writing norms 2m.",
          "controls (True = perturbed statement still holds)": controls}
emit("H118", ok and dir_ok, "m <= 10 by enumeration; m <= 2000 through theta series", M + ME, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not (ok and dir_ok):
    sys.exit(2)
