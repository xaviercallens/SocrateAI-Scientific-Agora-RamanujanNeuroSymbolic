#!/usr/bin/env python3
"""H62, checks behind the written proof (deep/H62.md). Exact arithmetic, standard library only.

The proof rests on three identities of power series in x, with
  P = 1 - 24 sum sigma_1(n) x^n,  Q = 1 + 240 sum sigma_3(n) x^n,  R = 1 - 504 sum sigma_5(n) x^n,
  phi = 2 P(x^2) - P(x) = 1 + 24 sum_{k odd} k x^k/(1 - x^k),  Q2 = Q(x^2),  R2 = R(x^2):

  (A)  4 phi^3 - 3 Q phi - R = 0
  (B)  phi^3 - 3 Q2 phi + 2 R2 = 0
  (C)  5 phi^2 - Q - 4 Q2 = 0

This script does three things.

1. It checks (A), (B), (C) to x^N (a numerical check, not a proof).
2. It computes, in the polynomial ring Q[P, f, Q, R, Q2, R2] with the derivation theta = x d/dx
   given by Ramanujan's equations at x and at x^2, cofactors m_ij with
       12 theta(A) = m_11 A + m_12 B + m_13 C,   and the same for B and C,
   and verifies these three polynomial identities exactly. With the two values [x^0]A = 0 and
   [x^2]B = 0 they force A = B = C = 0 (see deep/H62.md): this is the proof of (A), (B), (C)
   used in Lean.
3. It checks the consequences: with X1 = phi(y^2), X2 = -phi(y)/2, X3 = -phi(-y)/2, the power
   sums p_k = X1^-k + X2^-k + X3^-k satisfy p_k = -(3Q/R) p_{k-1} + (4/R) p_{k-3} (at x = y^2),
   and (-1)^k R^k p_k = G_k with G_k = 3 Q G_{k-1} - 4 R^2 G_{k-3}, G_0 = 3, G_1 = 3Q, G_2 = 9Q^2.

Output: one JSON line.
"""
from __future__ import annotations

import json
import sys
import time
from fractions import Fraction
from itertools import product

Poly = dict[tuple[int, ...], Fraction]
VARS: tuple[str, ...] = ("P", "f", "Q", "R", "Q2", "R2")
NV: int = len(VARS)


def const(c: Fraction | int) -> Poly:
    """Constant polynomial."""
    c = Fraction(c)
    return {(0,) * NV: c} if c else {}


def var(name: str) -> Poly:
    """The variable called `name`."""
    e = [0] * NV
    e[VARS.index(name)] = 1
    return {tuple(e): Fraction(1)}


def add(a: Poly, b: Poly) -> Poly:
    """Sum."""
    out = dict(a)
    for m, c in b.items():
        v = out.get(m, Fraction(0)) + c
        if v:
            out[m] = v
        else:
            out.pop(m, None)
    return out


def scale(a: Poly, c: Fraction | int) -> Poly:
    """Scalar multiple."""
    c = Fraction(c)
    return {m: v * c for m, v in a.items()} if c else {}


def sub(a: Poly, b: Poly) -> Poly:
    """Difference."""
    return add(a, scale(b, -1))


def mul(a: Poly, b: Poly) -> Poly:
    """Product."""
    out: Poly = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(i + j for i, j in zip(m1, m2))
            v = out.get(m, Fraction(0)) + c1 * c2
            if v:
                out[m] = v
            else:
                out.pop(m, None)
    return out


def power(a: Poly, n: int) -> Poly:
    """n-th power."""
    out = const(1)
    for _ in range(n):
        out = mul(out, a)
    return out


def deriv_var(a: Poly, i: int) -> Poly:
    """Partial derivative with respect to variable number i."""
    out: Poly = {}
    for m, c in a.items():
        if m[i]:
            e = list(m)
            e[i] -= 1
            out[tuple(e)] = c * m[i]
    return out


def subst(a: Poly, i: int, value: Poly) -> Poly:
    """Replace variable number i by the polynomial `value`."""
    out: Poly = {}
    cache: dict[int, Poly] = {0: const(1)}
    for m, c in a.items():
        k = m[i]
        if k not in cache:
            for j in range(1, k + 1):
                if j not in cache:
                    cache[j] = mul(cache[j - 1], value)
        e = list(m)
        e[i] = 0
        out = add(out, mul({tuple(e): c}, cache[k]))
    return out


def show(a: Poly) -> str:
    """Readable form, Lean syntax."""
    if not a:
        return "0"
    parts = []
    for m in sorted(a, reverse=True):
        c = a[m]
        mon = " * ".join(f"{VARS[i]}^{k}" if k > 1 else VARS[i] for i, k in enumerate(m) if k)
        num = f"{c.numerator}" if c.denominator == 1 else f"({c.numerator}/{c.denominator})"
        parts.append(f"{num} * {mon}" if mon else num)
    return " + ".join(parts).replace("+ -", "- ")


# ---------------------------------------------------------------- the derivation theta
P, F, Q, R, Q2, R2 = (var(v) for v in VARS)
P2: Poly = scale(add(F, P), Fraction(1, 2))  # P(x^2) = (phi + P)/2
THETA: dict[str, Poly] = {
    "P": scale(sub(mul(P, P), Q), Fraction(1, 12)),
    "Q": scale(sub(mul(P, Q), R), Fraction(1, 3)),
    "R": scale(sub(mul(P, R), mul(Q, Q)), Fraction(1, 2)),
    "Q2": scale(sub(mul(P2, Q2), R2), Fraction(2, 3)),
    "R2": sub(mul(P2, R2), mul(Q2, Q2)),
}
THETA_P2: Poly = scale(sub(mul(P2, P2), Q2), Fraction(1, 6))
THETA["f"] = sub(scale(THETA_P2, 2), THETA["P"])


def theta(a: Poly) -> Poly:
    """theta = x d/dx on the polynomial ring, by the chain rule."""
    out: Poly = {}
    for i, name in enumerate(VARS):
        out = add(out, mul(deriv_var(a, i), THETA[name]))
    return out


A: Poly = sub(sub(scale(power(F, 3), 4), scale(mul(Q, F), 3)), R)
B: Poly = add(sub(power(F, 3), scale(mul(Q2, F), 3)), scale(R2, 2))
C: Poly = sub(sub(scale(power(F, 2), 5), Q), scale(Q2, 4))


def cofactors(target: Poly) -> tuple[Poly, Poly, Poly, Poly]:
    """Write target = m1 A + m2 B + m3 C + rest, by eliminating R, R2, Q2 in that order.

    A is -R + ..., B is 2 R2 + ..., C is -4 Q2 + ...: each is linear in the variable it
    eliminates, with a constant leading coefficient, so the division is exact division by a
    monic linear polynomial, repeated.
    """
    def divide(t: Poly, g: Poly, i: int, lead: Fraction) -> tuple[Poly, Poly]:
        quo: Poly = {}
        while True:
            top = [m for m in t if m[i] > 0]
            if not top:
                return quo, t
            m = max(top, key=lambda mm: mm[i])
            e = list(m)
            e[i] -= 1
            term: Poly = {tuple(e): t[m] / lead}
            quo = add(quo, term)
            t = sub(t, mul(term, g))

    m1, t = divide(target, A, VARS.index("R"), Fraction(-1))
    m2, t = divide(t, B, VARS.index("R2"), Fraction(2))
    m3, t = divide(t, C, VARS.index("Q2"), Fraction(-4))
    return m1, m2, m3, t


# ---------------------------------------------------------------- power series
def sigma_series(k: int, n_max: int) -> list[int]:
    """sum_{n>=1} sigma_k(n) x^n to x^n_max."""
    out = [0] * (n_max + 1)
    for d in range(1, n_max + 1):
        for m in range(d, n_max + 1, d):
            out[m] += d ** k
    return out


def smul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    """Product of truncated series."""
    n = len(a)
    out = [Fraction(0)] * n
    for i, x in enumerate(a):
        if x:
            for j in range(n - i):
                out[i + j] += x * b[j]
    return out


def sinv(a: list[Fraction]) -> list[Fraction]:
    """Inverse of a truncated series with invertible constant term."""
    n = len(a)
    out = [Fraction(0)] * n
    out[0] = 1 / a[0]
    for k in range(1, n):
        out[k] = -sum(a[i] * out[k - i] for i in range(1, k + 1)) / a[0]
    return out


def spow(a: list[Fraction], k: int) -> list[Fraction]:
    """k-th power of a truncated series."""
    out = [Fraction(0)] * len(a)
    out[0] = Fraction(1)
    for _ in range(k):
        out = smul(out, a)
    return out


def dilate(a: list[Fraction]) -> list[Fraction]:
    """x -> x^2, same truncation."""
    out = [Fraction(0)] * len(a)
    for i in range(0, len(a), 2):
        out[i] = a[i // 2]
    return out


def main() -> int:
    """Run the three checks."""
    start = time.time()
    n_max = 240
    s1, s3, s5 = (sigma_series(k, n_max) for k in (1, 3, 5))
    sp = [Fraction(1)] + [Fraction(-24 * v) for v in s1[1:]]
    sq = [Fraction(1)] + [Fraction(240 * v) for v in s3[1:]]
    sr = [Fraction(1)] + [Fraction(-504 * v) for v in s5[1:]]
    sp2, sq2, sr2 = dilate(sp), dilate(sq), dilate(sr)
    sf = [2 * a - b for a, b in zip(sp2, sp)]
    odd = [Fraction(1)] + [Fraction(24 * sum(d for d in range(1, n + 1, 2) if n % d == 0))
                           for n in range(1, n_max + 1)]
    phi_ok = sf == odd

    def evaluate(poly: Poly) -> list[Fraction]:
        vals = {"P": sp, "f": sf, "Q": sq, "R": sr, "Q2": sq2, "R2": sr2}
        out = [Fraction(0)] * (n_max + 1)
        for m, c in poly.items():
            term = [Fraction(0)] * (n_max + 1)
            term[0] = c
            for i, k in enumerate(m):
                for _ in range(k):
                    term = smul(term, vals[VARS[i]])
            out = [u + v for u, v in zip(out, term)]
        return out

    series_ok = {name: not any(evaluate(poly)) for name, poly in (("A", A), ("B", B), ("C", C))}

    # 2. cofactors
    cof: dict[str, dict[str, str]] = {}
    cof_ok = True
    m0: list[list[Fraction]] = []
    one = (1,) * NV
    for name, poly in (("A", A), ("B", B), ("C", C)):
        target = scale(theta(poly), 12)
        m1, m2, m3, rest = cofactors(target)
        recomposed = add(add(mul(m1, A), mul(m2, B)), mul(m3, C))
        exact = (not rest) and not sub(target, recomposed)
        cof_ok = cof_ok and exact
        cof[name] = {"m_A": show(m1), "m_B": show(m2), "m_C": show(m3), "rest": show(rest)}
        m0.append([sum(m.values(), Fraction(0)) for m in (m1, m2, m3)])  # value at all vars = 1
    del one
    # 12 n I - M(0) is singular exactly for n = 0 and n = 2 (eigenvalues of M(0): 0, 0, 24),
    # which is why the two values [x^0]A and [x^2]B are needed: report M(0)
    m0_str = [[str(v) for v in row] for row in m0]

    # 3. consequences, in the variable y (x = y^2), truncated at y^n_max
    y_phi = sf  # phi(y)
    y_phi_neg = [v if i % 2 == 0 else -v for i, v in enumerate(sf)]  # phi(-y)
    x1 = dilate(sf)
    x2 = [-v / 2 for v in y_phi]
    x3 = [-v / 2 for v in y_phi_neg]
    qd, rd = dilate(sq), dilate(sr)
    inv = [sinv(x1), sinv(x2), sinv(x3)]
    rinv = sinv(rd)
    k_max = 12
    pk: list[list[Fraction]] = []
    for k in range(k_max + 1):
        tot = [Fraction(0)] * (n_max + 1)
        for v in inv:
            tot = [a + b for a, b in zip(tot, spow(v, k))]
        pk.append(tot)
    newton_ok = True
    for k in range(3, k_max + 1):
        rhs = [-3 * a + 4 * b for a, b in
               zip(smul(smul(qd, rinv), pk[k - 1]), smul(rinv, pk[k - 3]))]
        newton_ok = newton_ok and rhs == pk[k]
    # G_k recurrence and the statement of H62 for k = 1..k_max, n <= n_max/2
    g = [[Fraction(3)] + [Fraction(0)] * n_max, [3 * v for v in sq], [9 * v for v in smul(sq, sq)]]
    for k in range(3, k_max + 1):
        g.append([3 * a - 4 * b for a, b in
                  zip(smul(sq, g[k - 1]), smul(smul(sr, sr), g[k - 3]))])
    h62_ok = True
    half = n_max // 2
    fi = sinv(sf)
    ri = sinv(sr)
    for k in range(1, k_max + 1):
        fk = spow(fi, k)
        lhs = [(-1) ** k * fk[n] + 2 ** (k + 1) * fk[2 * n] for n in range(half + 1)]
        rhs = smul(g[k], spow(ri, k))[: half + 1]
        h62_ok = h62_ok and lhs == rhs
    g_closed = {
        3: "27 Q^3 - 12 R^2", 4: "81 Q^4 - 48 Q R^2",
        5: "243 Q^5 - 180 Q^2 R^2", 6: "729 Q^6 - 648 Q^3 R^2 + 48 R^4",
    }
    closed_ok = True
    q3, r2s = spow(sq, 3), smul(sr, sr)
    checks = {
        3: [27 * a - 12 * b for a, b in zip(q3, r2s)],
        4: [81 * a - 48 * b for a, b in zip(spow(sq, 4), smul(sq, r2s))],
        5: [243 * a - 180 * b for a, b in zip(spow(sq, 5), smul(smul(sq, sq), r2s))],
        6: [729 * a - 648 * b + 48 * c for a, b, c in
            zip(spow(sq, 6), smul(q3, r2s), smul(r2s, r2s))],
    }
    for k, series in checks.items():
        closed_ok = closed_ok and series == g[k]

    result = {
        "id": "H62-proof",
        "n_max": n_max,
        "phi_is_2P(x^2)-P(x)": phi_ok,
        "series_identities_to_x^n_max": series_ok,
        "cofactors_exact": cof_ok,
        "cofactors_12theta": cof,
        "M0_rows_A_B_C": m0_str,
        "newton_recurrence_k_3_to_12": newton_ok,
        "H62_general_k_1_to_12_n_le_half": h62_ok,
        "closed_forms_G3_to_G6_match_recurrence": closed_ok,
        "G_closed": g_closed,
        "seconds": round(time.time() - start, 1),
    }
    print(json.dumps(result))
    ok = phi_ok and all(series_ok.values()) and cof_ok and newton_ok and h62_ok and closed_ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
