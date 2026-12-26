#!/usr/bin/env python3
"""H72 (round 5): the classical table of congruences for tau(n) modulo powers of 2, 3, 5, 7, 23,
with sharpness, for 1 <= n <= 20000. Exact integers.
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time
from math import isqrt

from round5_lib import emit, primes_upto, tau_list

T0 = time.time()
N = 20000
EXTRA = 6                      # every difference is computed modulo p^(e + EXTRA)
tau = tau_list(N)
PRIMES = set(primes_upto(N))


def sigma_mod(k: int, mod: int) -> list[int]:
    s = [0] * (N + 1)
    for d in range(1, N + 1):
        dk = pow(d, k, mod)
        for m in range(d, N + 1, d):
            s[m] += dk
    return [x % mod for x in s]


def val(x: int, p: int, cap: int) -> int:
    """p-adic valuation of x modulo p^cap (cap if x = 0 mod p^cap)."""
    x %= p ** cap
    if x == 0:
        return cap
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def min_val(diffs, p: int, cap: int):
    best, where, cnt = cap, None, 0
    for n, d in diffs:
        cnt += 1
        v = val(d, p, cap)
        if v < best:
            best, where = v, n
    return best, where, cnt


classes = {}

# ---- 2-adic ------------------------------------------------------------------------------
cap2 = 14 + EXTRA
m2 = 2 ** cap2
s11_2 = sigma_mod(11, m2)
for res, coef, e in ((1, 1, 11), (3, 1217, 13), (5, 1537, 12), (7, 705, 14)):
    v, where, cnt = min_val(((n, tau[n] - coef * s11_2[n]) for n in range(res, N + 1, 8)), 2, cap2)
    classes[f"2^{e}: tau = {coef} sigma_11, n = {res} mod 8"] = {"stated": e, "exact": v, "n_min": where, "cases": cnt}
v1219, _, _ = min_val(((n, tau[n] - 1219 * s11_2[n]) for n in range(3, N + 1, 8)), 2, cap2)

# ---- 3-adic ------------------------------------------------------------------------------
cap3 = 7 + EXTRA
m3 = 3 ** cap3
s1231 = sigma_mod(1231, m3)
for res, e in ((1, 6), (2, 7)):
    v, where, cnt = min_val(((n, tau[n] - pow(n, -610, m3) * s1231[n]) for n in range(res, N + 1, 3)), 3, cap3)
    classes[f"3^{e}: tau = n^-610 sigma_1231, n = {res} mod 3"] = {"stated": e, "exact": v, "n_min": where, "cases": cnt}

# ---- 5-adic ------------------------------------------------------------------------------
cap5 = 3 + EXTRA
m5 = 5 ** cap5
s71 = sigma_mod(71, m5)
v, where, cnt = min_val(((n, tau[n] - pow(n, -30, m5) * s71[n]) for n in range(1, N + 1) if n % 5), 5, cap5)
classes["5^3: tau = n^-30 sigma_71, 5 not dividing n"] = {"stated": 3, "exact": v, "n_min": where, "cases": cnt}
v29, _, _ = min_val(((n, tau[n] - pow(n, -29, m5) * s71[n]) for n in range(1, N + 1) if n % 5), 5, cap5)

# ---- 7-adic ------------------------------------------------------------------------------
cap7 = 2 + EXTRA
m7 = 7 ** cap7
s9_7 = sigma_mod(9, m7)
for residues, e in (((0, 1, 2, 4), 1), ((3, 5, 6), 2)):
    v, where, cnt = min_val(((n, tau[n] - n * s9_7[n]) for n in range(1, N + 1) if n % 7 in residues), 7, cap7)
    classes[f"7^{e}: tau = n sigma_9, n = {residues} mod 7"] = {"stated": e, "exact": v, "n_min": where, "cases": cnt}

# ---- 23 ------------------------------------------------------------------------------------
QR23 = {(x * x) % 23 for x in range(1, 23)}


def is_a2_23b2(p: int) -> bool:
    b = 1
    while 23 * b * b < p:
        r = p - 23 * b * b
        a = isqrt(r)
        if a * a == r:
            return True
        b += 1
    return False


def is_2a2_ab_3b2(p: int) -> bool:
    """p = 2a^2 + ab + 3b^2 with integers a, b: 8p = (4a + b)^2 + 23 b^2."""
    b = 0
    while 23 * b * b <= 8 * p:
        r = 8 * p - 23 * b * b
        c = isqrt(r)
        if c * c == r and ((c - b) % 4 == 0 or (c + b) % 4 == 0):
            return True
        b += 1
    return False


cap23 = 2 + 3
m23 = 23 ** cap23
nonres, princ, other = [], [], []
for p in sorted(PRIMES):
    if p == 23:
        continue
    if p % 23 not in QR23:
        nonres.append(p)
    elif is_a2_23b2(p):
        princ.append(p)
    else:
        other.append(p)
v_non, w_non, c_non = min_val(((p, tau[p]) for p in nonres), 23, cap23)
v_pr, w_pr, c_pr = min_val(((p, tau[p] - (1 + pow(p, 11, m23))) for p in princ), 23, cap23)
v_ot, w_ot, c_ot = min_val(((p, tau[p] + 1) for p in other), 23, cap23)
classes["23: tau(p) = 0, p a non-residue"] = {"stated": 1, "exact": v_non, "n_min": w_non, "cases": c_non}
classes["23^2: tau(p) = sigma_11(p), p = a^2 + 23 b^2"] = {"stated": 2, "exact": v_pr, "n_min": w_pr, "cases": c_pr}
classes["23: tau(p) = -1, other residues"] = {"stated": 1, "exact": v_ot, "n_min": w_ot, "cases": c_ot}
# the perturbed 23-rule: the roles of the two forms exchanged
swap_ok = all((tau[p] - (1 + pow(p, 11, 529))) % 529 == 0 for p in other if is_2a2_ab_3b2(p)) and \
    all((tau[p] + 1) % 23 == 0 for p in princ)
forms_partition = all(is_2a2_ab_3b2(p) for p in other) and not any(is_2a2_ab_3b2(p) for p in princ)

holds = {k: c["exact"] >= c["stated"] for k, c in classes.items()}
sharp = {k: c["exact"] == c["stated"] for k, c in classes.items()}

# ---- agreement of the forms proved in Lean with the classical ones ------------------------------
s7_27 = sigma_mod(7, 27)
s1231_27 = [x % 27 for x in s1231]
agree27 = all((n * n * s7_27[n] - pow(n, -610, 27) * s1231_27[n]) % 27 == 0 for n in range(1, N + 1) if n % 3)
s7_125 = sigma_mod(7, 125)
s9_125 = sigma_mod(9, 125)
agree125 = all((5 * n * n * s7_125[n] - 4 * n * s9_125[n] - pow(n, -30, 125) * s71[n]) % 125 == 0
               for n in range(1, N + 1) if n % 5)
lean_direct = {
    "tau = n^2 sigma_7 mod 27, all n": all((tau[n] - n * n * s7_27[n]) % 27 == 0 for n in range(1, N + 1)),
    "tau = n sigma_9 mod 25, all n": all((tau[n] - n * s9_125[n]) % 25 == 0 for n in range(1, N + 1)),
    "tau = 5 n^2 sigma_7 - 4 n sigma_9 mod 125, 5 not dividing n":
        all((tau[n] - 5 * n * n * s7_125[n] + 4 * n * s9_125[n]) % 125 == 0 for n in range(1, N + 1) if n % 5),
}

ten = [k for k in classes if not k.startswith("23: ")]
controls = {f"exponent + 1 in [{k}]": classes[k]["exact"] >= classes[k]["stated"] + 1 for k in ten}
controls["1217 replaced by 1219 (mod 2^13, n = 3 mod 8)"] = v1219 >= 13
controls["n^-30 replaced by n^-29 (mod 5^3)"] = v29 >= 3
controls["23-rule with the two quadratic forms exchanged"] = swap_ok
cf = sum(1 for v in controls.values() if not v)
ok = all(holds.values()) and all(sharp.values()) and agree27 and agree125
detail = {
    "classes": classes, "congruence holds": holds, "stated exponent is exact": sharp,
    "primes: non-residues, a^2+23b^2, others": [len(nonres), len(princ), len(other)],
    "the other residues are exactly the primes 2a^2+ab+3b^2": forms_partition,
    "Lean form = classical form mod 27 (3 not dividing n)": agree27,
    "Lean form = classical form mod 125 (5 not dividing n)": agree125,
    "forms proved in Lean, checked directly on the range": lean_direct,
    "valuation with 1219": v1219, "valuation with n^-29": v29,
    "proved in Lean (lean-niemeier)": ["mod 27 (n^2 sigma_7)", "mod 25 (n sigma_9)", "mod 49 on non-residues",
                                        "mod 125 for 5 not dividing n", "mod 691", "mod 5, 7, 36"],
    "not proved in Lean": ["every class modulo powers of 2", "3^6 and 3^7", "the 23-rule"],
    "controls_hold(should be false)": controls,
    "statements_tried": len(classes) * 2 + 2 + len(controls),
}
emit("H72", ok, f"1 <= n <= {N}", sum(c["cases"] for c in classes.values()), cf, len(controls), T0, detail)
