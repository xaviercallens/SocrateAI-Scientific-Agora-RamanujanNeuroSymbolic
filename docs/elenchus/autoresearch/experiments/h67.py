#!/usr/bin/env python3
"""H67 (round 5): the lambda table of lost notebook p. 110 and Hurwitz's Staudt-type theorem.
Exact Fractions. One process, one JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from fractions import Fraction as F
from math import factorial, isqrt

from round5_lib import emit, primes_upto

T0 = time.time()
KMAX = 100

lam = {1: F(1, 12)}
for k in range(2, KMAX + 1):
    s = sum((4 * i - 1) * (4 * (k - i) - 1) * lam[i] * lam[k - i] for i in range(1, k))
    lam[k] = 12 * s / ((2 * k - 3) * (4 * k - 1) * (4 * k + 1))

PAGE = {1: F(1, 12), 2: F(1, 84), 3: F(1, 6 * 11 * 13), 4: F(1, 17 * 18 * 26), 5: F(1, 13 * 17 * 18 * 19),
        6: F(5, 13 * 17 * 23 * 26 * 27), 7: F(1, 13 * 17 * 27 * 29 * 39),
        8: F(223, 17 * 26 * 27 * 29 * 31 * 34 * 39)}
page_ok = all(lam[k] == v for k, v in PAGE.items())

H = {k: 4 * factorial(4 * k) * lam[k] / F(80) ** k for k in range(1, KMAX + 1)}


def primary(p: int, shift: int) -> int:
    """a with p = a^2 + b^2, b even, a = b + shift (mod 4)."""
    for b in range(0, isqrt(p) + 1, 2):
        a2 = p - b * b
        a = isqrt(a2)
        if a * a == a2 and a % 2 == 1:
            for cand in (a, -a):
                if (cand - b - shift) % 4 == 0:
                    return cand
    raise ValueError(p)


PR = [p for p in primes_upto(4 * KMAX + 1)]


def remainder(k: int, shift: int = 1, half: F = F(1, 2), extra3: bool = False) -> F:
    t = H[k] - half
    for p in PR:
        if (4 * k) % (p - 1):
            continue
        if p % 4 == 1:
            a = primary(p, shift)
            t -= F((2 * a) ** (4 * k // (p - 1)), p)
        elif extra3 and p % 4 == 3:
            t -= F(1, p)
    return t


rem = {k: remainder(k) for k in range(1, KMAX + 1)}
integral = {k: rem[k].denominator == 1 for k in rem}
ok = page_ok and all(integral.values())


def first_fail(**kw):
    for k in range(1, KMAX + 1):
        if remainder(k, **kw).denominator != 1:
            return k
    return None


ff = {
    "convention a = b - 1 (mod 4)": first_fail(shift=-1),
    "constant 1/2 replaced by 0": first_fail(half=F(0)),
    "primes p = 3 (mod 4) with (p-1) | 4k included (term 1/p)": first_fail(extra3=True),
}
controls = {name: v is None for name, v in ff.items()}
cf = sum(1 for v in controls.values() if not v)
detail = {
    "lambda_4..lambda_32 equal the eight values on the page": page_ok,
    "H_1..H_6": [str(H[k]) for k in range(1, 7)],
    "integer parts G_1..G_8": [str(rem[k]) for k in range(1, 9)],
    "all remainders integral, k <= KMAX": all(integral.values()),
    "first non-integral k": next((k for k in integral if not integral[k]), None),
    "denominator of H_k, k <= 8": [H[k].denominator for k in range(1, 9)],
    "primes used at k = 3": [[p, primary(p, 1)] for p in PR if p % 4 == 1 and 12 % (p - 1) == 0],
    "controls_hold(should be false)": controls, "first failing k of each control": ff,
    "digits of the numerator of H_100": len(str(abs(H[KMAX].numerator))),
    "statements_tried": 2 + len(controls),
}
emit("H67", ok, f"1 <= k <= {KMAX}", KMAX + len(PAGE), cf, len(controls), T0, detail)
