#!/usr/bin/env python3
"""H76 (round 5): sums of squares of Loeschian numbers up to 4 * 10^7, with the exceptional
families found by H64. Exact: bitsets as Python integers. One process, one JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from math import isqrt

from round5_lib import emit

T0 = time.time()
N = 4 * 10 ** 7
OLD = 10 ** 7
MASK = (1 << (N + 1)) - 1
ROOT = isqrt(N)


def loeschian(limit: int) -> list[int]:
    s = set()
    mu = 0
    while mu * mu <= limit:
        nu = 0
        while mu * mu + mu * nu + nu * nu <= limit:
            s.add(mu * mu + mu * nu + nu * nu)
            nu += 1
        mu += 1
    return sorted(s)


def progression(residue: int, modulus: int) -> int:
    if residue > N:
        return 0
    cnt = (N - residue) // modulus + 1
    return (((1 << (modulus * cnt)) - 1) // ((1 << modulus) - 1)) << residue


def family(ms_mod16: tuple, sporadic: tuple) -> int:
    e = 0
    p = 1
    while p <= N:
        for r in ms_mod16:
            e |= progression(r * p, 16 * p)
        for m in sporadic:
            if m * p <= N:
                e |= 1 << (m * p)
        p *= 16
    return e & MASK & ~1


def members(bits: int, limit: int = 30) -> list[int]:
    out = []
    while bits and len(out) < limit:
        low = bits & -bits
        out.append(low.bit_length() - 1)
        bits ^= low
    return out


L = loeschian(ROOT)
SQ = [b * b for b in L if b > 0]
R = [1]
for _ in range(9):
    prev = R[-1]
    cur = prev
    for s in SQ:
        cur |= prev << s
    R.append(cur & MASK)

not8 = MASK & ~R[8]
not9 = MASK & ~R[9]
need8plus = MASK & ~R[7]
need7plus = MASK & ~R[6]
E = family((8,), (121, 137))
t_at_most_8 = members(not8) == [137]
t_137 = not9 == 0
t_class = need8plus == E
new_mask = MASK & ~((1 << (OLD + 1)) - 1)
controls = {
    "H64: at least 8 needed iff n = 16^j (16t + 8)": need8plus == family((8,), ()),
    "exceptional m = 121 only": need8plus == family((8,), (121,)),
    "at least 7 needed iff n = 16^j m, m = 7 or 8 (mod 16)": need7plus == family((7, 8), ()),
}
cf = sum(1 for v in controls.values() if not v)
ok = t_at_most_8 and t_137 and t_class
diff7 = need7plus ^ family((7, 8), ())
detail = {
    "N": N, "squares used": len(SQ),
    "the only n that is not a sum of 8": members(not8),
    "every n is a sum of 9": t_137,
    "at least 8 needed exactly on the three families": t_class,
    "outside the families but needing 8 (first 30)": members(need8plus & ~E),
    "in the families but 7 suffice (first 30)": members(E & ~need8plus),
    "numbers needing at least 8, total and in the new range": [bin(need8plus).count("1"), bin(need8plus & new_mask).count("1")],
    "sporadic members of the families up to N": [m * 16 ** j for m in (121, 137) for j in range(8) if m * 16 ** j <= N],
    "new range (10^7, 4*10^7]: violations": members((need8plus ^ E) & new_mask),
    "at least 7: symmetric difference with 16^j {7, 8 mod 16} (count, first 30)": [bin(diff7).count("1"), members(diff7)],
    "controls_hold(should be false)": controls,
    "statements_tried": 3 + len(controls),
}
emit("H76", ok, f"1 <= n <= {N} (out-of-sample part: n > {OLD})", N, cf, len(controls), T0, detail)
