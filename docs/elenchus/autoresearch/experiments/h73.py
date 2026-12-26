#!/usr/bin/env python3
"""H73 (round 5): non-vanishing of the coefficients of Delta^2 up to 30000, and the moments of the
196560 minimal vectors of the Leech lattice (11-design, not a 12-design). Exact integers.
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from fractions import Fraction as F
from itertools import combinations

from round5_lib import emit, eta_power, golay_code

T0 = time.time()
M = 30000

# ---- part 1: Delta^2 = q^2 prod (1 - q^k)^48 ----------------------------------------------------
e48 = eta_power(48, M - 1)                       # coefficient of q^m in Delta^2 is e48[m - 2]
zeros48 = [m for m in range(2, M + 1) if e48[m - 2] == 0]
part1 = not zeros48
e24 = eta_power(24, 12)
calib_tau = e24[:6] == [1, -24, 252, -1472, 4830, -6048]
e26 = eta_power(26, M)
zeros26 = sum(1 for c in e26 if c == 0)

# ---- part 2: the minimal vectors ----------------------------------------------------------------
code = golay_code()
wd: dict = {}
for w in code:
    wd[bin(w).count("1")] = wd.get(bin(w).count("1"), 0) + 1
golay_ok = wd == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
# linearity and self-orthogonality of the code (sanity)
cs = set(code)
lin_ok = all((code[i] ^ code[j]) in cs for i in range(0, 4096, 97) for j in range(0, 4096, 89))

shape1, shape2, shape3 = [], [], []
for i, j in combinations(range(24), 2):
    for si in (4, -4):
        for sj in (4, -4):
            v = [0] * 24
            v[i], v[j] = si, sj
            shape1.append(v)
for w in code:
    if bin(w).count("1") != 8:
        continue
    pos = [k for k in range(24) if (w >> k) & 1]
    for mask in range(256):
        if bin(mask).count("1") % 2:
            continue
        v = [0] * 24
        for t, k in enumerate(pos):
            v[k] = -2 if (mask >> t) & 1 else 2
        shape2.append(v)
for w in code:
    eps = [-1 if (w >> k) & 1 else 1 for k in range(24)]
    for i in range(24):
        v = eps[:]
        v[i] = -3 * eps[i]
        shape3.append(v)
counts = [len(shape1), len(shape2), len(shape3)]
vecs = shape1 + shape2 + shape3
count_ok = counts == [1104, 97152, 98304] and len(vecs) == 196560
norm_ok = all(sum(c * c for c in v) == 32 for v in vecs)
distinct_ok = len({tuple(v) for v in vecs}) == 196560
# lattice sanity on a sample: inner products of minimal vectors are multiples of 8, at most 32 in size
sample = vecs[::4099]
ip = {sum(a * b for a, b in zip(v, u)) for v in sample for u in sample}
ip_ok = all(x % 8 == 0 and abs(x) <= 32 for x in ip)

U = {
    "e1": [1] + [0] * 23,
    "e1+e2": [1, 1] + [0] * 22,
    "(1,...,1)": [1] * 24,
    "(1,2,...,24)": list(range(1, 25)),
    "digits of pi": [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7, 9, 3, 2, 3, 8, 4, 6, 2, 6, 4],
}


def moment_rhs(nvec: int, j: int, uu: int) -> F:
    num, den = 1, 1
    for t in range(1, j + 1):
        num *= 2 * t - 1
        den *= 22 + 2 * t
    return F(nvec * 32 ** j * uu ** j * num, den)


def moments(vs, u):
    nz = [(k, c) for k, c in enumerate(u) if c]
    s = [0] * 7
    for v in vs:
        d = 0
        for k, c in nz:
            d += c * v[k]
        d2 = d * d
        p = d2
        s[1] += p
        for j in range(2, 7):
            p *= d2
            s[j] += p
    return s


res = {}
for name, u in U.items():
    uu = sum(c * c for c in u)
    s = moments(vecs, u)
    res[name] = {str(j): F(s[j]) == moment_rhs(196560, j, uu) for j in range(1, 7)}
part2 = all(all(r[str(j)] for j in range(1, 6)) and not r["6"] for r in res.values())

# control: degree 4 on the first two shapes only
sub = shape1 + shape2
sub_j2 = all(F(moments(sub, u)[2]) == moment_rhs(len(sub), 2, sum(c * c for c in u)) for u in U.values())
controls = {
    "prod (1 - q^k)^26 has no zero coefficient up to 30000": zeros26 == 0,
    "the moment identity holds for j = 6 (all five test vectors)": all(r["6"] for r in res.values()),
    "the moment identity for j = 2 holds on the 1104 + 97152 vectors alone": sub_j2,
}
cf = sum(1 for v in controls.values() if not v)
ok = part1 and calib_tau and golay_ok and lin_ok and count_ok and norm_ok and distinct_ok and ip_ok and part2
absmin = min((abs(e48[m - 2]), m) for m in range(2, M + 1))
detail = {
    "Delta^2: no zero coefficient for 2 <= m <= 30000": part1, "zeros found": zeros48[:10],
    "Delta^2: smallest |coefficient| and its index": [str(absmin[0]), absmin[1]],
    "Delta^2: first coefficients": e48[:5],
    "calibration: tau(1..6)": calib_tau,
    "eta^26: number of zero coefficients up to 30000": zeros26,
    "Golay weight distribution 1, 759, 2576, 759, 1": golay_ok, "code closed under addition (sample)": lin_ok,
    "numbers of vectors of the three shapes": counts, "all norms equal 32": norm_ok,
    "196560 distinct vectors": distinct_ok,
    "inner products on a sample are multiples of 8 in [-32, 32]": ip_ok, "sample inner products": sorted(ip),
    "moment identity holds, per test vector and j": res,
    "j = 1..5 hold and j = 6 fails for all five test vectors": part2,
    "controls_hold(should be false)": controls,
    "statements_tried": 2 + len(controls),
}
emit("H73", ok, f"2 <= m <= {M}; 196560 vectors, 5 test vectors, j = 1..6", (M - 1) + 196560 * 5,
     cf, len(controls), T0, detail)
