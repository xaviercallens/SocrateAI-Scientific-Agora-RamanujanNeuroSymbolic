#!/usr/bin/env python3
"""H145 (round 11). Four identities of page 22 (RAMA: p022-02, p022-05 found; p022-03, p022-06 missed), n <= 1000;
the right sides of (c) and (d)/q have Euler exponents of smallest period 20. Exact integers. One JSON line."""
import sys
import time

from round5_lib import emit
from round11_lib import add, euler_exponents, inverse, mul, poch, poch_plus, shift, smallest_period

T0 = time.time()
N = 1001


def total(terms) -> list[int]:
    out = [0] * N
    for sign, ser in terms:
        out = add(out, ser, n=N, signs=(1, sign))
    return out


def gen(e, f, sign=lambda k: 1):
    k, out = 0, []
    while e(k) < N:
        out.append((sign(k), shift(f(k), e(k), N)))
        k += 1
    return total(out)


phim = [0] * N
for m in range(-40, 41):
    if m * m < N:
        phim[m * m] += -1 if m % 2 else 1
psi2 = [0] * N
for m in range(0, 40):
    if m * (m + 1) < N:
        psi2[m * (m + 1)] += 1

A = gen(lambda k: k * (k + 1), lambda k: inverse(poch_plus(1, 1, N, k), N))
B = gen(lambda k: 2 * (k + 1) ** 2 - 1, lambda k: poch(2, 4, N, k), lambda k: (-1) ** k)
lhs_a = add(A, B, n=N, signs=(1, -2))
rhs_a = mul(phim, inverse(mul(poch(2, 5, N), poch(3, 5, N), N), N), N)
C = gen(lambda k: k * k, lambda k: inverse(poch_plus(1, 1, N, k), N))
D = gen(lambda k: 2 * k * k, lambda k: poch(2, 4, N, k), lambda k: (-1) ** k)
lhs_b = add(C, D, n=N, signs=(1, -2))
rhs_b = [-x for x in mul(phim, inverse(mul(poch(1, 5, N), poch(4, 5, N), N), N), N)]
E = gen(lambda k: k * (k + 1) // 2, lambda k: poch_plus(1, 1, N, k))
F = gen(lambda k: (2 * k + 1) ** 2, lambda k: inverse(poch(2, 4, N, k + 1), N))
lhs_c = add(E, F, n=N, signs=(1, -1))
rhs_c = mul(psi2, inverse(mul(poch(4, 20, N), poch(16, 20, N), N), N), N)
G = gen(lambda k: (k + 1) * (k + 2) // 2, lambda k: poch_plus(1, 1, N, k))
H = gen(lambda k: 4 * (k + 1) ** 2, lambda k: inverse(poch(2, 4, N, k + 1), N))
lhs_d = add(G, H, n=N, signs=(1, -1))
rhs_d = shift(mul(psi2, inverse(mul(poch(8, 20, N), poch(12, 20, N), N), N), N), 1, N)
agree = {"a": lhs_a == rhs_a, "b": lhs_b == rhs_b, "c": lhs_c == rhs_c, "d": lhs_d == rhs_d}
pc = smallest_period(euler_exponents(rhs_c))
pd = smallest_period(euler_exponents(rhs_d[1:]))
ok = all(agree.values()) and pc == 20 and pd == 20
k1 = lhs_c == mul(psi2, inverse(mul(poch(4, 24, N), poch(16, 24, N), N), N), N)
k2 = add(A, B, n=N, signs=(1, -1)) == rhs_a
k3 = pc is not None and pc <= 12
controls = {"K1 (c) with modulus 24": k1, "K2 (a) with factor 1": k2, "K3 period of (c) <= 12": k3}
cf = sum(1 for v in controls.values() if not v)
detail = {"agree to x^1000": agree, "smallest period, right side of (c)": pc, "smallest period, right side of (d)/q": pd,
          "controls (True = perturbed statement still holds)": controls}
emit("H145", ok, "coefficients of x^0 .. x^1000", 4 * N, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
