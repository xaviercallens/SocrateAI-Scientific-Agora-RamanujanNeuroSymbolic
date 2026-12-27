#!/usr/bin/env python3
"""Exact check of what `dualscale/paper/v2_position_paper.tex` says about its 'Deep Burn Candidate',
e = (24, 23, -14, -24, ..., -24): the product  prod_{d=1..12} prod_{m>=1} (1 - q^(dm))^(e_d) = sum a(n) q^n.

Integers only. Route: n a(n) = sum_{k=1..n} c(k) a(n-k) with c(k) = -sum_{d | k, d <= 12} e_d d sigma(k/d)
(logarithmic derivative), which is not the route of docs/elenchus/autoresearch/experiments/h97.py (products of
truncated series). Exit 0 only if every line below holds; `--self-test` checks that the checker can fail.

Epistemic status: tier B on the finite range n <= 3000 (exact, reproducible). Nothing is proved for larger n, and
no physical statement is tested."""
from __future__ import annotations

import sys
from fractions import Fraction

DEEP_BURN: tuple[int, ...] = (24, 23, -14) + (-24,) * 9
N_MAX: int = 3000


def coefficients(exponents: tuple[int, ...], n_max: int) -> list[int]:
    sigma = [0] * (n_max + 1)
    for d in range(1, n_max + 1):
        for m in range(d, n_max + 1, d):
            sigma[m] += d
    c = [0] * (n_max + 1)
    for k in range(1, n_max + 1):
        c[k] = -sum(e * d * sigma[k // d] for d, e in enumerate(exponents, 1) if k % d == 0)
    a = [1] + [0] * n_max
    for n in range(1, n_max + 1):
        total = sum(c[k] * a[n - k] for k in range(1, n + 1))
        if total % n:
            raise ArithmeticError(f"recurrence not integral at n = {n}")
        a[n] = total // n
    return a


def sign(x: int) -> int:
    return (x > 0) - (x < 0)


def facts(exponents: tuple[int, ...], n_max: int) -> dict[str, object]:
    a = coefficients(exponents, n_max)
    rule_from = min(n for n in range(n_max + 1)
                    if all(sign(a[m]) == (1 if m % 3 == 0 else -1) for m in range(n, n_max + 1)))
    return {
        "first_coefficients": a[:7],
        "negative_count": sum(1 for x in a if x < 0),
        "zero_count": sum(1 for x in a if x == 0),
        "sign_rule_mod_3_from": rule_from,
        "c_eff": sum(Fraction(e, d) for d, e in enumerate(exponents, 1)),
        "exponent_sum": sum(exponents),
        "E0": Fraction(-sum(d * e for d, e in enumerate(exponents, 1)), 24),
    }


EXPECTED: dict[str, object] = {
    "first_coefficients": [1, -24, 229, -906, -1048, 24942, -78956],
    "negative_count": 1926,
    "zero_count": 0,
    "sign_rule_mod_3_from": 236,
    "c_eff": Fraction(823, 2310),
    "exponent_sum": -183,
    "E0": Fraction(425, 6),
}


def run(exponents: tuple[int, ...]) -> int:
    got = facts(exponents, N_MAX)
    bad = 0
    for key, want in EXPECTED.items():
        ok = got[key] == want
        bad += 0 if ok else 1
        print(f"{'ok   ' if ok else 'WRONG'} {key}: {got[key]} (expected {want})")
    # positive control of the recurrence: 1/prod(1 - q^m) gives the partition numbers
    p = coefficients((-1,), 200)
    ok = p[100] == 190569292 and p[200] == 3972999029388
    bad += 0 if ok else 1
    print(f"{'ok   ' if ok else 'WRONG'} control: partition numbers p(100), p(200) = {p[100]}, {p[200]}")
    print("consequence: c_eff > 0 and the product has negative coefficients, so c_eff > 0 does not give "
          "non-negative multiplicities" if bad == 0 else "CHECK FAILED")
    return 0 if bad == 0 else 1


def self_test() -> int:
    """Each altered input must make the check fail."""
    cases = {"e_3 = -13 instead of -14": (24, 23, -13) + (-24,) * 9,
             "e_1 = 23 instead of 24": (23, 23, -14) + (-24,) * 9,
             "all exponents negative (a true partition-like product)": (-1,) * 12}
    missed = 0
    for name, exps in cases.items():
        got = facts(exps, 600)
        same = all(got[k] == EXPECTED[k] for k in ("first_coefficients", "c_eff", "exponent_sum", "E0"))
        print(f"{'MISSED' if same else 'caught'}: {name}")
        missed += 1 if same else 0
    neg = facts((-1,) * 12, 600)["negative_count"]
    print(f"{'caught' if neg == 0 else 'MISSED'}: the all-negative-exponent product has {neg} negative coefficients")
    return 0 if missed == 0 and neg == 0 else 1


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else run(DEEP_BURN))
