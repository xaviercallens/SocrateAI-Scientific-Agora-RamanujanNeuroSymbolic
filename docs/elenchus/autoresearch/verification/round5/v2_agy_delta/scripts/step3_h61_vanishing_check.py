#!/usr/bin/env python3
"""Independent exact verification of the Laurent-series and vanishing claims in deep/H61.md (Step 3).

Uses Python integer arithmetic only (no producer imports, no floating point):
1. Represents truncated Laurent series in Z((x)) / x^PREC as dict[int, int] mapping exponent -> coeff,
   retaining all negative exponents exactly.
2. Verifies for m in {0, 1, 2, 3, 4, 5, 8} (i = -m) that:
   - the k-th summand (-1)^k * a_k * x^(-m*k) of S(x^(-m)) has strictly negative x-order for
     PRECISELY 1 <= k <= 2*m (empty set when m = 0);
   - S(x^i) = (1 - x^i) * S(x^(i+1)) in Z((x)) / x^PREC for all -8 <= i <= 4;
   - S(x^(-m)) == 0 identically in Z((x)) / x^PREC (every negative-power and nonnegative-power
     coefficient below PREC cancels to 0);
   - S(x^(-m)) == (x^(-m); x)_(m+1) * S(x) == 0 in Z((x)) / x^PREC.
3. Verifies for 24 explicit pairs (n, j) with n >= 1 (14 pairs with n + j + 1 <= 0, 10 pairs with
   n + j + 1 > 0) in A / x^PREC (PREC = 150) that:
   - every summand (-1)^k * x^(e(j, k) + n*k) / (x; x)_k has nonnegative x-exponent e(j, k) + n*k >= 0;
   - sum_{k >= 0} (-1)^k * x^(e(j, k) + n*k) / (x; x)_k == 0 mod x^150 iff n + j + 1 <= 0;
   - when n + j + 1 > 0, the sum equals x^(j*(j+1)) * (x^(n+j+1); x)_inf != 0 mod x^150, with
     leading exponent j*(j+1) and leading coefficient 1.

Exits non-zero (1) if any check fails.
"""
from __future__ import annotations

import sys
import time

PREC = 150
Laurent = dict[int, int]


def clean_laurent(s: Laurent, prec: int = PREC) -> Laurent:
    return {e: c for e, c in s.items() if e < prec and c != 0}


def laurent_add(a: Laurent, b: Laurent, sign: int = 1, prec: int = PREC) -> Laurent:
    out = dict(a)
    for e, c in b.items():
        if e < prec:
            nv = out.get(e, 0) + sign * c
            if nv == 0:
                out.pop(e, None)
            else:
                out[e] = nv
    return out


def laurent_mul(a: Laurent, b: Laurent, prec: int = PREC) -> Laurent:
    if not a or not b:
        return {}
    min_a = min(a)
    min_b = min(b)
    out: Laurent = {}
    for ea, ca in a.items():
        if ea + min_b >= prec:
            continue
        for eb, cb in b.items():
            e = ea + eb
            if e < prec:
                nv = out.get(e, 0) + ca * cb
                if nv == 0:
                    out.pop(e, None)
                else:
                    out[e] = nv
    return out


def laurent_shift(a: Laurent, shift: int, scale: int = 1, prec: int = PREC) -> Laurent:
    if scale == 0:
        return {}
    return {e + shift: scale * c for e, c in a.items() if e + shift < prec and scale * c != 0}


def compute_inv_qpochhammer_table(max_k: int, rel_prec: int) -> list[list[int]]:
    """Return table[k][d] = [x^d] (1 / (x; x)_k) for 0 <= k <= max_k, 0 <= d < rel_prec."""
    table: list[list[int]] = []
    cur = [0] * rel_prec
    cur[0] = 1
    table.append(list(cur))
    for k in range(1, max_k + 1):
        # Divide by (1 - x^k) in Z[[x]] / x^rel_prec: new[d] = old[d] + new[d - k]
        nxt = list(cur)
        for d in range(k, rel_prec):
            nxt[d] += nxt[d - k]
        cur = nxt
        table.append(list(cur))
    return table


def e_exp(j: int, k: int) -> int:
    assert (k * (k - 1)) % 2 == 0
    return j * (j + 1) + k * (j + 1) + (k * (k - 1)) // 2


def compute_S_laurent(i: int, inv_qpoch: list[list[int]], prec: int = PREC) -> tuple[Laurent, list[int]]:
    """Compute S(x^i) = sum_{k>=0} (-1)^k * a_k * x^(i*k) in Z((x)) / x^prec, and list k with negative min-exponent."""
    total: Laurent = {}
    neg_ks: list[int] = []
    k = 0
    while True:
        lead_exp = (k * (k - 1)) // 2 + i * k
        if lead_exp < 0:
            neg_ks.append(k)
        # Once k > max(0, -2*i + 2) and lead_exp >= prec, all subsequent terms have lead_exp >= prec
        if k > max(0, -2 * i + 2) and lead_exp >= prec:
            break
        if k >= len(inv_qpoch):
            raise RuntimeError(f"k={k} exceeded precomputed inv_qpoch length {len(inv_qpoch)}")
        rel_need = prec - lead_exp
        coeffs = inv_qpoch[k]
        if rel_need > len(coeffs):
            raise RuntimeError(f"rel_need={rel_need} exceeded precomputed rel_prec {len(coeffs)}")
        sign = -1 if (k % 2 == 1) else 1
        term = {lead_exp + d: sign * coeffs[d] for d in range(max(0, rel_need)) if coeffs[d] != 0}
        total = laurent_add(total, term, prec=prec)
        k += 1
    return total, neg_ks


def compute_qpochhammer_inf(start_pow: int, prec: int = PREC) -> Laurent:
    """Compute (x^start_pow; x)_inf in Z[[x]] / x^prec for start_pow >= 1."""
    assert start_pow >= 1
    prod: Laurent = {0: 1}
    r = start_pow
    while r < prec:
        factor = {0: 1, r: -1}
        prod = laurent_mul(prod, factor, prec=prec)
        r += 1
    return prod


def main() -> int:
    t0 = time.monotonic()
    failures: list[str] = []

    # Max negative shift occurs at i = -8 -> min lead_exp = -36, so rel_prec = PREC + 60 = 210 suffices;
    # max k needed for lead_exp >= 150 at i = -8 is k ~ 30, precompute max_k = 60, rel_prec = 240.
    inv_qpoch = compute_inv_qpochhammer_table(max_k=60, rel_prec=PREC + 90)

    print(f"=== Step 3A: Direct Laurent-ring checks in Z((x)) / x^{PREC} ===")
    s_cache: dict[int, Laurent] = {}
    for i in range(-8, 6):
        s_val, neg_ks = compute_S_laurent(i, inv_qpoch, prec=PREC)
        s_cache[i] = s_val
        if i <= 0:
            m = -i
            expected_neg = list(range(1, 2 * m + 1))
            if neg_ks != expected_neg:
                failures.append(f"i={i} (m={m}): negative-order k={neg_ks}, expected {expected_neg}")
            if s_val != {}:
                failures.append(f"i={i} (m={m}): S(x^{i}) != 0 in Z((x))/x^{PREC}: {list(s_val.items())[:5]}")
        else:
            expected_euler = compute_qpochhammer_inf(i, prec=PREC)
            if s_val != expected_euler:
                failures.append(f"i={i}: S(x^{i}) != (x^{i}; x)_inf in Z[[x]]/x^{PREC}")

    # Check S(x^i) = (1 - x^i) * S(x^(i+1)) in Z((x)) / x^(PREC - 10) for -8 <= i <= 4
    check_prec = PREC - 10
    for i in range(-8, 5):
        factor: Laurent = {} if i == 0 else {0: 1, i: -1}
        rhs = laurent_mul(factor, s_cache[i + 1], prec=check_prec)
        lhs = clean_laurent(s_cache[i], prec=check_prec)
        if lhs != rhs:
            failures.append(f"Recurrence S(x^{i}) = (1 - x^{i}) S(x^{i+1}) failed at i={i}")

    for m in (0, 1, 2, 3, 4, 5, 8):
        _, neg_ks = compute_S_laurent(-m, inv_qpoch, prec=PREC)
        min_exp = min(((k * (k - 1)) // 2 - m * k for k in range(2 * m + 2)))
        print(
            f"  m={m} (i={-m:2d}): S(x^{-m}) == 0 mod x^{PREC} [OK]; "
            f"negative-order k indices = {neg_ks} (count={len(neg_ks)}, min_exp={min_exp})"
        )

    print(f"\n=== Step 3B: 24 pairs (n, j) in A = Z[[x]] / x^{PREC} ===")
    pairs: list[tuple[int, int]] = [
        # 14 pairs with n + j + 1 <= 0 (m = -(n + j + 1) >= 0)
        (1, -2),   # n+j+1 = 0  (m = 0)
        (1, -3),   # n+j+1 = -1 (m = 1)
        (1, -4),   # n+j+1 = -2 (m = 2)
        (1, -6),   # n+j+1 = -4 (m = 4)
        (2, -3),   # n+j+1 = 0  (m = 0)
        (2, -4),   # n+j+1 = -1 (m = 1)
        (2, -5),   # n+j+1 = -2 (m = 2)
        (2, -8),   # n+j+1 = -5 (m = 5)
        (3, -4),   # n+j+1 = 0  (m = 0)
        (3, -5),   # n+j+1 = -1 (m = 1)
        (3, -7),   # n+j+1 = -3 (m = 3)
        (4, -5),   # n+j+1 = 0  (m = 0)
        (4, -8),   # n+j+1 = -3 (m = 3)
        (5, -14),  # n+j+1 = -8 (m = 8)
        # 10 pairs with n + j + 1 > 0 (must NOT vanish; must equal x^(j(j+1)) * (x^(n+j+1); x)_inf)
        (1, -1),   # n+j+1 = 1, j(j+1) = 0
        (1, 0),    # n+j+1 = 2, j(j+1) = 0
        (1, 1),    # n+j+1 = 3, j(j+1) = 2
        (1, 3),    # n+j+1 = 5, j(j+1) = 12
        (2, -2),   # n+j+1 = 1, j(j+1) = 2
        (2, -1),   # n+j+1 = 2, j(j+1) = 0
        (2, 0),    # n+j+1 = 3, j(j+1) = 0
        (2, 2),    # n+j+1 = 5, j(j+1) = 6
        (3, -3),   # n+j+1 = 1, j(j+1) = 6
        (4, -2),   # n+j+1 = 3, j(j+1) = 2
    ]

    for n, j in pairs:
        assert n >= 1
        s_param = n + j + 1
        total_A: Laurent = {}
        k = 0
        while True:
            exp_A = e_exp(j, k) + n * k
            if exp_A < 0:
                failures.append(f"(n={n}, j={j}, k={k}): negative exponent e(j,k)+nk = {exp_A}")
            if k > max(0, -2 * s_param + 2) and exp_A >= PREC:
                break
            coeffs = inv_qpoch[k]
            rel_need = PREC - exp_A
            sign = -1 if (k % 2 == 1) else 1
            term = {exp_A + d: sign * coeffs[d] for d in range(max(0, rel_need)) if coeffs[d] != 0}
            total_A = laurent_add(total_A, term, prec=PREC)
            k += 1

        if s_param <= 0:
            ok = total_A == {}
            if not ok:
                failures.append(f"(n={n}, j={j}, n+j+1={s_param}): expected 0 mod x^{PREC}, got {list(total_A.items())[:5]}")
            print(f"  (n={n:2d}, j={j:3d}) | n+j+1={s_param:3d} <= 0 | terms summed={k:2d} | vanishes mod x^{PREC}: {ok}")
        else:
            expected_prod = laurent_shift(compute_qpochhammer_inf(s_param, prec=PREC), j * (j + 1), prec=PREC)
            nonzero = total_A != {}
            matches_euler = total_A == expected_prod
            lead_e = min(total_A) if total_A else None
            lead_c = total_A[lead_e] if lead_e is not None else None
            if not nonzero or not matches_euler or lead_e != j * (j + 1) or lead_c != 1:
                failures.append(
                    f"(n={n}, j={j}, n+j+1={s_param}): nonzero={nonzero}, matches_euler={matches_euler}, lead=({lead_e},{lead_c})"
                )
            print(
                f"  (n={n:2d}, j={j:3d}) | n+j+1={s_param:3d} >  0 | terms summed={k:2d} | "
                f"NON-ZERO (lead={lead_c}*x^{lead_e}), matches x^{j*(j+1)}*(x^{s_param};x)_inf: {matches_euler}"
            )

    dt = time.monotonic() - t0
    print(f"\nCompleted in {dt:.3f}s; failures={len(failures)}")
    if failures:
        for f in failures:
            print(f"  FAIL: {f}")
        return 1
    print("ALL STEP 3 EXACT LAURENT & POWER-SERIES CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
