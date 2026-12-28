#!/usr/bin/env python3
"""Verify from first principles that H84 and H85 match equal-density Gaussian energy
of Honeycomb vs Triangular (Hexagonal) and Kagome vs Triangular (Hexagonal)."""
from __future__ import annotations
import math

# Triangular (hexagonal) lattice A2: vectors m*(1, 0) + n*(1/2, sqrt(3)/2), squared norm m^2 + m*n + n^2.
# Unit cell area of A2 = sqrt(3)/2, so point density of A2 is rho(A2) = 2/sqrt(3).
# For a periodic configuration Gamma = union_{i=1}^M (L + v_i) (M cosets of lattice L),
# average Gaussian pair energy per point (including self-interaction r=0, which cancels at equal M/M=1):
#   E_Gamma(alpha) = (1/M) sum_{i=1}^M sum_{j=1}^M sum_{y in L} exp(-alpha |y + v_i - v_j|^2).

# 1. HONEYCOMB:
# Standard honeycomb = A2 \ (sqrt(3) R_{30} A2)? Equivalently:
# Take triangular lattice L0 = A2 (nearest neighbour 1, area sqrt(3)/2).
# Sublattice L of index 3 in A2: basis (3/2, sqrt(3)/2), (0, sqrt(3)), squared norms are 3*(m^2 + m*n + n^2)!
# Honeycomb = L0 \ L has 2 points per L-cell of area 3*sqrt(3)/2, so density = 2 / (3*sqrt(3)/2) = (2/3) * rho(A2)!
# Wait: what is the average sum over x in Honeycomb of sum_{y in Honeycomb} exp(-beta |x - y|^2)?
# By translation/6-fold symmetry of Honeycomb, every point x in Honeycomb sees the SAME set of difference vectors!
#Wait: take x in L0 \ L. Which vectors z = y - x (with y in L0 \ L) occur?
# Write L0 = L u (L + v) u (L - v). Since Honeycomb = (L + v) u (L - v):
# From x in L + v:
#   y in L + v => y - x in L (squared norms 3*(m^2+mn+n^2))
#   y in L - v => y - x in L - 2v = L + v (since 3v in L)!
# So from ANY point of Honeycomb, the difference vectors to all points of Honeycomb are:
#   L u (L + v), wait: (L + v) has half as many vectors as (L + v) u (L - v) = L0 \ L!
# Specifically, for EVEN functions (like exp(-beta |z|^2), since |z| = |-z| and -(L+v) = L-v):
#   sum_{z in L + v} f(|z|^2) = (1/2) [ sum_{z in L0} f(|z|^2) - sum_{z in L} f(|z|^2) ]!
# Therefore, for Honeycomb (density (2/3) rho(A2)):
#   E_{Honeycomb}(beta) = sum_{z in L} exp(-beta |z|^2) + (1/2)[ sum_{z in L0} exp(-beta |z|^2) - sum_{z in L} exp(-beta |z|^2) ]
#                       = (1/2) a(e^{-beta}) + (1/2) a(e^{-3 beta}) !!
# Let's rescale Honeycomb to have the SAME density as A2!
# Honeycomb has density (2/3) rho(A2). To scale a 2D point set of density (2/3) rho0 up to density rho0,
# multiply all coordinates by sqrt(2/3), so all squared distances |z|^2 are multiplied by 2/3!
# Thus at equal density rho(A2) with Gaussian parameter alpha:
#   E_{Honeycomb, rho(A2)}(alpha) = (1/2) a(e^{-(2/3) alpha}) + (1/2) a(e^{-2 alpha})
#   E_{A2, rho(A2)}(alpha)        = a(e^{-alpha})
# Put p = e^{-alpha / 3} (so p in (0, 1) <=> alpha > 0):
#   e^{-(2/3) alpha} = p^2,   e^{-2 alpha} = p^6,   e^{-alpha} = p^3!
# Then:
#   2 * [ E_{Honeycomb, rho(A2)}(alpha) - E_{A2, rho(A2)}(alpha) ] = a(p^2) + a(p^6) - 2 a(p^3) !!

# 2. KAGOME:
# Kagome = L0 \ (2 L0), where 2 L0 is the index-4 sublattice of A2!
# Wait: L0 has 4 cosets mod 2 L0: 2 L0, 2 L0 + e1, 2 L0 + e2, 2 L0 + e3 (where 2 e_i in 2 L0, so -e_i = e_i mod 2 L0!).
# Kagome = (2 L0 + e1) u (2 L0 + e2) u (2 L0 + e3) has 3 points per (2 L0)-cell of area 4 * sqrt(3)/2,
# so density(Kagome) = (3/4) * rho(A2)!
# From x in 2 L0 + e1:
#   y in 2 L0 + e1 => y - x in 2 L0
#   y in 2 L0 + e2 => y - x in 2 L0 + (e2 - e1) = 2 L0 + e3
#   y in 2 L0 + e3 => y - x in 2 L0 + (e3 - e1) = 2 L0 + e2
# Wait: the set of difference vectors from 2 L0 + e1 is (2 L0) u (2 L0 + e2) u (2 L0 + e3)!
# Wait: by 60-degree rotation symmetry of A2, sum_{z in 2 L0 + e_i} f(|z|^2) is THE SAME for i = 1, 2, 3,
# so each coset 2 L0 + e_i has sum (1/3) [ a(q) - a(q^4) ] (where q = e^{-beta})!
# Therefore, from EVERY point of Kagome, the sum over Kagome is:
#   E_{Kagome}(beta) = a(q^4) + (2/3) [ a(q) - a(q^4) ] = (2/3) a(q) + (1/3) a(q^4) !!
# Now rescale Kagome (density (3/4) rho(A2)) to equal density rho(A2):
# Multiply coordinates by sqrt(3/4), so squared distances |z|^2 are multiplied by 3/4!
# With Gaussian parameter alpha, q = e^{-(3/4) alpha}:
#   E_{Kagome, rho(A2)}(alpha) = (2/3) a(e^{-(3/4) alpha}) + (1/3) a(e^{-3 alpha})
#   E_{A2, rho(A2)}(alpha)     = a(e^{-alpha})
# Put p = e^{-alpha / 4} (so p in (0, 1) <=> alpha > 0):
#   e^{-(3/4) alpha} = p^3,   e^{-3 alpha} = p^{12},   e^{-alpha} = p^4!
# Then:
#   3 * [ E_{Kagome, rho(A2)}(alpha) - E_{A2, rho(A2)}(alpha) ] = 2 a(p^3) + a(p^{12}) - 3 a(p^4) !!

# Let's double check numerically by brute-force lattice summation!
def a_num(x: float, R: int = 12) -> float:
    s = 0.0
    for m in range(-R, R + 1):
        for n in range(-R, R + 1):
            s += x ** (m*m + m*n + n*n)
    return s

def brute_energy(cosets, basis, scale_sq: float, alpha: float, R: int = 10) -> float:
    M = len(cosets)
    tot = 0.0
    b1, b2 = basis
    for vi in cosets:
        for vj in cosets:
            for m in range(-R, R + 1):
                for n in range(-R, R + 1):
                    dx = m * b1[0] + n * b2[0] + vi[0] - vj[0]
                    dy = m * b1[1] + n * b2[1] + vi[1] - vj[1]
                    r2 = scale_sq * (dx*dx + dy*dy)
                    tot += math.exp(-alpha * r2)
    return tot / M

s3 = math.sqrt(3.0)
# A2
e_a2 = brute_energy([(0.0, 0.0)], ((1.0, 0.0), (0.5, s3/2)), 1.0, alpha=1.2)
# Honeycomb: basis of L is (1.5, s3/2), (0, s3); cosets (0.5, s3/2), (1.0, 0.0); scale_sq = 2/3
e_hc = brute_energy([(0.5, s3/2), (1.0, 0.0)], ((1.5, s3/2), (0.0, s3)), 2.0/3.0, alpha=1.2)
p_hc = math.exp(-1.2 / 3.0)
lhs_84 = 2 * (e_hc - e_a2)
rhs_84 = a_num(p_hc**2) + a_num(p_hc**6) - 2 * a_num(p_hc**3)
print(f"H84 brute vs theta formula: {lhs_84:.12f} vs {rhs_84:.12f}, diff={abs(lhs_84-rhs_84):.2e}")

# Kagome: basis of 2*A2 is (2.0, 0.0), (1.0, s3); cosets (1.0, 0.0), (0.5, s3/2), (1.5, s3/2); scale_sq = 3/4
e_kg = brute_energy([(1.0, 0.0), (0.5, s3/2), (1.5, s3/2)], ((2.0, 0.0), (1.0, s3)), 3.0/4.0, alpha=1.2)
p_kg = math.exp(-1.2 / 4.0)
lhs_85 = 3 * (e_kg - e_a2)
rhs_85 = 2 * a_num(p_kg**3) + a_num(p_kg**12) - 3 * a_num(p_kg**4)
print(f"H85 brute vs theta formula: {lhs_85:.12f} vs {rhs_85:.12f}, diff={abs(lhs_85-rhs_85):.2e}")
