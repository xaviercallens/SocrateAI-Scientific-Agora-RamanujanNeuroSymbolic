#!/usr/bin/env python3
"""H59 (round 4): for every Niemeier Coxeter number h (and h = 0) and all coprime m, n >= 1,

  65520*(24*h*a_h(m*n) - a_h(m)*a_h(n)) = (691*24*h - 65520)*a_0(m)*a_0(n),

with a_h(m) = (65520*sigma_11(m) + (691*24*h - 65520)*tau(m))/691.

Exact integer arithmetic only. One process, one JSON line on stdout.

Independent second computation: theta series from lattice constructions (same block as experiments/h57.py,
copied here so that the script is self-contained); the relation is tested on vector counts taken from the
constructions, with a_0 taken from the Golay-code construction of the Leech lattice.

Convention: "controls_failed" counts the perturbed statements that are FALSE, as required
(wanted: controls_failed == controls_total).
"""
from __future__ import annotations

import json
import time
from math import gcd, isqrt

PAIR_MAX: int = 120
T_MAX: int = PAIR_MAX * PAIR_MAX
N_REC: int = 1500
M_THETA: int = 100

LATTICES: list[tuple[str, int]] = [
    ("Leech", 0), ("A1^24", 2), ("A2^12", 3), ("A3^8", 4), ("A4^6", 5), ("A5^4D4", 6), ("D4^6", 6),
    ("A6^4", 7), ("A7^2D5^2", 8), ("A8^3", 9), ("A9^2D6", 10), ("D6^4", 10), ("A11D7E6", 12),
    ("E6^4", 12), ("A12^2", 13), ("D8^3", 14), ("A15D9", 16), ("A17E7", 18), ("D10E7^2", 18),
    ("D12^2", 22), ("A24", 25), ("D16E8", 30), ("E8^3", 30), ("D24", 46),
]


# ----------------------------------------------------------------------------------------------
# arithmetic functions and tau
# ----------------------------------------------------------------------------------------------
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


def tau_jacobi(n_max: int) -> list[int]:
    """tau(0..n_max): (prod(1-q^k)^3)^8 with Jacobi's prod(1-q^k)^3 = sum (-1)^k (2k+1) q^(k(k+1)/2)."""
    c: list[int] = [0] * n_max
    k: int = 0
    while k * (k + 1) // 2 < n_max:
        c[k * (k + 1) // 2] = (2 * k + 1) * (-1 if k % 2 else 1)
        k += 1
    c2: list[int] = kron_mul(c, c, n_max)
    c4: list[int] = kron_mul(c2, c2, n_max)
    c8: list[int] = kron_mul(c4, c4, n_max)
    return [0] + c8


def tau_recurrence(n_max: int, sig1: list[int]) -> list[int]:
    """tau(0..n_max) from (n-1)*tau(n) = -24*sum_{k=1}^{n-1} sigma_1(k)*tau(n-k) (exact division checked)."""
    tau: list[int] = [0] * (n_max + 1)
    tau[1] = 1
    for n in range(2, n_max + 1):
        s: int = 0
        for k in range(1, n):
            s += sig1[k] * tau[n - k]
        q, r = divmod(-24 * s, n - 1)
        if r != 0:
            raise ArithmeticError("recurrence division not exact at n=%d" % n)
        tau[n] = q
    return tau


def tau_eisenstein(n_max: int, sig3: list[int], sig5: list[int]) -> list[int]:
    """tau(0..n_max) from (E4^3 - E6^2)/1728 (exact division checked)."""
    n: int = n_max + 1
    e4: list[int] = [1] + [240 * sig3[i] for i in range(1, n)]
    e6: list[int] = [1] + [-504 * sig5[i] for i in range(1, n)]
    e4_3: list[int] = kron_mul(kron_mul(e4, e4, n), e4, n)
    e6_2: list[int] = kron_mul(e6, e6, n)
    tau: list[int] = []
    for i in range(n):
        q, r = divmod(e4_3[i] - e6_2[i], 1728)
        if r != 0:
            raise ArithmeticError("division by 1728 not exact at n=%d" % i)
        tau.append(q)
    return tau


def a_table(h: int, sig11: list[int], tau: list[int], m_max: int) -> tuple[list[int], bool]:
    """a_h(0..m_max) with a_h(0) = 1 (constant term of the theta series); second value: 691 | numerator always."""
    out: list[int] = [1]
    integral: bool = True
    c: int = 691 * 24 * h - 65520
    for m in range(1, m_max + 1):
        q, r = divmod(65520 * sig11[m] + c * tau[m], 691)
        if r != 0:
            integral = False
        out.append(q)
    return out, integral


# ----------------------------------------------------------------------------------------------
# small exact power-series arithmetic for the theta series (schoolbook)
# ----------------------------------------------------------------------------------------------
def pmul(a: list[int], b: list[int]) -> list[int]:
    """Product of two series of the same length n, truncated to n coefficients."""
    n: int = len(a)
    out: list[int] = [0] * n
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j in range(n - i):
            bj: int = b[j]
            if bj:
                out[i + j] += ai * bj
    return out


def ppow(a: list[int], e: int) -> list[int]:
    """a^e truncated to len(a) coefficients (binary exponentiation)."""
    n: int = len(a)
    result: list[int] = [1] + [0] * (n - 1)
    base: list[int] = a[:]
    while e > 0:
        if e & 1:
            result = pmul(result, base)
        e >>= 1
        if e:
            base = pmul(base, base)
    return result


def pshift(a: list[int], s: int, c: int) -> list[int]:
    """c * x^s * a, truncated to len(a) coefficients."""
    n: int = len(a)
    return [0] * min(s, n) + [c * v for v in a[:max(n - s, 0)]]


def padd(series: list[list[int]]) -> list[int]:
    """Coefficientwise sum of series of equal length."""
    return [sum(vals) for vals in zip(*series)]


def halve(a: list[int]) -> tuple[list[int], bool]:
    """a/2 coefficientwise; second value: every coefficient was even."""
    return [v // 2 for v in a], all(v % 2 == 0 for v in a)


def even_part(a: list[int]) -> tuple[list[int], bool]:
    """Coefficients of x^(2m); second value: all odd-degree coefficients vanish."""
    return a[0::2], all(v == 0 for v in a[1::2])


def theta_constructions(m_theta: int, sig3: list[int]) -> dict[str, dict[str, object]]:
    """Theta series of six lattices from their constructions; each entry: h, coefficients c[0..m_theta] of
    x^(2m) (m = norm/2), and flags about exact halving / vanishing of odd-degree coefficients."""
    deg: int = 2 * m_theta
    n: int = deg + 1
    th3: list[int] = [0] * n
    th4: list[int] = [0] * n
    psi: list[int] = [0] * n       # theta2(t)  = 2 x^(1/4) psi,   psi  = sum_{k>=0} x^(k(k+1))
    th3d: list[int] = [0] * n      # theta3(2t) = sum x^(2k^2)
    th4d: list[int] = [0] * n      # theta4(2t) = sum (-1)^k x^(2k^2)
    psid: list[int] = [0] * n      # theta2(2t) = 2 x^(1/2) psid,  psid = sum_{k>=0} x^(2k(k+1))
    gplus: list[int] = [0] * n     # sum_{k in Z} x^(2k^2+k)        (= x^(-1/8) sum x^((4k+1)^2/8))
    gminus: list[int] = [0] * n    # sum_{k in Z} (-1)^k x^(2k^2+k)
    for k in range(-isqrt(deg) - 2, isqrt(deg) + 3):
        sign: int = -1 if k % 2 else 1
        if k * k <= deg:
            th3[k * k] += 1
            th4[k * k] += sign
        if 2 * k * k <= deg:
            th3d[2 * k * k] += 1
            th4d[2 * k * k] += sign
        if k >= 0 and k * (k + 1) <= deg:
            psi[k * (k + 1)] += 1
        if k >= 0 and 2 * k * (k + 1) <= deg:
            psid[2 * k * (k + 1)] += 1
        e: int = 2 * k * k + k
        if 0 <= e <= deg:
            gplus[e] += 1
            gminus[e] += sign
    out: dict[str, dict[str, object]] = {}

    # (1) E8^3: E4^3 in q = x^2
    e4: list[int] = [1] + [240 * sig3[i] for i in range(1, m_theta + 1)]
    out["(1) E4^3 [E8^3]"] = {"h": 30, "coeffs": ppow(e4, 3), "exact": True, "prescribed": True}

    # (2) D24+
    th3_12: list[int] = ppow(th3, 12)
    th4_12: list[int] = ppow(th4, 12)
    psi_12: list[int] = ppow(psi, 12)
    th3_24: list[int] = pmul(th3_12, th3_12)
    th4_24: list[int] = pmul(th4_12, th4_12)
    th2_24: list[int] = pshift(pmul(psi_12, psi_12), 6, 2 ** 24)
    d24, ex_a = halve(padd([th3_24, th4_24, th2_24]))
    d24_even, ex_b = even_part(d24)
    out["(2) (th3^24+th4^24+th2^24)/2 [D24+]"] = {"h": 46, "coeffs": d24_even, "exact": ex_a and ex_b,
                                                    "prescribed": True}

    # (3) prescribed formula for h = 22: ((th3^12 + th4^12 + th2^12)/2)^2
    th2_12: list[int] = pshift(psi_12, 3, 2 ** 12)
    d12p, ex_c = halve(padd([th3_12, th4_12, th2_12]))
    sq: list[int] = pmul(d12p, d12p)
    sq_even, odd_vanish = even_part(sq)
    out["(3) ((th3^12+th4^12+th2^12)/2)^2 [prescribed for D12^2]"] = {
        "h": 22, "coeffs": sq_even, "exact": ex_c, "prescribed": True,
        "odd_degree_coefficients_vanish": odd_vanish,
        "first_odd_degree_terms": [[i, sq[i]] for i in range(1, n, 2) if sq[i] != 0][:3]}

    # (3b) glue-code formula for the Niemeier lattice D12^2: cosets (0,0), (s,v), (v,s), (c,c)
    th_d, ex_d = halve(padd([th3_12, th4_12]))
    th_v, ex_e = halve(padd([th3_12, [-v for v in th4_12]]))
    th_s: list[int] = pshift(psi_12, 3, 2 ** 11)
    glue: list[int] = padd([pmul(th_d, th_d), pshift(pmul(th_s, th_v), 0, 2), pmul(th_s, th_s)])
    glue_even, ex_f = even_part(glue)
    out["(3b) thD^2 + 2 ths thv + thc^2 [D12^2 with glue, agent's variant]"] = {
        "h": 22, "coeffs": glue_even, "exact": ex_d and ex_e and ex_f, "prescribed": False}

    # (4) A1^24 glued by the binary Golay code (Construction A), W(th3(2t), th2(2t))
    a8: list[int] = ppow(th3d, 8)
    a12: list[int] = ppow(th3d, 12)
    a16: list[int] = pmul(a8, a8)
    a24: list[int] = pmul(a12, a12)
    b8: list[int] = ppow(psid, 8)
    b12: list[int] = ppow(psid, 12)
    b16: list[int] = pmul(b8, b8)
    b24: list[int] = pmul(b12, b12)
    golay: list[int] = padd([
        a24,
        pshift(pmul(a16, b8), 4, 759 * 2 ** 8),
        pshift(pmul(a12, b12), 6, 2576 * 2 ** 12),
        pshift(pmul(a8, b16), 8, 759 * 2 ** 16),
        pshift(b24, 12, 2 ** 24),
    ])
    golay_even, ex_g = even_part(golay)
    out["(4) W_Golay(th3(2t), th2(2t)) [A1^24]"] = {"h": 2, "coeffs": golay_even, "exact": ex_g,
                                                     "prescribed": True}

    # (5) Leech lattice from the Golay code:
    #     (1/2)[W_Golay(th3(2t), th2(2t)) + th4(2t)^24] + 2^11 x^3 [gplus^24 - gminus^24]
    th4d_24: list[int] = ppow(th4d, 24)
    half_part, ex_h = halve(padd([golay, th4d_24]))
    gp24: list[int] = ppow(gplus, 24)
    gm24: list[int] = ppow(gminus, 24)
    odd_part: list[int] = pshift(padd([gp24, [-v for v in gm24]]), 3, 2 ** 11)
    leech: list[int] = padd([half_part, odd_part])
    leech_even, ex_i = even_part(leech)
    out["(5) Leech from the Golay code [extra]"] = {"h": 0, "coeffs": leech_even, "exact": ex_h and ex_i,
                                                    "prescribed": False}

    # (6) A2^12 glued by the ternary Golay code, weight enumerator 1 + 264 y^6 + 440 y^9 + 24 y^12,
    #     in q = x^2: a = sum q^(i^2+ij+j^2), glue coset = q^(1/3) c0, c0 = sum q^(i^2+ij+j^2+i+j)
    nq: int = m_theta + 1
    a2: list[int] = [0] * nq
    c0: list[int] = [0] * nq
    bound: int = isqrt(4 * (m_theta + 2) // 3) + 4
    for i in range(-bound, bound + 1):
        for j in range(-bound, bound + 1):
            e1: int = i * i + i * j + j * j
            if e1 <= m_theta:
                a2[e1] += 1
            e2: int = e1 + i + j
            if 0 <= e2 <= m_theta:
                c0[e2] += 1
    a2_3: list[int] = ppow(a2, 3)
    a2_6: list[int] = pmul(a2_3, a2_3)
    a2_12: list[int] = pmul(a2_6, a2_6)
    c0_3: list[int] = ppow(c0, 3)
    c0_6: list[int] = pmul(c0_3, c0_3)
    c0_9: list[int] = pmul(c0_6, c0_3)
    c0_12: list[int] = pmul(c0_6, c0_6)
    a2_12_lattice: list[int] = padd([
        a2_12,
        pshift(pmul(a2_6, c0_6), 2, 264),
        pshift(pmul(a2_3, c0_9), 3, 440),
        pshift(c0_12, 4, 24),
    ])
    out["(6) A2^12 with ternary Golay glue [extra]"] = {"h": 3, "coeffs": a2_12_lattice, "exact": True,
                                                        "prescribed": False}
    return out


def compare(coeffs: list[int], expected: list[int]) -> dict[str, object]:
    """First index where two coefficient lists differ (None if they agree on the common range)."""
    for m, (c, e) in enumerate(zip(coeffs, expected)):
        if c != e:
            return {"match": False, "first_mismatch_m": m, "construction_value": c, "formula_value": e,
                    "formula_minus_construction": e - c}
    return {"match": True, "first_mismatch_m": None}


# ----------------------------------------------------------------------------------------------
# the hypothesis
# ----------------------------------------------------------------------------------------------
def relation_holds(ah: list[int], a0: list[int], h: int, m: int, n: int, variant: str) -> bool:
    """One instance of the relation, or of a perturbed relation, at the pair (m, n)."""
    x: int = 24 * h * ah[m * n] - ah[m] * ah[n]
    if variant == "main":
        return 65520 * x == (691 * 24 * h - 65520) * a0[m] * a0[n]
    if variant == "65521 on the left only":
        return 65521 * x == (691 * 24 * h - 65520) * a0[m] * a0[n]
    if variant == "65521 in both places":
        return 65521 * x == (691 * 24 * h - 65521) * a0[m] * a0[n]
    if variant == "a_0 replaced by a_h on the right":
        return 65520 * x == (691 * 24 * h - 65520) * ah[m] * ah[n]
    if variant == "691 -> 692":
        return 65520 * x == (692 * 24 * h - 65520) * a0[m] * a0[n]
    raise ValueError(variant)


def main() -> None:
    t0: float = time.time()
    sig1: list[int] = sigma_table(1, T_MAX)
    sig3: list[int] = sigma_table(3, T_MAX)
    sig5: list[int] = sigma_table(5, T_MAX)
    sig11: list[int] = sigma_table(11, T_MAX)
    tau: list[int] = tau_jacobi(T_MAX)
    tau_ok: bool = (tau[:N_REC + 1] == tau_recurrence(N_REC, sig1)) and (tau == tau_eisenstein(T_MAX, sig3, sig5))

    distinct_h: list[int] = sorted({h for _, h in LATTICES})
    tables: dict[int, list[int]] = {}
    integral_all: bool = True
    for h in distinct_h:
        tables[h], integral = a_table(h, sig11, tau, T_MAX)
        integral_all = integral_all and integral
    a0: list[int] = tables[0]

    coprime: list[tuple[int, int]] = []
    noncoprime: list[tuple[int, int]] = []
    for m in range(1, PAIR_MAX + 1):
        for n in range(1, PAIR_MAX + 1):
            (coprime if gcd(m, n) == 1 else noncoprime).append((m, n))
    nontrivial: list[tuple[int, int]] = [(m, n) for m, n in coprime if m >= 2 and n >= 2]

    # main statement
    main_bad: int = 0
    first_counterexample: list[int] | None = None
    per_h_main: dict[str, int] = {}
    for h in distinct_h:
        bad: int = 0
        for m, n in coprime:
            if not relation_holds(tables[h], a0, h, m, n, "main"):
                bad += 1
                if first_counterexample is None:
                    first_counterexample = [h, m, n]
        per_h_main[str(h)] = bad
        main_bad += bad

    controls: dict[str, dict[str, object]] = {}

    # control 1: non-coprime pairs
    rate: dict[str, str] = {}
    all_fail_h_ge_2: bool = True
    some_fail_h_ge_2: bool = True
    for h in distinct_h:
        fails: int = sum(1 for m, n in noncoprime if not relation_holds(tables[h], a0, h, m, n, "main"))
        rate[str(h)] = "%d/%d" % (fails, len(noncoprime))
        if h >= 2:
            all_fail_h_ge_2 = all_fail_h_ge_2 and fails == len(noncoprime)
            some_fail_h_ge_2 = some_fail_h_ge_2 and fails > 0
    leech_fails_nc: int = sum(1 for m, n in noncoprime if not relation_holds(a0, a0, 0, m, n, "main"))
    controls["relation on non-coprime pairs"] = {
        "fails_as_required": some_fail_h_ge_2,
        "failure_rate_per_h": rate,
        "fails_on_every_non_coprime_pair_for_h>=2": all_fail_h_ge_2,
        "h=0_failures": leech_fails_nc,
        "note": "for h = 0 the relation is -65520*a_0(m)*a_0(n) on both sides for every pair, so the control "
                "cannot fail there: the statement is empty for the Leech lattice",
    }

    # controls 2-5: perturbed constants, judged on coprime pairs with m, n >= 2
    for variant, hs in [
        ("65521 on the left only", distinct_h),
        ("65521 in both places", distinct_h),
        ("a_0 replaced by a_h on the right", [h for h in distinct_h if h >= 2]),
        ("691 -> 692", [h for h in distinct_h if h >= 2]),
    ]:
        fails_nt: int = 0
        fails_trivial: int = 0
        total_nt: int = 0
        total_trivial: int = 0
        for h in hs:
            for m, n in coprime:
                good: bool = relation_holds(tables[h], a0, h, m, n, variant)
                if m >= 2 and n >= 2:
                    total_nt += 1
                    fails_nt += 0 if good else 1
                else:
                    total_trivial += 1
                    fails_trivial += 0 if good else 1
        controls[variant] = {
            "fails_as_required": fails_nt > 0,
            "failures_on_pairs_with_m,n>=2": "%d/%d" % (fails_nt, total_nt),
            "failures_on_pairs_with_m=1_or_n=1": "%d/%d" % (fails_trivial, total_trivial),
            "h_tested": hs,
        }

    # independent theta series
    thetas: dict[str, dict[str, object]] = theta_constructions(M_THETA, sig3)
    leech_name: str = "(5) Leech from the Golay code [extra]"
    leech_c: list[int] = thetas[leech_name]["coeffs"]        # type: ignore[assignment]
    small_pairs: list[tuple[int, int]] = [(m, n) for m in range(1, M_THETA + 1) for n in range(1, M_THETA + 1)
                                          if m * n <= M_THETA and gcd(m, n) == 1]
    theta_report: dict[str, object] = {}
    prescribed_matches: int = 0
    prescribed_total: int = 0
    for name, info in thetas.items():
        h = int(info["h"])                                   # type: ignore[arg-type]
        coeffs: list[int] = info["coeffs"]                   # type: ignore[assignment]
        rep: dict[str, object] = compare(coeffs, tables[h][:M_THETA + 1])
        rep["h"] = h
        rep["prescribed_by_orchestrator"] = info["prescribed"]
        bad_pairs: list[list[int]] = [[m, n] for m, n in small_pairs
                                      if not relation_holds(coeffs, leech_c, h, m, n, "main")]
        rep["relation_on_construction_counts"] = {
            "pairs": len(small_pairs), "pairs_with_m,n>=2": sum(1 for m, n in small_pairs if m >= 2 and n >= 2),
            "failures": len(bad_pairs), "first_failure": bad_pairs[0] if bad_pairs else None}
        theta_report[name] = rep
        if info["prescribed"]:
            prescribed_total += 1
            prescribed_matches += 1 if rep["match"] else 0

    ctrl_total: int = len(controls)
    ctrl_failed: int = sum(1 for v in controls.values() if v["fails_as_required"])
    out: dict[str, object] = {
        "id": "H59",
        "ok": main_bad == 0 and integral_all and tau_ok,
        "range": "ordered coprime pairs m,n<=%d (tau up to %d), 24 lattices (%d distinct h); theta constructions "
                 "to q^%d" % (PAIR_MAX, T_MAX, len(distinct_h), M_THETA),
        "cases": len(distinct_h) * len(coprime),
        "controls_failed": ctrl_failed,
        "controls_total": ctrl_total,
        "seconds": round(time.time() - t0, 1),
        "detail": {
            "violations": main_bad,
            "first_counterexample_h_m_n": first_counterexample,
            "a_h_integral_for_all_h_m": integral_all,
            "tau_three_methods_agree": tau_ok,
            "pairs": {"coprime_ordered": len(coprime), "of_which_m=1_or_n=1": len(coprime) - len(nontrivial),
                      "of_which_m,n>=2": len(nontrivial), "non_coprime_ordered": len(noncoprime)},
            "violations_per_h": per_h_main,
            "degenerate": "h = 0: both sides equal -65520*a_0(m)*a_0(n) identically; m = 1 or n = 1: both sides 0",
            "controls": controls,
            "controls_convention": "controls_failed = number of perturbed statements that are false (wanted: all)",
            "independent_theta": theta_report,
            "independent_theta_prescribed_matching": "%d of %d" % (prescribed_matches, prescribed_total),
            "statements_tried": {"main": 1, "controls": ctrl_total, "theta_formulas": len(thetas)},
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
