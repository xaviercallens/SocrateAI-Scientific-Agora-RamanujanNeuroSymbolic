#!/usr/bin/env python3
"""H69 (round 5): the Minkowski-Siegel mass formula in ranks 8, 16, 24 with explicit orders of
automorphism groups, and the first Fourier coefficients of Siegel's theorem. Exact Fractions.
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from fractions import Fraction as F
from math import factorial

from round5_lib import bernoulli, emit, sigma_list, tau_list

T0 = time.time()
B = bernoulli(24)


def weyl(t: str, n: int) -> int:
    if t == "A":
        return factorial(n + 1)
    if t == "D":
        return 2 ** (n - 1) * factorial(n)
    return {6: 51840, 7: 2903040, 8: 696729600}[n]


def coxeter(t: str, n: int) -> int:
    if t == "A":
        return n + 1
    if t == "D":
        return 2 * n - 2
    return {6: 12, 7: 18, 8: 30}[n]


# name, components (type, rank, multiplicity), |G1|, |G2|   (orders from memory of Conway-Sloane, Table 16.1)
TABLE = [
    ("D24", [("D", 24, 1)], 1, 1), ("D16E8", [("D", 16, 1), ("E", 8, 1)], 1, 1),
    ("E8^3", [("E", 8, 3)], 1, 6), ("A24", [("A", 24, 1)], 2, 1), ("D12^2", [("D", 12, 2)], 1, 2),
    ("A17E7", [("A", 17, 1), ("E", 7, 1)], 2, 1), ("D10E7^2", [("D", 10, 1), ("E", 7, 2)], 1, 2),
    ("A15D9", [("A", 15, 1), ("D", 9, 1)], 2, 1), ("D8^3", [("D", 8, 3)], 1, 6),
    ("A12^2", [("A", 12, 2)], 2, 2), ("A11D7E6", [("A", 11, 1), ("D", 7, 1), ("E", 6, 1)], 2, 1),
    ("E6^4", [("E", 6, 4)], 2, 24), ("A9^2D6", [("A", 9, 2), ("D", 6, 1)], 2, 2),
    ("D6^4", [("D", 6, 4)], 1, 24), ("A8^3", [("A", 8, 3)], 2, 6),
    ("A7^2D5^2", [("A", 7, 2), ("D", 5, 2)], 2, 2), ("A6^4", [("A", 6, 4)], 2, 12),
    ("A5^4D4", [("A", 5, 4), ("D", 4, 1)], 2, 24), ("D4^6", [("D", 4, 6)], 3, 720),
    ("A4^6", [("A", 4, 6)], 2, 120), ("A3^8", [("A", 3, 8)], 2, 1344),
    ("A2^12", [("A", 2, 12)], 2, 95040), ("A1^24", [("A", 1, 24)], 1, 244823040),
]
CO0 = 8315553613086720000


def build(table, leech: bool = True):
    out = []
    for name, comps, g1, g2 in table:
        hs = {coxeter(t, n) for t, n, _ in comps}
        assert len(hs) == 1 and sum(n * m for _, n, m in comps) == 24, name
        w = 1
        for t, n, m in comps:
            w *= weyl(t, n) ** m
        out.append((name, hs.pop(), w * g1 * g2))
    if leech:
        out.append(("Leech", 0, CO0))
    return out


def mass(rank: int) -> F:
    k = rank // 2
    m = abs(B[k]) / rank
    for j in range(1, k):
        m *= abs(B[2 * j]) / (4 * j)
    return m


K = F(65520, 691)
lat = build(TABLE)
m24 = mass(24)
s0 = sum(F(1, a) for _, _, a in lat)
s1 = sum(F(24 * h, a) for _, h, a in lat)
EXPECT24 = F(1027637932586061520960267, 129477933340026851560636148613120000000)
t_mass = s0 == m24
t_value = m24 == EXPECT24
t_q1 = s1 == K * s0
mean_h = s1 / 24 / s0

# further coefficients: a_h(m) = K sigma_11(m) + (24 h - K) tau(m)
MM = 50
tau = tau_list(MM)
s11 = sigma_list(11, MM)
t_qm = all(sum((K * s11[m] + (24 * h - K) * tau[m]) / a for _, h, a in lat) == K * s11[m] * s0
           for m in range(1, MM + 1))
integral = all(((65520 * s11[m] + (691 * 24 * h - 65520) * tau[m]) % 691) == 0
               for _, h, _ in lat for m in range(1, MM + 1))

# rank 16 and rank 8
aut_e8sq = 2 * weyl("E", 8) ** 2
aut_d16 = weyl("D", 16)
m16 = mass(16)
t16_sum = F(1, aut_e8sq) + F(1, aut_d16) == m16
t16_ratio = F(1, aut_e8sq) / F(1, aut_d16) == F(286, 405)
t16_value = m16 == F(691, 277667181515243520000)
t8 = mass(8) == F(1, 696729600)
# q-coefficient in rank 16: both lattices have 480 roots, E_8 has 480 sigma_7
t16_q1 = F(480, aut_e8sq) + F(480, aut_d16) == 480 * m16

# controls
tab2 = [(n, c, g1, (6 if n == "A6^4" else g2)) for n, c, g1, g2 in TABLE]
lat2 = build(tab2)
lat3 = build(TABLE, leech=False)
controls = {
    "mass formula with |G2(A6^4)| = 6": sum(F(1, a) for _, _, a in lat2) == m24,
    "q-coefficient with 65520/693": s1 == F(65520, 693) * s0,
    "mass formula without the Leech lattice": sum(F(1, a) for _, _, a in lat3) == m24,
    "rank 16 ratio 405 : 286": F(1, aut_e8sq) / F(1, aut_d16) == F(405, 286),
}
cf = sum(1 for v in controls.values() if not v)
ok = t_mass and t_value and t_q1 and t_qm and t16_sum and t16_ratio and t16_value and t8 and t16_q1
big = max(lat, key=lambda x: F(1, x[2]))
detail = {
    "rank 24: sum 1/|Aut| = Bernoulli mass": t_mass,
    "rank 24: mass equals the stated fraction": t_value,
    "rank 24: sum 24 h/|Aut| = (65520/691) mass": t_q1,
    "rank 24: mean of a_h(m) is (65520/691) sigma_11(m), m <= 50": t_qm,
    "a_h(m) integral, m <= 50": integral,
    "mass-weighted mean of h": str(mean_h),
    "rank 16: sum, ratio 286:405, value 691/277667181515243520000, q-coefficient": [t16_sum, t16_ratio, t16_value, t16_q1],
    "rank 8: mass = 1/696729600": t8,
    "mass 24": str(m24),
    "share of the largest term": {"lattice": big[0], "share": str(F(1, big[2]) / s0)},
    "orders": {name: a for name, _, a in lat},
    "controls_hold(should be false)": controls,
    "statements_tried": 9 + len(controls),
}
emit("H69", ok, "24 lattices of rank 24; 2 of rank 16; 1 of rank 8; coefficients m <= 50", 24 + MM + 5,
     cf, len(controls), T0, detail)
