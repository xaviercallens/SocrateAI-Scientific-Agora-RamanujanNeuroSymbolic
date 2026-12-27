#!/usr/bin/env python3
"""H70 (round 5): the 23 Niemeier root systems are exactly the rank-24 ADE root systems whose
roots satisfy sum (alpha,x)^2 = c (x,x). Exact integers, explicit roots.
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from fractions import Fraction as F
from itertools import combinations, product

from round5_lib import emit, rank_int

T0 = time.time()


def dot(a, b) -> int:
    return sum(x * y for x, y in zip(a, b))


def roots_A(n: int):
    out = []
    for i in range(n + 1):
        for j in range(n + 1):
            if i != j:
                v = [0] * (n + 1)
                v[i], v[j] = 1, -1
                out.append(tuple(v))
    return out, 1


def roots_D(n: int):
    out = []
    for i, j in combinations(range(n), 2):
        for si, sj in product((1, -1), repeat=2):
            v = [0] * n
            v[i], v[j] = si, sj
            out.append(tuple(v))
    return out, 1


def roots_E8():
    """Doubled coordinates: every root has coordinate norm 8, so the scale is 4."""
    out = []
    for i, j in combinations(range(8), 2):
        for si, sj in product((2, -2), repeat=2):
            v = [0] * 8
            v[i], v[j] = si, sj
            out.append(tuple(v))
    for signs in product((1, -1), repeat=8):
        if sum(1 for s in signs if s < 0) % 2 == 0:
            out.append(tuple(signs))
    return out, 4


def roots_E7():
    r, s = roots_E8()
    a = r[0]
    return [v for v in r if dot(v, a) == 0], s


def roots_E6():
    r, s = roots_E8()
    a = r[0]
    b = next(v for v in r if dot(v, a) == -4)
    return [v for v in r if dot(v, a) == 0 and dot(v, b) == 0], s


def roots(t: str, n: int):
    if t == "A":
        return roots_A(n)
    if t == "D":
        return roots_D(n)
    return {6: roots_E6, 7: roots_E7, 8: roots_E8}[n]()


def basis_of(rs, rank: int):
    """Greedy choice of linearly independent roots."""
    b = []
    for v in rs:
        if rank_int([list(x) for x in b] + [list(v)]) == len(b) + 1:
            b.append(v)
            if len(b) == rank:
                break
    return b


TYPES = [("A", n) for n in range(1, 25)] + [("D", n) for n in range(4, 25)] + [("E", 6), ("E", 7), ("E", 8)]
EXPECT_COUNT = {("E", 6): 72, ("E", 7): 126, ("E", 8): 240}
info = {}
part_a = True
bad_a = []
for t, n in TYPES:
    rs, scale = roots(t, n)
    nroots = len(rs)
    exp = n * (n + 1) if t == "A" else 2 * n * (n - 1) if t == "D" else EXPECT_COUNT[(t, n)]
    b = basis_of(rs, n)
    ok = nroots == exp and len(b) == n and nroots % n == 0
    h = nroots // n
    # bilinear identity on the basis: sum_alpha (alpha.x)(alpha.y) = 2 h scale (x.y) in coordinates
    for x in b:
        gx = [0] * len(x)
        for a in rs:
            c = dot(a, x)
            if c:
                for i, ai in enumerate(a):
                    if ai:
                        gx[i] += c * ai
        for y in b:
            if dot(gx, y) != 2 * h * scale * dot(x, y):
                ok = False
    info[(t, n)] = {"roots": nroots, "h": h, "scale": scale}
    if not ok:
        part_a = False
        bad_a.append(f"{t}{n}")

# ---- (b) all multisets of ADE types of total rank 24 ----------------------------------------
H = {k: v["h"] for k, v in info.items()}
NR = {k: v["roots"] for k, v in info.items()}


def multisets(total: int, start: int = 0):
    if total == 0:
        yield ()
        return
    for i in range(start, len(TYPES)):
        r = TYPES[i][1]
        if r <= total:
            for rest in multisets(total - r, i):
                yield (TYPES[i],) + rest


def name_of(ms) -> str:
    cnt: dict = {}
    for t in ms:
        cnt[t] = cnt.get(t, 0) + 1
    return " ".join(f"{t}{n}" + (f"^{m}" if m > 1 else "") for (t, n), m in sorted(cnt.items(), key=lambda z: (-z[0][1], z[0][0])))


NIEMEIER = [
    [("D", 24, 1)], [("D", 16, 1), ("E", 8, 1)], [("E", 8, 3)], [("A", 24, 1)], [("D", 12, 2)],
    [("A", 17, 1), ("E", 7, 1)], [("D", 10, 1), ("E", 7, 2)], [("A", 15, 1), ("D", 9, 1)], [("D", 8, 3)],
    [("A", 12, 2)], [("A", 11, 1), ("D", 7, 1), ("E", 6, 1)], [("E", 6, 4)], [("A", 9, 2), ("D", 6, 1)],
    [("D", 6, 4)], [("A", 8, 3)], [("A", 7, 2), ("D", 5, 2)], [("A", 6, 4)], [("A", 5, 4), ("D", 4, 1)],
    [("D", 4, 6)], [("A", 4, 6)], [("A", 3, 8)], [("A", 2, 12)], [("A", 1, 24)],
]
niemeier_keys = {tuple(sorted((t, n) for t, n, m in row for _ in range(m))) for row in NIEMEIER}
total = 0
equal_h = []
for ms in multisets(24):
    total += 1
    if len({H[t] for t in ms}) == 1:
        equal_h.append(tuple(sorted(ms)))
part_b = len(equal_h) == 23 and set(equal_h) == niemeier_keys


# ---- explicit check in the 24-dimensional span ----------------------------------------------
def direct_sum(ms):
    """Roots and a basis of the direct sum, in block coordinates; every block rescaled so that the
    roots have coordinate norm 8 (blocks of scale 1 are doubled)."""
    blocks = []
    for t, n in ms:
        rs, scale = roots(t, n)
        f = 2 if scale == 1 else 1
        rs = [tuple(f * c for c in v) for v in rs]
        blocks.append((rs, basis_of(rs, n)))
    dim = sum(len(rs[0]) for rs, _ in blocks)
    allr, allb, off = [], [], 0
    for rs, b in blocks:
        w = len(rs[0])
        pad = lambda v: (0,) * off + tuple(v) + (0,) * (dim - off - w)
        allr += [pad(v) for v in rs]
        allb += [pad(v) for v in b]
        off += w
    return allr, allb


def degree2_constant(ms):
    """c with sum (alpha,x)(alpha,y) = c (x,y) on the span, or None. Scale 4: (.,.) = dot/4."""
    allr, allb = direct_sum(ms)
    assert len(allb) == 24
    consts = set()
    for x in allb:
        gx = [0] * len(x)
        for a in allr:
            c = dot(a, x)
            if c:
                for i, ai in enumerate(a):
                    if ai:
                        gx[i] += c * ai
        for y in allb:
            lhs, rhs = dot(gx, y), dot(x, y)       # lhs/16 = c * rhs/4
            if rhs == 0:
                if lhs != 0:
                    return None
            else:
                consts.add(F(lhs, 4 * rhs))
    return consts.pop() if len(consts) == 1 else None


def degree4(ms):
    """Does sum (alpha,x)^4 = (12 |R| / 624) (x,x)^2 hold on two test vectors ?"""
    allr, allb = direct_sum(ms)
    x1 = allb[0]
    x2 = tuple(a + b for a, b in zip(allb[0], allb[-1]))
    out = []
    for x in (x1, x2):
        lhs = F(sum(dot(a, x) ** 4 for a in allr), 256)
        rhs = F(12 * len(allr), 624) * F(dot(x, x), 4) ** 2
        out.append(lhs == rhs)
    return out


explicit = {}
deg4 = {}
for row in NIEMEIER:
    ms = [(t, n) for t, n, m in row for _ in range(m)]
    c = degree2_constant(ms)
    explicit[name_of(ms)] = (c is not None) and c == 2 * H[ms[0]]
    deg4[name_of(ms)] = degree4(ms)
part_explicit = all(explicit.values())
part_c = all(not all(v) for v in deg4.values())

# calibration: E8 alone is a 4-design in rank 8
r8, _ = roots_E8()
b8 = basis_of(r8, 8)
tests8 = b8 + [tuple(a + b for a, b in zip(b8[i], b8[j])) for i, j in combinations(range(8), 2)]
calib = all(F(sum(dot(a, x) ** 4 for a in r8), 256) == F(3 * 240 * 4, 8 * 10) * F(dot(x, x), 4) ** 2 for x in tests8)

ctrl_sets = {
    "A23 A1": [("A", 23), ("A", 1)],
    "D8^2 E8": [("D", 8), ("D", 8), ("E", 8)],
    "A1^8 A2^8": [("A", 1)] * 8 + [("A", 2)] * 8,
}
controls = {f"{k} satisfies the degree-2 identity": degree2_constant(v) is not None for k, v in ctrl_sets.items()}
cf = sum(1 for v in controls.values() if not v)
ok = part_a and part_b and part_explicit and part_c and calib
# near misses: multisets with exactly two distinct Coxeter numbers differing by one unit
detail = {
    "(a) bilinear identity for A1..A24, D4..D24, E6, E7, E8": part_a, "(a) failures": bad_a,
    "(b) number of ADE multisets of rank 24": total,
    "(b) number with all Coxeter numbers equal": len(equal_h),
    "(b) these are the 23 rows of the Niemeier table": part_b,
    "(b) explicit identity in the 24-dimensional span, 23 systems": part_explicit,
    "(c) degree-4 identity on the two test vectors, per system": deg4,
    "(c) none of the 23 satisfies it on both vectors": part_c,
    "calibration: E8 satisfies the degree-4 identity (36 test vectors)": calib,
    "roots and Coxeter numbers of the exceptional types": {f"E{n}": [NR[("E", n)], H[("E", n)]] for n in (6, 7, 8)},
    "controls_hold(should be false)": controls,
    "statements_tried": 4 + len(controls),
}
emit("H70", ok, "48 irreducible types; all ADE multisets of rank 24", total + len(TYPES), cf, len(controls), T0, detail)
