#!/usr/bin/env python3
"""H60 (round 4): finite, exact parts of the statement "L(Delta, s) != 0 for Re s >= 12, hence Niemeier
zeta functions Z_h with different h have no common zero in Re s > 12".

What is checked here (exact integers and Fractions only):
  (i)   |tau(n)| <= (6/5)*n^6 for 1 <= n <= N_MAX; the largest ratio |tau(n)|/n^6 as an exact fraction;
  (ii)  sum_{n>=2} n^(-6) <= 1/64 + 1/160 (integral comparison), so (6/5)*(1/64 + 1/160) = 21/800 < 1/30;
  (iii) a_h(m) - a_0(m) = 24*h*tau(m) for all Niemeier h and m <= M_AH.
What is NOT shown by this script: (i) for all n (needs Deligne's theorem or another proof), the
"if and only if", the disjointness of the zero sets; nothing at all for Re s <= 12.

Auxiliary checks added by the round-4 agent (extra statements, counted):
  (iv)  Deligne's inequality tau(n)^2 <= d(n)^2 * n^11 on the table (consistency only);
  (v)   25*d(n)^2 <= 36*n for 2017 <= n <= N_MAX, with the list of exceptions below 2017
        (with Deligne this gives (i) for every n > the largest exception);
  (vi)  Theta_h - Theta_Leech = 24*h*Delta to q^M_THETA, theta series from lattice constructions.

One process, one JSON line on stdout.
Convention: "controls_failed" counts the perturbed statements that are FALSE, as required
(wanted: controls_failed == controls_total).
"""
from __future__ import annotations

import json
import time
from fractions import Fraction
from math import isqrt

N_MAX: int = 20000
M_AH: int = 5000
N_REC: int = 1500
N_FRAC: int = 1000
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
def decimal_floor(x: Fraction, digits: int) -> str:
    """Exact decimal truncation (towards minus infinity) of a non-negative rational, no floating point."""
    scaled: int = (x.numerator * 10 ** digits) // x.denominator
    s: str = str(scaled).rjust(digits + 1, "0")
    return s[:-digits] + "." + s[-digits:]


def main() -> None:
    t0: float = time.time()
    sig0: list[int] = sigma_table(0, N_MAX)
    sig1: list[int] = sigma_table(1, N_MAX)
    sig3: list[int] = sigma_table(3, N_MAX)
    sig5: list[int] = sigma_table(5, N_MAX)
    sig11: list[int] = sigma_table(11, N_MAX)
    tau: list[int] = tau_jacobi(N_MAX)
    tau_ok: bool = (tau[:N_REC + 1] == tau_recurrence(N_REC, sig1)) and (tau == tau_eisenstein(N_MAX, sig3, sig5))

    # (i) |tau(n)| <= (6/5) n^6
    bound_bad: list[int] = [n for n in range(1, N_MAX + 1) if 5 * abs(tau[n]) > 6 * n ** 6]
    ratios: list[tuple[Fraction, int]] = sorted(
        ((Fraction(abs(tau[n]), n ** 6), n) for n in range(1, N_MAX + 1)), reverse=True)
    top: list[dict[str, object]] = [{"n": n, "ratio": str(r), "decimal_floor": decimal_floor(r, 12),
                                     "tau": tau[n]} for r, n in ratios[:6]]
    max_all: tuple[Fraction, int] = ratios[0]
    max_ge2: tuple[Fraction, int] = next((r, n) for r, n in ratios if n >= 2)
    max_ge_100: tuple[Fraction, int] = next((r, n) for r, n in ratios if n >= 100)
    max_ge_10000: tuple[Fraction, int] = next((r, n) for r, n in ratios if n >= 10000)

    # (ii) sum_{n>=2} n^-6 <= 1/64 + 1/160
    target: Fraction = Fraction(1, 64) + Fraction(1, 160)
    termwise_bad: int = 0
    partial: Fraction = Fraction(1, 64)
    telescoped: Fraction = Fraction(1, 64)
    for n in range(3, N_FRAC + 1):
        term: Fraction = Fraction(1, n ** 6)
        integral: Fraction = Fraction(1, 5) * (Fraction(1, (n - 1) ** 5) - Fraction(1, n ** 5))
        if term > integral:
            termwise_bad += 1
        partial += term
        telescoped += integral
    upper: Fraction = partial + Fraction(1, 5 * N_FRAC ** 5)
    lower: Fraction = partial + Fraction(1, 5 * (N_FRAC + 1) ** 5)
    telescoped_ok: bool = telescoped == target - Fraction(1, 5 * N_FRAC ** 5)
    part_ii_ok: bool = (termwise_bad == 0 and telescoped_ok and upper <= target
                        and Fraction(6, 5) * target == Fraction(21, 800) and Fraction(21, 800) < Fraction(1, 30))

    # (iii) a_h(m) - a_0(m) = 24 h tau(m)
    distinct_h: list[int] = sorted({h for _, h in LATTICES})
    tables: dict[int, list[int]] = {}
    integral_all: bool = True
    for h in distinct_h:
        tables[h], integral_flag = a_table(h, sig11, tau, M_AH)
        integral_all = integral_all and integral_flag
    part_iii_bad: int = 0
    first_iii: list[int] | None = None
    for h in distinct_h:
        for m in range(1, M_AH + 1):
            if tables[h][m] - tables[0][m] != 24 * h * tau[m]:
                part_iii_bad += 1
                if first_iii is None:
                    first_iii = [h, m]

    # controls
    controls: dict[str, dict[str, object]] = {}
    exp5_bad: list[int] = [n for n in range(1, N_MAX + 1) if 5 * abs(tau[n]) > 6 * n ** 5]
    controls["|tau(n)| <= (6/5)*n^5"] = {
        "fails_as_required": len(exp5_bad) > 0, "first_counterexample": exp5_bad[0] if exp5_bad else -1,
        "tau_at_first": tau[exp5_bad[0]] if exp5_bad else None,
        "counterexamples": len(exp5_bad), "tested": N_MAX,
        "n_where_it_still_holds": [n for n in range(1, N_MAX + 1) if 5 * abs(tau[n]) <= 6 * n ** 5][:40]}
    sig_first: dict[str, int] = {}
    sig_fail_total: int = 0
    for h in distinct_h:
        first: int = -1
        for m in range(1, M_AH + 1):
            if tables[h][m] - tables[0][m] != 24 * h * sig11[m]:
                sig_fail_total += 1
                if first < 0:
                    first = m
        sig_first[str(h)] = first
    controls["a_h(m) - a_0(m) = 24*h*sigma_11(m)"] = {
        "fails_as_required": all(sig_first[str(h)] > 0 for h in distinct_h if h >= 2),
        "first_m_per_h": sig_first, "counterexamples": sig_fail_total,
        "note": "for h = 0 both sides are 0, so the control cannot fail there; m = 1 always agrees"}
    controls["sum_{n>=2} n^-6 <= 1/64 (integral term dropped)"] = {
        "fails_as_required": lower > Fraction(1, 64),
        "certified_lower_bound_of_the_sum": decimal_floor(lower, 20)}

    # (iv) Deligne on the table, (v) divisor bound
    deligne_bad: int = sum(1 for n in range(1, N_MAX + 1) if tau[n] ** 2 > sig0[n] ** 2 * n ** 11)
    div_exceptions: list[int] = [n for n in range(1, N_MAX + 1) if 25 * sig0[n] ** 2 > 36 * n]
    div_ok_above_2016: bool = all(n <= 2016 for n in div_exceptions)

    # (vi) theta constructions
    thetas: dict[str, dict[str, object]] = theta_constructions(M_THETA, sig3)
    leech_c: list[int] = thetas["(5) Leech from the Golay code [extra]"]["coeffs"]   # type: ignore[assignment]
    theta_report: dict[str, object] = {}
    prescribed_matches: int = 0
    prescribed_total: int = 0
    for name, info in thetas.items():
        h = int(info["h"])                                   # type: ignore[arg-type]
        coeffs: list[int] = info["coeffs"]                   # type: ignore[assignment]
        rep: dict[str, object] = compare(coeffs, tables[h][:M_THETA + 1])
        rep["h"] = h
        rep["prescribed_by_orchestrator"] = info["prescribed"]
        bad_m: list[int] = [m for m in range(1, M_THETA + 1) if coeffs[m] - leech_c[m] != 24 * h * tau[m]]
        rep["Theta_h - Theta_Leech = 24*h*Delta on construction coefficients"] = {
            "failures": len(bad_m), "first_failure_m": bad_m[0] if bad_m else None}
        theta_report[name] = rep
        if info["prescribed"]:
            prescribed_total += 1
            prescribed_matches += 1 if rep["match"] else 0

    ctrl_total: int = len(controls)
    ctrl_failed: int = sum(1 for v in controls.values() if v["fails_as_required"])
    ok: bool = (not bound_bad) and part_ii_ok and part_iii_bad == 0 and integral_all and tau_ok
    out: dict[str, object] = {
        "id": "H60",
        "ok": ok,
        "range": "(i) 1<=n<=%d; (ii) exact partial sums to n=%d plus tail; (iii) m<=%d, 24 lattices (%d distinct h)"
                 % (N_MAX, N_FRAC, M_AH, len(distinct_h)),
        "cases": N_MAX + (N_FRAC - 2) + len(distinct_h) * M_AH,
        "controls_failed": ctrl_failed,
        "controls_total": ctrl_total,
        "seconds": round(time.time() - t0, 1),
        "detail": {
            "tau_three_methods_agree": tau_ok,
            "part_i": {
                "counterexamples": len(bound_bad), "first": bound_bad[0] if bound_bad else -1,
                "largest_ratio_n>=1": {"n": max_all[1], "ratio": str(max_all[0])},
                "largest_ratio_n>=2": {"n": max_ge2[1], "ratio": str(max_ge2[0]),
                                       "decimal_floor": decimal_floor(max_ge2[0], 12)},
                "largest_ratio_n>=100": {"n": max_ge_100[1], "ratio": str(max_ge_100[0]),
                                         "decimal_floor": decimal_floor(max_ge_100[0], 12)},
                "largest_ratio_n>=10000": {"n": max_ge_10000[1], "decimal_floor": decimal_floor(max_ge_10000[0], 12)},
                "six_largest": top,
            },
            "part_ii": {
                "ok": part_ii_ok,
                "termwise_n^-6<=integral_violations_3..N": termwise_bad,
                "telescoping_identity_exact": telescoped_ok,
                "certified_enclosure_of_sum_n>=2_n^-6": [decimal_floor(lower, 20), decimal_floor(upper, 20) + " (floor)"],
                "1/64+1/160": str(target), "(6/5)*(1/64+1/160)": str(Fraction(6, 5) * target),
                "(6/5)*upper_decimal_floor": decimal_floor(Fraction(6, 5) * upper, 20),
                "(6/5)*upper < 1/30": Fraction(6, 5) * upper < Fraction(1, 30),
            },
            "part_iii": {"violations": part_iii_bad, "first_h_m": first_iii, "a_h_integral": integral_all},
            "controls": controls,
            "controls_convention": "controls_failed = number of perturbed statements that are false (wanted: all)",
            "auxiliary": {
                "(iv) Deligne tau^2 <= d^2 n^11 violations": deligne_bad,
                "(v) n with 25 d(n)^2 > 36 n": {"count": len(div_exceptions), "largest": max(div_exceptions),
                                               "none_above_2016": div_ok_above_2016, "list": div_exceptions},
                "(vi) theta constructions": theta_report,
                "independent_theta_prescribed_matching": "%d of %d" % (prescribed_matches, prescribed_total),
            },
            "not_shown_by_this_script": "(i) for all n; the 'if and only if'; the disjointness of zeros; anything "
                                        "for Re s <= 12. These are deductions (absolute convergence, Deligne or "
                                        "another proof of the bound), not finite computations.",
            "statements_tried": {"main_parts": 3, "controls": ctrl_total, "auxiliary": 3,
                                 "theta_formulas": len(thetas)},
        },
    }
    print(json.dumps(out))


if __name__ == "__main__":
    main()
