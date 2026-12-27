#!/usr/bin/env python3
"""H63 (round 5): is the non-cyclotomic cofactor of Schur's polynomials L0(q,M), L1(q,M)
irreducible over Q, 5 <= M <= 16 ?  Exact integers; irreducibility certified by distinct-degree
factorisation modulo primes and intersection of the possible factor degrees.

A certificate is a proof of irreducibility. "Not certified" is not a proof of reducibility.
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE
(here: polynomials that must NOT be certified irreducible)."""
from __future__ import annotations

import time
from functools import lru_cache

from round5_lib import emit, primes_upto

T0 = time.time()
M_MIN, M_MAX = 5, 16
MAX_PRIMES = 60
BUDGET = 250.0


@lru_cache(None)
def gb(n: int, k: int) -> tuple:
    if k < 0 or k > n:
        return (0,)
    if k == 0 or k == n:
        return (1,)
    a = gb(n - 1, k - 1)
    b = gb(n - 1, k)
    r = [0] * max(len(a), len(b) + k)
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i + k] += x
    return tuple(r)


def padd(r: list[int], p, s: int) -> None:
    if len(r) < len(p) + s:
        r.extend([0] * (len(p) + s - len(r)))
    for i, x in enumerate(p):
        r[i + s] += x


def L0(M: int) -> list[int]:
    r: list[int] = []
    for k in range(M + 1):
        if M - k >= k:
            padd(r, gb(M - k, k), k * k)
    return r


def L1(M: int) -> list[int]:
    r: list[int] = []
    for k in range(M):
        if M - 1 - k >= k:
            padd(r, gb(M - 1 - k, k), k * k + k)
    return r


def pdiv_exact(a: list[int], b: list[int]):
    """Exact division of integer polynomials by a monic b; None if not exact."""
    a = a[:]
    db = len(b) - 1
    q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    return q if not any(a) else None


@lru_cache(None)
def cyclo(d: int) -> tuple:
    p = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            p = pdiv_exact(p, list(cyclo(e)))
    return tuple(p)


def D0(M: int) -> list[int]:
    s = set()
    if M % 5 in (2, 3):
        s.add(M)
    if M % 5 == 4:
        s |= {d for d in range(1, M + 2) if (M + 1) % d == 0 and d % 5 == 0}
    return sorted(s)


def D1(M: int) -> list[int]:
    s = set()
    if M % 5 in (0, 3):
        s.add(M + 1)
    if M % 5 == 0:
        s |= {d for d in range(1, M + 1) if M % d == 0 and d % 5 == 0}
    return sorted(s)


# ---- arithmetic modulo p -------------------------------------------------------------------
def trim(a: list[int]) -> list[int]:
    while a and a[-1] == 0:
        a.pop()
    return a


def pmod(a: list[int], f: list[int], p: int) -> list[int]:
    """a mod f (f monic mod p)."""
    a = [x % p for x in a]
    n = len(f) - 1
    for i in range(len(a) - 1, n - 1, -1):
        c = a[i]
        if c:
            for j in range(n + 1):
                a[i - n + j] = (a[i - n + j] - c * f[j]) % p
    return trim(a[:n])


def pmulmod(a: list[int], b: list[int], f: list[int], p: int) -> list[int]:
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return pmod(r, f, p)


def ppow_x(e: int, base: list[int], f: list[int], p: int) -> list[int]:
    r = [1]
    b = base
    while e:
        if e & 1:
            r = pmulmod(r, b, f, p)
        e >>= 1
        if e:
            b = pmulmod(b, b, f, p)
    return r


def monic(a: list[int], p: int) -> list[int]:
    inv = pow(a[-1], -1, p)
    return [x * inv % p for x in a]


def pgcd(a: list[int], b: list[int], p: int) -> list[int]:
    a = trim([x % p for x in a])
    b = trim([x % p for x in b])
    while b:
        b = monic(b, p)
        a = pmod(a, b, p)
        a, b = b, a
    return monic(a, p) if a else []


def pdivmod_exact(a: list[int], b: list[int], p: int) -> list[int]:
    a = [x % p for x in a]
    db = len(b) - 1
    q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] = (a[i - db + j] - c * b[j]) % p
    assert not any(a)
    return q


def degree_pattern(fz: list[int], p: int):
    """Degrees of the irreducible factors of fz modulo p, or None if p is not usable."""
    if fz[-1] % p == 0:
        return None
    f = monic(trim([x % p for x in fz]), p)
    df = trim([(i * f[i]) % p for i in range(1, len(f))])
    if not df or len(pgcd(f, df, p)) != 1:
        return None
    degs: list[int] = []
    h = pmod([0, 1], f, p)
    i = 0
    while len(f) - 1 >= 2 * (i + 1):
        i += 1
        h = ppow_x(p, h, f, p)
        hx = h[:] + [0] * max(0, 2 - len(h))
        hx[1] = (hx[1] - 1) % p
        g = pgcd(f, trim(hx), p)
        dg = len(g) - 1
        if dg > 0:
            degs += [i] * (dg // i)
            f = pdivmod_exact(f, g, p)
            h = pmod(h, f, p) if len(f) > 1 else []
    if len(f) - 1 > 0:
        degs.append(len(f) - 1)
    return sorted(degs)


PRIMES = primes_upto(400)


def certify(fz: list[int]):
    """Try to prove that the integer polynomial fz (degree >= 1) is irreducible over Q."""
    n = len(fz) - 1
    full = (1 << (n + 1)) - 1
    inter = full
    used = []
    for p in PRIMES:
        if len(used) >= MAX_PRIMES or time.time() - T0 > BUDGET:
            break
        pat = degree_pattern(fz, p)
        if pat is None:
            continue
        s = 1
        for d in pat:
            s |= s << d
        inter &= s & full
        used.append((p, pat))
        if inter == (1 | (1 << n)):
            return True, used, []
    possible = [d for d in range(1, n) if (inter >> d) & 1]
    return False, used, possible


results = {}
cases = 0
all_ok = True
units = []
not_certified = []
h27_div_ok = True
for M in range(M_MIN, M_MAX + 1):
    for name, poly, ds in (("L0", L0(M), D0(M)), ("L1", L1(M), D1(M))):
        cof = poly[:]
        for d in ds:
            q = pdiv_exact(cof, list(cyclo(d)))
            if q is None:
                h27_div_ok = False
                break
            cof = q
        key = f"{name}({M})"
        deg = len(cof) - 1
        cases += 1
        if deg <= 0:
            units.append(key)
            results[key] = {"degree_L": len(poly) - 1, "cyclotomic": ds, "cofactor_degree": deg,
                            "cofactor": cof, "irreducible_certified": False, "note": "cofactor is a unit"}
            all_ok = False
            continue
        cert, used, possible = certify(cof)
        results[key] = {"degree_L": len(poly) - 1, "cyclotomic": ds, "cofactor_degree": deg,
                        "irreducible_certified": cert, "primes_used": len(used),
                        "last_prime": used[-1][0] if used else None}
        if deg <= 12:
            results[key]["cofactor"] = cof
        if not cert:
            results[key]["degrees_not_excluded"] = possible
            results[key]["patterns"] = [[p, pat] for p, pat in used[:6]]
            not_certified.append(key)
            all_ok = False

# Ramanujan's instance: L0(t,7) = (t^6 + t^4 + 1) Phi_7(t)
ram = pdiv_exact(L0(7), list(cyclo(7))) == [1, 0, 0, 0, 1, 0, 1]

# controls: polynomials that must NOT be certified
ctrl = {}
for M in (7, 8, 12, 13):
    ctrl[f"L0(q,{M}) itself is irreducible"] = certify(L0(M))[0]
c6 = L0(6)
c7 = pdiv_exact(L0(7), list(cyclo(7)))
prod = [0] * (len(c6) + len(c7) - 1)
for i, x in enumerate(c6):
    for j, y in enumerate(c7):
        prod[i + j] += x * y
ctrl["cofactor(L0,6) * cofactor(L0,7) is irreducible"] = certify(prod)[0]
cf = sum(1 for v in ctrl.values() if not v)
detail = {
    "results": results, "cofactor_is_a_unit": units, "not_certified": not_certified,
    "exact_division_by_the_H27_factors": h27_div_ok,
    "Ramanujan p057-07: L0(t,7)/Phi_7 = t^6 + t^4 + 1": ram,
    "controls_certified(should be false)": ctrl,
    "statements_tried": cases + len(ctrl),
}
emit("H63", all_ok and h27_div_ok, f"{M_MIN} <= M <= {M_MAX}, L0 and L1", cases, cf, len(ctrl), T0, detail)
