#!/usr/bin/env python3
"""H56 (round 4): tau(n) = n^2*sigma_1(n) (mod 36) for all n >= 1, and the exact identity

  Delta = P^3*th^2(A) + 36*P^2*(th A)^2 + 13824*(th A)^3 + 432*P*(th A)*(th^2 A) - 432*(th^2 A)^2,

with A = sum sigma_1(n) q^n, P = 1 - 24*A, th = q d/dq.

Exact integer arithmetic only. One process, one JSON line on stdout.

tau is computed four ways:
  (A) Jacobi: prod(1-q^k)^3 = sum_{k>=0} (-1)^k (2k+1) q^(k(k+1)/2), raised to the 8th power (n <= N_MAX);
  (B) recurrence (n-1)*tau(n) = -24*sum_{k=1}^{n-1} sigma_1(k)*tau(n-k) (n <= N_REC);
  (C) the literal product q*prod(1-q^k)^24, one factor at a time (n <= N_LIT);
  (D) (E4^3 - E6^2)/1728 (n <= N_MAX).
Long products use Kronecker substitution (exact); it is compared with schoolbook multiplication to q^N_SCHOOL.

Convention for the output: "controls_failed" counts the perturbed statements that are FALSE, as required;
the wanted outcome is controls_failed == controls_total.
"""
from __future__ import annotations

import json
import time
from fractions import Fraction
from math import gcd, isqrt

N_MAX: int = 20000
N_REC: int = 3000
N_LIT: int = 1200
N_SCHOOL: int = 400


def sigma_table(k: int, n_max: int) -> list[int]:
    """sigma_k(n) for 0 <= n <= n_max (entry 0 is 0)."""
    table: list[int] = [0] * (n_max + 1)
    for d in range(1, n_max + 1):
        dk: int = d ** k
        for m in range(d, n_max + 1, d):
            table[m] += dk
    return table


def pack(coeffs: list[int], width: int) -> int:
    """sum coeffs[i] * 2^(8*width*i) for signed coefficients with |c| < 2^(8*width)."""
    pos = bytearray()
    neg = bytearray()
    zero: bytes = bytes(width)
    for c in coeffs:
        if c >= 0:
            pos += c.to_bytes(width, "little")
            neg += zero
        else:
            pos += zero
            neg += (-c).to_bytes(width, "little")
    return int.from_bytes(pos, "little") - int.from_bytes(neg, "little")


def unpack(value: int, width: int, count: int) -> list[int]:
    """Inverse of pack for signed digits with |digit| < 2^(8*width-1); raises OverflowError otherwise."""
    half: int = 1 << (8 * width - 1)
    offset: int = int.from_bytes(half.to_bytes(width, "little") * count, "little")
    raw: bytes = (value + offset).to_bytes(width * count, "little")
    return [int.from_bytes(raw[i * width:(i + 1) * width], "little") - half for i in range(count)]


def kron_mul(a: list[int], b: list[int], n: int) -> list[int]:
    """Exact product of two integer power series, truncated to n coefficients (Kronecker substitution)."""
    a = a[:n]
    b = b[:n]
    ma: int = max(abs(c) for c in a)
    mb: int = max(abs(c) for c in b)
    if ma == 0 or mb == 0:
        return [0] * n
    bound: int = ma * mb * min(len(a), len(b))
    width: int = (bound.bit_length() + 2 + 7) // 8
    prod: int = pack(a, width) * pack(b, width)
    full: list[int] = unpack(prod, width, len(a) + len(b) - 1)
    out: list[int] = full[:n]
    if len(out) < n:
        out += [0] * (n - len(out))
    return out


def school_mul(a: list[int], b: list[int], n: int) -> list[int]:
    """Schoolbook product truncated to n coefficients (independent of kron_mul)."""
    out: list[int] = [0] * n
    for i, ai in enumerate(a[:n]):
        if ai == 0:
            continue
        for j, bj in enumerate(b[:n - i]):
            if bj:
                out[i + j] += ai * bj
    return out


def eta_cubed(n: int) -> list[int]:
    """First n coefficients of prod(1-q^k)^3 by Jacobi's identity."""
    out: list[int] = [0] * n
    k: int = 0
    while k * (k + 1) // 2 < n:
        out[k * (k + 1) // 2] = (2 * k + 1) * (-1 if k % 2 else 1)
        k += 1
    return out


def tau_jacobi(n_max: int) -> list[int]:
    """tau(0..n_max) from (prod(1-q^k)^3)^8, Kronecker multiplication."""
    c: list[int] = eta_cubed(n_max)
    c2: list[int] = kron_mul(c, c, n_max)
    c4: list[int] = kron_mul(c2, c2, n_max)
    c8: list[int] = kron_mul(c4, c4, n_max)
    return [0] + c8


def tau_recurrence(n_max: int, sig1: list[int]) -> tuple[list[int], bool]:
    """tau(0..n_max) from (n-1)*tau(n) = -24*sum sigma_1(k)*tau(n-k); second value: all divisions exact."""
    tau: list[int] = [0] * (n_max + 1)
    tau[1] = 1
    exact: bool = True
    for n in range(2, n_max + 1):
        s: int = 0
        for k in range(1, n):
            s += sig1[k] * tau[n - k]
        q, r = divmod(-24 * s, n - 1)
        if r != 0:
            exact = False
        tau[n] = q
    return tau, exact


def tau_literal(n_max: int) -> list[int]:
    """tau(0..n_max) from the literal product q*prod_{k<n_max}(1-q^k)^24, one factor at a time."""
    poly: list[int] = [0] * n_max
    poly[0] = 1
    for k in range(1, n_max):
        for _ in range(24):
            for i in range(n_max - 1, k - 1, -1):
                poly[i] -= poly[i - k]
    return [0] + poly


def tau_eisenstein(n_max: int, sig3: list[int], sig5: list[int]) -> tuple[list[int], bool]:
    """tau(0..n_max) from (E4^3 - E6^2)/1728; second value: all divisions by 1728 exact."""
    n: int = n_max + 1
    e4: list[int] = [1] + [240 * sig3[i] for i in range(1, n)]
    e6: list[int] = [1] + [-504 * sig5[i] for i in range(1, n)]
    e4_3: list[int] = kron_mul(kron_mul(e4, e4, n), e4, n)
    e6_2: list[int] = kron_mul(e6, e6, n)
    exact: bool = True
    tau: list[int] = []
    for i in range(n):
        q, r = divmod(e4_3[i] - e6_2[i], 1728)
        if r != 0:
            exact = False
        tau.append(q)
    return tau, exact


def identity_terms(sig1: list[int], n: int, use_kron: bool) -> list[list[int]]:
    """The five series T1..T5 = P^3 th^2A, P^2 (thA)^2, (thA)^3, P thA th^2A, (th^2A)^2, n coefficients each."""
    p: list[int] = [1] + [-24 * sig1[i] for i in range(1, n)]
    ta: list[int] = [i * sig1[i] for i in range(n)]
    t2a: list[int] = [i * i * sig1[i] for i in range(n)]
    if use_kron:
        p2 = kron_mul(p, p, n)
        p3 = kron_mul(p2, p, n)
        ta2 = kron_mul(ta, ta, n)
        t1 = kron_mul(p3, t2a, n)
        t2 = kron_mul(p2, ta2, n)
        t3 = kron_mul(ta2, ta, n)
        t4 = kron_mul(kron_mul(p, ta, n), t2a, n)
        t5 = kron_mul(t2a, t2a, n)
    else:
        p2 = school_mul(p, p, n)
        p3 = school_mul(p2, p, n)
        ta2 = school_mul(ta, ta, n)
        t1 = school_mul(p3, t2a, n)
        t2 = school_mul(p2, ta2, n)
        t3 = school_mul(ta2, ta, n)
        t4 = school_mul(school_mul(p, ta, n), t2a, n)
        t5 = school_mul(t2a, t2a, n)
    return [t1, t2, t3, t4, t5]


def first_nonzero(terms: list[list[int]], coeffs: list[int], tau: list[int], n: int) -> int:
    """Smallest index i < n with sum coeffs[j]*terms[j][i] != tau[i]; -1 if none."""
    for i in range(n):
        v: int = -tau[i]
        for cj, tj in zip(coeffs, terms):
            v += cj * tj[i]
        if v != 0:
            return i
    return -1


def solve_unique(rows: list[list[int]], rhs: list[int]) -> list[Fraction] | None:
    """Exact solution of an overdetermined linear system if it exists and is unique, else None."""
    ncol: int = len(rows[0])
    m: list[list[Fraction]] = [[Fraction(v) for v in row] + [Fraction(b)] for row, b in zip(rows, rhs)]
    rank: int = 0
    for col in range(ncol):
        piv: int = -1
        for r in range(rank, len(m)):
            if m[r][col] != 0:
                piv = r
                break
        if piv < 0:
            return None
        m[rank], m[piv] = m[piv], m[rank]
        pv: Fraction = m[rank][col]
        m[rank] = [v / pv for v in m[rank]]
        for r in range(len(m)):
            if r != rank and m[r][col] != 0:
                f: Fraction = m[r][col]
                m[r] = [v - f * w for v, w in zip(m[r], m[rank])]
        rank += 1
    for r in range(rank, len(m)):
        if m[r][ncol] != 0:
            return None
    return [m[i][ncol] for i in range(ncol)]


def first_fail_and_count(values: list[int], modulus: int) -> tuple[int, int]:
    """values[n] for n >= 1: (first n with values[n] % modulus != 0 or -1, number of such n)."""
    first: int = -1
    count: int = 0
    for n in range(1, len(values)):
        if values[n] % modulus != 0:
            count += 1
            if first < 0:
                first = n
    return first, count


def main() -> None:
    t0: float = time.time()
    sig1: list[int] = sigma_table(1, N_MAX)
    sig3: list[int] = sigma_table(3, N_MAX)
    sig5: list[int] = sigma_table(5, N_MAX)

    tau: list[int] = tau_jacobi(N_MAX)
    t_tau: float = time.time() - t0
    tau_b, rec_exact = tau_recurrence(N_REC, sig1)
    tau_c: list[int] = tau_literal(N_LIT)
    tau_d, eis_exact = tau_eisenstein(N_MAX, sig3, sig5)
    agree_b: bool = tau_b == tau[:N_REC + 1]
    agree_c: bool = tau_c == tau[:N_LIT + 1]
    agree_d: bool = tau_d == tau
    known: dict[int, int] = {1: 1, 2: -24, 3: 252, 4: -1472, 5: 4830, 6: -6048, 7: -16744, 8: 84480,
                             9: -113643, 10: -115920, 11: 534612, 12: -370944}
    agree_known: bool = all(tau[k] == v for k, v in known.items())
    t_methods: float = time.time() - t0

    # --- congruence ---
    diff: list[int] = [0] + [tau[n] - n * n * sig1[n] for n in range(1, N_MAX + 1)]
    main_first, main_count = first_fail_and_count(diff, 36)
    g: int = 0
    for n in range(1, N_MAX + 1):
        g = gcd(g, diff[n])
    by_class: dict[str, int] = {"n=0 mod 3": 0, "n=1 mod 3": 0, "n=2 mod 3": 0}
    for n in range(1, N_MAX + 1):
        if diff[n] % 36 == 0:
            by_class["n=%d mod 3" % (n % 3)] += 1

    controls: dict[str, dict[str, object]] = {}

    def add_control(name: str, first: int, count: int, total: int) -> None:
        controls[name] = {"fails_as_required": first >= 0, "first_counterexample": first,
                          "counterexamples": count, "tested": total}

    f72, c72 = first_fail_and_count(diff, 72)
    add_control("modulus 72", f72, c72, N_MAX)
    f108, c108 = first_fail_and_count(diff, 108)
    add_control("modulus 108", f108, c108, N_MAX)
    d1: list[int] = [0] + [tau[n] - n * sig1[n] for n in range(1, N_MAX + 1)]
    f, c = first_fail_and_count(d1, 36)
    add_control("n^1*sigma_1 mod 36", f, c, N_MAX)
    d3: list[int] = [0] + [tau[n] - n ** 3 * sig1[n] for n in range(1, N_MAX + 1)]
    f, c = first_fail_and_count(d3, 36)
    add_control("n^3*sigma_1 mod 36", f, c, N_MAX)
    ds3: list[int] = [0] + [tau[n] - n * n * sig3[n] for n in range(1, N_MAX + 1)]
    f, c = first_fail_and_count(ds3, 36)
    add_control("n^2*sigma_3 mod 36", f, c, N_MAX)

    # --- identity, Kronecker, to q^N_MAX ---
    n_id: int = N_MAX + 1
    terms: list[list[int]] = identity_terms(sig1, n_id, True)
    true_coeffs: list[int] = [1, 36, 13824, 432, -432]
    id_first: int = first_nonzero(terms, true_coeffs, tau, n_id)
    t_identity: float = time.time() - t0

    perturbed: dict[str, list[int]] = {
        "identity 36 -> 35": [1, 35, 13824, 432, -432],
        "identity 13824 -> 13823": [1, 36, 13823, 432, -432],
        "identity +432 -> +431 (P thA th2A term)": [1, 36, 13824, 431, -432],
        "identity -432 -> -431 ((th2A)^2 term)": [1, 36, 13824, 432, -431],
    }
    for name, cf in perturbed.items():
        fi: int = first_nonzero(terms, cf, tau, n_id)
        controls[name] = {"fails_as_required": fi >= 0, "first_counterexample": fi,
                          "counterexamples": None, "tested": n_id}

    # --- identity, schoolbook, to q^N_SCHOOL, against the literal product ---
    n_s: int = N_SCHOOL + 1
    terms_s: list[list[int]] = identity_terms(sig1, n_s, False)
    school_first: int = first_nonzero(terms_s, true_coeffs, tau_c, n_s)
    kron_vs_school: bool = all(ts == tk[:n_s] for ts, tk in zip(terms_s, terms))

    # --- uniqueness of the coefficient vector (exact rational elimination on q^1..q^12) ---
    rows: list[list[int]] = [[terms_s[j][i] for j in range(5)] for i in range(1, 13)]
    rhs: list[int] = [tau_c[i] for i in range(1, 13)]
    sol: list[Fraction] | None = solve_unique(rows, rhs)
    unique_ok: bool = sol is not None and sol == [Fraction(v) for v in true_coeffs]

    # --- auxiliary: defect modulo 72 equals 36*[q^n](thA)^2, so mod 72 fails exactly at n = 2*(odd square) ---
    t2: list[int] = terms[1]
    defect_ok: bool = all((diff[n] - 36 * t2[n]) % 72 == 0 for n in range(1, N_MAX + 1))
    fails72: list[int] = [n for n in range(1, N_MAX + 1) if diff[n] % 72 != 0]
    predicted72: list[int] = [n for n in range(1, N_MAX + 1)
                              if n % 2 == 0 and isqrt(n // 2) ** 2 == n // 2 and isqrt(n // 2) % 2 == 1]
    pattern72_ok: bool = fails72 == predicted72

    ctrl_total: int = len(controls)
    ctrl_failed: int = sum(1 for v in controls.values() if v["fails_as_required"])
    methods_ok: bool = agree_b and agree_c and agree_d and agree_known and rec_exact and eis_exact and kron_vs_school
    ok: bool = (main_first < 0) and (id_first < 0) and (school_first < 0) and methods_ok
    out: dict[str, object] = {
        "id": "H56",
        "ok": ok,
        "range": "congruence 1<=n<=%d; identity to q^%d (Kronecker) and q^%d (schoolbook)" % (N_MAX, N_MAX, N_SCHOOL),
        "cases": N_MAX + n_id + n_s,
        "controls_failed": ctrl_failed,
        "controls_total": ctrl_total,
        "seconds": round(time.time() - t0, 1),
        "detail": {
            "congruence_mod36_counterexamples": main_count,
            "congruence_first_counterexample": main_first,
            "gcd_of_all_tau_minus_n2sigma1": g,
            "verified_by_class": by_class,
            "identity_first_nonzero_coefficient_kronecker": id_first,
            "identity_first_nonzero_coefficient_schoolbook": school_first,
            "identity_coefficients_unique_solution": unique_ok,
            "identity_solution": None if sol is None else [str(v) for v in sol],
            "tau_methods": {
                "A_jacobi_range": N_MAX, "B_recurrence_range": N_REC, "C_literal_product_range": N_LIT,
                "D_eisenstein_range": N_MAX, "A_equals_B": agree_b, "A_equals_C": agree_c, "A_equals_D": agree_d,
                "recurrence_divisions_exact": rec_exact, "division_by_1728_exact": eis_exact,
                "first_12_values_match_table": agree_known, "kronecker_equals_schoolbook_to_q400": kron_vs_school,
                "tau_20000": tau[N_MAX],
            },
            "controls": controls,
            "controls_convention": "controls_failed = number of perturbed statements that are false (wanted: all)",
            "auxiliary": {
                "defect_mod72_equals_36_times_coeff_of_thA_squared": defect_ok,
                "mod72_fails_exactly_at_2_times_odd_square": pattern72_ok,
                "number_of_mod72_failures": len(fails72),
                "first_mod72_failures": fails72[:6],
            },
            "statements_tried": {"main": 2, "controls": ctrl_total, "auxiliary": 3,
                                 "note": "main = congruence + identity; auxiliary = uniqueness of coefficients, "
                                         "defect formula mod 72, pattern of mod-72 failures"},
            "timing_seconds": {"tau_jacobi": round(t_tau, 1), "all_tau_methods": round(t_methods, 1),
                               "identity_kronecker_done": round(t_identity, 1)},
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
