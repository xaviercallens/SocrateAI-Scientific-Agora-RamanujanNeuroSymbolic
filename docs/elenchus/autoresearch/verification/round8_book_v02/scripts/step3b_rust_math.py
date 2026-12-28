#!/usr/bin/env python3
"""Step 3b: Independent exact verification of the mathematical examples in dualscale/rust/elenchus_checks/README.md."""
from __future__ import annotations

from pathlib import Path


def main() -> None:
    # 1. H83 (b): alternating theta series of Z^6 up to n = 200 vs Jacobi's signed divisor formula
    N = 200
    t1 = [0] * (N + 1)
    t1[0] = 1
    k = 1
    while k * k <= N:
        t1[k * k] = 2 * ((-1) ** k)
        k += 1
    t6 = [1] + [0] * N
    for _ in range(6):
        nxt = [0] * (N + 1)
        for i, ai in enumerate(t6):
            if ai == 0:
                continue
            for j in range(N + 1 - i):
                if t1[j]:
                    nxt[i + j] += ai * t1[j]
        t6 = nxt
    assert t6[1:7] == [-12, 60, -160, 252, -312, 544], f"H83(b) first 6: {t6[1:7]}"

    def chi4(m: int) -> int:
        return 1 if m % 4 == 1 else (-1 if m % 4 == 3 else 0)

    def sig_left(m: int) -> int:
        return sum(chi4(m // d) * d * d for d in range(1, m + 1) if m % d == 0)

    def sig_right(m: int) -> int:
        return sum(chi4(d) * d * d for d in range(1, m + 1) if m % d == 0)

    for n in range(1, N + 1):
        jac = -16 * sig_left(n) + 4 * sig_right(n)
        if n % 2 == 0:
            jac += 128 * sig_left(n // 2) - 8 * sig_right(n // 2)
        assert t6[n] == jac, f"H83(b) mismatch at n={n}: {t6[n]} != {jac}"

    # 2. H107, H108, H109, H76 exact DP up to M = 5000
    M = 5000
    def dp_min_squares(form_fn, bound: int) -> tuple[list[int], list[int]]:
        vals = set()
        lim = int(bound ** 0.25) + 4
        for a in range(-lim, lim + 1):
            for b in range(-lim, lim + 1):
                v = form_fn(a, b)
                if v > 0 and v * v <= bound:
                    vals.add(v * v)
        elems = sorted(vals)
        g = [0] + [999] * bound
        for n in range(1, bound + 1):
            best = 999
            for e in elems:
                if e > n:
                    break
                if g[n - e] + 1 < best:
                    best = g[n - e] + 1
            g[n] = best
        return elems, g

    # H107: Z[i], a^2 + b^2
    e107, g107 = dp_min_squares(lambda a, b: a * a + b * b, M)
    assert e107[:8] == [1, 4, 16, 25, 64, 81, 100, 169]
    assert [n for n in range(1, M + 1) if g107[n] == 6] == [15, 39, 60, 63, 78, 159, 240]
    assert max(g107[1:]) == 6

    # H108: Z[sqrt(-2)], a^2 + 2 b^2
    e108, g108 = dp_min_squares(lambda a, b: a * a + 2 * b * b, M)
    assert e108[:8] == [1, 4, 9, 16, 36, 64, 81, 121]
    assert g108[71] == 5 and g108[71 * 4] == 4 and g108[71 * 16] == 4
    assert max(g108[1:]) == 5

    # H109: O_{Q(sqrt(-7))}, a^2 + a b + 2 b^2
    e109, g109 = dp_min_squares(lambda a, b: a * a + a * b + 2 * b * b, M)
    assert e109[:8] == [1, 4, 16, 49, 64, 81, 121, 196]
    assert [n for n in range(1, M + 1) if g109[n] == 8] == [47]
    assert [n for n in range(1, M + 1) if g109[n] == 7] == [31, 43, 46, 79]
    assert max(g109[1:]) == 8

    # H76: Loeschian, a^2 + a b + b^2
    e76, g76 = dp_min_squares(lambda a, b: a * a + a * b + b * b, M)
    assert [n for n in range(1, M + 1) if g76[n] > 8] == [137]
    assert g76[137] == 9 and g76[2192] == 8 and g76[121] == 8
    for n in range(1, M + 1):
        m = n
        while m % 16 == 0:
            m //= 16
        in_fam = (m % 16 == 8) or (m in (121, 137))
        assert (g76[n] >= 8) == in_fam, f"H76 mismatch at n={n}"

    print("Step 3b ALL Rust mathematical checks (H83b, H107, H108, H109, H76) PASSED!")


if __name__ == "__main__":
    main()
