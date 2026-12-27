#!/usr/bin/env python3
"""H74 (round 5): H69 with the order of Aut(A7^2 D5^2) corrected (|G2| = 4). Exact Fractions.
Written after H69 failed; see hypotheses/H74.md. One process, one JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from fractions import Fraction as F
from math import factorial

from round5_lib import bernoulli, emit, sigma_list, tau_list

T0 = time.time()
B = bernoulli(24)
K = F(65520, 691)
CO0 = 8315553613086720000
MM = 50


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


def table(g2_a7d5: int, g2_a6: int = 12):
    return [
        ("D24", [("D", 24, 1)], 1, 1), ("D16E8", [("D", 16, 1), ("E", 8, 1)], 1, 1),
        ("E8^3", [("E", 8, 3)], 1, 6), ("A24", [("A", 24, 1)], 2, 1), ("D12^2", [("D", 12, 2)], 1, 2),
        ("A17E7", [("A", 17, 1), ("E", 7, 1)], 2, 1), ("D10E7^2", [("D", 10, 1), ("E", 7, 2)], 1, 2),
        ("A15D9", [("A", 15, 1), ("D", 9, 1)], 2, 1), ("D8^3", [("D", 8, 3)], 1, 6),
        ("A12^2", [("A", 12, 2)], 2, 2), ("A11D7E6", [("A", 11, 1), ("D", 7, 1), ("E", 6, 1)], 2, 1),
        ("E6^4", [("E", 6, 4)], 2, 24), ("A9^2D6", [("A", 9, 2), ("D", 6, 1)], 2, 2),
        ("D6^4", [("D", 6, 4)], 1, 24), ("A8^3", [("A", 8, 3)], 2, 6),
        ("A7^2D5^2", [("A", 7, 2), ("D", 5, 2)], 2, g2_a7d5), ("A6^4", [("A", 6, 4)], 2, g2_a6),
        ("A5^4D4", [("A", 5, 4), ("D", 4, 1)], 2, 24), ("D4^6", [("D", 4, 6)], 3, 720),
        ("A4^6", [("A", 4, 6)], 2, 120), ("A3^8", [("A", 3, 8)], 2, 1344),
        ("A2^12", [("A", 2, 12)], 2, 95040), ("A1^24", [("A", 1, 24)], 1, 244823040),
    ]


def build(tab, leech: bool = True):
    out = []
    for name, comps, g1, g2 in tab:
        hs = {coxeter(t, n) for t, n, _ in comps}
        assert len(hs) == 1 and sum(n * m for _, n, m in comps) == 24, name
        w = 1
        for t, n, m in comps:
            w *= weyl(t, n) ** m
        out.append((name, hs.pop(), F(w * g1 * g2)))
    if leech:
        out.append(("Leech", 0, F(CO0)))
    return out


def mass(rank: int) -> F:
    k = rank // 2
    m = abs(B[k]) / rank
    for j in range(1, k):
        m *= abs(B[2 * j]) / (4 * j)
    return m


M24 = mass(24)
tau = tau_list(MM)
s11 = sigma_list(11, MM)


def checks(lat, kk: F = K):
    s0 = sum(1 / a for _, _, a in lat)
    s1 = sum(24 * h / a for _, h, a in lat)
    qm = all(sum((K * s11[m] + (24 * h - K) * tau[m]) / a for _, h, a in lat) == K * s11[m] * s0
             for m in range(1, MM + 1))
    return {"mass": s0 == M24, "q": s1 == kk * s0, "all_m": qm, "s0": s0, "s1": s1}


lat = build(table(4))
c = checks(lat)
EXPECT = F(1027637932586061520960267, 129477933340026851560636148613120000000)
ok = c["mass"] and c["q"] and c["all_m"] and M24 == EXPECT
mean_h = c["s1"] / 24 / c["s0"]

c69 = checks(build(table(2)))
c_a6 = checks(build(table(4, 6)))
c_noleech = checks(build(table(4), leech=False))
# wrong repair: keep the H69 table and rescale Aut(A1^24) so that the mass formula holds
lat_wrong = [(n, h, a * F(23625, 21601) if n == "A1^24" else a) for n, h, a in build(table(2))]
c_wrong = checks(lat_wrong)
controls = {
    "the table of H69 as frozen satisfies the mass formula": c69["mass"],
    "mass formula with |G2(A6^4)| = 6": c_a6["mass"],
    "q-coefficient with 65520/693": checks(lat, F(65520, 693))["q"],
    "mass formula without the Leech lattice": c_noleech["mass"],
    "repair on A1^24 instead (mass restored) also satisfies the q-coefficient identity": c_wrong["q"],
}
cf = sum(1 for v in controls.values() if not v)
shares = sorted(((1 / a) / c["s0"], n) for n, _, a in lat)[::-1]
detail = {
    "sum 1/|Aut| = Bernoulli mass": c["mass"], "mass equals the stated fraction": M24 == EXPECT,
    "sum 24 h/|Aut| = (65520/691) mass": c["q"],
    "mean of a_h(m) = (65520/691) sigma_11(m), m <= 50": c["all_m"],
    "mass-weighted mean of h (2730/691 expected)": str(mean_h),
    "wrong repair on A1^24: mass formula restored": c_wrong["mass"],
    "largest shares of the mass": [[n, float(s)] for s, n in shares[:5]],
    "share of the Leech lattice": float((1 / F(CO0)) / c["s0"]),
    "H69 excess": str(c69["s0"] - M24),
    "controls_hold(should be false)": controls,
    "statements_tried": 3 + len(controls),
}
emit("H74", ok, "24 lattices of rank 24; coefficients m <= 50", 24 + MM, cf, len(controls), T0, detail)
