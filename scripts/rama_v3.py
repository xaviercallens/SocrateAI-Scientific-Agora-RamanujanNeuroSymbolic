#!/usr/bin/env python3
"""RAMA v3: what was added after round 12 of the autoresearch loop.

Round 12 found, with the dissection stage of RAMA v2, that four of the six components of the 3-dissections of
u = (q,q^4;q^5)_inf/(q^2,q^3;q^5)_inf and of 1/u are single products of period 15, and that the other two are
refused by every stage. RAMA v3 adds:

* P7, the two-product stage (`two_product_stage`). A component C refused by the product and theta stages is
  tested for C = c x^s X + c' x^e Y, where X is drawn from a pool and Y is any product that the product search
  accepts. The pool is built from the products already found at the same modulus m (for the series and for its
  reciprocal): each such product B, and each B * t_a / t_b, where t_r = (x^r, x^(P-r); x^P)_inf (r < P/2),
  t_(P/2) = (x^(P/2); x^P)_inf and t_0 = (x^P; x^P)_inf are the generalised eta atoms of the period P of B. The
  pool is what Hirschhorn and Roselin's 3-dissections of the cubic continued fraction suggest (a component that
  is not one product is a sum of two, with the denominator of its siblings); it is a guess, and a sum of two
  products whose first term is outside the pool is not seen.
  X is placed in two ways: (i) X carries the leading term of C; (ii) X carries a later term, x^e with
  1 <= e <= LATE and coefficient +-1. The remainder must pass a cheap filter (its first FILTER Euler exponents are
  integers, small, and periodic with a period <= max_period) before the full product search, which keeps its own
  held-out third.
* P8, the Cramer stage (`cramer_components`). If u = A0 + q A1 + q^2 A2 and 1/u = B0 + q B1 + q^2 B2 (A_i, B_i
  series in x = q^3) and four of the six are known, the two convolution identities of u * (1/u) = 1 that are
  linear in the two unknown ones give them by Cramer's rule. The stage returns the determinant and the two
  numerators as series; the product search is then run on each.
* The family generator (`family`): the continued fractions and quotients used as targets and controls.
* `prior_art.py` (separate script): OEIS and zbMATH Open lookups of the components, cached on disk.

What a result is NOT: a proof, or a discovery. Every acceptance is an agreement of finitely many coefficients,
with a held-out part; the status written is OPEN until a source or a proof is found.

    python3 scripts/rama_v3.py --selftest     # synthetic sums of two products, decoys and canaries; exit 1 if any fails
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rama_search as rs  # noqa: E402
import rama_v2 as v  # noqa: E402

MAX_PERIOD_V3 = 30
FILTER = 72            # Euler exponents read by the cheap filter of a remainder
LATE = 12              # largest x^e tried for the second placement of a pool member
EXPONENT_BOUND = 12    # the filter refuses a remainder with an early exponent above this


# --------------------------------------------------------------------------------------------------------------
# families
# --------------------------------------------------------------------------------------------------------------
def quotient(period: int, num: list[int], den: list[int]) -> list[int]:
    """The exponent vector (as in rama_search.product_series) of prod (x^r; x^period) over r in num divided by the
    same over r in den (residues counted with multiplicity, 1 <= r <= period)."""
    a = [0] * period
    for r in num:
        a[r - 1] -= 1
    for r in den:
        a[r - 1] += 1
    return a


FAMILIES = {
    # Rogers-Ramanujan continued fraction without q^(1/5)
    "u": quotient(5, [1, 4], [2, 3]),
    # Ramanujan's cubic continued fraction RC(q) = (q, q^5; q^6) / (q^3, q^3; q^6)
    "RC": quotient(6, [1, 5], [3, 3]),
    # Goellnitz-Gordon continued fraction (q, q^7; q^8) / (q^3, q^5; q^8)
    "GG": quotient(8, [1, 7], [3, 5]),
    # McLaughlin's R_(7,t) = (q^2t, q^(7-2t); q^7) / (q^t, q^(7-t); q^7), t = 1, 2, 3
    "R71": quotient(7, [2, 5], [1, 6]),
    "R72": quotient(7, [4, 3], [2, 5]),
    "R73": quotient(7, [6, 1], [3, 4]),
}


def kmul(a: list[int], b: list[int], n: int) -> list[int]:
    """Product of two integer power series modulo x^n by Kronecker substitution (exact; the same method as
    kmul in experiments/round5_lib.py). selftest() compares it with rama_v2.mul."""
    a = a[:n]
    b = b[:n]
    ma = max((abs(x) for x in a), default=0)
    mb = max((abs(x) for x in b), default=0)
    if ma == 0 or mb == 0:
        return [0] * n
    w = ((ma * mb * min(len(a), len(b))).bit_length() + 2 + 7) // 8
    base = 1 << (8 * w)
    half = base >> 1

    def pack(c: list[int]) -> int:
        raw = b"".join((x + half).to_bytes(w, "little") for x in c)
        return int.from_bytes(raw, "little") - half * (((1 << (8 * w * len(c))) - 1) // (base - 1))

    m = len(a) + len(b) - 1
    prod = pack(a) * pack(b) + half * (((1 << (8 * w * m)) - 1) // (base - 1))
    raw = prod.to_bytes(w * m, "little")
    res = [int.from_bytes(raw[i * w:(i + 1) * w], "little") - half for i in range(min(m, n))]
    return res + [0] * (n - len(res))


def family(name: str, n: int) -> list[int]:
    return rs.product_series(FAMILIES[name], n)


# --------------------------------------------------------------------------------------------------------------
# P7: the two-product stage
# --------------------------------------------------------------------------------------------------------------
def atoms(period: int, n: int) -> dict[str, list[int]]:
    """The generalised eta atoms of one period, as series in x to x^(n-1)."""
    out = {f"t0[{period}]": rs.product_series(quotient(period, [period], []), n)}
    for r in range(1, period // 2 + 1):
        res = [r] if 2 * r == period else [r, period - r]
        out[f"t{r}[{period}]"] = rs.product_series(quotient(period, res, []), n)
    return out


def pool_members(bases: list[tuple[str, list[int], int]], n: int) -> list[tuple[str, list[int]]]:
    """Each base B (name, series, period) and each B * t_a / t_b for two different atoms of its period."""
    out: list[tuple[str, list[int]]] = []
    seen: set[tuple[int, ...]] = set()
    cache: dict[int, dict[str, list[int]]] = {}
    for name, ser, per in bases:
        if per not in cache:
            ats = atoms(per, n)
            cache[per] = {k: (s, v.inverse(s, n)) for k, s in ats.items()}
        items = [(name, ser[:n])]
        for ka, (sa, _) in cache[per].items():
            for kb, (_, ib) in cache[per].items():
                if ka != kb:
                    items.append((f"{name} * {ka} / {kb}", kmul(kmul(ser, sa, n), ib, n)))
        for nm, s in items:
            key = tuple(s[:60])
            if key not in seen:
                seen.add(key)
                out.append((nm, s))
    return out


def _lead(s: list[int]) -> tuple[int, int] | None:
    for i, x in enumerate(s):
        if x:
            return i, x
    return None


def _euler_int(c: list[int], bound: int) -> list[int] | None:
    """Euler exponents a_1 .. a_L of an integer series with c_0 = 1 (same recurrence as rama_search.euler_inverse,
    in integers), stopping at the first exponent that is not an integer or exceeds `bound` in absolute value."""
    m = len(c) - 1
    b = [0] * (m + 1)
    a = [0] * (m + 1)
    for n in range(1, m + 1):
        b[n] = n * c[n] - sum(b[k] * c[n - k] for k in range(1, n))
        t = b[n] - sum(d * a[d] for d in range(1, n) if n % d == 0)
        if t % n or abs(t // n) > bound:
            return None
        a[n] = t // n
    return a[1:]


def _passes_filter(rem: list[int], max_period: int) -> bool:
    """Cheap test before the full product search: the first FILTER Euler exponents of the remainder, divided by its
    leading coefficient c (|c| <= 8, and c must divide every term read), are integers of absolute value at most
    EXPONENT_BOUND and periodic with a period <= max_period."""
    ld = _lead(rem)
    if ld is None:
        return False
    k, c0 = ld
    body = rem[k:k + FILTER + 1]
    if len(body) < FILTER // 2 or abs(c0) > 8 or any(x % c0 for x in body):
        return False
    for twist in (False, True):
        c = [x // c0 * (-1 if twist and i % 2 else 1) for i, x in enumerate(body)]
        a = _euler_int(c, EXPONENT_BOUND)
        if a is not None and rs.smallest_period([Fraction(x) for x in a], max_period) is not None:
            return True
    return False


def two_product_stage(comp: list[int], pool: list[tuple[str, list[int]]],
                      max_period: int = MAX_PERIOD_V3) -> dict | None:
    """Accept C = c x^s X + Y with X in the pool and Y = (product accepted by rama_search.search on the whole
    remainder, held-out third included). First the placement where X carries the leading term, then the late
    placements."""
    n = len(comp)
    ld = _lead(comp)
    if ld is None:
        return None
    s0, c0 = ld
    tried = 0
    for late in (False, True):
        for name, x in pool:
            lx = _lead(x)
            if lx is None:
                continue
            kx, cx = lx
            placements = []
            if not late:
                if c0 % cx == 0 and s0 >= kx:
                    placements.append((s0 - kx, c0 // cx))
            else:
                placements += [(e, sg) for e in range(1, LATE + 1) for sg in (1, -1)]
            for shift, coef in placements:
                rem = list(comp)
                for i in range(n - shift):
                    if x[i]:
                        rem[i + shift] -= coef * x[i]
                tried += 1
                if not any(rem) or not _passes_filter(rem, max_period):
                    continue
                cand, _ = rs.search(rem, max_period)
                if cand is not None:
                    return {"stage": "two products", "first": name, "first_coefficient": coef, "first_shift": shift,
                            "second": cand.expression, "second_period": len(cand.period),
                            "second_exponents": cand.period, "second_shift": cand.shift,
                            "second_scale": cand.scale, "second_twist": cand.twist,
                            "second_dilation": cand.dilation, "late_placement": late, "placements_tried": tried}
    return None


def rebuild_two(comp_len: int, pool: list[tuple[str, list[int]]], hit: dict) -> list[int]:
    """The series a two-product answer describes, from its fields: an independent re-check."""
    x = dict(pool)[hit["first"]]
    out = [0] * comp_len
    for i in range(comp_len - hit["first_shift"]):
        out[i + hit["first_shift"]] += hit["first_coefficient"] * x[i]
    cand = rs.Candidate(shift=hit["second_shift"], twist=hit["second_twist"], dilation=hit["second_dilation"],
                        scale=hit["second_scale"], period=hit["second_exponents"], eta_type=False, fitted=0,
                        held_out=0, held_out_wrong=0)
    for i, val in enumerate(rs.rebuild(cand, comp_len)):
        assert val.denominator == 1
        out[i] += int(val)
    return out


# --------------------------------------------------------------------------------------------------------------
# the dissection, v3
# --------------------------------------------------------------------------------------------------------------
def dissection_v3(series: list[int], ms: tuple[int, ...], max_period: int = MAX_PERIOD_V3,
                  with_two: bool = True) -> list[dict]:
    """rama_v2.classify on every component of the series and of its reciprocal; then, for each modulus, the
    two-product stage on the refused components, with the pool built from the products found at that modulus."""
    n = len(series)
    sources = {"s": series, "1/s": v.inverse(series, n)}
    rows = []
    for m in ms:
        block = []
        for name, s in sources.items():
            for r in range(m):
                comp = s[r::m]
                row = {"of": name, "m": m, "r": r, "length": len(comp), **v.classify(comp, max_period)}
                if row["stage"] == "product":
                    cand, _ = rs.search(comp, max_period)
                    row["exponents"] = cand.period
                block.append((row, comp))
        if with_two:
            bases = [(f"{row['of']} r={row['r']}", comp, len(row["exponents"])) for row, comp in block
                     if row["stage"] == "product"]
            if bases:
                # The components differ in length by one when m does not divide len(series). A pool member is
                # known only as far as its base, so everything is cut to the shortest component (reading of
                # round 13, finding 1: with the longest length the stage indexed past the end of a base and
                # B t_a / t_b had a wrong last coefficient). "length_used" records the cut.
                pool_n = min(len(c) for _, c in block)
                pool = pool_members([(k, c[:pool_n], p) for k, c, p in bases], pool_n)
                for row, comp in block:
                    if row["stage"] is None:
                        cut = comp[:pool_n]
                        hit = two_product_stage(cut, pool, max_period)
                        row["pool_size"] = len(pool)
                        if hit is not None:
                            ok = rebuild_two(pool_n, pool, hit) == cut
                            row.update({**hit, "rebuilt_equal": ok, "length_used": pool_n})
                            row.pop("why", None)
                        else:
                            row["why"] = row.get("why", "") + "; refused by the two-product stage"
        rows += [row for row, _ in block]
    return rows


# --------------------------------------------------------------------------------------------------------------
# P8: the Cramer stage
# --------------------------------------------------------------------------------------------------------------
def cramer_components(u: list[int]) -> dict:
    """For m = 3: u = A0 + q A1 + q^2 A2, 1/u = B0 + q B1 + q^2 B2 (series in x = q^3). The coefficients of
    q^(3k) and q^(3k+2) in u * (1/u) = 1 give
        B0 A0 + x A2 B1 = 1 - x A1 B2,
        B2 A0 + A1 B1   = -A2 B0,
    linear in (A0, B1). With D = A1 B0 - x A2 B2: A0 = (A1 - x A1^2 B2 + x A2^2 B0) / D and
    B1 = -(A2 B0^2 + B2 - x A1 B2^2) / D. Returns D and the two numerators as series in x (each check is exact),
    and whether the formulas give back A0 and B1."""
    n3 = len(u) // 3
    w = v.inverse(u, len(u))
    A = [u[r::3][:n3] for r in range(3)]
    B = [w[r::3][:n3] for r in range(3)]

    def x_times(s: list[int]) -> list[int]:
        return [0] + s[:n3 - 1]

    def mm(a: list[int], b: list[int]) -> list[int]:
        return kmul(a, b, n3)

    d = [p - q for p, q in zip(mm(A[1], B[0]), x_times(mm(A[2], B[2])))]
    num_a = [a1 - p + q for a1, p, q in zip(A[1], x_times(mm(mm(A[1], A[1]), B[2])), x_times(mm(mm(A[2], A[2]), B[0])))]
    num_b = [-(p + b2 - q) for p, b2, q in zip(mm(mm(A[2], B[0]), B[0]), B[2], x_times(mm(mm(A[1], B[2]), B[2])))]
    ok_a = mm(A[0], d) == num_a
    ok_b = mm(B[1], d) == num_b
    return {"terms": n3, "D": d, "numerator_A0": num_a, "numerator_B1": num_b, "A0_times_D_equals_numerator": ok_a,
            "B1_times_D_equals_numerator": ok_b}


# --------------------------------------------------------------------------------------------------------------
# self-test
# --------------------------------------------------------------------------------------------------------------
def _random_period(rng: random.Random, per: int) -> list[int]:
    a = [0] * per
    for _ in range(rng.randint(2, 4)):
        a[rng.randrange(per)] += rng.choice((1, -1))
    if not any(a):
        a[0] = 1
    return a


def selftest(seed: int = 4181, count: int = 12, n: int = 600) -> dict:
    """Synthetic components C = c * B * t_a / t_b + sigma x^e Y, with B and Y random products (periods 10 to 15) and
    the pool built from B alone: each must be accepted and rebuilt. Decoys: the same with Y replaced by Y + x^k for a
    k in the last third (not a product): each must be refused. Canaries: an accepted C with its last coefficient
    changed by 1: must be refused. Late placements (the pool member carries a later term) must be accepted. Sums of
    two random products outside the pool: an acceptance there must at least rebuild the series exactly."""
    rng = random.Random(seed)
    rep = {"seed": seed, "terms": n, "calibrations": [], "decoys": [], "canaries": []}
    for i in range(count):
        per = rng.randint(10, 15)
        base = rs.product_series(_random_period(rng, per), n)
        ats = atoms(per, n)
        keys = sorted(ats)
        ka, kb = rng.sample(keys, 2)
        x = kmul(kmul(base, ats[ka], n), v.inverse(ats[kb], n), n)
        if i == 0:
            rep["kmul_equals_schoolbook"] = x == v.mul(v.mul(base, ats[ka], n), v.inverse(ats[kb], n), n)
        e = rng.randint(1, 8)
        y = rs.product_series(_random_period(rng, rng.randint(6, 15)), n)
        sg = rng.choice((1, -1))
        comp = list(x)
        for k in range(n - e):
            comp[k + e] += sg * y[k]
        pool = pool_members([("B", base, per)], n)
        hit = two_product_stage(comp, pool, 15)
        ok = hit is not None and rebuild_two(n, pool, hit) == comp
        rep["calibrations"].append({"i": i, "period": per, "first": f"B * {ka} / {kb}", "e": e, "accepted": ok})
        dec = list(comp)
        dec[rng.randint(2 * n // 3, n - 1)] += 1
        rep["decoys"].append({"i": i, "accepted": two_product_stage(dec, pool, 15) is not None})
        if ok:
            can = list(comp)
            can[-1] += 1
            rep["canaries"].append({"i": i, "accepted": two_product_stage(can, pool, 15) is not None})
    # late placement: C = Y + sigma x^e X with X in the pool and Y a product; and sums of two products neither of
    # which is in the pool (outside the reach of the stage: must be refused, not mis-identified)
    rep["late"], rep["outside_pool"] = [], []
    for i in range(count // 2):
        per = rng.randint(10, 15)
        base = rs.product_series(_random_period(rng, per), n)
        pool = pool_members([("B", base, per)], n)
        name, x = pool[rng.randrange(len(pool))]
        y = rs.product_series(_random_period(rng, rng.randint(6, 15)), n)
        e, sg = rng.randint(1, LATE), rng.choice((1, -1))
        comp = list(y)
        for k in range(n - e):
            comp[k + e] += sg * x[k]
        hit = two_product_stage(comp, pool, 15)
        rep["late"].append({"i": i, "first": name, "e": e,
                            "accepted": hit is not None and rebuild_two(n, pool, hit) == comp})
        z1 = rs.product_series(_random_period(rng, rng.randint(6, 15)), n)
        z2 = rs.product_series(_random_period(rng, rng.randint(6, 15)), n)
        far = [a + (b if k >= 1 else 0) for k, (a, b) in enumerate(zip(z1, [0] + z2[:n - 1]))]
        h2 = two_product_stage(far, pool, 15)
        rep["outside_pool"].append({"i": i, "accepted": h2 is not None,
                                    "rebuilt_equal": None if h2 is None else rebuild_two(n, pool, h2) == far})
    rep["ok"] = (rep["kmul_equals_schoolbook"] and all(c["accepted"] for c in rep["late"])
                 and all(o["accepted"] is False or o["rebuilt_equal"] for o in rep["outside_pool"])
                 and all(c["accepted"] for c in rep["calibrations"]) and not any(d["accepted"] for d in rep["decoys"])
                 and not any(c["accepted"] for c in rep["canaries"]))
    return rep


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)
    if args.selftest:
        rep = selftest()
        print(json.dumps(rep))
        return 0 if rep["ok"] else 1
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
