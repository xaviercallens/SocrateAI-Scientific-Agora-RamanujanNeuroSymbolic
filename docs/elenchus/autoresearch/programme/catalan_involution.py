#!/usr/bin/env python3
"""A law-satisfying series with d3 != 0, used to kill a mutant of the tower of H61 (PRINCIPLES.md, E3).

The relation u + v + u^2 v^2 = 0 is symmetric in u and v, and has one power-series solution
v = phi(u) = -u + O(u^2). Applying the relation twice shows that phi is an involution. Explicitly
phi(u) = -u C(u^3), with C(t) = sum of the Catalan numbers t^n, and D(u) = -u / phi(u) = 1 / C(u^3).
So d1 = 0 and d3 = -1: the tower of H61 then says d6 = -d3^2 = -1, while the mutant that drops the term
d3^2 says d6 = 0.

Exact integer arithmetic on series truncated at u^N. Prints one JSON line; exits 1 if a check fails.
Controls that must fail: the law for D = 1 - u^3 (a truncation of the same D), and the mutant.
"""

from __future__ import annotations

import json
import sys
from math import comb

N = 30  # series are computed modulo u^N


def mul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * N
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[: N - i]):
                out[i + j] += x * y
    return out


def inverse(a: list[int]) -> list[int]:
    """1 / a for a series with constant term 1."""
    if a[0] != 1:
        raise ValueError("constant term must be 1")
    out = [0] * N
    out[0] = 1
    for n in range(1, N):
        out[n] = -sum(a[k] * out[n - k] for k in range(1, n + 1))
    return out


def compose(f: list[int], g: list[int]) -> list[int]:
    """f(g(u)) for g with zero constant term (Horner)."""
    if g[0] != 0:
        raise ValueError("g must have zero constant term")
    out = [0] * N
    for coeff in reversed(f):
        out = mul(out, g)
        out[0] += coeff
    return out


def catalan(n: int) -> int:
    return comb(2 * n, n) // (n + 1)


def main() -> int:
    u = [0] * N
    u[1] = 1
    c_u3 = [0] * N  # C(u^3)
    for n in range(0, (N - 1) // 3 + 1):
        c_u3[3 * n] = catalan(n)
    phi = [-x for x in mul(u, c_u3)]
    d = inverse(c_u3)

    relation = [a + b for a, b in zip(u, phi)]
    relation = [a + b for a, b in zip(relation, mul(mul(u, u), mul(phi, phi)))]
    checks = {
        "u + phi + u^2 phi^2 = 0": all(x == 0 for x in relation),
        "phi(phi(u)) = u": compose(phi, phi) == u,
        "D * phi = -u": mul(d, phi) == [-x for x in u],
        "law D(u) D(phi(u)) = 1": mul(d, compose(d, phi)) == [1] + [0] * (N - 1),
    }
    d1, d2, d3, d4, d5, d6, d7, d8 = d[1:9]
    tower = {
        "d2 = 0": d2 == 0,
        "d4 = -d1 d3": d4 == -d1 * d3,
        "d6 = -d3^2 - 2 d1 d5 + d1^3 d3": d6 == -d3 ** 2 - 2 * d1 * d5 + d1 ** 3 * d3,
        "d8 = -3 d3 d5 - 3 d1 d7 + 6 d1^2 d3^2 + 5 d1^3 d5 - 3 d1^5 d3":
            d8 == -3 * d3 * d5 - 3 * d1 * d7 + 6 * d1 ** 2 * d3 ** 2 + 5 * d1 ** 3 * d5 - 3 * d1 ** 5 * d3,
    }
    truncated = [0] * N
    truncated[0], truncated[3] = 1, -1
    phi_trunc = [-x for x in mul(u, inverse(truncated))]
    controls = {
        "mutant d6 = -2 d1 d5 + d1^3 d3 (term d3^2 dropped)": d6 == -2 * d1 * d5 + d1 ** 3 * d3,
        "law for D = 1 - u^3": mul(truncated, compose(truncated, phi_trunc)) == [1] + [0] * (N - 1),
    }
    ok = all(checks.values()) and all(tower.values()) and not any(controls.values())
    print(json.dumps({
        "modulo": f"u^{N}",
        "D_coefficients": d[:16],
        "checks": checks,
        "tower": tower,
        "controls_that_must_fail": {k: ("fails" if not v else "HOLDS") for k, v in controls.items()},
        "ok": ok,
    }))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
