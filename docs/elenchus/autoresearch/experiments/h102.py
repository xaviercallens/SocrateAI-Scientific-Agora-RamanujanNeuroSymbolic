#!/usr/bin/env python3
"""H102 (round 9). F(s) = -16 (1 - 2^(3-s)) L(s, chi_-4) zeta(s-2) + 4 (1 - 2^(1-s)) zeta(s) L(s-2, chi_-4) (as in H83, H101).
Statement: F has a zero rho with Re rho > 3.36 and 200 < Im rho < 216.

Two stages, never mixed.
 Stage 1 (floating point, tier X, only proposes a candidate): F/B + 1 by Euler-Maclaurin in complex floats on the grid
   sigma = 3.34 (0.02) 3.48, t = 200 (0.04) 216; local minima of the modulus are refined by Newton. The candidate with the largest
   real part is rounded to a rational centre c0 with six decimals.
 Stage 2 (certificate, rational intervals): the Taylor model of F on |s - c0| <= r (round7_lib: prog_tm, Euler-Maclaurin with
   Lehmer's remainder bound, used at Re s - 2 > 1 so that every series converges) and the Rouche count round7_lib.zeros_by_rouche,
   for r = 1/100, then 1/400, then 1/2000 if needed. The count has three possible answers (1, 0, undecided). The disk must lie in
   the box of the statement (checked with rationals). A second count with other Euler-Maclaurin parameters and degree is required
   to agree. F_model is the function of h83.py, copied (importing h83 would run that experiment).
Controls (perturbed statements that must be false):
  K1 'exactly one zero in the disk of the same radius centred at c0 - i/2': the count must be 0;
  K2 the count on the certified disk for F with 2^(1-s) replaced by 2^(2-s): must be 0.
Positive control: the same code gives one zero in the disk of H83 (centre 3.3149 + 8.9535 i, radius 1/100).
One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round7_lib import TM, cfrac, prog_tm, tm_npow, zeros_by_rouche

T0 = time.time()
B2 = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6]


# ---------------------------------------------------------------- stage 1 (floats; no decision is taken from them)
def S_fl(s: complex, q: int, b: int, N: int) -> complex:
    n = q * N + b
    tot = sum((q * x + b) ** (-s) for x in range(N))
    tot += n ** (1 - s) / (q * (s - 1)) + n ** (-s) / 2
    term = s * n ** (-s - 1) * q
    fact = 2.0
    for k in range(1, 8):
        tot += B2[k - 1] / fact * term
        term *= (s + 2 * k - 1) * (s + 2 * k) * q * q / (n * n)
        fact *= (2 * k + 1) * (2 * k + 2)
    return tot


def h_fl(s: complex) -> complex:
    z, z2 = S_fl(s, 1, 1, 800), S_fl(s - 2, 1, 1, 800)
    L, L2 = S_fl(s, 4, 1, 200) - S_fl(s, 4, 3, 200), S_fl(s - 2, 4, 1, 200) - S_fl(s - 2, 4, 3, 200)
    return -16 * (1 - 2 ** (3 - s)) * L * z2 / (4 * (1 - 2 ** (1 - s)) * z * L2) + 1


def candidates() -> list:
    mins = []
    for si in range(8):
        sg = 3.34 + 0.02 * si
        prev2 = prev1 = None
        for ti in range(401):
            t = 200 + 0.04 * ti
            v = abs(h_fl(complex(sg, t)))
            if prev2 is not None and prev1[1] < prev2[1] and prev1[1] < v and prev1[1] < 0.2:
                mins.append((prev1[1], sg, prev1[0]))
            prev2, prev1 = prev1, (t, v)
    out = []
    for _, sg, t in sorted(mins)[:40]:
        s = complex(sg, t)
        for _ in range(30):
            f = h_fl(s)
            d = (h_fl(s + 1e-6) - f) / 1e-6
            if d == 0:
                break
            s -= f / d
        if abs(h_fl(s)) < 1e-9 and not any(abs(s - u) < 1e-4 for u in out):
            out.append(s)
    return sorted(out, key=lambda z: -z.real)


CAND = [z for z in candidates() if 200 < z.imag < 216]
float_check = abs(h_fl(3.3149 + 8.9535j)) < 1e-3


# ---------------------------------------------------------------- stage 2
def F_model(c, K: int, r: F, par: dict, mult2: int = 2) -> TM:
    two = tm_npow(2, c, K, r)                         # 2^-s
    A = 1 - two.scale(8)
    B = 1 - two.scale(mult2)
    c2 = c - 2
    Zs = prog_tm(c, 1, 1, par["Nz"], par["Mz"], K, r)
    Zs2 = prog_tm(c2, 1, 1, par["Nz"], par["Mz"], K, r)
    Ls = prog_tm(c, 4, 1, par["Nl"], par["Ml"], K, r) - prog_tm(c, 4, 3, par["Nl"], par["Ml"], K, r)
    Ls2 = prog_tm(c2, 4, 1, par["Nl"], par["Ml"], K, r) - prog_tm(c2, 4, 3, par["Nl"], par["Ml"], K, r)
    return (A * Ls * Zs2).scale(-16) + (B * Zs * Ls2).scale(4)


PAR_HI = dict(Nz=700, Mz=10, Nl=175, Ml=10)
PAR_HI2 = dict(Nz=900, Mz=12, Nl=230, Ml=12)
PAR_LOW = dict(Nz=30, Mz=10, Nl=20, Ml=10)


def count(centre: tuple, r: F, par: dict, K: int, mult2: int = 2):
    n, margin = zeros_by_rouche(F_model(cfrac(*centre), K, r, par, mult2))
    return n, float(margin)


pos = count((F(33149, 10000), F(89535, 10000)), F(1, 100), PAR_LOW, 8)[0] == 1
cert = None
tried = {}
if CAND:
    z = CAND[0]
    c0 = (F(round(z.real * 10 ** 6), 10 ** 6), F(round(z.imag * 10 ** 6), 10 ** 6))
    for r in (F(1, 100), F(1, 400), F(1, 2000)):
        inbox = c0[0] - r > F(336, 100) and c0[1] - r > 200 and c0[1] + r < 216
        n1, m1 = count(c0, r, PAR_HI, 8)
        tried[str(r)] = [n1, m1, inbox]
        if n1 == 1 and inbox:
            n2, m2 = count(c0, r, PAR_HI2, 10)
            cert = {"centre": [str(c0[0]), str(c0[1])], "radius": str(r), "count 1": n1, "margin 1": m1, "count 2 (other parameters)": n2, "margin 2": m2}
            break
ok = cert is not None and cert["count 2 (other parameters)"] == 1
controls = {}
ctl_info = {}
if cert is not None:
    r = F(cert["radius"])
    k1 = count((c0[0], c0[1] - F(1, 2)), r, PAR_HI, 8)
    k2 = count(c0, r, PAR_HI, 8, mult2=4)
    ctl_info = {"K1 count, margin": list(k1), "K2 count, margin": list(k2)}
    controls = {"K1 one zero in the disk centred 1/2 lower": k1[0] != 0, "K2 one zero for F with 2^(2-s)": k2[0] != 0}
cf = sum(1 for v in controls.values() if not v)
detail = {"stage 1 (floats, tier X): zeros found in the box, by decreasing real part": [[z.real, z.imag] for z in CAND],
          "stage 1 check at H83's zero: |F/B + 1| < 1e-3": float_check,
          "predicted before the run": "one zero with real part between 3.36 and 3.40 near t = 208.5",
          "radii tried: count, margin, disk inside the box": tried, "certificate": cert,
          "positive control: one zero in the disk of H83 with this code": pos,
          "controls (count and margin)": ctl_info,
          "inconclusive": cert is None,
          "controls (True = perturbed statement still holds)": controls}
emit("H102", ok, "box Re s > 3.36, 200 < Im s < 216", len(tried), cf, max(len(controls), 2), T0, detail)
if not (pos and controls and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
