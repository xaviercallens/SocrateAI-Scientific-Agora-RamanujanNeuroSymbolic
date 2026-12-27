#!/usr/bin/env python3
"""H64 (round 5): sums of squares of Loeschian numbers (lost notebook pp. 93-95).
Statement: every 1 <= n <= 10^7 is a sum of at most 8 squares of Loeschian numbers, and exactly 8
are needed iff n = 16^j m with m = 8 (mod 16).
Exact: bitsets as Python integers (bit n set <=> n is representable). One process, one JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from math import isqrt

from round5_lib import emit

T0 = time.time()
N = 10 ** 7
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


def two_squares(limit: int) -> list[int]:
    s = set()
    a = 0
    while a * a <= limit:
        b = a
        while a * a + b * b <= limit:
            s.add(a * a + b * b)
            b += 1
        a += 1
    return sorted(s)


def layers(bases: list[int], kmax: int) -> list[int]:
    """R[k] = bitset of the n <= N that are sums of at most k squares of the given numbers."""
    sq = [b * b for b in bases if b > 0 and b * b <= N]
    R = [1]
    for _ in range(kmax):
        prev = R[-1]
        cur = prev
        for s in sq:
            cur |= prev << s
        R.append(cur & MASK)
    return R


def progression(residue: int, modulus: int) -> int:
    """Bitset of the n <= N with n = residue (mod modulus)."""
    if residue > N:
        return 0
    cnt = (N - residue) // modulus + 1
    return (((1 << (modulus * cnt)) - 1) // ((1 << modulus) - 1)) << residue


def klass() -> int:
    """n = 16^j m, m = 8 (mod 16), 1 <= n <= N."""
    e = 0
    p = 1
    while 8 * p <= N:
        e |= progression(8 * p, 16 * p)
        p *= 16
    return e & MASK


def members(bits: int, limit: int = 40) -> list[int]:
    out = []
    while bits and len(out) < limit:
        low = bits & -bits
        out.append(low.bit_length() - 1)
        bits ^= low
    return out


L = loeschian(ROOT)
R = layers(L, 8)
E = klass()
need = [(R[k] & ~R[k - 1]) & MASK for k in range(1, 9)]
counts = [bin(x).count("1") for x in need]
all8 = R[8] == MASK
need8 = need[7]
iff = need8 == E
missing = MASK & ~R[8]

G = two_squares(ROOT)
RG = layers(G, 8)
need8_g = (RG[8] & ~RG[7]) & MASK

controls = {
    "7 squares suffice for all n <= N": R[7] == MASK,
    "exactly 8 needed iff n = 8 (mod 16)": need8 == (progression(8, 16) & MASK),
    "same class for squares of sums of two squares": (RG[8] == MASK) and (need8_g == E),
}
cf = sum(1 for v in controls.values() if not v)
ok = all8 and iff
detail = {
    "N": N, "loeschian_numbers_up_to_sqrt_N": len(L) - 1,
    "all n <= N are sums of at most 8": all8,
    "not representable with 8 (first 40)": members(missing),
    "exactly k needed, k = 1..8 (counts)": counts,
    "size of the class 16^j (16t+8) up to N": bin(E).count("1"),
    "exactly 8 needed iff n in the class": iff,
    "in class but fewer than 8 suffice (first 40)": members(E & ~need8),
    "8 needed but not in class (first 40)": members(need8 & ~E),
    "largest n needing exactly 7": need[6].bit_length() - 1,
    "two-squares variant": {"all n are sums of at most 8": RG[8] == MASK,
                            "numbers needing exactly 8": bin(need8_g).count("1"),
                            "first": members(need8_g, 12),
                            "not representable with 8 (count)": bin(MASK & ~RG[8]).count("1")},
    "controls_hold(should be false)": controls,
    "statements_tried": 2 + len(controls),
}
emit("H64", ok, f"1 <= n <= {N}", N, cf, len(controls), T0, detail)
