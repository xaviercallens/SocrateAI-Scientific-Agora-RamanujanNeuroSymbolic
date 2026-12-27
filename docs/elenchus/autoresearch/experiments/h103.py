#!/usr/bin/env python3
"""H103 (round 9). Cyclic words s of length L <= 12 over {A, B, C}, consecutive letters different (cyclically);
rho_k(s) = #{i : s_i = s_(i+k)}/L. Statement: for every such word and every x in (0, 1),
D_s(x) = sum_{k>=1} (rho_k(s) - [3 | k]) x^(k^2) >= 0, with equality exactly for the repetitions of ABC and ACB.

What the run tests: x = j/20, j = 1..19, all words up to renaming of the letters (s_1 = A, s_2 = B), exact rationals; the sum is cut
at K = 60 and the tail is bounded by x^(61^2)/(1-x) (both rho_k and [3|k] lie in [0,1]): 'D > 0' is accepted only when the partial
sum exceeds the tail bound. For the repetitions of ABC, ACB the counts give rho_k = [3|k] exactly, so D is identically 0.
The statement for ALL x rests on the paper argument written in the hypothesis file (Jensen for the convex function Theta);
the run also checks its two inputs for every word: rho_1 = 0 and sum of squared letter frequencies >= 1/3.
Assembly check (exact integers): for ABC, AB, ABAC and ABCBCACAB, the number of points at squared distance e/3 from a point,
by enumeration of coordinates, equals the coefficient of z^e in c(z^3) theta_3(z^2) + (a(z^3) - c(z^3)) sum_k rho_k z^(2 k^2), e <= 150.
One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round9_lib import all_words, autocorr, is_rep, rho_sum, tail_bound

T0 = time.time()
K = 60
XS = [F(j, 20) for j in range(1, 20)]
WORDS = all_words(12)
CACHE = {}
FCC = lambda s: is_rep(s, (0, 1, 2))            # with s_1 = A, s_2 = B the only 3-periodic word is ABC (ACB is its renaming)
T3 = {x: sum(x ** (k * k) for k in range(3, K + 1, 3)) for x in XS}
T2 = {x: sum(x ** (k * k) for k in range(2, K + 1, 2)) for x in XS}
TAIL = {x: tail_bound(x, K) for x in XS}

bad, undecided, cases = [], 0, 0
k1_holds = True          # 'AB is the minimiser': sum (rho_k - [2|k]) x^(k^2) >= 0 for all words and x
k3_holds = True          # D_s(x) >= x^4/2 for all non-FCC words and x
min_ratio = None
for s in WORDS:
    exact_fcc = FCC(s) and all(c == (len(s) if k % 3 == 0 else 0) for k, c in enumerate(autocorr(s)))
    for x in XS:
        cases += 1
        v = rho_sum(s, x, K, CACHE)
        d = v - T3[x]
        if FCC(s):
            if not exact_fcc:
                bad.append((s, str(x)))
        elif d - TAIL[x] > 0:
            r = (d - TAIL[x]) / x ** 4
            if min_ratio is None or r < min_ratio[0]:
                min_ratio = (r, s, x)
            if d + TAIL[x] < x ** 4 / 2:
                k3_holds = False
        else:
            if d + TAIL[x] < 0:
                bad.append((s, str(x)))
            else:
                undecided += 1
        if v - T2[x] + TAIL[x] < 0:
            k1_holds = False
ok = not bad and undecided == 0
inputs = all(autocorr(s)[1] == 0 and 3 * sum(s.count(t) ** 2 for t in range(3)) >= len(s) ** 2 for s in WORDS)
controls = {"K1 AB is the minimiser": k1_holds,
            "K2 strict inequality for all words including ABC": not any(FCC(s) for s in WORDS),
            "K3 D_s(x) >= x^4/2 for every other word": k3_holds}
cf = sum(1 for v in controls.values() if not v)


# ---- assembly check: coordinates against the formula, exponents e = 3 * squared distance <= EMAX
EMAX = 150


def brute(s: tuple) -> list:
    L = len(s)
    cnt = [0] * (EMAX + 1)
    R = 9
    for i in range(L):
        for k in range(-8, 9):
            if 2 * k * k > EMAX:
                continue
            d = s[(i + k) % L] - s[i]
            for m in range(-R, R + 1):
                for n in range(-R, R + 1):
                    e = 3 * (m * m + m * n + n * n) + 3 * d * (m + n) + d * d + 2 * k * k
                    if e <= EMAX:
                        cnt[e] += 1
    return cnt                                     # L times the average count; includes the point itself at e = 0


def formula(s: tuple) -> list:
    L = len(s)
    a = [0] * (EMAX + 1)
    c = [0] * (EMAX + 1)
    for m in range(-9, 10):
        for n in range(-9, 10):
            e = 3 * (m * m + m * n + n * n)
            if e <= EMAX:
                a[e] += 1
            if e + 3 * (m + n) + 1 <= EMAX:
                c[e + 3 * (m + n) + 1] += 1
    ac = autocorr(s)
    out = [0] * (EMAX + 1)
    for k in range(-8, 9):
        if 2 * k * k > EMAX:
            continue
        r = ac[k % L]                              # L * rho_k
        for e in range(EMAX + 1 - 2 * k * k):
            out[e + 2 * k * k] += r * a[e] + (L - r) * c[e]
    return out


NAMED = {"ABC": (0, 1, 2), "AB": (0, 1), "ABAC": (0, 1, 0, 2), "ABCBCACAB": (0, 1, 2, 1, 2, 0, 2, 0, 1)}
asm = {k: brute(v) == formula(v) for k, v in NAMED.items()}
bf, bh = brute(NAMED["ABC"]), brute(NAMED["AB"])
shells = bf[3] == 12 * 3 and bf[6] == 6 * 3 and bf[8] == 0 and bh[3] == 12 * 2 and bh[6] == 6 * 2 and bh[8] == 2 * 2
detail = {"words (up to renaming), by length": {L: sum(1 for s in WORDS if len(s) == L) for L in range(2, 13)},
          "violations": bad[:5], "undecided cases": undecided,
          "smallest certified D_s(x)/x^4 over non-cubic words: value (display), word, x": [float(min_ratio[0]), "".join("ABC"[t] for t in min_ratio[1]), str(min_ratio[2])],
          "inputs of the argument for every word (rho_1 = 0, sum f^2 >= 1/3)": inputs,
          "assembly: enumeration of points equals the formula through z^150": asm,
          "shell counts (12 at 1 and 6 at 2 for both; 2 at 8/3 for AB only)": shells,
          "controls (True = perturbed statement still holds)": controls}
emit("H103", ok, "words of length <= 12, x = j/20", cases, cf, len(controls), T0, detail)
if not (inputs and all(asm.values()) and shells and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
