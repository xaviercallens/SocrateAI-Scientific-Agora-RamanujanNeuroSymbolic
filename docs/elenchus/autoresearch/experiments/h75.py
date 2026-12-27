#!/usr/bin/env python3
"""H75 (round 5): the non-cyclotomic cofactor of Schur's polynomials L0(q,M), L1(q,M) is
irreducible over Q for 6 <= M <= 24 (M = 17..24 out of sample), and L1(q,5) = Phi_5 Phi_6.
Exact integers; irreducibility certified by distinct-degree factorisation modulo primes and
intersection of the possible factor degrees (same method as h63.py, faster arithmetic: products
by Kronecker substitution, the Frobenius map as a matrix).

A certificate is a proof of irreducibility. "Not certified" is not a proof of reducibility.
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE
(here: polynomials that must NOT be certified irreducible)."""
from __future__ import annotations

import time
from functools import lru_cache

from round5_lib import emit, primes_upto

T0 = time.time()
M_MIN, M_MAX = 6, 24
MAX_PRIMES = 40
CTRL_PRIMES = 12
BUDGET = 270.0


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


def pmul_int(a: list[int], b: list[int]) -> list[int]:
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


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


def monic(a: list[int], p: int) -> list[int]:
    inv = pow(a[-1], -1, p)
    return [x * inv % p for x in a]


def pmod(a: list[int], f: list[int], p: int) -> list[int]:
    a = [x % p for x in a]
    n = len(f) - 1
    for i in range(len(a) - 1, n - 1, -1):
        c = a[i]
        if c:
            for j in range(n + 1):
                a[i - n + j] = (a[i - n + j] - c * f[j]) % p
    return trim(a[:n])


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


def frobenius_matrix(f: list[int], p: int) -> list[list[int]]:
    """Rows x^(p j) mod f for j = 0..n-1 (f monic of degree n)."""
    n = len(f) - 1
    neg = [(-c) % p for c in f[:n]]

    def times_x(v: list[int]) -> list[int]:
        top = v[-1]
        w = [0] + v[:-1]
        if top:
            w = [(a + top * b) % p for a, b in zip(w, neg)]
        return w

    rows = []
    cur = [1] + [0] * (n - 1)
    if n == 1:
        cur = [1]
    for j in range(n):
        rows.append(cur)
        if j < n - 1:
            for _ in range(p):
                cur = times_x(cur)
    return rows


def apply_frobenius(h: list[int], rows: list[list[int]], p: int) -> list[int]:
    """h(x)^p mod f = sum h_j x^(p j) mod f."""
    n = len(rows)
    acc = [0] * n
    for j, c in enumerate(h):
        if c:
            row = rows[j]
            acc = [a + c * b for a, b in zip(acc, row)]
    return [a % p for a in acc]


def degree_pattern(fz: list[int], p: int):
    """Degrees of the irreducible factors of fz modulo p, or None if p is not usable."""
    if fz[-1] % p == 0:
        return None
    f = monic(trim([x % p for x in fz]), p)
    df = trim([(i * f[i]) % p for i in range(1, len(f))])
    if not df or len(pgcd(f, df, p)) != 1:
        return None
    degs: list[int] = []
    n = len(f) - 1
    rows = frobenius_matrix(f, p)
    h = ([0, 1] + [0] * (n - 2)) if n >= 2 else pmod([0, 1], f, p) + [0] * 0
    i = 0
    while len(f) - 1 >= 2 * (i + 1):
        i += 1
        h = apply_frobenius(h, rows, p)
        hx = h[:]
        if len(hx) < 2:
            hx += [0] * (2 - len(hx))
        hx[1] = (hx[1] - 1) % p
        g = pgcd(f, trim(hx[:]), p)
        dg = len(g) - 1
        if dg > 0:
            degs += [i] * (dg // i)
            f = pdivmod_exact(f, g, p)
            n = len(f) - 1
            if n >= 1:
                rows = frobenius_matrix(f, p)
                h = pmod(h, f, p)
                h = h + [0] * (n - len(h))
            else:
                h = []
    if len(f) - 1 > 0:
        degs.append(len(f) - 1)
    return sorted(degs)


PRIMES = primes_upto(400)


def certify(fz: list[int], max_primes: int = MAX_PRIMES):
    n = len(fz) - 1
    full = (1 << (n + 1)) - 1
    inter = full
    used = []
    for p in PRIMES:
        if len(used) >= max_primes or time.time() - T0 > BUDGET:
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
    return False, used, [d for d in range(1, n) if (inter >> d) & 1]


# self-test of the modular arithmetic on known factorisations
selftest = (degree_pattern(list(cyclo(7)), 2) == [3, 3] and degree_pattern(list(cyclo(5)), 11) == [1, 1, 1, 1]
            and degree_pattern(list(cyclo(15)), 2) == [4, 4] and degree_pattern([1, 1, 0, 0, 1], 2) == [4]
            and degree_pattern(pmul_int([1, 1, 0, 1], [1, 0, 1, 1]), 5) == sorted(
                degree_pattern([1, 1, 0, 1], 5) + degree_pattern([1, 0, 1, 1], 5)))

l15 = L1(5) == pmul_int(list(cyclo(5)), list(cyclo(6)))
results = {}
cases = 0
all_ok = True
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
            results[key] = {"cofactor_degree": deg, "irreducible_certified": False}
            not_certified.append(key)
            all_ok = False
            continue
        cert, used, possible = certify(cof)
        results[key] = {"degree_L": len(poly) - 1, "cyclotomic": ds, "cofactor_degree": deg,
                        "irreducible_certified": cert, "primes_used": [p for p, _ in used]}
        if not cert:
            results[key]["degrees_not_excluded"] = possible
            results[key]["patterns"] = [[p, pat] for p, pat in used[:8]]
            not_certified.append(key)
            all_ok = False

ctrl = {}
for M in (7, 8, 12, 13, 17, 18):
    ctrl[f"L0(q,{M}) itself is irreducible"] = certify(L0(M), CTRL_PRIMES)[0]
c6 = L0(6)
c7 = pdiv_exact(L0(7), list(cyclo(7)))
ctrl["cofactor(L0,6) * cofactor(L0,7) is irreducible"] = certify(pmul_int(c6, c7), CTRL_PRIMES)[0]
cf = sum(1 for v in ctrl.values() if not v)
out_of_sample = [k for k in results if int(k[3:-1]) >= 17]
detail = {
    "self-test of the factorisation code": selftest,
    "L1(q,5) = Phi_5 Phi_6": l15,
    "exact division by the H27 factors": h27_div_ok,
    "results": results, "not_certified": not_certified,
    "out-of-sample cases (17 <= M <= 24)": len(out_of_sample),
    "out-of-sample certified": sum(1 for k in out_of_sample if results[k]["irreducible_certified"]),
    "largest cofactor degree": max(r["cofactor_degree"] for r in results.values()),
    "time budget reached": time.time() - T0 > BUDGET,
    "controls_certified(should be false)": ctrl,
    "statements_tried": cases + 1 + len(ctrl),
}
emit("H75", all_ok and h27_div_ok and l15 and selftest, f"{M_MIN} <= M <= {M_MAX}, L0 and L1", cases, cf, len(ctrl), T0, detail)
