#!/usr/bin/env python3
"""H93 (round 9). x(a) = sum_{k>=1} c_k a^(-k), the formal solution with c_1 = 1 of
E(a, x) = sum_{n>=0} (-a)^n x^(n^2)/(x;x)_n = 0. With u = 1/a and x = u y(u):
E = sum_n (-1)^n u^(n(n-1)) y^(n^2) / prod_{k=1..n} (1 - u^k y^k); the terms n >= 2 carry u^2 at least, and the term n = 1
is -y/(1 - u y), so the coefficient of u^i in E is -y_i + (a polynomial in y_0..y_(i-1)): solved order by order, exact integers.
Statement: (c_1..c_10) = Ramanujan's ten values (page 48); the approximant 2/(a - 1 + sqrt((a+1)(a+5))) agrees through a^(-7)
and has -1265, 5275, -22431 next; for k <= 59 the signs alternate and |c_(k+1)/c_k| increases (1 <= k <= 58).
One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round9_lib import sinv1, smul

T0 = time.time()
K = 60          # c_1..c_60, i.e. y_0..y_59
RAM = [1, -1, 2, -6, 21, -79, 311, -1266, 5289, -22553]


def E_series(y: list, n: int, sgn: int) -> list:
    """Coefficients of u^0..u^(n-1) of E for x = u * y(u); sgn = -1 is the statement, +1 the control."""
    uy = [0] + y[:n - 1]
    tot = [0] * n
    tot[0] = 1
    ypow_sq = [1] + [0] * (n - 1)       # y^(m^2)
    ypow = [1] + [0] * (n - 1)          # y^m, to step y^(m^2) -> y^((m+1)^2) = y^(m^2) y^(2m+1)
    den = [1] + [0] * (n - 1)           # prod_{k<=m} (1 - (uy)^k)
    uyk = [1] + [0] * (n - 1)
    ycopy = (y + [0] * n)[:n]
    m = 0
    while True:
        m += 1
        if m * (m - 1) >= n:
            return tot
        step = smul(smul(ypow, ypow, n), ycopy, n)          # y^(2(m-1)+1)
        ypow_sq = smul(ypow_sq, step, n)
        ypow = smul(ypow, ycopy, n)
        uyk = smul(uyk, uy, n)
        den = smul(den, [1 - uyk[0]] + [-v for v in uyk[1:]], n)
        term = smul(ypow_sq, sinv1(den, n), n)
        sh = m * (m - 1)
        for i in range(n - sh):
            tot[i + sh] += sgn ** m * term[i]


def solve(sgn: int, n: int) -> list:
    y = [-sgn]                                              # 1 + sgn * y_0 = 0
    for i in range(1, n):
        e = E_series(y + [0], i + 1, sgn)
        y.append(-sgn * e[i])                               # coefficient of u^i: sgn * y_i + e_i = 0
    return y


Y = solve(-1, K)
C = [None] + Y                                               # C[k] = c_k
resid = E_series(Y, K, -1)
second = all(v == 0 for v in resid)


def E_at(a: int, x: F, nmax: int = 10) -> F:
    """Direct rational evaluation of the truncated sum (different code path): at a = 1000 the terms n >= 10 are below 1e-200."""
    tot, den = F(0), F(1)
    for m in range(nmax):
        if m:
            den *= 1 - x ** m
        tot += (-a) ** m * x ** (m * m) / den
    return tot


X60 = sum(F(Y[k], 1000 ** (k + 1)) for k in range(K))
X30 = sum(F(Y[k], 1000 ** (k + 1)) for k in range(30))
third = abs(E_at(1000, X60)) < F(1, 10 ** 120) < abs(E_at(1000, X30))

# approximant 2u / (1 - u + sqrt(1 + 6u + 5u^2)), exact rationals
n = 14
s = [F(1)] + [F(0)] * (n - 1)
poly = [F(1), F(6), F(5)] + [F(0)] * (n - 3)
for i in range(1, n):
    s[i] = (poly[i] - sum(s[j] * s[i - j] for j in range(1, i))) / 2
den = [1 - 0 + s[0]] + [(-1 if i == 1 else 0) + s[i] for i in range(1, n)]
inv = [F(0)] * n
inv[0] = 1 / den[0]
for i in range(1, n):
    inv[i] = -sum(den[j] * inv[i - j] for j in range(1, i + 1)) / den[0]
APP = [None] + [2 * v for v in inv]                          # APP[k] = coefficient of a^(-k)

p1 = C[1:11] == RAM
p2 = all(APP[k] == C[k] for k in range(1, 8)) and APP[8:11] == [-1265, 5275, -22431]
p3 = all(C[k] * C[k + 1] < 0 for k in range(1, K))
ratios = [F(-C[k + 1], C[k]) for k in range(1, K)]            # ratios[k-1] = |c_(k+1)/c_k| when signs alternate
p4 = all(ratios[k - 1] < ratios[k] for k in range(1, K - 1))
ok = p1 and p2 and p3 and p4
YP = solve(+1, 12)
controls = {
    "K1 approximant agrees through a^(-8)": all(APP[k] == C[k] for k in range(1, 9)),
    "K2 c_8 = -1265": C[8] == -1265,
    "K3 equation with (+a)^n gives the ten values": YP[:10] == RAM,
    "K4 ratios at most 4.2 for all k <= 59": all(r <= F(42, 10) for r in ratios),
}
cf = sum(1 for v in controls.values() if not v)
detail = {"c_1..c_14": C[1:15], "approximant a^(-1)..a^(-12)": [str(v) for v in APP[1:13]],
          "parts (ten values, approximant, signs, ratios)": [p1, p2, p3, p4],
          "ratio |c_(k+1)/c_k| at k = 9, 19, 29, 39, 49, 59 (display only)": [float(ratios[k - 1]) for k in (9, 19, 29, 39, 49, 59)],
          "digits of c_60": len(str(abs(C[60]))),
          "second check: the 60-term series cancels E through u^59": second,
          "third check: |E(1000, x_60)| < 1e-120 < |E(1000, x_30)| by direct rational evaluation": third,
          "solution of the control equation, first terms": YP[:6],
          "controls (True = perturbed statement still holds)": controls}
emit("H93", ok, "c_1..c_60", K, cf, len(controls), T0, detail)
if not (second and third and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
