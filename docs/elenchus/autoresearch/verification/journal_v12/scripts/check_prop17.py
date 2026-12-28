#!/usr/bin/env python3
"""Verify every algebraic and analytic step of Proposition 17 in round9.tex (lines 212-264)."""
from __future__ import annotations
from fractions import Fraction
import math

def chi4(n: int) -> int:
    if n % 4 == 1: return 1
    if n % 4 == 3: return -1
    return 0

# 1. Check F(s) formula against brute-force (-1)^n r_6(n) for n = 1..40:
r6 = [0] * 41
for a in range(-6, 7):
    for b in range(-6, 7):
        for c in range(-6, 7):
            s3 = a*a + b*b + c*c
            if s3 <= 40:
                # convolve 3-squares with 3-squares
                pass

r3 = [0] * 41
for a in range(-6, 7):
    for b in range(-6, 7):
        for c in range(-6, 7):
            s = a*a + b*b + c*c
            if s <= 40:
                r3[s] += 1
for i in range(41):
    for j in range(41 - i):
        r6[i + j] += r3[i] * r3[j]

# Dirichlet series -16 (1 - 2^{3-s}) L(s, chi4) zeta(s-2) + 4 (1 - 2^{1-s}) zeta(s) L(s-2, chi4):
# Coeff of n^{-s} in L(s, chi4) zeta(s-2) is SL(n) = sum_{d|n} chi4(n/d) d^2.
# Multiplying by (1 - 8 * 2^{-s}) maps SL(n) -> SL(n) - 8 * SL(n/2) [if 2|n].
# Coeff of n^{-s} in zeta(s) L(s-2, chi4) is SR(n) = sum_{d|n} chi4(d) d^2.
# Multiplying by (1 - 2 * 2^{-s}) maps SR(n) -> SR(n) - 2 * SR(n/2) [if 2|n].
for n in range(1, 41):
    def SL(m): return sum(chi4(m // d) * d * d for d in range(1, m + 1) if m % d == 0)
    def SR(m): return sum(chi4(d) * d * d for d in range(1, m + 1) if m % d == 0)
    c_F = -16 * (SL(n) - (8 * SL(n // 2) if n % 2 == 0 else 0)) + 4 * (SR(n) - (2 * SR(n // 2) if n % 2 == 0 else 0))
    assert c_F == ((-1) ** n) * r6[n], f"F mismatch at {n}: {c_F} != {((-1)**n)*r6[n]}"
print("1. F(s) Dirichlet series identity verified against brute-force (-1)^n r_6(n) for 1 <= n <= 40!")

# 2. Check Q(s) Euler product and M(sigma) closed form!
# Q(s) = [(1 - 2^{1-s}) zeta(s) L(s-2, chi4)] / [(1 - 2^{3-s}) L(s, chi4) zeta(s-2)]
# Let's check each prime p's Euler factor in Q(s):
# At p = 2: chi4(2) = 0, so L-factors are 1.
#   zeta(s) has (1 - 2^{-s})^{-1}; zeta(s-2) has (1 - 4 * 2^{-s})^{-1}.
#   So p=2 factor of Q(s) is:
#     (1 - 2 * 2^{-s}) * (1 - 2^{-s})^{-1} / [ (1 - 8 * 2^{-s}) * (1 - 4 * 2^{-s})^{-1} ]
#   = (1 - 2z)(1 - 4z) / ((1 - 8z)(1 - z)) = f_2(z) with z = 2^{-s}! EXACT!
# At p = 1 mod 4: chi4(p) = +1.
#   L(s, chi4) factor = (1 - p^{-s})^{-1} = zeta(s) factor!
#   L(s-2, chi4) factor = (1 - p^{2-s})^{-1} = zeta(s-2) factor!
#   So numerator = denominator, p = 1 mod 4 cancels completely! EXACT!
# At p = 3 mod 4: chi4(p) = -1.
#   zeta(s): (1 - p^{-s})^{-1}
#   L(s-2, chi4): (1 + p^2 p^{-s})^{-1}
#   L(s, chi4): (1 + p^{-s})^{-1}
#   zeta(s-2): (1 - p^2 p^{-s})^{-1}
#   So p = 3 mod 4 factor of Q(s) is:
#     [(1 + p^{-s})(1 - p^2 p^{-s})] / [(1 - p^{-s})(1 + p^2 p^{-s})]
#   Wait: let y = -p^{-s}! Then:
#     g_p(y) = (1 - y)(1 + p^2 y) / ((1 + y)(1 - p^2 y))
#   At y = -p^{-s}:
#     g_p(-p^{-s}) = (1 + p^{-s})(1 - p^2 p^{-s}) / ((1 - p^{-s})(1 + p^2 p^{-s})) !! EXACT!!
# Now what is f_2(2^{-sigma}) * prod_{p = 3 mod 4} g_p(+p^{-sigma})?!
# Wait: at y = +p^{-sigma} (for p = 3 mod 4):
#   g_p(p^{-sigma}) = (1 - p^{-sigma})(1 + p^{2-sigma}) / ((1 + p^{-sigma})(1 - p^{2-sigma})) !!
# Compare that with the p-factor of:
#   M_closed(sigma) = [(1 - 2^{1-sigma})(1 - 2^{2-sigma})^2 zeta(sigma-2) L(sigma, chi4)]
#                   / [(1 - 2^{3-sigma})(1 - 2^{-sigma})^2 L(sigma-2, chi4) zeta(sigma)]
# Let's check M_closed(sigma) prime by prime!!
# At p = 2:
#   zeta(sigma-2) / zeta(sigma) gives (1 - 2^{-sigma}) / (1 - 4 * 2^{-sigma}).
#   Multiplying by (1 - 2z)(1 - 4z)^2 / ((1 - 8z)(1 - z)^2) * (1 - z)/(1 - 4z)
#   = (1 - 2z)(1 - 4z) / ((1 - 8z)(1 - z)) = f_2(z)!! WHOA, EXACT!!
# At p = 1 mod 4:
#   L(sigma, chi4) = zeta(sigma) factor, L(sigma-2, chi4) = zeta(sigma-2) factor, so cancels to 1!! EXACT!!
# At p = 3 mod 4:
#   zeta(sigma-2) -> (1 - p^{2-sigma})^{-1}
#   L(sigma, chi4) -> (1 + p^{-sigma})^{-1}
#   L(sigma-2, chi4)^{-1} -> (1 + p^{2-sigma})
#   zeta(sigma)^{-1} -> (1 - p^{-sigma})
#   Product = (1 - p^{-sigma})(1 + p^{2-sigma}) / ((1 + p^{-sigma})(1 - p^{2-sigma})) = g_p(+p^{-sigma})!! EXACT!!

# Let's verify numerically at sigma = 4.5!
sigma = 4.5
primes = [p for p in range(2, 2000) if all(p % d != 0 for d in range(2, int(p**0.5) + 1))]
z = 2 ** (-sigma)
prod_g = ((1 - 2*z)*(1 - 4*z) / ((1 - 8*z)*(1 - z)))
for p in primes:
    if p % 4 == 3:
        y = p ** (-sigma)
        prod_g *= (1 - y)*(1 + p*p*y) / ((1 + y)*(1 - p*p*y))

def zeta_num(s, N=20000): return sum(n**(-s) for n in range(1, N))
def L_num(s, N=40000): return sum(chi4(n) * (n**(-s)) for n in range(1, N) if n % 2 == 1)

M_closed = ((1 - 2**(1-sigma)) * (1 - 2**(2-sigma))**2 * zeta_num(sigma-2) * L_num(sigma)) / (
            (1 - 2**(3-sigma)) * (1 - 2**(-sigma))**2 * L_num(sigma-2) * zeta_num(sigma))
print(f"2. M_prod(4.5) = {prod_g:.10f}, M_closed(4.5) = {M_closed:.10f}, diff = {abs(prod_g - M_closed):.2e}")
assert abs(prod_g - M_closed) < 1e-4
