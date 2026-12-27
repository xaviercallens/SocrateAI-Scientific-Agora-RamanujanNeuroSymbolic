#!/usr/bin/env python3
"""H86 (round 7): |M(t) - G(t) - T(t)| <= 20000 t^4 for t = 1/10, 1/20, 1/40, 1/80, where
  G(t) = sum_{n >= 0} q^(n(n+1)/2) (-q; q)_n, q = e^-t,
  M(t) = (2/(5 - sqrt 5))^(1/2) (pi/t)^(1/2) exp(pi^2/(60 t) + 11 t/60),
  T(t) = 1 - 3 t + (57/2) t^2 - (921/2) t^3.
Rational interval arithmetic only (round6_lib: integer endpoints at scale 2^-128, outward rounding).
One process, one JSON line. "controls_failed" counts the perturbed statements that are FALSE.

How G is enclosed. w_0 = 1, w_n = w_{n-1} q^n (1 + q^n), so w_n = q^(n(n+1)/2) (-q; q)_n and G = sum w_n.
The ratio w_{n+1}/w_n = q^(n+1) (1 + q^(n+1)) <= 2 q^(n+1) decreases with n. Stop at the first N with an
enclosure of q^(N+1) below 1/4 and an enclosure of w_N below 2^-100: then sum_{n > N} w_n <= w_N (1/2 + 1/4 + ...) = w_N,
so G is in [S_N, S_N + w_N]. Products are formed as w_n directly (never q^(n(n+1)/2) and (-q; q)_n apart,
which would lose the absolute precision: (-q; q)_n reaches e^66 at t = 1/80).

How M is enclosed. M = sqrt(2 pi / ((5 - sqrt 5) t)) exp(pi^2/(60 t) + 11 t/60): pi by Machin's formula,
square roots by math.isqrt on integers, exp by round6_lib.exp_iv.

Controls (perturbed statements that must be false, i.e. the bound must be violated at one of the points at least):
  C1  -921/2 replaced by 0;
  C2  57/2 replaced by 28;
  C3  11/60 replaced by 0 in M.
C2 as named in H86.md is tested at the four points of the statement and reported ("C2 as named"). Because
(57/2 - 28) t^2 = t^2/2 is at most 3200 t^4 at these points, it cannot be told from the allowed 20000 t^4 unless the
remainder is large; so the control that is counted is C2 at the six points 1/10, 1/20, 1/40, 1/80, 1/160, 1/320
(at t = 1/320, t^2/2 = 51200 t^4). This choice was written before the first run.
The statement itself is also evaluated at 1/160 and 1/320, for information only: these two points are outside H86.
"""
from __future__ import annotations

import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round6_lib import ONE, RI, UNIT, ZERO, exp_iv, pi_iv
from round7_lib import sqrt_iv

T0 = time.time()
POINTS = [F(1, 10), F(1, 20), F(1, 40), F(1, 80)]
EXTRA = [F(1, 160), F(1, 320)]
BOUND = 20000
pi = pi_iv()
s5 = sqrt_iv(RI.of(5))


def G_iv(t: F):
    """Enclosure of G(t), the number of terms used and the tail bound."""
    q = exp_iv(RI.of(-t))
    qn = UNIT
    w = UNIT
    S = UNIT
    n = 0
    quarter = ONE // 4
    while True:
        n += 1
        qn = qn * q
        w = w * qn * (qn + 1)
        S = S + w
        if n > 20000:
            raise RuntimeError("no truncation point found")
        qnext = qn * q
        if qnext.hi <= quarter and w.hi < (ONE >> 100):
            break
    return RI(S.lo, S.hi + w.hi), n, w.hi / ONE


def M_iv(t: F, lin: F = F(11, 60)) -> RI:
    pref = sqrt_iv(pi * 2 / ((5 - s5) * RI.of(t)))
    return pref * exp_iv(pi * pi * RI.of(1 / (60 * t)) + RI.of(lin * t))


def T_val(t: F, c2: F = F(57, 2), c3: F = F(-921, 2)) -> F:
    return 1 - 3 * t + c2 * t ** 2 + c3 * t ** 3


def scaled(t: F, lin: F = F(11, 60), c2: F = F(57, 2), c3: F = F(-921, 2)) -> RI:
    """Enclosure of (M - G - T)/t^4."""
    g = GS[t][0]
    d = M_iv(t, lin) - g - RI.of(T_val(t, c2, c3))
    return d * RI.of(1 / t ** 4)


def holds(e: RI) -> bool:
    """|x| <= BOUND for every x of the enclosure."""
    return e.lo >= -BOUND * ONE and e.hi <= BOUND * ONE


def violated(e: RI) -> bool:
    """|x| > BOUND for every x of the enclosure."""
    return e.lo > BOUND * ONE or e.hi < -BOUND * ONE


GS = {t: G_iv(t) for t in POINTS + EXTRA}

main = {t: scaled(t) for t in POINTS}
main_ok = all(holds(e) for e in main.values())
main_violated = [str(t) for t in POINTS if violated(main[t])]
undecided = [str(t) for t in POINTS if not holds(main[t]) and not violated(main[t])]
extra = {t: scaled(t) for t in EXTRA}

c1 = {t: scaled(t, c3=F(0)) for t in POINTS}
c2 = {t: scaled(t, c2=F(28)) for t in POINTS + EXTRA}
c3 = {t: scaled(t, lin=F(0)) for t in POINTS}
c2_named_false = any(violated(c2[t]) for t in POINTS)
controls = {
    "C1: -921/2 replaced by 0 (four points)": not any(violated(e) for e in c1.values()),
    "C2: 57/2 replaced by 28, six points 1/10 .. 1/320 (the four points alone are reported apart)":
        not any(violated(e) for e in c2.values()),
    "C3: 11/60 replaced by 0 in M (four points)": not any(violated(e) for e in c3.values()),
}
cf = sum(1 for v in controls.values() if not v)

# non-vacuity: the enclosures are narrow, T matters (without T the bound is violated), and the predicted
# size 250737/24 = 10447.4 is compared with the enclosures (display)
widths = {str(t): main[t].width() for t in POINTS}
narrow = all(w < 1e-6 for w in widths.values())
noT = {t: (M_iv(t) - GS[t][0]) * RI.of(1 / t ** 4) for t in POINTS}
T_matters_at = [str(t) for t in POINTS if violated(noT[t])]
T_idle_at = [str(t) for t in POINTS if holds(noT[t])]
# Bug fix after the first launch (statement unchanged): the first version required "without T the bound is
# violated at EVERY point" and exited with code 1, because at t = 1/10 one has |M - G| = 8277 t^4 <= 20000 t^4:
# at that point the statement does not constrain T at all. The check is now "at one point at least", and the
# points where T is idle are reported.
T_matters = len(T_matters_at) >= 1
nonvac = narrow and T_matters
# second computation of G with twice the number of terms past the truncation point (same recurrence): the two
# enclosures must overlap. This is a check of the truncation rule, not an independent method.
recheck = True
for t in POINTS:
    q = exp_iv(RI.of(-t))
    qn = UNIT
    w = UNIT
    S = UNIT
    for n in range(1, 2 * GS[t][1] + 1):
        qn = qn * q
        w = w * qn * (qn + 1)
        S = S + w
    recheck = recheck and RI(S.lo, S.hi + w.hi).overlaps(GS[t][0]) and S.lo >= GS[t][0].lo - 4 * GS[t][1]


def show(d: dict) -> dict:
    return {str(t): e.fl() for t, e in d.items()}


ok = main_ok
detail = {
    "(M - G - T)/t^4, enclosures at the four points": show(main),
    "bound 20000 holds at every point": main_ok,
    "points where the bound is certified violated": main_violated,
    "points where the enclosure does not decide": undecided,
    "outside the statement, for information: (M - G - T)/t^4 at 1/160 and 1/320": show(extra),
    "outside the statement: bound 20000 holds at 1/160, 1/320": [holds(extra[t]) for t in EXTRA],
    "G(t) enclosures (display)": {str(t): GS[t][0].fl() for t in POINTS},
    "G: terms used and tail bound": {str(t): [GS[t][1], GS[t][2]] for t in POINTS + EXTRA},
    "M(t) enclosures (display)": {str(t): M_iv(t).fl() for t in POINTS},
    "predicted next coefficient 250737/24 (display)": 250737 / 24,
    "non-vacuity: enclosure widths of (M - G - T)/t^4": widths,
    "non-vacuity: points where the bound is violated without T (T matters there)": T_matters_at,
    "non-vacuity: points where the bound holds even with T replaced by 0 (the statement says nothing about T there)": T_idle_at,
    "(M - G)/t^4 without T (display)": show(noT),
    "non-vacuity ok": nonvac,
    "truncation recheck (twice the terms) overlaps": recheck,
    "control C1 values (M - G - T')/t^4": show(c1),
    "control C2 values (six points)": show(c2),
    "control C2 as named in H86.md (four points only) is false": c2_named_false,
    "control C3 values": show(c3),
    "controls_hold(should be false)": controls,
    "statements_tried": 1 + 3 + 1,
}
emit("H86", ok, "t = 1/10, 1/20, 1/40, 1/80", len(POINTS), cf, len(controls), T0, detail)
if not (nonvac and recheck and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
