#!/usr/bin/env python3
"""H77 (round 6): uniqueness of the real zero of the Niemeier zeta functions in (9, 12), h >= 4.
Rational interval arithmetic only (round6_lib: integer endpoints, outward rounding).
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE.

Z_h(s) = K zeta(s) zeta(s-11) + (24 h - K) L(Delta, s), K = 65520/691, F(s) = -zeta(s) zeta(s-11)/L(Delta, s).

What is certified, and how.
(a) zeta'(u)/zeta(u) >= 3/2 on (-2, 1).
    Euler-Maclaurin (E4 of round6_lib) with N = 1 (then zeta(u) - 1/(u-1) is a polynomial in u plus a
    remainder with an explicit bound) and N = 3, in mean-value form on each subinterval.
    On [-2, -31/16]: zeta(-2) = 0 (checked exactly from (E4), whose remainder vanishes at -2), zeta' < 0,
    so zeta < 0 on (-2, -31/16], and there zeta'/zeta >= 3/2 is zeta' - (3/2) zeta <= 0.
    On [-31/16, 1): with h(u) = (u-1) zeta(u), h > 0 (so zeta < 0) and zeta'/zeta = h'/h + 1/(1-u);
    on a subinterval [x, y] the lower bound used is min(h'/h) + 1/(1-x).
(b) |zeta'(s)/zeta(s) - L'(Delta,s)/L(Delta,s)| <= 1/20 on [9, 12]: Dirichlet partial sums on each
    subinterval, tails by (E5) and by Hecke's bound |tau(n)| <= (6/5) n^6 (analytic input, proved in
    Lean in the trust base: FrustratedOptimality.Leech.norm_tau_le; checked here for n <= NL).
    L(Delta, s) > 0 on [9, 12] is certified in the same pass.
(c) F > 0 on (9, 12): zeta(s) > 0, zeta(s-11) < 0 by (a), L > 0. F'/F = zeta'/zeta(s) + zeta'/zeta(s-11)
    - L'/L(s) >= 3/2 - 1/20 > 0. F(9+) = 0 because zeta(-2) = 0, F(s) -> +oo as s -> 12-. Hence F is an
    increasing bijection (9, 12) -> (0, oo), and Z_h(s) = 0 iff F(s) = (691 h - 2730)/2730, which is
    positive exactly when h >= 4. This last step is logic, not computation; the script checks the sign of
    (691 h - 2730)/2730 and the number of Coxeter numbers named in the statement.

Independent second computations (different methods):
  zeta'/zeta at -1, -1/2, 0 through the functional equation
     zeta'/zeta(u) = log(2 pi) + (pi/2) cot(pi u/2) - psi(1-u) - zeta'/zeta(1-u)
  with cot(-pi/2) = 0, cot(-pi/4) = -1, psi(2) = 1 - gamma, psi(3/2) = 2 - gamma - 2 log 2,
  zeta(2) = pi^2/6, and zeta'(2), zeta(3/2), zeta'(3/2) by plain sums with the integral bracket (E5);
  at u = 0 the closed form log(2 pi).
  L(Delta, s) and L'/L(Delta, s) at s = 9, 10, 11 through
     (2 pi)^-s Gamma(s) L(Delta, s) = int_1^oo Delta(iy) (y^(s-1) + y^(11-s)) dy   (closed forms, E6),
  and zeta'/zeta(s) there by Euler-Maclaurin instead of the Dirichlet sum.
"""
from __future__ import annotations

import sys
import time
from fractions import Fraction as F

from round5_lib import emit, tau_list
from round6_lib import (RI, ONE, ZERO, UNIT, certify, dirichlet_L, dirichlet_zeta, euler_gamma, exp_iv,
                        log_iv, logn, mellin_Lambda, pi_iv, zeta_and_deriv, zeta_h)

K = F(65520, 691)
# Coxeter numbers of the 24 Niemeier lattices (Leech: 0), with multiplicity
COXETER_24 = [46, 30, 30, 25, 22, 18, 18, 16, 14, 13, 12, 12, 10, 10, 9, 8, 7, 6, 6, 5, 4, 3, 2, 0]
PAIRS = [(1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (3, 8)]
POINT = [(8, 12)]
NZ = 40
NL = 300
LEFT = F(-31, 16)


def run(hid: str, stated_count: int) -> int:
    t0 = time.time()
    tau = tau_list(NL)
    hecke_ok = all(5 * abs(tau[n]) <= 6 * n ** 6 for n in range(1, NL + 1))
    three_half = F(3, 2)

    # zeta(-2) = 0, exactly, from (E4) with N = 1, M = 2: 1/2 + 1/(s-1) + (1/12) s, remainder factor P_4(-2) = 0
    zeta_m2_exact = (F(1, 2) + F(1, -3) + F(1, 12) * (-2) == 0) and ((-2) * (-1) * 0 * 1 == 0)

    # ---- (a)
    def pred_left(J: RI) -> bool:
        z, z1 = zeta_and_deriv(J, PAIRS)
        return z1.lt(0) and (z1 - z * three_half).le(0)

    worst = {"lb": None}

    def pred_main(J: RI) -> bool:
        h, h1 = zeta_h(J, PAIRS)
        if not h.gt(0):
            return False
        om = ONE - J.lo                              # 1 - x > 0 at the left end
        if om <= 0:
            return False
        q = h1 / h + RI(om, om).inv()
        if q.ge(three_half):
            if worst["lb"] is None or q.lo < worst["lb"]:
                worst["lb"] = q.lo
            return True
        return False

    a_left = certify(F(-2), LEFT, pred_left, F(1, 64))
    a_main = certify(LEFT, F(1), pred_main, F(1, 32))
    a_ok = zeta_m2_exact and a_left[0] and a_main[0]

    # ---- (b), and L > 0 on [9, 12]
    stat_b = {"maxabs": 0, "Lmin": None}

    def pred_b(J: RI) -> bool:
        z, z1 = dirichlet_zeta(J, NZ)
        L, L1 = dirichlet_L(J, tau, NL)
        if not (L.gt(0) and z.gt(0)):
            return False
        D = z1 / z - L1 / L
        if D.ge(F(-1, 20)) and D.le(F(1, 20)):
            stat_b["maxabs"] = max(stat_b["maxabs"], abs(D.lo), abs(D.hi))
            stat_b["Lmin"] = L.lo if stat_b["Lmin"] is None else min(stat_b["Lmin"], L.lo)
            return True
        return False

    # the Dirichlet tails need s > 7 for L; on [9, 12] they are tiny
    b_res = certify(F(9), F(12), pred_b, F(1, 16))
    b_ok = hecke_ok and b_res[0]

    # ---- (c): logic on top of (a), (b); thresholds and the count named in the statement
    hs = sorted(set(h for h in COXETER_24 if h >= 4))
    thr = {h: F(691 * h - 2730, 2730) for h in sorted(set(COXETER_24))}
    thr_ok = all(thr[h] > 0 for h in hs) and all(thr[h] < 0 for h in (0, 2, 3))
    lattices_ge4 = sum(1 for h in COXETER_24 if h >= 4)
    count_ok = (len(hs) == stated_count)
    c_ok = a_ok and b_ok and thr_ok

    # ---- independent second computations
    pi = pi_iv()
    l2pi = log_iv(pi * 2)
    gam = euler_gamma()
    N2 = 4000
    s32 = ZERO
    s32d = ZERO
    s2d = ZERO
    half3 = RI.of(F(3, 2))
    for n in range(1, N2 + 1):
        ln = logn(n)
        t = exp_iv(-(half3 * ln))
        s32 = s32 + t
        s32d = s32d + t * ln
        s2d = s2d + ln * RI.of(F(1, n * n))

    def rt(n: int) -> RI:                            # n^(-1/2)
        return exp_iv(-(logn(n) / 2))

    z32 = s32 + RI((rt(N2 + 1) * 2).lo, (rt(N2) * 2).hi)
    z32d = -(s32d + RI((rt(N2 + 1) * 2 * (logn(N2 + 1) + 2)).lo, (rt(N2) * 2 * (logn(N2) + 2)).hi))
    z2 = pi * pi / 6
    z2d = -(s2d + RI(((logn(N2 + 1) + 1) / (N2 + 1)).lo, ((logn(N2) + 1) / N2).hi))
    fe = {
        "-1": l2pi - (UNIT - gam) - z2d / z2,
        "-1/2": l2pi - pi / 2 - (RI.of(2) - gam - logn(2) * 2) - z32d / z32,
        "0": l2pi,
    }
    pts = {"-1": F(-1), "-1/2": F(-1, 2), "0": F(0)}
    three = {}
    indep_a_ok = True
    for name, u in pts.items():
        hA, hA1 = zeta_h(RI.of(u), PAIRS[:5])        # N = 1 only
        hB, hB1 = zeta_h(RI.of(u), POINT)            # N = 8, M = 12
        qA = hA1 / hA + RI.of(1 / (1 - u))
        qB = hB1 / hB + RI.of(1 / (1 - u))
        qC = fe[name]
        agree = qA.overlaps(qB) and qB.overlaps(qC) and qA.overlaps(qC)
        indep_a_ok = indep_a_ok and agree and qB.ge(three_half) and qC.ge(three_half)
        three[name] = {"Euler-Maclaurin N=1": qA.fl(), "Euler-Maclaurin N=8": qB.fl(),
                       "functional equation": qC.fl(), "three enclosures overlap": agree}

    indep_b = {}
    indep_b_ok = True
    for s in (9, 10, 11):
        Lam, Lam1 = mellin_Lambda(s, tau, 12, True)
        fact = 1
        for i in range(2, s):
            fact *= i
        Lm = exp_iv(l2pi * s) * Lam / fact
        Hs = RI.of(sum(F(1, i) for i in range(1, s)))
        Lratio_m = Lam1 / Lam + l2pi - (Hs - gam)
        Ld, Ld1 = dirichlet_L(RI.of(s), tau, NL)
        zE, zE1 = zeta_and_deriv(RI.of(s), POINT)
        zD, zD1 = dirichlet_zeta(RI.of(s), NZ)
        D2 = zE1 / zE - Lratio_m
        agree = Lm.overlaps(Ld) and Lratio_m.overlaps(Ld1 / Ld) and zE.overlaps(zD) and zE1.overlaps(zD1)
        within = D2.ge(F(-1, 20)) and D2.le(F(1, 20))
        indep_b_ok = indep_b_ok and agree and within
        indep_b[str(s)] = {"L Mellin": Lm.fl(), "L Dirichlet": Ld.fl(), "L'/L Mellin": Lratio_m.fl(),
                           "L'/L Dirichlet": (Ld1 / Ld).fl(), "zeta'/zeta - L'/L, second method": D2.fl(),
                           "enclosures overlap": agree, "|difference| <= 1/20 by the second method": within}

    # ---- controls: perturbed statements, each refuted by a certified counterexample
    h0, h01 = zeta_h(RI.of(0), POINT)
    q0 = h01 / h0 + 1
    z9, z91 = dirichlet_zeta(RI.of(9), NZ)
    L9, L91 = dirichlet_L(RI.of(9), tau, NL)
    D9 = z91 / z9 - L91 / L9
    sc = F(23, 2)
    zc, _ = dirichlet_zeta(RI.of(sc), NZ)
    zc10, _ = zeta_and_deriv(RI.of(sc - 10), POINT)
    Lc, _ = dirichlet_L(RI.of(sc), tau, NL)
    Ft = -(zc * zc10 / Lc)                           # F built with zeta(s-10), at s = 23/2
    controls = {
        "(a) with 2 in place of 3/2 [refuted at u = 0 when the enclosure is below 2]": not q0.lt(2),
        "(b) with 1/1000 in place of 1/20 [refuted at s = 9 when the enclosure is above 1/1000]":
            not (D9.gt(F(1, 1000)) or D9.lt(F(-1, 1000))),
        "(c) for F built with zeta(s-10): positive on (9, 12) [refuted at s = 23/2 when the enclosure is negative]":
            not Ft.lt(0),
    }
    cf = sum(1 for v in controls.values() if not v)

    # display: enclosures of zeta'/zeta on a grid (points; tight)
    grid = {}
    gmin = None
    for i in range(-15, 8):
        u = F(i, 8)
        hh, hh1 = zeta_h(RI.of(u), POINT)
        q = hh1 / hh + RI.of(1 / (1 - u))
        grid[str(u)] = round(q.fl()[0], 6)
        if gmin is None or q.lo < gmin[0]:
            gmin = (q.lo, str(u))

    ok = a_ok and b_ok and c_ok and count_ok
    checks_ok = indep_a_ok and indep_b_ok and cf == len(controls)
    detail = {
        "(a) certified: zeta'/zeta >= 3/2 on (-2, 1)": a_ok,
        "(a) zeta(-2) = 0 exactly from Euler-Maclaurin": zeta_m2_exact,
        "(a) [-2, -31/16]: zeta' < 0 and zeta' - (3/2) zeta <= 0 [ok, leaves, smallest width, failing interval]":
            [a_left[0], a_left[1], float(a_left[2]), a_left[3]],
        "(a) [-31/16, 1): h > 0 and h'/h + 1/(1-u) >= 3/2 [ok, leaves, smallest width, failing interval]":
            [a_main[0], a_main[1], float(a_main[2]), a_main[3]],
        "(a) smallest certified lower bound over the leaves of [-31/16, 1) (display)":
            None if worst["lb"] is None else worst["lb"] / ONE,
        "(a) zeta'/zeta at u = k/8 (display; lower ends of point enclosures)": grid,
        "(a) smallest grid value (display)": [gmin[0] / ONE, gmin[1]],
        "(b) certified: |zeta'/zeta - L'/L| <= 1/20 on [9, 12]": b_ok,
        "(b) [ok, leaves, smallest width, failing interval]": [b_res[0], b_res[1], float(b_res[2]), b_res[3]],
        "(b) largest |zeta'/zeta - L'/L| over the leaf enclosures (display)": stat_b["maxabs"] / ONE,
        "(b) Hecke bound checked for n <= NL": [hecke_ok, NL],
        "(c) L(Delta, s) > 0 on [9, 12]; smallest lower bound (display)":
            None if stat_b["Lmin"] is None else stat_b["Lmin"] / ONE,
        "(c) certified: F > 0 and strictly increasing on (9, 12), F'/F >= 29/20": c_ok,
        "(c) thresholds (691 h - 2730)/2730 > 0 for the h >= 4 and < 0 for h = 0, 2, 3": thr_ok,
        "uniqueness of the zero of Z_h in (9, 12) follows for each of these h": hs if c_ok else None,
        "number of distinct Coxeter numbers h >= 4": len(hs),
        "number of Niemeier lattices with h >= 4": lattices_ge4,
        "number named in the statement": stated_count,
        "the number named in the statement is the number of distinct Coxeter numbers h >= 4": count_ok,
        "independent: zeta'/zeta at -1, -1/2, 0": three,
        "independent: L and L'/L at 9, 10, 11": indep_b,
        "independent computations agree": [indep_a_ok, indep_b_ok],
        "constants (display)": {"pi": pi.fl()[0], "log(2 pi)": l2pi.fl()[0], "gamma": gam.fl(),
                                "zeta(3/2)": z32.fl(), "zeta'(3/2)": z32d.fl(), "zeta'(2)": z2d.fl()},
        "control enclosures (display)": {"zeta'/zeta(0)": q0.fl(), "zeta'/zeta - L'/L at 9": D9.fl(),
                                         "F with zeta(s-10) at 23/2": Ft.fl()},
        "controls_hold(should be false)": controls,
        "statements_tried": 4 + len(controls),
    }
    emit(hid, ok, "u in (-2, 1); s in [9, 12]; Coxeter numbers h >= 4",
         a_left[1] + a_main[1] + b_res[1], cf, len(controls), t0, detail)
    if not checks_ok:
        return 1
    return 0 if ok else 2


if __name__ == "__main__":
    sys.exit(run("H77", 19))
