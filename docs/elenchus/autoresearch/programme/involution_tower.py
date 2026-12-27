#!/usr/bin/env python3
"""Exact computation of the even coefficients forced by the law D(u) D(-u/D(u)) = 1, D = 1 + sum d_k u^k.

For N = 2, 4, ..., NMAX the coefficient of u^N in D^(N+1) - D^N + sum_k (-1)^k d_k u^k D^(N+1-k) is 2 d_N + R_N,
with R_N a polynomial in d_1, d_3, ..., d_(N-1) once the earlier even coefficients are substituted. The script prints
E_N = -R_N / 2 and checks (i) that the lower coefficients vanish, (ii) that E_N has integer coefficients, (iii) that
no monomial of E_N is a pure power of d_1, (iv) that the coefficient of d_1 d_(N-1) is -(N/2 - 1), (v) that the
coefficient of d_1^(N-3) d_3 is the Genocchi number G_(N-2) (2t/(e^t + 1) = sum G_n t^n/n!), and (vi) that the series
delta(u) = u^3 + sum_(N >= 4, even) G_(N-2) u^N satisfies delta(u) + (1 + u) delta(-u/(1 + u)) = 0 modulo u^(NMAX+1),
which is the law linearised at D = 1 + u. Degrees 2 to 8 are proved in Lean (H61Coefficients.lean); the higher degrees
printed here are an exact computation, not a proof of a general statement.

  python3 involution_tower.py [NMAX]      (default 18)
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from fractions import Fraction as F

Poly = dict


def padd(a: Poly, b: Poly, s: F = F(1)) -> Poly:
    r = defaultdict(F, a)
    for m, c in b.items():
        r[m] += s * c
    return {m: c for m, c in r.items() if c}


def pmul(a: Poly, b: Poly) -> Poly:
    r: dict = defaultdict(F)
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            r[tuple(i + j for i, j in zip(m1, m2))] += c1 * c2
    return {m: c for m, c in r.items() if c}


def show(p: Poly, names: list[str]) -> str:
    if not p:
        return "0"
    out = []
    for m, c in sorted(p.items()):
        mon = " ".join(names[i] if e == 1 else f"{names[i]}^{e}" for i, e in enumerate(m) if e)
        a = abs(c)
        body = (str(a) if a != 1 or not mon else "") + (" " if a != 1 and mon else "") + mon
        out.append(("- " if c < 0 else "+ ") + body)
    s = " ".join(out)
    return s[2:] if s.startswith("+ ") else "-" + s[2:]


def genocchi(nmax: int) -> dict[int, int]:
    """G_n for even n <= nmax, from G_n = 2 (1 - 2^n) B_n and the usual recurrence for the Bernoulli numbers."""
    from math import comb
    b = [F(1)]
    for m in range(1, nmax + 1):
        b.append(-sum(comb(m + 1, k) * b[k] for k in range(m)) / (m + 1))
    out = {}
    for n in range(2, nmax + 1, 2):
        g = 2 * (1 - 2 ** n) * b[n]
        assert g.denominator == 1
        out[n] = int(g)
    return out


def linearised_law(gen: dict[int, int], nmax: int) -> bool:
    """delta(u) + (1 + u) delta(-u/(1 + u)) = 0 modulo u^(nmax+1), delta = u^3 + sum G_(N-2) u^N over even N >= 4."""
    delta = [0] * (nmax + 1)
    delta[3] = 1
    for n in range(4, nmax + 1, 2):
        delta[n] = gen[n - 2]
    # v = -u/(1+u) = sum_(k>=1) (-1)^k u^k, truncated
    v = [0] + [(-1) ** k for k in range(1, nmax + 1)]

    def mul(a: list[int], b: list[int]) -> list[int]:
        r = [0] * (nmax + 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b[: nmax + 1 - i]):
                    r[i + j] += x * y
        return r

    comp = [0] * (nmax + 1)
    power = [1] + [0] * nmax
    for k in range(1, nmax + 1):
        power = mul(power, v)
        if delta[k]:
            comp = [c + delta[k] * x for c, x in zip(comp, power)]
    shifted = [comp[i] + (comp[i - 1] if i else 0) for i in range(nmax + 1)]
    return all(delta[i] + shifted[i] == 0 for i in range(nmax + 1))


def main() -> int:
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    odd = list(range(1, nmax, 2))
    names = [f"d{k}" for k in odd]
    nv = len(odd)
    one: Poly = {tuple([0] * nv): F(1)}

    def var(k: int) -> Poly:
        m = [0] * nv
        m[odd.index(k)] = 1
        return {tuple(m): F(1)}

    even: dict[int, Poly] = {}
    gen = genocchi(nmax)
    report = {}
    ok = True
    for n in range(2, nmax + 1, 2):
        # coefficients of D modulo u^(n+1), with d_n = 0 for the moment
        co = {0: one}
        for k in range(1, n + 1):
            co[k] = var(k) if k % 2 else even.get(k, {})
        pw = {1: co}
        for kk in range(2, n + 2):
            pw[kk] = {m: {} for m in range(n + 1)}
            for m in range(n + 1):
                acc: Poly = {}
                for i in range(m + 1):
                    acc = padd(acc, pmul(pw[kk - 1][i], co[m - i]))
                pw[kk][m] = acc
        low = {}
        for m in range(n + 1):
            acc = padd(pw[n + 1][m], pw[n][m], F(-1))
            for k in range(1, m + 1):
                acc = padd(acc, pmul(co[k], pw[n + 1 - k][m - k]), F((-1) ** k))
            low[m] = acc
        lower_vanish = all(not low[m] for m in range(n))
        # with d_n restored the coefficient of u^n gains exactly 2 d_n (checked in Lean for n <= 8)
        e_n = {m: -c / 2 for m, c in low[n].items()}
        integral = all(c.denominator == 1 for c in e_n.values())
        d1_index = odd.index(1)
        no_pure_d1 = all(any(e for i, e in enumerate(m) if i != d1_index) for m in e_n)
        even[n] = e_n
        lin_top = None
        lin_d3 = None
        if n >= 4:
            m_top = [0] * nv
            m_top[odd.index(1)] += 1
            m_top[odd.index(n - 1)] += 1
            lin_top = e_n.get(tuple(m_top), F(0)) == -(n // 2 - 1)
            m_d3 = [0] * nv
            m_d3[odd.index(1)] += n - 3
            m_d3[odd.index(3)] += 1
            lin_d3 = e_n.get(tuple(m_d3), F(0)) == gen[n - 2]
        ok = ok and lower_vanish and integral and (no_pure_d1 or not e_n) and lin_top is not False and lin_d3 is not False
        report[n] = {"E": show(e_n, names), "monomials": len(e_n), "lower coefficients vanish": lower_vanish,
                     "integer coefficients": integral, "no pure power of d1": no_pure_d1 or not e_n,
                     "coefficient of d1 d(N-1) is -(N/2-1)": lin_top, "coefficient of d1^(N-3) d3 is G(N-2)": lin_d3,
                     "largest |coefficient|": str(max((abs(c) for c in e_n.values()), default=F(0)))}
        print(f"d{n} = {show(e_n, names)}")
    lin = linearised_law(gen, nmax)
    ok = ok and lin
    print(json.dumps({"ok": ok, "nmax": nmax, "Genocchi numbers G_2..": [gen[k] for k in sorted(gen)],
                      "linearised law holds modulo u^(nmax+1)": lin, "detail": {str(k): {a: b for a, b in v.items() if a != "E"} for k, v in report.items()}}))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
