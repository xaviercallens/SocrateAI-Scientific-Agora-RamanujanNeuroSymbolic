#!/usr/bin/env python3
"""H137 (round 10). Square layers with registries in Z2^2 (letters 0 = (0,0), 1 = (1,0), 2 = (0,1), 3 = (1,1)).
E_s(z, x) = sum_{k >= 1} x^(k^2) (1/L) sum_i T(s_(i+k) - s_i), T(0,0) = theta_3(z^4)^2, T(1,0) = T(0,1) = theta_2(z^4) theta_3(z^4),
T(1,1) = theta_2(z^4)^2, theta_2(z^4) = 2 sum_{n >= 0} z^((2n+1)^2), theta_3(z^4) = sum_n z^(4 n^2).
Statement, words of length <= 8: (a) at (z, x) = (1/2, 1/2) the minimum is attained exactly by the repetitions of the word 0 3;
(b) at (1/100, 1/2) the word 0 3 is not a minimiser: the zigzag 0 3 1 2 is strictly lower.
Exact rationals; theta values and the sum over k are enclosed with explicit tails (all terms are positive). One JSON line."""
import sys
import time
from fractions import Fraction as F
from itertools import product

from round5_lib import emit
from round10_lib import Gauss

T0 = time.time()
LMAX = 8


def thetas(z: F) -> tuple:
    """((lo, hi) of T(0,0), of T(1,0), of T(1,1))."""
    t3 = F(1)
    n = 1
    while z ** (4 * n * n) > F(1, 10 ** 80):
        t3 += 2 * z ** (4 * n * n)
        n += 1
    t3_hi = t3 + 4 * z ** (4 * n * n)                   # the tail is below twice its first term (ratio <= z^12 <= 1/2)
    t2 = F(0)
    n = 0
    while z ** ((2 * n + 1) ** 2) > F(1, 10 ** 80):
        t2 += 2 * z ** ((2 * n + 1) ** 2)
        n += 1
    t2_hi = t2 + 4 * z ** ((2 * n + 1) ** 2)
    return (t3 * t3, t3_hi * t3_hi), (t2 * t3, t2_hi * t3_hi), (t2 * t2, t2_hi * t2_hi)


def signature(s: tuple) -> tuple:
    n = len(s)
    sig = []
    for k in range(n):
        same = edge = diag = 0
        for i in range(n):
            d = s[i] ^ s[(i + k) % n]
            if d == 0:
                same += 1
            elif d == 3:
                diag += 1
            else:
                edge += 1
        sig.append((same, edge, diag))
    return tuple(sig)


CL = {}
for length in range(1, LMAX + 1):
    for w in product(range(4), repeat=length - 1):
        s = (0,) + w
        CL.setdefault(signature(s), s)


def energy(sig: tuple, tv: tuple, g: Gauss) -> tuple:
    n = len(sig)
    res = g.residues(n)
    lo = sum((sig[r][0] * tv[0][0] + sig[r][1] * tv[1][0] + sig[r][2] * tv[2][0]) * res[r] for r in range(n)) / (n * g.den)
    hi = sum((sig[r][0] * tv[0][1] + sig[r][1] * tv[1][1] + sig[r][2] * tv[2][1]) * res[r] for r in range(n)) / (n * g.den) + tv[0][1] * g.tail
    return lo, hi


def scan(z: F, x: F) -> dict:
    tv = thetas(z)
    assert tv[0][0] >= tv[1][1] >= tv[2][1] or tv[0][0] >= tv[1][0]
    g = Gauss(x, 60)
    return {sig: energy(sig, tv, g) for sig in CL}


AB = {signature((0, 3) * k) for k in range(1, LMAX // 2 + 1)}
ZIG = signature((0, 3, 1, 2))
ea, eb = scan(F(1, 2), F(1, 2)), scan(F(1, 100), F(1, 2))
ab_hi_a = max(ea[s][1] for s in AB)
ok_a = all(ea[s][0] > ab_hi_a for s in CL if s not in AB)
ab_lo_b = min(eb[s][0] for s in AB)
ok_b = eb[ZIG][1] < ab_lo_b
min_b = min(eb, key=lambda s: eb[s][1])
min_b_cert = all(eb[min_b][1] < eb[s][0] for s in CL if s != min_b and signature(CL[s] * 1) != min_b and not (len(s) % len(min_b) == 0 and signature(CL[min_b] * (len(s) // len(min_b))) == s))
ok = ok_a and ok_b
zig_min_a = all(ea[ZIG][1] < ea[s][0] for s in AB)
controls = {"K1 the word 0 3 is a minimiser at both points": ok_a and not ok_b,
            "K2 the zigzag is a minimiser at both points": zig_min_a,
            "K3 at (1/2, 1/2) the word 0 1 is lower than 0 3": ea[signature((0, 1))][1] < min(ea[s][0] for s in AB)}
cf = sum(1 for v in controls.values() if not v)
fl = lambda v: [float(v[0]), float(v[1])]
detail = {"signature classes": len(CL), "(a) every other class is above the word 0 3 at (1/2, 1/2)": ok_a, "(b) zigzag below 0 3 at (1/100, 1/2)": ok_b,
          "energies at (1/2, 1/2) (display): 0 3, zigzag, 0 1 2 (three-cycle), 0 1 3 2 (square cycle)":
              [fl(ea[signature(w)]) for w in ((0, 3), (0, 3, 1, 2), (0, 1, 2), (0, 1, 3, 2))],
          "energies at (1/100, 1/2) (display), same words": [fl(eb[signature(w)]) for w in ((0, 3), (0, 3, 1, 2), (0, 1, 2), (0, 1, 3, 2))],
          "hand estimates written before the run": "at (1/2, 1/2): 0.585, 0.607, 0.615; at (1/100, 1/2): 0.0627, 0.0064, 0.0095, 0.0101",
          "lowest class at (1/100, 1/2) (a word of it)": list(CL[min_b]), "it is the zigzag (side prediction)": min_b == ZIG,
          "lowest class certified below all classes that are not its repetitions": min_b_cert,
          "controls (True = perturbed statement still holds)": controls}
emit("H137", ok, "words of length <= 8 over Z2^2, two points (z, x)", 2 * len(CL), cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
