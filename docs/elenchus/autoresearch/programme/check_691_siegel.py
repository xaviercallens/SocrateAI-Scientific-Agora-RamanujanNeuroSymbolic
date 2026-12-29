"""Exact checks around 691 for even unimodular lattices of rank 24 (threshold h* = 2730/691 = Siegel mean of h).

Written 2026-12-29 by an AI agent (first version by a sub-agent, extended and re-run by the main agent);
not read by a human. Run: python check_691_siegel.py  (needs sympy).

All arithmetic is exact (int / Fraction). No literature value is used except the
automorphism data (|W(R)|, |G1|, |G2|) of the Niemeier lattices (Conway-Sloane, SPLAG ch. 16,
Table 16.1) and |Co_0|; the mass formula then cross-checks that table.
"""
from fractions import Fraction as F
from math import comb, factorial
import sympy

N = 60

def sigma(k, n):
    return sum(d ** k for d in range(1, n + 1) if n % d == 0)

# tau via q * prod (1-q^n)^24
P = [0] * (N + 1); P[0] = 1
for n in range(1, N + 1):
    for _ in range(24):
        for i in range(N, n - 1, -1):
            P[i] -= P[i - n]
tau = [0] + P[:N]  # tau[m] = coeff of q^m in Delta

# 1. Bernoulli: B12 = -691/2730, E12 coefficient -24/B12 = 65520/691
B12 = sympy.bernoulli(12)
print("B12 =", B12, " -24/B12 =", -24 / B12, " 2730 =", sympy.factorint(2730), " 65520 =", sympy.factorint(65520))
K = F(65520, 691)

# 2. Ramanujan congruence (sanity) and Leech coefficients
assert all((tau[m] - sigma(11, m)) % 691 == 0 for m in range(1, N + 1))
leech = [1] + [K * (sigma(11, m) - tau[m]) for m in range(1, N + 1)]
assert all(x.denominator == 1 for x in leech)
print("Leech r(2m), m=1..4:", [int(x) for x in leech[1:5]], " all divisible by 65520:",
      all(int(x) % 65520 == 0 for x in leech[1:]))

# 3. E4^3 = E12 + (432000/691) Delta  (Theta of E8^3, h = 30)
E4 = [1] + [240 * sigma(3, n) for n in range(1, N + 1)]
def mul(a, b):
    return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(N + 1)]
E43 = mul(mul(E4, E4), E4)
E12 = [F(1)] + [K * sigma(11, n) for n in range(1, N + 1)]
c30 = 24 * 30 - K
print("24*30 - 65520/691 =", c30)
assert all(E43[n] == E12[n] + c30 * tau[n] for n in range(N + 1))
print("E4^3 == E12 + (24h - 65520/691) Delta with h=30: OK; E4^3 q^2-coeff =", E43[2], "= 196560 - 576*30 =", 196560 - 576 * 30)

# 4. Integrality of E12 + c Delta for integer c+K  <=>  691 | 65520(sigma11 - tau): converse direction
# For a non-integer cusp coefficient the series is not integral: e.g. E12 itself
print("E12 q-coeff =", E12[1], "(not an integer: 691 does not divide 65520; gcd =", sympy.gcd(65520, 691), ")")

# 5. Niemeier table: (name, h, |W|, |G1|, |G2|)
W = {}
def WA(n): return factorial(n + 1)
def WD(n): return 2 ** (n - 1) * factorial(n)
WE = {6: 51840, 7: 2903040, 8: 696729600}
tab = [
 ("D24", 46, WD(24), 1, 1), ("D16E8", 30, WD(16) * WE[8], 1, 1), ("E8^3", 30, WE[8] ** 3, 1, 6),
 ("A24", 25, WA(24), 2, 1), ("D12^2", 22, WD(12) ** 2, 1, 2), ("A17E7", 18, WA(17) * WE[7], 2, 1),
 ("D10E7^2", 18, WD(10) * WE[7] ** 2, 1, 2), ("A15D9", 16, WA(15) * WD(9), 2, 1),
 ("D8^3", 14, WD(8) ** 3, 1, 6), ("A12^2", 13, WA(12) ** 2, 2, 2), ("A11D7E6", 12, WA(11) * WD(7) * WE[6], 2, 1),
 ("E6^4", 12, WE[6] ** 4, 2, 24), ("A9^2D6", 10, WA(9) ** 2 * WD(6), 2, 2), ("D6^4", 10, WD(6) ** 4, 1, 24),
 ("A8^3", 9, WA(8) ** 3, 2, 6), ("A7^2D5^2", 8, WA(7) ** 2 * WD(5) ** 2, 2, 4), ("A6^4", 7, WA(6) ** 4, 2, 12),
 ("A5^4D4", 6, WA(5) ** 4 * WD(4), 2, 24), ("D4^6", 6, WD(4) ** 6, 3, 720), ("A4^6", 5, WA(4) ** 6, 2, 120),
 ("A3^8", 4, WA(3) ** 8, 2, 1344), ("A2^12", 3, WA(2) ** 12, 2, 95040), ("A1^24", 2, WA(1) ** 24, 1, 244823040),
 ("Leech", 0, 8315553613086720000, 1, 1),
]
aut = {name: w * g1 * g2 for name, h, w, g1, g2 in tab}
mass = abs(sympy.bernoulli(12)) / 24
for j in range(1, 12):
    mass *= abs(sympy.bernoulli(2 * j)) / (4 * j)
S = sum(F(1, aut[n]) for n in aut)
print("Sum 1/|Aut| =", S, "\nmass formula  =", mass, "\nequal:", F(int(sympy.numer(mass)), int(sympy.denom(mass))) == S)
meanh = sum(F(h, aut[n]) for n, h, *_ in tab) / S
print("mass-weighted mean of h =", meanh, " (2730/691 =", F(2730, 691), ") ; -1/B12 =", -1 / B12)
mean_c = sum(F(1, aut[n]) * (24 * h - K) for n, h, *_ in tab) / S
print("mass-weighted mean of cusp coefficient 24h - 65520/691 =", mean_c)
print("\nweights (share of mass), h, w_h = 1 - 24h/K, cusp coeff c_h:")
for n, h, *_ in tab:
    share = F(1, aut[n]) / S
    print(f"  {n:10s} h={h:2d} share={float(share):.4f}  w_h={str(1 - 24 * h / K):>12s}  c_h={float(24*h-K):+9.3f}")
print("w_3 =", 1 - 72 / K, " w_4 =", 1 - 96 / K)
# variance of h
var = sum(F(1, aut[n]) * (h - meanh) ** 2 for n, h, *_ in tab) / S
print("mass-weighted variance of h =", var, "=", float(var))

# 6. Code analogue (T-691b): mean A4 = C(24,4)/(2^10+1); and in lattice language mean r(2)= -2k/B_k at k=12
print("\nC(24,4)/(2^10+1) =", F(comb(24, 4), 2 ** 10 + 1))
# 7. Generalisation: mean number of roots for even unimodular lattices of rank 8,16,24,32 = -2k/B_k, k = n/2
for n in (8, 16, 24, 32, 40, 48):
    k = n // 2
    print(f"rank {n}: mean r(2) over genus = -2k/B_k =", -2 * k / sympy.bernoulli(k), " numerator of B_k:", sympy.numer(sympy.bernoulli(k)))

# 8. Theta_N / Delta = J + 24(h+1): the constant term is the number of roots plus the rank,
#    i.e. dim V_1 of the lattice vertex algebra (classical). Siegel average: E12/Delta = J + 24 + K.
def series_div(a, b):  # a/b with b[0] != 0, Fractions
    out = [F(0)] * (N + 1)
    for n in range(N + 1):
        out[n] = (F(a[n]) - sum(out[i] * b[n - i] for i in range(n))) / b[0]
    return out
Dq = tau[1:] + [0]  # Delta / q = prod (1-q^n)^24
ThetaE8_3 = [F(x) for x in E43]
ThetaLeech = [F(x) for x in leech]
for name, th, h in (("E8^3", ThetaE8_3, 30), ("Leech", ThetaLeech, 0)):
    r = series_div(th, Dq)  # = q * (Theta / Delta): r[0] <-> q^{-1}, r[1] <-> q^0
    print(f"{name}: Theta/Delta = q^-1 + {r[1]} + {r[2]} q + ...   24(h+1) = {24 * (h + 1)}")
    assert r[0] == 1 and r[1] == 24 * (h + 1)
rE = series_div(E12, Dq)
print("E12/Delta = q^-1 +", rE[1], "+ ...;  24 + 65520/691 =", 24 + K, "= 24(1 + 2730/691)")
assert rE[1] == 24 + K
# J coefficients agree for all: Theta_N/Delta - 24(h+1) is the same series (J), check E8^3 vs Leech
rA, rB = series_div(ThetaE8_3, Dq), series_div(ThetaLeech, Dq)
assert all(rA[n] == rB[n] for n in range(2, N + 1)), "J part differs"
print("J part identical for E8^3 and Leech up to q^", N - 1, ": 196884 =", rA[2])

# 9. What non-integrality forces (exact, from positivity of the weights): the mean number of roots,
#    65520/691 = 94.8..., is not an integer, so the genus cannot have a single root count; there are
#    lattices on both sides of the threshold (here h <= 3 and h >= 4).
below = [n for n, h, *_ in tab if 24 * h < K]; above = [n for n, h, *_ in tab if 24 * h > K]
print("below the threshold:", below, " above:", len(above), "lattices")
print("ALL OK")